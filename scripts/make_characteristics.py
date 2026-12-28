"""F12. Different entry times, one received sky and an analytic comparison."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
cfg = json.loads((root/'config/d10.json').read_text())
def values(name):
    return np.loadtxt(root/'outputs'/name, delimiter=',', skiprows=1).T

z, pos, start = values('D10-rays.csv')
u, projection, exact = values('D10-sky.csv')
Z, eta = cfg['event_Z'], cfg['event_eta']
blue, orange, green, ink = '#155679', '#ad5020', '#146555', '#233647'
plt.rcParams.update({'font.family':'serif', 'mathtext.fontset':'dejavuserif', 'font.size':10})
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.25), layout='constrained')
fig.suptitle('F12   |   Photon paths and the received octopole', fontsize=14, weight='bold')
s = np.linspace(pos.min()-.35, pos.max()+.25, 401)
curve = -cfg['section_depth']*(1+np.sin(s))
a.fill_between(s, -1.05, curve, color='#eef2f4')
a.plot(s, curve, color=green, lw=2)
for xi, ti in zip(pos, start):
    a.plot([xi, Z], [ti, eta], color=blue, lw=1.12)
    a.annotate('', xy=(xi*.46+Z*.54, ti*.46+eta*.54), xytext=(xi*.62+Z*.38, ti*.62+eta*.38),
               arrowprops=dict(arrowstyle='-|>', color=blue, lw=1.1, mutation_scale=10))
a.scatter(pos, start, color=green, s=22, zorder=4)
a.scatter([Z], [eta], color=orange, s=36, zorder=4)
a.text(Z+.09, eta-.013, 'Reception', color=orange, va='center')
a.text(-.88, -.68, 'Entry surface', color=green)
a.set(xlim=(s[0], s[-1]), ylim=(-1., .63), xlabel=r'Comoving position $Z$',
      ylabel=r'Conformal time $\eta$', title='(a)  Longitudinal projections of seven rays')
b.plot(u, 1000*exact, color=blue, lw=2, label=r'$24\,j_7(u)/u^3$')
b.plot(u[::5], 1000*projection[::5], 'o', ms=4.5, mfc='white', mec=orange,
       label='Transported sky')
b.set(xlabel=r'Streaming phase $u=k\eta$', ylabel=r'$10^3 R_T/A_k$ at $Z=0$',
      title='(b)  Response with a finite fourth moment', xlim=(-.25,cfg['phase_end']+.25))
b.legend(loc='upper left', frameon=False, fontsize=8.5)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Characteristics-panel.'+ext), dpi=180,
                metadata={'CreationDate':None} if ext=='pdf' else {})
