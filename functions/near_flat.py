"""Signed curvature control within exact FLRW; never extends the P1 simplex.

The branch certificate applies to this fixed (m,r,H0) family, over the
configured finite interval. Negative curvature *density* is allowed (closed
spatial geometry). No log of a signed contribution, clipping or projection.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from flrw import HISTORIES, N_EXP, deceleration
from p2 import CONFIG as P2, normal_rhs, physical_rhs

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT/"config/near-flat.json").read_text())
M, R, _, L0 = HISTORIES["flat"]
LO, HI = CONFIG["N_min"], CONFIG["N_max"]


def positive_domain():
    """Exact finite-interval positivity inequalities for all N, not grid sampling.

    a^4 E² = P0(a) + delta a²(1-a²). For a<1, lower bound on
    delta is -min P0/[a²(1-a²)]. The derivative has one positive zero.
    For a>1, the upper-bound ratio decreases strictly to L0.
    """
    alo, ahi = np.exp(LO), np.exp(HI)
    if not 0 < alo < 1 < ahi:
        raise ValueError("Expected an interval straddling N=0")
    polynomial = lambda a: 2*L0*a**4 + 3*M*a**3 + 4*R*a*a - M*a - 2*R
    astar = brentq(polynomial, 0., 1., xtol=1e-15)
    amin = max(alo, astar)
    p0 = lambda a: R + M*a + L0*a**4
    lower = -p0(amin)/(amin**2*(1-amin**2))
    upper = p0(ahi)/(ahi**2*(ahi**2-1))
    return float(lower), float(upper), float(np.log(amin)), float(np.log(ahi))


def initial(delta):
    """Guard whole interval before any normalisation; positive Lambda only."""
    delta = float(delta)
    lower, upper, _, _ = positive_domain()
    # A roundoff-size guard excludes numerically ambiguous exact boundary values.
    margin = 64*np.finfo(float).eps*max(1.,abs(lower),abs(upper))
    if not np.isfinite(delta) or not lower+margin < delta < upper-margin:
        raise ValueError("E² positivity on complete configured interval not certified")
    L = L0-delta
    if L <= 0:
        raise ValueError("This near-flat experiment requires positive Lambda")
    return np.array([M,R,delta,L])


def exact_signed(N, delta):
    N = np.asarray(N,dtype=float)
    if np.any(~np.isfinite(N)) or np.any(N < LO) or np.any(N > HI):
        raise ValueError("Time outside certified interval")
    x0 = initial(delta)
    u = x0*np.exp(-N[...,None]*N_EXP)
    E2 = u.sum(axis=-1)
    if np.any(E2 <= 0) or not np.all(np.isfinite(E2)):
        raise ValueError("Nonpositive or nonfinite signed Friedmann sum")
    x = u/E2[...,None]
    q = (0.5*u[...,0]+u[...,1]-u[...,3])/E2
    return x,E2,q


def q_plus_one(N,delta):
    """Evaluate tiny q+1 directly, avoiding cancellation of 1+q."""
    x,_,_ = exact_signed(N,delta)
    return 1.5*x[...,0]+2*x[...,1]+x[...,2]


def minimum_E2(delta):
    """Global interval minimum: E²' has at most one positive zero in a."""
    initial(delta)
    times=[LO,HI]
    if delta < 0:
        a=(3*M+np.sqrt(9*M*M+32*abs(delta)*R))/(4*abs(delta))
        N=np.log(a)
        if LO < N < HI:
            times.append(N)
    vals=exact_signed(np.array(times),delta)[1]
    i=int(np.argmin(vals))
    return float(vals[i]),float(times[i])


def accel_N(delta):
    """q numerator decreases strictly for positive M,R,L; unique root."""
    L=initial(delta)[3]
    f=lambda n: .5*M*np.exp(-3*n)+R*np.exp(-4*n)-L
    if f(LO)<=0 or f(HI)>=0:
        raise ValueError("Acceleration transition not bracketed")
    return float(brentq(f,LO,HI,xtol=1e-14))


