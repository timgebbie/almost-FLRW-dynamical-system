"""F17. The cubic null space and mixing of degrees four and two."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]


def fine(name):
    rows = np.genfromtxt(root/'outputs'/name, names=True, delimiter=',')
    return rows[rows['nodes'] == rows['nodes'].max()]


c = fine('D15-cubic.csv')
m = fine('D15-mixing.csv')
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F17   |   Shear from brightness and its logarithm', fontsize=14, weight='bold')
a.plot(c['a'], c['normal_min'], color=blue, lw=2.1, label='Normalised brightness')
a.plot(c['a'], c['log_diagonal'], color=orange, lw=2.1, label='Log brightness')
a.axvline(7, color=ink, ls=':', lw=1.1)
pt = c[c['a'] == 7][0]
for y, colour in [(pt['normal_min'], blue), (pt['log_diagonal'], orange)]:
    a.plot(7, y, 'o', mfc='white', mec=colour, mew=1.5, ms=6, zorder=4)
a.annotate('Two null modes', xy=(7, 0), xytext=(3.3, -.1), color=ink,
           fontsize=9, arrowprops={'arrowstyle':'->', 'color':ink, 'shrinkB':5})
a.set(xlabel=r'Cubic amplitude $a$', ylabel='Smallest eigenvalue of shear operator',
      title='(a)  Cubic symmetry', xticks=[0, 2, 4, 6, 7, 8, 9], xlim=(0,9), ylim=(-.19,.72))
a.legend(loc='upper left', bbox_to_anchor=(.21, 1.), frameon=False, fontsize=9)
b.plot(m['a'], m['brightness_from_log'], lw=2.1, color=blue,
       label=r'Brightness from $L=bP_4$')
b.plot(m['a'], m['log_from_brightness'], lw=2.1, color=orange,
       label=r'Log from $F=1+bP_4$')
for sign in (-1, 1):
    b.plot(m['a'], sign*m['quadratic'], '--', lw=1.2, color=ink,
           label='Quadratic terms' if sign == 1 else None)
b.set(xlabel=r'Fourth harmonic amplitude $b$', ylabel=r'Induced Legendre moment $\langle P_2\,\cdot\,\rangle$',
      title='(b)  Axial symmetry', xlim=(-.8,.8), ylim=(-.0195,.013))
b.legend(loc='lower right', frameon=False, fontsize=9)
for ax in (a,b):
    ax.axhline(0, color=ink, lw=.75, alpha=.6)
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Log-brightness-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
