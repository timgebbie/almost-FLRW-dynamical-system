"""F16. Omitting angular transport and changing the rotation rate."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]


def read(name):
    return np.genfromtxt(root/'outputs'/name, delimiter=',', names=True)


rays = read('D14-rays.csv')
r = rays[(rays['tilt'] == 1) & (rays['nodes'] == rays['nodes'].max())]
spin = read('D14-spin.csv')
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F16   |   Shear inferred from the integrated residual', fontsize=14, weight='bold')
for key, name, colour, style in [('omit_spin', 'Rotation omitted', orange, '-'),
                                  ('omit_shear', 'Shear drift omitted', blue, '--'),
                                  ('fine_error', 'Full transport', green, '-')]:
    a.plot(r['offset'], r[key], style, lw=2, label=name, color=colour)
a.set(xlabel=r'Offset $d$ of the incoming plane', ylabel='Shear error in frame units',
      title='(a)  Rotating geodesic frame', xlim=(0,1.02), ylim=(-.003,.058))
a.legend(loc='upper left', frameon=False, fontsize=9)
for p, aligned, name, colour in [(1, 0, r'Rotation rate $1/\epsilon$', orange),
                                  (0, 0, 'Unit rotation rate', blue),
                                  (1, 1, r'Axial symmetry, rate $1/\epsilon$', green)]:
    rows = spin[(spin['power'] == p) & (spin['aligned'] == aligned)]
    b.plot(rows['epsilon'], rows['shear_norm'], 'o-', lw=1.8, color=colour, ms=4.5,
           mfc='white', label=name)
b.set(xlabel=r'Smallness parameter $\epsilon$', ylabel='Inferred shear norm in test units',
      title='(b)  Prescribed quadrupoles', xlim=(-.018,.52), ylim=(-.01,.157))
b.legend(loc='upper left', bbox_to_anchor=(.02,.87), frameon=False, fontsize=9)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Residual-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
