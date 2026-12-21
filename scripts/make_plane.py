"""F6. One full spatial period and signed temporal response."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json
root=Path(__file__).resolve().parents[1]
cfg=json.loads((root/'config/d4.json').read_text())
data=np.genfromtxt(root/'outputs/D4-plane.csv',delimiter=',',names=True)
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':11})
fig,axs=plt.subplots(2,2,figsize=(11,6.7),layout='constrained')
for row,anchor in enumerate(cfg['anchors']):
    d=data[data['anchor']==anchor].reshape(cfg['samples'],-1)
    n=d.shape[1]//cfg['k']+1
    a,b=axs[row]
    scale=1e3 if anchor==-8 else 1e8
    for field,label,col in [('S',r'$s/H$','#205882'),('K',r'$\mathcal{K}$','#bf5723'),('delta_q',r'$q-q_{\rm FL}$','#347451')]:
        a.plot(d['time'][:,0],d[field][:,0]*scale,lw=2,label=label,color=col)
        b.plot(d['x'][-1,:n]*cfg['k']/np.pi,d[field][-1,:n]*scale,lw=2,color=col)
    for ax in (a,b):
        ax.axhline(0,color='.4',lw=.7)
        ax.spines[['top','right']].set_visible(False)
        ax.grid(alpha=.16)
        ax.margins(x=.01,y=.09)
    a.set_ylabel(('Early toy' if row==0 else 'Present anchor')+r'  ($\times 10^{-'+str(int(np.log10(scale)))+'}$)')
    b.set_xticks([0,.5,1,1.5,2])
    lo=min(a.get_ylim()[0],b.get_ylim()[0]);hi=max(a.get_ylim()[1],b.get_ylim()[1])
    a.set_ylim(lo,hi);b.set_ylim(lo,hi)
axs[0,0].set_title(r'Worldline at $x=0$')
axs[0,1].set_title(r'Spatial profile at $\tau=0.6$')
axs[1,0].set_xlabel(r'Dust proper time $\tau=H_{\rm ref}(t-t_a)$')
axs[1,1].set_xlabel(r'Comoving phase $kx/\pi$')
fig.legend(*axs[0,0].get_legend_handles_labels(),loc='outside upper center',ncol=3,frameon=False)
for ext in ['png','pdf']:
    fig.savefig(root/'figures'/('Plane-response-panel.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
