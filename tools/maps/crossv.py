"""pictures of the models where surfaces cut through each other at a flat angle, the places marked red: python3 crossv.py map5 from to cols size [mark 0/1] -> ../qk/_cx5.jpg"""
import sys,pickle,json,numpy as np,importlib
a=sys.argv[1:];sys.argv=sys.argv[:1]
import geo
name=a[0];h=json.load(open(f'/home/user/horrer/m/{name[3:]}.json'))['h']
TH={'map0':None,'map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name]
if TH: importlib.import_module(TH).use()
import pre as pre_
from cross import run
from geo import *
M=pickle.load(open(f'{name}_2.pk','rb'))[0];cnt={}
for q in M.inst: cnt[q['k']]=cnt.get(q['k'],0)+1
R=[]
for k,g in M.lib.items():
    if k not in cnt or len(g.F)>9000: continue
    f=g.F[g.K[g.F[:,0]]<=1.5]
    if not len(f): continue
    out=np.zeros((4000,6));t,m=run(g.V.astype(float),f,g.L.astype(np.int64),g.T.astype(float),out)
    if t>.25: R.append((t*min(cnt[k],4)**.5,t,k,g,out[:m].copy()))
R.sort(key=lambda x:-x[0]);seen=set();Q=[]
for r in R:
    b=(str(r[2][0]),str(r[2][1])[:5]) if r[2][0] in('big','uniq') else str(r[2][0])   # one of every kind
    if b in seen: continue
    seen.add(b);Q.append(r)
I=[]
for s,t,k,g,o in Q[int(a[1]):int(a[2])]:
    n=G()
    for x in ('V','N','U','L','T','B','M','K','C','Q'):
        pass
    c=o[:,1:4].mean(0);r=np.abs(g.V).max();e=max(.006,r*.004)
    m=G()
    if len(a)<6 or a[5]!='0':
        for p in o[np.argsort(-o[:,0])[:260],1:4]: m.box(p[0]-e,p[0]+e,p[1]-e,p[1]+e,p[2]-e,p[2]+e,'plain',(4.,.05,.05),k=-1)
    try: J=pre_ and join_(g,m) if 0 else None
    except Exception: J=None
    I.append((g,m,c,k,t,cnt[k],r))
print(len(Q),'kinds;',' | '.join(f'{i}:{str(k)[:44]} {t:.1f}m x{n}' for i,(g,m,c,k,t,n,r) in enumerate(I)))
def both(g,m):
    if not m.n: return g
    m.fin();o=G();o.fin.__self__
    for x in ('V','N','U','L','B','T','M','K','C','Q'):
        A,B=getattr(g,x,None),getattr(m,x,None)
        if A is None or B is None or not hasattr(A,'shape') or not hasattr(B,'shape'): continue
        setattr(o,x,np.concatenate([A,B.astype(A.dtype)]))
    o.F=np.concatenate([g.F,m.F+len(g.V)]);o.n=len(o.V);o.fin=lambda:o;return o
L=[]
for g,m,c,k,t,n,r in I:
    y=np.degrees(np.arctan2(c[0],c[2]));L.append((both(g,m),{'yaw':float(y) if np.hypot(c[0],c[2])>.05*r else 30.,'pitch':22.,'zoom':1.}))
pre_.sheet(L,f'../qk/_cx{name[3:]}.jpg',wall=False,cols=int(a[3]),size=int(a[4]),ao=3)
