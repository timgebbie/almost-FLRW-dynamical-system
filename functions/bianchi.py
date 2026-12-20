"""Exact homogeneous axisymmetric dust + collisionless brightness benchmark.

Independent integrations in local expansion time x=N-N_anchor. Physical
densities are kappa*rho/Href², shear s/Href, Hubble H/Href.  No clipping,
Friedmann projection or multipole truncation; finite expanding branch only.
"""
from dataclasses import dataclass
from functools import lru_cache, cached_property
import numpy as np
from scipy.integrate import solve_ivp
from flrw import HISTORIES, exact, hubble_ratio

@dataclass(frozen=True)
class Model:
    anchor: float
    s0: float
    eta: float
    @cached_property
    def densities(self):
        return 3*exact(self.anchor,HISTORIES["flat"])[[0,1,3]]
    @cached_property
    def href_over_H0(self):
        return float(hubble_ratio(self.anchor,HISTORIES["flat"]))
    @cached_property
    def h0(self):
        return np.sqrt((self.densities.sum()+.75*self.s0**2)/3)

@lru_cache(None)
def grid(n):
    z,w=np.polynomial.legendre.leggauss(n)
    return z*z,w/2

def legendre2(x):
    return (3*x-1)/2

def lagrangian(beta,eta,n):
    """Killing-momentum direction chart. Integrals J0 and moments A,B;
    J0 = <F0 sqrt(D)>; A=<z²>, B=<z⁴> at the current epoch.
    Analytic beta derivative J0'/J0 and P' from D, not a finite difference.
    """
    z0,w=grid(n)
    D=np.exp(beta)*(1-z0)+np.exp(-2*beta)*z0
    z=np.exp(-2*beta)*z0/D
    W=w*(1+eta*legendre2(z0))*np.sqrt(D)
    J=W.sum()
    A=W@z/J;B=W@(z*z)/J
    jd=W@((1-3*z)/2)/J
    pd=W@(-3*z*(1-z))/J+W@(z*(1-3*z)/2)/J-A*jd
    return J,A,B,jd,pd

def eulerian(beta,eta,n):
    """Current-direction chart, direct W^-4 brightness. Independent
    quadrature coordinates. Returns J0, A, B, and minimum analytic lower
    bound of the unnormalised angular brightness (dimensionless).
    """
    z,w=grid(n)
    D=np.exp(-beta)*(1-z)+np.exp(2*beta)*z
    z0=np.exp(2*beta)*z/D
    F=(1+eta*legendre2(z0))/D**2
    W=w*F
    J=W.sum()
    return J,W@z/J,W@(z*z)/J,(1-abs(eta))/max(np.exp(-beta),np.exp(2*beta))**2

def moment_values(A,B):
    P=A-1/3
    U=B-(6/7)*A+3/35
    # M applied to diag(-s/2,-s/2,s), zz component / s.
    M=8/15+(5/7)*P-1.5*U-1.5*P*P
    m=min(A,(1-A)/2)
    return P,U,M,m

def qvalue(h,s,m,r,L):
    return (m+2*r-2*L+3*s*s)/(6*h*h)

def guard(beta,h,guards):
    if not np.isfinite(beta+h) or abs(beta)>guards["maximum_abs_beta"] or h<guards["minimum_H_over_Href"]:
        raise ValueError(f"Outside configured expanding branch: beta={beta}, h={h}")

def integrate(model,end,setting,guards,samples):
    n=setting["angular_nodes"]
    m0,r0,L=model.densities
    eta=model.eta
    common=dict(method=setting["method"],rtol=setting["rtol"],atol=setting["atol"],
                dense_output=True)
    # A: beta, log h, signed s/H. Radiation only from Killing momenta.
    def rhsA(x,y):
        beta,ell,S=y
        h=np.exp(ell);s=h*S
        guard(beta,h,guards)
        J,A,B,_,_=lagrangian(beta,eta,n)
        r=r0*np.exp(-4*x)*J;m=m0*np.exp(-3*x)
        P=A-1/3
        q=qvalue(h,s,m,r,L)
        return [S,-(1+q),(q-2)*S+r*P/(h*h)]
    ya=[0.,np.log(model.h0),model.s0/model.h0]
    a=solve_ivp(rhsA,(0,end),ya,**common)
    # B: beta, e^{3x}h², e^{3x}s, e^{4x}r, e^{3x}Ezz/Href².
    # r and E evolved independently via radiation conservation and Bianchi.
    # angular stress ratio and quadrupole derivative use current-direction chart.
    def rhsB(x,y):
        beta,V,Y,R,Z=y
        fac=np.exp(-3*x)
        if V<=0 or R<=0: raise ValueError("H² or radiation not positive")
        h=np.sqrt(V*fac);s=Y*fac;r=R*np.exp(-4*x);E=Z*fac;m=m0*fac
        guard(beta,h,guards)
        J,A,B,_=eulerian(beta,eta,n)
        P,U,M,margin=moment_values(A,B)
        S=s/h;pi=r*P
        rp=-4*r-1.5*S*pi
        pip=rp*P-r*M*S
        Eprime_scaled=np.exp(3*x)*(-.5*(m+4*r/3)*S-.5*pip-.5*pi+1.5*S*E-.25*S*pi)
        return [S,V+np.exp(3*x)*(-s*s-(m+2*r)/3+2*L/3),np.exp(3*x)*pi/h,-1.5*S*R*P,Eprime_scaled]
    E0=model.h0*model.s0-.5*model.s0**2-.5*r0*(2*eta/15)
    b=solve_ivp(rhsB,(0,end),[0.,model.h0**2,model.s0,r0,E0],**common)
    if not (a.success and b.success):
        raise RuntimeError((a.message,b.message))
    x=np.linspace(0,end,samples)
    Aout=a.sol(x).T;Bout=b.sol(x).T
    if not np.all(np.isfinite(Aout)) or not np.all(np.isfinite(Bout)):
        raise ValueError("Nonfinite")
    return x,Aout,Bout,a.nfev,b.nfev

