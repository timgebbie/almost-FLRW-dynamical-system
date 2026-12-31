"""E6. Independent derivative orders in the central plane frame at fixed L."""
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
from stress_response import difference


def peak(x):
    return float(np.max(np.abs(x)))


def save(path, rows):
    with (root/path).open('w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


d4, e1, e2, e4 = [json.loads((root/f'config/{s}.json').read_text())
                  for s in ('d4', 'e1', 'e2', 'e4')]
m0, r0, lam = 3*HISTORIES['flat'][[0, 1, 3]]
nu, k, eta = e2['Hstar_over_Href'], e2['paired_mode'], e2['dipole_brightness']
lengths = np.array(e1['wavelength_fractions'])*2*np.pi/d4['k']
assert np.allclose(k*lengths, [2*np.pi, 4*np.pi])
assert 0 < eta < 1 and e2['anchor'] == 0 and 0 < nu < 1
n = e4['intervals']
dt = e4['duration']/n


def run(case, factor, refined=False):
    nx, nz = (e2['replay'] if refined else d4['runs']['reference'])[:2]
    steps = n*e4['steps_per_interval']*(2 if refined else 1)
    order = e1['quadrature_orders'][2 if refined else 1]
    x = np.arange(nx)*2*np.pi/nx
    node = nx//(4*k)
    assert np.isclose(k*x[node], np.pi/2)
    a = factor*eta
    alpha = r0*a/(6*k)
    transverse = 1+alpha*np.sin(k*x)
    # An additional pair keeps even the central longitudinal expansion fixed.
    fixed_X = case.startswith('fixed_X')
    longitudinal = np.ones_like(x) if fixed_X else transverse
    dust = 2*longitudinal*transverse+transverse**2-r0-lam
    assert dust.min() > 0
    frames = []

    def initial(u, z, matter, energy, cosmological):
        assert np.allclose(x, u) and np.allclose([matter, energy, cosmological], [m0, r0, lam])
        return longitudinal, transverse, dust, 1+a*z*np.cos(k*u)

    def observe(y, D, W, z, energy, rhs):
        data = snapshot(y, D, W, z, energy, rhs, dust)
        X, r, j, jt = data[2], data[6], data[7], data[9]
        rt = energy*(W[0]@rhs(y)[4:])
        # Differentiate the original local dipole before applying the window.
        v = j/r
        vt = (jt-v*rt)/r
        local_dt = D(vt)
        local_td = local_dt-X*D(v)
        extra = dict(mean_dt=local_dt/nu**2, mean_td=local_td/nu**2)
        result = resolve(data, x, lengths, order, lam, extra=extra, energy_rate=rt)
        # Opposite order from a spatial derivative of the resolved time rate.
        # grad_rate is independently obtained at the two moving ends.
        f = dict(v=result['v'], dv=result['grad_v']/nu, tv=result['v_rate']/nu,
                 td=result['grad_rate']/nu**2, dt=D(result['v_rate'])/nu**2,
                 rhs=-X*result['grad_v']/nu**2, Xc=X, XL=result['X'],
                 mean_dt=result['mean_dt'], mean_td=result['mean_td'],
                 grad_check=D(result['v'])/nu, scale=np.exp(-data[0]), r=result['r'])
        f['gaps'] = max(peak(result[h+'_resolved']-result[h+'_gap']-result[h+'_mean'])
                        for h in ('C', 'J'))
        frames.append(f)

    physical = evolve(0, 0, 0, e4['duration'], n+1, (nx, nz, steps), observe,
                      initial_data=initial)
    assert physical[:, 0].min() > nu and physical[:, 10].min() > 0
    f = {key: np.stack([v[key] for v in frames]) for key in frames[0]}
    assert f['r'].min() > 0
    # A second route uses the history of the quotient alone.
    dx = 1j*np.fft.rfftfreq(nx, 1/nx)
    dx[-1] = 0

    def D(field):
        return f['scale'][:, None, :]*np.fft.irfft(dx*np.fft.rfft(field))

    td_time = difference(D(f['v']), dt, 1)/nu**2
    dt_time = D(difference(f['v'], dt, 1))/nu**2
    expected = a*k*np.cos(k*lengths[:, None]/2)*np.sin(k*x)/(3*nu**2)
    centre = f['Xc'][:, None, :]
    error = dict(case=case, nx=nx, nz=nz, order=order, steps=steps,
                 constraints=peak(physical[:, 7:9]), gaps=peak(f['gaps']),
                 gradient=peak(f['dv']-f['grad_check']),
                 td_history=peak(f['td']-td_time), dt_history=peak(f['dt']-dt_time),
                 commutator=peak(f['td']-f['dt']-f['rhs']),
                 mean_X_substitution=peak((centre-f['XL'])*f['dv']/nu),
                 initial=max(peak(f[key][0]-expected) for key in ('td', 'dt')),
                 local_dt_zero=peak(f['mean_dt'][0]),
                 local_td=peak(f['mean_td'][0]-(0. if fixed_X else r0*a*a/(36*nu**2))),
                 node_zero=max(peak(f[key][0, :, node]) for key in ('v', 'tv', 'dv')),
                 max_td=peak(f['td']), max_dt=peak(f['dt']), max_gap=peak(f['rhs']))
    print(error, flush=True)
    assert error['constraints'] < d4['constraint_limit'] and error['gaps'] < 1e-13
    assert max(error[key] for key in ('initial', 'local_td', 'local_dt_zero',
                                      'node_zero', 'gradient')) < 1e-10
    assert max(error['td_history'], error['dt_history'], error['commutator']) < 1e-8
    assert max(peak(f[key][:, :, node]) for key in ('v', 'tv')) < 1e-10
    if refined:
        assert error['commutator'] < 1e-11 < error['mean_X_substitution']
    if fixed_X:
        assert peak(f['Xc'][0]-1) < 1e-14 and peak(f['XL'][0]-1) < 1e-14
        assert max(peak(f[key][0]) for key in ('v', 'dv', 'mean_td', 'mean_dt')) < 1e-11
    if factor == 0:
        assert max(peak(f[key]) for key in ('v', 'tv', 'dv', 'td', 'dt', 'rhs')) < 1e-10
    else:
        assert error['max_gap'] > 1e-4
        assert np.sign(f['td'][0, 0, node]) == -np.sign(a)
        assert np.sign(f['td'][0, 1, node]) == np.sign(a)
    checks.append(error)
    if not refined:
        for i, L in enumerate(lengths):
            for t in range(n+1):
                row = dict(case=case, L=L, tau=t*dt, phase=k*x[node])
                row.update({key: f[key][t, i, node] for key in (
                    'v', 'dv', 'tv', 'td', 'dt', 'rhs', 'mean_td', 'mean_dt')})
                histories.append(row)
    return {key: f[key] for key in ('td', 'dt', 'rhs')}


checks, histories = [], []
run('FL', 0.)
positive = run('plus', 1.)
negative = run('minus', -1.)
half = run('half', .5)
fixed_pos = run('fixed_X_plus', 1.)
fixed_neg = run('fixed_X_minus', -1.)
replay = run('plus_fine', 1., True)
fixed_replay = run('fixed_X_fine', 1., True)
for key in positive:
    # Opposite phases are the same exact initial data translated by half a period.
    shift = positive[key].shape[-1]//(2*k)
    assert peak(negative[key]-np.roll(positive[key], shift, axis=-1)) < 1e-9
    assert peak(half[key][0]-.5*positive[key][0]) < 1e-10
    assert peak(fixed_pos[key][0]-positive[key][0]) < 1e-10
    assert peak(fixed_pos[key][0]+fixed_neg[key][0]) < 1e-10
    assert peak(replay[key][..., ::2]-positive[key]) < 1e-8
    assert peak(fixed_replay[key][..., ::2]-fixed_pos[key]) < 1e-8
save('diagnostics/E6-comparison.csv', checks)
save('outputs/E6-node.csv', histories)
(root/'diagnostics/E6-checks.txt').write_text(
    'PASS. Both mixed derivatives of the resolved longitudinal dipole, two fixed lengths.\n'
    'Tested the moving ends, the central frame commutator, independent time histories, '
    'the local derivatives before resolving, constraints, FL, phase reversal, half '
    'amplitude, fixed longitudinal expansion at the anchor and a finer evolution.\n'
    'A component estimate in the irrotational plane class only.\n')
