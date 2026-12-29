"""D18. Inventory, exact constraint identities and independent numerical replay."""
import csv
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
import sympy as sp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/"functions"))
from plane import evolve
from plane_bounds import replay


def write(path, header, rows):
    with (root/path).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


def config(name):
    return json.loads((root/"config"/(name+".json")).read_text())


with (root/"diagnostics/D6-words.csv").open() as f:
    words = list(csv.DictReader(f))
rows = []
for rank, moment in enumerate("vPRU", 1):
    for degree in range(3 if rank == 4 else 4):
        for factors in product("DT", repeat=degree):
            word = "".join(factors) or "value"
            slots = (2*rank+1)*3**word.count("D")
            rows.append((moment, word, slots, "sup norm", "bounded" if rank == 4 else "O(eps)"))
assert [(a, b, n) for a, b, n, *_ in rows] == [
    (w["moment"], w["outer_to_inner"], int(w["derivative_components"])*
     (2*"vPRU".index(w["moment"])+3)) for w in words]
assert len(rows) == 52 and sum(row[2] for row in rows) == 1464
assert sum(row[-1] == "O(eps)" for row in rows) == 45
for name, op, condition in [
    ("H/H*", "inf", ">=1"), ("H/H*", "sup", "bounded"),
    ("kappa mu/H*^2", "sup", "bounded"), ("d/H*", "inf", "positive margin"),
    ("d/H*", "sup norm D", "bounded"), ("omega/H*", "sup norm DD", "bounded"),
    ("m", "inf", "positive margin"), ("c0", "inf", "positive margin"),
    ("delta", "inf", "positive margin"), ("rho(A_s)", "regional", "below 1 with gap if rotating")]:
    rows.append((name, "", "", op, condition))
assert len(rows) == 62
write("diagnostics/D18-inventory.csv", "quantity outer_to_inner radiation_slots statistic condition", rows)

# Integration by parts in the direction cosine and residual propagation.
X, Y, b, m, r, j, p, lam, Db, DY, Dj, Dp, z, DB = sp.symbols(
    "X Y b m r j p lam Db DY Dj Dp z DB")
theta = X+2*Y
drift = (1-z*z)*(b+z*(Y-X))
redshift = Y+(X-Y)*z*z
assert drift.subs(z, 1) == drift.subs(z, -1) == 0
for weight, expected in [(1, -2*b*z-X-3*Y-(X-Y)*z*z), (z, b*(1-3*z*z)-2*(X+Y)*z)]:
    assert sp.expand(sp.diff(weight*drift, z)-4*weight*redshift-expected) == 0
C = -2*Db-3*b*b+2*X*Y+Y*Y-m-r-lam
J = 2*(DY+b*(Y-X))-j
xt = -X*X+Y*Y-b*b-m/2+p-r
yt = (-3*Y*Y+b*b-p+lam)/2
bt = j/2-b*Y
assert sp.expand(-theta*X+2*(Db+b*b)+m/2+p+lam-xt+C) == 0
assert sp.expand(-theta*Y+Db+2*b*b+m/2+(r-p)/2+lam-yt+C/2) == 0
assert sp.expand(bt-(DY-X*DB)+X*(b-DB)+J/2) == 0
rates = {X: xt, Y: yt, b: bt, m: -theta*m,
         r: -Dj-2*b*j-theta*r-X*p-Y*(r-p), j: -Dp-b*(3*p-r)-(theta+X)*j,
         Db: Dj/2-Db*Y-b*DY-X*Db, DY: -3*Y*DY+b*Db-Dp/2-X*DY}


def dot(expr):
    return sum(sp.diff(expr, v)*rate for v, rate in rates.items())


assert sp.expand(dot(C)+(X+Y)*C-b*J) == 0
assert sp.expand(dot(J)+b*C+(X+3*Y)*J) == 0

cfg, match, window = map(config, ["d4", "d17", "d18"])
anchor = match["anchor"]
assert anchor == 0
densities = 3*np.array(config("p1")["histories"]["flat"])[[0, 1, 3]]
times = np.linspace(0, cfg["duration"], cfg["samples"])
amp = cfg["amplitude"]
limit = match["spatial_tolerance"]
out = []
for grid in ("base", "reference"):
    nx, nz, steps = cfg["runs"][grid]
    for eta in (0, amp, amp/2, -amp):
        skies = []
        original = evolve(anchor, cfg["k"], eta, times[-1], len(times), (nx, nz, steps),
                          observer=lambda y, *_: skies.append(y[4:].copy()))
        fields, errors, sky = replay(densities, eta, cfg["k"], times, nx, nz,
                                     window["integrator_tolerance"])
        ref = original[:, [0, 1, 2, 3, 4, 5, 9, 11, 12]]
        differences = [np.max(abs(fields-ref)), np.max(abs(sky-np.array(skies))),
                       *np.max(abs(errors), axis=(0, 2))]
        assert np.all(np.array(differences) < limit), (grid, eta, differences)
        assert min(sky.min(), fields[:, 0].min(), fields[:, 6].min(), fields[:, 8].min()) > 0
        signal = np.max(abs(fields[:, 3]))
        assert signal < limit if eta == 0 else signal > limit
        if eta == amp:
            plus = fields
        elif eta == -amp:
            assert np.max(abs(fields-np.roll(plus, nx//(2*cfg["k"]), axis=2))) < limit
        out.append([grid, eta, *["%.8e" % a for a in differences], "%.8e" % signal])
write("outputs/D18-replay.csv", "grid eta field_diff sky_diff C J b_minus_DB dust_error peak_abs_v", out)
report = f"""D18 constrained plane evolution
45 small and 7 bounded radiation norms, 1464 component slots before dependencies
10 additional diagnostics including the conditional rotating comparison
Angular moments, two rate substitutions and three constraint identities exact
{len(out)} comparisons on {len(times)} proper times, all sites and angular nodes
Nine fields, brightness, four residuals and sign translation checked below {limit:g}
Sampled positivity and nonzero dipole controls passed
No numerical certification of regional suprema or of an amplitude threshold
"""
(root/"diagnostics/D18-checks.txt").write_text(report)
print(report, end="")
