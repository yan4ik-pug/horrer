"""how often a player would look at a piece that was thrown away as invisible: python3 vischk2.py mapN [rays in millions]"""
import sys,pickle,importlib,numpy as np,time
name=sys.argv[1];n=int(float(sys.argv[2])*1e6) if len(sys.argv)>2 else 6000000;importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name])
import vis
from rt import RT
t=time.time();M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));E=vis.eyes(N,None);F=D['F'];V=D['V'];ob=vo[F[:,0]];kf=D['K'][F[:,0]];T=np.where(kf<1.5)[0];rt=RT(V,F[T]);g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);r=np.random.default_rng(3);cnt=np.zeros(len(v),int);back=np.zeros(len(v),int);ex={};tot=0
for k in range(0,n,1000000):
    m=min(1000000,n-k);e=E[r.integers(len(E),size=m)]+np.stack([r.uniform(-.3,.3,m),np.array([1.,1.6,1.6,1.6,2.6])[r.integers(5,size=m)],r.uniform(-.3,.3,m)],1);a=r.random(m)*2*np.pi;p=r.normal(0,.22,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);h=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(h[0]).astype(np.int64);ok=(i>=0)&(i<len(T));j=T[i[ok]];f=(g[j]*d[ok]).sum(1)<0;o=ob[j];cnt+=np.bincount(o[f],minlength=len(v));back+=np.bincount(o[~f],minlength=len(v));tot+=m
    q=np.where(f&~v[o])[0];E_=e[ok];D_=d[ok];L=np.asarray(h[1])[ok]
    for x in q:
        if o[x] not in ex or L[x]<ex[o[x]][2]: ex[o[x]]=(E_[x],D_[x],float(L[x]))
B=np.where(~v&(cnt>0))[0];B=B[np.argsort(-cnt[B])];print(name,'rays',tot,'on dropped pieces',int(cnt[B].sum()),'pieces',len(B),'= %.4f %%'%(100*cnt[B].sum()/tot),'time',round(time.time()-t,1))
for i in B[:14]: print(' ',int(cnt[i]),'wall' if i<nb else str(M.inst[i-nb].get('key',M.inst[i-nb].get('k')))[:60],'eye',np.round(ex[i][0],1).tolist(),'dir',np.round(ex[i][1],2).tolist(),'far %.1f'%ex[i][2])
