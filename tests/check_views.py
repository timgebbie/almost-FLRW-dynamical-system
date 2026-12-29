"""D19. Recover the signed fields behind the linked views after D9 and D17."""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import sympy as sp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'functions'))
from flrw import HISTORIES, exact
from state_comparison import plane_state
from plane_bounds import replay


def config(key):
    return json.loads((root / f'config/{key}.json').read_text())


def table(name):
    return np.genfromtxt(root / f'outputs/{name}.csv', names=True, delimiter=',',
                         dtype=None, encoding='utf8')


def peak(x):
    return float(np.max(abs(x)))


def history(key):
    subset = histories[histories['case'] == key]
    assert np.array_equal(subset['tau'], tau)
    return subset


cfg, match = config('d4'), config('d17')
k, eta = cfg['k'], cfg['amplitude']
nx, nz, nt = cfg['runs']['reference']
tau = np.linspace(0, cfg['duration'], cfg['samples'])
tol = match['initial_tolerance']
assert (match['anchor'], k, eta, nx, nz, nt, len(tau), tau[-1]) == (0, 4, .02, 128, 32, 480, 31, .6)
x = 2*np.pi*np.arange(nx)/nx
period = nx//k
histories = table('D17-comparison')
fl = history('FL')
bg = HISTORIES['flat']
omega = exact(fl['N'], bg)
assert peak(omega.sum(axis=1)-1) < tol and not np.any(omega[:, 2])
assert peak(omega[:, 1]-fl['r']/(3*fl['h']**2)) < tol
densities = 3*bg[[0, 1, 3]]
r0 = densities[1]

# Match four oriented worldlines. A reflection preserves the display
# coordinates but reverses the dipole and the longitudinal gradient.
d, rates = plane_state(match['anchor'], k, eta, tau, (nx, nz, nt))
for key, index in [('crest', 0), ('node1', 8), ('trough', 16), ('node2', 24)]:
    ref = history('D4_'+key)
    for var in ('h', 'S', 'P', 'r', 'v', 'grad_P', 'K', 'C', 'J'):
        assert peak(ref[var]-d[var][:, index]) < tol
for var in ('h', 'S', 'P', 'r', 'v', 'grad_P'):
    parity = -1 if var in ('v', 'grad_P') else 1
    assert peak(d[var]-parity*d[var][:, (-np.arange(nx)) % nx]) < tol
    assert peak(d[var]-np.roll(d[var], period, axis=1)) < tol

# The two extrema saturate the initial component bound, the two nodes
# the spatial derivative bound. No single point witnesses both.
P0 = 2*eta/15
P = P0*np.cos(k*x)
assert peak(d['P'][0]-P) < tol and peak(d['S'][0]) < tol
assert peak(d['grad_P'][0]+k*P0*np.sin(k*x)) < tol
assert peak(rates['ds'][0]-r0*P) < tol and peak(rates['dv'][0]+d['grad_P'][0]) < tol
assert peak(d['E'][0]+r0*P/2) < tol
assert peak(abs(d['P'][0, [0, 16]])-P0) < tol
assert peak(rates['dv'][0, [8, 24]]-[k*P0, -k*P0]) < tol
assert peak(d['grad_P'][0, [0, 16]]) < tol
assert peak(d['P'][0, [8, 24]]) < tol

fraction = d['r']/(3*d['h']**2)
offset = fraction-omega[:, 1, None]
balance = (d['m']+densities[2])/(3*d['h']**2)+fraction+d['K']+d['S']**2/4-1
assert max(map(peak, (balance, d['C'], d['J']))) < cfg['constraint_limit']
assert peak(offset[0]) < tol
for j, sign, case in [(0, 1, 'D2_plus'), (16, -1, 'D2_minus')]:
    other = history(case)
    assert abs(other['P'][0]-d['P'][0, j]) < tol
    assert sign*(other['P'][-1]-d['P'][-1, j]) > 1e-3
    assert np.all(sign*d['S'][1:, j] > 0) and np.all(sign*offset[1:, j] < 0)

# Different formulation, same physical events and grid. Compare before display scaling.
second, errors, sky = replay(densities, eta, k, tau, nx, nz, config('d18')['integrator_tolerance'])
assert np.min(sky) > 0 and peak(errors) < match['spatial_tolerance']
delta = second[:, 8]/(3*second[:, 0]**2)-omega[:, 1, None]
error = peak(offset-delta)
assert error < tol
for i, var in enumerate(('h', 'S', 'P')):
    assert peak(second[:, i]-d[var]) < match['spatial_tolerance']

