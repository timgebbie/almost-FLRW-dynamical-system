"""D10. Full-sky transport, non-simultaneous data and independent derivative tests."""
import csv
import json
from itertools import product as words
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from characteristics import angular_map, entry, envelopes, product
from flrw import HISTORIES
from transverse import sphere, moments

cfg = json.loads((root/'config/d10.json').read_text())
modes = json.loads((root/'config/d9.json').read_text())['modes']
tol = cfg['absolute_tolerance']
depth = cfg['section_depth']
alpha = cfg['fourth_amplitude']
assert 0 < alpha < 0.5 and 0 < depth < 1


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


# Verify the quotient majorant with independent Taylor arithmetic. One real
# parameter, two equally weighted rays, constant base 1, signed dipole weights.
rng = np.random.default_rng(cfg['test_seed'])
fac = np.array([1., 1., 2., 6.])
def mul(a, b):
    return np.convolve(a, b)[:4]


for _ in range(cfg['envelope_cases']):
    phi = rng.uniform(-1.5, 1.5, 3)
    p = np.r_[0., phi]/fac
    weights = []
    for ray in range(2):
        b, r = rng.uniform(-.08, .08, (2, 4))
        val = b[0]*np.array([1., 0., 0., 0.]) + b[1]*p
        val += b[2]*mul(p, p)/2 + b[3]*mul(p, mul(p, p))/6
        val[0] += 1
        h = r/fac
        h[0] = 0
        expjet = h + mul(h, h)/2 + mul(h, mul(h, h))/6
        expjet[0] += 1
        weights.append(np.exp(r[0])*mul(val, expjet))
    mean, diff = (weights[0]+weights[1])/2, (weights[0]-weights[1])/2
    h = -mean/mean[0]
    h[0] = 0
    inv = h + mul(h, h) + mul(h, mul(h, h))
    inv[0] += 1
    actual = fac*mul(diff, inv)/mean[0]
    _, bound = envelopes([1, 0, 0, 0], [.08]*4, abs(phi), [.08]*4, .8)
    assert mean[0] >= .8 and np.all(abs(actual) <= bound + tol)
for floor in (0, -1, np.nan):
    try:
        envelopes([1]*4, [0]*4, [1]*3, [0]*4, floor)
    except ValueError:
        continue
    raise AssertionError('Invalid floor accepted')

# Directly transport the inlet distribution at each direction. T4 survives
# with a fixed rank-four amplitude and cancels exactly in ranks one to three.
e, w = sphere(cfg['sky_nodes'], cfg['azimuths'])
x, y, z = e.T
T3, T4 = ((x+1j*y)**n for n in (3, 4))
T3, T4 = T3.real, T4.real
g = (143*z**4-66*z*z+3)/80
H = 1 + alpha*T4
v, P, R, U = moments(e, w, H)
assert max(np.max(abs(m)) for m in (v, P, R)) < tol
assert abs(w@(H*T4) - alpha*64/315) < tol
assert np.linalg.norm(U) > .01
az = np.asarray(cfg['ray_cosines'])
Z0, t0 = entry(cfg['event_Z'], cfg['event_eta'], az, depth)
table('D10-rays.csv', ['cosine', 'entry_Z', 'entry_eta'], zip(az, Z0, t0))
phases = np.linspace(0, cfg['phase_end'], cfg['phase_intervals']+1)
k = cfg['reference_mode']
rows = []
phase_err = 0.
for u in phases:
    Z, t = entry(0., u/k, z, depth)
    phase_err = max(phase_err, max(abs(k*(Z-z*t)+u*z)))
    F = H + T3*g*np.cos(k*(Z-z*t))/k
    assert np.min(F) > 0 and abs(w@F-1) < tol
    direct = k*(w@(F*T3))
    exact = 24*spherical_jn(7, u)/u**3 if u else 0.
    rows.append((u, direct, exact))
transport_err = max(abs(a-b) for _, a, b in rows)
assert phase_err < tol and transport_err < tol
table('D10-sky.csv', ['phase', 'tilted_kernel', 'bessel_kernel'], rows)

# A manufactured angular change or direction-dependent weight can move T4
# into rank three. Compare with exact first variations on the unit sphere.
def response(t):
    d = angular_map(e, t)
    assert np.max(abs(np.sum(d*d, axis=1)-1)) < tol
    change = 1 + alpha*(d[:, 0]+1j*d[:, 1])**4
    return np.array([w@(T3*f)/(w@f) for f in (change.real, np.exp(t*x)*H)])


