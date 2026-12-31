"""E1. Proper windows at matched D17 events. Run after D17 and D19."""
from pathlib import Path
import csv
import json
import sys

import numpy as np
from scipy.integrate import cumulative_simpson

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'functions'))
from flrw import HISTORIES
from plane import evolve
from plane_bounds import replay
from proper_window import resolve, snapshot


def config(name):
    return json.loads((root / f'config/{name}.json').read_text())


def peak(x):
    return float(np.max(abs(x)))


def table(name):
    return np.genfromtxt(root / f'outputs/{name}.csv', names=True, delimiter=',',
                         dtype=None, encoding='utf8')


def combine(records):
    return {name: np.stack([d[name] for d in records]) for name in records[0]}


cfg, match, win = map(config, ['d4', 'd17', 'e1'])
tol = win['tolerances']
low, order, high = win['quadrature_orders']
assert low < order < high
nx, nz, steps = cfg['runs']['reference']
eta, k = cfg['amplitude'], cfg['k']
tau = np.linspace(0, cfg['duration'], cfg['samples'])
m0, r0, lam = 3*HISTORIES['flat'][[0, 1, 3]]
L = 2*np.pi*np.array(win['wavelength_fractions'])/k
x = 2*np.pi*np.arange(win['centre_count'])/nx
assert (match['anchor'], nx, k, eta, len(x), len(tau)) == (0, 128, 4, .02, 32, 31)
assert np.array_equal(L, [np.pi/8, np.pi/4])
assert np.allclose(np.diff(tau), tau[1], rtol=0, atol=1e-15)


def check_window_domain():
    """Start with the flat anchor and invalidate one input at a time."""
    state = np.repeat(np.array([0., 0., 1., 1., 0., m0, r0, 0., 0., 0., 0.])[:, None], nx, axis=1)
    params = dict(data=state, centres=x[:2], widths=L, order=order, lam=lam)
    valid = resolve(**params)
    assert np.allclose(valid['r'], r0) and np.allclose(valid['h'], 1)

    def reject(**changes):
        with np.testing.assert_raises(ValueError):
            resolve(**{**params, **changes})

    for bad in (np.nan, np.inf, -np.inf):
        reject(order=bad)
        reject(widths=[L[0], bad])
        reject(centres=[x[0], bad])
        reject(lam=bad)
        field = np.zeros(nx)
        field[-1] = bad
        reject(energy_rate=field)
        reject(extra={'test_moment': field})
        for slot in (2, 6):
            broken = state.copy()
            broken[slot, -1] = bad
            reject(data=broken)
    reject(order=1)
    reject(order=3.5)
    reject(centres=[])
    reject(widths=[])
    reject(widths=[0.])
    reject(widths=[2*np.pi])
    zero = state.copy()
    zero[2:4] = 0
    reject(data=zero)
    dark = state.copy()
    dark[6] = 0
    reject(data=dark)
    # Finite input can still overflow the quadratic constraint terms.
    extreme = state.copy()
    extreme[4] = 1e160
    with np.errstate(over='ignore', invalid='ignore'):
        reject(data=extreme)


check_window_domain()
histories = table('D17-comparison')


def read_case(name):
    result = histories[histories['case'] == name]
    assert np.array_equal(result['tau'], tau)
    return result


