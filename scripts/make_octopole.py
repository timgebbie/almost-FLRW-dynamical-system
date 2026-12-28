"""F11. Exact free streaming and the order-three regularity threshold."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
def read(name):
    return np.loadtxt(root/'outputs'/name, skiprows=1, delimiter=',').T

u, K, source, integral = read('D9-transport.csv')
k, eps, original, intermediate, limit = read('D9-scaling.csv')
blue, orange, green = '#155679', '#ad5020', '#106955'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.35), layout='constrained')
fig.suptitle('F11   |   Free streaming and the third octopole derivative', fontsize=14, weight='bold')
a.fill_between(u, 0, source/K[-1], color='#f7eadc')
a.plot(u, source/K[-1], color=orange, label=r"$K'(u)/K(1)$   source", lw=2)
a.plot(u, K/K[-1], color=blue, label=r'$K(u)/K(1)$   response', lw=2)
a.plot(u[::25], integral[::25]/K[-1], 'o', mfc='white', mec=blue, ms=5, label='Integrated source')
a.set(xlabel=r'Streaming phase $u=k\,\Delta\eta$', ylabel='Normalised projection',
      title='(a)  Rank-four flux into the octopole', xlim=(-.01, 1.03), ylim=(-.08, 4.2))
a.legend(loc='upper left', frameon=False, fontsize=9)
for peak, colour, marker, label in [
        (original, orange, 'o', r'$A_k=\epsilon$  (D3)'),
        (intermediate, blue, 's', r'$A_k=\epsilon/k^2$'),
        (limit, green, '^', r'$A_k=\epsilon/k^3$')]:
    b.loglog(k, peak/(K[-1]*eps), marker+'-', ms=4, color=colour, label=label)
b.set(xlabel=r'Comoving mode $k$', ylabel=r'$\max_Z |\partial_Z^3 R_T|\,/\,[\epsilon\,K(1)]$',
      title=r'(b)  Order relative to $\epsilon=1/k$ at $u=1$', ylim=(.22,4e11))
b.legend(loc='upper left', frameon=False, fontsize=9)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.17)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Octopole-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
