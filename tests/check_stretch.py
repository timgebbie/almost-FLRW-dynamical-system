"""D7 tests. Tensors in the geodesic matter frame, D1 signs."""
from pathlib import Path
import json,sys
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from stretch import fields,histories,split,response

c,d=[json.loads((root/f'config/d{i}.json').read_text()) for i in [7,6]]
n=c['points']
x,z=np.meshgrid(np.arange(n)*2*np.pi/n,np.arange(n)*2*np.pi/n,indexing='ij')
k,l=c['modes']
A,B=np.sin(k*x),np.sin(l*z)
W,U,T=fields(c,A,B)
mv=lambda S,w:np.einsum('...ij,...j->...i',S,w)
peak=lambda a:float(np.max(abs(a)))
assert peak(mv(U,fields(c,A,0*B)[0]))==0
assert peak(mv(T,fields(c,0*A,B)[0]))<1e-16
assert peak(mv(U+T,W)-mv(U,fields(c,0*A,B)[0])-mv(T,fields(c,A,0*B)[0]))<1e-16
report=['D7 dust-frame response. Absolute residuals in anchor units.']
out=[]
for anchor in c['anchors']:
    V=c['tilt']
    N,H,M=histories(c,d,anchor,c['samples'][-1])

    err=peak(M[:,0]-M[:,1])
    integ=peak(M[:,2]-M[:,3])
    conv=[]
    for samples in c['samples'][:-1]:
        small=histories(c,d,anchor,samples)[2]
        conv.append(peak(small[:,2]-M[:,2,::(len(N)-1)//(samples-1)]))
    assert max(err,integ,*conv)<c['gate']
    S=U*M[0,1,0]+T*M[1,1,0]
    f=mv(S,W)
    # Mixed harmonics only for stretching. Self-products remain in Raychaudhuri.
    modes=set(zip(*np.where(np.linalg.norm(np.fft.fft2(f,axes=(0,1)),axis=2)/n**2>1e-13)))
    assert modes=={(i%n,j%n) for i in [k,-k] for j in [l,-l]}
    ray=(2*(W*W).sum(-1)-(S*S).sum((-2,-1)))/3
    power=abs(np.fft.fft2(ray))/n**2
    assert min(power[0,0],power[2*k,0],power[0,2*l])>1e-10
    Q=S@S+W[...,None,:]*W[...,None]
    Q-=np.trace(Q,axis1=-2,axis2=-1)[...,None,None]*np.eye(3)/3
    assert peak(np.trace(Q,axis1=-2,axis2=-1))<1e-15
    w,u,t=fields(c,np.array(1.),np.array(1.))
    R=mv(response([u,t],*M[:,2]),w)
    a,b=split(w,R)
    # W dot R = -I1 k2^2 V^2 / 4 for both sines unity.
    assert peak(R@w + M[0,2]*l*l*V*V/4)<1e-16
    assert a[-1]>0 and b[-1]>0
    assert peak(mv(response([u,t],*M[:,3]),w)-R)<1e-10
    out.extend(np.column_stack((N*0+anchor,N,H,M[0,1],M[1,1],M[0,2],M[1,2],a,b)))
    F,G=split(W,mv(U*M[0,2,-1]+T*M[1,2,-1],W))
    assert abs(F.min()+F.max())<1e-14 and F.max()>0
    report.extend([f'anchor {anchor}',
        f'shear {err:.3g}, integrated shear {integ:.3g}, mesh differences {conv[0]:.3g}, {conv[1]:.3g}',
        f'final parallel [{F.min():.7g}, {F.max():.7g}], peak transverse {G.max():.7g}',
        f'initial kinematic Raychaudhuri mean {ray.mean():.7g}, peak quadratic PSTF {peak(Q):.7g}'])
np.savetxt(root/'outputs/D7-response.csv',out,delimiter=',',header='anchor,N,H,s1,s2,I1,I2,parallel,transverse',comments='',fmt='%.13g')
report.append('PASS single-mode null, cross modes, signed projection, scalar and PSTF sources. No complete second-order spacetime.')
print(*report,sep='\n')
(root/'diagnostics/D7-checks.txt').write_text('\n'.join(report)+'\n')
