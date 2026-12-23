"""Cloth: small-step position based dynamics on a triangle mesh against a distance grid, with thickness against itself."""
import numpy as np,numba as nb,time
from scipy.spatial import cKDTree
def topo(F):
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);O=np.concatenate([F[:,2],F[:,0],F[:,1]]);S=np.sort(E,1);n=int(F.max())+1;k=S[:,0]*n+S[:,1];o=np.argsort(k,kind='stable');k=k[o];S=S[o];O=O[o]
    first=np.r_[True,k[1:]!=k[:-1]];e=S[first];same=np.flatnonzero(k[1:]==k[:-1]);b=np.stack([O[same],O[same+1]],1);be=S[same];cnt=np.diff(np.r_[np.flatnonzero(first),len(k)]);bd=S[first][cnt==1];return e,b,be,bd
@nb.njit(fastmath=True,cache=True)
def samp(G,lo,h,x,y,z):
    fx=(x-lo[0])/h;fy=(y-lo[1])/h;fz=(z-lo[2])/h;i=int(np.floor(fx));j=int(np.floor(fy));k=int(np.floor(fz));a,b,c=G.shape
    if i<0 or j<0 or k<0 or i>=a-1 or j>=b-1 or k>=c-1: return 1.
    fx-=i;fy-=j;fz-=k
    return ((G[i,j,k]*(1-fx)+G[i+1,j,k]*fx)*(1-fy)+(G[i,j+1,k]*(1-fx)+G[i+1,j+1,k]*fx)*fy)*(1-fz)+((G[i,j,k+1]*(1-fx)+G[i+1,j,k+1]*fx)*(1-fy)+(G[i,j+1,k+1]*(1-fx)+G[i+1,j+1,k+1]*fx)*fy)*fz
@nb.njit(fastmath=True,cache=True)
def pairs(x,cell,r,nbr0,nbr,out):
    n=len(x);H=1
    while H<n*2: H*=2
    head=np.full(H,-1,np.int64);nx=np.empty(n,np.int64);cx=np.empty((n,3),np.int64)
    for i in range(n):
        for d in range(3): cx[i,d]=int(np.floor(x[i,d]/cell))
        q=((cx[i,0]*73856093)^(cx[i,1]*19349663)^(cx[i,2]*83492791))&(H-1);nx[i]=head[q];head[q]=i
    m=0
    for i in range(n):
        for a in range(-1,2):
            for b in range(-1,2):
                for c in range(-1,2):
                    A=cx[i,0]+a;B=cx[i,1]+b;C=cx[i,2]+c;q=((A*73856093)^(B*19349663)^(C*83492791))&(H-1);j=head[q]
                    while j>=0:
                        if j>i and cx[j,0]==A and cx[j,1]==B and cx[j,2]==C:
                            d=(x[i,0]-x[j,0])**2+(x[i,1]-x[j,1])**2+(x[i,2]-x[j,2])**2
                            if d<r*r:
                                ok=True
                                for t in range(nbr0[i],nbr0[i+1]):
                                    if nbr[t]==j: ok=False;break
                                if ok and m<len(out): out[m,0]=i;out[m,1]=j;m+=1
                        j=nx[j]
    return m
