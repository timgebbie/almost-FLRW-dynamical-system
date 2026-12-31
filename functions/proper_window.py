"""E1. A fixed proper-width comparison in the geodesic D4 plane frame.

Use signed physical moments in H_ref units, before division by photon energy.
s is proper distance from the central dust worldline. Each window spans a
fixed transverse coordinate area, with proper volume exp(2B) ds per unit area.
"""
from functools import lru_cache

import numpy as np


@lru_cache(maxsize=None)
def quadrature(order):
    return np.polynomial.legendre.leggauss(order)


class Periodic:
    """Real trigonometric interpolants on the D4 circle, including Nyquist cosine."""

    def __init__(self, samples):
        self.n = samples.shape[-1]
        self.freq = np.arange(self.n//2+1)
        if self.n % 2:
            raise ValueError('Expected an even spatial grid')

    def coefficients(self, f):
        c = np.fft.rfft(f)*(2/self.n)
        c[..., [0, -1]] *= .5
        return c

    def basis(self, x):
        return np.exp(1j*x[..., None]*self.freq)

    def integral(self, f, centres):
        """A primitive relative to each centre. Retain the winding of x."""
        c = self.coefficients(f)
        primitive = c[1:]/(1j*self.freq[1:])
        origin = (self.basis(centres)[..., 1:]@primitive).real

        def evaluate(x, basis):
            return (x-centres)*c[0].real + (basis[..., 1:]@primitive).real-origin

        return evaluate


def resolve(data, centres, widths, order, lam, *, extra=None, energy_rate=None):
    """Evaluate all windows at one proper time. First axis is width, second site."""
    A, B, X, Y, b0, m, r, j, stress, jt, ht = data
    # A NaN passes comparisons with zero and also the endpoint residual test.
    # Reject it before the proper-distance inversion or moment normalisation.
    if not (np.isfinite(data).all() and np.isfinite(lam)):
        raise ValueError('Non-finite plane state or cosmological term')
    if energy_rate is not None and not np.isfinite(energy_rate).all():
        raise ValueError('Non-finite photon energy rate')
    if extra and any(not np.isfinite(f).all() for f in extra.values()):
        raise ValueError('Non-finite additional window field')
    series = Periodic(A)
    centres, widths = np.asarray(centres), np.asarray(widths)
    if any(a.ndim != 1 or not a.size or not np.isfinite(a).all()
           for a in (centres, widths)):
        raise ValueError('Expected finite, non-empty vectors of centres and widths')
    c = centres[None, :, None]
    half = widths[:, None, None]/2
    if not isinstance(order, (int, np.integer)) or order < 2:
        raise ValueError('Expected an integer quadrature order of at least two')
    if np.min(half) <= 0 or np.max(half) >= np.pi*np.exp(A).mean():
        raise ValueError('Use a positive proper width shorter than the spatial circle')
    # Locate both endpoints from the instantaneous longitudinal stretch.
    length = series.integral(np.exp(A), c)
    endpoints = half*np.array([-1., 1.])
    edge = c+endpoints/np.exp(A).mean()
    stretch = series.coefficients(np.exp(A))
    for _ in range(6):
        e = series.basis(edge)
        jac = (e@stretch).real
        if np.min(jac) <= 0:
            raise ValueError('Non-positive longitudinal stretch')
        error = length(edge, e)-endpoints
        if np.max(abs(error)) < 2e-15:
            break
        edge -= error/jac
    if np.max(abs(length(edge, series.basis(edge))-endpoints)) > 1e-13:
        raise ValueError('Unresolved proper boundary')

    # Gaussian integration in the dust label with the full volume Jacobian.
    z, weights = quadrature(order)
    dx = (edge[..., 1:]-edge[..., :1])/2
    nodes = edge.mean(axis=-1, keepdims=True)+dx*z
    points = np.concatenate((edge, nodes), axis=-1)
    xyz = series.basis(points)
    # Interpolate deviations from a fixed reference to keep endpoint differences
    # accurate even when a perturbation is small relative to its monopole.
    raw = np.stack([A, B, X, Y, b0, m, r, j, stress, jt, ht])
    offset = raw.mean(axis=1)
    coeff = series.coefficients(raw-offset[:, None])
    dev = np.moveaxis((xyz@coeff.T).real, -1, 0)
    al, bt, xx, yy, b, dust, energy, flux, a, dotj, doth = dev+offset[:, None, None, None]
    d = np.moveaxis((xyz@(1j*series.freq*coeff).T).real, -1, 0)*np.exp(-al)
    w = np.exp(2*bt)
    dv = weights*dx*np.exp(al[..., 2:])*w[..., 2:]
    volume = dv.sum(axis=-1)
    if not (np.isfinite(energy).all() and np.isfinite(volume).all()
            and np.min(energy) > 0 and np.min(volume) > 0):
        raise ValueError('Invalid radiation density or volume')
    W = dv/volume[..., None]

    def mean(f):
        return np.sum(W*f[..., 2:], axis=-1)

    def centred(f):
        # Centre on a local value first, including for nearly constant fields.
        values = f-f[..., :1]
        return values-mean(values)[..., None]

    def cov(f, g):
        return mean(centred(f)*centred(g))

    def boundary(f):
        return (w[..., 1]*f[..., 1]-w[..., 0]*f[..., 0])/volume

    def derivative(f):
        return boundary(centred(f))

    # Speed of a point of fixed proper displacement relative to the local dust.
    u = -series.integral(np.exp(A)*X, c)(points, xyz)
    theta = xx+2*yy
    h = theta/3
    bb, xb, yb = mean(b), mean(xx), mean(yy)
    hb, rb, jb, ab = mean(h), mean(energy), mean(flux), mean(a)
    if np.any(hb == 0):
        raise ValueError('Undefined shear normalisation at zero mean expansion')
    dr, da = derivative(dev[6]), derivative(dev[8])
    div = mean(d[8]+3*b*a)
    div_resolved = da+3*bb*ab
    pi_cov = cov(b, a)
    iso_gap = -2*cov(b, dev[6])/3
    time_gap = cov(theta, flux)+boundary(u*centred(flux))
    time_check = mean(u*d[7])+2*cov(yy+u*b, flux)
    # A width derivative at fixed centre and time. Subtract uniform
    # longitudinal expansion from the two endpoint velocities.
    delta_j = centred(flux)
    scale_j = half[..., 0]*np.sum(w[..., :2]*delta_j[..., :2], axis=-1)/volume
    residual_u = u[..., :2]+xb[..., None]*endpoints
    time_remainder = cov(theta, flux)+boundary(residual_u*delta_j[..., :2])
    transport = 2*cov(xx+yy, flux)
    rate = mean(dotj)+time_gap
    naive = -dr/3-div_resolved-2*(xb+yb)*jb
    predicted = time_gap-transport-pi_cov-iso_gap

    # Evolve and resolve the constraints separately from substituting the means.
    db, dy = derivative(dev[4]), derivative(dev[3])
    C = -2*d[4]-3*b*b+2*xx*yy+yy**2-dust-energy-lam
    J = 2*(d[3]+b*(yy-xx))-flux
    C0 = -2*db-3*bb**2+2*xb*yb+yb**2-mean(dust)-rb-lam
    J0 = 2*(dy+bb*(yb-xb))-jb
    Cgap = -cov(b, b)-2*cov(dev[2], dev[3])-cov(dev[3], dev[3])
    Jgap = 2*cov(b, dev[2]+dev[3])
    # Instantaneous RW and FL consistency tests for this choice of state.
    hrate = mean(doth)+cov(theta, h)+boundary(u*centred(h))
    ray = hrate+hb**2+(mean(dust)+2*rb-2*lam)/6
    friedmann = 3*hb**2-2*db-3*bb**2-mean(dust)-rb-lam
    # Extra physical moments follow the same transport and quadrature.
    additional = {}
    if extra:
        for name, f in extra.items():
            f0 = np.mean(f)
            additional[name] = f0+mean((xyz@series.coefficients(f-f0)).real)
    if energy_rate is not None:
        # The longitudinal triad is parallel along e_1. Differentiate the
        # endpoint expression for D(j_L/r_L) at fixed proper width. This
        # calculation never uses a commutator or a history of the means.
        base = np.mean(energy_rate)
        dotr = base+(xyz@series.coefficients(energy_rate-base)).real
        r_rate = mean(dotr)+cov(theta, energy)+boundary(u*centred(energy))
        v = jb/rb
        v_rate = (rate-v*r_rate)/rb
        residual = flux-v[..., None]*energy
        grad_v = boundary(residual)/rb
        area_rate = 2*(yy+u*b)
        edge_rate = (area_rate*residual+dotj+u*d[7]
                     -v_rate[..., None]*energy-v[..., None]*(dotr+u*d[6]))
        grad_rate = boundary(edge_rate)/rb-grad_v*(mean(area_rate)+r_rate/rb)
        additional.update(grad_v=grad_v, v_rate=v_rate, grad_rate=grad_rate,
                          r_rate=r_rate)
    result = dict(volume=volume, m=mean(dust), h=hb, S=2*(xb-yb)/(3*hb), P=ab/rb, v=jb/rb,
                grad_P=(da-ab*dr/rb)/rb, b=bb, a=ab, r=rb, j=jb,
                div_before=div, div_after=div_resolved, pi_cov=pi_cov,
                iso_gap=iso_gap, time_gap=time_gap, transport_cov=transport,
                X=xb, scale_j=scale_j, time_remainder=time_remainder,
                rate=rate, naive_rate=naive, predicted_gap=predicted,
                C_mean=mean(C), C_resolved=C0, C_gap=Cgap,
                J_mean=mean(J), J_resolved=J0, J_gap=Jgap,
                B_rate_gap=mean(u*b), FL_constraint=friedmann, FL_rate=ray,
                time_check=time_gap-time_check, b_check=bb-boundary(np.ones_like(w))/2,
                volume_check=volume*mean(1/w)-2*half[..., 0],
                pi_check=div-div_resolved-pi_cov,
                iso_check=(mean(d[6])-dr)/3-iso_gap,
                gradient_check=mean(d[8])-da+2*pi_cov,
                P_ratio_bias=ab/rb-mean(a/energy), **additional)
    if any(not np.isfinite(field).all() for field in result.values()):
        raise ValueError('Non-finite resolved window result')
    return result


def snapshot(y, D, W, z, r0, rhs, m0):
    """Collect the exact D4 frame and pressure moments in the observer callback."""
    A, B, X, Y = y[:4]
    b = D(B)
    m = m0*np.exp(-A-2*B)
    r, j = r0*(W[:2]@y[4:])
    a = r0*((W[2]-W[0]/3)@y[4:])
    rates = rhs(y)
    jt = r0*(W[1]@rates[4:])
    ht = (rates[2]+2*rates[3])/3
    return np.stack([A, B, X, Y, b, m, r, j, a, jt, ht])