# Exact FL control first. D3 is observationally degenerate in the retained
# stress components. D2 is deliberately homogeneous with signed shear.
for label in ('FL', 'D2_shear', 'D3'):
    fl = read_case(label)
    for row in fl:
        h, shear = row['h'], row['S']
        const = [row['A'], row['B'], h*(1+shear), h*(1-shear/2), 0,
                 row['m'], row['r'], 0, row['P']*row['r'], 0, -(1+row['q'])*h*h]
        d = resolve(np.repeat(np.array(const)[:, None], nx, axis=1), x[:2], L, order, lam)
        assert max(peak(d[key]) for key in ('time_gap', 'div_before', 'div_after',
                                            'pi_cov', 'B_rate_gap')) < tol['geometry']
        assert peak(d['S']-shear) < tol['geometry']
        assert peak(d['P']-row['P']) < tol['geometry']
        assert peak(d['volume']-np.exp(2*row['B'])*L[:, None]) < tol['geometry']
        assert peak(d['C_resolved']) < tol['homogeneous']
        if label != 'D2_shear':
            assert max(peak(d[key]) for key in ('S', 'FL_constraint', 'FL_rate')) < tol['homogeneous']
    if label == 'D2_shear':
        assert peak(fl['S']) > 1e-4
assert peak(table('D17-streaming')['max_abs_DDD_RT_over_Href3']) > 0


# Manufactured data, independent of the field equations. A relabelling of the
# circle must leave a proper window unchanged, even across the periodic seam.
def manufactured(distortion, centres):
    u = 2*np.pi*np.arange(nx)/nx
    z = u+distortion*np.sin(u)
    data = np.stack([np.log1p(distortion*np.cos(u)), .15*np.cos(z), 1+.2*np.sin(z),
                     1+.05*np.cos(z), -.15*np.sin(z), 1+.1*np.sin(z), 2+.3*np.cos(2*z),
                     .2*np.sin(2*z), .1*np.cos(z), np.cos(2*z), .1*np.sin(z)])
    return resolve(data, centres, L, order, lam)


distortion = .2
basis = manufactured(0., x+distortion*np.sin(x))
changed = manufactured(distortion, x)
relabelling = max(peak(basis[name]-changed[name]) for name in basis)
assert relabelling < tol['relabel']
assert peak(basis['pi_cov']) > 1e-5
for c in ('C', 'J'):
    assert peak(basis[c+'_resolved']-basis[c+'_mean']-basis[c+'_gap']) < tol['relabel']
for key in ('pi_check', 'iso_check', 'time_check', 'b_check', 'volume_check'):
    assert peak(basis[key]) < tol['relabel']


def solution(settings, amp):
    rows = []

    def observe(*args):
        rows.append(snapshot(*args, m0))

    raw = evolve(match['anchor'], k, amp, tau[-1], len(tau), settings, observe)
    assert peak(raw[:, 7:9]) < cfg['constraint_limit']
    return np.array(rows)


def filtered(values, n=order):
    return combine([resolve(row, x, L, n, lam) for row in values])


def second_formulation():
    # Independent D18 constrained integration. Recover the stretches from
    # integrated shear, and b from (exp(B)b)'=exp(B)j/2. No D4 frames reused.
    ns = win['replay_substeps']
    assert ns > 0 and ns % 2 == 0
    times = np.linspace(0, tau[-1], ns*(len(tau)-1)+1)
    fields, errors, sky = replay([m0, r0, lam], eta, k, times, nx, nz,
                                 config('d18')['integrator_tolerance'])
    assert peak(errors) < match['spatial_tolerance'] and np.min(sky) > 0
    h, S, P, v, _, q, _, N, r = fields.transpose(1, 0, 2)

    def integral(f):
        return cumulative_simpson(f, x=times, axis=0, initial=0)

    s = h*S
    A, B = N+integral(s), N-integral(s)/2
    X, Y, j, a = h+s, h-s/2, r*v, r*P
    b = np.exp(-B)*integral(np.exp(B)*j/2)
    freq = 1j*np.fft.rfftfreq(nx, 1/nx)
    freq[-1] = 0
    dp = np.exp(-A)*np.fft.irfft(freq*np.fft.rfft(a+r/3))
    jt = -dp-3*b*a-2*(X+Y)*j
    return filtered(np.stack([A, B, X, Y, b, m0*np.exp(-3*N), r, j, a, jt,
                              -(1+q)*h*h], axis=1)[::ns])


