"""D9. Compare the rank-three equation with Liouville and test the D3 source."""
import csv
import json
import sys
from pathlib import Path
import numpy as np
import sympy as sp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from transverse import sphere, EPS, pstf, moments
from octopole import stf3, fifth, rhs, kernel

cfg = json.loads((root/'config/d9.json').read_text())
tol = cfg['tolerance']
rng = np.random.default_rng(cfg['seed'])
e, w = sphere(cfg['nodes'], cfg['azimuths'])


def polynomial():
    f = np.zeros_like(w)
    grad = np.zeros_like(e)
    for p in range(1, 7):
        a = rng.normal(size=3)
        a /= np.linalg.norm(a)
        c = rng.uniform(-1, 1)*cfg['coefficient_bound']
        z = e@a
        f += c*(z**p - (0 if p % 2 else 1/(p+1)))
        grad += (c*p*z**(p-1))[:, None]*a
    return f, grad


errors = []
for case in range(cfg['cases']):
    f, grad = polynomial()
    F = 1 + f
    DF = np.column_stack([polynomial()[0] for _ in range(3)])
    g = rng.normal(size=3)
    K = np.einsum('abc,c->ab', EPS, rng.normal(size=3))
    sigma = pstf(rng.normal(size=(3, 3)))
    if case == 0:
        F[:], grad[:], DF[:] = 1, 0, 0
    if case in (1, 2):
        g[:], DF[:] = 0, 0
    if case == 1:
        sigma[:] = 0
    if case == 2:
        K[:] = 0
    assert min(F) > 0 and abs(w@F-1) < tol and max(abs(w@DF)) < tol
    v, _, R, _ = moments(e, w, F)
    M = fifth(e, w, F, v, R)
    assert np.max(abs(np.einsum('aabcd->bcd', M))) < tol
    # Independently integrate unnormalised Liouville, then divide by its monopole.
    red = np.sum(e*(e@sigma.T), axis=1)
    drift = e@(sigma + K).T - red[:, None]*e
    dI = -np.sum(e*DF, axis=1) - (e@g + 4*(1.2 + red))*F + np.sum(drift*grad, axis=1)
    direct = moments(e, w, dI - F*(w@dI))[2]
    predicted = rhs(e, w, F, DF, g, sigma, K)
    errors.append(np.max(abs(direct - predicted)))
    assert errors[-1] < tol, (case, errors[-1])
    # Rotation generators on the radiation and derivative slots are skew.
    X = rng.normal(size=(3,)*3 + (27,))
    X = np.stack([stf3(x) for x in X.transpose(3, 0, 1, 2)]).reshape((3,)*6)
    for slot in range(6):
        Y = np.moveaxis(np.tensordot(K, X, axes=(1, slot)), 0, slot)
        assert abs(np.sum(X*Y)) < tol

# Exact positive lower bound for K'(u)/u^3 over 0 < u <= 1.
z = sp.symbols('z')
b = (1-z*z)**3/4
weight = b*sp.gegenbauer(4, sp.Rational(7, 2), z)/210
def integral(x):
    return sp.integrate(x, (z, -1, 1))
assert integral(weight*z**2) == 0
lower = integral(weight*z**4)/6 - integral(b*z**6)/120
assert lower > 0
n = cfg['integration_nodes']
u = np.linspace(0, 1, cfg['phase_intervals']+1)
value, source = kernel(u, n)
assert np.min(source[1:]) > 0
assert np.all(source >= float(lower)*u**3-tol)
# Project U_ZT directly on the full sky at kZ = pi/2. Use the degree-seven
# associated Legendre function independently of the polynomial kernel.
from scipy.special import lpmv
directions, measure = sphere(2*cfg['nodes'], cfg['azimuths'])
x, y, cos_theta = directions.T
mode = -lpmv(3, 7, cos_theta)*np.cos(3*np.arctan2(y, x))/(15*210)
U_ZT = np.sin(np.outer(u, cos_theta)) @ (measure*mode*cos_theta*(x**3-3*x*y*y))
flux_error = max(abs(U_ZT + source))
assert flux_error < tol
# Compare the time integral of the source with the independently projected moment.
nodes, weights = np.polynomial.legendre.leggauss(n)
_, samples = kernel(np.outer(u, (nodes+1)/2), 2*n)
recovered = (u/2)*(samples@weights)
error = max(abs(recovered - value))
assert error < tol
assert abs(value[-1] - 1.1496322076975e-5) < tol
with (root/'outputs/D9-transport.csv').open('w', newline='') as stream:
    out = csv.writer(stream)
    out.writerow(['phase', 'K', 'K_prime', 'integrated_source'])
    out.writerows(zip(u, value, source, recovered))
with (root/'outputs/D9-scaling.csv').open('w', newline='') as stream:
    out = csv.writer(stream)
    out.writerow(['k', 'epsilon', 'D3_original', 'D3_intermediate', 'D3_threshold'])
    for k in cfg['modes']:
        assert isinstance(k, int) and k >= 2
        eps = 1/k
        amps = eps/np.array([1., k**2, k**3])
        peak = amps*k**3*value[-1]
        impulse = amps*k**4*(recovered[-1]/k)
        assert np.allclose(peak, impulse, rtol=tol, atol=0)
        assert np.allclose(peak/value[-1]/eps, [k**3, k, 1], rtol=tol, atol=0)
        out.writerow([k, eps, *peak])
report = f"""D9 | v1.1.0-dev.1 | conditional octopole transport
PASS {len(errors)} local angular tests, maximum rank-three residual {max(errors):.4g}
PASS fifth moment traces and skew action on six slots
PASS exact K'(u)/u^3 lower bound {lower} on 0 < u <= 1
PASS independent rank-four sky projection, maximum residual {flux_error:.4g}
PASS {len(u)} phases, maximum integrated source residual {error:.4g}
PASS {len(cfg['modes'])} modes and three amplitudes, fixed epsilon = 1/k
D3 derivatives are comoving. The common physical conversion is (a H_*)^-3.
Local identities and the exact FL family do not close the rotating hierarchy.
"""
(root/'diagnostics/D9-checks.txt').write_text(report)
print(report)
