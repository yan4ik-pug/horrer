import fac,map0,collections,time,sys
from geo import *
import cProfile,pstats
C=collections.Counter();o=fac.strip;j=fac.sloped
import inspect
def st(s,p,*a,**k):
    n=s.g.n;f0=sum(len(x) for x in s.g.F[-50:]) if 0 else 0;L0=len(s.g.F);o(s,p,*a,**k);C[('strip',inspect.stack()[1].lineno,p.nr>0)]+=sum(len(x) for x in s.g.F[L0:])
fac.strip=st;fac.Map.strip=st
M=map0.layout();M.build();t=time.time();pr=cProfile.Profile();pr.enable();M.dress(3);pr.disable();print(time.time()-t)
pstats.Stats(pr).sort_stats('cumtime').print_stats(22)
M.g.fin();print(len(M.g.F));print(sum(C.values()),C.most_common(20));w=collections.Counter()
for P,p,c,q in M.wq: w[(p.kind,p.nr>0,getattr(p,'roof',0))]+=1
print(w,len(M.wq))