fine = solution(cfg['runs']['reference'], eta)
d = filtered(fine)
assert all(np.isfinite(field).all() for field in d.values())
original = table('D19-views').reshape(len(tau), len(x))
assert peak(fine[:, 8, :len(x)]/fine[:, 6, :len(x)]-original['P']) < tol['geometry']
assert peak(fine[:, 7, :len(x)]/fine[:, 6, :len(x)]-original['v']) < tol['geometry']
for key in ('b_check', 'volume_check'):
    assert peak(d[key]) < tol['geometry']
for key in ('pi_check', 'gradient_check', 'iso_check'):
    assert peak(d[key]) < tol['divergence_identity']
assert peak(d['time_check']) < tol['time_identity']
scale_term = -d['X']*d['scale_j']
assert peak(d['time_gap']-scale_term-d['time_remainder']) < tol['time_identity']
# Differentiate re-integrated fluxes at nearby widths. These auxiliary offsets
# check the local endpoint formula, independently of the time differentiation.
delta = win['log_width_step']
offsets = np.array([-2., -1., 1., 2.])
perturbed = np.ravel(L[:, None]*np.exp(delta*offsets))
probe = np.stack([resolve(row, x, perturbed, order, lam)['j'] for row in fine])
probe = probe.reshape(len(tau), len(L), len(offsets), len(x))
scale_diff = np.einsum('tnsx,s->tnx', probe, [1., -8., 8., -1.])/(12*delta)
scale_error = peak(scale_diff-d['scale_j'])
assert scale_error < tol['scale_difference']
d['rate_gap'] = d['rate']-d['naive_rate']
d['after_scale'] = d['rate_gap']-scale_term
assert peak(d['after_scale']) < 1e-6*peak(d['rate_gap'])
assert peak(d['after_scale']-d['time_remainder']+d['pi_cov']+
            d['iso_gap']+d['transport_cov']) < tol['flux_balance']
balance = peak(d['rate']-d['naive_rate']-d['predicted_gap'])
assert balance < tol['flux_balance']
for prefix in ('C', 'J'):
    defect = d[prefix+'_resolved']-d[prefix+'_mean']-d[prefix+'_gap']
    assert peak(defect) < tol['constraint_identity']
    assert peak(d[prefix+'_mean']) < cfg['constraint_limit']

# Analytic response at the uniform anchor. Keep proper widths fixed as the
# dust expands. The initial stress and the rate of the dipole are attenuated.
A0 = r0*2*eta/15
y = k*L[:, None]/2
sigma = np.sinc(y/np.pi)
assert peak(d['a'][0]-sigma*A0*np.cos(k*x)) < tol['geometry']
assert peak(d['rate'][0]-sigma*k*A0*np.sin(k*x)) < tol['geometry']
assert peak(d['pi_cov'][0]) < tol['divergence_identity']
assert peak(d['pi_cov'][:, :, [0, 16]]) < tol['divergence_identity']
assert np.min(d['pi_cov'][10, :, 4]*-1) > 1e-17
assert peak(d['pi_cov']+d['pi_cov'][:, :, -np.arange(len(x))]) < tol['divergence_identity']


def difference(values, offsets, degree):
    offsets = np.array(offsets)
    target = np.eye(len(offsets))[degree]*(2 if degree == 2 else 1)
    weights = np.linalg.solve(np.vander(offsets, increasing=True).T, target)
    blocks = np.lib.stride_tricks.sliding_window_view(values, len(offsets), axis=0)
    return blocks@weights/tau[1]**degree


onset = k*A0**2/8*(np.sinc(2*y/np.pi)-sigma**2)*np.sin(2*k*x)
time_slope = k*A0*(sigma-np.cos(y))*np.sin(k*x)
onset_est = difference(d['pi_cov'], range(6), 2)[0]/2
slope_est = difference(d['time_gap'], range(7), 1)[0]
onset_err = max(peak(u-v)/peak(v) for u, v in zip(onset_est, onset))
slope_err = max(peak(u-v)/peak(v) for u, v in zip(slope_est, time_slope))
assert max(onset_err, slope_err) < tol['onset_relative']
fd = difference(d['j'], range(-4, 5), 1)
fd_error = peak(fd-d['rate'][4:-4])
assert fd_error < tol['flux_difference']

