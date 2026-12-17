import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'functions'))
import numpy as np
from flrw import HISTORIES, LABELS, VERTICES, N_EXP, rhs, exact, hubble_ratio
from scipy.integrate import solve_ivp
from itertools import combinations
cases=dict(HISTORIES)
cases.update({"dust_boundary":np.array([.30,0,.20,.50]),"radiation_lambda":np.array([0,.5,0,.5])})
cases.update({a:v for a,v in zip(LABELS,VERTICES)})
for i,j in combinations(range(4),2):
 cases["edge_"+LABELS[i]+LABELS[j]]=(VERTICES[i]+VERTICES[j])/2
ROOT=Path(__file__).resolve().parents[1]
rows=['method,rtol,atol,max_density_error,max_constraint_drift,max_relative_H_error,max_negative_density,max_relative_H2_error,max_relative_Friedmann_residual']
for method,rtol,atol in [('DOP853',1e-10,1e-12),('DOP853',1e-12,1e-14),('RK45',1e-12,1e-14)]:
 worst=np.zeros(6);wname=['']*6
 for name,x in cases.items():
  for end in [-12,6]:
   t=np.linspace(0,end,361)
   s=solve_ivp(lambda t,z:np.r_[rhs(t,z[:4]),-(N_EXP@z[:4])*z[4]/2],(0,end),np.r_[x,1.],method=method,t_eval=t,rtol=rtol,atol=atol)
   y=s.y[:4].T;ex=exact(t,x)
   # unnormalised density/curvature and H^2 via independent Raychaudhuri, H0=1 scale.
   def physical(t,z):
    u,v,k,L,h2=z
    return [-3*u,-4*v,-2*k,0,-2*h2-u-2*v+2*L]
   p=solve_ivp(physical,(0,end),np.r_[x,1.],method=method,t_eval=t,rtol=rtol,atol=atol)
   if not p.success or not s.success: raise RuntimeError((method,name,end,p.message,s.message))
   den=p.y[4];ref=hubble_ratio(t,x)**2
   vals=[np.max(abs(y-ex)),np.max(abs(y.sum(axis=1)-1)),np.max(abs(s.y[4]/np.sqrt(ref)-1)),max(0,-np.min(y)),np.max(abs(den/ref-1)),np.max(abs(den-p.y[:4].sum(axis=0))/ref)]
   for k,z in enumerate(vals):
    if z>worst[k]:worst[k]=z;wname[k]=f'{name} {end}'
 print(method,rtol,worst,wname)
 rows.append(','.join([method,f'{rtol:.3g}',f'{atol:.3g}',*[f'{v:.10e}' for v in worst]]))
 assert worst[0]<1e-7 and worst[1]<1e-7
(ROOT/'diagnostics'/'P2-pilot.csv').write_text('\n'.join(rows)+'\n')
