import sys;from wlib import *
for k in sys.argv[1:]:
    m=load(k);cl,nc=comps(m['P'],m['I']);T=m['P'][m['I']];ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;tot=ar.sum();A=np.bincount(cl,ar,nc);o=np.argsort(-A);print('==',k,'area',round(tot,3))
    for r,c in enumerate(o[:26]):
        s=cl==c;V=T[s].reshape(-1,3);lo=V.min(0);hi=V.max(0);print(f"{r}:x{lo[0]:.2f}-{hi[0]:.2f} y{lo[1]:.2f}-{hi[1]:.2f} z{lo[2]:.2f}..{hi[2]:.2f} {A[c]/tot*100:.1f}%",end=' | ')
    print()
