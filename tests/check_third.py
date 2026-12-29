"""D13. Independent intersections, projected order and normalised brightness."""
import csv
from itertools import permutations
import json
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from characteristics import entry, envelopes
from flrw import HISTORIES
from transverse import sphere
from third_variation import (Jet, commutator, dot, inner, moving_integral,
                             ordered, projected)


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as stream:
        out = csv.writer(stream, lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)


p, frame, prev, cfg = [json.loads((root/f'config/d{i}.json').read_text())
                       for i in range(10, 14)]
steps = cfg['steps']
tol = cfg['identity_gate']
assert len(steps) == 3 and steps[0] > steps[1] > steps[2] > 0
bits = (1, 2, 4)
orders = list(permutations(bits))


def diff(f, h):
    return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)


# FL: apply three copies of the direction variation to the implicit crossing.
Z, t, d = p['event_Z'], p['event_eta'], p['section_depth']
edge = min(frame['maximum_cosine'], 1-7*steps[0])
z = np.linspace(-edge, edge, frame['entry_nodes'])
Zi, ti = entry(Z, t, z, d)
cosine = Jet(z, 1., 1., 1.)
pos = Jet(Zi)
for _ in range(4):
    sine, cos = np.sin(Zi), np.cos(Zi)
    time = -d*(1+pos.compose(sine, cos, -sine, -cos))
    defect = pos-Z-cosine*(time-t)
    pos = pos-defect/(1+d*z*cos)
assert max(np.max(abs(v)) for v in defect.d) < tol

om, og, ok, ol = HISTORIES['flat']
assert ok == 0


def qprime(q):
    return -np.sqrt(og*q**4+om*q**3+ol)


sol = solve_ivp(lambda _, q: qprime(q), (0., -2*d), [1.], dense_output=True,
                method='DOP853', rtol=prev['background_rtol'],
                atol=prev['background_atol'], max_step=prev['background_max_step'])
assert sol.success and min(sol.y[0]) > 0
q = sol.sol(ti)[0]
q1 = qprime(q)
q2 = 2*og*q**3+1.5*om*q**2
q3 = (6*og*q**2+3*om*q)*q1
red = time.compose(q, q1, q2, q3).log()
leading = q1/q*time[7]
theory = np.array([pos[7], time[7], red[7]])


def fl(x):
    r, s = entry(Z, t, x, d)
    return np.array([r, s, np.log(sol.sol(s)[0])])


fl_errors = []
for step in steps:
    direct = diff(lambda a: diff(lambda b: diff(lambda c: fl(z+a+b+c), step), step), step)
    fl_errors.append(np.max(abs(direct-theory)))
table('D13-entry.csv', 'cosine position_zzz time_zzz log_redshift_zzz shift other direct',
      zip(z, *theory, leading, red[7]-leading, direct[2]))


# Rotating geodesic frame of D11. Curved inlet with a unique near root.
matrix = np.array(frame['velocity_gradient'])
tilt = np.array(frame['inlet_tilt'])
offset, bend = frame['inlet_offset'], cfg['bend']
assert 0 < bend and 1-np.linalg.norm(tilt) > cfg['transverse_floor']


def velocity(x, k):
    """Taylor coefficients of v=C(t)x and its derivative along k.

    The inverse is differentiated by the finite nilpotent expansion of
    C(t+dt)=(I+dt C(t))^-1 C(t). The base time may be a quadrature grid.
    """
    t0 = np.asarray(x[0][0])
    C = np.linalg.solve(np.eye(3)+t0[..., None, None]*matrix, matrix)
    dt = x[0]-t0

    def apply(v):
        def base(w):
            return [dot(row, w) for row in np.moveaxis(C, (-2, -1), (0, 1))]
        w = base(v)
        result = w
        for _ in range(3):
            w = [-dt*y for y in base(w)]
            result = [a+b for a, b in zip(result, w)]
        return result

    v = apply(x[1:])
    dv = apply([a-b for a, b in zip(k[1:], v)])
    return v, dv


def energy(x, k):
    v, dv = velocity(x, k)
    gamma = (1-dot(v, v))**(-.5)
    u = [gamma]+[gamma*y for y in v]
    E = -inner(u, k)
    # ds=E d(lambda). The log loss density is -E'/E.
    F = gamma*dot(dv, k[1:])/E-gamma*gamma*dot(v, dv)
    return u, E, F


def path(x, k, lam):
    return [r+lam*y for r, y in zip(x, k)]


