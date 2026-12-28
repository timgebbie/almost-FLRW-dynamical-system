"""F7. Projected trajectories, derivative budget and passive rotation."""
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
def load(path):
    return np.genfromtxt(root/path,delimiter=',',names=True,dtype=None,encoding='utf8')
c=load('diagnostics/D5-cases.csv');h=load('outputs/D5-history.csv')
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':10})
fig,((a,b),(d,e))=plt.subplots(2,2,figsize=(11,7.2),layout='constrained')
fig.suptitle('F7   |   Photon gradients and rotational damping',weight='bold',fontsize=14)
def fixed(t,anchor):
    return t[(t['anchor']==anchor)&(t['family']=='fixed')&(t['eta']==.02)]
r=fixed(h,-8)
blue,red,green='#174f7c','#b04c1a','#26806d'
for k,col,ls in [(1,blue,'-'),(4,red,'--'),(8,green,'-.')]:
    u=r[r['k']==k]
    x=u['P']*1000;y=u['S']*1000
    a.plot(x,y,ls,color=col,label=f'$k={k}$',lw=2)
    i={1:45,4:34,8:19}[k]
    a.annotate('',(x[i+2],y[i+2]),(x[i],y[i]),arrowprops=dict(arrowstyle='->',color=col,lw=2))
    a.scatter(x[-1],y[-1],color=col,s=20)
a.scatter(0,0,color='black',s=34,marker='x')
a.set(xlabel=r'$10^3 P_{xx}$',ylabel=r'$10^3 s/H$',title='(a)  Projected trajectories at the early crest')
a.legend(frameon=False,ncol=3,fontsize=9,loc='center left',bbox_to_anchor=(0,.21))
for family,col,mark,ls,label in [('fixed',red,'o','-',r'$\eta=0.02$'),('scaled',blue,'s','--',r'$\eta=0.02/k^3$')]:
    u=c[(c['anchor']==-8)&(c['family']==family)]
    if family=='fixed':u=u[u['eta']==.02]
    b.loglog(u['k'],u['D3R'],ls,marker=mark,color=col,label=label,lw=2)
b.set_xticks([1,2,4,8],labels=['1','2','4','8'])
b.minorticks_off();b.legend(frameon=False)
b.set(xlabel='Comoving wavenumber $k$',ylabel=r'$\max |D^3R_{xxx}|$',title='(b)  Octupole derivative in the early toy')
for anchor,col,ls,name in [(-8,blue,'-','Early toy'),(0,red,'--','Present')]:
    u=fixed(h,anchor);u=u[u['k']==8]
    d.plot(u['time'],u['delta'],ls,color=col,lw=2,label=name)
    e.plot(u['time'],u['gain_parallel'],ls,color=col,lw=2,label=name)
    e.plot(u['time'],u['gain_parallel']/u['H'],ls,color=col,lw=1.3,marker='o',ms=4,mfc='white',markevery=8)
d.set(xlabel=r'Dust time $\tau$',ylabel=r'Slice minimum $\delta$',title=r'(c)  Shear inversion margin at $k=8$')
e.set(xlabel=r'Dust time $\tau$',ylabel='Gain relative to initial value',title=r'(d)  Passive axial vorticity at $k=8$')
d.legend(frameon=False)
e.plot([],[],color='.25',marker='o',mfc='white',label=r'$\omega/H$')
e.legend(frameon=False,ncol=3,fontsize=9,loc='lower left')
e.set_ylim(.15,1.04)
for ax in (a,b,d,e):
    ax.grid(alpha=.18);ax.spines[['top','right']].set_visible(False)
for ext in ['pdf','png']:
    fig.savefig(root/'figures'/('Regularity-panel.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