def metrics(model,x,ya,yb,n,guards):
    """Diagnostic sample; physical variables in Href units. No projection."""
    beta,ell,S=ya
    h=np.exp(ell);s=S*h
    m0,r0,L=model.densities;m=m0*np.exp(-3*x)
    J,A,B,jd,pd=lagrangian(beta,model.eta,n)
    Jc,Ac,Bc,lower=eulerian(beta,model.eta,n)
    Jref,Aref,Bref,_,_=lagrangian(beta,model.eta,256)
    P,U,M,margin=moment_values(A,B)
    r=r0*np.exp(-4*x)*J;pi=r*P
    E=h*s-.5*s*s-.5*pi
    q=qvalue(h,s,m,r,L)
    betaB,V,Y,R,Z=yb
    f=np.exp(-3*x)
    if V<=0 or R<=0:raise ValueError("negative physical state")
    hB=np.sqrt(V*f);sB=Y*f;rB=R*np.exp(-4*x);EB=Z*f
    _,AB,BB,_=eulerian(betaB,model.eta,n)
    PB,UB,MB,_=moment_values(AB,BB)
    piB=rB*PB
    qB=qvalue(hB,sB,m,rB,L)
    guard(beta,h,guards);guard(betaB,hB,guards)
    CA=(3*h*h-m-r-L-.75*s*s)/(3*h*h)
    CB=(3*hB*hB-m-rB-L-.75*sB*sB)/(3*hB*hB)
    EBgauss=hB*sB-.5*sB*sB-.5*piB
    FL=exact(model.anchor+x,HISTORIES["flat"])
    hFL=hubble_ratio(model.anchor+x,HISTORIES["flat"])/model.href_over_H0
    qFL=.5*FL[0]+FL[1]-FL[3]
    # Axisymmetric even parity: C=Q, B=N=0, Schur=M.
    # Eigenvalues on the five orthonormal PSTF directions.
    # M eigenvalue in axial mode = M. In transverse and mixed modes use
    # weak bilinear identity with azimuthal integral analytic.
    M2=1-A-(1-2*A+B)/4 # X=(xx-yy)/sqrt2: <|Xe|²>=(1-A)/2
    M1=(1+A)/2-(A-B) # X=(xz+zx)/sqrt2, <z_test²>=A-B
    smin=min(M,M1,M2)
    if not (lower>0 and r>0 and margin>0 and smin+1e-12>=margin and 4+1.5*S*P>0):
        raise AssertionError("Positivity, redshift or margin failed")
    errors={
        "quadrature_moment_abs":max(abs(J/Jref-1),abs(A-Aref),abs(B-Bref)),
        "moment_chart_abs":max(abs(J/Jc-1),abs(A-Ac),abs(B-Bc)),
        "kinetic_derivative_abs":max(abs(jd+1.5*P),abs(pd+M)),
        "H2_relative":abs(hB*hB/(h*h)-1),
        "radiation_relative":abs(rB/r-1),
        "constraint_relative":max(abs(CA),abs(CB)),
        "shear_abs":abs(sB/hB-S),"beta_abs":abs(betaB-beta),
        "q_abs":abs(qB-q),
        "Weyl_abs_normalised":max(abs(EB/(hB*hB)-E/(h*h)),abs(EB-EBgauss)/(hB*hB)),
        "moment_abs":max(abs(PB-P),abs(UB-U)),
        "flat_control":max(abs(h/hFL-1),abs(hB/hFL-1),abs(q-qFL),abs(qB-qFL),abs(S),abs(sB/hB),abs(P),abs(PB),abs(E/h**2),abs(EB/hB**2)) if model.s0==0 and model.eta==0 else 0.
    }
    row={"N":model.anchor+x,"x":x,"beta":beta,"H_Href":h,"signed_s_H":S,"q":q,"q_FL":qFL,"Pzz":P,"Uzzzz":U,
         "Ezz_H2":E/(h*h),"Omega_m":m/(3*h*h),"Omega_r":r/(3*h*h),"Omega_Lambda":L/(3*h*h),"Omega_sigma":S*S/4,
         "d_H":4+1.5*S*P,"m_margin":margin,"c0_margin":margin,"delta_margin":margin,"smin_M":smin,
         "constraint_A":CA,"constraint_B":CB,"raw_E_B_H2":EB/(hB*hB),"B_signed_s_H":sB/hB,"B_q":qB,
         "mu_Href2_kappa":r,"mu_B_Href2_kappa":rB,"F_lower_bound":lower}
    return row,errors
