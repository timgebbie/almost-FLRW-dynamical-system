"""D6 vector Fourier amplitudes in the physical dust frame."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
def get(f):
    return np.genfromtxt(root/f,names=True,delimiter=',',dtype=None,encoding='utf8')
r=get('outputs/D6-history.csv');w=get('diagnostics/D6-ordered.csv')
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':10})
fig,((a,b),(c,d))=plt.subplots(2,2,figsize=(10,6.8),layout='constrained')
fig.suptitle('F8   |   Tilted dust and the linear vector mode',weight='bold',fontsize=14)
for k,col,ls in [(1,'#1f527b','-'),(2,'#c06327','--'),(4,'#218372','-.'),(8,'#623f85',':')]:
    u=r[(r['anchor']==-8)&(r['k']==k)]
    x=-u['omega_im']/u['H'];y=-u['B_re_H2']
    a.plot(x,y,ls,color=col,lw=2,label=f'$k={k}$')
    a.annotate('',(x[58],y[58]),(x[48],y[48]),arrowprops=dict(arrowstyle='->',color=col,lw=2))
    a.scatter(x[0],y[0],s=24,color=col)
    c.plot(u['N'],1000*u['pi_im'],ls,color=col,lw=2)
a.set(xlabel=r'$|\widehat{\omega}_z|/H$',ylabel=r'$|\widehat{\mathcal{H}}_{xz}|/H^2$',title='(a)  Early toy, projected trajectories')
a.set_xlim(left=0);a.set_ylim(bottom=0)
a.legend(ncol=2,frameon=False,loc='lower right')
c.set(xlabel=r'$N=\ln(a/a_a)$',ylabel=r'$10^3\,{\rm Im}\,\widehat{\pi}_{xy}$',title='(c)  Photon stress in the early toy')
for epoch,label,col,ls in [(-8,'Early toy','#1f527b','-'),(0,'Present','#c06327','--')]:
    u=r[(r['anchor']==epoch)&(r['k']==4)]
    b.plot(u['N'],u['gain'],ls,label=label,color=col,lw=2)
b.plot(u['N'],np.exp(-2*u['N']),':',label='Physical gain',color='black',lw=2)
b.set(xlabel=r'$N=\ln(a/a_a)$',ylabel='Gain',title='(b)  Expansion-normalised rotation')
b.legend(frameon=False)
for m,col,ls,marker,label in [('v','#1f527b','-','o','Dipole'),('P','#c06327','--','s','Quadrupole'),('R','#218372','-.','^','Octupole')]:
    u=w[(w['anchor']==-8)&(w['moment']==m)&(w['word']=='DDD')]
    d.loglog(u['k'],u['peak'],ls,color=col,marker=marker,label=label)
d.set_xticks([1,2,4,8],labels=['1','2','4','8']);d.minorticks_off()
d.set(xlabel=r'Wavenumber $k$',ylabel='Peak absolute amplitude',title='(d)  Third spatial derivatives in the early toy')
d.legend(frameon=False)
for ax in (a,b,c,d):
    ax.grid(alpha=.2);ax.spines[['top','right']].set_visible(False)
for ext in ['png','pdf']:
    fig.savefig(root/'figures'/('Tilted-vector-panel.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
