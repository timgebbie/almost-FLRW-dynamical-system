"""Dust-frame 1+3 response in a Fermi triad along material worldlines."""
import numpy as np
from scipy.integrate import cumulative_simpson
from vector import vector

def integral(y,N):
    return cumulative_simpson(y,x=N,axis=0,initial=0)

def histories(c,d,anchor,n):
    # s multiplies sin(phase). D6 tabulates imaginary Fourier amplitudes.
    modes=[]
    for k in c['modes']:
        N,F,res=vector(anchor,k,c['tilt'],c['nodes'],dict(d,samples=n))
        H=F[0].real
        a2=np.exp(2*N)
        s=-F[6].imag
        source=(F[8].imag-F[4].imag/2)/H
        cov=(s[0]+integral(a2*source,N))/a2
        assert max(res)<c['gate']
        modes.append((s,cov,integral(cov/H,N),integral(s/H,N)))
    return N,H,np.array(modes)

def fields(c,A,B):
    # A and B are sines of material phase labels.
    X,Y,Z=np.eye(3)
    P=(X+Y)/np.sqrt(2)
    k,l=c['modes']
    def shear(n,p):
        return np.outer(n,p)+np.outer(p,n)
    W=c['tilt']/2*(k*A[...,None]*np.cross(X,Y)+l*B[...,None]*np.cross(Z,P))
    return W,A[...,None,None]*shear(X,Y),B[...,None,None]*shear(Z,P)

def split(W,R):
    norm=np.linalg.norm(W,axis=-1)
    unit=W/np.where(norm>1.e-14,norm,1)[...,None]
    along=(unit*R).sum(-1)
    across=np.linalg.norm(R-along[...,None]*unit,axis=-1)
    return along,across

def response(M,u,v):
    return u[...,None,None]*M[0]+v[...,None,None]*M[1]
