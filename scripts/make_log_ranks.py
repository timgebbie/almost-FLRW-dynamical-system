"""F18. Resolve the missing modes and show the full signed amplitude range."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
data = np.genfromtxt(root/'outputs/D16-ranks.csv', names=True, delimiter=',')
data = data[data['nodes'] == data['nodes'].max()]
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F18   |   Recovering shear from higher angular ranks', fontsize=14, weight='bold')
for key, label, colour, ls in [('d2', 'Rank 2', orange, '-'), ('d4', 'Rank 4', blue, '--'),
                               ('d6', 'Rank 6', green, '-')]:
    c = data[(data['a'] >= 0) & (data['a'] <= 9)]
    a.plot(c['a'], c[key], color=colour, ls=ls, lw=2, label=label)
    a.plot(7, c[key][c['a']==7][0], 'o', mfc='white', mec=colour, mew=1.5, ms=6, zorder=4)
a.axvline(7, color=ink, ls=':', lw=1.1)
a.set(xlabel=r'Cubic amplitude $a$', ylabel='Angular RMS per unit shear',
      title='(a)  One diagonal mode', xticks=[0, 2, 4, 6, 7, 8, 9], xlim=(0,9), ylim=(-.07,1.71))
a.legend(loc='upper center', frameon=False, fontsize=9)
for key, label, colour, ls in [('gap2','2',orange,'-'),('gap24','2 + 4',blue,'--'),
                               ('gap246','2 + 4 + 6',green,'-')]:
    b.plot(data['a'], data[key], lw=2, ls=ls, color=colour, label=label)
for t in [-10.5, 7]:
    b.plot(t, 0, 'o', mfc='white', mec=orange, mew=1.5, ms=6)
for t, m, color in [(-726/73, np.sqrt(288/2555), blue),(143/37,np.sqrt(3712/3885), green)]:
    b.axhline(m, lw=.9, color=color, ls=':', alpha=.9)
    b.plot(t, m, 'o', mfc='white', mec=color, mew=1.5, ms=6, zorder=4)
b.set(xlabel=r'Cubic amplitude $a$', ylabel='Smallest singular value',
      title='(b)  All five shear modes', xticks=[-10.5,-7,-3,0,4,7,10],
      xticklabels=['−10.5','−7','−3','0','4','7','10'], xlim=(-13,10), ylim=(-.11,2.77))
b.legend(loc='upper center', frameon=False, fontsize=9, ncol=3, columnspacing=1.1)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Log-ranks-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
