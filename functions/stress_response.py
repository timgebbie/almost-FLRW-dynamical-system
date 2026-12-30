"""E4. Longitudinal radiation stress and its proper-width balance in D4."""
import numpy as np
from proper_window import resolve, snapshot


def collect(y, D, W, z, r0, rhs, dust):
    """Compare direct angular projection with the exact local quadrupole law."""
    state = snapshot(y, D, W, z, r0, rhs, dust)
    X, Y, b, _, r, j, a = state[2:9]
    p = a+r/3
    o = r0*(W[3]@y[4:])
    fourth = r0*((W[0]*z[:, 0]**4)@y[4:])
    U = o+4*j/15
    V = 4*j/15-4*o
    M = fourth-8*p/3+r/3
    direct = r0*((W[2]-W[0]/3)@rhs(y)[4:])
    projected = -D(U)+b*V-4*Y*a+(X-Y)*M
    return state, (U, V, M, direct, direct-projected, o)


def windows(frame, centres, lengths, order, lam):
    """Separate the spatial flux, motion of the ends and product residuals."""
    state, (U, V, M, direct, _, o) = frame
    X, Y, b, _, _, _, a = state[2:9]
    # Keep the physical constraint and area tests on the unmodified frame.
    d = resolve(state, centres, lengths, order, lam, extra={
        'V': V, 'M': M, 'o': o, 'Y': Y, 'bU': b*U, 'bV': b*V,
        'Ya': Y*a, 'shearM': (X-Y)*M})
    # E1's flux slots implement a linear averaging rule for any field and
    # its dust derivative. The stress slot returns the derivative of U_L.
    proxy = state.copy()
    proxy[7:10] = a, U, direct
    aux = resolve(proxy, centres, lengths, order, lam)
    x, y, b, u = d['X'], d['Y'], d['b'], aux['a']
    spatial = -aux['div_after']+3*b*u
    geometry = b*d['V']-4*y*d['a']+(x-y)*d['M']
    transport = -x*aux['scale_j']+aux['time_remainder']
    cov = (2*(d['bU']-b*u)+(d['bV']-b*d['V'])
           -4*(d['Ya']-y*d['a'])+d['shearM']-(x-y)*d['M'])
    d.update(stress_rate=aux['rate'], response=aux['scale_j'],
             spatial=spatial, geometry=geometry, transport=transport, cov=cov,
             residual=aux['rate']-(spatial+geometry+transport+cov),
             area=.5*np.log(d['volume']/np.asarray(lengths)[:, None]),
             area_rate=y+d['B_rate_gap'])
    return d


def difference(values, dt, degree):
    """Nine-point derivatives, one-sided where required. Histories only."""
    out = []
    for i in range(len(values)):
        start = min(max(0, i-4), len(values)-9)
        nodes = np.arange(start, start+9)-i
        weights = np.linalg.solve(np.vander(nodes, increasing=True).T,
                                  np.eye(9)[degree]*(1, 1, 2, 6)[degree])
        out.append(np.einsum('i,i...->...', weights, values[start:start+9]-values[i]))
    return np.stack(out)/dt**degree