# Independent symbolic check using D18 principal expansion rates X,Y.
# g = D_1 j. Initially j and g vanish everywhere, so g' = -r D_1^2 P.
# The pressure rate is left arbitrary and must drop out at the anchor.
X, Y, m, r, p, j, b, g, lam, dp, a, lap = sp.symbols('X Y m r p j b g lam dp a lap')
theta = X+2*Y
field_rates = {
    X: -X**2+Y**2-b**2-m/2+p-r, Y: (-3*Y**2+b**2-p+lam)/2, m: -theta*m,
    r: -g-2*b*j-theta*r-X*p-Y*(r-p), p: dp, b: j/2-b*Y, g: -r*lap
}
initial = {X: 1, Y: 1, p: r*(sp.Rational(1, 3)+a), b: 0, j: 0, g: 0, lam: 3-m-r}


def derivative(expr):
    return sum(sp.diff(expr, name)*value for name, value in field_rates.items())


first = derivative(3*r/theta**2)
second_at_anchor = derivative(first).subs(initial)
assert sp.diff(first.subs(initial), a).expand() == 0
assert dp not in second_at_anchor.expand().free_symbols
departure = second_at_anchor-second_at_anchor.subs({a: 0, lap: 0})
assert sp.expand(departure-r*(lap-3*r*a*a/2)/3) == 0
acceleration = (r0/3)*(-k*k*P-1.5*r0*P**2)
# Order-four one-sided difference from the first six stored proper times.
weights = np.array([45, -154, 214, -156, 61, -10])/12
assert peak(weights@np.vander(np.arange(6.), increasing=True)-[0, 0, 2, 0, 0, 0]) < 1e-10
err_rate = peak(weights@offset[:6]/tau[1]**2-acceleration)
assert err_rate < match['matching_tolerance']

# D3 and D9 guard against reading radiation regularity off a geometric match.
for key in ('h', 'S', 'r', 'P', 'K', 'E', 'v'):
    assert peak(history('D3')[key]-fl[key]) < tol
control = table('D9-scaling')
assert np.all(np.diff(control['k']) > 0) and np.all(np.diff(control['D3_original']) > 0)
assert np.ptp(control['D3_original']/control['k']**2) < tol

# Retain the full period so both nodes and the omitted signed data are available.
with (root / 'outputs/D19-views.csv').open('w', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow('tau site x h P S Omega_r Delta_Omega_r v grad_P K'.split())
    for i, t in enumerate(tau):
        for j in range(period):
            out.writerow([t, j, x[j], d['h'][i, j], d['P'][i, j], d['S'][i, j],
                          fraction[i, j], offset[i, j], d['v'][i, j],
                          d['grad_P'][i, j], d['K'][i, j]])

report = [
    'D19 | Fixed resolution, present anchor, signed components before plotting',
    f'{len(tau)} proper times, {nx} sites, {period} sites per period, 17 tracks on the mesh',
    'D17 signed histories, extrema, nodes, translation and reflection passed',
    f'Initial P extrema +/-{P0:.9g}, Frobenius norm there {np.sqrt(1.5)*P0:.9g}',
    f'Initial dS/dtau at extrema +/-{r0*P0:.9g}, dv/dtau at nodes +/-{k*P0:.9g}',
    'D18 principal rates give the exact initial fraction identity including shear work',
    f'Initial fraction accelerations at extrema {acceleration[0]:.9g}, {acceleration[16]:.9g}',
    f'Peak absolute error in six-sample acceleration check {err_rate:.5g}',
    f'Final fraction offsets {offset[-1, 0]:.9g}, {offset[-1, 16]:.9g}',
    f'Peak density constraint residual {peak(balance):.5g}',
    f'Peak fraction difference against D18 replay {error:.5g}',
    'D2 matched initial stress separates. D3 FL geometry coexists with D9 derivative growth.',
    'No inferred epsilon, stability boundary, rotating solution or scale flow.'
]
(root / 'diagnostics/D19-checks.txt').write_text('\n'.join(report)+'\n')
print('\n'.join(report))
