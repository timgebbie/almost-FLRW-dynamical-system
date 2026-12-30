"""E3. Initial reconstruction restricted to the flat anchor and ranks 0, 1, 2.

No case label, true field, later profile or endpoint data enter the reconstruction.
The quadrupole coefficient multiplies the second Legendre polynomial.
"""
import numpy as np

from plane_bounds import replay
from window_prediction import gradient


def width_curvature(stretch, L, b, flux, response, volume_slope):
    """Second log-width derivative for the volume-normalised plane top hat."""
    df = gradient(flux, stretch)
    return (1-2*volume_slope)*response + L[:, None]**2/4*(
        gradient(df, stretch)+4*b*df)


def recover(means, response, lengths, band, cutoff):
    """Recover visible harmonics from both means and common nulls from the response.

    Missing null coefficients are set to zero by convention. A response may
    contain finite-difference error. No division by an almost zero sinc.
    """
    if means.ndim != 2 or len(lengths) != len(means) or not 0 < band < means.shape[1]/2:
        raise ValueError('Require instantaneous profiles and a resolved input band')
    if response is not None and response.shape != means.shape:
        raise ValueError('Width responses must use the same two profiles')
    n = np.arange(band+1)
    y = np.asarray(lengths)[:, None]*n/2
    transfer = np.sinc(y/np.pi)
    slope = np.cos(y)-transfer
    visible = np.max(abs(transfer), axis=0) > cutoff
    spectrum = np.zeros(band+1, dtype=complex)

    def fit(mask, inputs, factors):
        basis = factors[:, mask]
        values = np.fft.rfft(inputs, norm='forward')[:, :band+1][:, mask]
        spectrum[mask] = (basis*values).sum(axis=0)/(basis*basis).sum(axis=0)

    fit(visible, means, transfer)
    if response is not None:
        fit(~visible, response, slope)
    return spectrum


def lift(energy, lengths, band, cutoff, flux, stress, flux_slope, stress_slope=None):
    """Reconstruct initial data only. Mean expansion is fixed to one in this class."""
    j = recover(flux/energy, flux_slope/energy, lengths, band, cutoff)
    p = recover(stress/energy, None if stress_slope is None else stress_slope/energy,
                lengths, band, cutoff)
    if abs(j[0]) > cutoff:
        raise ValueError('Periodic momentum constraint excludes net initial flux')
    j[0] = 0
    expansion = np.zeros_like(j)
    expansion[0] = 1
    expansion[1:] = energy*j[1:]/(2j*np.arange(1, band+1))

    def initial(x, z, dust, r0, lam):
        if r0 != energy or len(x) <= 2*band:
            raise ValueError('Incompatible anchor or grid')
        Y, v, P = np.fft.irfft([expansion, j, p], n=len(x), norm='forward')
        a, c = 3*v, 15*P/2
        if np.max(abs(a)+abs(c)) >= 1:
            raise ValueError('Insufficient brightness margin')
        return Y, Y, 3*Y**2-r0-lam, 1+a*z+c*(3*z*z-1)/2
    return initial


def forecast(initial, densities, grid, times, tolerance):
    """Run the full D18 field system from the reconstructed anchor, once."""
    frames = []

    def collect(geometry, *radiation):
        frames.append(np.stack([*geometry, *radiation]))

    fields, errors, F = replay(densities, 0, 0, times, *grid, tolerance,
                               initial_data=initial, observer=collect)
    if np.min(F) <= 0 or np.min(fields[:, [0, 6]]) <= 0:
        raise ValueError('Failed regularity check')
    return np.stack(frames), np.max(abs(errors))
