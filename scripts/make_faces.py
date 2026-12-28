"""Companion to F1. Curves generated from accepted P1 dilution laws."""
from pathlib import Path
import sys,itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from flrw import exact,HISTORIES,LABELS,deceleration,N_EXP
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':11})
fig=plt.figure(figsize=(9,10),layout='constrained')
grid=fig.add_gridspec(3,2,height_ratios=[1.56,1,1])
fig.suptitle('FL density flow and its four invariant faces',fontsize=16,weight='bold')
N=np.linspace(-14,9,2301)
ink='#24323f'; blue='#006aa4'
def arrow(ax,u,v,col,size):
    ax.add_patch(FancyArrowPatch(u,v,arrowstyle='-|>',mutation_scale=size,lw=1,color=col,shrinkA=0,shrinkB=0,zorder=5))
def flow(ax,V,seed,highlight=False):
    x=exact(N,seed)
    assert np.max(abs(x.sum(axis=1)-1))<2e-14 and np.all(x[:,seed==0]==0)
    assert np.max(np.diff(deceleration(x)))<1e-13
    p=x@V
    col=blue if highlight else ink
    ax.plot(*p.T,color=col,lw=2 if highlight else .9,zorder=4 if highlight else 2)
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    for frac in ([.28,.74] if highlight else [.48]):
        j=np.searchsorted(dist,frac*dist[-1])
        arrow(ax,p[j-2],p[j+2],col,13 if highlight else 10)
    if highlight:
        ax.scatter(*(seed@V),color=blue,edgecolor='white',s=50,zorder=6)
def frame(ax,V,idx,offsets):
    ax.set_aspect('equal');ax.axis('off')
    for i,j in itertools.combinations(idx,2):
        if N_EXP[i]<N_EXP[j]:i,j=j,i
        u,v=V[i],V[j]
        ax.plot(*np.array([u,v]).T,color=ink,lw=1.2,ls='--' if len(idx)==4 and 2 in (i,j) else '-')
        arrow(ax,.49*u+.51*v,.42*u+.58*v,ink,11)
    for i,off in zip(idx,offsets):
        ax.scatter(*V[i],s=28,color=ink,zorder=6)
        ax.annotate(LABELS[i],V[i],xytext=off,textcoords='offset points',ha='center',va='center',weight='bold',size=12)
    ax.set(xlim=(-1.14,1.14),ylim=(-.12,1.39))
a=fig.add_subplot(grid[0,:])
V=np.array([[1.,0.],[-1.,0.],[.12,.42],[0.,1.26]])
frame(a,V,[0,1,2,3],[(12,-2),(-12,-2),(12,1),(0,10)])
for seed in [[.08,.35,.5,.07],[.32,.23,.33,.12],[.08,.3,.12,.5],[.52,.12,.27,.09]]:
    flow(a,V,np.array(seed))
flow(a,V,HISTORIES['flat'],True)
a.annotate('Planck projection today',HISTORIES['flat']@V,xytext=(.55,1.06),arrowprops=dict(arrowstyle='-',color=blue),color=blue,fontsize=10)
a.text(-1.12,1.11,'(i)   Expanding sector',weight='bold')
a.text(-1.12,.97,r'$\Omega_k\geq 0,\ \Omega_\Lambda\geq 0$')
a.text(-1.12,.84,r'Increasing $N$')
for i,(omit,title) in enumerate([(1,r'(ii)   $\Omega_r=0$     No radiation'),(0,r'(iii)   $\Omega_m=0$     No dust'),(3,r'(iv)   $\Omega_\Lambda=0$     No vacuum term'),(2,r'(v)   $\Omega_k=0$     Spatially flat')]):
    a=fig.add_subplot(grid[1+i//2,i%2]);a.set_title(title,fontsize=11,pad=4)
    idx=sorted(set(range(4))-{omit},key=lambda j:-N_EXP[j])
    V=np.zeros((4,2));V[idx]=[[-1,0],[1,0],[0,1.23]]
    frame(a,V,idx,[(-11,-2),(11,-2),(0,10)])
    for mid in [.045,.16,.32,.5,.68,.85]:
        seed=np.zeros(4);seed[idx]=[(1-mid)/2,mid,(1-mid)/2]
        flow(a,V,seed)
    if omit==2:flow(a,V,HISTORIES['flat'],True)
for ext in ['png','pdf']:
    fig.savefig(root/'figures'/('FL-invariant-faces.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
