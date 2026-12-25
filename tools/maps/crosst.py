"""thin things that come through a cloth or a roof: python3 crosst.py map5 [top]"""
import sys,pickle,json,numpy as np
a=sys.argv[1:];sys.argv=[sys.argv[0],a[0],'9','thin']
from cross import run
name=a[0];lay=json.load(open(f'/home/user/horrer/m/{name[3:]}.json'))['h']['lay'];S={i for i,k in enumerate(lay) if k in('cloth','rooft','roofg','thatch','tiles','corr','corrp')}
M=pickle.load(open(f'{name}_2.pk','rb'))[0];cnt={}
for q in M.inst: cnt[q['k']]=cnt.get(q['k'],0)+1
R=[]
for k,g in M.lib.items():
    if k not in cnt or len(g.F)>9000: continue
    f=g.F[g.K[g.F[:,0]]<=1.5];l=g.L[f[:,0]]
    if not len(f) or not np.isin(l,list(S)).any(): continue
    out=np.zeros((9000,6));t,m=run(g.V.astype(float),f,g.L.astype(np.int64),g.T.astype(float),out);o=out[:m]
    w=[(int(x[4]) in S)!=(int(x[5]) in S) for x in o];o=o[w] if len(o) else o
    if len(o) and o[:,0].sum()>.6: R.append((o[:,0].sum(),k,cnt[k],o))
R.sort(key=lambda x:-x[0]*min(x[2],4)**.5)
for t,k,n,o in R[:int(a[1]) if len(a)>1 else 30]:
    p={}
    for z in o: b=tuple(sorted((int(z[4]),int(z[5]))));p[b]=p.get(b,0)+z[0]
    b=sorted(((round(float(v),1),lay[i],lay[j]) for (i,j),v in p.items()),reverse=True)[:3];w=o[np.argmax(o[:,0]),1:4].round(2).tolist();print(f'{t:7.1f} m x{n:<3d}',str(k)[:64],w,b)
