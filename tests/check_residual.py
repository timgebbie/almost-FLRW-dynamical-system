"""D14. Compare direct sky derivatives, projected moments and two ray models."""
import csv
import json
from pathlib import Path
import sys
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from bianchi import Model, integrate
from transverse import BASIS, EPS, ID, projected_coordinates as coord, pstf, sphere
from residual import (angular_velocity, centred, evaluate, quadrupole, shear_matrix,
                      shear_from_moments, spin_action)

d2, d11, cfg = [json.loads((root/f'config/d{i}.json').read_text()) for i in (2, 11, 14)]
tol = cfg['identity_gate']
gate = cfg['transport_gate']
steps = cfg['difference_steps']
orders = cfg['sky_orders']
assert len(orders) == len(steps) == 2 and orders[1] == 2*orders[0] and steps[0] > steps[1] > 0
norm = np.linalg.norm
zero = np.zeros((3, 3))
rng = np.random.default_rng(cfg['seed'])


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)


def project(e, w, r, shear, K):
    q = quadrupole(e, w, r)
    M = shear_matrix(e, w, r)
    return np.einsum('i,iab->ab', (M-8/15*np.eye(5))@coord(shear), BASIS)+spin_action(K, q)


def dot(a, b):
    return np.sum(a*b, axis=-1)


def diff(f, h):
    return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)


# Sky integration by parts and the rank-four decomposition. A sum of
# polynomial test fields includes higher angular degrees through eight.
algebra = 0.
for i in range(cfg['algebra_cases']):
    axes = rng.normal(size=(8, 3))
    axes /= norm(axes, axis=1)[:, None]
    coefs = rng.normal(size=8)
    S = pstf(rng.normal(size=(3, 3)))
    K = EPS@rng.normal(size=3)
    for n in orders:
        e, w = sphere(n, 2*n)
        powers = np.arange(1, 9)
        x = e@axes.T
        rho = centred(w, x**powers@coefs)
        grad = ((x**(powers-1))*(powers*coefs))@axes
        f = angular_velocity(e, S, K)
        direct = quadrupole(e, w, dot(grad, f))
        weak = project(e, w, rho, S, K)
        q = quadrupole(e, w, rho)
        # Independently form the rank-four trace-free moment by its kernel.
        u = np.zeros((3, 3))
        for j, v in enumerate(e):
            y = S@v
            s = v@y
            u += (w[j]*rho[j])*(s*np.outer(v, v)
                  -(s*ID+2*np.outer(v, y)+2*np.outer(y, v))/7+2*S/35)
        by_rank = -6/7*pstf(S@q)-5*u+spin_action(K, q)
        M = shear_matrix(e, w, rho)
        algebra = max(algebra, norm(direct-weak), norm(weak-by_rank), norm(M-M.T),
                      norm(M-8/15*np.eye(5), 2)-.8*max(abs(rho)))
assert algebra < tol, algebra
for bad in (np.zeros((5, 5)), -np.eye(5)):
    try:
        shear_from_moments(bad, zero, zero)
    except ValueError:
        continue
    raise AssertionError('Nonpositive branch accepted')


# D11 geodesic frame in flat spacetime. Boost the receiver's sky with
# the dust velocity. At x=0 the boost is horizontally parallel to first order.
A = np.array(d11['velocity_gradient'])
S = pstf(A)
K = (A-A.T)/2
H = np.trace(A)/3
tilt = np.array(d11['inlet_tilt'])


def velocity(t, x):
    C = np.linalg.solve(ID+t[..., None, None]*A, A)
    v = (C@x[..., None])[..., 0]
    assert np.max(dot(v, v)) < 1
    return v, C


def ray(r, e, d, m):
    v, _ = velocity(r[0], r[1:])
    gamma = 1/np.sqrt(1-v@v)
    kt = gamma*(1+e@v)
    k = e+(gamma+gamma**2/(1+gamma)*(e@v))[:, None]*v
    assert min(kt+k@m) > 0
    length = (r[0]+d+r[1:]@m)/(kt+k@m)
    assert min(length) > 0
    vi, C = velocity(r[0]-length*kt, r[1:]-length[:, None]*k)
    E = (kt-dot(k, vi))/np.sqrt(1-dot(vi, vi))
    return -4*np.log(E), length, vi, C


def rotating(e, w, d, m, h):
    r, length, v, C = ray(np.zeros(4), e, d, m)
    gradient = np.array([diff(lambda t: ray(t*axis, e, d, m)[0], h)
                         for axis in np.eye(4)])
    horizontal = gradient[0]+dot(e, gradient[1:].T)
    # Independent differential of the direction-dependent entry point.
    f = angular_velocity(e, S, K)
    dl = -length*(f@m)/(1+e@m)
    dx = -dl[:, None]*e-length[:, None]*f
    dv = (C@(dx+dl[:, None]*v)[..., None])[..., 0]
    angular = -4*(dot(v, dv)/(1-dot(v, v))-(dot(dv, e)+dot(v, f))/(1-dot(v, e)))
    point_error = max(abs(horizontal+angular+4*(H+dot(e@S, e))))
    estimate, gap, bound, M, T, spin = evaluate(e, w, r, horizontal, K)
    no_spin = shear_from_moments(M, T, zero)[0]
    no_shear_drift = -(T+spin)*15/8
    weak_error = norm(quadrupole(e, w, angular)-project(e, w, centred(w, r), S, K))
    # Removing the angular mean before horizontal projection must be harmless.
    gradient -= (gradient@w)[:, None]
    T2 = quadrupole(e, w, gradient[0]+dot(e, gradient[1:].T))
    assert norm(T2-T) < tol and norm(S) <= bound+gate
    return [norm(estimate-S), point_error, weak_error, gap, bound, norm(spin),
            norm(no_spin-S), norm(no_shear_drift-S), max(abs(centred(w, r)))]


