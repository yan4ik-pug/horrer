"""lines of sight: from start to start, and the longest ones: python3 sight.py map1"""
import sys,pickle,importlib,numpy as np
from rt import RT
from geo import *
name=sys.argv[1];m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));K=D['K'];F=D['F'][K[D['F'][:,0]]<1.5];R=RT(D['V'],F);h=m.head(M,N);H,ok=N['H'],N['ok'];C=np.argwhere(ok);P=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]],N['z0']+(C[:,1]+.5)*N['st']],1);r=np.random.default_rng(1)
def see(a,b):
    d=b-a;l=np.linalg.norm(d,axis=1);return ~R.occ(a.astype(np.float32),(d/l[:,None]).astype(np.float32),(l-.05).astype(np.float32)),l
def zone(b): x0,z0,x1,z1=b;return P[(P[:,0]>x0)&(P[:,0]<x1)&(P[:,2]>z0)&(P[:,2]<z1)&(P[:,1]<3)]
T,CT=zone(h['bz']['T']),zone(h['bz']['CT']);n=400000;a=T[r.integers(len(T),size=n)]+[0,1.6,0];b=CT[r.integers(len(CT),size=n)]+[0,1.5,0];s,l=see(a,b);print('start to start: seen',int(s.sum()),'of',n,'' if not s.any() else [a[s][0].round(1).tolist(),b[s][0].round(1).tolist()])
n=1500000;a=P[r.integers(len(P),size=n)]+[0,1.6,0];b=P[r.integers(len(P),size=n)]+[0,1.3,0];s,l=see(a,b);print('pairs seen %.3f'%s.mean(),'distance: median %.0f, 90%% %.0f, 99%% %.0f, most %.0f'%(*np.percentile(l[s],(50,90,99)),l[s].max()))
q=np.argsort(-l*s)[:4000];o=[]
for i in q:
    if all(np.linalg.norm(a[i]-a[j])+np.linalg.norm(b[i]-b[j])>14 and np.linalg.norm(a[i]-b[j])+np.linalg.norm(b[i]-a[j])>14 for j in o): o.append(i)
    if len(o)>9: break
for i in o: print(round(float(l[i])),a[i].round(1).tolist(),b[i].round(1).tolist())
for nm,Z_ in (('T',T),('CT',CT)):
    n=300000;a=Z_[r.integers(len(Z_),size=n)]+[0,1.6,0];b=P[r.integers(len(P),size=n)]+[0,1.3,0];s,l=see(a,b);print('from start',nm,'seen %.3f'%s.mean(),'farthest %.0f'%l[s].max())
