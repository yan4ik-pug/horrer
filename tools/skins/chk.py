import sys,numpy as np,models,trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
for k in sys.argv[1:]:
    m=models.load(k);P,I,G=m['P'],m['I'],m['part'];a=P[I];n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True);c=a.mean(1);bad={}
    for g in np.unique(G):
        s=G==g;t=trimesh.Trimesh(P,I[s],process=False);r=RayMeshIntersector(t);_,ri,_=r.intersects_location(c[s]+n[s]*2e-5,n[s],multiple_hits=True);h=np.bincount(ri,minlength=s.sum());b=(h%2==1).sum()
        if b: bad[int(g)]=(int(b),int(s.sum()))
    print(k,len(I),'tris; faces that look inwards by part:',bad)