def curved(x, k):
    g = x[0]+offset+dot(tilt, x[1:])+bend/2*dot(x[1:], x[1:])
    m = 1+dot(tilt, k[1:])+bend*dot(x[1:], k[1:])
    root0 = np.sqrt(m[0]**2-2*bend*g[0])
    assert root0 > cfg['transverse_floor']
    lam = Jet(-2*g[0]/(m[0]+root0))
    for _ in range(4):
        residual = g+lam*(m+bend/2*lam)
        lam = lam-residual/root0
    assert max(abs(v) for v in residual.d) < tol
    return lam


def integrate(x, k, lam, nodes):
    grid, weights = np.polynomial.legendre.leggauss(nodes)
    f = energy(path(x, k, Jet(lam[0]*(1-grid)/2)), k)[2]
    fixed = -lam[0]/2*np.dot(weights, f[7])
    F = energy(path(x, k, Jet(lam[0])), k)[2]
    # Repurpose the two unused labels for path derivatives at fixed labels.
    Fs = Jet(0.)
    for bit in bits:
        def restrict(y):
            z = Jet(y[0])
            z.d[bit] = y[bit]
            return z
        X, K = list(map(restrict, x)), list(map(restrict, k))
        L = Jet(lam[0], 1., 1., 1.)
        L.d[bit] = 0.
        f = energy(path(X, K, L), K)[2]
        j, m = [b for b in bits if b != bit]
        Fs.d[0], Fs.d[bit], Fss = f[j], f[bit+j], f[j+m]
    return moving_integral(fixed, F, Fs, Fss, lam), fixed, F[0]*lam[7]


def family(d0, space, sky):
    x = [Jet(0., 1.)]+[Jet(0., 0., v) for v in space]
    direction = [Jet(a, 0., 0., b) for a, b in zip(d0, sky)]
    scale = dot(direction, direction)**(-.5)
    k = [Jet(1.)]+[v*scale for v in direction]
    lam = curved(x, k)
    y = path(x, k, lam)
    u, E, _ = energy(y, k)
    e = [v/E-w for v, w in zip(k, u)]
    A = (E/energy(x, k)[1]).log()
    I = [integrate(x, k, lam, n) for n in cfg['quadrature_orders']]
    integral_error = max(abs(A[7]-a) for a, _, _ in I)
    residual = max(abs(v) for v in (inner(e, e)-1).d)
    directions = {order: ordered(u, e, order) for order in orders}
    tests = []
    for a, b, c in orders:
        w = directions[a, b, c]
        outer = commutator(u, projected(u, e, c), a, b)
        inner_swap = projected(u, commutator(u, e, b, c), a)
        for other, predicted in [((b, a, c), outer), ((a, c, b), inner_swap)]:
            err = max(abs(w-directions[other]-[v[0] for v in predicted]))
            residual = max(residual, err)
        tests.append(np.r_[[v[7] for v in y], w, A[7]])
    return np.array(tests), residual, integral_error, abs(I[-1][1]-A[7]), abs(I[-1][2])


def measure(d0, space, sky, order, step):
    """Direct intersections. Project after each of three centred differences."""
    def frame_at(y):
        b = np.linalg.solve(np.eye(3)+y[0]*matrix, y[1:])
        v = matrix@b
        return np.r_[1., v]/np.sqrt(1-v@v)

    def ray(params):
        x = np.r_[params[1], params[2]*space]
        v = d0+params[4]*sky
        k = np.r_[1., v/np.linalg.norm(v)]
        # Solve the scalar quadratic directly and select the nearer past root.
        m = 1+tilt@k[1:]+bend*x[1:]@k[1:]
        g = offset+x[0]+tilt@x[1:]+bend/2*x[1:]@x[1:]
        slope = np.sqrt(m*m-2*bend*g)
        assert slope > cfg['transverse_floor'] and g > 0
        y = x-(2*g/(m+slope))*k
        u = frame_at(y)
        E = -inner(u, k)
        return np.r_[y, k/E-u, np.log(E/(-inner(frame_at(x), k)))], u

    def nested(params, word):
        obs, u = ray(params)
        if not word:
            return obs
        def sample(delta):
            return nested({**params, word[0]: delta}, word[1:])
        w = diff(sample, step)
        w[4:8] += u*inner(u, w[4:8])
        return w
    return nested(dict.fromkeys(bits, 0.), order)


def unit(v):
    return v/np.linalg.norm(v)


