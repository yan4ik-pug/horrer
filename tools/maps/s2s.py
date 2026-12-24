"""where do lines from start to start pass: python3 s2s.py map0"""
import sys,pickle,importlib,numpy as np
from rt import RT
name=sys.argv[1];m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));K=D['K'];F=D['F'][K[D['F'][:,0]]<1.5];R=RT(D['V'],F);h=m.head(M,N);H,ok=N['H'],N['ok'];C=np.argwhere(ok);P=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]],N['z0']+(C[:,1]+.5)*N['st']],1);r=np.random.default_rng(1)
def zone(b): x0,z0,x1,z1=b;return P[(P[:,0]>x0)&(P[:,0]<x1)&(P[:,2]>z0)&(P[:,2]<z1)&(P[:,1]<3)]
T,CT=zone(h['bz']['T']),zone(h['bz']['CT']);n=1500000;a=T[r.integers(len(T),size=n)]+[0,1.6,0];b=CT[r.integers(len(CT),size=n)]+[0,1.5,0];d=b-a;l=np.linalg.norm(d,axis=1);s=~R.occ(a.astype(np.float32),(d/l[:,None]).astype(np.float32),(l-.05).astype(np.float32));a,b=a[s],b[s];print('seen',s.sum(),'of',n)
if len(a):
    zz=np.linspace(max(a[:,2].min(),b[:,2].min()),min(a[:,2].max(),b[:,2].max()),24)
    for z in np.arange(-44,46,4.):
        t=(z-a[:,2])/(b[:,2]-a[:,2]);x=a[:,0]+(b[:,0]-a[:,0])*t;y=a[:,1]+(b[:,1]-a[:,1])*t;print('z %5.1f  x %.1f..%.1f (mean %.2f) y %.2f..%.2f'%(z,x.min(),x.max(),x.mean(),y.min(),y.max()))
    print('T x %.1f..%.1f z %.1f..%.1f  CT x %.1f..%.1f z %.1f..%.1f'%(a[:,0].min(),a[:,0].max(),a[:,2].min(),a[:,2].max(),b[:,0].min(),b[:,0].max(),b[:,2].min(),b[:,2].max()))
