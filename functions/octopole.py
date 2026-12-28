"""D9. Normalised brightness moments in the physical geodesic dust frame."""
from itertools import combinations, permutations
import numpy as np
from transverse import ID, moments


def stf3(t):
    """Orthogonal PSTF projection on the three displayed indices."""
    sym = sum(t.transpose(p) for p in permutations(range(3))) / 6
    trace = np.einsum('aab->b', sym)
    term = np.einsum('a,bc->abc', trace, ID)
    return sym - (term + term.transpose(1, 0, 2) + term.transpose(1, 2, 0)) / 5


def fifth(e, w, F, v, R):
    """Remove the ten single and fifteen double traces of the raw fifth moment."""
    M = np.einsum('n,na,nb,nc,nd,ne->abcde', w*F, e, e, e, e, e)
    for a, b in combinations('abcde', 2):
        rest = ''.join(c for c in 'abcde' if c not in (a, b))
        M -= np.einsum(f'{a}{b},{rest}->abcde', ID, R) / 9
        for c, d in combinations(rest, 2):
            if a < c:
                i = next(j for j in rest if j not in (c, d))
                M -= np.einsum(f'{a}{b},{c}{d},{i}->abcde', ID, ID, v) / 35
    return M


def rhs(e, w, F, DF, g, sigma, K):
    """Rank-three equation. DF[n,i] is a horizontal derivative at fixed direction."""
    v, P, R, U = moments(e, w, F)
    M = fifth(e, w, F, v, R)
    S = np.einsum('n,ni,ni', w, DF, e) + v@g + np.sum(P*sigma)
    # DF has zero mean. Subtract the uniform sky in the affine D1 moment routine.
    _, _, _, U0 = moments(e, w, np.ones_like(F))
    DP = np.einsum('n,ni,na,nb->iab', w, DF, e, e)
    DU = np.array([moments(e, w, 1 + d)[3] - U0 for d in DF.T])
    streaming = np.einsum('iiabc->abc', DU) + np.einsum('d,dabc->abc', g, U)
    streaming += (3/7)*stf3(DP + np.einsum('a,bc->abc', g, P))
    skew = stf3(np.einsum('ad,dbc->abc', K, R))
    shear = stf3(np.einsum('ad,dbc->abc', sigma, R))
    high = 2*np.einsum('de,abcde->abc', sigma, M)
    low = -(6/7)*stf3(np.einsum('ab,c->abc', sigma, v))
    return S*R - streaming - 3*skew - (5/3)*shear + high + low


def kernel(phase, nodes):
    """D3 projected octopole and derivative from direct angular quadrature."""
    z, weights = np.polynomial.legendre.leggauss(nodes)
    weight = weights*(1-z*z)**3*(143*z**4-66*z*z+3)/320
    phase_z = np.asarray(phase)[..., None]*z
    return np.cos(phase_z)@weight, -np.sin(phase_z)@(z*weight)
