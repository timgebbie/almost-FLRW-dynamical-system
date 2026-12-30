"""E5. Compare proper-offset and dust-label integrals along the same worldlines."""
import csv
import json
from math import comb
from pathlib import Path
import sys

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from flrw import HISTORIES
from plane import evolve
from proper_window import Periodic, quadrature, resolve, snapshot
from stress_response import difference


def peak(a):
    return float(np.max(np.abs(a)))


def save(path, rows):
    with (root/path).open('w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


d4, e1, e2, e4 = [json.loads((root/f'config/{s}.json').read_text())
                  for s in ('d4', 'e1', 'e2', 'e4')]
m0, r0, lam = 3*HISTORIES['flat'][[0, 1, 3]]
nu, k = e2['Hstar_over_Href'], e2['paired_mode']
lengths = np.array(e1['wavelength_fractions'])*2*np.pi/d4['k']
sites = np.arange(16)*2*np.pi/(16*k)  # one full period, including nodes
count = e4['intervals']
dt = e4['duration']/count
grid = [*d4['runs']['reference'][:2], count*e4['steps_per_interval']]


def offsets(data):
    """Invert arclength at every integration node, with no volume normalisation."""
    A, B, X, _, _, _, r, j = data[:8]
    s = Periodic(A)
    c = sites[None, :, None]
    z, w = quadrature(e1['quadrature_orders'][1])
    xi = lengths[:, None, None]*np.r_[-1., z, 1.]/2
    h = np.exp(A)
    primitive = s.integral(h, c)
    q = c+xi/h.mean()
    coeff = s.coefficients(h)
    for _ in range(6):
        basis = s.basis(q)
        error = primitive(q, basis)-xi
        if peak(error) < 2e-15:
            break
        q -= error/(basis@coeff).real
    basis = s.basis(q)
    assert peak(primitive(q, basis)-xi) < 1e-13
    speed = -s.integral(X*h, c)(q, basis)/(basis@coeff).real
    values = np.stack([B, j, r])
    base = values.mean(axis=-1)
    fields = (basis[..., 1:-1, :]@s.coefficients(values-base[:, None]).T).real+base
    area = np.exp(2*fields[..., 0])
    assert fields[..., 2].min() > 0
    return ((area*fields[..., 1])@w/2, (area*fields[..., 2])@w/2,
            q[..., [0, -1]], speed[..., [0, -1]])


def estimate(N, R):
    """Recursive derivative and triangle estimate on the sampled grid."""
    assert R.min() > 0
    deriv, upper = [N/R], [peak(N)/R.min()]
    for n in range(1, 4):
        a = difference(N, dt, n)
        b = peak(a)
        for i in range(1, n+1):
            coeff = comb(n, i)*difference(R, dt, i)
            a -= coeff*deriv[n-i]
            b += peak(coeff)*upper[n-i]
        deriv.append(a/R)
        upper.append(b/R.min())
    return deriv[3]/nu**3, upper[3]/nu**3


def experiment(amplitude):
    def initial(u, z, dust, energy, cosmological):
        F = 1+amplitude*np.cos(k*u)*(5*z**3-3*z)/2
        return np.ones_like(u), np.ones_like(u), np.full_like(u, dust), F

    def observe(*args):
        data = snapshot(*args, m0)
        d = resolve(data, sites, lengths, e1['quadrature_orders'][1], lam)
        N, R, edges, speed = offsets(data)
        err = max(peak(N-d['j']*d['volume']/lengths[:, None]),
                  peak(R-d['r']*d['volume']/lengths[:, None]))
        gap = max(peak(d[key+'_resolved']-d[key+'_mean']-d[key+'_gap'])
                  for key in ('C', 'J'))
        frames.append((N, R, edges, speed, d['v'], err, gap))

    frames = []
    checks = evolve(0, 0, 0, e4['duration'], count+1, grid, observe, initial_data=initial)
    assert checks[:, 0].min() > nu and checks[:, 10].min() > 0
    constraint = peak(checks[:, 7:9])
    assert constraint < d4['constraint_limit']
    N, R, q, speed, v, err, gap = map(np.stack, zip(*frames))
    motion = peak(difference(q, dt, 1)-speed)
    assert motion < 1e-9 and peak(err) < 1e-15 and peak(gap) < 1e-13
    direct = difference(v, dt, 3)/nu**3
    coarse = difference(v[::2], 2*dt, 3)/nu**3
    for i, L in enumerate(lengths):
        third, triangle = estimate(N[:, i], R[:, i])
        exact = 3*k*k*(2*amplitude/35)*np.cos(k*L/2)*np.cos(k*sites)/nu**3
        row = dict(amplitude=amplitude, L=L, min_R=R[:, i].min(),
                   max_third=peak(third), sampled_envelope=triangle,
                   onset_error=peak(third[0]-exact), quotient_error=peak(third-direct[:, i]),
                   stride_error=peak(third[::2]-coarse[:, i]), edge_error=motion,
                   integral_error=peak(err), constraint=constraint, gap_identity=peak(gap))
        print(row, flush=True)
        assert row['max_third'] <= triangle+1e-12
        assert row['onset_error'] < 1e-5 and row['quotient_error'] < 1e-5
        assert row['stride_error'] < 1e-4
        if amplitude == 0:
            assert peak(third) < 1e-5 and peak(v) < 1e-14
        bounds.append(row)
        for t, batch in enumerate(third):
            histories.append(dict(amplitude=amplitude, L=L, tau=t*dt,
                                  third_at_crest=batch[0], max_abs_third=peak(batch),
                                  min_R=R[t, i].min(), max_abs_v=peak(v[t, i])))


bounds, histories = [], []
for factor in (0., 1., .5, .25):
    experiment(factor*e4['octopole_brightness'])
for i in range(2):
    values = [row['max_third'] for row in bounds[i::2]][1:]
    assert np.allclose(values, values[0]*np.array([1., .5, .25]), rtol=2e-5)
save('diagnostics/E5-bounds.csv', bounds)
save('outputs/E5-histories.csv', histories)
(root/'diagnostics/E5-checks.txt').write_text(
    'PASS. Two fixed proper lengths, FL and three octopole amplitudes.\n'
    'Checked moving ends, positive energy, two integration variables, constraint '
    'identities, E4 onset, quotient recursion and time sampling.\n'
    'The envelope uses sampled derivatives only. The interval estimate requires D18 regularity.\n')
