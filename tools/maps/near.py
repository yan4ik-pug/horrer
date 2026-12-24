"""what stands near a place: python3 near.py map1 x z r [y]"""
import sys,pickle,importlib,math
name=sys.argv[1];x,z,r=map(float,sys.argv[2:5]);importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'))
for c in M.col:
    d=math.hypot(c['x']-x,c['z']-z)
    if d<r+max(c['hx'],c['hz']): print('col',{k:(round(float(q),2) if not isinstance(q,int) else q) for k,q in c.items()})
for q in M.inst:
    m=q['m'] if 'm' in q else q['M']
    p=m[:3,3]
    if math.hypot(p[0]-x,p[2]-z)<r+1: print('inst',q['k'][:3],p.round(2).tolist())
W=N.get('W') if isinstance(N,dict) else None
print({k:(getattr(v,'shape',None) or type(v).__name__) for k,v in N.items()})
