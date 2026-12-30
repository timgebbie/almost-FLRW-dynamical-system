"""E2. Compare instantaneous resolved predictors with withheld D4 evolution."""
from pathlib import Path
import csv
import json
import sys
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from flrw import HISTORIES
from plane import evolve
from proper_window import resolve, snapshot
from window_prediction import single, corrections, diagnostic_norms, join_halves


def config(name):
    return json.loads((root/f'config/{name}.json').read_text())


def peak(f):
    return float(np.max(np.abs(f)))


def write(path, rows):
    with (root/path).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


d4, e1, cfg = map(config, ('d4', 'e1', 'e2'))
tol = cfg['tolerances']
anchor, hs, step = cfg['anchor'], cfg['Hstar_over_Href'], cfg['log_width_step']
assert anchor == config('d17')['anchor'] == 0 and 0 < hs < 1
m0, r0, lam = 3*HISTORIES['flat'][[0, 1, 3]]
L = np.array(e1['wavelength_fractions'])*2*np.pi/d4['k']
assert np.array_equal(L, [np.pi/8, np.pi/4])
offsets = np.array([0., -1., -.5, .5, 1.])
lengths = L[None, :]*np.exp(step*offsets[:, None])
order = e1['quadrature_orders'][1]
reference = list(d4['runs']['reference'])
reference[2] *= cfg['time_refinement']
centres = cfg['centres']
assert cfg['replay_centres'] == 2*centres and centres % 2 == 0
with (root/'diagnostics/D18-inventory.csv').open() as f:
    inventory = list(csv.DictReader(f))
assert len(inventory) == 62 and len([e for e in inventory if e['condition']=='O(eps)']) == 45


