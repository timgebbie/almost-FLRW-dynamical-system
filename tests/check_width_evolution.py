"""E3. Initial-only forecasts, differentiated balances and two paired controls."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from flrw import HISTORIES
from plane import evolve
from proper_window import resolve, snapshot
from width_evolution import forecast, lift, width_curvature
from window_prediction import corrections, single


def config(name):
    return json.loads((root/f'config/{name}.json').read_text())


def peak(x):
    return float(np.max(abs(x)))


def write(path, rows):
    with (root/path).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


d4, e1, e2, e3 = map(config, ('d4', 'e1', 'e2', 'e3'))
tol = e3['tolerances']
m0, r0, lam = densities = 3*HISTORIES['flat'][[0, 1, 3]]
L = np.array(e1['wavelength_fractions'])*2*np.pi/d4['k']
h = e2['log_width_step']
step = e3['width_check_step']
order = e1['quadrature_orders'][1]
hs = e2['Hstar_over_Href']
k, a, c = e2['paired_mode'], e2['dipole_brightness'], e3['quadrupole_brightness']
n = e2['centres']
x = np.arange(n)*2*np.pi/n
grid = list(d4['runs']['reference'])
grid[2] *= e2['time_refinement']
times = np.linspace(0, e3['interval'], e3['samples'])
assert np.allclose(k*L, [2*np.pi, 4*np.pi]) and k <= e3['band_limit'] < 2*k
assert e2['anchor'] == 0 and grid[0] % n == 0
offsets = np.array([0., -1., -.5, .5, 1.])
probe = (L*np.exp(h*offsets[:, None])).ravel()
small = (L*np.exp(step*offsets[:, None])).ravel()


def initial_fields(name):
    """Truth only. These functions are never passed to the D18 forecast."""
    def data(u, z, dust, energy, cosmological):
        dipole, quad, expansion = 0., 0., np.ones_like(u)
        if name in e2['profiles']:
            k1, k2, a1, a2 = e2['profiles'][name]
            quad = a1*np.cos(k1*u)+a2*np.sin(k2*u)
        elif name.startswith('dipole'):
            sign = 1 if name.endswith('+') else -1
            dipole = sign*a*np.cos(k*u)
            expansion += sign*a*energy/(6*k)*np.sin(k*u)
        elif name.startswith('stress'):
            quad = (1 if name.endswith('+') else -1)*c*np.cos(k*u)
        else:
            assert name == 'FL'
        return (expansion, expansion, 3*expansion**2-energy-cosmological,
                1+dipole*z+quad*(3*z*z-1)/2)
    return data


def reference(name, settings, t):
    data = initial_fields(name)
    u = np.arange(settings[0])*2*np.pi/settings[0]
    dust = data(u, 0., *densities)[2]
    rows = []

    def observe(*args):
        rows.append(snapshot(*args, dust))

    fields = evolve(0, 0, 0, t[-1], len(t), settings, observe, initial_data=data)
    assert fields[:, 0].min() > hs and peak(fields[:, 7:9]) < tol['constraint']
    return np.stack(rows)


def derivative(f, t, order=1):
    # Nine times. One-sided stencils at both ends. Used only for evaluation.
    out = []
    for i in range(len(t)):
        j = min(max(0, i-4), len(t)-9)
        v = np.vander(np.arange(j, j+9)-i, increasing=True)
        w = np.linalg.solve(v.T, np.eye(9)[order]*(2 if order == 2 else 1))
        out.append(np.einsum('t,t...->...', w, f[j:j+9]-f[i])/(t[1]-t[0])**order)
    return np.stack(out)


def slope(f, delta):
    # First dimension is the two central lengths and their four neighbours.
    f = f.reshape(5, 2, -1)
    return (f[1]-8*f[2]+8*f[3]-f[4])/(6*delta)


def measurements(anchor, log_step, pressure=False):
    # Only initial integrals. No original endpoint values or analytic slopes.
    widths = (L*np.exp(log_step*offsets[:, None])).ravel()
    z = resolve(anchor, x, widths, order, lam)
    return (z['j'][:2].copy(), z['a'][:2].copy(), slope(z['j'], log_step),
            slope(z['a'], log_step) if pressure else None)


def predict(inputs, t, settings):
    seed = lift(r0, L, e3['band_limit'], tol['projection_zero'], *inputs)
    rows, residual = forecast(seed, densities, settings, t, config('d18')['integrator_tolerance'])
    assert residual < tol['constraint']
    return rows, residual


def evaluate(rows, t, comparison=False):
    # All evolution is finished before these histories are scored.
    records = []
    for raw in rows:
        d = resolve(raw, x, probe if comparison else L, order, lam)
        get = lambda key: d[key][:2]
        Y = (3*get('h')-get('X'))/2
        f = {name: get(name) for name in ('j', 'v', 'rate', 'scale_j', 'C_resolved',
                                          'J_resolved', 'C_gap', 'J_gap', 'B_rate_gap')}
        f['area'] = .5*np.log(get('volume')/L[:, None])
        f['area_rate'] = Y+get('B_rate_gap')
        f['X'], f['Y'], f['P'] = get('X'), Y, get('P')
        if comparison:
            A = raw[0, ::raw.shape[1]//n]
            single_rate = single(A, get('X'), Y, get('b'), get('r'), get('a'),
                                 get('j'), get('m'), lam)[0]
            area = .5*np.log(d['volume']/probe[:, None])
            dj, _ = corrections(get('X'), h, d['j'][2:].reshape(4, 2, n),
                                area[2:].reshape(4, 2, n))
            f['single'], f['near'] = single_rate, single_rate+dj[2]
        records.append(f)
    out = {key: np.stack([r[key] for r in records]) for key in records[0]}
    out['Tv'] = derivative(out['v'], t)/hs
    out['Gdot'] = derivative(out['scale_j'], t)
    return out


def balance(rows, true):
    """Offline checks at seven times. No observations here enter the forecast."""
    errors = []
    for i in range(0, len(times), 10):
        raw = rows[i]
        d = resolve(raw, x, small, order, lam)
        A = raw[0, ::raw.shape[1]//n]
        G = d['scale_j'][:2]
        volume_slope = slope(np.log(d['volume']), step)
        second = width_curvature(A, L, d['b'][:2], d['j'][:2], G, volume_slope)
        Q = d['time_remainder']-d['transport_cov']-d['pi_cov']-d['iso_gap']
        rhs = (slope(d['naive_rate'], step)-slope(d['X'], step)*G
               -d['X'][:2]*second+slope(Q, step))
        errors.append([peak(second-slope(d['scale_j'], step)),
                       peak(true['Gdot'][i]-rhs), peak(rhs-slope(d['rate'], step))])
    return np.max(errors, axis=0)


results, history, verification, refinement = [], [], [], []
inputs = {}
held = {}
for name in ['FL', 'dipole+', 'dipole-', 'A', 'B', 'stress+', 'stress-']:
    raw = reference(name, grid, times)
    # Freeze the forecast data at the initial event. Each forecast evolves unaided.
    inputs[name] = measurements(raw[0], h)
    predicted, residual = predict(inputs[name], times, grid[:2])
    trial = evaluate(predicted, times)
    true = evaluate(raw, times, True)
    errors = balance(raw, true)
    print(name, 'width curvature, G time balance, rate width balance', errors, flush=True)
    assert max(errors) < tol['width_balance']
    if name.startswith(('stress', 'dipole')):
        held[name] = true
    candidates = [('flux', trial, residual)]
    if name.startswith('stress'):
        # A control to isolate the first omitted term. No later pressure supplied.
        control, res = predict(measurements(raw[0], h, True), times, grid[:2])
        candidates.append(('flux_pressure', evaluate(control, times), res))
    # Repeat on the D4 refinement at matched events. Forecasts still receive
    # only the original measurements. Refine the initial width step separately.
    if name in ('dipole+', 'A', 'B', 'stress+'):
        every = e3['refinement_stride']
        fine_t = times[::every]
        fine = evaluate(reference(name, e2['replay'], fine_t), fine_t)
        extra = name == 'stress+'
        lifted = measurements(raw[0], h, extra)
        replay_rows, _ = predict(lifted, fine_t, e2['replay'][:2])
        refined = evaluate(replay_rows, fine_t)
        pred0 = candidates[-1][1]
        check = dict(case=name, method=candidates[-1][0])
        for field in ('rate', 'scale_j', 'j', 'area', 'C_resolved', 'J_resolved'):
            check['truth_'+field] = peak(fine[field]-true[field][::every])
            check['replay_'+field] = peak(refined[field]-pred0[field][::every])
        assert max(check['truth_rate'], check['replay_rate']) < tol['refinement']
        if name in ('dipole+', 'stress+'):
            reduced, _ = predict(measurements(raw[0], h/2, extra), fine_t, grid[:2])
            small_rate = evaluate(reduced, fine_t)['rate']
            target = true['rate'][::every]
            check['full_step'] = peak(pred0['rate'][::every]-target)
            check['half_step'] = peak(small_rate-target)
            check['gain'] = check['full_step']/check['half_step']
            assert 14 < check['gain'] < 18
        else:
            check.update(full_step='', half_step='', gain='')
        refinement.append(check)
    for method, pred, constraint in candidates:
        error = {key: pred[key]-true[key] for key in ('j', 'rate', 'scale_j', 'Gdot', 'Tv',
                  'area', 'area_rate', 'C_resolved', 'J_resolved', 'C_gap', 'J_gap')}
        for i, width in enumerate(L):
            values = {key: peak(f[:, i]) for key, f in error.items()}
            row = dict(case=name, method=method, L=width,
                       E2_single=peak(true['rate'][:, i]-true['single'][:, i]),
                       E2_near=peak(true['rate'][:, i]-true['near'][:, i]),
                       **values, forecast_constraints=constraint,
                       raw_C=peak(true['C_resolved'][:, i]), raw_J=peak(true['J_resolved'][:, i]),
                       correction_C=peak(true['C_gap'][:, i]), correction_J=peak(true['J_gap'][:, i]))
            results.append(row)
            for it, tau in enumerate(times):
                fields = {key: peak(f[it, i]) for key, f in error.items()}
                signed = {key+'_ref': true[key][it, i, 1] for key in ('j', 'scale_j', 'Tv')}
                signed.update({key+'_pred': pred[key][it, i, 1] for key in ('j', 'scale_j', 'Tv')})
                history.append(dict(case=name, method=method, L=width, tau=tau, **signed, **fields))
            print(name, method, i, 'flux, rate, Tv, area', *(values[key] for key in
                  ('j', 'rate', 'Tv', 'area')), flush=True)
            assert max(values['C_resolved'], values['J_resolved']) < tol['constraint']
            if name.startswith('stress') and method == 'flux':
                assert values['rate'] > 1e-8 and values['Tv'] > .001
            else:
                for key, test in [('j', 'flux'), ('rate', 'rate'), ('Tv', 'dipole_T'),
                                  ('area', 'area'), ('area_rate', 'area')]:
                    assert values[key] < tol[test]
    verification.append(dict(case=name, curvature=errors[0], G_time=errors[1],
                             G_width=errors[2], reference_check=max(peak(true['C_resolved']),
                                                                   peak(true['J_resolved']))))

# Initial degeneracy plus analytic obstruction. At these widths the stress
# mode is hidden even with the exact initial flux response.
matched = max(peak(u-v) for u, v in zip(inputs['stress+'][:3], inputs['stress-'][:3]))
assert matched < 1e-17
assert peak(inputs['dipole+'][2]-inputs['dipole-'][2]) > 1e-6
s0 = 2*r0*c/15
analytic = k*s0*np.sin(k*x)*np.cos(k*L[:, None]/2)
for sign, label in [(1, 'stress+'), (-1, 'stress-')]:
    f = held[label]
    assert max(peak(f[key][0]) for key in ('j', 'rate', 'scale_j')) < 1e-17
    # Preserve coarse-grid errors and refine only the one-sided onset estimate.
    coarse_first = peak(f['Gdot'][0]-sign*analytic)/peak(analytic)
    coarse_second = peak(derivative(f['j'], times, 2)[0]+2*sign*analytic)/peak(analytic)/2
    t0 = times[:9]/e3['onset_refinement']
    f = evaluate(reference(label, [*grid[:2], 128], t0), t0)
    first = peak(f['Gdot'][0]-sign*analytic)/peak(analytic)
    second = peak(derivative(f['j'], t0, 2)[0]+2*sign*analytic)/peak(analytic)/2
    print(label, 'relative onset', first, second)
    assert first < coarse_first and second < coarse_second
    for row in verification:
        if row['case']==label:
            row.update(coarse_G=coarse_first, coarse_j=coarse_second, refined_G=first, refined_j=second)
    for width in L:
        left, right = [r for r in results if r['case']==label and r['L']==width]
        assert left['rate'] > tol['minimum_gain']*right['rate']
        assert left['Tv'] > tol['minimum_gain']*right['Tv']
    assert first < tol['initial_rate'] and second < tol['second_time']
    assert peak(derivative(f['v'], t0, 2)[0]+2*sign*analytic/r0) < 1e-6

for row in verification:
    for key in ('coarse_G', 'coarse_j', 'refined_G', 'refined_j'):
        row.setdefault(key, '')
write('diagnostics/E3-refinement.csv', refinement)
write('outputs/E3-histories.csv', history)
write('diagnostics/E3-scores.csv', results)
write('diagnostics/E3-balance.csv', verification)
lines = ['E3 | Initial-only prediction in the constrained D4 plane class',
         f'Peak difference of enlarged initial observations in stress pair {matched:.6g}',
         f'Absolute initial width-response rate at a quadrupole node {k*s0:.9g}',
         f'Absolute initial flux second derivative at a node {2*k*s0:.9g}',
         f'Absolute initial TT v at a node in H_star units {2*k*s0/r0/hs**2:.9g}',
         'E2 columns score instantaneous rates with fresh data. E3 replays receive initial data only.',
         'Independent time differences and width identities are scoring checks.',
         'The extra initial pressure observation is a control. No resolved closure is inferred.']
(root/'diagnostics/E3-checks.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines))
