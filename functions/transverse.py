"""D1 local angular diagnostics and exact Bianchi I initial-data contract.

No evolution solver for the general constrained Einstein-Liouville PDE.
Spatial components refer to an orthonormal dust-frame rest space.
"""
import numpy as np

ID = np.eye(3)
EPS = np.zeros((3,3,3))
for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
    EPS[i,j,k]=1; EPS[i,k,j]=-1
BASIS = np.array([np.diag([1,-1,0])/np.sqrt(2),
                  np.diag([-1,-1,2])/np.sqrt(6),
                  (np.outer(ID[0],ID[1])+np.outer(ID[1],ID[0]))/np.sqrt(2),
                  (np.outer(ID[0],ID[2])+np.outer(ID[2],ID[0]))/np.sqrt(2),
                  (np.outer(ID[1],ID[2])+np.outer(ID[2],ID[1]))/np.sqrt(2)])

def pstf(x):
    x=np.asarray(x)
    return .5*(x+np.swapaxes(x,-1,-2))-np.trace(x,axis1=-2,axis2=-1)[...,None,None]*ID/3

def sphere(nz,nphi):
    z,w=np.polynomial.legendre.leggauss(nz)
    ph=np.arange(nphi)*2*np.pi/nphi
    zz,pp=np.meshgrid(z,ph,indexing="ij")
    e=np.stack((np.sqrt(1-zz**2)*np.cos(pp),np.sqrt(1-zz**2)*np.sin(pp),zz),axis=-1).reshape(-1,3)
    weights=np.repeat(w/(2*nphi),nphi)
    return e,weights

def moments(e,w,F):
    # No renormalisation: F must already have unit mean.
    wF=w*F
    v=np.einsum("n,na->a",wF,e)
    P=np.einsum("n,na,nb->ab",wF,e,e)-ID/3
    R=np.einsum("n,na,nb,nc->abc",wF,e,e,e)
    R-=(np.einsum("a,bc->abc",v,ID)+np.einsum("b,ac->abc",v,ID)+np.einsum("c,ab->abc",v,ID))/5
    Q4=np.einsum("n,na,nb,nc,nd->abcd",wF,e,e,e,e)
    symIP=(np.einsum("ab,cd->abcd",ID,P)+np.einsum("ac,bd->abcd",ID,P)+np.einsum("ad,bc->abcd",ID,P)
           +np.einsum("bc,ad->abcd",ID,P)+np.einsum("bd,ac->abcd",ID,P)+np.einsum("cd,ab->abcd",ID,P))/6
    symII=(np.einsum("ab,cd->abcd",ID,ID)+np.einsum("ac,bd->abcd",ID,ID)+np.einsum("ad,bc->abcd",ID,ID))/3
    return v,P,R,Q4-(6/7)*symIP-symII/5

def operators(v,P,R,U):
    C=ID/3+P-np.outer(v,v)
    def N(X): return X@v-v*np.sum(P*X)
    def B(g): return np.einsum("abc,c->ab",R,g)+(2/5)*pstf(np.outer(g,v))-P*(v@g)
    def M(X): return (8/15)*X+(10/7)*pstf(P@X)-np.einsum("abcd,cd->ab",U,X)-P*np.sum(P*X)
    return C,N,B,M

def projected_coordinates(x):
    return np.einsum("iab,ab->i",BASIS,x)

def margin_matrices(v,P,R,U):
    C,N,B,M=operators(v,P,R,U)
    Nm=np.column_stack([N(X) for X in BASIS])
    Bm=np.column_stack([projected_coordinates(B(g)) for g in ID])
    Mm=np.column_stack([projected_coordinates(M(X)) for X in BASIS])
    m=np.linalg.eigvalsh(ID/3+P)[0]
    c=np.linalg.eigvalsh(C)[0]
    delta=m-np.linalg.norm(Bm,2)*np.linalg.norm(Nm,2)/c
    Schur=Mm-Bm@np.linalg.solve(C,Nm)
    return m,c,delta,Mm,Schur

def bianchi_initial(densities,s,eta,kappa=1.,Href=1.):
    """Initial flat-spatial axisymmetric data; s is shear eigenvalue / Href.

    Physical densities held at the stamped flat values in units Href, not
    the actual anisotropic H. eta defines F=1+eta P2(e_z); positive for |eta|<1.
    """
    m,r,curv,L=np.asarray(densities,float)
    if curv!=0 or min(m,r,L,kappa,Href)<=0 or abs(eta)>=1:
        raise ValueError("Expected positive flat benchmark, |eta|<1")
    rho_m=3*Href**2*m/kappa
    mu=3*Href**2*r/kappa
    Lambda=3*Href**2*L
    sigma=np.diag([-s/2,-s/2,s])*Href
    S2=np.sum(sigma*sigma)/2
    P=(eta/5)*(np.outer(ID[2],ID[2])-ID/3)
    pi=mu*P
    H=np.sqrt((kappa*(rho_m+mu)+Lambda+S2)/3)
    E=H*sigma-pstf(sigma@sigma)-kappa*pi/2
    dH=-H*H-(2/3)*S2-kappa*(rho_m+2*mu)/6+Lambda/3
    dsigma=-3*H*sigma+kappa*pi
    dmu=-4*H*mu-np.sum(sigma*pi)
    # Even-parity photon pressure responds at an isotropic instant.
    return dict(rho_m=rho_m,mu=mu,Lambda=Lambda,H=H,sigma=sigma,S2=S2,
                P=P,pi=pi,E=E,dH=dH,dsigma=dsigma,dmu=dmu,
                q=-1-dH/H**2)
