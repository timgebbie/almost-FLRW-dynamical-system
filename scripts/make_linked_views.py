"""F19. Plot one FL history and two projections of the same D4 events."""
from itertools import product
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import patheffects
from matplotlib.patches import Circle, Polygon
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'functions'))
from flrw import HISTORIES, exact


def read(name):
    return np.genfromtxt(root / f'outputs/{name}.csv', names=True, delimiter=',',
                         dtype=None, encoding='utf8')


history = read('D17-comparison')
fl = history[history['case'] == 'FL']
events = read('D19-views').reshape(len(fl), 32)
assert np.all(events['site'] == np.arange(32)) and np.all(events['tau'] == fl['tau'][:, None])
mesh = events[:, :17]  # reflected half has identical display coordinates
ink, muted, rule = '#172f44', '#486279', '#c2d0db'
blue, orange, teal = '#0959af', '#b54410', '#007465'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'lines.scale_dashes': False, 'pdf.fonttype': 42, 'path.simplify': False})
# The same physical page and drawing order for vector and raster output.
width, height, unit = 1770, 920, .5
fig = plt.figure(figsize=(width*unit/72, height*unit/72), dpi=288)
ax = fig.add_axes([0, 0, 1, 1], xlim=(0, width), ylim=(height, 0))
ax.set_axis_off()


def path(points, colour, lw=1, alpha=1, dash=(), fill=False):
    style = (0, tuple(unit*v for v in dash)) if dash else '-'
    ax.add_patch(Polygon(np.asarray(points)[:, :2], closed=fill, linewidth=lw*unit,
                         edgecolor=colour, facecolor=colour if fill else 'none',
                         linestyle=style, alpha=alpha, capstyle='round', joinstyle='round'))


def text(x, y, label, size=18, col=ink, bold=False, align='left', angle=0, serif=False):
    return ax.text(x, y, label, color=col, fontsize=size*unit, ha=align, va='center',
                   weight='bold' if bold else 'normal', rotation=-np.degrees(angle),
                   family='DejaVu Serif' if serif else 'DejaVu Sans')


def dot(point, col, r=5.5, start=False):
    ax.add_patch(Circle(point[:2], r, facecolor='white' if start else col,
                        edgecolor=col if start else 'white', linewidth=unit*(2.5 if start else 1.7)))


def arrow(point, direction, col, r=5):
    dx, dy = direction[:2]/np.linalg.norm(direction[:2])
    triangle = np.array([[2, 0], [-1.4, -1], [-1.4, 1]])
    path(point[:2]+r*triangle@[[dx, dy], [-dy, dx]], col, .6, fill=True)


def route(points, col, indices, lw=3.4, r=5.3):
    path(points, 'white', lw+2.3, .82)
    path(points, col, lw)
    dot(points[0], col, r, True)
    dot(points[-1], col, r)
    for i in indices:
        arrow(points[i], points[i+1]-points[i-1], col, r)


def density():
    vertices = np.array([[414., 570], [64, 570], [204, 458], [239, 256]])
    m, r, k, de = vertices
    path([m, r, de], '#edf4f9', 0, fill=True)
    for a, b in [(r, m), (r, de), (m, de), (r, k), (m, k), (k, de)]:
        hidden = a is k or b is k
        path([a, b], '#6a8298' if hidden else ink, 1.8, dash=(5, 5) if hidden else ())
        if hidden or (a is r and b is de):
            arrow(.45*a+.55*b, b-a, muted, 4.5)
    orbit = exact(np.linspace(-14, 9, 1151), HISTORIES['flat'])@vertices
    path(orbit, '#397eb6', 3.6)
    for test in [orbit[:, 0] > 145, orbit[:, 0] > 318, orbit[:, 1] < 526]:
        i = np.flatnonzero(test)[0]
        arrow(orbit[i], orbit[i+1]-orbit[i], blue, 4.5)
    segment = exact(fl['N'], HISTORIES['flat'])@vertices
    path(segment, '#c2e0ff', 12, .85)
    route(segment, blue, [10], 4, 6)
    for v in vertices:
        dot(v, ink)
    text(239, 230, 'D   de Sitter', 18, ink, True, 'center')
    text(51, 599, 'R   Radiation', 18, ink, True)
    text(432, 599, 'M   Matter', 18, ink, True, 'right')
    milne = text(195, 482, 'K   Milne', 17, muted, True, 'center')
    milne.set_path_effects([patheffects.withStroke(linewidth=2, foreground='#edf4f9')])
    for (x, y), value in zip(segment[[0, -1]], ('0', '0.6')):
        path([[x+8, y], [x+25, y]], blue, 1.2)
        text(x+31, y, r'$\tau = '+value+'$', 18, blue, True)


