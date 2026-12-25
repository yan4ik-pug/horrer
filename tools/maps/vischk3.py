"""holes of a live map: pieces the builder made and the finished file does not show, as looks from the places of the game: python3 vischk3.py mapN [views]   -> list and views for cam5 (json in ../qk/vh_N.json)"""
import sys,pickle,importlib,numpy as np,time,json
name=sys.argv[1];nv=int(sys.argv[2]) if len(sys.argv)>2 else 6;importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name])
import vis
from rt import RT
t=time.time();M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));E=vis.eyes(N,None);F=D['F'];V=D['V'];ob=vo[F[:,0]];kf=D['K'][F[:,0]];T=np.where(kf<1.5)[0];rt=RT(V,F[T]);g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);ar=np.linalg.norm(g,axis=1)/2;r=np.random.default_rng(9);cnt=np.zeros(len(v),int);see={};n=9000000
for k in range(0,n,1000000):
    m=1000000;e=E[r.integers(len(E),size=m)]+np.stack([r.uniform(-.25,.25,m),np.array([1.6])[np.zeros(m,int)],r.uniform(-.25,.25,m)],1);a=r.random(m)*2*np.pi;p=r.normal(0,.22,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);h=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(h[0]).astype(np.int64);ok=(i>=0)&(i<len(T));j=T[i[ok]];f=(g[j]*d[ok]).sum(1)<0;o=ob[j];q=np.where(f&~v[o])[0];cnt+=np.bincount(o[q],minlength=len(v));e=e[ok];d=d[ok];l=np.asarray(h[1])[ok]
    for x in q: see.setdefault(int(o[x]),[]).append((e[x],d[x],float(l[x])))
B=np.where(cnt>0)[0];B=B[np.argsort(-cnt[B])];A=np.bincount(ob,ar,len(v));print(name,'looks on missing pieces %.4f %%'%(100*cnt[B].sum()/n),'pieces',len(B));out=[]
for i in B[:16]:
    f=np.where(ob==i)[0];p=V[F[f]].reshape(-1,3);S=see[int(i)];e=np.array([s[0] for s in S]);d=np.array([s[1] for s in S]);l=np.array([s[2] for s in S]);w=np.argsort(np.abs(l-np.clip(np.median(l),1.2,6.)))[0];print(' ',int(cnt[i]),'wall' if i<nb else str(M.inst[i-nb].get('key',M.inst[i-nb].get('k')))[:50],'box',np.round(p.min(0),1).tolist(),np.round(p.max(0),1).tolist(),'area %.1f'%A[i],'far %.1f..%.1f'%(l.min(),l.max()),'eyes',np.round(e.min(0),1).tolist(),np.round(e.max(0),1).tolist())
    y=np.degrees(np.arctan2(-d[w,0],-d[w,2]));out.append([round(float(e[w,0]),2),round(float(e[w,1]-1.6),2),round(float(e[w,2]),2),int(y),int(np.degrees(np.arcsin(d[w,1])))])
json.dump(out[:nv],open(f'../qk/vh_{name[3]}.json','w'));print('time',round(time.time()-t,1))
