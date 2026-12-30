"""F20. Two resolutions at the same D4 events. No fitted or interpolated curves."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parents[1]
time = json.loads((root/'config/e1.json').read_text())['figure_time']
k = json.loads((root/'config/d4.json').read_text())['k']
data = []
for label in ('quarter', 'half'):
    rows = np.genfromtxt(root/f'outputs/E1-{label}.csv', names=True, delimiter=',')
    data.append(rows[rows['tau'] == time])
assert len(data[0]) == 32 and np.array_equal(data[0]['x'], data[1]['x'])
assert np.allclose([d['L'][0] for d in data], [np.pi/8, np.pi/4])
phase = np.r_[k*data[0]['x'], 2*np.pi]
ink, muted, rule = '#172f44', '#486279', '#c2d0db'
blue, crest, trough = '#0959af', '#b54410', '#007465'
styles = [dict(color=ink, linewidth=2.25), dict(color='#825299', linewidth=2.25,
                                              linestyle=(0, (4, 2)))]
plt.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'text.color': ink, 'axes.labelcolor': ink, 'pdf.fonttype': 42})
fig, panels = plt.subplots(2, 2, figsize=(12.6, 8.25))
fig.subplots_adjust(left=.081, right=.967, bottom=.142, top=.739, hspace=.65, wspace=.24)


def label(x, y, body, size, color=ink, **kwargs):
    fig.text(x, y, body, va='center', fontsize=size, color=color, **kwargs)


def divider(y):
    fig.add_artist(Line2D([.034, .966], [y, y], transform=fig.transFigure, color=rule, lw=1))


label(.035, .962, 'ALMOST-FLRW     /     PHYSICAL RESOLUTION', 10, muted, weight='bold')
label(.965, .962, rf'1+3 COVARIANT DYNAMICS     /     $\tau = {time:.2f}$', 10, muted,
      ha='right', weight='bold')
label(.033, .902, 'One radiation field at two proper lengths', 24, family='DejaVu Serif')
handles = [Line2D([], [], **s) for s in styles]+[Line2D([], [], color=blue, lw=1.3)]
fig.legend(handles, [r'$L=\lambda_0/4$', r'$L=\lambda_0/2$', 'FL'], ncol=3, fontsize=11.5,
           loc='center right', bbox_to_anchor=(.976, .90), frameon=False,
           handlelength=2.1, columnspacing=1.35, handletextpad=.6)
divider(.852)
specs = [
    ('A', 'Longitudinal quadrupole', 'P', r'$10^3\,P_L$', 1e3, 2.6, 2),
    ('B', 'Stress divergence difference', 'pi_cov', r'$10^{16}\,\mathcal{R}_{\pi,L}$', 1e16, 3.4, 3),
    ('C', 'Flux rate difference', 'rate_gap', r'$10^8\,M_L$', 1e8, 7.4, 6),
    ('D', 'After the width correction', 'after_scale', r'$10^{15}\,Q_L$', 1e15, 3.8, 3)
]
ticks = np.linspace(0, 2*np.pi, 5)
for ax, (panel, title, key, unit, factor, limit, top) in zip(panels.flat, specs):
    ax.set_title(f'{panel}    {title}', loc='left', weight='bold', color=ink, pad=31 if panel in 'AB' else 14, fontsize=13)
    ax.set(xlim=(-.07, 2*np.pi+.07), ylim=(-limit, limit), yticks=[-top, 0, top])
    ax.set_ylabel(unit, fontsize=13, labelpad=3)
    ax.set_xticks(ticks, [r'$0$', r'$\pi/2$', r'$\pi$', r'$3\pi/2$', r'$2\pi$'])
    ax.tick_params(axis='both', labelsize=11, length=0, pad=6, colors=muted)
    for spine in ax.spines.values():
        spine.set_visible(False)
    for i, tick in enumerate(ticks):
        col = muted if i % 2 else trough if i == 2 else crest
        ax.axvline(tick, color=col, lw=1, alpha=.48 if i % 2 == 0 else .25, zorder=0)
        ax.get_xticklabels()[i].set_color(col)
    ax.grid(axis='y', color=rule, alpha=.47, lw=.9)
    ax.axhline(0, color=blue, lw=1.2)
    for d, style in zip(data, styles):
        values = np.r_[d[key], d[key][0]]*factor
        assert np.max(abs(values)) < limit
        ax.plot(phase, values, **style)
    if panel in 'AB':
        for i, name, col in [(0, 'Crest', crest), (1, 'Node', muted), (2, 'Trough', trough),
                             (3, 'Node', muted), (4, 'Crest', crest)]:
            ax.text(ticks[i], 1.075*limit, name, ha='center', va='bottom', color=col, fontsize=10)

divider(.081)
label(.035, .043, r'Initial phase $kx$    /    The same dust worldlines in all four panels', 11, muted)
label(.965, .043, r'$Q_L=M_L+X_L\,\partial_{\ln L} j_L$    /    Vertical scales differ', 11,
      muted, ha='right')
for ext in ['png', 'pdf']:
    fig.savefig(root/f'figures/Proper-window-panel.{ext}', dpi=240,
                metadata={'CreationDate': None} if ext == 'pdf' else {})
plt.close(fig)
