import sys;K=sys.argv[1:];sys.argv=['x']
from models import load
import numpy as np
for a in K:
    k,ps=a.split(':');ps=[int(x) for x in ps.split(',')];m=load(k);P=m['raw'];I=np.asarray(m['I']).reshape(-1,3);pt=np.asarray(m['part'])
    for p in ps:
        b=P[I[pt==p].ravel()];print(k,p,m['pc'][p],int((pt==p).sum()),np.round(b.min(0)*1000,1),np.round(b.max(0)*1000,1))
