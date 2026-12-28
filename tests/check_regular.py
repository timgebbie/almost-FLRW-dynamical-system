"""D5 longitudinal diagnostics and passive vorticity transport in D4."""
import sys,csv,json
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from plane import evolve
cfg=json.loads((root/'config/d5.json').read_text())
times=np.linspace(0,cfg['duration'],cfg['samples'])
peak=lambda x:float(np.max(np.abs(x)))
rows=[]; history=[]
def run(anchor,k,eta,res):
    saved=[]
    def obs(y,D,W,z,r0,rhs):
        a,c,X,Y=y[:4]; F=y[4:]
        r,j,p,o=W@F
        v=j/r; A=p/r; R=o/r; t=R+.6*v
        # Singular values on the axial and two transverse representations
        m=np.minimum(A,(1-A)/2)
        c0=np.minimum(A-v*v,(1-A)/2)
        B=np.maximum(np.sqrt(1.5)*abs(t-A*v),abs(v-t)/np.sqrt(2))
        N=abs(v)*np.maximum(np.sqrt(1.5)*(1-A),1/np.sqrt(2))
        delta=m-B*N/c0
        U=(W[0]*z[:,0]**4)@F/r-6*A/7+3/35
        rt,jt,pt,ot=W@rhs(y)[4:]
        T=(ot-R*rt)/r
        L=D(R)
        # T(D R)=D(T R)-X D R in the Fermi frame
        saved.append(np.stack([D(D(L)),D(D(D(A))),D(D(D(v))),D(D(U)),D(T),D(T)-X*L,
                  delta,np.exp(-2*c),np.exp(-a-c),X,Y,A-1/3,R,np.exp(a+2*c)]))
    u=evolve(anchor,k,eta,cfg['duration'],len(times),res,obs)
    f=np.stack(saved)
    H=u[:,0]; S=u[:,1]; q=u[:,5]
    assert peak(f[:,0]-u[:,6])<1e-10
    assert peak(u[:,7:9])<cfg['constraint'] and f[:,6].min()>0
    assert abs(peak(f[0,1])-2*eta*k**3/15)<1e-8
    rates=np.stack([-2*f[:,10],-f[:,9]-f[:,10]],axis=1)
    gains=f[:,7:9]
    check=peak(np.exp(simpson(rates,x=times,axis=0))-gains[-1])
    assert check<1e-7
    assert peak(rates/H[:,None]+2-np.stack([S,-S/2],axis=1))<1e-12
    norms=rates/H[:,None]+1+q[:,None]
    assert rates.max()<0 and norms.max()<0
    return u,f,[*[peak(f[:,i]) for i in range(6)],f[:,6].min(),u[:,9].min(),f[:,13].min(),
                peak(u[:,7:9]),rates.max(),norms.max(),gains[-1].max(),
                (gains[-1]/H[-1]).max(),check,peak(S),peak(u[:,4])]
for anchor in cfg['anchors']:
    for k in cfg['k']:
        for label,eta in [('fixed',v) for v in cfg['eta']]+[('scaled',cfg['scaled']/k**3)]:
            lo,lf,_=run(anchor,k,eta,cfg['grids'][0])
            u,f,r=run(anchor,k,eta,cfg['grids'][1])
            diff=max(peak(lf-f[:,:,::2]),peak(lo[:,:10]-u[:,:10,::2]))
            assert diff<cfg['difference'],(anchor,k,eta,diff)
            rows.append([anchor,k,label,eta,diff,*r])
            for i,time in enumerate(times):
                history.append([anchor,k,label,eta,time,f[i,11,0],u[i,1,0],u[i,4,0],peak(f[i,0]),f[i,6].min(),
                                f[i,7,0],f[i,8,0],u[i,0,0]])
def write(path,header,records):
    with (root/path).open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(header.split());w.writerows(records)
write('diagnostics/D5-cases.csv','anchor k family eta grid_diff D3R D3P D3v D2U DdotR dotDR delta_min d_H_min volume_min constraint max_rate max_norm_rate final_gain final_norm_gain integral_error S K',rows)
write('outputs/D5-history.csv','anchor k family eta time P S K D3R delta gain_parallel gain_perp H',history)
log=['D5 paired runs including k=1 family overlap. Each grid checked. Rates in Href and normalised rates per e-fold.']
for anchor in cfg['anchors']:
    rr=[r for r in rows if r[0]==anchor]
    for i in [4,11,12,13,14,15,16,17,18,19]:
        val=(min if i in [11,12,13] else max)(r[i] for r in rr)
        log.append(f'{anchor} {("grid_diff D3R D3P D3v D2U DdotR dotDR delta_min d_H_min volume_min constraint max_rate max_norm_rate final_gain final_norm_gain integral_error".split())[i-4]} {val:.8g}')
log.append('PASS sampled longitudinal components and passive transport only. No rotating solution.')
print(*log,sep='\n')
(root/'diagnostics/D5-checks.txt').write_text('\n'.join(log)+'\n')
