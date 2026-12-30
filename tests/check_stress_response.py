"""E4. Probe the first independent source at fixed E3 inputs."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from flrw import HISTORIES
from plane import evolve
from stress_response import collect, difference, windows


def config(name):
    return json.loads((root/f'config/{name}.json').read_text())


def peak(a):
    return float(np.max(np.abs(a)))


def write(path, rows):
    with (root/path).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


d4, e1, e2, e4 = map(config, ['d4', 'e1', 'e2', 'e4'])
tol = e4['tolerances']
m0, r0, lam = 3*HISTORIES['flat'][[0, 1, 3]]
k, c = e2['paired_mode'], e4['octopole_brightness']
hs = e2['Hstar_over_Href']
L = np.array(e1['wavelength_fractions'])*2*np.pi/d4['k']
x = np.arange(e2['centres'])*2*np.pi/e2['centres']
dt = e4['duration']/e4['intervals']
h = e4['log_width_step']
probe = (L*np.exp(h*np.array([0, -1, -.5, .5, 1])[:, None])).ravel()
assert np.allclose(k*L, [2*np.pi, 4*np.pi]) and np.isclose(k*x[1], np.pi/2)


def slope(values):
    a, b, d, e = values[2:].reshape(4, 2, -1)
    return (a-8*b+8*d-e)/(6*h)


def run(case, sign, refined=False):
    def initial(u, z, dust, energy, cosmological):
        f = np.cos(k*u)
        q = 0
        if case == 'mixed':
            n1, n2 = e4['mixed_modes']
            f, q = np.sin(n1*u), np.cos(n2*u)
        F = 1+sign*c*f*(5*z**3-3*z)/2+c*q*(3*z**2-1)/2
        return np.ones_like(u), np.ones_like(u), np.full_like(u, dust), F

    def observe(*args):
        frames.append(collect(*args, m0))

    frames = []
    count = 16 if refined else e4['intervals']
    delta = dt/2 if refined else dt
    grid = e2['replay'] if refined else d4['runs']['reference']
    resolution = [*grid[:2], count*e4['steps_per_interval']]
    physical = evolve(0, 0, 0, count*delta, count+1, resolution, observe, initial_data=initial)
    assert physical[:, 0].min() > hs and physical[:, 10].min() > 0
    values, balance = [], []
    for i, frame in enumerate(frames):
        check = i % e4['balance_stride'] == 0
        u = windows(frame, x, probe if check else L, e1['quadrature_orders'][1], lam)
        if check:
            terms = [slope(u[key]) for key in ['spatial', 'geometry', 'transport', 'cov']]
            balance.append((i, sum(terms), slope(u['stress_rate']), terms))
        values.append({key: u[key][:2] for key in (
            'r', 'j', 'a', 'o', 'X', 'Y', 'b', 'm', 'scale_j', 'response', 'rate',
            'stress_rate', 'area', 'area_rate', 'residual', 'C_resolved', 'J_resolved',
            'C_mean', 'J_mean', 'C_gap', 'J_gap', 'volume_check', 'v')})
    f = {key: np.stack([v[key] for v in values]) for key in values[0]}
    f['response_rate'] = difference(f['response'], delta, 1)
    f['TTv'] = difference(f['v'], delta, 2)/hs**2
    f['TTTv'] = difference(f['v'], delta, 3)/hs**3
    errors = dict(local=max(peak(t[1][4]) for t in frames),
                  window=peak(f['residual']),
                  width=max(peak(a-b) for _, a, b, _ in balance),
                  time=max(peak(f['response_rate'][i]-a) for i, a, _, _ in balance),
                  constraints=peak(physical[:, 7:9]),
                  C=peak(f['C_resolved']-f['C_gap']-f['C_mean']),
                  J=peak(f['J_resolved']-f['J_gap']-f['J_mean']),
                  area=peak(difference(f['area'], delta, 1)-f['area_rate']),
                  volume=peak(f['volume_check']))
    print(case, refined, errors, flush=True)
    assert errors['local'] < tol['local_balance'] and errors['window'] < tol['window_balance']
    assert max(errors['time'], errors['width']) < tol['width_balance']
    assert max(errors['area'], errors['volume']) < tol['area']
    assert max(errors['C'], errors['J'], errors['constraints'],
               peak(f['C_resolved']), peak(f['J_resolved'])) < tol['constraints']
    for key, value in zip(['spatial', 'geometry', 'transport', 'cov'], balance[0][3]):
        errors[key+'_anchor'] = peak(value)
    errors['peak_cov_response'] = max(peak(z[3][3]) for z in balance)
    return f, dict(case=case, dt=delta, **errors)


def onset(case, sign, f, step):
    amp = sign*2*c/35
    factor = np.cos(k*L[:, None]/2)
    a = k*r0*amp*factor*np.sin(k*x)
    b = 3*k*k*amp*factor*np.cos(k*x)/hs**3
    first = peak(f['response_rate'][0]-a)/peak(a)
    third = peak(f['TTTv'][0]-b)/peak(b)
    via_rate = difference(f['rate'], step, 2)[0]/(r0*hs**3)
    rate_error = peak(via_rate-b)/peak(b)
    assert rate_error < tol['onset_relative']
    print(case, step, first, third, flush=True)
    assert max(first, third) < tol['onset_relative']
    assert peak(f['TTv'][0]) < tol['onset_relative']
    return dict(case=case, dt=step, response_relative=first, third_relative=third, via_rate_relative=rate_error,
                second_zero=peak(f['TTv'][0]), peak_response=peak(a), peak_third=peak(b),
                DD_R111=k*k*abs(amp)/hs**2)


control, report = run('FL', 0)
assert max(peak(control[key]) for key in ['response', 'j', 'a', 'o', 'v']) < tol['projection']
checks, starts, histories = [report], [], []
for case, sign in [('plus', 1), ('minus', -1), ('half', .5), ('mixed', 1)]:
    f, report = run(case, sign)
    checks.append(report)
    if case == 'mixed':
        assert report['peak_cov_response'] > 1e-19
        continue
    common = max(peak(f[key][0]-control[key][0]) for key in (
        'r', 'j', 'a', 'o', 'X', 'Y', 'b', 'm', 'scale_j', 'response',
        'rate', 'stress_rate', 'area', 'area_rate'))
    assert common < tol['projection']
    starts.append(onset(case, sign, f, dt))
    assert report['spatial_anchor'] > 1e-7
    assert max(report[key+'_anchor'] for key in ('geometry', 'transport', 'cov')) < tol['projection']
    if case == 'plus':
        fine, report = run(case, sign, True)
        checks.append(report)
        starts.append(onset(case, sign, fine, dt/2))
        refinement = max(peak(f[key][:9]-fine[key][::2]) for key in ('j', 'a', 'response', 'area'))
        assert refinement < tol['refinement']
    for i, width in enumerate(L):
        for t in range(len(f['j'])):
            histories.append(dict(case=case, L=width, tau=t*dt,
                                  response_node=f['response'][t, i, 1],
                                  rate_node=f['response_rate'][t, i, 1],
                                  v_crest=f['v'][t, i, 0], TTv_crest=f['TTv'][t, i, 0],
                                  TTTv_crest=f['TTTv'][t, i, 0],
                                  area_error=peak(f['area'][t, i]-control['area'][t, i]),
                                  C=peak(f['C_resolved'][t, i]), J=peak(f['J_resolved'][t, i])))
write('diagnostics/E4-balance.csv', checks)
write('diagnostics/E4-onset.csv', starts)
write('outputs/E4-histories.csv', histories)
lines = ['E4 | Stress response in the D4 plane frame',
         f"Initial absolute rate of stress response at node {starts[0]['peak_response']:.10g}",
         f"Initial absolute TTT v at crest {starts[0]['peak_third']:.10g}",
         f"Initial absolute DD R111 at crest {starts[0]['DD_R111']:.10g}",
         f'Maximum matched-event refinement difference {refinement:.6g}',
         'Only the spatial octopole term separates the initial rates.',
         'A component estimate at the anchor does not certify regional propagation.']
(root/'diagnostics/E4-checks.txt').write_text('\n'.join(lines)+'\n')
print(*lines, sep='\n')