step = cfg['mixing_step']
mix = (response(step)-response(-step))/(2*step)
# Tangential variation of T4 is 4*T3 - 4*x*T4. Take exact sky averages.
zeta = sp.symbols('zeta')
m33 = sp.integrate((1-zeta**2)**3/4, (zeta, -1, 1))
m34 = sp.integrate((1-zeta**2)**4/8, (zeta, -1, 1))
assert (m33, m34) == (sp.Rational(8, 35), sp.Rational(32, 315))
assert 4*(m33-m34) == 5*m34
target = alpha*(32/315)*np.array([5., 1.])
assert np.max(abs(mix-target)) < cfg['mixing_tolerance'], (mix, target)

# Dimensionless q=1/a, eta in units of H0^-1. Compare ordered operations on
# individual angular rays with those on the analytic projected kernel.
om, og, ok, ol = HISTORIES['flat']
assert ok == 0 and abs(om+og+ol-1) < tol
sol = solve_ivp(lambda t, a: np.sqrt(og + om*a + ol*a**4), (0, .5), [1.],
                rtol=2e-13, atol=2e-15, method='DOP853', dense_output=True)
assert sol.success
# Analytic derivatives via j_l' = l*j_l/u - j_(l+1). At phase one, K=24*j7/u^3.
j = [spherical_jn(l, 1) for l in range(7, 11)]
kernel = 24*np.array([j[0], 4*j[0]-j[1], 12*j[0]-9*j[1]+j[2],
                      24*j[0]-48*j[1]+15*j[2]-j[3]])
# Independent symbolic recurrence on each plane wave, with outermost letter left.
a, h, m, r, b, mu = sp.symbols('a h m r b mu', real=True)
expr = {'': sp.Integer(1)}
for n in range(1, 4):
    for word in words('TD', repeat=n):
        prev = expr[''.join(word[1:])]
        if word[0] == 'T':
            rate = h*sp.diff(prev, a)+(3*m*a**2/2+2*r*a**3)*sp.diff(prev, h)
            ans = a*(rate-sp.I*b*mu*prev)
        else:
            ans = sp.I*b*a*prev
        expr[''.join(word)] = sp.expand(ans)
operators = {key: sp.lambdify((a,h,m,r,b,mu), val, 'numpy') for key,val in expr.items()}
out = []
worst = 0.
for k in modes:
    q = 1/sol.sol(1/k)[0]
    dq = -np.sqrt(og*q**4 + om*q**3 + ol)
    qjet = np.array([q, dq, 1.5*om*q**2+2*og*q**3, (3*om*q+6*og*q**2)*dq])
    for word, func in operators.items():
        n = len(word)
        # Differentiate after sky integration using scalar derivative arrays.
        jet = kernel*(float(k)**np.arange(4)) + 0j
        for letter in word[::-1]:
            jet = product(qjet, np.r_[jet[1:], 0.] if letter == 'T' else 1j*k*jet)
        sky = w@(T3*T3*g*np.exp(-1j*z)*func(q, dq, om, og, k, z))
        err = abs(sky-jet[0])/k**n
        worst = max(worst, err)
        assert err < tol, (word, k, err)
        eps = 1/k
        peaks = abs(sky)*eps/np.array([1., k**2, k**3])
        if word == 'DDD':
            assert np.allclose(peaks/(q**3*kernel[0]*eps), [k**3, k, 1],
                               rtol=1e-10, atol=0)
        out.append([k, word or 'I', q, *peaks, err])
table('D10-ordered.csv', ['k', 'word', 'inverse_a', 'peak_original', 'peak_middle',
                          'peak_threshold', 'scaled_error'], out)
report = f"""D10 | v1.1.0-dev.2 | photon characteristics
PASS {cfg['envelope_cases']} scalar Taylor tests and three invalid monopole floors
PASS finite fourth moment, contraction {w@(H*T4):.10g}, lower moments vanish
PASS {len(phases)} phases, inlet phase error {phase_err:.4g}, kernel error {transport_err:.4g}
PASS angular and redshift mixing slopes {mix[0]:.9g}, {mix[1]:.9g}
PASS {len(out)} mode/word pairs, three amplitudes, largest scaled residual {worst:.4g}
D = longitudinal projected derivative. T = dust proper-time derivative. Outermost first.
Numerical peaks in H0 units. The angular mixing tests are manufactured maps.
The rotating geometry and the characteristic derivative bounds remain conditional.
"""
(root/'diagnostics/D10-checks.txt').write_text(report)
print(report)