rng = np.random.default_rng(cfg['seed'])
rows = []
for i in range(frame['ray_count']):
    d0 = unit(rng.normal(size=3))
    space = unit(rng.normal(size=3))
    sky = unit(np.cross(d0, rng.normal(size=3)))
    expected, residual, integral_error, boundary, shift = family(d0, space, sky)
    for order, prediction in zip(orders, expected):
        errors = [max(abs(prediction-measure(d0, space, sky, order, h))) for h in steps]
        rows.append([i+1, ''.join({1:'T', 2:'X', 4:'S'}[j] for j in order),
                     *errors, residual, integral_error, boundary, shift, *prediction[4:]])
peaks = np.max([row[2:9] for row in rows], axis=0)
assert np.all(np.isfinite(peaks)) and np.all(np.isfinite(fl_errors))
for errors in (fl_errors, peaks[:3]):
    assert errors[0] < cfg['coarse_gate'] and errors[2] < cfg['fine_gate']
assert max(peaks[3:5]) < tol
assert min(peaks[5:7]) > cfg['negative_control_minimum']
table('D13-rays.csv', 'ray order coarse medium fine commutator integral boundary shift '
      'direction_t direction_x direction_y direction_z log_redshift', rows)

# Manufactured residual on a received sky. The common log factor is arbitrary.
def dipole(k, amplitude, count, common):
    mu, weight = np.polynomial.legendre.leggauss(count)
    z = Jet(0., 1., 1., 1.)
    beta = z.compose(0., amplitude*k, 0., -amplitude*k**3)
    r = beta*mu + common*(1+z+z*z+z*z*z)
    w = np.exp(r[0])
    sky = r.compose(w, w, w, w)
    den = Jet.fields(np.dot(weight, v)/2 for v in sky.d)
    num = Jet.fields(np.dot(weight*mu, v)/2 for v in sky.d)
    return (num/den)[7]


modes = []
sky_error = 0.
for k in cfg['modes']:
    for power in cfg['mode_powers']:
        alpha = k**(-power)
        exact = -k**3*(alpha/3+2*alpha**3/15)
        measured = [dipole(k, alpha, n, c) for n in cfg['quadrature_orders']
                    for c in (0., 1.)]
        error = max(abs(v/exact-1) for v in measured)
        sky_error = max(sky_error, error)
        # One ordered spatial word in the D10 bound. The mean is >= 1
        # by convexity after the common factor is removed.
        bounds = [alpha*k**j for j in range(4)]
        _, low = envelopes([1., 0., 0., 0.], np.zeros(4), np.ones(3), bounds, 1.)
        assert abs(exact) <= low[3]
        modes.append([k, power, alpha, exact, measured[-1], k*abs(exact), k*low[3]])
assert sky_error < tol, sky_error
table('D13-sky.csv', 'k p amplitude dipole_zzz quadrature ratio upper_ratio', modes)

# Local PSTF projection. Include all independent shear components and
# unrelated monopoles and dipoles, which must disappear on projection.
projection_error = 0.
for nodes in cfg['quadrature_orders']:
    e, weights = sphere(nodes, 2*nodes)
    kernel = e[:, :, None]*e[:, None, :]-np.eye(3)/3
    for i, j in [(0, 0), (1, 1), (0, 1), (0, 2), (1, 2)]:
        S = np.zeros((3, 3))
        S[i, j] = S[j, i] = 1.
        S -= np.eye(3)*np.trace(S)/3
        P = rng.normal()+e@rng.normal(size=3)-4*np.sum((e@S)*e, axis=1)
        quad = np.einsum('n,nij->ij', weights*P, kernel)
        projection_error = max(projection_error, np.max(abs(quad+8*S/15)))
assert projection_error < tol

report = f"""D13 | Ordered third derivatives and the smallness audit
Fourth-order centred differences at steps {steps}
FL | {len(z)} direction cosines, maximum component error by step
{fl_errors[0]:.6g}  {fl_errors[1]:.6g}  {fl_errors[2]:.6g}
Rotating geodesic frame | {len(rows)} ray and ordering combinations
{peaks[0]:.6g}  {peaks[1]:.6g}  {peaks[2]:.6g}
Unit direction and both adjacent swaps  {peaks[3]:.6g}
Integrated log redshift vs endpoint ratio  {peaks[4]:.6g}
Peak effect of omitting all lower-limit terms  {peaks[5]:.6g}
Peak effect of omitting the third entry shift alone  {peaks[6]:.6g}
Manufactured residual | {len(modes)} cases, two sky resolutions, two common factors
Peak relative third dipole derivative error  {sky_error:.6g}
Local shear projection, five independent tensors  {projection_error:.6g}
Conditional estimates only. No self-gravitating rotating stability claim.
"""
print(report, end='')
(root/'diagnostics/D13-checks.txt').write_text(report)