def sample(x, raw, extra):
    # The comparison script has the underlying solution. Only the positional
    # arguments passed to single() and corrections() are visible to the predictor.
    res = resolve(raw, x, lengths.ravel(), order, lam, extra=extra)

    def block(key):
        return res[key].reshape(*lengths.shape, len(x))

    stretch = raw[0, ::len(raw[0])//len(x)]
    X, Y = block('X')[0], (3*block('h')[0]-block('X')[0])/2
    # Z/L = 1/<exp(-2 B)>_L. Remove the common expansion before forming
    # small differences. Check against the independently integrated volume.
    area = raw[1].mean()-np.log1p(block('area_delta'))/2
    assert peak(area-np.log(block('volume')/lengths[..., None])/2) < tol['pair_fields']
    flux = block('j')
    rate, C, J = single(stretch, X, Y, block('b')[0], block('r')[0],
                        block('a')[0], flux[0], block('m')[0], lam)
    dj, dB = corrections(X, step, flux[1:], area[1:])
    # Only now score with the withheld endpoint reference.
    truth = block('rate')[0]
    delta = truth-rate
    area_gap = block('B_rate_gap')[0]
    errors = dict(base=delta, outer=delta-dj[0], inner=delta-dj[1],
                  improved=delta-dj[2], area_base=area_gap,
                  area_improved=area_gap-dB[2], C=C, J=J)
    state = dict(X=X, Y=Y, B=area[0], j=flux[0], r=block('r')[0],
                 stress=block('a')[0], m=block('m')[0], b=block('b')[0],
                 oct=block('oct')[0], fourth=block('fourth')[0])
    target = dict(truth=truth, prediction=rate+dj[2], single=rate,
                  shift=dj[2], scale_truth=-X*block('scale_j')[0],
                  area_rate=Y+area_gap, spatial=rate-block('naive_rate')[0],
                  C_input=block('C_mean')[0], J_input=block('J_mean')[0],
                  C_corr=block('C_gap')[0], J_corr=block('J_gap')[0])
    joined = join_halves(stretch, L[0], block('volume')[0, 0], flux[0, 0])
    return dict(**state, **target, **errors, A=stretch, joined=joined-flux[0, 1])


def run(initial, settings, n, count, duration, limited=False):
    nx = settings[0]
    assert nx % n == 0
    x = np.arange(n)*2*np.pi/n
    dust = initial(np.arange(nx)*2*np.pi/nx, np.zeros((1, 1)), m0, r0, lam)[2]
    samples = []

    def observe(y, D, W, z, energy, rhs):
        raw = snapshot(y, D, W, z, energy, rhs, dust)
        # The ranks are physical, without normalising before averaging.
        fourth = (z[:, 0]**4-6*z[:, 0]**2/7+3/35)*W[0]
        extra = dict(oct=energy*(W[3]@y[4:]), fourth=energy*(fourth@y[4:]))
        extra['area_delta'] = np.expm1(-2*(raw[1]-raw[1].mean()))
        if limited and samples:
            small = resolve(raw, x, L, order, lam)
            samples.append(dict(j=small['j']))
        else:
            samples.append(sample(x, raw, extra))

    raw = evolve(anchor, 0, 0, duration, count, settings, observe, initial_data=initial)
    assert peak(raw[:, 7:9]) < tol['constraint'] and raw[:, 0].min() > hs
    assert raw[:, 10].min() > 0 and raw[:, 9].min() > 0
    if limited:
        return samples[0], np.stack([d['j'] for d in samples])
    outputs = {key: np.stack([d[key] for d in samples]) for key in samples[0]}
    assert all(np.isfinite(v).all() for v in outputs.values())
    return outputs


def time_difference(f, dt):
    """Nine-point derivative including one-sided stencils at interval ends."""
    result = np.empty_like(f)
    for i in range(len(f)):
        left = min(max(i-4, 0), len(f)-9)
        offsets = np.arange(left, left+9)-i
        w = np.linalg.solve(np.vander(offsets, increasing=True).T, np.eye(9)[1])
        result[i] = np.einsum('i,i...->...', w, f[left:left+9]-f[i])/dt
    return result


def interval_check(f, rate, dt):
    """Compare every area increment with the integrated rate on the same interval."""
    errors = []
    for i in range(len(f)-1):
        start = min(max(i-4, 0), len(f)-9)
        nodes = np.arange(start, start+9)-i
        weights = np.linalg.solve(np.vander(nodes, increasing=True).T, 1./np.arange(1, 10))
        average = np.einsum('i,i...->...', weights, rate[start:start+9])
        errors.append((f[i+1]-f[i])/dt-average)
    return np.array(errors)


def brightness(profile):
    k, q, c, s = profile
    assert abs(c)+abs(s) < 1

    def initial(x, z, dust, energy, cosmological):
        g = c*np.cos(k*x)+s*np.sin(q*x)
        return 1., 1., dust, 1+g*(3*z**2-1)/2
    return initial


# Zero anisotropy. The time and width contributions vanish for every centre.
control = run(brightness((0, 0, 0., 0.)), reference, centres, 3, d4['duration'])
assert max(peak(control[key]) for key in ('base', 'improved', 'area_base',
                                            'area_improved', 'C', 'J')) < tol['constraint']

# Two sign choices. The width covers one or two full periods at the anchor.
k = cfg['paired_mode']
a = cfg['dipole_brightness']
alpha = a*r0/(6*k)
assert 0 < a < 1 and np.allclose(k*L/(2*np.pi), [1, 2])
assert 3*(1-alpha)**2-r0-lam > 0
x = 2*np.pi*np.arange(centres)/centres


def pair(sign):
    def initial(x, z, dust, energy, cosmological):
        y = 1+sign*alpha*np.sin(k*x)
        return y, y, 3*y*y-energy-cosmological, 1+sign*a*z*np.cos(k*x)
    return initial


pair_rows, pair_data = [], []
for sign in (1, -1):
    duration = cfg['paired_duration']
    d, series = run(pair(sign), [*reference[:2], 16], centres, 9, duration, True)
    pair_data.append(d)
    exact = -sign*2*k*alpha*np.cos(k*x)*np.cos(k*L[:, None]/2)
    assert peak(d['truth']-exact) < tol['pair_rate']
    assert peak(time_difference(series, duration/8)[0]-exact) < tol['pair_time']
    assert peak(d['shift']-exact) < tol['rate_fraction']*peak(exact)
    assert peak(d['single']) < tol['pair_rate']
    assert peak(d['C_corr']+1.5*alpha**2) < 1e-21
    assert peak(d['area_base']) < tol['pair_fields']
    for i, width in enumerate(L):
        for j, location in enumerate(x):
            pair_rows.append(dict(sign=sign, L=width, x=location, phase=k*location,
                                  exact=exact[i, j], **{key: d[key][i, j] for key in
                                  ('j', 'm', 'X', 'Y', 'C_corr', 'single', 'truth', 'prediction')}))
match = max(peak(pair_data[0][key]-pair_data[1][key]) for key in
            ('A', 'B', 'X', 'Y', 'm', 'b', 'r', 'j', 'stress', 'oct', 'fourth'))
assert match < tol['pair_fields'] and peak(pair_data[0]['truth']-pair_data[1]['truth']) > 3*k*alpha
write('outputs/E2-pair.csv', pair_rows)


def evaluate(d, dt):
    """Time derivatives below are withheld scoring data, never predictors."""
    A = d['A'][:, None, :]
    moments = {name: d[field]/d['r'] for name, field in
               zip('vPRU', ['j', 'stress', 'oct', 'fourth'])}
    rates = {key: time_difference(moments[key], dt) for key in 'vPR'}
    norms = diagnostic_norms(moments, rates, d['b'], A, hs)
    tcheck = time_difference(d['j'], dt)-d['truth']
    bcheck = time_difference(d['B'], dt)-d['area_rate']
    return norms, tcheck, bcheck


series_rows, budget_rows, resolution_rows = [], [], []
messages = [
    'E2 | Photon momentum prediction from resolved fields at fixed proper lengths',
    'Exact FL control passed. Instantaneous predictors use no endpoints or time samples.',
    f'Opposite dipoles: maximum difference in retained input fields {match:.7g}',
    f'Absolute rate at paired antinodes {2*k*alpha:.9g}, separation {4*k*alpha:.9g}',
    f'Common scalar constraint correction {-1.5*alpha**2:.9g}',
    'Independent profiles | peak absolute errors, coarse log step, half step and extrapolation'
]
times = np.linspace(0, d4['duration'], cfg['reference_samples'])
dt = times[1]
for name, spec in cfg['profiles'].items():
    solution = brightness(spec)
    d = run(solution, reference, centres, len(times), times[-1])
    # Refine space, angle and time together. Compare at the same physical events.
    fine = run(solution, cfg['replay'], cfg['replay_centres'], 2*len(times)-1, times[-1])
    norms, tcheck, bcheck = evaluate(d, dt)
    finer, _, _ = evaluate(fine, dt/2)
    # Independent analytic check of the dipole rate and quadrupole norm at
    # the flat anchor, including all tensor components and the common H_*.
    k1, k2, c1, c2 = spec
    filt = lambda n: np.sinc(n*L[:, None]/(2*np.pi))
    derivative = (-k1*c1*filt(k1)*np.sin(k1*x)+k2*c2*filt(k2)*np.cos(k2*x))*2/15
    assert peak(norms['P', 'D'][0]-np.sqrt(1.5)*abs(derivative)/hs) < 1e-11
    assert peak(norms['v', 'T'][0]-abs(derivative)/hs) < tol['envelope_change']
    assert peak(d['joined']) < tol['spatial_rate']
    balance = interval_check(d['B'], d['area_rate'], dt)
    print(name, 'rate, area derivative, area increments, joined', peak(tcheck),
          peak(bcheck), peak(balance), peak(d['joined']), flush=True)
    assert peak(tcheck) < tol['time_rate'] and peak(balance) < tol['time_area']
    assert peak(bcheck) < tol['time_area']
    assert peak(d['spatial']) < tol['spatial_rate']
    assert max(peak(d[k]) for k in ('C', 'J', 'C_input', 'J_input')) < tol['constraint']
    for i, width in enumerate(L):
        def amplitude(key):
            return peak(d[key][:, i])

        def change(key):
            return peak(d[key][:, i]-fine[key][::2, i, ::2])

        assert amplitude('outer') > tol['width_gain']*amplitude('inner')
        assert amplitude('improved') < tol['rate_fraction']*amplitude('base')
        assert amplitude('area_improved') < tol['area_fraction']*amplitude('area_base')
        assert change('truth') < tol['spatial_rate'] and change('prediction') < tol['spatial_rate']
        values = {k: amplitude(k) for k in ('base', 'outer', 'inner', 'improved', 'area_base',
                  'area_improved', 'C', 'J', 'C_input', 'J_input', 'C_corr', 'J_corr')}
        check = dict(profile=name, L=width, **values, rate_difference=change('truth'),
                     prediction_difference=change('prediction'), C_difference=change('C'),
                     J_difference=change('J'), time_rate=peak(tcheck[:, i]),
                     time_area=peak(bcheck[:, i]),
                     area_interior=peak(bcheck[4:-4, i]), area_increment=peak(balance[:, i]), spatial_rate=amplitude('spatial'),
                     join_error=peak(d['joined']) if i==1 else '')
        resolution_rows.append(check)
        messages.append(f'{name} L={width:.7g}  '+' '.join(f'{v:.7g}' for v in list(values.values())[:4]))
        for t, tau in enumerate(times):
            peaks = {key: peak(d[key][t, i]) for key in
                     ('base', 'outer', 'inner', 'improved', 'area_base', 'area_improved', 'C', 'J')}
            series_rows.append(dict(profile=name, L=width, tau=tau, **peaks))
        for entry in inventory:
            key = entry['quantity'], entry['outer_to_inner']
            row = dict(profile=name, L=width, **entry, status='unassessed',
                       sampled='', tau='', x='', change_on_common_grid='', refined_peak='')
            if key in norms:
                sample_norm = norms[key][:, i]
                t, j = np.unravel_index(np.argmax(sample_norm), sample_norm.shape)
                sensitivity = peak(sample_norm-finer[key][::2, i, ::2])
                assert sensitivity < tol['envelope_change']
                row.update(status='sampled', sampled=sample_norm[t, j], tau=times[t], x=x[j],
                           change_on_common_grid=sensitivity, refined_peak=peak(finer[key][:, i]))
            elif entry['quantity']=='omega/H*':
                row.update(status='zero by symmetry', sampled=0.)
            elif entry['quantity']=='rho(A_s)':
                row.update(status='inapplicable in D4')
            budget_rows.append(row)
        measured = [r for r in budget_rows[-len(inventory):] if r['status']=='sampled']
        assert sum(r['condition']=='O(eps)' for r in measured) == 9
        assert sum(r['condition']=='bounded' for r in measured) == 1
        assert all(not r['sampled'] for r in budget_rows if r['status']=='unassessed')
        small = {k: peak(a[:, i]) for k, a in norms.items() if k[0] in 'vPR'}
        largest = max(small, key=small.get)
        assert max(small, key=lambda key: peak(finer[key][:, i])) == largest
        messages.append(f'Largest of nine sampled entries {largest}, {small[largest]:.7g}')
messages.extend(['Each width: 9 of 45 smallness entries and 1 of 7 rank-four entries sampled.',
                 'No missing bound is filled by zero. No closed evolution or uniform estimate inferred.'])
write('outputs/E2-time.csv', series_rows)
write('diagnostics/E2-resolution.csv', resolution_rows)
write('diagnostics/E2-inventory.csv', budget_rows)
(root/'diagnostics/E2-checks.txt').write_text('\n'.join(messages)+'\n')
print('\n'.join(messages))