# Fixed workshop camera. The only change of coordinates in C is its height.
corners = np.array(list(product([-1., 1.], repeat=3)))
az, el = np.radians([34, 25])
ca, sa, ce, se = np.cos(az), np.sin(az), np.cos(el), np.sin(el)


def camera(points):
    x, y, z = np.moveaxis(np.asarray(points)*[1.7, 1.03, .94], -1, 0)
    v = x*sa-y*ca
    depth = ce*v+se*z
    factor = 1/(1-.49*depth/5)
    return np.stack(((ca*x+sa*y)*factor, (se*v-ce*z)*factor, depth), axis=-1)


bounds = camera(corners)[:, :2]
mid = (bounds.min(0)+bounds.max(0))/2
scale = min(np.array([830, 536])/np.ptp(bounds, axis=0))
near = np.array([1., -1., 1.])


def view(cx, rad):
    def project(p):
        q = camera(p)
        q[..., :2] = (q[..., :2]-mid)*scale*[.668, .68]+[cx, 436.36]
        return q

    ticks = [(-1, -3/7, 1/7, 5/7), (-1, -.5, 0, .5, 1), (-1, -.5, 0, .5, 1)]
    # Back walls followed by depth-sorted cells and the front edges.
    for i, wall in enumerate(['#e7eff6', '#f0f5f9', '#e1e9ef']):
        j, m = (i+1) % 3, (i+2) % 3

        def face(x, y):
            return project(np.roll([-near[i], x, y], i))

        path([face(-1, -1), face(1, -1), face(1, 1), face(-1, 1)], wall, 0, .87, fill=True)
        for t in ticks[j]:
            path([face(t, -1), face(t, 1)], '#92a9bb', .7, .57)
        for t in ticks[m]:
            path([face(-1, t), face(1, t)], '#92a9bb', .7, .57)

    def frame(front):
        for a in corners:
            for i in np.flatnonzero(a < 0):
                b = a.copy()
                b[i] = 1
                n = np.count_nonzero(np.delete(a == near, i))
                if (n == 2) == front:
                    path(project([a, b]), ['#8fa4b5', '#4d687c', '#496575'][n],
                         [.85, 1.12, .95][n], .74 if front else 1, (4, 3) if front else ())

    frame(False)
    z = mesh['Delta_Omega_r']/4e-8 if rad else mesh['S']/6e-8
    points = np.stack(((.93-mesh['h'])/.07, mesh['P']/.003, z), axis=-1)
    assert np.max(abs(points)) < 1+1e-12
    grid = project(points)
    origin = np.zeros((len(fl), 3))
    origin[:, 0] = (.93-fl['h'])/.07
    for curve, col in ((points[:, 0], orange), (origin, blue), (points[:, 16], teal)):
        base = curve.copy()
        base[:, 2] = -1
        foot = project(base)
        path(foot, col, 1.35, .55, (4, 3))
        for i in [0, -1]:
            path([foot[i], project(curve[i])], col, .95, .58, (2, 3.4))
    cells = []
    for i in range(30):
        for j in range(16):
            polygon = grid[[i, i+1, i+1, i], [j, j, j+1, j+1]]
            base = np.array([239, 134, 53] if j < 8 else [0, 155, 148])
            colour = np.round(base*(.82+.22*i/30)+18*(1-abs(j-7.5)/8))/255
            cells.append((polygon[:, 2].mean(), polygon, colour))
    for _, polygon, colour in sorted(cells, key=lambda cell: cell[0]):
        path(polygon, np.clip(colour, 0, 1), .24, .44, fill=True)
    for i in range(0, 31, 3):
        edge = i in (0, 30)
        path(grid[i], ink if edge else '#394e61', 1.22 if edge else .74, .81 if edge else .53)
    for j in [2, 4, 6, 10, 12, 14]:
        path(grid[:, j], '#883605' if j < 8 else '#04544e', .91, .7)
    frame(True)
    for j, col in [(0, orange), (16, teal)]:
        route(grid[:, j], col, [5, 17, 26], 2.4, 3.65)
    for j, col, label in [(0, orange, r'$+P_0$'), (16, teal, r'$-P_0$')]:
        x, y = grid[0, j, :2]
        sign = text(x+3, y-19, label, 17.5, col, True, 'center')
        sign.set_path_effects([patheffects.withStroke(linewidth=2.3, foreground='white')])
    route(project(origin), blue, [6, 19], 2.45, 3.7)

    labels = [r'$h$', r'$10^3\,P$', r'$10^8\,\Delta\Omega_{\rm r}$' if rad else r'$10^8\,S$']
    for i in range(3):
        def edge(t):
            p = np.array([-1. if i == 2 else 1., -1., -1.])
            p[i] = t
            return project(p)[:2]

        a, b = edge(-1), edge(1)
        dx, dy = (b-a)/np.linalg.norm(b-a)
        normal = np.array([-dy, dx])
        if (a-[cx, 435])@normal < 0:
            normal *= -1
        angle = np.arctan2(dy, dx)
        if angle < -np.pi/2:
            angle += np.pi
        for t in ticks[i]:
            if i == 1 and abs(t) == .5:
                continue
            pos = edge(t)
            path([pos, pos+normal*4], muted, 1)
            v = [f'{.93-.07*t:.2f}', f'{3*t:g}', f'{(4 if rad else 6)*t:g}'][i]
            off = 23 if i != 2 and t == near[i] else 16
            text(*(pos+normal*off), v.replace('-', '−'), 14.8, muted, align='center')
        pos = edge(-.12 if i == 0 else 0)+(42 if i == 1 else 36)*normal
        text(*pos, labels[i], 19, ink, True, 'center', -np.pi/2 if i == 2 else angle)


