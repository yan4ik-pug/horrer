"""places outside the walls where one looks through the ground: rays that go down and hit nothing (water counts). gaps.py file.json [step]"""
import sys,json,numpy as np
from rt import RT
import zfj
f=sys.argv[1];h,DD,V,F,L_,K_,C_,O_=zfj.world(f);V=V.astype(np.float32);sea=h.get('sea');print('triangles',len(F),'sea',sea)
if sea is not None:
    wP=DD('wP').astype(np.float32)/64;wI=DD('wI').astype(np.int64).reshape(-1);y=np.full(len(wP),sea,np.float32);wV=np.stack([wP[:,0],y,wP[:,1]],1) if wP.shape[1]==2 else wP[:,:3];wI=wI[:len(wI)//3*3].reshape(-1,3);print('water',wV.min(0),wV.max(0),len(wI));F=np.concatenate([F,wI+len(V)]);V=np.concatenate([V,wV])
rt=RT(V,F);g=np.random.default_rng(1);n=600000
import importlib
E=np.stack([g.uniform(-52,52,n),g.choice([1.6,4.0,6.0,7.5],n),g.uniform(-58,58,n)],1);a=g.uniform(0,2*np.pi,n);p=-np.abs(g.normal(0,.09,n))-.004
D=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1).astype(np.float32);hit=rt.hit(E.astype(np.float32),D)[0]
m=hit<0;t=(-E[:,1]-.45)/D[:,1];P=E+D*t[:,None];q=m&(np.abs(P[:,0])<240)&(np.abs(P[:,2])<240)
print('misses under the horizon',int(m.sum()),'inside 240 m',int(q.sum()),'of',n)
P=P[q];k=np.round(P[:,[0,2]]/12)*12;u,c=np.unique(k,axis=0,return_counts=True);o=np.argsort(-c)[:40];print([(int(u[i,0]),int(u[i,1]),int(c[i])) for i in o])
