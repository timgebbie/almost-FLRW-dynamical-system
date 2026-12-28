"""Tilted Cauchy data and first variation in synchronous vector gauge."""
import numpy as np
from scipy.integrate import solve_ivp
from bianchi import Model

def initial(anchor,k,V,n):
    m,r,L=Model(anchor,0,0).densities
    x=2*np.pi*np.arange(n)/n
    b=m*V*np.sin(k*x)/k
    j=m*V*np.cos(k*x)
    energy=m-b*b
    v=j/energy
    if m-(m*V/k)**2<=m*abs(V): raise ValueError("No uniform tilt margin")
    rho=energy*(1-v*v)
    K=-np.tile(np.eye(3),(n,1,1))
    K[:,0,1]=K[:,1,0]=b
    Hres=np.trace(K,axis1=1,axis2=2)**2-(K*K).sum((1,2))-2*(L+r+rho/(1-v*v))
    derivative=np.fft.ifft(1j*np.fft.fftfreq(n,1/n)[:,None]*np.fft.fft(K[:,0,:],axis=0),axis=0).real
    derivative[:,1]-=rho*v/(1-v*v)
    # Pull back du to the slice. Geodesic dust gives i_u du = 0.
    gamma=1/np.sqrt(1-v*v)
    derivative_x=lambda f: np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(f)).real
    omega=-derivative_x(gamma*v)/(2*gamma)
    vx=(-k*k*b*energy+2*b*j*j)/energy**2
    assert np.max(abs(omega+gamma**2*vx/2))<1e-12
    assert np.max(abs(omega))>0
    return rho.min(),abs(v).max(),abs(Hres).max(),abs(derivative).max(),abs(omega).max()

def vector(anchor,k,V,n,cfg,constrained=False,words=None):
    m0,r0,L=Model(anchor,0,0).densities
    mu,w=np.polynomial.legendre.leggauss(n)
    W=w*(1-mu**2)/4
    def fields(N,y):
        a=np.exp(N);m=m0/a**3;r=r0/a**4
        H=np.sqrt((m+r+L)/3)
        D=1j*k/a
        v=V/a
        J=r*(W@y[1:]);p=r*((W*mu)@y[1:])
        h=-(m*v+J)/D if constrained else y[0]
        return H,D,m,r,v,J,p,h
    def rhs(N,y):
        H,D,m,r,v,J,p,h=fields(N,y)
        return np.r_[0j if constrained else -3*H*h+p,-D*mu*y[1:]-8*mu*h]/H
    N=np.linspace(0,cfg['end_N'],cfg['samples'])
    y0=np.zeros(n+1,complex)
    if not constrained:y0[0]=1j*m0*V/k
    sol=solve_ivp(rhs,[0,N[-1]],y0,t_eval=N,method='DOP853',rtol=cfg['rtol'],atol=cfg['atol'])
    if not sol.success:raise RuntimeError(sol.message)
    H,D,m,r,v,J,p,h=fields(N,sol.y)
    omega=-D*v/2
    shear=h+D*v/2
    B=D*shear/2+D*omega/2
    E=H*h-p/2
    Q=J-4*r*v/3
    Wtot=m+4*r/3
    residuals=np.array([D*h+m*v+J,D*shear+D*omega+Wtot*v+Q,
                       D*B+D*Q/2-Wtot*omega,D*E+D*p/2+H*Wtot*v+H*Q,
                       B-D*h/2,omega-omega[0]*np.exp(-2*N)])
    if words is not None:
        return ordered(H,D,m,r,v,h,sol.y[1:],mu,W,words)
    return N,np.stack([H,h,v,J,p,omega,shear,B,E,Q]),np.max(abs(residuals),axis=1)/abs(V)

def ordered(H,D,m,r,v,h,f,mu,W,words):
    """Ordinary proper-time derivatives of the Fourier coefficients, order 0..3."""
    from math import comb
    def product(x,y,n):
        return sum(comb(n,i)*x[i]*y[n-i] for i in range(n+1))
    Hs=[H,-m/2-2*r/3,H*(1.5*m+8*r/3)]
    ds=[D];vs=[v];rs=[r];hs=[h];fs=[f];ps=[r*((W*mu)@f)]
    for i in range(3):
        ds.append(-product(Hs,ds,i))
        vs.append(-product(Hs,vs,i))
        rs.append(-4*product(Hs,rs,i))
        hs.append(-3*product(Hs,hs,i)+ps[i])
        fs.append(-mu[:,None]*(product(ds,fs,i)+8*hs[i]))
        ps.append(product(rs,[(W*mu)@x for x in fs],i+1))
    out=[]
    for name,poly in zip(['v','P','R','U'],[1,mu,mu**2-.2,mu**3-3*mu/7]):
        jets=[(W*poly)@(x-4*u) for x,u in zip(fs,vs)]
        def apply(word):
            z=jets
            for ch in reversed(word):
                z=z[1:] if ch=='T' else [product(ds,z,i) for i in range(len(z)-1)]
            return z[0]
        assert np.max(abs(apply('TD')-apply('DT')+H*apply('D')))<1e-10
        for moment,word,*_ in words:
            if moment==name:out.append(apply('' if word=='value' else word))
    return np.stack(out)
