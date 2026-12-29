"""D17. Run after D2, D3, D4 and D5 checks. No fitted or smoothed fields."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/"functions"))
from bianchi import Model
from state_comparison import bianchi_state, plane_state


def config(name):
    return json.loads((root/"config"/(name+".json")).read_text())


def peak(x):
    return float(np.max(np.abs(x)))


def difference(a, b):
    assert a.keys() == b.keys()
    return max(peak(a[key]-b[key]) for key in a)


def write(path, rows):
    with (root/path).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def select(state, index):
    return {key: value[:, index] for key, value in state.items()}


cfg, d2, d4 = map(config, ["d17", "d2", "d4"])
anchor = cfg["anchor"]
assert anchor == d2["cohorts"][0]["N_anchor"] == 0 and anchor in d4["anchors"]
assert d2["cohorts"][1]["N_anchor"] != d4["anchors"][0]
amp, k = d4["amplitude"], d4["k"]
s0 = cfg["d2_shear"]
assert k == 4 and amp in d2["initial_quadrupole_legendre_amplitude"]
assert s0 > 0 and s0 in d2["shear_over_Href"]
tol, spatial, initial = (cfg[key] for key in
                         ("matching_tolerance", "spatial_tolerance", "initial_tolerance"))
t = np.linspace(0, d4["duration"], d4["samples"])
m0, r0, lam = 3*np.array(config("p1")["histories"]["flat"])[[0, 1, 3]]


def H(n):
    return np.sqrt((m0*np.exp(-3*n)+r0*np.exp(-4*n)+lam)/3)


def elapsed(n):
    return quad(lambda x: 1/H(x), 0, n)[0]


def chi(n):
    return quad(lambda x: np.exp(-x)/H(x), 0, n)[0]


N = np.array([brentq(lambda x: elapsed(x)-time, 0, 1, xtol=1e-15) for time in t])
h, m, r = H(N), m0*np.exp(-3*N), r0*np.exp(-4*N)
zero = np.zeros_like(N)
fl = dict(N=N, h=h, m=m, r=r, S=zero, E=zero, K=zero, q=(m+2*r-2*lam)/(6*h*h),
          P=zero, v=zero, grad_H=zero, grad_m=zero, grad_log_r=zero, grad_P=zero,
          C=zero, J=zero, A=N, B=N, volume=np.exp(3*N))
states = {"FL": fl}
errors = {}


def check(name, value, limit):
    assert np.isfinite(value) and value < limit, (name, value, limit)
    errors[name] = value


# D2 covers signed initial stresses and independent nonzero initial shear.
for label, shear, eta in (("null", 0, 0), ("plus", 0, amp), ("minus", 0, -amp),
                         ("shear", s0, 0)):
    model = Model(anchor, shear, eta)
    (lo, _), (hi, residual) = [bianchi_state(model, t, cfg["d2_end"], n, d2)
                               for n in cfg["d2_samples"]]
    check(label+" clock refinement", difference(lo, hi), tol)
    check(label+" D2 independent system and clock", peak(residual), tol)
    check(label+" Hamiltonian", peak(hi["C"]), tol)
    states["D2_"+label] = hi
# Match initial conditions and the signed stress in the archived D2 cohort.
archived = np.genfromtxt(root/"outputs/D2-histories.csv", names=True, delimiter=",",
                         dtype=None, encoding="utf-8")
for case, shear, eta in (("plus", 0, amp), ("minus", 0, -amp), ("shear", s0, 0), ("null", 0, 0)):
    sample = archived[(archived["anchor"] == anchor) & (archived["s0"] == shear) &
                      (archived["eta"] == eta) & (archived["end"] > 0) & (archived["x"] == 0)]
    assert len(sample) == 1
    check("D2 archived "+case, max(abs(states["D2_"+case][name][0]-sample[key][0])
          for key, name in (("H_Href","h"),("signed_s_H","S"),("Pzz","P"),("q","q"))), initial)
check("FL vs D2", difference(fl, states["D2_null"]), tol)
assert states["D2_shear"]["h"][0] > 1 and states["D2_shear"]["S"].min() > 0

# Same D4 grids as the original study. Keep the coordinate sites distinct.
nx = d4["runs"]["reference"][0]
assert nx % (4*k) == 0
x = 2*np.pi*np.arange(nx)/nx
sampled = []


def sky(i, y, W, z):
    assert i == len(sampled) and y.shape == (4+len(z), nx)
    assert np.min(y[4:]) > 0
    sampled.append(W[0]@y[4:])


plane, rates = plane_state(anchor, k, amp, t, d4["runs"]["reference"], sky)
base, _ = plane_state(anchor, k, amp, t, d4["runs"]["base"])
check("D4 sky replay", peak(r0*np.array(sampled)-plane["r"]), initial)
check("D4 refinement all common sites", difference(select(plane, slice(None, None, 2)), base), spatial)
check("D4 balances and constraints", max(peak(plane["C"]), peak(plane["J"]),
                                         peak(rates["balances"])), spatial)
check("D4 electric Weyl identity", peak(rates["E_error"]), tol)
check("D4 volume and density", peak(plane["volume"]*plane["m"]-m0), initial)
check("D4 directional scale history", peak(plane["A"]+2*plane["B"]-3*plane["N"]), initial)
check("D4 signed shear rate", peak(rates["ds"][0]-r0*2*amp*np.cos(k*x)/15), initial)
check("D4 signed flux rate", peak(rates["dv"][0]-2*amp*k*np.sin(k*x)/15), initial)
for sign, label in [(1, "plus"), (-1, "minus"), (0, "null")]:
    homogeneous, _ = plane_state(anchor, 0, sign*amp, t, d4["runs"]["base"])
    check("D4 homogeneous vs D2 "+label,
          difference(states["D2_"+label], select(homogeneous, 0)), spatial)
# Verify all retained D4 points against the original output, and common D5 times.
old = np.genfromtxt(root/"outputs/D4-plane.csv", delimiter=",", names=True)
old = old[old["anchor"] == anchor].reshape(len(t), nx)
check("D4 saved history", max(peak(old[key]-plane[name]) for key, name in
      zip(("H","S","P","flux","K","q","C","J"), ("h","S","P","v","K","q","C","J"))), initial)
assert peak(old["x"]-x) == 0 and peak(old["time"]-t[:, None]) == 0
d5 = np.genfromtxt(root/"outputs/D5-history.csv", delimiter=",", names=True,
                   dtype=None, encoding="utf-8")
d5 = d5[(d5["anchor"] == anchor) & (d5["k"] == k) &
        (d5["family"] == "fixed") & (d5["eta"] == amp)][::2]
assert peak(d5["time"]-t) < initial and d5["delta"].min() > 0
check("D5 common time and origin", max(peak(d5[key]-plane[name][:, 0])
      for key, name in (("P","P"),("H","h"),("K","K"),("S","S"))), spatial)

pairs = []
for name, index, target in (("crest", 0, "D2_plus"), ("trough", nx//(2*k), "D2_minus"),
                            ("node1", nx//(4*k), "FL"), ("node2", 3*nx//(4*k), "FL")):
    worldline = select(plane, index)
    states["D4_"+name] = worldline
    match = states[target]
    same = max(abs(worldline[key][0]-match[key][0]) for key in fl if key != "grad_P")
    check(name+" initial local match", same, initial)
    pairs.append(dict(site=name, x=x[index], comparator=target, local_error=same,
                      P=worldline["P"][0], grad_P=worldline["grad_P"][0],
                      ds_dtau=rates["ds"][0, index], dv_dtau=rates["dv"][0, index],
                      S_next=worldline["S"][1], v_next=worldline["v"][1]))
assert pairs[0]["S_next"] > 0 > pairs[1]["S_next"]
assert pairs[2]["v_next"] > 0 > pairs[3]["v_next"]
check("initial D4 stress gradient", peak(plane["grad_P"][0]+rates["dv"][0]), initial)
for case, other in (("D4_crest", "D2_plus"), ("D4_trough", "D2_minus")):
    check(case+" gradient at extremum", abs(states[case]["grad_P"][0]), initial)
    assert abs(states[case]["P"][-1]-states[other]["P"][-1]) > 1e-3
assert peak(states["D4_node1"]["v"]-fl["v"]) > 1e-4

# D3: the degree-seven sky is outside the plane solver. Evaluate the
# contracted octopole at Z=0 and its derivative supremum over Z separately.
mode = cfg["d3_mode"]
assert mode >= 2 and mode*chi(N[-1]) > 1
n1 = brentq(lambda n: mode*chi(n)-1, 0, N[-1])
control = []
for n in sorted([*N, n1]):
    u = mode*chi(n)
    z, w = np.polynomial.legendre.leggauss(32)
    phi = 2*np.pi*np.arange(24)/24
    e = np.sqrt(1-z[:, None]**2)*np.exp(1j*phi)
    T = (e**3).real
    g = (143*z**4-66*z*z+3)/80
    # Complex phase captures both independent spatial quadratures.
    perturb = T*(g*np.exp(-1j*u*z)/mode)[:, None]
    assert peak(perturb) < 1
    directions = np.stack([np.ones_like(T), e.real, e.imag, z[:, None]+0*T])
    stress = np.einsum("aij,bij,ij,i->ab", directions, directions, perturb, w)/48
    assert peak(stress) < initial
    rt = np.sum(w[:, None]*T*perturb).real/48
    if n == n1:
        check("D3 phase one", abs(mode*rt-1.1496322076975e-5), 1e-16)
    control.append(dict(tau=elapsed(n), phase=u, N=n, stress_defect=peak(stress),
                        RT_at_origin=rt, max_abs_DDD_RT_over_Href3=abs(rt)*(mode*np.exp(-n))**3))
assert abs(control[0]["RT_at_origin"]) < initial
states["D3"] = fl  # Exact equality only for this projection, by azimuthal cancellation.

history = []
for label, fields in states.items():
    assert all(np.isfinite(v).all() for v in fields.values())
    for i, tau in enumerate(t):
        history.append(dict(case=label, tau=tau, **{key: fields[key][i] for key in fl}))
write("outputs/D17-comparison.csv", history)
write("outputs/D17-sites.csv", pairs)
write("outputs/D17-streaming.csv", control)
lines = ["D17 | Matched dust proper time, present FL reference",
         f"{len(states)} histories, {len(t)} samples each, {nx} D4 spatial sites checked.",
         *[f"{name}: {value:.8g}" for name, value in errors.items()],
         f"D3 phase one at tau={elapsed(n1):.9g}, max stress defect {max(i['stress_defect'] for i in control):.6g}",
         "PASS restricted comparison. A local projection loses the radiation gradient.",
         "No scale map, rotating solution, uniform bound or stability inference."]
(root/"diagnostics/D17-checks.txt").write_text("\n".join(lines)+"\n")
print(*lines, sep="\n")
