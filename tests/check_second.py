"""D12. Compare ordered variations to independent endpoint differences."""
import csv
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from characteristics import entry
from flrw import HISTORIES
from ray_variation import fl_entry_derivative
from second_variation import METRIC, boundary, dot, first, fl_second, second


def load(i):
    return json.loads((root/f'config/d{i}.json').read_text())


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(header)
        out.writerows(rows)


def diff(f, h):
    return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)


def mixed(f, h):
    return diff(lambda s: diff(lambda t: f(s, t), h), h)


p, prev, cfg = map(load, (10, 11, 12))
steps = cfg['steps']
tol, gate = cfg['identity_gate'], cfg['difference_gate']
assert len(steps) == 2 and steps[0] > steps[1] > 0
# Flat Planck-projected FL control in units of today's Hubble length.
Z, t, d = p['event_Z'], p['event_eta'], p['section_depth']
z = np.linspace(-prev['maximum_cosine'], prev['maximum_cosine'], prev['entry_nodes'])
assert max(abs(z))+4*max(steps) < 1
Zi, ti = entry(Z, t, z, d)
om, og, ok, ol = HISTORIES['flat']
assert ok == 0


def qprime(q):
    return -np.sqrt(og*q**4 + om*q**3 + ol)


def background(stop):
    sol = solve_ivp(lambda _, q: qprime(q), (0., stop), [1.], dense_output=True,
                    method='DOP853', rtol=cfg['background_rtol'],
                    atol=cfg['background_atol'], max_step=cfg['background_max_step'])
    assert sol.success and min(sol.y[0]) > 0
    return sol.sol


past, future = background(-2*d), background(t+4*max(steps))


def log_rates(q):
    l1 = qprime(q)/q
    return l1, 1.5*om*q + 2*og*q**2 - l1*l1


def fl_endpoint(data):
    pos, time = entry(*data, d)
    return np.array([pos, time, np.log(past(time)[0]/future(data[1])[0])])


Fi, Fii = log_rates(past(ti)[0])
Fo, Foo = log_rates(future(t)[0])
errors = []
for a, b in product(np.eye(3), repeat=2):
    Za, ta = fl_entry_derivative(Zi, ti, t, z, d, *a)
    Zb, tb = fl_entry_derivative(Zi, ti, t, z, d, *b)
    Zab, tab = fl_second(Zi, ti, t, z, d, a, b)
    term = Fi*tab
    Aab = Fii*ta*tb + term - Foo*a[1]*b[1]
    theory = np.array([Zab, tab, Aab])
    for step in steps:
        direct = mixed(lambda s, r: fl_endpoint([x+s*i+r*j for x, i, j in
                                                  zip((Z, t, z), a, b)]), step)
        errors.append(np.max(abs(theory-direct), axis=1))
    if a[2] and b[2]:
        table('D12-entry.csv', ['z', 'Z_zz', 'time_zz', 'log_redshift_zz', 'time_term',
                                 'rate_term', 'direct_log_redshift_zz'],
              zip(z, Zab, tab, Aab, term, Fii*ta*tb, direct[2]))
fl_peak = np.max(errors, axis=0)
assert max(fl_peak) < gate, fl_peak

# Flat kinematic control only. B is the derivative of the geodesic velocity.
A = np.array(prev['velocity_gradient'])
normal = np.r_[1., prev['inlet_tilt']]
offset = prev['inlet_offset']
rng = np.random.default_rng(cfg['seed'])
identity = np.eye(4)
zero = np.zeros(4)


def unit(v):
    return v/np.linalg.norm(v)


def dh(u, w):
    return np.outer(w, u@METRIC) + np.outer(u, w@METRIC)


def field(x, Y):
    """u, h, B and the inertial directional derivative of B at fixed Y."""
    C = np.linalg.solve(np.eye(3)+x[0]*A, A)
    v = C@x[1:]
    gamma = 1/np.sqrt(1-v@v)
    u = gamma*np.r_[1., v]
    h = identity + np.outer(u, u@METRIC)
    V = np.column_stack((-C@v, C))
    B = gamma*h[:, 1:]@V
    dC = -Y[0]*(C@C)
    dv = V@Y
    dV = np.column_stack((-dC@v-C@dv, dC))
    grad = gamma**2*(v@dv)*B + gamma*(dh(u, B@Y)[:, 1:]@V + h[:, 1:]@dV)
    return u, h, B, grad


