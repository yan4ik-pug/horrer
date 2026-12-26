"""contact sheet of all kinds of things of a map, the biggest first: python3 libsheet.py mapN from to cols size [yaw pitch]"""
import sys,pickle,importlib,collections,numpy as np
name=sys.argv[1];a,b,cols,size=map(int,sys.argv[2:6]);yw,pt=(float(sys.argv[6]),float(sys.argv[7])) if len(sys.argv)>7 else (32,14)
TH={'map0':None,'map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name]
if TH: importlib.import_module(TH).use()
import pre as pre_
M=pickle.load(open(f'{name}_1.pk','rb'))[0];kd=lambda k:str(k[0]) if isinstance(k,tuple) else str(k);c=collections.Counter(q['k'] for q in M.inst);best={}
for k,n in c.items():
    d=kd(k)
    if d in('uniq','dtun','gtun','intr','vault') or d[:3] in('dfP','dfS','fst','win'): continue
    if d not in best or n>c[best[d]]: best[d]=k
def ext(g): v=g.V;return float(np.linalg.norm(v.max(0)-v.min(0)))
L=sorted(((ext(M.lib[k]),d,k) for d,k in best.items() if hasattr(M.lib[k],'V') and len(M.lib[k].V)),reverse=True,key=lambda q:q[0]);print(len(L));I=[(M.lib[k],{'yaw':yw,'pitch':pt}) for _,_,k in L[a:b]]
print(' '.join(f'{i}:{d}({e:.1f})' for i,(e,d,k) in enumerate(L[a:b],a)))
pre_.sheet(I,f'../qk/_ls{name[3:]}.jpg',wall=False,cols=cols,size=size,ao=3)
