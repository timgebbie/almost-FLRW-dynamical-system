"""D12. Ordered differentiation on the rest bundle. The outer index is a."""
import numpy as np
from ray_variation import crossing, fl_entry_derivative

METRIC = np.diag([-1., 1., 1., 1.])


def dot(x, y):
    """Components in an orthonormal spacetime frame with signature -+++."""
    return x@METRIC@y


def first(u, e, B, X, eta, Ba, curvature):
    """Return nabla_a n, D_a f, the direction rate and Q_a."""
    Q = dot(e, B@e)
    W = B@X
    N = W + eta + u*dot(e, W)
    L = Ba@e + B@eta
    Qa = dot(eta, B@e) + dot(e, L)
    fa = -L + Qa*e + Q*eta
    return N, fa, fa + curvature(u+e, X, e), Qa


def second(u, e, B, Xa, Xb, va, vb, J, zeta, Ba, Bb, Bab, Wab,
           curvature, grad_curvature_e, spacetime_action):
    """Return nabla_s J, D_s zeta and Q_ab.

    Ba, Bb and Bab differentiate the spatial endomorphism. Wab is the
    spacetime derivative nabla_a(B Xb). The last two inputs supply the
    derivative of projected curvature on (n,Xb,e) and R(n,Xa)Xb.
    """
    n = u+e
    Na, _, _, Qa = first(u, e, B, Xa, va, Ba, curvature)
    _, _, _, Qb = first(u, e, B, Xb, vb, Bb, curvature)
    Wa, Wb = B@Xa, B@Xb
    Jrate = (Wab + zeta + dot(e, Wb)*Wa + spacetime_action
             + u*(dot(vb, Wa) + dot(va, Wb) + dot(e, Wab)))
    L = B@e
    La, Lb = Ba@e+B@va, Bb@e+B@vb
    Lab = Bab@e + Bb@va + Ba@vb + B@zeta
    Qab = dot(zeta, L) + dot(vb, La) + dot(va, Lb) + dot(e, Lab)
    fab = -Lab + Qab*e + Qb*va + Qa*vb + dot(e, L)*zeta
    rate = (fab + grad_curvature_e + curvature(Na, Xb, e) + curvature(n, J, e)
            + curvature(n, Xb, va) + curvature(n, Xa, vb))
    return Jrate, rate, Qab


def boundary(n, Q, Qs, f, fs, a, b, J, zeta, integral, normal, hessian, floor):
    """Ordered derivatives at a variable spacetime crossing. Integral is int_i^0 Q_ab."""
    Xa, Na, fa, _, Qa = a
    Xb, Nb, _, vbs, Qb = b
    sa = crossing(normal@Xa, normal@n, floor)
    sb = crossing(normal@Xb, normal@n, floor)
    Ta, Tb = Xa+sa*n, Xb+sb*n
    fixed = J + sa*Nb + sb*Na + sa*sb*Q*n
    sab = crossing(normal@fixed + Ta@hessian@Tb, normal@n, floor)
    position = fixed + sab*n
    direction = zeta + sa*vbs + sb*fa + sa*sb*fs + sab*f
    redshift = integral - Qa*sb - Qb*sa - Qs*sa*sb - Q*sab
    return position, direction, redshift, Ta, Tb, sab


def fl_second(Zi, ti, t, z, depth, a, b):
    """Two independent linear variations of the D10 receiver (Z,t,z)."""
    Za, ta = fl_entry_derivative(Zi, ti, t, z, depth, *a)
    Zb, tb = fl_entry_derivative(Zi, ti, t, z, depth, *b)
    slope, bend = -depth*np.cos(Zi), depth*np.sin(Zi)
    Zab = (z*bend*Za*Zb + a[2]*(tb-b[1]) + b[2]*(ta-a[1]))/(1-z*slope)
    return Zab, slope*Zab + bend*Za*Zb
