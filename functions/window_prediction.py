"""E2. Prediction from instantaneous resolved profiles in the irrotational D4 cell.

No reference rates, endpoint values or future samples enter these functions.
All spatial arrays cover a full 2*pi circle of central dust labels.
"""
import numpy as np


def gradient(f, stretch):
    """Central proper derivative of one or several resolved profiles."""
    n = f.shape[-1]
    freq = 1j*np.fft.rfftfreq(n, 1/n)
    freq[-1] = 0
    return np.exp(-stretch)*np.fft.irfft(freq*np.fft.rfft(f), n=n)


def single(stretch, X, Y, b, r, stress, flux, dust, lam):
    """Pointwise substitution after differentiating resolved profiles."""
    dp, db, dy = gradient(np.stack([r/3+stress, b, Y]), stretch)
    return (-dp-3*b*stress-2*(X+Y)*flux,
            -2*db-3*b*b+2*X*Y+Y**2-dust-r-lam,
            2*(dy+b*(Y-X))-flux)


def corrections(X, step, flux, area):
    """Log-width neighbours at -h, -h/2, h/2, h. First axis enumerates lengths."""
    if step <= 0 or flux.shape != area.shape or flux.shape != (4, *X.shape):
        raise ValueError('Four matched neighbouring profiles required')

    def rates(f):
        outer = -X*(f[3]-f[0])/(2*step)
        inner = -X*(f[2]-f[1])/step
        return outer, inner, (4*inner-outer)/3

    return rates(flux), rates(area)


def diagnostic_norms(moments, time_rates, b, stretch, hstar):
    """Frobenius norms of axisymmetric PSTF tensors in the comparison triad.

    The connection turns the unit longitudinal direction into each transverse
    direction at rate b. The two angular contributions sum to ell*(ell+1).
    Only the scoring routine has access to time histories.
    """
    result = {}
    factors = [1, 3/2, 5/2, 35/8]
    for ell, (key, factor) in enumerate(zip('vPRU', factors), 1):
        f = moments[key]
        result[key, 'value'] = np.sqrt(factor)*abs(f)
        if key == 'U':
            continue
        df = gradient(f, stretch)
        result[key, 'D'] = np.sqrt(factor*(df**2+ell*(ell+1)*(b*f)**2))/hstar
        result[key, 'T'] = np.sqrt(factor)*abs(time_rates[key])/hstar
    return result


def join_halves(stretch, width, volume, flux):
    """Build the 2L profile from spatially displaced L profiles and their volumes."""
    from proper_window import Periodic
    series = Periodic(stretch)
    centres = (2*np.pi*np.arange(series.n)/series.n)[:, None]
    distance = series.integral(np.exp(stretch), centres)
    offsets = np.array([-width/2, width/2])
    labels = centres+offsets/np.exp(stretch).mean()
    jac = series.coefficients(np.exp(stretch))
    for _ in range(5):
        basis = series.basis(labels)
        labels -= (distance(labels, basis)-offsets)/(basis@jac).real
    basis = series.basis(labels)
    if np.max(abs(distance(labels, basis)-offsets)) > 1e-13:
        raise ValueError('Could not match the centres of the two halves')
    vol = (basis@series.coefficients(volume)).real
    means = (basis@series.coefficients(flux)).real
    return np.sum(vol*means, axis=-1)/vol.sum(axis=-1)
