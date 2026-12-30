"""Fig. 23. Hidden octopole at two marked dust worldlines."""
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


with (root/'outputs/E4-histories.csv').open() as f:
    rows = list(csv.DictReader(f))
k = config('e2')['paired_mode']
R = 2*config('e4')['octopole_brightness']/35
r0 = 3*config('p1')['histories']['flat'][1]
L = min(float(r['L']) for r in rows)
assert np.isclose(k*L, 2*np.pi)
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
label(.034, .906, 'How a hidden octopole reaches the dipole', 22, family='DejaVu Serif')
divider(.86)
for panel, title in zip([ax, bx, cx, dx], [
        'A    Octopole at the initial event',
        'B    Initial rate of the stress response',
        'C    Stress response at the node',
        'D    Third dipole derivative at the crest']):
    panel.set_title(title, loc='left', fontsize=12.8, weight='bold', pad=16, color=ink)
    for spine in panel.spines.values():
        spine.set_visible(False)
    panel.tick_params(axis='both', labelsize=10.8, length=0, pad=5, colors=muted)
    panel.grid(axis='y', color=rule, lw=.85)
    panel.set_axisbelow(True)
    panel.axhline(0, color=blue, lw=1.4)
for panel in (ax, bx):
    panel.set_xlim(-.08, 2*np.pi+.08)
    panel.set_xticks(np.arange(5)*np.pi/2, ['0', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    panel.set_xlabel(r'Initial phase $kx$', fontsize=11.5, labelpad=4)
    panel.axvline(np.pi/2, color=violet, lw=1.4, ls=':')
    panel.axvline(0, color=muted, lw=1.2, ls='--')
for panel in (cx, dx):
    panel.set_xlim(-.003, .243)
    panel.set_xticks(np.arange(7)*.04)
    panel.set_xlabel(r'Elapsed dust proper time $\tau$', fontsize=11.5, labelpad=5)
for panel, title in zip([ax, bx, cx, dx],
        [r'$10^3\,R_{111}$', r'$10^6\,\partial_\tau K_L$', r'$10^7\,K_L$', r'$\mathcal{T}^3 v_L$']):
    panel.set_ylabel(title, fontsize=12, labelpad=7)
    panel.margins(y=.13)
phase = np.linspace(0, 2*np.pi, 321)
for sign, case, color, style in [(1, 'plus', pos, '-'), (-1, 'minus', neg, '--')]:
    for panel, v, i, mark in [(ax, sign*1e3*R*np.cos(phase), 0, 's'),
                              (bx, -sign*1e6*k*r0*R*np.sin(phase), 80, 'o')]:
        panel.plot(phase, v, color=color, ls=style, lw=2.1)
        panel.scatter(phase[i], v[i], s=52, marker=mark, c=color, edgecolors='white', zorder=5)
    for panel, key, factor in [(cx, 'response_node', 1e7), (dx, 'TTTv_crest', 1)]:
        data = [r for r in rows if r['case']==case and float(r['L'])==L]
        panel.plot([float(r['tau']) for r in data], [factor*float(r[key]) for r in data],
                   color=color, ls=style, lw=2.1)
        if sign==1:
            half = [r for r in rows if r['case']=='half' and float(r['L'])==L][::6]
            panel.scatter([float(r['tau']) for r in half], [factor*float(r[key]) for r in half],
                          s=24, edgecolor=ink, facecolor='white', zorder=5, lw=1.15)
fig.legend([Line2D([], [], color=c, lw=2.2, ls=s) for c, s in [(pos, '-'), (neg, '--')]],
           [r'$+$ phase', r'$-$ phase'], loc='center right', bbox_to_anchor=(.974,.904),
           ncol=2, frameon=False, handlelength=2, columnspacing=1.5, fontsize=11.5)
fig.legend([Line2D([], [], color=blue, lw=1.6),
            Line2D([], [], marker='o', mfc='white', mec=ink, lw=0)],
           ['FL control', 'Half amplitude, positive phase'],
           ncol=2, loc='center', bbox_to_anchor=(.52, .084), frameon=False, fontsize=11)
divider(.059)
label(.035, .029, r'Square and dashed line    $kx=0$     /     Circle and dotted line    $kx=\pi/2$', 10.5, muted)
label(.965, .029, r'$K_L = \partial_{\ln L}\Pi_L$', 10.5, muted, ha='right')
for ext in ['png', 'pdf']:
    fig.savefig(root/f'figures/Stress-response-panel.{ext}', dpi=220,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
