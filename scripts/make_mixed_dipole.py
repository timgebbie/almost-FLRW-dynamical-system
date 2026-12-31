"""Fig. 24. Signed radiation information at a dipole node, in the dust frame."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

root = Path(__file__).resolve().parents[1]
cfg = json.loads((root/'config/e2.json').read_text())
nu, k, eta = cfg['Hstar_over_Href'], cfg['paired_mode'], cfg['dipole_brightness']
with (root/'outputs/E6-node.csv').open() as stream:
    rows = [r for r in csv.DictReader(stream) if r['case'] == 'fixed_X_plus']
widths = sorted({float(r['L']) for r in rows})
assert np.allclose(widths, [np.pi/8, np.pi/4])
ink, muted, rule = '#172f44', '#49647e', '#c2d0db'
blue, orange, green, purple = '#0959af', '#b54410', '#007465', '#825299'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'text.color': ink, 'axes.labelcolor': ink, 'pdf.fonttype': 42})
fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(13, 9.4))
fig.subplots_adjust(left=.091, right=.967, bottom=.153, top=.779, hspace=.88, wspace=.245)


def label(x, y, body, size, color=ink, **kwargs):
    fig.text(x, y, body, va='center', fontsize=size, color=color, **kwargs)


def divider(y):
    fig.add_artist(Line2D([.034, .966], [y, y], transform=fig.transFigure, color=rule, lw=1))


label(.035, .961, 'ALMOST-FLRW     /     PHOTON DIPOLE', 10, muted, weight='bold')
label(.965, .961, '1+3 COVARIANT DYNAMICS     /     FIXED PROPER LENGTH', 10, muted,
      ha='right', weight='bold')
label(.034, .904, 'What a vanishing dipole can conceal', 22, family='DejaVu Serif')
divider(.859)
for ax, title, ylabel in zip((a, b, c, d), (
        'A    Initial dipole and its two means',
        'B    Opposite slopes at the marked node',
        'C    Resolving before or after differentiation',
        'D    How expansion separates the two orders'),
        (r'$10^3\,v$', r'$10^3\,\mathcal{T}v_L$',
         r'$\mathcal{D}_1\mathcal{T}$  component',
         r'$[\mathcal{T},\mathcal{D}_1]\,v_L$')):
    ax.set_title(title, loc='left', fontsize=12.6, weight='bold', pad=13, color=ink)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(axis='both', labelsize=10.6, length=0, pad=5, colors=muted)
    ax.grid(axis='y', color=rule, lw=.8)
    ax.set_axisbelow(True)
    ax.axhline(0, color=rule, lw=1.1)
    ax.set_ylabel(ylabel, fontsize=11.7, labelpad=6)
for ax in (a, b):
    ax.set_xlim(-.08, 2*np.pi+.08)
    ax.set_xticks(np.arange(5)*np.pi/2, ['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    ax.set_xlabel(r'Initial phase $kx$', fontsize=11.3, labelpad=4)
    ax.axvline(np.pi/2, color=purple, lw=1.35, ls=':')
    ax.scatter(np.pi/2, 0, s=62, c=purple, edgecolors='white', zorder=7)
for ax in (c, d):
    ax.set_xlim(-.003, .243)
    ax.set_xticks(np.arange(7)*.04)
    ax.set_xlabel(r'Elapsed dust proper time $\tau$', fontsize=11.3, labelpad=5)
phase = np.linspace(0, 2*np.pi, 321)
v = eta*np.cos(phase)/3
a.plot(phase, 1e3*v, lw=2.2, color=ink)
a.axhline(0, color=blue, lw=2)
a.text(3.22, .43, r'Both means $v_L=0$', color=blue, ha='center', fontsize=10.8)
a.text(5.21, 3.37, r'Local $v$', color=ink, ha='right', fontsize=10.8)
a.set_ylim(-4.65, 4.65)
a.set_yticks([-4, -2, 0, 2, 4])
b.set_ylim(-9.3, 9.3)
b.set_yticks([-8, -4, 0, 4, 8])
for L, color, style in zip(widths, [orange, green], ['-', '--']):
    data = [r for r in rows if float(r['L']) == L]

    def series(key):
        return np.array([float(r[key]) for r in data])

    t = series('tau')
    assert np.allclose(series('phase'), np.pi/2)
    b.plot(phase, -1e3*v*np.cos(k*L/2)/nu, color=color, ls=style, lw=2.2)
    if L == widths[0]:
        c.plot(t, series('dt'), color=orange, lw=2.25)
        c.plot(t, series('mean_dt'), color=ink, ls=':', lw=2.4)
        c.scatter(0, series('dt')[0], s=50, color=orange, edgecolors='white', zorder=5)
    d.plot(t, series('td')-series('dt'), color=color, ls=style, lw=2.1)
    d.scatter(t[::6], series('rhs')[::6], s=25, edgecolor=color, facecolor='white',
              zorder=5, lw=1.2)
c.set_ylim(-.315, .45)
c.set_yticks([-.2, 0, .2, .4])
d.set_ylim(-.036, .036)
d.set_yticks([-.03, -.015, 0, .015, .03])
fig.legend([Line2D([], [], color=hue, lw=2.3, ls=style)
            for hue, style in [(orange, '-'), (green, '--')]],
           [r'$L=\pi/8$', r'$L=\pi/4$'], loc='center right', bbox_to_anchor=(.974, .902),
           ncol=2, frameon=False, handlelength=2, columnspacing=1.5, fontsize=11.8)
label(.279, .076, r'C    $L=\pi/8$     Solid: $\mathcal{D}_1\mathcal{T}v_L$     '
      r'Dotted: $(\mathcal{D}_1\mathcal{T}v)_L$', 10.8, ha='center')
label(.765, .076, r'D    Open circles: $-(X_c/\nu)\,\mathcal{D}_1 v_L$', 10.8, ha='center')
divider(.053)
label(.035, .026, r'Purple marks the dust worldline $kx=\pi/2$ followed in C and D.', 10.4, muted)
label(.965, .026, r'$k=16$     /     $\eta=0.012$     /     $\nu=H_*/H_{\rm ref}=1/2$',
      10.4, muted, ha='right')
for ext in ('png', 'pdf'):
    fig.savefig(root/f'figures/Mixed-dipole-panel.{ext}', dpi=220,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
