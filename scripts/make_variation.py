"""F13. Sensitivity at a curved inlet and an independent sky remapping test."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
def read(name):
    return np.loadtxt(root/'outputs'/name, delimiter=',', skiprows=1).T


z, _, _, _, _, dZ, dt, fdZ, fdt = read('D11-entry.csv')
angle, rigid, varied, tangent = read('D11-sky.csv')
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F13   |   Ray separation and angular mixing', fontsize=14, weight='bold')
for exact, measured, name, colour in [(dZ, fdZ, r'$\partial Z_i/\partial z$', blue),
                                       (dt, fdt, r'$\partial\eta_i/\partial z$', orange)]:
    a.plot(z, exact, color=colour, lw=2, label=name)
    a.plot(z[::10], measured[::10], 'o', mfc='white', mec=colour, ms=4.5)
a.plot([], [], 'o', mfc='white', mec=ink, ms=4.5, label='Ray differences')
a.axhline(0, color=ink, lw=.7, alpha=.5)
a.set(xlabel=r'Received direction cosine $z$', ylabel='Entry derivative in conformal units',
      title='(a)  Curved FL entry surface', xlim=(-1.04,1.04), ylim=(-1.8,.82))
a.legend(loc='lower right', frameon=False, fontsize=9)
b.plot(angle, varied, color=orange, lw=2, label=r'Angle $\beta e_x$')
b.plot(angle, rigid, color=blue, lw=1.8, label=r'Common angle $\beta$')
near = abs(angle) <= .27
b.plot(angle[near], tangent[near], '--', lw=1.15, color=ink, label='Tangent at zero')
b.set(xlabel=r'Angle parameter $\beta$ (rad)', ylabel=r'Received octopole $\langle S_3 F\rangle$',
      title='(b)  Remapping the fourth harmonic', ylim=(-.047,.047))
b.legend(loc='lower left', frameon=False, fontsize=9)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Variation-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
