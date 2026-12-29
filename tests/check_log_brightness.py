"""D15. Two inversions, cubic fourth harmonic, rank mixing and positivity."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from transverse import BASIS, EPS, margin_matrices, moments, pstf, sphere
from residual import angular_velocity, quadrupole
from log_brightness import compare, cubic_operators, invert, legendre4, log_sky, normalise_log

cfg = json.loads((root/'config/d15.json').read_text())
orders = cfg['sky_orders']
floor = cfg['inverse_floor']
tol = cfg['identity_gate']
assert len(orders) == 2 and orders[1] == 2*orders[0] and floor > tol
norm = np.linalg.norm


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)


def local_rate(e, w, F, grad_log, DF, shear, K, g):
    """Construct Fdot from the full collisionless equation before projection."""
    f = angular_velocity(e, shear, K)
    s = np.sum(e*(e@shear), axis=1)
    intensity_rate = -np.sum(DF*e, axis=1)-F*(4*(1+s)+e@g+np.sum(f*grad_log, axis=1))
    return intensity_rate-F*(w@intensity_rate)


def rejected(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("Expected a rejected input")


cubic, mix, jets = [], [], []
algebra = 0.
hidden = []
for n in orders:
    e, w = sphere(n, n*cfg['azimuth_multiplier'])
    zero = np.zeros((3, 3))
    rejected(lambda: log_sky(w, np.zeros(len(w))))
    rejected(lambda: log_sky(w, -np.ones(len(w))))

    # The five coordinates of the D1 basis consist of two diagonal modes
    # and three off-diagonal modes. Check the entire matrices.
    h4 = np.sum(e**4, axis=1)-3/5
    for a in np.linspace(*cfg['cubic_range'], cfg['cubic_samples']):
        F, M, L = cubic_operators(e, w, a)
        diag, off = 8/15-8*a/105, 8/15+16*a/315
        spec = np.diag([diag]*2+[off]*3)
        v, P, R, U = moments(e, w, F)
        m, c, delta, full, schur = margin_matrices(v, P, R, U)
        gap = np.linalg.eigvalsh(M)[0]
        log_gap = np.linalg.svd(L, compute_uv=False)[-1]
        minimum = np.exp(-4*a/15)/(w@np.exp(a*h4))
        algebra = max(algebra, norm(L-spec), norm(full-M), norm(schur-M),
                      norm(v), norm(P), norm(R), abs(delta-1/3))
        assert gap >= 1/3-tol and minimum > 0
        cubic.append([n, a, minimum, norm(U), gap, L[0, 0], L[2, 2], log_gap])
        if a == 7:
            rejected(lambda: invert(L, np.ones(5), floor))
            assert norm(U) > .01 and minimum > .06
            # Same sky, two independent diagonal shear directions. The
            # log quadrupole rate misses both. Higher log ranks can respond.
            for X in BASIS[:2]:
                rate = local_rate(e, w, F, 4*a*e**3, np.zeros_like(e), X, zero, np.zeros(3))
                normal_rate = norm(quadrupole(e, w, rate))
                log_rate = norm(quadrupole(e, w, rate/F))
                assert log_rate < tol and normal_rate > .4
                hidden.append((normal_rate, log_rate))
    assert len(hidden) >= 2

    # Finite degree four in F or its log. Record the induced degree two.
    z = e[:, 2]
    P2, P4 = (3*z*z-1)/2, legendre4(z)
    for a in np.linspace(*cfg['zonal_range'], cfg['zonal_samples']):
        F = 1+a*P4
        G = normalise_log(w, a*P4)
        log_quad = (w*P2)@log_sky(w, F)
        ordinary_quad = (w*P2)@G
        algebra = max(algebra, abs((w*P2)@F), abs((w*P2)@log_sky(w, G)))
        mix.append([n, a, log_quad, ordinary_quad, (10/693)*a*a])

    # Local angular data and derivatives at a single event. The two
    # inversions receive the same F, Fdot, DF and K, never the true shear.
    rng = np.random.default_rng(cfg['seed'])
    for i in range(cfg['jet_cases']):
        axes = rng.normal(size=(6, 3))
        axes /= norm(axes, axis=1)[:, None]
        coefficients = rng.uniform(-1., 1., size=6)*cfg['jet_scale']
        degree = np.arange(1, 7)
        x = e@axes.T
        poly = x**degree
        L0 = poly@coefficients
        grad = (x**(degree-1)*(degree*coefficients))@axes
        F = normalise_log(w, L0)
        spatial = poly@rng.normal(size=(6, 3))
        DF = F[:, None]*(spatial-(w*F)@spatial)
        S = pstf(rng.normal(size=(3, 3)))
        K = EPS@rng.normal(size=3)
        g = rng.normal(size=3)
        rate = local_rate(e, w, F, grad, DF, S, K, g)
        inferred_g, ordinary, log_result, ma, ml, omitted = compare(e, w, F, rate, DF, K, floor)
        errors = [norm(inferred_g-g), norm(ordinary-S), norm(log_result-S)]
        assert max(errors) < tol and abs(w@rate) < tol
        jets.append([n, i, *errors, ma, ml, norm(omitted-S)])

assert len(hidden) == 2*len(orders) and algebra < tol, algebra
jet_peaks = np.max(np.array(jets)[:, 2:], axis=0)
assert jet_peaks[-1] > cfg['omission_minimum']
changes = []
for rows in (cubic, mix, jets):
    low, high = np.split(np.asarray(rows), 2)
    changes.append(np.max(abs(high[:, 1:]-low[:, 1:])))
assert max(changes) < cfg['resolution_gate'], changes
table('D15-cubic.csv', 'nodes a brightness_floor fourth_norm normal_min log_diagonal '
      'log_off_diagonal log_min_singular', cubic)
table('D15-mixing.csv', 'nodes a log_from_brightness brightness_from_log quadratic', mix)
table('D15-local.csv', 'nodes case gradient_error normal_error log_error block_min '
      'log_min omit_rotation', jets)

# Sensitivity to a decreasing floor. The derivative here is with respect
# to the shape parameter d. Split the integral near the dark equator.
sensitivity = []
for power in cfg['floor_powers']:
    d = 10.**(-power)
    def integrand(z):
        return (3*z*z-1)/(2*(z*z+d))
    result, _ = quad(integrand, 0, 1, points=[np.sqrt(d)], epsabs=1e-12, epsrel=1e-12)
    exact = (3-(1+3*d)*np.arctan(1/np.sqrt(d))/np.sqrt(d))/2
    error = abs(result-exact)/max(1., abs(exact))
    assert error < cfg['sensitivity_gate']
    sensitivity.append([d, d/(1/3+d), -(2/15)/(1/3+d)**2, exact, result, error])
table('D15-floor.csv', 'd brightness_floor normal_slope log_slope quadrature scaled_error',
      sensitivity)

report = f"""D15 | Positive received sky and normalised brightness
Sky orders {orders} | {len(jets)} local comparisons including rotation
Maximum errors in density gradient, normalised shear and log shear
{jet_peaks[0]:.6g}  {jet_peaks[1]:.6g}  {jet_peaks[2]:.6g}
Peak log shear error without the rotation term  {jet_peaks[-1]:.6g}
Cubic and zonal identities, maximum residual  {algebra:.6g}
At a=7, two unit diagonal shear inputs, both sky orders
Minimum ordinary quadrupole rate norm  {min(x for x, _ in hidden):.9g}
Maximum log quadrupole rate norm  {max(y for _, y in hidden):.6g}
Peak change on doubling both sky resolutions  {max(changes):.6g}
Floor test, maximum scaled quadrature error  {max(row[-1] for row in sensitivity):.6g}
The log inversion rejects the singular case. Local data do not prove regional stability.
"""
print(report, end='')
(root/'diagnostics/D15-checks.txt').write_text(report)
