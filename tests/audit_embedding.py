"""Optional representation check only. No evolution."""
from pathlib import Path
import json,sys
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'functions'))
from stretch import fields,histories,split,response
from bianchi import Model
c,d=[json.loads((root/f'config/d{i}.json').read_text()) for i in [7,6]]
n=c['points']
x,z=np.meshgrid(np.arange(n)*2*np.pi/n,np.arange(n)*2*np.pi/n,indexing='ij')
k,l=c['modes']
A,B=np.sin(k*x),np.sin(l*z)
W,U,T=fields(c,A,B)
peak=lambda a:float(np.max(abs(a)))
for anchor in c["anchors"]:
    m,r,L=Model(anchor,0,0).densities
    V=c['tilt']
    # Optional D6 embedding. K=-I+C, with C trace-free.
    C=m*V*(U/k+T/l)
    e=m-(C*C).sum((-2,-1))/2
    J=m*V*(np.cos(k*x)[...,None]*[0,1,0]+np.cos(l*z)[...,None]*np.array([1,1,0])/np.sqrt(2))
    assert np.min(e-np.linalg.norm(J,axis=-1))>0
    def diff(f,i):
        freq=np.fft.fftfreq(n,1/n).reshape((n,1,1) if i==0 else (1,n,1))
        return np.fft.ifft(1j*freq*np.fft.fft(f,axis=i),axis=i).real
    K=C-np.eye(3)
    ham=peak(np.trace(K,axis1=-2,axis2=-1)**2-(K*K).sum((-2,-1))-2*(e+r+L))
    mom=peak(diff(K[...,0,:],0)+diff(K[...,2,:],1)-J)
    assert max(ham,mom)<1e-12
    print(anchor,ham,mom)
