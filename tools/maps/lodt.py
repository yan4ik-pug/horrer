import pickle,sys,time,importlib,numpy as np
from geo import *
import lod
name=sys.argv[1];m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));t=time.time();K={}
for i,q in enumerate(M.inst):
    if v[nb+i]: K[q['k']]=K.get(q['k'],0)+1
ks=list(K);A=[]
for k in ks: g=M.lib[k];lf=g.K[g.F[:,0]]>1.5;A.append((g.V,g.N,g.T,g.L,g.F[~lf],g.F[lf],1.))
O=lod.lods(A);print('time',round(time.time()-t,1));R=[]
for k,a,o in zip(ks,A,O): R.append((K[k],len(a[4]),len(o[0]),len(o[1]),len(a[5]),len(o[2]),str(k)[:40]))
R=np.array([r[:6] for r in R]);print('all solid',(R[:,0]*R[:,1]).sum(),(R[:,0]*R[:,2]).sum(),(R[:,0]*R[:,3]).sum(),'leaf',(R[:,0]*R[:,4]).sum(),(R[:,0]*R[:,5]).sum())
for i in np.argsort(-R[:,0]*R[:,2])[:40]: print(str(ks[i])[:50].ljust(52),*R[i])
