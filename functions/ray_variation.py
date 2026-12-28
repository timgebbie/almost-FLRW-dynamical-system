"""D11. Projected first variations with a geodesic timelike congruence."""
import numpy as np


def variations(e, B, grad_B_X_e, curvature_e, tau, xi, eta, dot=np.dot):
    """Return derivatives of the time shift, separation, direction and log energy loss.

    Inputs are rest vectors, either triad components or embedded spatial vectors.
    grad_B_X_e is (D^perp_X B)e, curvature_e is R^perp(n,X)e.
    The ray parameter increases towards reception.
    """
    Be, Bxi, Beta = B@e, B@xi, B@eta
    Q = dot(e, Be)
    delta_Q = dot(e, grad_B_X_e) + dot(eta, Be) + dot(e, Beta)
    dtau = dot(e, Bxi) - dot(xi, Be)
    dxi = Bxi + eta - tau*Be
    deta = curvature_e - grad_B_X_e - Beta + delta_Q*e + Q*eta
    return dtau, dxi, deta, delta_Q


def crossing(dG_X, dG_n, floor):
    """Implicit variation of entry parameter for a spacetime section G=0."""
    if not np.isfinite(floor) or floor <= 0 or not np.all(np.isfinite(dG_n)):
        raise ValueError('Invalid transversality input')
    if np.any(np.abs(dG_n) < floor) or not np.all(np.isfinite(dG_X)):
        raise ValueError('Insufficient transverse margin')
    return -dG_X/dG_n


def fl_entry_derivative(Zi, ti, eta, z, depth, dZ, dt, dz):
    """D10 intersection in FL conformal variables, returned as (dZi, dti)."""
    if not 0 <= depth < 1:
        raise ValueError('The tilted section must be transverse')
    slope = -depth*np.cos(Zi)
    x = (dZ-z*dt-(eta-ti)*dz)/(1-z*slope)
    return x, slope*x


def comparison(H, shear, spin, shear_gradient, spin_gradient, curvature):
    """Positive comparison for (|tau|, |xi|, |eta|) in fixed reference units.

    Supply absolute upper bounds on the two rates, spin, the projected
    spacetime derivatives and curvature action, including the time slot.
    """
    inputs = np.array([H, shear, spin, shear_gradient, spin_gradient, curvature])
    if not np.all(np.isfinite(inputs)) or np.min(inputs) < 0:
        raise ValueError('Nonnegative finite envelopes required')
    forcing = shear_gradient + spin_gradient + curvature
    return np.array([[0., 2*spin, 0.], [H+shear+spin, H+shear, 1.],
                     [forcing, forcing, 2*shear]])