@nb.njit(fastmath=True,cache=True)
def sim(x,v,w,E,L,ce,B,LB,cb,G,lo,h,steps,sub,dt,gr,damp,mu,th,rs,nbr0,nbr,pin,pt,mxs,FX):
    n=len(x);dts=dt/sub;p=np.empty_like(x);out=np.empty((n*24,2),np.int64);np_=0
    for s in range(steps):
        if rs>0: np_=pairs(x,rs*1.6,rs*1.6,nbr0,nbr,out)
        for ss in range(sub):
            for i in range(n):
                for d in range(3): p[i,d]=x[i,d]
                if w[i]==0: continue
                v[i,1]-=gr*dts
                for d in range(3): v[i,d]+=FX[i,d]*dts
                q=v[i,0]**2+v[i,1]**2+v[i,2]**2
                if q>mxs*mxs:
                    q=mxs/np.sqrt(q)
                    for d in range(3): v[i,d]*=q
                for d in range(3): x[i,d]+=v[i,d]*dts
            for i in range(n):
                if pin[i]>0:
                    for d in range(3): x[i,d]+=(pt[i,d]-x[i,d])*pin[i]
            for S,LL,cc in ((E,L,ce),(B,LB,cb)):
                for e in range(len(S)):
                    a=S[e,0];b=S[e,1];ws=w[a]+w[b]
                    if ws==0: continue
                    dx=x[a,0]-x[b,0];dy=x[a,1]-x[b,1];dz=x[a,2]-x[b,2];l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12;c=(l-LL[e])/(ws+cc[e]/(dts*dts))/l
                    x[a,0]-=dx*c*w[a];x[a,1]-=dy*c*w[a];x[a,2]-=dz*c*w[a];x[b,0]+=dx*c*w[b];x[b,1]+=dy*c*w[b];x[b,2]+=dz*c*w[b]
            for m in range(np_):
                a=out[m,0];b=out[m,1];ws=w[a]+w[b]
                if ws==0: continue
                dx=x[a,0]-x[b,0];dy=x[a,1]-x[b,1];dz=x[a,2]-x[b,2];l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12
                if l<rs:
                    c=(l-rs)/ws/l*.6;x[a,0]-=dx*c*w[a];x[a,1]-=dy*c*w[a];x[a,2]-=dz*c*w[a];x[b,0]+=dx*c*w[b];x[b,1]+=dy*c*w[b];x[b,2]+=dz*c*w[b]
            for i in range(n):
                if w[i]==0: continue
                d=samp(G,lo,h,x[i,0],x[i,1],x[i,2])
                if d<th:
                    e=h*.5;gx=samp(G,lo,h,x[i,0]+e,x[i,1],x[i,2])-samp(G,lo,h,x[i,0]-e,x[i,1],x[i,2]);gy=samp(G,lo,h,x[i,0],x[i,1]+e,x[i,2])-samp(G,lo,h,x[i,0],x[i,1]-e,x[i,2]);gz=samp(G,lo,h,x[i,0],x[i,1],x[i,2]+e)-samp(G,lo,h,x[i,0],x[i,1],x[i,2]-e);l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-12;gx/=l;gy/=l;gz/=l;c=min(th-d,.01);x[i,0]+=gx*c;x[i,1]+=gy*c;x[i,2]+=gz*c
                    tx=x[i,0]-p[i,0];ty=x[i,1]-p[i,1];tz=x[i,2]-p[i,2];q=tx*gx+ty*gy+tz*gz;tx-=q*gx;ty-=q*gy;tz-=q*gz;l=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12;f=min(1.,mu*c/l+mu*.15);x[i,0]-=tx*f;x[i,1]-=ty*f;x[i,2]-=tz*f
            for i in range(n):
                for d in range(3): v[i,d]=(x[i,d]-p[i,d])/dts*damp
    return x
def drape(V,F,R,G,lo,h,pin=None,tgt=None,steps=60,sub=12,dt=1/60,grav=9.8,stretch=2e-8,bend=6e-6,mu=.5,th=.004,rs=.006,damp=.992,mxs=2.,force=None,verb=True,w=None):
    """V start, R the same vertices in the pattern (rest lengths come from there)"""
    t0=time.time();e,b,be,bd=topo(F);L=np.linalg.norm(R[e[:,0]]-R[e[:,1]],axis=1);LB=np.linalg.norm(R[b[:,0]]-R[b[:,1]],axis=1);n=len(V)
    a=np.concatenate([e,b]);a=np.concatenate([a,a[:,::-1]]);o=np.argsort(a[:,0],kind='stable');a=a[o];nbr0=np.searchsorted(a[:,0],np.arange(n+1));x=V.astype(np.float64).copy();v=np.zeros_like(x);w=np.ones(n) if w is None else w.astype(np.float64);pin=np.zeros(n) if pin is None else pin.astype(np.float64);tgt=x.copy() if tgt is None else tgt.astype(np.float64)
    rng=np.random.default_rng(0);pe=rng.permutation(len(e));pb=rng.permutation(len(b));fx=np.zeros((n,3)) if force is None else force.astype(np.float64)
    bn=np.broadcast_to(np.asarray(bend,float),(n,)) if np.ndim(bend) else None;cb=np.full(len(b),float(bend)) if bn is None else bn[b].mean(1)
    sim(x,v,w,e[pe],L[pe],np.full(len(e),stretch),b[pb],LB[pb],cb[pb],G.astype(np.float32),np.array(lo,float),h,steps,sub,dt,grav,damp,mu,th,rs,nbr0,a[:,1].copy(),pin,tgt,mxs,fx)
    if verb: print('cloth',n,len(e),'%.1f s'%(time.time()-t0))
    return x.astype(np.float32)
