"""D1 consistency checks; no claim of nonlinear PDE or Bianchi time evolution."""
from pathlib import Path
import sys,json,csv
import numpy as np
import sympy as S
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"functions"))
from flrw import HISTORIES
from transverse import *
cfg=json.loads((ROOT/"config/d1.json").read_text())
gate=cfg["absolute_residual_gate"]
out=ROOT/"diagnostics"
rng=np.random.default_rng(cfg["angular_seed"])
errors={}
def check(name,x):
    val=float(np.max(np.abs(x)))
    errors[name]=max(errors.get(name,0.),val)
    assert np.isfinite(val) and val<gate,(name,val)
def write(name,rows):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def polynomials(e,scale):
    # Independent zero-mean zonal polynomials in four random directions.
    v=np.zeros(len(e));grad=np.zeros_like(e);bound=0.
    for j in range(1,5):
        u=rng.normal(size=3);u/=np.linalg.norm(u)
        c=rng.uniform(-scale,scale)
        z=e@u; avg=1/(j+1) if j%2==0 else 0.
        v+=c*(z**j-avg);grad+=c*j*z[:,None]**(j-1)*u
        bound+=abs(c)*(1+avg)
    return v,grad,bound

e,w=sphere(cfg["gauss_legendre_nodes"],cfg["azimuth_nodes"])
ee=np.einsum("na,nb->nab",e,e)
e2=ee-ID/3
rows=[]
for case in range(cfg["angular_cases"]):
    a,grad,bd=polynomials(e,cfg["angular_polynomial_scale"])
    F=1+a; assert bd<1 and F.min()>0
    D=np.array([polynomials(e,cfg["gradient_polynomial_scale"])[0] for _ in range(3)]).T
    check("normalisation",w@F-1);check("gradient mean",w@D)
    v,P,R,U=moments(e,w,F)
    check("P trace",np.trace(P));check("R trace",np.einsum("aac->c",R));check("U trace",np.einsum("aacd->cd",U))
    C,N,B,M=operators(v,P,R,U)
    g=rng.normal(size=3)*cfg["jet_scale"]
    X=pstf(rng.normal(size=(3,3)))*cfg["jet_scale"]
    omega=rng.normal(size=3)*cfg["jet_scale"];K=np.einsum("abc,c->ab",EPS,omega)
    z=np.einsum("na,ab,nb->n",e,X,e)
    Xe=e@X.T
    adv=np.einsum("na,na->n",Xe-z[:,None]*e+e@K.T,grad)
    H=0.9
    streaming=np.einsum("na,na->n",e,D)
    Idot=-streaming-F*(e@g)-4*(H+z)*F+adv
    logmu=w@Idot
    Dv=np.einsum("n,ni,nj->ij",w,D,e)
    DP=np.einsum("n,ni,nab->iab",w,D,e2)
    DR=np.einsum("n,ni,na,nb,nc->iabc",w,D,e,e,e)
    # PSTF third-rank projection for each spatial derivative.
    DR-=(np.einsum("ia,bc->iabc",Dv,ID)+np.einsum("ib,ac->iabc",Dv,ID)+np.einsum("ic,ab->iabc",Dv,ID))/5
    divv=np.trace(Dv)
    divP=np.einsum("iai->a",DP)
    divR=np.einsum("iabi->ab",DR)
    log_pred=-4*H-divv-v@g-np.sum(P*X)
    Fdot=Idot-logmu*F
    vdot=np.einsum("n,n,na->a",w,Fdot,e)
    Pdot=np.einsum("n,n,nab->ab",w,Fdot,e2)
    vd=-divP+v*divv-C@g-N(X)-K@v
    Pd=-divR-(2/5)*pstf(Dv)+P*divv-B(g)-M(X)-2*pstf(K@P)
    check("monopole",logmu-log_pred);check("normalised monopole",w@Fdot)
    check("dipole",vdot-vd);check("quadrupole",Pdot-Pd)
    check("photon momentum",vdot+v*logmu+4*H*v+g/3+divP+P@g+X@v-np.cross(omega,v))
    m,c,delta,Mm,Schur=margin_matrices(v,P,R,U)
    assert min(m,c,delta)>0
    smin=np.linalg.svd(Mm,compute_uv=False)[-1]
    schurmin=np.linalg.svd(Schur,compute_uv=False)[-1]
    assert smin+gate>=m and schurmin+gate>=delta
    check("M symmetry",Mm-Mm.T)
    Sx=BASIS[case%5]
    Se=e@Sx.T
    weak=2*np.einsum("n,n,na,na->",w,F,Se,Xe)-np.einsum("n,n,n,n->",w,F,np.einsum("na,ab,nb->n",e,Sx,e),z)-np.sum(P*Sx)*np.sum(P*X)
    check("weak shear bilinear",np.sum(Sx*M(X))-weak)
    rows.append(dict(case=case,brightness_lower_bound=1-bd,minimum_sampled_F=F.min(),m=m,c0=c,delta=delta,smin_M=smin,smin_Schur=schurmin,
        monopole_error=abs(logmu-log_pred),dipole_error=np.max(abs(vdot-vd)),quadrupole_error=np.max(abs(Pdot-Pd))))
