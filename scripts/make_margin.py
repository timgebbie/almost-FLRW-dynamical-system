"""D8. Conditional comparison plane and an exact free-streaming control."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
m=np.loadtxt(root/'outputs/D8-margin.csv',skiprows=1,delimiter=',')
x=np.unique(m[:,0])
y=np.unique(m[:,1])
rho=m[:,2].reshape(len(x),len(y)).T
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':10})
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.35),layout='constrained')
fig.suptitle('F10   |   Rotation bounds and radiation regularity',fontsize=14,weight='bold')
a.contourf(x,y,rho,[0,1,3],colors=['#d9ede7','#f7eadc'])
lines=a.contour(x,y,rho,[.4,.7,1.3,1.6],colors='#526271',linewidths=.85)
a.clabel(lines,fmt='%.1f',fontsize=9)
s=np.linspace(0,.5,301)
a.plot(s,(1-s)*(1-2*s),color='#223346',lw=2)
a.text(.065,.16,r'$\rho<1$',color='#105b4c',fontsize=12)
a.text(.39,.55,r'$\rho>1$',color='#8d451b',fontsize=12)
a.text(.26,.4,r'$\rho=1$',rotation=-46,fontsize=10)
a.scatter([0],[0],s=38,color='#155679',clip_on=False,zorder=6)
a.text(.025,.025,'D3',color='#155679')
a.set(xlabel=r'$x=aV_D$',ylabel=r'$y=aV_0(b_s+aV_{DD})$',title='(a)  Comparison matrix, synthetic budgets')
k=2.**np.arange(1,13)
K=float(next(line.split()[4] for line in (root/'diagnostics/D3-checks.txt').read_text().splitlines() if line.startswith('PASS K(1) Taylor centre')).rstrip(','))
b.loglog(k,k*k*K,'o-',ms=4,color='#ad5020',label=r'$k^2 K(1)$, third derivative')
b.loglog(k,K/k,'s-',ms=4,color='#155679',label=r'$K(1)/k$, amplitude')
b.set(xlabel=r'Comoving mode $k$',ylabel='Peak comoving magnitude',title=r'(b)  D3 at streaming phase one, $\rho=0$')
b.legend(loc='center right',fontsize=9,frameon=False)
b.grid(alpha=.18)
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Absorption-panel.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
