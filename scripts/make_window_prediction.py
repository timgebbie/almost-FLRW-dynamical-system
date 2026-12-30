"""Fig. 21. Signed rates, withheld data and sampled almost-EGS diagnostics."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

root = Path(__file__).resolve().parents[1]


def read(path):
    with (root/path).open() as f:
        return list(csv.DictReader(f))


pairs = read('outputs/E2-pair.csv')
checks = read('diagnostics/E2-resolution.csv')
bounds = read('diagnostics/E2-inventory.csv')
widths = sorted({r['L'] for r in checks}, key=float)
assert len(widths) == 2
ink, muted, rule = '#172f44', '#49647e', '#c2d0db'
blue, pos, neg, violet = '#0959af', '#b54410', '#007465', '#825299'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'text.color': ink, 'axes.labelcolor': ink, 'pdf.fonttype': 42})
fig, ((ax, bx), (cx, dx)) = plt.subplots(2, 2, figsize=(13, 8.8))
fig.subplots_adjust(left=.084, right=.971, bottom=.154, top=.774, hspace=.74, wspace=.26)


def label(x, y, body, size, color=ink, **kwargs):
    fig.text(x, y, body, va='center', fontsize=size, color=color, **kwargs)


def divider(y):
    fig.add_artist(Line2D([.034, .966], [y, y], transform=fig.transFigure, color=rule, lw=1))


label(.035, .963, 'ALMOST-FLRW     /     PHYSICAL RESOLUTION', 10, muted, weight='bold')
label(.965, .963, '1+3 COVARIANT DYNAMICS     /     PREDICTION', 10, muted, ha='right', weight='bold')
label(.034, .906, 'What information survives averaging?', 24, family='DejaVu Serif')
divider(.86)
for panel, title in zip([ax, bx, cx, dx], [
        'A    Two dipoles give the same mean flux',
        r'B    At $L_2$ the initial rates have opposite signs',
        'C    Flux rate errors on independent profiles',
        'D    Nine sampled radiation norms on profile B']):
    panel.set_title(title, loc='left', fontsize=12.6, weight='bold', pad=15, color=ink)
    for spine in panel.spines.values():
        spine.set_visible(False)
    panel.tick_params(axis='both', labelsize=10.8, length=0, pad=5, colors=muted)
    panel.grid(axis='y', color=rule, lw=.85)
    panel.set_axisbelow(True)
for panel in (ax, bx):
    panel.set_xlim(-.05, 2*np.pi+.05)
    panel.set_xticks(np.arange(5)*np.pi/2, ['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    panel.set_xlabel(r'Initial phase $kx$', fontsize=11, labelpad=4)
    panel.axhline(0, color=blue, lw=1.8)
    panel.set_ylim(-8.1, 8.1)
    panel.set_yticks([-6, -3, 0, 3, 6])
amplitude = float(pairs[0]['exact'])*1e7
phase = np.linspace(0., 2*np.pi, 241)
for sign, color, style in [(1, pos, '-'), (-1, neg, '--')]:
    ax.plot(phase, sign*amplitude*np.cos(phase), color=color, ls=style, lw=2.25)
    bx.plot(phase, -sign*amplitude*np.cos(phase), color=color, ls=style, lw=2.25)
    d = [r for r in pairs if r['L']==widths[1] and int(r['sign'])==sign and float(r['phase'])<=2*np.pi+1e-9]
    bx.scatter([float(r['phase']) for r in d], [1e7*float(r['prediction']) for r in d],
               edgecolor=color, facecolor='white', s=38, lw=1.4, zorder=3)
ax.set_ylabel(r'$10^7\,j$  and  $10^7\,j_L$', fontsize=12)
bx.set_ylabel(r'$10^7\,\partial_\tau j_{L_2}$', fontsize=12)
ax.text(np.pi, .65, r'Both means at $L_1$ and $L_2$', color=blue, ha='center', fontsize=10.5)
bx.text(np.pi, .65, 'Single-length prediction', color=blue, ha='center', fontsize=10.5)
handles = [Line2D([], [], color=c, lw=2, ls=ls) for c, ls in [(pos, '-'), (neg, '--')]]
handles.append(Line2D([], [], marker='o', mfc='white', mec=ink, lw=0))
fig.legend(handles, [r'$+$ dipole', r'$-$ dipole', 'Nearby widths'], bbox_to_anchor=(.975,.904),
           loc='center right', ncol=3, frameon=False, handlelength=1.6, columnspacing=1.3, fontsize=11)
for i, row in enumerate(checks):
    a, b = [float(row[k]) for k in ('base', 'improved')]
    cx.plot([i, i], [a, b], color=rule, lw=2.6)
    cx.scatter(i, a, s=49, color=ink, zorder=3)
    cx.scatter(i, b, s=58, marker='D', color=violet, zorder=3)
cx.set_yscale('log')
cx.set(xlim=(-.55, 3.55), ylim=(2e-16, 9e-7), yticks=10.**np.arange(-15,-5,2))
cx.set_xticks(range(4), [r'A  $L_1$', r'A  $L_2$', r'B  $L_1$', r'B  $L_2$'])
cx.set_ylabel('Peak absolute error', fontsize=11)
for i, width in enumerate(widths):
    rows = [r for r in bounds if r['profile']=='B' and r['L']==width
            and r['condition']=='O(eps)' and r['status']=='sampled']
    assert len(rows) == 9
    y = np.array([float(r['sampled']) for r in rows])
    bins = np.arange(9)+.18*(2*i-1)
    dx.bar(bins, 1e3*y, .33, color=(ink, violet)[i], zorder=3)
    dx.text(bins[y.argmax()]+.14*i, 1e3*max(y)+1, f'{1e3*max(y):.1f}', fontsize=10.5,
            ha='center', color=(ink, violet)[i], weight='bold')
dx.set(ylim=(0, 36), yticks=[0, 10, 20, 30], xlim=(-.6,8.6))
dx.set_xticks(range(9), ['$'+p+t+'$' for t in 'vPR' for p in ('', 'D', 'T')])
dx.set_ylabel(r'$10^3$ × sampled maximum', fontsize=11)
cx.legend([Line2D([], [], marker=m, color=c, lw=0) for m, c in [('o', ink), ('D', violet)]],
          ['Single length', 'With nearby widths'], loc='upper center', bbox_to_anchor=(.5,-.145),
          ncol=2, frameon=False, fontsize=10.7, handlelength=1.0)
dx.legend([Line2D([], [], marker='s', color=c, ms=8, lw=0) for c in (ink, violet)],
          [r'$L_1=\pi/8$', r'$L_2=\pi/4$'], loc='upper center', bbox_to_anchor=(.5,-.145),
          ncol=2, frameon=False, fontsize=10.7, handlelength=1.0)
divider(.061)
label(.035, .031, 'A–B   One period of the paired initial data     /     C–D   Two independent profiles', 10.4, muted)
label(.965, .031, '9 of 45 smallness conditions sampled', 10.4, muted, ha='right')
for ext in ['png', 'pdf']:
    fig.savefig(root/f'figures/Window-prediction-panel.{ext}', dpi=220,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
