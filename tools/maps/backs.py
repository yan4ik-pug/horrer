"""back sides seen of single models from outside: python3 backs.py "['crate(1.6)',…]" [theme] [modules]"""
import sys,numpy as np,importlib
th=sys.argv[2] if len(sys.argv)>2 else 'themej';importlib.import_module(th).use() if th!='-' else 0
from geo import *
from kit2 import *
for m in (sys.argv[3] if len(sys.argv)>3 else 'kitv').split(','): globals().update({k:v for k,v in vars(importlib.import_module(m)).items() if not k.startswith('__')})
from rt import RT
for e in eval(sys.argv[1]):
    g=eval(e);g.fin();V=np.asarray(g.V,np.float32);F=g.F[np.asarray(g.K)[g.F[:,0]]<1.5];rt=RT(V,F);lo,hi=V.min(0),V.max(0);c=(lo+hi)/2;R=np.linalg.norm(hi-lo);r=np.random.default_rng(0);n=200000
    o=r.normal(size=(n,3));o[:,1]=np.abs(o[:,1])*.8;o/=np.linalg.norm(o,axis=1)[:,None];o=c+o*R*1.5;t_=lo+(hi-lo)*r.random((n,3));d=t_-o;d/=np.linalg.norm(d,axis=1)[:,None];p,t,_,_=rt.hit(o.astype(np.float32),d.astype(np.float32));h=p>=0;N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    b=h.copy();b[h]=(N[p[h]]*d[h]).sum(1)>.03;P=o+d*t[:,None];print(e[:50].ljust(50),'tris',len(g.F),'back %.2f%%'%(100*b.sum()/max(1,h.sum())));
    if b.any():
        q=np.round(P[b]/.25)*.25;u,k=np.unique(q,axis=0,return_counts=True);s=np.argsort(-k)[:6];print('    ',[(u[i].round(2).tolist(),int(k[i]),d[b][np.all(q==u[i],1)][0].round(2).tolist()) for i in s])
