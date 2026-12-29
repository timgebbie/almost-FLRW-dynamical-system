"""D14. Shear from the centred integrated log residual in geodesic dust.

PSTF matrices use the orthonormal basis of D1. Inputs refer to one rest
space. No angular derivatives of the supplied residual are needed.
"""
import numpy as np
from transverse import BASIS, ID, projected_coordinates, pstf


def quadrupole(e, weights, scalar):
    """Uniform sky average of e_<i e_j> times a scalar, with arbitrary mean."""
    return pstf(e.T @ ((weights*scalar)[:, None]*e))


def centred(weights, values):
    return values - weights@values


def shear_matrix(e, weights, rho):
    """Matrix of the self-adjoint shear operator, including 8/15 times I."""
    q = quadrupole(e, weights, rho)

    def action(x):
        scalar = np.sum((e@x)*e, axis=1)
        return 2*pstf(x@q)-5*quadrupole(e, weights, rho*scalar)
    return 8/15*np.eye(5)+np.column_stack([projected_coordinates(action(x)) for x in BASIS])


def spin_action(K, q):
    """K_ab=epsilon_abc omega^c. Only the residual quadrupole enters."""
    return K@q-q@K


def shear_from_moments(M, T, spin, floor=0.):
    """Invert only on the positive branch, with no clipping or regularisation."""
    if not np.isfinite(floor) or floor < 0 or not np.all(np.isfinite(M)):
        raise ValueError("Invalid margin or matrix")
    if not np.allclose(M, M.T, rtol=0., atol=1e-12):
        raise ValueError("Expected a self-adjoint operator")
    gap = np.linalg.eigvalsh(M)[0]
    if gap <= floor:
        raise ValueError("Insufficient positive margin")
    b = -projected_coordinates(T+spin)
    if not np.all(np.isfinite(b)):
        raise ValueError("Invalid forcing")
    return np.einsum("i,iab->ab", np.linalg.solve(M, b), BASIS), gap


def evaluate(e, weights, r, horizontal, K):
    """horizontal is the centred dot derivative plus e^a D_a rho.

    Quadrupole projection removes the derivative of the mean. It is
    therefore also valid to supply the horizontal derivative of r here.
    """
    rho = centred(weights, r)
    M = shear_matrix(e, weights, rho)
    T = quadrupole(e, weights, horizontal)
    q = quadrupole(e, weights, rho)
    spin = spin_action(K, q)
    shear, gap = shear_from_moments(M, T, spin)
    bound = (np.linalg.norm(T)+np.linalg.norm(spin))/gap
    return shear, gap, bound, M, T, spin


def angular_velocity(e, shear, K):
    y = e@(shear+K).T
    return -y+np.sum(e*y, axis=1)[:, None]*e