write("D1-angular.csv",rows)
# Shear kernel independent polynomial projection on the axis. Exact rational.
z=S.symbols("z")
beta=lambda l:S.factorial(l)/S.factorial2(2*l-1) if l else S.Integer(1)
nr=0
for l in range(2,cfg["maximum_shear_rank_checked"]+1):
    for j in [l-2,l,l+2]:
        f=beta(j)*S.legendre(j,z)
        weak=4*(z*z-S.Rational(1,3))*f-z*(1-z*z)*S.diff(f,z)
        got=S.integrate(S.expand(S.legendre(l,z)*weak),(z,-1,1))*(2*l+1)/2
        if j==l-2: want=beta(l)*(l+2)
        elif j==l: want=beta(l)*S.Rational(5*l,2*l+3)*(S.Rational(l,2*l-1)-S.Rational(1,3))
        else: want=-beta(l+2)*S.Rational((l-1)*(l+1)*(l+2),(2*l+3)*(2*l+5))
        assert S.simplify(got-want)==0,(l,j,got,want)
        nr+=1
# Symbolic Weyl sign component (Gebbie (2026a), Nonlinear almost-Ehlers–Geren–Sachs limits, App. C), not a rederivation of all Bianchi terms.
om=S.Matrix(S.symbols("w0:3"));qv=S.Matrix(S.symbols("q0:3"));kap=S.symbols("kappa")
K=S.Matrix(3,3,lambda a,b:sum(int(EPS[a,b,c])*om[c] for c in range(3)))
assert K.T*qv==om.cross(qv)
assert S.simplify(kap*K.T*qv+kap*om.cross(qv)/2-3*kap*om.cross(qv)/2)==S.zeros(3,1)
# FL exact restriction and tangential variables with all curvature signs.
x=S.symbols("m r k L");n=[3,4,2,0]
qfl=-1+sum(i*j for i,j in zip(n,x))/2
assert S.expand(qfl-(x[0]/2+x[1]-x[3]))==sum(x)-1
Q=x[0]/2+x[1]-x[3]
for i in range(4):
    assert S.expand((2*(1+Q)-n[i])*x[i]-(2*qfl+2-n[i])*x[i])==S.expand(2*(1-sum(x))*x[i])
