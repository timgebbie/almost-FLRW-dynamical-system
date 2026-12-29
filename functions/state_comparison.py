"""D17. Signed 1+3 observables on matched dust worldlines in D2 and D4.

Units c=H_ref=1. N is the logarithmic volume change divided by three.
All D4 spatial sites are retained until the sampling step in the test.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from bianchi import Model, integrate, lagrangian
from plane import evolve


def bianchi_state(model, times, end, samples, d2):
    """Integrate the inverse expansion rate, then invert this monotone clock."""
    settings = d2["settings"][-1]
    n, a, b, *_ = integrate(model, end, settings, d2["guard"], samples)
    clock = CubicSpline(n, np.exp(-a[:, 1])).antiderivative()
    if times[0] < 0 or times[-1] > clock(end) or np.any(np.diff(clock(n)) <= 0):
        raise ValueError("D2 proper time outside the expanding comparison interval")
    N = np.array([brentq(lambda x: clock(x)-t, 0, end, xtol=1e-15) for t in times])
    beta, logh, S = CubicSpline(n, a)(N).T
    _, V, Y, R, Z = CubicSpline(n, b)(N).T
    h = np.exp(logh)
    m0, r0, lam = model.densities
    m = m0*np.exp(-3*N)
    J, A = np.array([lagrangian(x, model.eta, settings["angular_nodes"])[:2]
                     for x in beta]).T
    r, P = r0*np.exp(-4*N)*J, A-1/3
    s = h*S
    E = h*s-s*s/2-r*P/2
    q = (m+2*r-2*lam+3*s*s)/(6*h*h)
    C = 1-(m+r+lam+.75*s*s)/(3*h*h)
    zero = np.zeros_like(h)
    fields = dict(N=N, h=h, m=m, r=r, S=S, E=E/h**2, K=zero, q=q, P=P, v=zero,
                  grad_H=zero, grad_m=zero, grad_log_r=zero, grad_P=zero,
                  C=C, J=zero, A=N+beta, B=N-beta/2, volume=np.exp(3*N))
    # Independently evolved energy, shear and electric Weyl in System B.
    checks = np.stack([np.sqrt(V*np.exp(-3*N))-h, Y*np.exp(-3*N)-s,
                       R*np.exp(-4*N)-r, Z*np.exp(-3*N)-E, clock(N)-times])
    return fields, checks


def plane_state(anchor, mode, amp, times, resolution, observe=None):
    """Replay D4, preserving the spatial fields and offering the full sky to a caller.

    Optional observe(index, y, W, z) receives a copy of the D4 state including
    brightness at every spatial and angular node, quadrature weights and directions.
    """
    if not np.allclose(times, np.linspace(0, times[-1], len(times)), rtol=0, atol=1e-14):
        raise ValueError("D4 requires uniform elapsed times beginning at zero")
    m0, _, _ = Model(anchor, 0, amp).densities
    snapshots = []

    def record(y, D, W, z, r0, rhs):
        if observe is not None:
            observe(len(snapshots), y.copy(), W.copy(), z.copy())
        A, B, X, Y = y[:4]
        h = (X+2*Y)/3
        s = X-h
        m = m0*np.exp(-A-2*B)
        r, j, p, _ = r0*(W@y[4:])
        P = p/r-1/3
        db = D(D(B))
        E = h*s-.5*s*s-2*db/3-.5*r*P
        rates = rhs(y)
        sd = 2*(rates[2]-rates[3])/3
        E_kin = -sd-2*h*s-.5*s*s+.5*r*P
        rt, jt = r0*(W[:2]@rates[4:])
        vd = (jt-j*rt/r)/r
        snapshots.append(dict(E=E/h**2, m=m, grad_H=D(h), grad_m=D(m),
                              grad_log_r=D(np.log(r)), grad_P=D(P), A=A.copy(), B=B.copy(),
                              volume=np.exp(A+2*B), E_error=E-E_kin, ds=sd, dv=vd))

    u = evolve(anchor, mode, amp, times[-1], len(times), resolution, record)
    state = {key: np.stack([row[key] for row in snapshots]) for key in snapshots[0]}
    checks = {key: state.pop(key) for key in ("E_error", "ds", "dv")}
    for name, i in dict(h=0, S=1, P=2, v=3, K=4, q=5, C=7, J=8, N=11, r=12).items():
        state[name] = u[:, i]
    checks["balances"] = u[:, 13:]
    return state, checks
