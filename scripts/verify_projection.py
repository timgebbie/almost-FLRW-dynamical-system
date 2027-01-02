"""E7. Exact initial rates and comparisons with the archived E2 and E6 data."""
import csv
from itertools import product
import json
from math import cos, pi, sin
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT/path).open(newline='') as source:
        return list(csv.DictReader(source))


def config(name):
    return json.loads((ROOT/'config'/f'{name}.json').read_text())


def inventory():
    expected = {}
    for rank, name in enumerate('vPRU', 1):
        for degree in range(3 if name == 'U' else 4):
            for letters in product('DT', repeat=degree):
                word = ''.join(letters) or 'value'
                expected[name, word] = ((2*rank+1)*3**word.count('D'),
                                        'bounded' if rank == 4 else 'O(eps)')
    data = [d for d in rows('diagnostics/D18-inventory.csv') if d['radiation_slots']]
    assert len(data) == len(expected) == 52
    assert {(d['quantity'], d['outer_to_inner']):
            (int(d['radiation_slots']), d['condition']) for d in data} == expected
    print('D18 inventory matched. 45 smallness norms and 7 fourth-moment norms.')


def check_rates():
    # Integrate the original angular equation at A=B=b=0, before reduction.
    phase, z, a, r, lam, k, c = sp.symbols('phi z a r lambda k c', real=True)
    Hdot = (-3-r/3+lam)/2

    def moment(f, n):
        return r*sp.integrate(sp.expand(z**n*f), (z, -1, 1))/2

    def sky_rate(f, x, y):
        return (-z*k*sp.diff(f, phase) - (1-z*z)*z*(y-x)*sp.diff(f, z)
                - 4*(y+(x-y)*z*z)*f)

    # E4. Signed octopole coefficient c. Local P at the node.
    sky = 1+c*sp.cos(phase)*sp.legendre(3, z)
    rate = sky_rate(sky, 1, 1).subs(phase, sp.pi/2)
    assert moment(rate, 0) == -4*r
    assert sp.expand((moment(rate, 2)-moment(rate, 0)/3)/r-2*k*c/35) == 0

    # E6. Signed expansion amplitude a. X is fixed at the anchor.
    x, y = 1, 1+a*sp.sin(phase)
    sky = 1+6*k*a*z*sp.cos(phase)/r
    rho, j, p = (moment(sky, i) for i in range(3))
    assert rho == r and p == r/3 and sp.expand(j-2*k*sp.diff(y, phase)) == 0
    dust = 2*x*y+y*y-r-lam
    theta = x+2*y
    # Unreduced D4 equations with zero intrinsic curvature at the anchor.
    xt = -theta*x+dust/2+p+lam
    yt = -theta*y+dust/2+(r-p)/2+lam
    sky_t = sky_rate(sky, x, y)
    rt, jt, pt = (moment(sky_t, i) for i in range(3))
    for turns in (1, 2):
        width = 2*sp.pi*turns
        lo, hi = (sp.pi-width)/2, (sp.pi+width)/2

        def mean(expr):
            return sp.integrate(sp.expand(expr), (phase, lo, hi))/width

        def fixed_offset_rate(f, ft):
            # At the anchor U=-xi. Differentiate *within* the proper integral.
            adv = -(phase-sp.pi/2)*sp.diff(f, phase)
            return sp.expand(mean(ft+adv+2*y*f)-mean(2*y)*mean(f))

        assert mean(y) == 1 and mean(j) == 0
        X, Y, R, J, P = [fixed_offset_rate(f, ft) for f, ft in
                         [(x, xt), (y, yt), (r, rt), (j, jt), (p-r/3, pt-rt/3)]]
        edge = a*(-1)**turns
        h = (X+2*Y)/3
        assert sp.expand(h-Hdot-a*a/4+2*edge/3) == 0
        assert sp.expand(2*(X-Y)/3-2*edge/3) == 0
        assert R == -4*r and J == P == 0
        assert sp.expand((R+4*r)/3-2*r*(h-Hdot)/3+r*a*a/6-4*r*edge/9) == 0
    print('Exact E4 local quadrupole and E6 fixed-width rates matched at both lengths.')


def stored_controls():
    e2 = config('e2')
    k, eta, nu = (e2[n] for n in ('paired_mode', 'dipole_brightness', 'Hstar_over_Href'))
    r = 3*config('p1')['histories']['flat'][1]
    lengths = [2*pi*f/config('d4')['k'] for f in config('e1')['wavelength_fractions']]
    assert k == 16 and lengths == [pi/8, pi/4]
    pair = rows('outputs/E2-pair.csv')
    assert len(pair) == 4*e2['centres']
    assert {(float(d['L']), int(d['sign'])) for d in pair} == set(product(lengths, (-1, 1)))
    flux_error = max(abs(float(d['truth'])+int(d['sign'])*r*eta/3
                         *cos(k*float(d['x']))*cos(k*float(d['L'])/2)) for d in pair)
    assert flux_error < 2e-17
    factors = {'FL': 0, 'plus': 1, 'minus': -1, 'half': .5,
               'fixed_X_plus': 1, 'fixed_X_minus': -1}
    table = rows('outputs/E6-node.csv')
    initial = [d for d in table if float(d['tau']) == 0]
    assert len(initial) == 12
    assert {(d['case'], float(d['L'])) for d in initial} == set(product(factors, lengths))
    error = 0.
    for d in initial:
        amp = eta*factors[d['case']]
        assert abs(float(d['phase'])-pi/2) < 1e-12
        exact = amp*k*sin(float(d['phase']))*cos(k*float(d['L'])/2)/(3*nu**2)
        error = max(error, *(abs(float(d[key])-exact) for key in ('td', 'dt')))
        local = 0 if d['case'].startswith('fixed_X') else r*amp**2/(36*nu**2)
        assert abs(float(d['mean_td'])-local) < 1e-12
        assert max(abs(float(d[key])) for key in ('v', 'dv', 'tv', 'mean_dt')) < 1e-12
    assert error < 5e-14
    gap = max(abs(float(d['td'])-float(d['dt'])-float(d['rhs'])) for d in table)
    comparison = rows('diagnostics/E6-comparison.csv')
    assert len(comparison) == 8 and gap < 1e-9
    assert max(float(d['constraints']) for d in comparison) < 3e-12
    print(f'E2 flux error {flux_error:.4g}, E6 initial error {error:.4g}, '
          f'node commutator residual {gap:.4g}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    inventory()
    check_rates()
    stored_controls()
