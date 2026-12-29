"""D15. Compare local inversions for one positive sky in geodesic dust."""
import numpy as np
from transverse import BASIS, moments, operators, projected_coordinates as coord
from residual import centred, quadrupole, shear_matrix, spin_action


def normalise_log(w, log_sky):
    """Normalise a log sky with a common shift to avoid overflow."""
    if not np.isfinite(log_sky).all():
        raise ValueError("Log brightness must be finite")
    y = np.exp(log_sky-np.max(log_sky))
    if np.min(y) <= 0:
        raise ValueError("Brightness outside positive floating point range")
    return y/(w@y)


def log_sky(w, F):
    if not np.isfinite(F).all() or min(F) <= 0:
        raise ValueError("Strict positivity required for logarithmic moments")
    return centred(w, np.log(F))


def invert(A, b, floor):
    """Require a singular-value margin. Return the smallest singular value."""
    if not np.isfinite(floor) or floor < 0:
        raise ValueError("Invalid margin")
    margin = np.linalg.svd(A, compute_uv=False)[-1]
    if margin <= floor:
        raise ValueError("Insufficient inverse margin")
    return np.linalg.solve(A, b), margin


def compare(e, w, F, Fdot, DF, K, floor):
    """Use normalised brightness and its horizontal derivatives only.

    DF has shape (number of sky nodes, 3). The first three unknowns of
    the ordinary moment block are the gradient of log radiation density.
    The log projection eliminates that gradient. All inputs are local.
    """
    L = log_sky(w, F)
    stream = Fdot+np.sum(DF*e, axis=1)
    div_v = np.trace(e.T@(w[:, None]*DF))
    v, P, R, U = moments(e, w, F)
    C, N, B, M = operators(v, P, R, U)
    r1 = e.T@(w*stream)-v*div_v
    r2 = quadrupole(e, w, stream)-P*div_v
    normal = np.block([[C, np.column_stack([N(X) for X in BASIS])],
                       [np.column_stack([coord(B(g)) for g in np.eye(3)]),
                        np.column_stack([coord(M(X)) for X in BASIS])]])
    spin = np.r_[K@v, coord(spin_action(K, P))]
    rhs = -np.r_[r1, coord(r2)]-spin
    y, normal_min = invert(normal, rhs, floor)
    folded = quadrupole(e, w, L)
    log_op = shear_matrix(e, w, L)
    forcing = -quadrupole(e, w, stream/F)
    z, log_min = invert(log_op, coord(forcing-spin_action(K, folded)), floor)
    omitted = np.linalg.solve(log_op, coord(forcing))

    def tensor(a):
        return np.einsum('i,iab->ab', a, BASIS)

    return y[:3], tensor(y[3:]), tensor(z), normal_min, log_min, tensor(omitted)


def cubic_operators(e, w, a):
    """Even, cubic-symmetric sky. Dipole and rank three vanish identically."""
    h4 = np.sum(e**4, axis=1)-3/5
    F = normalise_log(w, a*h4)
    L = log_sky(w, F)
    # For P=0 the ordinary operator is 2/3 I - <F s_X s_Y>.
    s = np.einsum('ni,aij,nj->na', e, BASIS, e)
    ordinary = (2/3)*np.eye(5)-s.T@((w*F)[:, None]*s)
    return F, ordinary, shear_matrix(e, w, L)


def legendre4(x):
    return (35*x**4-30*x*x+3)/8
