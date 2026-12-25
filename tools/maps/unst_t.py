import pickle,time,sys,importlib,numpy as np,unst
from concurrent.futures import ProcessPoolExecutor
importlib.import_module(sys.argv[1]);M,N,D,vo,v,nb=pickle.load(open(sys.argv[1]+'_1.pk','rb'));t=time.time();S={};tot=0;w=[]
for k,g in M.lib.items():
    t1=time.time();_,c=unst.unstick(g.V,g.F,g.L,g.T);w.append((time.time()-t1,str(k)[:50],len(g.F)));tot+=c;S[k[0]]=S.get(k[0],0)+c
print(sys.argv[1],'models',len(M.lib),'lifted',tot,'time',round(time.time()-t,1),sorted(S.items(),key=lambda x:-x[1])[:24]);print(sorted(w)[-4:])
a=unst.snap(D['V'][vo<nb],M);b=np.round(D['V'][vo<nb]*128).astype(np.int16);print('walls moved',(a!=b).any(1).sum(),'of',len(a),'most',np.abs(a.astype(int)-b).max())
