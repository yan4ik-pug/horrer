import sys;sys.argv=['x']
from models import load
import numpy as np
# profile of the top along x: middle strip (|z|<1.2 mm) and the sides
for k,xs in (('jlo',np.arange(.0,.33,.012)),('isk',np.arange(0,.21,.01)),('obr',np.arange(.1,.52,.02)),('srn',np.arange(.25,.52,.012))):
    m=load(k);P=m['raw'];I=np.asarray(m['I']).reshape(-1,3);T=P[I];
    # sample points on triangles
    rng=np.random.default_rng(1);A=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);n=400000;t=rng.choice(len(T),n,p=A/A.sum());a,b=rng.random(n),rng.random(n);f=a+b>1;a[f],b[f]=1-a[f],1-b[f];Q=T[t,0]+(T[t,1]-T[t,0])*a[:,None]+(T[t,2]-T[t,0])*b[:,None]
    print(k);
    for x in xs:
        s=abs(Q[:,0]-x)<.0035;c=s&(abs(Q[:,2])<.0013);d=s&(abs(Q[:,2])>.003)&(abs(Q[:,2])<.012);print('  x %.3f mid %.1f side %.1f'%(x,1000*Q[c,1].max() if c.any() else -99,1000*Q[d,1].max() if d.any() else -99),end=';')
    print()
