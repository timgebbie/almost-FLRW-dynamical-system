"""D16. Exact sphere averages and independent full-sky recovery tests."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
import sympy as sp
from scipy.spatial.transform import Rotation

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root/'functions'))
from transverse import BASIS, EPS, sphere
from residual import angular_velocity
from log_ranks import forcing, harmonics, recover, response, squared_gains

cfg = json.loads((root/'config/d16.json').read_text())
tol, floor = cfg['identity_gate'], cfg['inverse_floor']
orders = cfg['sky_orders']
amps = np.linspace(*cfg['amplitude_range'], cfg['samples'])
assert 0 < tol < floor and len(orders) == 2 and orders[1] == 2*orders[0]
assert set([-10.5, 0, 7]) <= set(cfg['local_amplitudes']) <= set(amps)
norm = np.linalg.norm
x, y, z, a = sp.symbols('x y z a', real=True)
r2 = x*x+y*y+z*z
cubic = x**4+y**4+z**4-3*r2**2/5


def lap(p):
    return sp.expand(sum(sp.diff(p, v, 2) for v in (x, y, z)))


def mean(p):
    return sum(c*sp.prod(sp.factorial2(i-1) for i in ex)/sp.factorial2(sum(ex)+1)
               for ex, c in sp.Poly(p, x, y, z).terms() if all(i % 2 == 0 for i in ex))


# Exact Fischer decomposition. Confirm every coefficient and both minima
# without using the finite numerical amplitude grid.
minima = []
for j, s in enumerate(((x*x-y*y)/sp.sqrt(2), sp.sqrt(2)*x*y)):
    p = s*cubic
    h2 = lap(lap(p))/504
    h4 = sp.expand((lap(p)-36*r2*h2)/22)
    h6 = sp.expand(p-r2*h4-r2**2*h2)
    assert all(lap(h) == 0 for h in (h2, h4, h6))
    assert sp.expand(h2-[sp.Rational(4, 35), -sp.Rational(8, 105)][j]*s) == 0
    total = 0
    for i, v in enumerate((4*s-5*a*h2, -3*a*h4/2, 4*a*h6)):
        g = sp.factor(mean(v*v))
        assert sp.expand(g-squared_gains(a)[i, j]) == 0
        total += g
        assert sp.diff(total, a, 2) > 0
        at = sp.solve(sp.diff(total, a), a)[0]
        minima.append((j, i, at, total.subs(a, at)))
assert [v[-1] for v in minima] == [0, sp.Rational(128, 665), sp.Rational(3712, 3885),
                                   0, sp.Rational(288, 2555), sp.Rational(28064, 21735)]


def table(name, header, rows):
    with (root/'outputs'/name).open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


spectra, local = [], []
defects = []
for n in orders:
    rng = np.random.default_rng(cfg['seed'])
    e, w = sphere(n, n*cfg['azimuth_multiplier'])
    Y = np.column_stack([harmonics(e, l) for l in (2, 4, 6)])
    proj = Y.T*w
    defects.append(norm(proj@Y-np.eye(27)))
    for t in amps:
        R = response(e, 4*t*e**3)
        A = proj@R
        U = squared_gains(t)
        defects.append(norm(np.sqrt(w)[:, None]*(R-Y@A)))
        parts = np.split(A, [5, 14])
        for part, row in zip(parts, U):
            defects.append(norm(part.T@part-np.diag(np.repeat(row, [2, 3]))))
        gaps = [np.linalg.svd(A[:k], compute_uv=False)[-1] for k in (5, 14, 27)]
        defects.append(norm(gaps-np.sqrt(U.cumsum(axis=0).min(axis=1))))
        assert gaps[1] >= np.sqrt(288/2555)-tol and gaps[2] >= np.sqrt(3712/3885)-tol
        spectra.append([n, t, *[norm(q[:, j]) for j in [0, 2] for q in parts], *gaps])
        if t in [-10.5, 7]:
            assert np.linalg.matrix_rank(parts[0], tol=floor) == (2 if t < 0 else 3)
            try:
                recover(parts[0], np.ones(5), floor)
            except ValueError:
                pass
            else:
                raise AssertionError('Singular quadrupole should be rejected')

    # Rotate the sky relative to a fixed grid. Manufacture the local log
    # rate from the full angular velocity before extracting any coefficients.
    for j in range(cfg['rotations']):
        Q = Rotation.from_rotvec(rng.normal(size=3)).as_matrix()
        u = e@Q
        for t in cfg['local_amplitudes']:
            grad = 4*t*(u**3)@Q.T
            A = proj@response(e, grad)
            O = proj@np.column_stack([np.sum((e@K.T)*grad, axis=1) for K in EPS])
            defects.extend([norm(A.T@O), norm(O[:5]), norm(O[14:])])
            assert np.linalg.matrix_rank(O, tol=floor) == (3 if t else 0)
            K = np.einsum('i,ijk->jk', rng.normal(size=3), EPS)
            # D1 coordinates in the fixed frame. Include mixed spatial
            # derivatives at the event, without constraining nearby skies.
            X = Q@BASIS[j % 5]@Q.T
            true = np.einsum('aij,ij->a', BASIS, X)
            spatial = (e**2-1/3)@rng.normal(size=(3, 3))+e@rng.normal(size=(3, 3))
            stream = np.sum(e*spatial, axis=1)
            rate = (-4*(1+np.sum((e@X)*e, axis=1))-e@rng.normal(size=3)
                    -stream-np.sum(angular_velocity(e, X, K)*grad, axis=1))
            horizontal = rate-w@rate+stream
            b = proj@forcing(e, horizontal, K, grad)
            bare = proj@(-horizontal)
            pair, rp = recover(A[:14], b[:14], floor)
            full, rf = recover(A, b, floor)
            raw, rr = recover(A, bare, floor)
            errors = [norm(v-true) for v in (pair, full, raw)]
            defects.extend([*errors, rp, rf, abs(rr-norm(bare-b))])
            if t:
                assert rr > 1e-3
            local.append([n, j, t, j % 5, *errors, rp, rf, rr])

assert max(defects) < tol
half = len(spectra)//2
change = np.max(np.abs(np.array(spectra[:half])[:, 2:]-np.array(spectra[half:])[:, 2:]))
assert change < tol
table('D16-ranks.csv', 'nodes a d2 d4 d6 o2 o4 o6 gap2 gap24 gap246', spectra)
table('D16-local.csv', 'nodes frame a mode err24 err246 err_no_spin res24 res246 res_no_spin', local)
checks = [
    'D16 | Local shear response to a cubic logarithmic sky',
    'PSTF Frobenius norm to angular RMS. Each sector gives squared gains.',
    *[f'{"Diagonal" if j==0 else "Off-diagonal"} through rank {2*i+2}: minimum {v} at a={t}'
      for j, i, t, v in minima],
    f'Angular orders {orders}, {len(amps)} amplitudes each. Maximum change {change:.6e}.',
    'Quadrupole ranks 2 at -10.5 and 3 at 7. Both singular solves rejected.',
    f'{len(local)} rotated trials. Peak shear errors for 2+4, 2+4+6, and omitted rotation:',
    ' '.join(f'{v:.6e}' for v in np.max(np.array(local)[:, 4:7], axis=0)),
    f'Peak residual omitting rotation {max(row[-1] for row in local):.6e}.',
    f'Maximum identity or recovery defect {max(defects):.6e} below {tol:.2e}.',
    'PASS. Local kinetic tests only. No regional constraint or stability claim.'
]
(root/'diagnostics/D16-checks.txt').write_text('\n'.join(checks)+'\n')
print(*checks, sep='\n')
