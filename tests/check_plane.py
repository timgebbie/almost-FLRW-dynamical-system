"""D4 coupled benchmark. Coarse grids are diagnostics, base and reference are gated."""
from pathlib import Path
import sys,json,csv
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from plane import evolve
from bianchi import Model,integrate
from scipy.integrate import solve_ivp

cfg=json.loads((root/'config/d4.json').read_text())
runs=cfg['runs']
T=cfg['duration']
t=np.linspace(0,T,cfg['samples'])
k=cfg['k']
a=cfg['amplitude']
peak=lambda x: float(np.max(np.abs(x)))
rows=[]; history=[]; report=[]
for anchor in cfg['anchors']:
    def run(res,mode=k,amp=a):
        return evolve(anchor,mode,amp,T,len(t),res)
    states={n:run(res) for n,res in runs.items()}
    ref=states['reference']
    for name,y in states.items():
        error=np.abs(y-ref[:,:,::ref.shape[2]//y.shape[2]]).max(axis=(0,2))
        rows.append([anchor,name,*runs[name],peak(y[:,7]),peak(y[:,8]),*error[:7]])
        if name in ('base','reference'):
            assert peak(y[:,13:])<cfg["constraint_limit"]
            assert peak(y[:,7:9])<cfg['constraint_limit']
            assert peak(error[:7])<cfg['refinement_limit']
    base=states['base']
    def diff(n):
        u=states[n]
        return peak(u[:,:7]-base[:,:7,::base.shape[2]//u.shape[2]])
    for coarse,fine in [('space16','space32'),('angle6','angle10'),('time60','time120')]:
        assert diff(fine)<diff(coarse)
    m,r,L=Model(anchor,0,0).densities
    # Independent flat Friedmann quadrature, same proper time
    fl=solve_ivp(lambda _,N:np.sqrt((m*np.exp(-3*N)+r*np.exp(-4*N)+L)/3),
                 [0,T],[0.],t_eval=t,method='DOP853',rtol=1e-13,atol=1e-15).y[0]
    H=np.sqrt((m*np.exp(-3*fl)+r*np.exp(-4*fl)+L)/3)
    null=run(runs['base'],amp=0.)
    flat=max(peak(null[:,0]-H[:,None]),peak(null[:,1:5]))
    # D2 in local expansion time, Killing momenta vs Eulerian brightness
    hom=run(runs['base'],mode=0)
    N=hom[:,11,0]
    setting=dict(angular_nodes=64,method='DOP853',rtol=3e-13,atol=3e-15)
    x,A,*_=integrate(Model(anchor,0,a),N[-1],setting,dict(maximum_abs_beta=2,minimum_H_over_Href=1e-5),2001)
    from scipy.interpolate import CubicSpline
    from bianchi import lagrangian
    beta,ell,S=CubicSpline(x,A)(N).T
    P=np.array([lagrangian(b,a,64)[1]-1/3 for b in beta])
    d2=max(peak(np.exp(ell)-hom[:,0,0]),peak(S-hom[:,1,0]),peak(P-hom[:,2,0]))
    neg=run(runs['base'],amp=-a)
    shift=peak(neg[:,:13]-np.roll(base[:,:13],base.shape[-1]//(2*k),axis=-1))
    assert max(flat,d2,shift)<cfg['control_limit']
    assert peak(ref[0,7:9])<1e-12 and peak(ref[:,1])>1e-10 and peak(ref[:,4])>1e-10
    qfl=(m*np.exp(-3*fl)+2*r*np.exp(-4*fl)-2*L)/(6*H**2)
    for i,ti in enumerate(t):
        for l,z in enumerate(np.arange(ref.shape[-1])*2*np.pi/ref.shape[-1]):
            history.append([anchor,ti,z,*ref[i,:10,l],ref[i,5,l]-qfl[i]])
    report.extend([f'anchor {anchor}: FL {flat:.5g}, D2 {d2:.5g}, signed shift {shift:.5g}',
      f'reference maxima shear/H {peak(ref[:,1]):.8g}, |K| {peak(ref[:,4]):.8g}, |q-q_FL| {peak(ref[:,5]-qfl[:,None]):.8g}',
      f'max Hamiltonian {peak(ref[:,7]):.5g}, momentum {peak(ref[:,8]):.5g}, min d/H {ref[:,9].min():.8g}, min brightness {ref[:,10].min():.8g}',
      f'max balances (energy, momentum, curvature) {peak(ref[:,13]):.6g}, {peak(ref[:,14]):.6g}, {peak(ref[:,15]):.6g}',
      f'base vs reference {peak(base[:,:7]-ref[:,:7,::2]):.5g}, coarse C {peak(states["space16"][:,7]):.5g}'])
def write(file,headers,data):
    with (root/file).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(headers.split());w.writerows(data)
write('diagnostics/D4-resolution.csv','anchor run nx nz steps max_C max_J err_H err_S err_P err_flux err_K err_q err_D3R',rows)
write('outputs/D4-plane.csv','anchor time x H S P flux K q D3R C J d_H delta_q',history)
report=['D4 | 18 resolution runs + 6 controls. Base and reference gates passed.',
        'Coarse grids measure sensitivity. D3 order-three control separate in check_regional.py.']+report
print(*report,sep='\n')
(root/'diagnostics/D4-checks.txt').write_text('\n'.join(report)+'\n')
