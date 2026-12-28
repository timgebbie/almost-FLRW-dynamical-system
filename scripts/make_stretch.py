"""F9. Material phases and dust proper-time evolution."""
from pathlib import Path
import sys,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from stretch import fields,split
c=json.loads((root/'config/d7.json').read_text())
data=np.genfromtxt(root/'outputs/D7-response.csv',delimiter=',',names=True)
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'dejavuserif','font.size':10})
fig,((a,b),(d,e))=plt.subplots(2,2,figsize=(10,7),layout='constrained')
fig.suptitle('F9   |   Shear acting on dust vorticity',fontsize=15,weight='bold')
x=np.linspace(0,2,201)
A,B=np.meshgrid(np.sin(np.pi*x),np.sin(np.pi*x))
w,u,v=fields(c,A,B)
t=data[data['anchor']==0][-1]
p,q=split(w,np.einsum('...ij,...j->...i',u*t['I1']+v*t['I2'],w))
for ax,z,cm,title in [(a,p,'RdBu_r','(a)  Signed change in magnitude'),(b,q,'viridis','(b)  Transverse response')]:
    im=ax.imshow(z*1e5,origin='lower',extent=(0,2,0,2),cmap=cm,aspect='auto')
    ax.scatter(.5,.5,marker='o',facecolor='none',edgecolor='white',s=52)
    ax.set(xlabel=r'$\alpha/\pi$',ylabel=r'$\beta/\pi$',title=title,xticks=[0,.5,1,1.5,2],yticks=[0,.5,1,1.5,2])
    fig.colorbar(im,ax=ax,label=r'$10^5$ × response')
for anchor,label,col in [(-8,'Early toy','#155679'),(0,'Present','#bd5221')]:
    r=data[data['anchor']==anchor]
    y=r['parallel']*1e5
    z=r['transverse']*1e5
    d.plot(y,z,color=col,lw=2,label=label)
    d.annotate('',(y[144],z[144]),(y[110],z[110]),arrowprops=dict(arrowstyle='->',lw=2,color=col))
    d.scatter(y[-1],z[-1],color=col,s=20)
    e.plot(r['N'],100*y/1e5/np.linalg.norm(w[50,50]),color=col,lw=2,label=label)
d.set(title='(c)  Response along the marked worldline',xlabel=r'$10^5 R_\parallel$',ylabel=r'$10^5 |R_\perp|$')
e.set(title='(d)  Correction to the linear magnitude',xlabel=r'Background expansion $N$ along the flow',ylabel=r'$100 R_\parallel / |W|$  (%)')
for ax in [d,e]:
    ax.legend(frameon=False);ax.grid(alpha=.18);ax.spines[['top','right']].set_visible(False)
for ext in ['png','pdf']:
    fig.savefig(root/('figures/Stretch-panel.'+ext),dpi=180,metadata={'CreationDate':None} if ext=='pdf' else {})
