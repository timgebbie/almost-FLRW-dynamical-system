from pathlib import Path
import csv,itertools,json,sys
import numpy as np
import sympy as s
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from vector import initial,vector
cfg=json.loads((root/'config/d6.json').read_text())
H,D,m,r,v,j,p,h,b,L=s.symbols('H D m r v j p h b L')
K=s.Matrix([[-1,b,0],[b,-1,0],[0,0,-1]])
assert s.expand(K.trace()**2-(K*K).trace()-2*((3-r-L-b*b)+r+L))==0
C=D*h+m*v+j
assert s.expand(-H*D*h+D*(-3*H*h+p)-4*H*m*v-4*H*j-D*p+4*H*C)==0
B=D*h/2
assert s.expand(-H*B+D*(-3*H*h+p)/2+3*H*B+D*(H*h-p)/2)==0
# Ordered word inventory. One D stands for a free spatial index.
words=[]
status={'v':['','DDD'],'P':['','DDD'],'R':['','DDD','DT','TD'],'U':['','DD']}
for name in status:
    for order in range(3 if name=='U' else 4):
        for letters in itertools.product('DT',repeat=order):
            word=''.join(letters)
            words.append([name,word or 'value',3**word.count('D'),
              'selected axial diagnostic' if word in status[name] else 'not inventoried numerically'])
assert len(words)==52
rows=[];history=[];jets=[];peak=lambda v:np.max(np.abs(v))
for anchor,k in itertools.product(cfg['anchors'],cfg['modes']):
    for V in cfg['tilts']:
        data=initial(anchor,k,V,cfg['initial_points'])
        assert max(data[2:4])<cfg['initial_gate']
        results=[vector(anchor,k,V,n,cfg) for n in cfg['nodes']]
        N,F,res=results[-1]
        _,G,_=vector(anchor,k,V,cfg['nodes'][-1],cfg,True)
        err=[peak(F-G)/abs(V)]+[peak(F-u[1])/abs(V) for u in results[:-1]]
        assert max(*err,*(max(u[2]) for u in results))<cfg['linear_gate']
        H,h,v,j,p,w,shear,B,E,Q=F
        assert peak(H.imag)<1e-14 and peak(j.imag)<1e-12
        gain=abs(w/w[0])/H.real
        assert np.all(np.diff(gain)<0)
        rows.append([anchor,k,V,*data[:4],*res,*err,gain[-1],peak(B/H**2),peak(p),data[4]])
        if V==max(cfg['tilts']):
            u,z=[vector(anchor,k,V,n,cfg,words=words) for n in cfg['nodes'][-2:]]
            assert peak(u-z)<1e-8
            assert abs(peak(z[words.index(['v','DDD',27,'selected axial diagnostic'])][0])-4*k**3*V/3)<1e-11
            for row,X,Y in zip(words,u,z):
                jets.append([anchor,k,*row[:2],peak(Y),peak(X-Y)])
            for i,t in enumerate(N):
                history.append([anchor,k,t,H.real[i],w.imag[i],gain[i],shear.imag[i]/H.real[i],
                    B.real[i]/H.real[i]**2,E.imag[i]/H.real[i]**2,p.imag[i],j.real[i],Q.real[i]])
def write(path,keys,values):
    with (root/path).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(keys.split());w.writerows(values)
write('diagnostics/D6-ordered.csv','anchor k moment word peak error32_64',jets)
write('diagnostics/D6-words.csv','moment outer_to_inner derivative_components D5_coverage',words)
write('diagnostics/D6-cases.csv','anchor k V min_rho max_v Ham Mom normal dust divB divE magnetic omega formulations nodes16 nodes32 final_gain peak_B peak_pi initial_exact_omega',rows)
write('outputs/D6-history.csv','anchor k N H omega_im gain shear_im_H B_re_H2 E_im_H2 pi_im J_re Q_re',history)
A=np.array(rows)
log=['D6 tilted initial data and linear vector evolution','PASS symbolic Hamiltonian, momentum propagation and magnetic propagation',
 f'{len(rows)} inputs, {4*len(rows)+2*len(jets)//len(words)} integrations. Linear residuals per unit tilt.',
 f'peak initial physical vorticity {A[:,-1].max():.8g}',
 f'initial max Ham, momentum {A[:,5].max():.5g}, {A[:,6].max():.5g}',
 f'64-node maximum constraint/identity {A[:,7:13].max():.5g}',
 f'maximum two formulations {A[:,13].max():.5g}, 16/64 {A[:,14].max():.5g}, 32/64 {A[:,15].max():.5g}',
 '52 ordered moment words classified. Full rotating regional bounds remain open.']
for anchor in cfg['anchors']:
    a=A[A[:,0]==anchor]
    log.append(f'anchor {anchor} final normalised gain {a[:,16].max():.8g}, peak |B|/H² {a[:,17].max():.8g}, peak stress {a[:,18].max():.8g}')
log.append(f'{len(jets)} derivative records at positive V=0.01. Max grid discrepancy {max(t[-1] for t in jets):.5g}')
print(*log,sep='\n')
(root/'diagnostics/D6-checks.txt').write_text('\n'.join(log)+'\n')
