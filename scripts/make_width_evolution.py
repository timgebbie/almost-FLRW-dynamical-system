"""Fig. 22. Two initial quadrupoles at the same marked dust worldline."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

root = Path(__file__).resolve().parents[1]


def config(name):
    return json.loads((root/f'config/{name}.json').read_text())


with (root/'outputs/E3-histories.csv').open() as f:
    rows = list(csv.DictReader(f))
k = config('e2')['paired_mode']
P0 = 2*config('e3')['quadrupole_brightness']/15
r0 = 3*config('p1')['histories']['flat'][1]
L = min(float(r['L']) for r in rows)
assert np.isclose(k*L, 2*np.pi) and 4*k == config('e2')['centres']
ink, muted, rule = '#172f44', '#49647e', '#c2d0db'
blue, pos, neg, violet = '#0959af', '#b54410', '#007465', '#825299'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'text.color': ink, 'axes.labelcolor': ink, 'pdf.fonttype': 42})
fig, ((ax, bx), (cx, dx)) = plt.subplots(2, 2, figsize=(13, 8.9))
fig.subplots_adjust(left=.088, right=.967, bottom=.165, top=.772, hspace=.79, wspace=.25)


def label(x, y, body, size, color=ink, **kwargs):
    fig.text(x, y, body, va='center', fontsize=size, color=color, **kwargs)


def divider(y):
    fig.add_artist(Line2D([.034, .966], [y, y], transform=fig.transFigure, color=rule, lw=1))


label(.035, .963, 'ALMOST-FLRW     /     INITIAL DATA', 10, muted, weight='bold')
label(.965, .963, r'1+3 COVARIANT DYNAMICS     /     $L = \pi/8$', 10, muted, ha='right', weight='bold')
label(.034, .906, 'The pressure gradient hidden by a window', 22, family='DejaVu Serif')
divider(.86)
for panel, title in zip([ax, bx, cx, dx], [
        'A    The mean hides both quadrupoles',
        'B    Opposite initial rates at the node',
        'C    Flux response to width at the node',
        'D    Dipole time derivative at the node']):
    panel.set_title(title, loc='left', fontsize=12.8, weight='bold', pad=16, color=ink)
    for spine in panel.spines.values():
        spine.set_visible(False)
    panel.tick_params(axis='both', labelsize=10.8, length=0, pad=5, colors=muted)
    panel.grid(axis='y', color=rule, lw=.85)
    panel.set_axisbelow(True)
    panel.axhline(0, color=blue, lw=1.4)
for panel in (ax, bx):
    panel.set_xlim(-.05, 2*np.pi+.05)
    panel.set_xticks(np.arange(5)*np.pi/2, ['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    panel.set_xlabel(r'Initial phase $kx$', fontsize=11, labelpad=4)
    panel.axvline(np.pi/2, color=violet, lw=1.1, ls=':')
    panel.get_xticklabels()[1].set_color(violet)
ax.set_ylabel(r'$10^3\,P_{11}$', fontsize=12)
bx.set_ylabel(r'$10^6\,\partial_\tau G_L$', fontsize=12)
ax.set(ylim=(-2.5, 2.5), yticks=[-2, -1, 0, 1, 2])
bx.set(ylim=(-6.4, 6.4), yticks=[-5, -2.5, 0, 2.5, 5])
ax.text(np.pi, .23, 'Both resolved means', color=blue, ha='center', fontsize=10)
ax.scatter([np.pi/2], [0], color=violet, s=38, zorder=5)
for panel in (cx, dx):
    panel.set_xlabel(r'Elapsed dust proper time $\tau$', fontsize=11, labelpad=4)
    panel.set(xlim=(-.006, .606), xticks=np.arange(7)/10)
cx.set_ylabel(r'$10^7\,G_L$', fontsize=12)
dx.set_ylabel(r'$10^2\,\mathcal{T}v_L$', fontsize=12)
phase = np.linspace(0., 2*np.pi, 241)
for sign, suffix, color, style in [(1, '+', pos, '-'), (-1, '-', neg, '--')]:
    ax.plot(phase, sign*1e3*P0*np.cos(phase), color=color, ls=style, lw=2.2)
    onset = sign*1e6*k*r0*P0*np.cos(k*L/2)
    bx.plot(phase, onset*np.sin(phase), color=color, ls=style, lw=2.2)
    bx.scatter([np.pi/2], [onset], color=color, edgecolor=violet, s=46, zorder=4)
    pair = [r for r in rows if r['case']=='stress'+suffix and float(r['L'])==L]
    for panel, value, factor in [(cx, 'scale_j', 1e7), (dx, 'Tv', 1e2)]:
        def series(method, key):
            return np.array([float(r[key]) for r in pair if r['method']==method])
        t = series('flux', 'tau')
        assert np.max(abs(series('flux', value+'_pred')))*factor < 1e-6
        panel.plot(t, factor*series('flux', value+'_ref'), color=color, ls=style, lw=2.1)
        panel.scatter(t[::4], factor*series('flux_pressure', value+'_pred')[::4],
                      s=26, facecolor='white', edgecolor=color, lw=1.25, zorder=4)
        panel.margins(y=.12)
fig.legend([Line2D([], [], color=c, lw=2.2, ls=s) for c, s in [(pos, '-'), (neg, '--')]],
           [r'$+$ phase', r'$-$ phase'], loc='center right', bbox_to_anchor=(.974,.904),
           ncol=2, frameon=False, handlelength=2, columnspacing=1.5, fontsize=11.5)
fig.legend([Line2D([], [], color=blue, lw=1.6),
            Line2D([], [], marker='o', mfc='white', mec=ink, lw=0)],
           ['Flux response supplied initially', 'Flux and stress responses supplied initially'],
           ncol=2, loc='center', bbox_to_anchor=(.52, .084), frameon=False, fontsize=11)
divider(.059)
label(.035, .029, r'The dotted line selects the dust worldline at $kx=\pi/2$.', 10.5, muted)
label(.965, .029, r'$G_L = \partial_{\ln L} j_L$     /     No later measurements', 10.5, muted, ha='right')
for ext in ['png', 'pdf']:
    fig.savefig(root/f'figures/Width-evolution-panel.{ext}', dpi=220,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