def frame(x):
    """Independent normalisation for the directly intersected rays."""
    b = np.linalg.solve(np.eye(3)+x[0]*A, x[1:])
    v = A@b
    assert v@v < 1
    u = np.r_[1., v]/np.sqrt(1-v@v)
    return u, identity+np.outer(u, u@METRIC)


def initial(k, a, b):
    Xa, ka = a
    Xb, kb = b
    u, h, B, grad = field(zero, Xa)
    ua, ub, uab = B@Xa, B@Xb, grad@Xb
    kab = np.r_[0., -dot(ka, kb)*k[1:]]
    Ea, Eb = -dot(ua, k), -dot(ub, k)
    Eab = -dot(uab, k)-dot(ua, kb)-dot(ub, ka)
    ea, eb = ka-Ea*k-ua, kb-Eb*k-ub
    eab = kab-Ea*kb-Eb*ka+(2*Ea*Eb-Eab)*k-uab
    return np.r_[Xa, h@ea, Xb, h@eb, zero, h@(eab+dh(u, ua)@eb), 0.]


def evaluate(x, k, state, omit=False):
    Xa, va, Xb, vb, J, zeta = state[:24].reshape(6, 4)
    u, h, B, D = field(x, Xa)
    Db = field(x, Xb)[3]
    E = -dot(u, k)
    n = k/E
    e = n-u
    def C(Y, Z, v):
        return (B@Z)*dot(B@Y, v) - (B@Y)*dot(B@Z, v)
    Ba, Bb = h@D@h, h@Db@h
    Na, fa, vas, Qa = first(u, e, B, Xa, va, Ba, C)
    Nb, fb, vbs, Qb = first(u, e, B, Xb, vb, Bb, C)
    # Differentiate the inner projected gradient, including changes of Xb and h.
    eps = cfg['complex_step']
    D2 = field(x+1j*eps*Xa, Xb+1j*eps*J)[3].imag/eps
    P = dh(u, B@Xa)
    Bab = h@(P@Db+D2+Db@P)@h
    Wab = D@Xb+B@J
    # Covariant derivative of the projected curvature with its arguments fixed.
    M = h@D
    dC = ((M@Xb)*dot(B@n,e)+(B@Xb)*dot(M@n,e)
          -(M@n)*dot(B@Xb,e)-(B@n)*dot(M@Xb,e))
    Jr, zr, Qab = second(u, e, B, Xa, Xb, va, vb, J, zeta, Ba, Bb, Bab,
                         Wab, C, zero if omit else dC, zero)
    def lift(v, rate):
        return rate + u*dot(B@n, v)
    rate = E*np.r_[Na, lift(va, vas), Nb, lift(vb, vbs), Jr, lift(zeta, zr), Qab]
    return rate, (Xa, Na, fa, vas, Qa), (Xb, Nb, fb, vbs, Qb), C


def run(k, a, b, omit=False):
    stop = -offset/(normal@k)
    sol = solve_ivp(lambda lam, y: evaluate(lam*k, k, y, omit)[0],
                    (0., stop), initial(k, a, b), method='DOP853',
                    rtol=prev['rtol'], atol=prev['atol'])
    assert sol.success
    state = sol.y[:, -1]
    x = stop*k
    _, a1, b1, C = evaluate(x, k, state)
    u, h, B, _ = field(x, zero)
    n = k/(-dot(u, k))
    e = n-u
    Q = dot(e, B@e)
    f = Q*e-B@e
    _, fs, _, Qs = first(u, e, B, n, f, h@field(x, n)[3]@h, C)
    J, zeta = state[16:24].reshape(2, 4)
    pos, direction, loss, Ta, Tb, sab = boundary(
        n, Q, Qs, f, fs, a1, b1, J, zeta, -state[-1], normal, np.zeros((4,4)),
        cfg['transverse_floor'])
    va = state[4:8] - f*(normal@a1[0])/(normal@n)
    vb = state[12:16] - f*(normal@b1[0])/(normal@n)
    assert abs(dot(e, direction)+dot(va, vb)) < tol
    return np.r_[pos, direction, loss], C(Ta, Tb, e), abs(Q*sab), abs(loss+state[-1])