# Test the expected orders on a second amplitude. A pair is not a theorem.
half = filtered(solution(cfg['runs']['reference'], eta/2))
ratios = {}
for key, power in [('pi_cov', 2), ('time_gap', 1), ('time_remainder', 2)]:
    ratios[key] = peak(d[key])/peak(half[key])
    assert abs(ratios[key]/2**power-1) < tol['amplitude_relative']

comparisons = [('base', filtered(solution(cfg['runs']['base'], eta))),
               (f'order_{low}', filtered(fine, low)), (f'order_{high}', filtered(fine, high)),
               ('D18', second_formulation())]
with (root/'diagnostics/E1-resolution.csv').open('w', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    columns = ['P', 'grad_P', 'S', 'v', 'pi_cov', 'time_gap', 'rate', 'C_gap', 'J_gap', 'scale_j', 'time_remainder']
    out.writerow(['replay', 'width', *columns])
    for name, other in comparisons:
        for i, width in enumerate(L):
            errors = [peak(d[k][:, i]-other[k][:, i]) for k in columns]
            assert max(errors) < tol['resolved_fields']
            assert errors[4] < tol['pi_refinement']
            assert max(errors[5], errors[9]) < tol['time_refinement']
            assert errors[10] < tol['pi_refinement']
            out.writerow([name, width, *errors])

for i, name in enumerate(('quarter', 'half')):
    with (root/f'outputs/E1-{name}.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        columns = [key for key in d if not key.endswith('_check')]
        out.writerow(['tau', 'L', 'site', 'x', *columns])
        for t, duration in enumerate(tau):
            for j, location in enumerate(x):
                out.writerow([duration, L[i], j, location, *[d[key][t, i, j] for key in columns]])

report = [
    'E1 | Fixed proper widths in H_ref units, D4 present reference, 31 times and 32 centres',
    'FL preserved, homogeneous D2 shear retained, D3 higher moment hidden by FL stress',
    f'Peak manufactured relabelling difference {relabelling:.6g}',
    f'Direct divergence minus covariance identity, peak residual {peak(d["pi_check"]):.6g}',
    f'Time identity residual {peak(d["time_check"]):.6g}, flux balance residual {balance:.6g}',
    f'Independent log-width derivative difference {scale_error:.6g}',
    f'Nine-sample interior flux-rate difference {fd_error:.6g}',
    f'Relative onset errors, stress and time terms {onset_err:.6g} {slope_err:.6g}',
    f'Full / half amplitude peak ratios (stress, time, remainder) {ratios["pi_cov"]:.7g} {ratios["time_gap"]:.7g} {ratios["time_remainder"]:.7g}',
    'Peak absolute values over sampled centres and times, quarter then half wavelength'
]
for key in ('P', 'S', 'v', 'grad_P', 'P_ratio_bias', 'div_before', 'pi_cov', 'iso_gap',
            'time_gap', 'transport_cov', 'scale_j', 'time_remainder', 'rate', 'rate_gap', 'after_scale', 'C_mean', 'C_gap',
            'J_mean', 'J_gap', 'B_rate_gap', 'FL_constraint', 'FL_rate'):
    report.append(key+' '+' '.join(f'{peak(d[key][:, i]):.8g}' for i in range(2)))
report += ['Covariance corrections to the constraints are below the raw residuals.',
           'No closed effective dynamics or regional almost-EGS certification follows.']
(root/'diagnostics/E1-checks.txt').write_text('\n'.join(report)+'\n')
print('\n'.join(report))
