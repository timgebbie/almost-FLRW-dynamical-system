"""D10. Ordered norm estimates and an exact FL characteristic control."""
from math import comb
import numpy as np


def _orders(values, size):
    a = np.asarray(values, dtype=float)
    if a.shape != (size,) or not np.all(np.isfinite(a)) or np.any(a < 0):
        raise ValueError('Expected finite nonnegative derivative bounds')
    return a


def product(a, b):
    """Ordered Leibniz bound, or exact scalar jet with signed inputs."""
    return np.array([sum(comb(n, i)*a[i]*b[n-i] for i in range(n+1))
                     for n in range(4)])


def pullback(data, flow):
    """Zeroth to third orders, with angular and position slots both included."""
    f, f1, f2, f3 = _orders(data, 4)
    p, q, r = _orders(flow, 3)
    return np.array([f, f1*p, f2*p*p + f1*q, f3*p**3 + 3*f2*p*q + f1*r])


def envelopes(base, perturbation, flow, residual, floor):
    """Bounds for the transported difference and normalised ranks 1 to 3.

    The base has vanishing transported low moments. The floor applies to the
    received mean after division by a common positive direction-independent scale.
    """
    if not np.isfinite(floor) or floor <= 0:
        raise ValueError('A positive monopole floor is required')
    h, b = pullback(base, flow), pullback(perturbation, flow)
    d, x, y, z = _orders(residual, 4)
    E = np.exp(d)*np.array([1, x, y + x*x, z + 3*x*y + x**3])
    delta = E.copy()
    delta[0] = np.expm1(d)
    diff = product(delta, h) + product(E, b)
    total = h + diff
    low = np.zeros(4)
    for n in range(4):
        low[n] = (diff[n] + sum(comb(n, i)*total[i]*low[n-i]
                                for i in range(1, n+1)))/floor
    if not np.all(np.isfinite(low)):
        raise OverflowError('Derivative bounds exceed the numerical range')
    return diff, low


def entry(Z, eta, z, depth):
    """Ray intersection with eta_in = -depth*(1+sin Z_in), by bisection."""
    if not 0 <= depth < 1 or np.any(np.abs(z) > 1) or eta < 0:
        raise ValueError('Use a transverse inlet and a receiving event at eta >= 0')
    y = Z - z*eta
    lo, hi = y-2*depth, y+2*depth
    for _ in range(58):
        x = (lo+hi)/2
        left = x + z*depth*(1+np.sin(x)) < y
        lo, hi = np.where(left, x, lo), np.where(left, hi, x)
    x = (lo+hi)/2
    return x, -depth*(1+np.sin(x))


def angular_map(e, t):
    """Manufactured smooth sky map. No dust solution is assumed."""
    if abs(t) >= 1:
        raise ValueError('Singular map')
    x, y, z = e.T
    s = np.sqrt(1-t*t)
    return np.column_stack((x+t, s*y, s*z))/(1+t*x[:, None])
