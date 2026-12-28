"""D8. Frame algebra, exterior transport and conditional comparison."""
from pathlib import Path
import json,sys
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from absorption import comparison,radius
cfg=json.loads((root/'config/d8.json').read_text())
# A horizontal two-form has covariant components F_ij = eps_ijk C_k.
def dual(c):
    x,y,z=c
    return sp.Matrix([[0,z,-y],[-z,0,x],[y,-x,0]])
B=sp.Matrix(3,3,sp.symbols('b:9'))
C=sp.Matrix(sp.symbols('c:3'))
F=dual(C)
assert (dual((B-sp.trace(B)*sp.eye(3))*C)+B.T*F+F*B).expand()==sp.zeros(3)
assert dual(C)*C==sp.zeros(3,1)
# Check the transport law independently using pairs of connecting vectors.
def gradient(t):
    return np.array([[1+.11*t,.12,-.03],[-.08,1-.1*t,.02],[.06,.04,1-.01*t]])
def rhs(t,state):
    G=gradient(t)
    L=state[:9].reshape(3,3)
    return np.r_[(G@L).ravel(),(G-np.eye(3)*np.trace(G))@state[9:12],-np.trace(G)*state[12]]
t=np.linspace(0,1,cfg['samples'])
c0=np.array([.4,-.3,.2])
sol=solve_ivp(rhs,(0,1),np.r_[np.eye(3).ravel(),c0,1.],method='DOP853',rtol=1e-13,atol=1e-15,t_eval=t)
assert sol.success
L=sol.y[:9].T.reshape(-1,3,3)
det=np.linalg.det(L)
err2=np.max(abs(sol.y[9:12].T-(L@c0)/det[:,None]))
err3=np.max(abs(sol.y[12]*det-1))
assert max(err2,err3)<cfg['tolerance']
# Synthetic envelopes. Use d0=1/sqrt(2), a=1 and b=1.
def example(x,y,w=1):
    return comparison(d0=1/np.sqrt(2),ds=0,V0=1,VD=x,VDD=y,fD=.1,fDD=.2,WDD=w)
rows=[]
for x in np.linspace(0,cfg['x_max'],cfg['x_steps']):
    for y in np.linspace(0,cfg['y_max'],cfg['y_steps']):
        M,z,r,u=example(x,y)
        exact=max(abs(np.linalg.eigvals(M)))
        assert abs(exact-r)<1e-13
        if abs(r-1)>1e-12:
            assert (u is not None)==(x<.5 and y<(1-x)*(1-2*x))
        if u is not None:
            assert min(u)>=0 and np.allclose(M@u+z,u)
        rows.append((x,y,r))
assert example(0,1)[3] is None and example(.5,0)[3] is None
u=example(.1,.1,0)
v=example(.1,.1,5)
assert v[2]==u[2] and np.all(v[3]>u[3])
for bad in (0.,-1.,np.inf,np.nan):
    try: comparison(d0=bad,ds=0,V0=0,VD=0,VDD=0,fD=0,fDD=0,WDD=0)
    except ValueError: pass
    else: raise AssertionError('Invalid redshift allowed')
# D3: m=3 harmonics annihilate azimuthal polynomials through degree 2.
phi=np.arange(32)*np.pi/16
for p in range(3):
    for q in range(3-p):
        assert abs(np.mean(np.cos(3*phi)*np.cos(phi)**p*np.sin(phi)**q))<1e-15
d3=comparison(d0=4,ds=0,V0=0,VD=0,VDD=0,fD=0,fDD=0,WDD=0)
assert d3[2]==0 and not d3[3].any()
np.savetxt(root/'outputs/D8-margin.csv',rows,delimiter=',',header='x,y,rho',comments='',fmt='%.15g')
report=f"""D8 covariant residual transfer and conditional absorption
PASS symbolic two-form duality for arbitrary B and axial cancellation
PASS synthetic transport, {len(t)} samples. Two-form error {err2:.4g}, volume error {err3:.4g}
PASS {len(rows)} synthetic matrices vs numerical eigenvalues, strict endpoints, invalid redshift
PASS fixed spectral radius with changed WDD and increased comparison bounds
PASS D3 angular cancellation and null comparison control. See D3 for derivative failure.
No rotating regional envelopes measured. No full constraint propagation claim.
"""
print(report,end='')
(root/'diagnostics/D8-checks.txt').write_text(report)
