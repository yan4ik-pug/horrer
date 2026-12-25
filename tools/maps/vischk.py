"""pieces that were thrown away as invisible though somebody can see them: python3 vischk.py mapN"""
import sys,pickle,importlib,numpy as np,time
name=sys.argv[1];importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name])
import vis
t=time.time();M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));E=vis.eyes(N,None);F=D['F'];ob=vo[F[:,0]];print(name,'loaded',round(time.time()-t,1),'objects',len(v),'seen',int(v.sum()),'eyes',len(E),flush=True)
# only the dropped ones are asked again; everything still hides
V=D['V'];K=D['K'];n=len(v);w=vis.seen(V,F,K,ob,E,rounds=(24,80,240,600),only=np.where(~v)[0])
a=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)*.5;A=np.bincount(ob,a,n);c=np.stack([np.bincount(ob,V[F].mean(1)[:,j]*a,n)/np.maximum(A,1e-9) for j in range(3)],1)
B=[i for i in np.where(w&~v)[0]];B.sort(key=lambda i:-A[i]);print(name,'wrongly dropped',len(B),'area',round(float(sum(A[i] for i in B)),1),'time',round(time.time()-t,1))
for i in B[:40]: print(' ','wall' if i<nb else str(M.inst[i-nb].get('key',M.inst[i-nb].get('k')))[:60],np.round(c[i],1).tolist(),round(float(A[i]),2))
