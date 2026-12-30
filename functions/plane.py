"""Plane symmetry in dust proper time. Units c=H_ref=1."""
import numpy as np
from bianchi import Model

def evolve(anchor, k, eta, duration, samples, resolution, observer=None, *, initial_data=None):
    """Evolve D4. Optional data supply X, Y, dust and brightness at A=B=0.

    The caller must check constraint compatibility and regularity for its data.
    """
    nx,nz,steps=resolution
    assert steps%(samples-1)==0 and nx%2==0
    m0,r0,L=Model(anchor,0,eta).densities
    x=np.arange(nx)*2*np.pi/nx
    z,w=np.polynomial.legendre.leggauss(nz)
    # Derivative at Gauss points via Legendre interpolant
    V=np.polynomial.legendre.legvander(z,nz-1)
    dV=np.polynomial.legendre.legvander(z,nz-2)@np.polynomial.legendre.legder(np.eye(nz))
    Dz=dV@np.linalg.inv(V)
    W=np.stack([w,w*z,w*z*z,w*(z**3-.6*z)])*.5
    z=z[:,None]
    freq=1j*np.fft.rfftfreq(nx,1/nx)
    freq[-1]=0
    def dx(a):
        return np.fft.irfft(freq*np.fft.rfft(a))
    y=np.zeros((4+nz,nx))
    if initial_data is None:
        y[2:4]=1
        y[4:]=1+eta*np.cos(k*x)*(3*z*z-1)/2
    else:
        y[2],y[3],m0,y[4:]=initial_data(x,z,m0,r0,L)
        if not np.all(np.isfinite(m0)) or np.min(m0)<=0:
            raise ValueError('Invalid initial dust density')
    def eval_state(y,record=False):
        a,c,X,Y=y[:4]
        F=y[4:]
        D=lambda f: np.exp(-a)*dx(f)
        b=D(c)
        db=D(b)
        m=m0*np.exp(-a-2*c)
        r,j,p,o=r0*(W@F)
        theta=X+2*Y
        if record:
            if observer is not None:
                observer(y, D, W, z, r0, eval_state)
            H=theta/3
            s=X-H
            curvature=-4*db-6*b*b
            C=(curvature/2+2*X*Y+Y*Y-m-r-L)/(3*H**2)
            J=(2*(D(Y)+b*(Y-X))-j)/H**2
            q=(m+2*r-2*L+3*s*s)/(6*H**2)
            d=(4*H+(D(j)+2*b*j+1.5*s*(p-r/3))/r)/H
            if min(H.min(),F.min(),r.min(),d.min())<=0: raise ValueError('guard')
            # Independent projected energy, momentum and D1 curvature balances.
            rhs=eval_state(y)
            rt,jt=r0*(W[:2]@rhs[4:])
            energy=rt+D(j)+2*b*j+theta*r+X*p+Y*(r-p)
            momentum=jt+D(p)+b*(3*p-r)+(theta+X)*j
            bt=D(Y)-X*b
            Rt=-4*(D(bt)-X*db)-12*b*bt
            geometric=Rt+2*H*curvature-2*s*db+2*(D(j)+2*b*j)
            return np.stack([H,s/H,p/r-1/3,j/r,-curvature/(6*H**2),q,
                D(D(D(o/r))),C,J,d,F.min(axis=0),(a+2*c)/3,r,energy/r,momentum/r,geometric])
        u=np.empty_like(y)
        u[0],u[1]=X,Y
        u[2]=-theta*X+2*(db+b*b)+m/2+p+L
        u[3]=-theta*Y+db+2*b*b+m/2+(r-p)/2+L
        u[4:]=-z*D(F)-(1-z*z)*(b+z*(Y-X))*(Dz@F)-4*(Y+(X-Y)*z*z)*F
        return u
    out=[]
    dt=duration/steps
    for i in range(steps+1):
        if i%(steps//(samples-1))==0: out.append(eval_state(y,True))
        if i==steps: break
        a=eval_state(y)
        b=eval_state(y+dt*a/2)
        c=eval_state(y+dt*b/2)
        e=eval_state(y+dt*c)
        y+=dt*(a+2*b+2*c+e)/6
    result=np.array(out)
    if not np.isfinite(result).all(): raise ValueError('nonfinite')
    return result