rows = []
distances = np.linspace(*cfg['offset_range'], cfg['offset_samples'])
for n in orders:
    e, w = sphere(n, 2*n)
    for sign in (1, -1):
        for d in distances:
            # Both planes are fixed across each family of receiving events.
            results = [rotating(e, w, d, sign*tilt, h) for h in steps]
            rows.append([n, sign, d, results[0][0], *results[1],
                         max(results[0][1], results[1][1])])
a = np.array(rows)
peaks = np.max(a, axis=0)
assert np.all(np.isfinite(a)) and max(peaks[3:7].max(), peaks[-1]) < gate
assert min(peaks[10:12]) > cfg['negative_control_minimum']
table('D14-rays.csv', 'nodes tilt offset coarse_error fine_error point_error weak_error '
      'gap bound spin_norm omit_spin omit_shear max_residual worst_point', rows)


# Independent homogeneous Einstein--Liouville calculation with free photons.
# The entry sky is isotropic. Read the signed shear from D2 integration B.
cohort = d2['cohorts'][0]
end = max(cohort['offset_endpoints'])
samples = int(end*d2['samples_per_efold'])+1
data = []
for s0 in (min(d2['shear_over_Href']), 0., max(d2['shear_over_Href'])):
    model = Model(cohort['N_anchor'], s0, 0.)
    x, path, check, _, _ = integrate(model, end, d2['settings'][-1], d2['guard'], samples)
    for n in orders:
        e, w = sphere(n, 2*n)
        z2 = e[:, 2]**2
        for N, (beta, ell, ratio), other in zip(x, path, check):
            b, c = np.exp(-beta)*(1-z2), np.exp(2*beta)*z2
            r = -2*np.log(b+c)
            rate = -2*(2*c-b)/(b+c)*ratio*np.exp(ell)
            est, gap, bound, _, _, _ = evaluate(e, w, r, rate, zero)
            expected = other[2]*np.exp(-3*N)
            error = norm(est-expected*np.diag([-.5, -.5, 1.]))
            assert error < tol and norm(est) <= bound+tol
            data.append([s0, n, N, expected, est[2, 2], error, gap,
                         max(abs(centred(w, r))), bound])
table('D14-bianchi.csv', 's0 nodes N signed_s inferred_s error gap max_residual bound', data)
bianchi_error = np.max(np.array(data)[:, 5])


# Algebraic stress test of the quadrupole equation only. It does not
# prescribe a solution of the other angular or gravitational equations.
e, w = sphere(orders[-1], 2*orders[-1])
spin_rows = []
for p in cfg['rotation_powers']:
    for j in cfg['epsilon_exponents']:
        eps = 2.**(-j)
        factor = cfg['quadrupole_factor']*eps
        for aligned in (False, True):
            R = np.diag([-.5, -.5, 1.] if aligned else [1., -1., 0.])
            rho = factor*dot(e@R, e)
            rot = EPS[:, :, 2]*eps**(-p)
            est, gap, bound, _, _, spin = evaluate(e, w, rho, np.zeros_like(rho), rot)
            predicted = factor*eps**(-p)/np.sqrt(2) if not aligned else 0.
            assert abs(norm(est)-predicted) < tol
            assert gap >= 8/15-.8*factor-tol
            spin_rows.append([p, int(aligned), eps, norm(spin), norm(est), gap, bound])
table('D14-spin.csv', 'power aligned epsilon spin_norm shear_norm gap bound', spin_rows)

report = f"""D14 | Integrated residual and shear
PSTF algebra | {cfg['algebra_cases']} fields, sky orders {orders}
Peak integration by parts, rank decomposition, symmetry or bound violation  {algebra:.6g}
D11 frame | {len(rows)} configurations, both inlet tilts, steps {steps}
Peak shear errors by step  {peaks[3]:.6g}  {peaks[4]:.6g}
Peak pointwise transport error  {peaks[-1]:.6g}
Peak direct vs weak angular term  {peaks[6]:.6g}
Minimum sampled eigenvalue  {min(a[:, 7]):.6g}
Peak errors omitting rotation or shear drift  {peaks[10]:.6g}  {peaks[11]:.6g}
Reference shear norm  {norm(S):.6g}
D2 homogeneous control | {len(data)} comparisons, peak error  {bianchi_error:.6g}
Algebraic rotation tests | {len(spin_rows)} cases, aligned and noncommuting
The projection gives a conditional shear estimate. No coupled stability claim.
"""
print(report, end='')
(root/'diagnostics/D14-checks.txt').write_text(report)
