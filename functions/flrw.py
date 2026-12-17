"""Exact expansion-normalised FLRW flow on the nonnegative density simplex.

Order is always matter, radiation, curvature, Lambda.
Curvature variable Omega_k = -K_GE; time N = log(a/a0).
No clipping or projection is performed inside the ODE.
"""
from pathlib import Path
import json
import numpy as np
from scipy.special import logsumexp

N_EXP = np.array([3., 4., 2., 0.])
LABELS = ("M", "R", "K", "D")
VERTICES = np.eye(4)
# Planck-normalised flat reference and illustrative open densities.
CONFIG = json.loads((Path(__file__).resolve().parents[1] / "config/p1.json").read_text())
HISTORIES = {name: np.array(x, dtype=float) for name, x in CONFIG["histories"].items()}


def initial_state(x):
    """Validate (do not renormalise) an initial state on the closed simplex."""
    x = np.asarray(x, dtype=float)
    if x.shape != (4,) or not np.all(np.isfinite(x)):
        raise ValueError("Expected four finite initial densities.")
    if np.any(x < 0) or abs(x.sum() - 1.) > 1e-12:
        raise ValueError("Expected nonnegative densities summing to one.")
    return x

def rhs(N, x):
    """Autonomous four-component RHS; accepts raw off-simplex solver states."""
    x = np.asarray(x)
    return (N_EXP @ x - N_EXP) * x

def deceleration(x):
    """q=-1+bar n/2 on the constraint surface; vectorised over rows."""
    return np.asarray(x) @ N_EXP / 2. - 1.

def exact(N, x0, N0=0.):
    """Analytic solution, vectorised in N, preserving zero components.

    Uses a log-sum-exp evaluation of the separate dilution laws. Input N
    may be scalar or an array. For a scalar the output shape is (4,).
    """
    x0 = initial_state(x0)
    N = np.asarray(N, dtype=float)
    if not np.all(np.isfinite(N)) or not np.isfinite(N0):
        raise ValueError("Times must be finite.")
    logx = np.full(4, -np.inf)
    np.log(x0, out=logx, where=x0 > 0)
    w = logx - (N[..., None] - N0) * N_EXP
    return np.exp(w - logsumexp(w, axis=-1, keepdims=True))

def hubble_ratio(N, x0, N0=0.):
    """H/H0 from Friedmann dilution laws in the specified expanding sector."""
    x0 = initial_state(x0)
    logx = np.full(4, -np.inf)
    np.log(x0, out=logx, where=x0 > 0)
    w = logx - (np.asarray(N, dtype=float)[..., None] - N0) * N_EXP
    return np.exp(.5 * logsumexp(w, axis=-1))

def reduced_rhs(N, y):
    """Independent coordinates (Omega_m, Omega_r, Omega_Lambda)."""
    m, r, L = y
    q = .5*m + r - L
    return np.array([(2*q-1)*m, 2*(q-1)*r, 2*(1+q)*L])

def xyz(x):
    """Affine density-coordinate embedding: Omega_k=1-m-r-L."""
    return np.asarray(x)[..., [0, 1, 3]]

def directed_edges():
    """Six invariant edges, directed by decreasing dilution exponent."""
    return [(i, j) for i in range(4) for j in range(4) if N_EXP[i] > N_EXP[j]]
