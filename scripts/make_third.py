"""F15. Third derivatives of the entry redshift and a normalised dipole."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
z, _, _, red, shift, other, direct = np.loadtxt(
    root/'outputs/D13-entry.csv', delimiter=',', skiprows=1).T
k, power, _, _, measured, ratio, _ = np.loadtxt(
    root/'outputs/D13-sky.csv', delimiter=',', skiprows=1).T
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.25), layout='constrained')
fig.suptitle('F15   |   Third derivatives of redshift and brightness', fontsize=14, weight='bold')
a.axhline(0, color=ink, lw=.7, alpha=.5)
a.plot(z, red, color=blue, lw=2, label=r'Total $\partial_z^3 A$')
a.plot(z, shift, '--', color=orange, lw=1.5, label='Third entry shift')
a.plot(z, other, ':', color=green, lw=2, label='Remaining terms')
a.plot(z[::8], direct[::8], 'o', mfc='white', mec=blue, ms=4.5, label='Ray differences')
a.set(xlabel=r'Received direction cosine $z$', ylabel='Third derivative of log redshift',
      title='(a)  Curved FL entry surface', xlim=(-1.,1.), ylim=(-.55,3.55))
a.legend(loc='upper right', frameon=False, fontsize=9)
for p, colour, style in [(1, orange, '-'), (3, blue, '--'), (4, green, '-')]:
    keep = power == p
    b.plot(k[keep], ratio[keep], style, color=colour, lw=1.9, label=rf'$p={p}$')
    b.plot(k[keep], abs(measured[keep])*k[keep], 'o', mfc='white', mec=colour, ms=4.5)
b.set(xscale='log', yscale='log', xlabel=r'Wavenumber $k$',
      ylabel=r'Third dipole derivative $|m^{(3)}(0)|/\epsilon$',
      title=r'(b)  Prescribed residual of amplitude $k^{-p}$', ylim=(.13,2e7))
ticks = np.unique(k)
b.set_xticks(ticks, [str(int(v)) for v in ticks])
b.minorticks_off()
b.plot([], [], 'o', mfc='white', mec=ink, ms=4.5, label='Sky integral')
b.legend(loc='upper left', frameon=False, fontsize=9)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Third-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