# Irrotational scalar Gauss evolution, with arbitrary pressure and flux.
# Independent trace contractions T=sigma:sigma, A=sigma:(sigma^2)_PSTF,
# B=sigma:E, P=sigma:pi, Q=div q.
h,rho,pr,L,kappa,T,A,B,P,Q=S.symbols("h rho pr L kappa T A B P Q")
R3=2*kappa*rho+2*L-6*h*h+T
dh=-h*h-T/3-kappa*(rho+3*pr)/6+L/3
dr=-3*h*(rho+pr)-Q-P
dT=2*(-2*h*T-A-B+kappa*P/2)
dR=2*kappa*dr-12*h*dh+dT
sigmaR=B+kappa*P/2-h*T+A
assert S.simplify(dR+2*h*R3+2*sigmaR+2*kappa*Q)==0
K3=-R3/(6*h*h)
dK=-dR/(6*h*h)+R3*dh/(3*h**3)
qgeo=-1-dh/h**2
assert S.simplify(dK-2*qgeo*h*K3-(sigmaR+kappa*Q)/(3*h*h))==0
# Consistent homogeneous axisymmetric data with independent Hamiltonian and electric Weyl identity.
H,s,m,r,L,k,p,dp=S.symbols("H s m r L k p dp")
E=H*s-s*s/2-k*p/2
dH=-H*H-s*s/2-k*(m+2*r)/6+L/3
ds=-3*H*s+k*p
dm=-3*H*m; dr=-4*H*r-3*s*p/2
C=3*H*H-k*(m+r)-L-3*s*s/4
dC=sum(S.diff(C,u)*v for u,v in zip([H,s,m,r],[dH,ds,dm,dr]))
assert S.simplify(dC+2*H*C)==0
dE=H*ds+s*dH-s*ds-k*dp/2
weyl=dE+3*H*E+k*(m+4*r/3)*s/2+k*dp/2+k*H*p/2-3*s*E/2+k*s*p/4
assert S.simplify(weyl+s*C/3)==0
rows=[]
for s0 in cfg["initial_shear_over_reference_H"]:
    for eta in cfg["initial_quadrupole_legendre_amplitude"]:
        d=bianchi_initial(HISTORIES["flat"],s0,eta,cfg["kappa"],cfg["reference_H"])
        H=d["H"];rho=d["rho_m"];mu=d["mu"];L=d["Lambda"];X=d["sigma"];pi=d["pi"];E=d["E"];k=cfg["kappa"]
        check("Bianchi Hamiltonian",3*H*H-k*(rho+mu)-L-d["S2"])
        check("Bianchi spatial tracefree Gauss",E+k*pi/2-H*X+pstf(X@X))
        check("Bianchi shear law",d["dsigma"]+2*H*X+pstf(X@X)+E-k*pi/2)
        v,P,R,U=moments(e,w,1+eta*(3*e[:,2]**2-1)/2)
        check("Bianchi angular pressure",d["P"]-P); check("Bianchi odd dipole",v);check("Bianchi odd octopole",R)
        C_,N,B,M=operators(v,P,R,U)
        if eta==0:check("isotropic angular shear generation",M(X)-8*X/15)
        q0=.5*k*rho/(3*H*H)+k*mu/(3*H*H)+2*d["S2"]/(3*H*H)-L/(3*H*H)
        check("Bianchi q identity",d["q"]-q0)
        if s0==0 and eta==0:
            check("FL flat H recovery",H-cfg["reference_H"])
            check("FL flat q recovery",d["q"]-(.5*HISTORIES["flat"][0]+HISTORIES["flat"][1]-HISTORIES["flat"][3]))
            check("FL shear and Weyl recovery",np.r_[d["dsigma"].flatten(),E.flatten()])
        rows.append(dict(s_over_Href=s0,eta=eta,H_over_Href=H/cfg["reference_H"],q=d["q"],Omega_sigma=d["S2"]/(3*H*H),Pzz=P[2,2],Ezz_over_Href2=E[2,2]/cfg["reference_H"]**2,
          sigma_dot_zz_over_Href2=d["dsigma"][2,2]/cfg["reference_H"]**2,Pdot_zz_over_Href=-M(X)[2,2]/cfg["reference_H"],d_over_H= -d["dmu"]/(mu*H)))
write("D1-initial-states.csv",rows)
lines=["AlmostFLRW-DS — D1 local and initial-data consistency checks",
       f"PASS: {cfg['angular_cases']} positive manufactured angular jets; direct primitive brightness vs monopole, dipole, quadrupole and momentum laws.",
       f"PASS: {nr} exact rational zonal shear coefficient checks, output ranks 2–{cfg['maximum_shear_rank_checked']}.",
       "PASS: signed rotation/flux component of Gebbie (2026a), Nonlinear almost-Ehlers–Geren–Sachs limits, Appendix C, FL density restriction, sourced irrotational curvature identity, symbolic Bianchi I Hamiltonian propagation and electric Weyl residual.",
       f"PASS: {len(rows)} homogeneous axisymmetric Bianchi I initial states, including exact flat FL control.",
       "Manufactured jets are pointwise identities, NOT evolved Einstein-Liouville solutions. No general constraint propagation or transverse stability proved.",
       "Maximum absolute numerical residuals:"]
lines += [f"{name}: {v:.8e}" for name,v in sorted(errors.items())]
(out/"D1-checks.txt").write_text("\n".join(lines)+"\n")
print("\n".join(lines))
