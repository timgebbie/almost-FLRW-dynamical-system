"""D11. Test projected propagation against independently intersected light rays."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from characteristics import entry
from ray_variation import crossing, fl_entry_derivative, variations, comparison
from transverse import sphere

cfg = json.loads((root/'config/d11.json').read_text())
prev = json.loads((root/'config/d10.json').read_text())
tol, gate = cfg['projection_gate'], cfg['difference_gate']
step = cfg['finite_step']
rng = np.random.default_rng(cfg['seed'])


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def diff(f, h):
    return (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)


# Tilted FL inlet. Vary the event and the ray independently.
Z, t, d = prev['event_Z'], prev['event_eta'], prev['section_depth']
z = np.linspace(-cfg['maximum_cosine'], cfg['maximum_cosine'], cfg['entry_nodes'])
Zi, ti = entry(Z, t, z, d)
fl_err = 0.
derivs = []
for a, b, c in np.eye(3):
    predicted = np.array(fl_entry_derivative(Zi, ti, t, z, d, a, b, c))
    measured = diff(lambda h: np.array(entry(Z+h*a, t+h*b, z+h*c, d)), step)
    fl_err = max(fl_err, np.max(abs(predicted-measured)))
    assert np.max(abs(predicted[0]-z*predicted[1]-a+z*b+(t-ti)*c)) < tol
    derivs.append(predicted)
assert fl_err < gate
table('D11-entry.csv', ['z', 'Z_in', 'eta_in', 'dZi_dZ', 'dZi_dt', 'dZi_dz', 'dti_dz', 'fd_Zi_z', 'fd_ti_z'],
      zip(z, Zi, ti, derivs[0][0], derivs[1][0], derivs[2][0], derivs[2][1], *measured))
for invalid in [0., 1.e-12, np.nan]:
    try:
        crossing(1., invalid, 1.e-8)
    except ValueError:
        continue
    raise AssertionError('Failed to reject an invalid transverse margin')

# Kinematic check only. In an inertial frame the worldlines have velocity A b
# at label b and position (1+t A)b. The null paths are straight in this frame.
A = np.array(cfg['velocity_gradient'])
normal = np.r_[1., cfg['inlet_tilt']]
offset = cfg['inlet_offset']
assert np.linalg.norm(normal[1:]) < 1
# The unvaried rays stay in a regular neighbourhood of the origin.
# |v| <= b/(1-b) where b bounds |t| ||A|| on the ray.
assert offset*np.linalg.norm(A, 2)/(1-np.linalg.norm(normal[1:])) < .5
assert np.linalg.norm(A-A.T) > 0
metric = np.diag([-1., 1., 1., 1.])


def dot(X, Y):
    return X@metric@Y


def frame(p):
    C = np.linalg.solve(np.eye(3)+p[0]*A, A)
    v = C@p[1:]
    gamma = 1/np.sqrt(1-v@v)
    u = gamma*np.r_[1., v]
    h = np.eye(4) + np.outer(u, u@metric)
    dv = np.column_stack((-C@v, C))
    B = gamma*h[:, 1:]@dv
    return u, h, B


def unit(x):
    return x/np.linalg.norm(x)


def direct(origin, direction):
    """No variational equations. Intersect a straight null ray with G=0."""
    k = np.r_[1., unit(direction)]
    pos = origin - k*(offset+normal@origin)/(normal@k)
    ui = frame(pos)[0]
    E = -dot(ui, k)
    Eo = -dot(frame(origin)[0], k)
    return np.r_[pos, k/E-ui, np.log(E/Eo)]


def propagate(direction, Xo, angle, omit_curvature=False):
    k = np.r_[1., direction]
    stop = -offset/(normal@k)
    u0, _, B0 = frame(np.zeros(4))
    e0 = k-u0
    eta0 = np.r_[0., angle]-B0@Xo + e0*dot(e0, B0@Xo)
    start = np.r_[Xo[0], 0., Xo[1:], eta0, 0.]
    # Integrate along the reference ray using inertial time as quadrature
    # variable. The neighbouring fields are still varied at fixed dust length.
    def rhs(lam, state):
        u, h, B = frame(lam*k)
        E = -dot(u, k)
        e = k/E-u
        tau, xi, eta = state[0], state[1:5], state[5:9]
        X = tau*u + xi
        grad = h@(frame(lam*k + 1.e-20j*X)[2].imag/1.e-20)@e
        Be, Bxi = B@e, B@xi
        curvature = Bxi*dot(Be, e) - Be*dot(Bxi, e)
        dtau, dxi, deta, dQ = variations(
            e, B, grad, 0*curvature if omit_curvature else curvature,
            tau, xi, eta, dot)
        return E*np.r_[dtau, dxi+u*dot(Be, xi), deta+u*dot(Be, eta), dQ]

    sol = solve_ivp(rhs, (0., stop), start, method='DOP853',
                    atol=cfg['atol'], rtol=cfg['rtol'])
    assert sol.success
    residual = 0.
    for lam, state in zip(sol.t, sol.y.T):
        u, h, B = frame(lam*k)
        E = -dot(u, k)
        e = k/E-u
        n = u+e
        tau, xi, eta = state[0], state[1:5], state[5:9]
        X = tau*u + xi
        residual = max(residual, abs(dot(e, eta)), abs(dot(u, eta)), abs(dot(u, xi)),
                       abs(E*dot(n, X)-dot(k, Xo)), max(abs(B@u)), abs(dot(e, e)-1))
    shift = crossing(normal@X, normal@n, 1.e-8)
    Q = dot(e, B@e)
    predicted = np.r_[X+shift*n, eta+shift*(-B@e+Q*e), -state[-1]-Q*shift]
    return predicted, h, residual, abs(Q*shift), abs(tau-start[0])


rows = []
for i in range(cfg['ray_count']):
    direction = unit(rng.normal(size=3))
    tangent = unit(np.cross(direction, rng.normal(size=3)))
    for label, Xo, angle in [('angular', np.zeros(4), tangent),
                             ('spatial', np.r_[0.,unit(rng.normal(size=3))], np.zeros(3)),
                             ('temporal', np.eye(4)[0], np.zeros(3))]:
        predicted, h, residual, boundary, time_shift = propagate(direction, Xo, angle)
        miss = propagate(direction, Xo, angle, True)[0]
        errors = []
        for delta in [step, cfg['second_step']]:
            obs = diff(lambda s: direct(s*Xo, direction+s*angle), delta)
            obs[4:8] = h@obs[4:8]
            errors.append(max(abs(predicted-obs)))
        rows.append([i, label, *errors, residual, max(abs(miss-obs)), boundary, time_shift])
data = np.array([r[2:] for r in rows])
peaks = data.max(axis=0)
assert max(peaks[:2]) < gate and peaks[2] < tol, peaks
assert min(peaks[3:]) > cfg['negative_control_minimum'], peaks
table('D11-rays.csv', ['ray', 'variation', 'error_h1', 'error_h2', 'constraint',
                       'no_curvature_error', 'boundary_amplitude', 'time_shift'], rows)

# A common rotation preserves the angular rank. Direction-dependent angles
# need not. This manufactured comparison has no redshift weight.
e, w = sphere(prev['sky_nodes'], prev['azimuths'])
alpha = prev['fourth_amplitude']
x = e[:, 0]
p = x + 1j*e[:, 1]
S3 = (p**3).imag
def project(beta, field):
    sky = 1 + alpha*((p*np.exp(1j*beta*field))**4).real
    return (w@(sky*S3))/(w@sky)


angles = np.linspace(-cfg['maximum_angle'], cfg['maximum_angle'], cfg['sky_samples'])
rigid = np.array([project(s, 1.) for s in angles])
varying = np.array([project(s, x) for s in angles])
slope = diff(lambda s: project(s, x), step)
assert max(abs(rigid)) < tol and abs(slope + 128*alpha/315) < tol
assert cfg['maximum_angle'] < 1
fine, wf = sphere(2*prev['sky_nodes'], 2*prev['azimuths'])
pf = fine[:, 0] + 1j*fine[:, 1]
fine_results = []
for s in angles:
    sky = 1 + alpha*((pf*np.exp(1j*s*fine[:, 0]))**4).real
    fine_results.append((wf@(sky*(pf**3).imag))/(wf@sky))
sky_change = max(abs(fine_results-varying))
assert sky_change < tol
table('D11-sky.csv', ['beta', 'rigid', 'directional', 'tangent'],
      zip(angles, rigid, varying, -128*alpha*angles/315))
# Random local algebra only. Compare radial derivatives, retaining arbitrary
# skew curvature actions, against the positive envelopes in both directions.
def split(Y):
    sym = (Y+Y.T)/2
    return np.trace(Y)/3, sym-np.eye(3)*np.trace(Y)/3, (Y-Y.T)/2


def op(Y):
    return np.linalg.norm(Y, 2)


for _ in range(cfg['algebra_cases']):
    e0 = unit(rng.normal(size=3))
    xi = rng.normal(size=3)
    eta = np.cross(e0, rng.normal(size=3))
    tau = rng.normal()
    X = np.r_[tau, xi]
    B = rng.normal(size=(3, 3))
    H0, shear, spin = split(B)
    derivatives = [split(M) for M in rng.normal(size=(4, 3, 3))]
    curvatures = [split(M)[2] for M in rng.normal(size=(4, 3, 3))]
    dB = sum(x*(h*np.eye(3)+s+k) for x, (h,s,k) in zip(X, derivatives))
    R = sum(x*M for x, M in zip(X, curvatures))
    dtau, dxi, deta, dQ = variations(e0, B, dB@e0, R@e0, tau, xi, eta)
    ds, dk = [np.linalg.norm([op(v[j]) for v in derivatives]) for j in (1, 2)]
    M = comparison(abs(H0), op(shear), op(spin), ds, dk, np.linalg.norm(list(map(op, curvatures))))
    radial = [abs(dtau), abs(unit(xi)@dxi), abs(unit(eta)@deta)]
    assert np.all(radial <= M@np.array([abs(tau), np.linalg.norm(xi), np.linalg.norm(eta)]) + tol)
    assert abs(dQ-(e0@dB@e0+2*eta@shear@e0)) < tol
report = f"""D11 | v1.1.0-dev.3 | projected first variations
PASS {len(z)} D10 directions, 3 inlet derivatives each, maximum error {fl_err:.5g}
PASS {cfg['algebra_cases']} local comparison and energy variations
PASS three invalid transverse margins rejected
PASS {len(rows)} rotating geodesic frame variations, maximum errors {peaks[0]:.5g}, {peaks[1]:.5g}
PASS projection, tangency and null pairing residual {peaks[2]:.5g}
CONTROL maximum error without projected curvature {peaks[3]:.5g}
CONTROL maximum omitted redshift endpoint term {peaks[4]:.5g}, time shift change {peaks[5]:.5g}
PASS {len(angles)} sky parameters, rigid leakage {max(abs(rigid)):.5g}, directional slope {slope:.10g}
PASS doubled angular resolution, maximum directional change {sky_change:.5g}
The flat rotating frame is kinematic. The sky maps are manufactured tests.
No self-gravitating rotating solution or uniform higher derivative bound is inferred.
"""
(root/'diagnostics/D11-checks.txt').write_text(report)
print(report)
