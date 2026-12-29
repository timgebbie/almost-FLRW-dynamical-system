"""D13. Mixed derivatives in three independent commuting family labels.

The eight coefficients are indexed by bit sets. Products discard repeated
labels. Take ordered projected derivatives by projecting after each partial.
"""
import numpy as np


class Jet:
    __array_priority__ = 1000

    def __init__(self, base, a=0., b=0., c=0.):
        self.d = [base, a, b, 0., c, 0., 0., 0.]

    @classmethod
    def fields(cls, data):
        z = cls(0.)
        z.d = list(data)
        return z

    def __getitem__(self, mask):
        return self.d[mask]

    def partial(self, bit):
        if bit not in (1, 2, 4):
            raise ValueError("Expected one label")
        return Jet.fields(0. if i & bit else self[i | bit] for i in range(8))

    def __add__(self, y):
        if not isinstance(y, Jet):
            y = Jet(y)
        return Jet.fields(x+v for x, v in zip(self.d, y.d))

    __radd__ = __add__

    def __neg__(self):
        return self*(-1.)

    def __sub__(self, y):
        return self+(-y)

    def __rsub__(self, y):
        return -self+y

    def __mul__(self, y):
        if not isinstance(y, Jet):
            return Jet.fields(x*y for x in self.d)
        return Jet.fields(sum(self[j]*y[i ^ j] for j in range(i+1) if j & i == j)
                          for i in range(8))

    __rmul__ = __mul__

    def compose(self, value, first, second, third):
        x = self-self[0]
        return value+x*(first+x*(second/2+x*(third/6)))

    def __pow__(self, exponent):
        x, p = np.asarray(self[0], dtype=float), exponent
        if np.any(x <= 0):
            raise ValueError('Positive base required')
        return self.compose(x**p, p*x**(p-1), p*(p-1)*x**(p-2),
                            p*(p-1)*(p-2)*x**(p-3))

    def __truediv__(self, y):
        return self*(y**(-1))

    def log(self):
        x = self[0]
        if np.any(np.asarray(x) <= 0):
            raise ValueError('Positive argument required')
        return self.compose(np.log(x), 1/x, -1/x**2, 2/x**3)


def moving_integral(fixed, F, Fs, Fss, s):
    """Third derivative of int_s^0 F dt, given integral of F_abc at fixed limits.

    F and Fs are jets at the fixed reference entry. Fss is the scalar
    second path derivative there. s is the jet of the moving lower limit.
    """
    lower = F[0]*s[7] + Fss*s[1]*s[2]*s[4]
    for a, b, c in [(1, 2, 4), (2, 4, 1), (4, 1, 2)]:
        lower += (F[a+b]*s[c] + F[a]*s[b+c]
                  + Fs[a]*s[b]*s[c] + Fs[0]*s[a+b]*s[c])
    return fixed-lower


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def inner(x, y):
    return dot(x[1:], y[1:])-x[0]*y[0]


def partial(x, bit):
    return [v.partial(bit) for v in x]


def projected(u, v, bit):
    """Rest projection of a family derivative in an inertial test frame."""
    w = partial(v, bit)
    q = inner(u, w)
    return [a+q*b for a, b in zip(w, u)]


def ordered(u, e, word):
    for bit in reversed(word):
        e = projected(u, e, bit)
    return np.array([v[0] for v in e])


def commutator(u, v, a, b):
    """Projected curvature action in flat spacetime."""
    ua, ub = partial(u, a), partial(u, b)
    return [inner(v, ua)*y-inner(v, ub)*x for x, y in zip(ua, ub)]
