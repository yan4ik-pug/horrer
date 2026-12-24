import sys;sys.path.insert(0,'.')
import models,numpy as np
for k in sys.argv[1:]:
    m=models.load(k);P=m['raw'];I=m['I'].reshape(-1,3);G=m['part'];pc=m['pc'];print('==',k,'lo',m['lo'].round(3),'hi',m['hi'].round(3),'tris',len(I))
    for g in np.unique(G):
        q=P[I[G==g]].reshape(-1,3);a,b=q.min(0),q.max(0);print(f"{g}{pc[g]}[{a[0]*1000:.0f}:{b[0]*1000:.0f} {a[1]*1000:.0f}:{b[1]*1000:.0f} {a[2]*1000:.0f}:{b[2]*1000:.0f}]{(G==g).sum()}",end=' ')
    print()
