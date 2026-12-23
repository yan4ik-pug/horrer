import json,base64,zlib,numpy as np,sys
o=json.load(open('out/0.json'));h=o['h'];b=zlib.decompress(base64.b64decode(o['d']),-15);print(len(b),h['n'])
def sec(k):
    q,r,c,t,d=h['s'][k];w=np.dtype(t).itemsize;n=r*c;u=np.frombuffer(b[q:q+n*w],np.uint8).reshape(w,n).T.copy().reshape(-1);a=u.view('<'+t).reshape(c,r)
    if d: a=np.cumsum(a.astype(np.int64),1).astype(a.dtype)
    return a.T
S={k:sec(k) for k in h['s']}
for k,v in S.items(): print(k,v.shape,v.dtype,(v.min(),v.max()) if v.size else '')
def idx(e):
    e=e.astype(np.int64).ravel();o=np.empty(len(e),np.int64);m=0
    for i,x in enumerate(e): o[i]=m+x;m=max(m,o[i])
    return o.reshape(-1,3)
P=S['aP']/128.;F=idx(S['aI']);print('wall idx',F.min(),F.max(),len(P))
def oct(n):
    n=n/127.;x,y=n[:,0],n[:,1];z=1-abs(x)-abs(y);t=np.maximum(-z,0);x=x-np.where(x>=0,t,-t);y=y-np.where(y>=0,t,-t);v=np.stack([x,y,z],1);return v/np.linalg.norm(v,axis=1)[:,None]
N=oct(S['aN']);g=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);a=np.linalg.norm(g,axis=1);d=(g*N[F].mean(1)).sum(1);print('walls: turned the wrong way',(d<-1e-6).sum(),'of',len(F),'zero area',(a<1e-7).sum());leaf=(S['aM'][F[:,0],2]&128)>0;print('leaf in walls',leaf.sum(),'wrong non-leaf',((d<-1e-6)&~leaf).sum(),'area wrong',a[(d<-1e-6)&~leaf].sum()/2,'of',a.sum()/2)
lib=S['lib'];v0=0;t0=0;bad=0;tot=0;L=[]
for i,(nv,no,nl,sc) in enumerate(lib):
    p=S['lP'][v0:v0+nv]/sc;n=oct(S['lN'][v0:v0+nv]);f=idx(S['lI'][t0:t0+no+nl]);assert f.max()<nv,(i,f.max(),nv);g=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]);d=(g*n[f].mean(1)).sum(1);w=(d<-1e-9)[:no];bad+=w.sum();tot+=no
    if w.sum()>0: L.append((int(w.sum()),int(no),i))
    v0+=nv;t0+=no+nl
print('library: wrong',bad,'of',tot,sorted(L,reverse=True)[:12]);B=S['iB'];print('copies',len(B),'corners',lib[B[:,0],0].sum()+len(P),'triangles',lib[B[:,0],1:3].sum()+len(F),'modes',np.bincount(B[:,2]));print({k:v for k,v in h.items() if k!='s'})
