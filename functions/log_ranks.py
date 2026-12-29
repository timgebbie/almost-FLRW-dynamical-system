"""D16. Orthogonal angular projections in a geodesic dust rest space."""
import numpy as np
from scipy.special import sph_harm_y
from transverse import BASIS


def harmonics(e, degree):
    """Real harmonics orthonormal for dOmega/(4 pi), one column per mode."""
    theta = np.arccos(e[:, 2])
    phi = np.arctan2(e[:, 1], e[:, 0])
    cols = [np.sqrt(4*np.pi)*sph_harm_y(degree, 0, theta, phi).real]
    for m in range(1, degree+1):
        y = np.sqrt(8*np.pi)*sph_harm_y(degree, m, theta, phi)
        cols.extend([y.real, y.imag])
    return np.column_stack(cols)


def response(e, grad):
    """Columns give 4 s_X - (X e - s_X e).grad_S L for the D1 basis."""
    xe = np.einsum('aij,nj->nai', BASIS, e)
    s = np.einsum('nai,ni->na', xe, e)
    tangents = xe-s[:, :, None]*e[:, None, :]
    return 4*s-np.einsum('nai,ni->na', tangents, grad)


def forcing(e, horizontal, K, grad):
    """Project this right hand side onto degrees >= 2 before inversion."""
    return -horizontal+np.sum((e@K.T)*grad, axis=1)


def recover(A, b, floor):
    """Least squares in the angular RMS norm, rejecting deficient columns."""
    if not np.isfinite(floor) or floor < 0 or A.shape[0] < A.shape[1]:
        raise ValueError("Invalid inverse parameters")
    x, _, rank, sv = np.linalg.lstsq(A, b, rcond=None)
    if rank != A.shape[1] or sv[-1] <= floor:
        raise ValueError("Insufficient shear rank or margin")
    return x, np.linalg.norm(A@x-b)


def squared_gains(a):
    """Rows 2,4,6. Columns are diagonal and off-diagonal, per unit shear."""
    return np.array([[32*(a-7)**2/735, 32*(2*a+21)**2/6615],
                     [128*a*a/29645, 32*a*a/29645],
                     [1024*a*a/33033, 42496*a*a/1486485]])
