"""F14. A moving entry surface and the order of two projected variations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
z, _, _, red, shift, rate, direct = np.loadtxt(
    root/'outputs/D12-entry.csv', delimiter=',', skiprows=1).T
rows = np.genfromtxt(root/'outputs/D12-rays.csv', names=True, dtype=None,
                     encoding='utf-8', delimiter=',')
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F14   |   Second variations along neighbouring rays', fontsize=14, weight='bold')
a.axhline(0, color=ink, lw=.7, alpha=.5)
a.plot(z, red, color=blue, lw=2, label=r'Total $\partial_z^2 A$')
a.plot(z, shift, '--', color=orange, lw=1.6, label='Entry time term')
a.plot(z, rate, ':', color=green, lw=2, label='Rate term')
a.plot(z[::10], direct[::10], 'o', mfc='white', mec=blue, ms=4.5, label='Ray differences')
a.set(xlabel=r'Received direction cosine $z$', ylabel='Second derivative of log redshift',
      title='(a)  Curved FL entry surface', xlim=(-1.04,1.04))
a.legend(loc='lower right', frameon=False, fontsize=9)
for pair, label, colour in [('time-space', 'Time and position', orange),
                            ('mixed', 'Position and angle', blue),
                            ('angular', 'Same angle twice', green)]:
    data = rows[rows['pair']==pair]
    x = data['ray']+1
    b.vlines(x, 0, data['curvature_norm'], color=colour, alpha=.22)
    b.plot(x, data['curvature_norm'], '_', ms=14, mew=2, color=colour, label=label)
    b.plot(x, data['direct_gap'], 'o', ms=5, mfc='white', mec=colour)
b.plot([], [], 'o', mfc='white', mec=ink, ms=5, label='Ray differences')
b.set(xlabel='Reference ray', ylabel='Norm of the direction commutator',
      title='(b)  Rotating geodesic frame', xticks=x, ylim=(-.004,.089))
b.legend(loc='upper center', ncol=2, frameon=False, fontsize=9, columnspacing=.6)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Second-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