def sensitivities(N):
    """Exact derivatives at delta=0 with fixed matter, radiation, H0."""
    N=np.asarray(N,float)
    _,B,q0=exact_signed(N,0)
    A=np.exp(-2*N)-1
    return np.exp(-2*N)/B, (1-q0*A)/B, A/B


def accel_sensitivity():
    N=accel_N(0)
    return 1/(1.5*M*np.exp(-3*N)+4*R*np.exp(-4*N))


def integrate(delta,end,setting):
    x0=initial(delta)
    b=max(N_EXP[x0!=0]) if end<0 else min(N_EXP[x0!=0])
    times=np.linspace(0,end,int(abs(end)*CONFIG["samples_per_e_fold"])+1)
    rtol,atol=setting["rtol"],setting["density_atol"]
    common=dict(method=setting["method"],rtol=rtol,t_eval=times,dense_output=True)
    y=solve_ivp(normal_rhs,(0,end),np.r_[x0,0.],
                atol=[atol]*4+[rtol*P2["log_hubble_atol_fraction"]],**common)
    p=solve_ivp(physical_rhs,(0,end),np.r_[x0,1.],
                args=(b,),atol=[atol]*4+[rtol*P2["scaled_hubble2_atol_fraction"]],**common)
    if not y.success or not p.success:
        raise RuntimeError(f"Failed ODE integration {delta=} {end=}")
    raw=y.y[:4].T
    w=p.y[:4].T
    Y=p.y[4]
    if not np.all(np.isfinite(y.y)) or not np.all(np.isfinite(p.y)) or np.any(Y<=0):
        raise AssertionError("Nonfinite state or nonpositive physical H²")
    # Sign tests apply to each occupied term; curvature is not clipped.
    occupied=x0!=0
    if not (np.all(raw[:,~occupied]==0) and np.all(w[:,~occupied]==0)
            and np.all(raw[:,occupied]*x0[occupied]>0)
            and np.all(w[:,occupied]*x0[occupied]>0)):
        raise AssertionError("Conservation of exact support or sign failed")
    exact,E2,q=exact_signed(times,delta)
    h=np.exp(y.y[4])
    E2_phys=Y*np.exp(-b*times)
    friedmann=w.sum(axis=1)*np.exp(-b*times)
    qnum=deceleration(raw)
    qroot=accel_N(delta)
    errors={
        "fraction_abs":np.max(abs(raw-exact)),
        "constraint_abs":np.max(abs(raw.sum(axis=1)-1)),
        "occupied_fraction_rel":np.max(abs(raw[:,occupied]/exact[:,occupied]-1)),
        "normalised_H_rel":np.max(abs(h/np.sqrt(E2)-1)),
        "physical_H2_rel":np.max(abs(E2_phys/E2-1)),
        "physical_Friedmann_rel":np.max(abs(E2_phys-friedmann)/E2),
        "physical_fraction_abs":np.max(abs(w/Y[:,None]-exact)),
        "q_abs":np.max(abs(qnum-q)),
        "acceleration_root_N_abs":0.,
        "curvature_peak_abs":0.
    }
    peak_ref=exact_signed(qroot,delta)[0][2]
    if min(0,end)<=qroot<=max(0,end):
        gn=lambda N:float(deceleration(y.sol(N)[:4]))
        nroot=brentq(gn,min(0,end),max(0,end),xtol=1e-14)
        errors["acceleration_root_N_abs"]=abs(nroot-qroot)
        errors["curvature_peak_abs"]=abs(y.sol(nroot)[2]-peak_ref)
    else:
        nroot=None
    for k,v in errors.items():
        if not np.isfinite(v) or v>CONFIG["gates"][k]:
            raise AssertionError(f"{setting['name']} {delta=} {end=} {k}={v}")
    rows=np.column_stack([times,exact,raw,w/Y[:,None],E2,E2_phys,
                          q,qnum,h,raw.sum(axis=1)-1,(E2_phys-friedmann)/E2])
    return errors,rows,nroot,peak_ref,y.nfev,p.nfev
