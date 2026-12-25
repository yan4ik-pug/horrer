"""crossings inside models as the builders make them now: python3 crossn.py map5 "('stallK',None,3)" ..."""
import sys,importlib,numpy as np
A=sys.argv[1:];sys.argv=[sys.argv[0],A[0],'9','thin'];import cross
from cross import run
m=importlib.import_module(A[0]);import place,facp,kit1
def new(k):
    if k[0]=='roof':
        from kitf import roofg;return roofg(*k[1:])
    if k[0]=='awn': return kit1.awning(k[2],1.1 if k[2]<2.5 else 1.4,.42 if k[2]<2.5 else .5,'b5452f',seed=k[1])
    if k[0]=='canopy': return facp.canopy(k[1],1.1 if k[1]==2. else 1.3 if k[1]==2.4 else 1.6)
    return place.KIND[k[0]][0](k[1],k[2])
from geo import LAY
for a in A[1:]:
    k=eval(a);g=new(k);g.fin();f=g.F[g.K[g.F[:,0]]<=1.5];out=np.zeros((20000,6));t,n=run(g.V.astype(float),f,g.L.astype(np.int64),g.T.astype(float),out);o=out[:n];p={}
    for z in o: b=(LAY[int(z[4])],LAY[int(z[5])]);b=tuple(sorted(b));e=p.setdefault(b,[0,0,None]);e[0]+=z[0];e[1]+=1;e[2]=z[1:4].round(2).tolist() if e[2] is None or z[0]>e[2+0][-1] else e[2]
    print(k,'crossing lines',{b:(round(float(v[0]),1),v[1],v[2]) for b,v in sorted(p.items(),key=lambda x:-x[1][0])[:6]})
