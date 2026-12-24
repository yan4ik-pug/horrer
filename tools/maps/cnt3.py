"""which models cost most triangles: python3 cnt3.py map1"""
import sys,pickle,importlib,numpy as np
name=sys.argv[1];m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'))
k={};c={}
for i,q in enumerate(M.inst):
    if v[nb+i]: a=str(q['k'][:2] if q['k'][0] in('big','cont6','cont12','P') else q['k'][0]);k[a]=k.get(a,0)+len(M.lib[q['k']].F);c[a]=c.get(a,0)+1
t=sum(k.values());print('triangles of models',t,'copies',sum(c.values()));s=0
for a,b in sorted(k.items(),key=lambda x:-x[1])[:60]: s+=b;print(f'{a:34s} {b:7d} {c[a]:4d}  each {b//c[a]:6d}  {100*s/t:.0f}%')
