"""Constrained plane equations in D4 units. Keep b and dust as evolved fields."""
import numpy as np
from scipy.integrate import solve_ivp


def replay(densities, amplitude, k, times, nx, nz, tolerance, *, initial_data=None, observer=None):
    """D18 replay, optionally using constrained anchor data and a read-only observer."""
    m0, r0, lam = densities
    x = 2*np.pi*np.arange(nx)/nx
    z, w = np.polynomial.legendre.leggauss(nz)
    moments = r0*np.stack([w, z*w, z*z*w])/2
    # Cardinal derivatives at the zeros of the Legendre polynomial.
    slopes = np.polynomial.legendre.legval(z, [0]*(nz-1)+[1])*nz/(1-z*z)
    dz = (slopes[:, None]/slopes)/(z[:, None]-z+np.eye(nz))
    np.fill_diagonal(dz, 0)
    dz -= np.diag(dz.sum(axis=1))
    z = z[:, None]
    freq = 1j*np.fft.fftfreq(nx, d=1/nx)
    freq[nx//2] = 0

    def dx(field):
        return np.fft.ifft(freq*np.fft.fft(field)).real

    initial = np.zeros((6+nz, nx))
    if initial_data is None:
        initial[2:4] = 1
        initial[5] = m0
        initial[6:] = 1+amplitude*np.cos(k*x)*(3*z*z-1)/2
    else:
        initial[2], initial[3], m0, initial[6:] = initial_data(x, z, m0, r0, lam)
        initial[5] = m0
        if np.min(initial[5:]) <= 0 or not np.isfinite(initial).all():
            raise ValueError('Invalid initial density or brightness')

    def rhs(_, flat):
        state = flat.reshape(initial.shape)
        A, B, X, Y, b, m = state[:6]
        F = state[6:]
        r, j, p = moments@F
        rate = np.empty_like(state)
        rate[0], rate[1] = X, Y
        rate[2] = -X*X+Y*Y-b*b-m/2+p-r
        rate[3] = (-3*Y*Y+b*b-p+lam)/2
        rate[4] = j/2-b*Y
        rate[5] = -(X+2*Y)*m
        rate[6:] = (-z*np.exp(-A)*dx(F)-(1-z*z)*(b+z*(Y-X))*(dz@F)
                    -4*(Y+(X-Y)*z*z)*F)
        return rate.ravel()

    sol = solve_ivp(rhs, (0, times[-1]), initial.ravel(), t_eval=times, method="DOP853",
                    rtol=tolerance, atol=tolerance/10)
    if not sol.success:
        raise RuntimeError(sol.message)
    state = sol.y.T.reshape(len(times), *initial.shape)
    A, B, X, Y, b, m = state[:, :6].transpose(1, 0, 2)
    F = state[:, 6:]
    r, j, p = (moments@F).transpose(1, 0, 2)

    def D(field):
        return np.exp(-A)*dx(field)

    H = (X+2*Y)/3
    S = X/H-1
    K = (4*D(b)+6*b*b)/(6*H**2)
    q = (m+2*r-2*lam+3*(X-H)**2)/(6*H**2)
    C = -2*D(b)-3*b*b+2*X*Y+Y*Y-m-r-lam
    J = 2*(D(Y)+b*(Y-X))-j
    d = 4*H+(D(j)+2*b*j+1.5*(X-H)*(p-r/3))/r
    fields = np.stack([H, S, p/r-1/3, j/r, K, q, d/H, (A+2*B)/3, r], axis=1)
    errors = np.stack([C, J, b-D(B), m-m0*np.exp(-A-2*B)], axis=1)
    if observer is not None:
        for i, row in enumerate(state):
            rate = rhs(times[i], row.ravel()).reshape(row.shape)
            observer(row[:6], r[i], j[i], p[i]-r[i]/3, moments[1]@rate[6:],
                     (rate[2]+2*rate[3])/3)
    return fields, errors, F