def remesh(V,F,size,smooth=2):
    """even quads by voxels (Blender), then triangles"""
    import bpy
    me=bpy.data.meshes.new('m');me.from_pydata(V.tolist(),[],F.tolist());me.update();ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob;ob.select_set(True);me.remesh_voxel_size=size;me.remesh_voxel_adaptivity=0;bpy.ops.object.voxel_remesh();me=ob.data
    nv=len(me.vertices);x=np.empty(nv*3,np.float32);me.vertices.foreach_get('co',x);x=x.reshape(-1,3);me.calc_loop_triangles();t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',t);t=t.reshape(-1,3).astype(np.int64);bpy.data.objects.remove(ob);bpy.data.meshes.remove(me)
    return x,t
def keep(V,F,m):
    """keeps the triangles whose corners are all in m"""
    k=m[F].all(1);F=F[k];u=np.unique(F);r=np.full(len(V),-1);r[u]=np.arange(len(u));return u,r[F]
def loop(V,F,A=[],n=1):
    """Loop subdivision with a sharp border; A - arrays that go along"""
    for _ in range(n):
        e,b,be,bd=topo(F);nv=len(V);k=e[:,0]*nv+e[:,1];o=np.argsort(k);ks=k[o];f=lambda p,q:o[np.searchsorted(ks,np.minimum(p,q)*nv+np.maximum(p,q))]
        isb=np.zeros(nv,bool);isb[bd]=True;op=np.zeros((len(e),V.shape[1]));bi=f(be[:,0],be[:,1]);op[bi]=V[b[:,0]]+V[b[:,1]];inn=np.zeros(len(e),bool);inn[bi]=True
        M=np.where(inn[:,None],(V[e[:,0]]+V[e[:,1]])*.375+op*.125,(V[e[:,0]]+V[e[:,1]])*.5)
        c=np.zeros(nv);s=np.zeros_like(V,dtype=float);np.add.at(c,e.ravel(),1);np.add.at(s,e[:,0],V[e[:,1]]);np.add.at(s,e[:,1],V[e[:,0]]);be_=np.where(c==3,3/16,3/(8*np.maximum(c,1)))[:,None];W=V*(1-be_*c[:,None])+s*be_
        sb=np.zeros_like(V,dtype=float);np.add.at(sb,bd[:,0],V[bd[:,1]]);np.add.at(sb,bd[:,1],V[bd[:,0]]);W=np.where(isb[:,None],V*.75+sb*.125,W)
        a,bb,cc=F.T;ab=f(a,bb)+nv;bc=f(bb,cc)+nv;ca=f(cc,a)+nv;F=np.concatenate([np.stack([a,ab,ca],1),np.stack([bb,bc,ab],1),np.stack([cc,ca,bc],1),np.stack([ab,bc,ca],1)]);A=[np.concatenate([x,(x[e[:,0]]+x[e[:,1]])*.5]) for x in A];V=np.concatenate([W,M]).astype(np.float32)
    return (V,F,*A)
def lap(V,F,n=1,k=.5,m=None):
    e=topo(F)[0];c=np.zeros(len(V));np.add.at(c,e.ravel(),1)
    for _ in range(n):
        s=np.zeros_like(V,dtype=float);np.add.at(s,e[:,0],V[e[:,1]]);np.add.at(s,e[:,1],V[e[:,0]]);d=s/np.maximum(c,1)[:,None]-V;V=V+d*k*(1 if m is None else m[:,None])
    return V.astype(np.float32)