text(44, 38, 'ALMOST-FLRW     /     PHASE SPACE', 17, muted, True)
text(1726, 38, '1+3 COVARIANT DYNAMICS     /     FIXED RESOLUTION', 17, muted, True, 'right')
text(42, 96, 'From the FL orbit to local departures', 46, serif=True)
for x, col, label in [(950, blue, 'FL reference'), (1140, orange, r'Crest  $+P_0$'),
                      (1315, teal, r'Trough  $-P_0$')]:
    path([[x, 96], [x+32, 96]], col, 4)
    text(x+42, 96, label, 18, col, True)
for x, start in [(1510, True), (1615, False)]:
    dot([x, 96], ink, 5.8, start)
    text(x+15, 96, 'Initial' if start else 'Final', 18, muted)
for y in (140, 766):
    path([[44, y], [1726, y]], rule, 1.5)
for x in [468, 1110]:
    path([[x, 163], [x, 746]], rule, 1.3)
text(44, 184, 'A    FL density flow', 24, ink, True)
text(495, 184, 'B    Signed shear response', 24, ink, True)
text(1137, 184, 'C    Radiation fraction departure', 24, ink, True)
density()
view(790, False)
view(1430, True)
captions = [
    (44, 'Planck-normalised FL reference', [
        'The flat orbit passes near matter',
        'domination on its way to de Sitter.',
        'Blue marks the interval in B and C.']),
    (495, 'Two extrema of the initial quadrupole', [
        'At the crest the longitudinal radiation pressure exceeds',
        'the isotropic value. At the trough it lies below it.',
        'Shear starts at zero and develops opposite signs.']),
    (1137, 'The same worldlines at equal elapsed times', [
        'Both start with the FL radiation fraction. It then falls',
        'below the FL value at the quadrupole crest and rises',
        'above it at the trough. The colours follow the sites.'])]
for x, title, lines in captions:
    text(x, 659, title, 19, ink, True)
    for j, line in enumerate(lines):
        text(x, 689+24*j, line, 18, muted)
for x, formula in [(44, r'h=H/H_{\rm ref}'), (240, r'P=\pi_{11}/\mu'),
                   (421, r'P_0=2\eta/15'), (632, r'S=\sigma_{11}/H'),
                   (813, r'\Delta\Omega_{\rm r}=\Omega_{\rm r}(\tau,x)-\Omega_{\rm r}^{\rm FL}(\tau)'),
                   (1240, r'\tau=H_{\rm ref}(t-t_a)\quad\cdot\quad 0\leq\tau\leq 0.6')]:
    text(x, 803, '$'+formula+'$', 21)
text(44, 852, r'Almost-EGS', 19, ink, True)
text(203, 852, r'Both extrema have equal initial $|P|$. The regional $O(\epsilon)$ bounds also test derivatives. Initially $|D_1 P|$ peaks at the nodes where $P=0$.', 19)
text(44, 892, r'D4 plane symmetry    /    D17 present anchor    /    31 proper times    /    $k=4$    /    Initial brightness amplitude $\eta=0.02$', 17, muted)
for ext in ['png', 'pdf']:
    fig.savefig(root / f'figures/AlmostFLRW-Linked-Views.{ext}', dpi=288,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
