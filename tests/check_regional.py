"""Exact streaming obstruction and conditional balance checks. Run from repository root."""
import csv,json
from pathlib import Path
import numpy as np
import sympy as s
from math import factorial
root=Path(__file__).resolve().parents[1]
cfg=json.loads((root/'config/d3.json').read_text())
z=s.Symbol('z')
g=s.gegenbauer(4,s.Rational(7,2),z)/210
w=(1-z*z)**3*g/4
def moment(n):
    return s.integrate(w*z**n,(z,-1,1))
assert [moment(n) for n in range(5)]==[0,0,0,0,s.Rational(64,225225)]
assert s.expand((1-z*z)*s.diff(g,z,2)-8*z*s.diff(g,z)+44*g)==0
# Taylor enclosure at phase one, with |g|<=1 and integral weight <=1/2
assert cfg['phase']==1
n=cfg['series_terms']
centre=sum((-1)**j*moment(2*j)/factorial(2*j) for j in range(n))
radius=s.Rational(1,2*factorial(2*n))
assert centre>radius
# Independent quadrature on the full direction sphere
mu,weights=np.polynomial.legendre.leggauss(cfg['nodes'])
mu=mu[:,None]
phi=np.arange(cfg['azimuths'])*2*np.pi/cfg['azimuths']
x,y=np.sqrt(1-mu**2)*np.cos(phi),np.sqrt(1-mu**2)*np.sin(phi)
T=x**3-3*x*y*y
from scipy.special import lpmv
# P_7^3 = -(1-z²)^(3/2) * 15 C_4^(7/2)
mode=-lpmv(3,7,mu)*np.cos(3*phi)/(15*210)
def avg(a):
    return np.sum(weights[:,None]*a)/(2*cfg['azimuths'])
res=0.
for t in [0,1,3,7,12]:
    perturb=mode*np.exp(-1j*t*mu)
    for component in [1,x,y,mu,x*x,y*y,mu*mu,x*y,x*mu,y*mu]:
        res=max(res,abs(avg(perturb*component)))
assert res<cfg['tolerance']
K=avg(mode*T*np.cos(mu))
assert abs(K-float(centre))<cfg['tolerance']
# Exact conditional identities with independent symbols
H,S,D,J,h,b,e,j,div,grad,tau=s.symbols('H S D J h b e j div grad tau')
# constraint energy, j denotes vector norm in aligned shear eigenframe
assert s.expand(e*(-6*H*e-div)+j*(-4*H*j-grad-S*j)+e*div+j*grad+
                3*H*(e**2+j**2)/2+9*H*e**2/2+5*H*j**2/2+S*j**2)==0
q,k,f=s.symbols('q k f')
assert s.simplify(s.diff(s.exp(-2*q*tau)*k,tau)+s.exp(-2*q*tau)*(2*q*k+f)-s.exp(-2*q*tau)*f)==0
# D2 axial reduction, measured over every retained row
err=0.; count=0
with (root/'outputs/D2-histories.csv').open() as stream:
    for r in csv.DictReader(stream):
        a,p,d,m=map(float,[r['signed_s_H'],r['Pzz'],r['d_H'],r['delta_margin']])
        err=max(err,abs(4+1.5*a*p-d),abs(min(1/3+p,1/3-p/2)-m))
        count+=1
assert count>0 and err<cfg['tolerance']
with (root/'diagnostics/D3-streaming.csv').open('w') as stream:
    out=csv.writer(stream)
    out.writerow(['k','epsilon','conformal_elapsed','R_amplitude','comoving_D3_R','comoving_D3_R_over_epsilon'])
    for k in cfg['k']:
        out.writerow([k,1/k,1/k,K/k,K*k*k,K*k**3])
report=f"""D3 regional checks | v0.8.0
PASS exact initial moments 0,0,0,0,64/225225 and angular polynomial equation
PASS K(1) Taylor centre {float(centre):.14g}, analytic remainder <= {float(radius):.4g}
PASS sphere quadrature K(1) {K:.14g}, maximum stress residual {res:.4g}
PASS conditional energy algebra and curvature integrating factor
PASS D2 redshift and margin identities across {count} rows, max error {err:.4g}
Comoving derivatives require (a H_*)^-3 for physical normalisation.
Scope: FL geometry, inhomogeneous photons, exact azimuthal cancellation. No general stability claim.
"""
print(report)
(root/'diagnostics/D3-checks.txt').write_text(report)
