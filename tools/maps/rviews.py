"""random places of a finished map for cam5: python3 rviews.py file.json count seed [far]   -> json of views (they look along the longer free side)"""
import sys,json,numpy as np
from zfj import world
from rt import RT
f,n,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);h,D,V,F,L,K,C,O=world(f);k=(K[F[:,0]]&128)==0;rt=RT(V,F[k]);x0,z0,st,nx,nz,nl=h['nav'];H=D('nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1);r=np.random.default_rng(seed)
# spread over the plan: farthest of some candidates
P=[E[r.integers(len(E))]]
while len(P)<n:
    c=E[r.integers(len(E),size=14)];d=np.min([np.linalg.norm((c-p)*[1,3,1],axis=1) for p in P],0);P.append(c[d.argmax()])
R=[]
for p in P:
    a=r.random(8)*360;d=np.stack([-np.sin(np.radians(a)),np.zeros(8),-np.cos(np.radians(a))],1);t=np.asarray(rt.hit(np.tile(p+[0,1.6,0],(8,1)).astype(np.float32),d.astype(np.float32))[1]);w=np.where(np.isfinite(t),np.minimum(t,30),30);i=np.argsort(-w)[r.integers(3)];R.append([round(float(p[0]),1),round(float(p[1]),2),round(float(p[2]),1),int(a[i]),int(r.integers(-6,8))])
print(json.dumps(R))