def measured(k, a, b, step):
    def ray(s, t):
        x = s*a[0]+t*b[0]
        v = np.r_[1., unit(k[1:]+s*a[1][1:]+t*b[1][1:])]
        y = x - v*(offset + normal@x)/(normal@v)
        u, h = frame(y)
        E = -dot(u, v)
        return y, v/E-u, h, np.log(E/(-dot(frame(x)[0], v)))
    def local(s):
        def sample(t):
            y, e, _, loss = ray(s, t)
            return np.r_[y, e, loss]
        dy, de, dA = np.split(diff(sample, step), [4, 8])
        return np.r_[dy, ray(s,0)[2]@de, dA]
    result = diff(local, step)
    result[4:8] = ray(0,0)[2]@result[4:8]
    return result


def rest_norm(v):
    return np.sqrt(max(0., dot(v, v)))


rows = []
for i in range(prev['ray_count']):
    d0 = unit(rng.normal(size=3))
    k = np.r_[1., d0]
    sky = (zero, np.r_[0., unit(np.cross(d0, rng.normal(size=3)))])
    space = (np.r_[0., unit(rng.normal(size=3))], zero)
    time = (identity[0], zero)
    for label, a, b in [('angular', sky, sky), ('mixed', space, sky), ('time-space', time, space)]:
        ab, comm, shift, full = run(k, a, b)
        ba = run(k, b, a)[0]
        missing = run(k, a, b, True)[0]
        errs = []
        for step in steps:
            obs = measured(k, a, b, step)
            rev = measured(k, b, a, step)
            errs.append(max(max(abs(ab-obs)), max(abs(ba-rev))))
        skew = ab[4:8]-ba[4:8]
        residual = max(max(abs(skew-comm)), max(abs(ab[:4]-ba[:4])),
                       abs(ab[-1]-ba[-1]), abs(normal@ab[:4]))
        rows.append([i, label, *errs, residual, rest_norm(skew), rest_norm(comm),
                     rest_norm(obs[4:8]-rev[4:8]), shift, full, max(abs(ab-missing))])
peaks = np.max([r[2:] for r in rows], axis=0)
assert max(peaks[:2]) < gate and peaks[2] < tol, peaks
assert min(peaks[3], *peaks[-3:]) > cfg['negative_control_minimum']
table('D12-rays.csv', ['ray','pair','error_h1','error_h2','identity_error',
                        'ordered_gap','curvature_norm','direct_gap','shift_term',
                        'boundary_terms','omit_curvature_gradient'], rows)

report = f"""D12 | Second variations in the geodesic frame
Curved FL entry | {len(z)} cosines x 9 ordered pairs, steps {steps}
Peak absolute errors for position, time and log redshift
{fl_peak[0]:.6g}  {fl_peak[1]:.6g}  {fl_peak[2]:.6g}
Rotating kinematic control | {len(rows)} cases in both orders
Peak absolute component errors by step  {peaks[0]:.6g}  {peaks[1]:.6g}  (limit {gate:g})
Position and scalar symmetry, crossing and direction commutator  {peaks[2]:.6g}
Unit direction second derivative checked separately within {tol:g}
Peak projected direction commutator norm  {peaks[3]:.6g}
Peak omitted Q times second entry shift  {peaks[-3]:.6g}
Peak omitted log redshift boundary correction  {peaks[-2]:.6g}
Peak component change without projected curvature gradient  {peaks[-1]:.6g}
Finite controls only. No uniform almost-EGS smallness conclusion.
"""
print(report, end='')
(root/'diagnostics/D12-checks.txt').write_text(report)
