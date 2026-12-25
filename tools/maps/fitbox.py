"""python3 fitbox.py N [write] : bodies for bullets that follow the models.
   A prop has one or a few big boxes for walking. Bullets stopped in the air beside it. Every box that is loose keeps the walking part only
   and gets small boxes made from the triangles inside it for bullets; walls with niches and cliffs are cut along what can be seen;
   things that can be seen but have no body get one. Works on the finished file m/N.json (bx: x z hx hz angle y0 y1 material flags)."""
import sys,time,json,zlib,base64,math,numpy as np,numba as nb
from lod import dec,_idx
import mk2
from rt import RT
from invis import boxes
MAT={'wood':1,'pwood':1,'metal':2,'corr':2,'plate':2,'rivet':2,'cont':2,'sand':3,'dirt':3,'gravel':3,'cloth':3,'snow':5,'water':4}
def tris(h,D):
    """all triangles of the world with the number of their copy (-1 walls), layer, solid flag"""
    P=D('aP').astype(np.float64)/128;I=D('aI').astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);M=D('aM').astype(int)
    T=[P[X]];L=[M[X[:,0],0]];S=[(M[X[:,0],2]&128)==0];C=[np.full(len(X),-1)]
    lib=D('lib');v0=np.concatenate([[0],np.cumsum(lib[:,0])]).astype(int);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])]).astype(int);lP=D('lP').astype(np.float64);lI=D('lI').astype(np.int32);Y=np.zeros_like(lI)
    for m in range(len(lib)): _idx(lI,t0[m],t0[m+1]-t0[m],Y)
    lM=D('lM').astype(int);A=D('iA').astype(np.float64);iB=D('iB').astype(int)
    for i in range(len(A)):
        k=iB[i,0];a,b=v0[k],v0[k+1];m=A[i].reshape(3,4);R=m[:,:3];v=lP[a:b]/lib[k,3]@R.T+m[:,3];f=Y[t0[k]:t0[k+1]]
        if np.linalg.det(R)<0: f=f[:,::-1]
        T.append(v[f]);q=lM[a:b];L.append(q[f[:,0],0]);S.append((q[f[:,0],2]&128)==0);C.append(np.full(len(f),i))
    return np.concatenate(T),np.concatenate(L),np.concatenate(S),np.concatenate(C)
@nb.njit(cache=True)
def grid_(lo,hi,x0,z0,c,nx,nz,n,I,w,p):
    for i in range(len(lo)):
        a0=max(0,int((lo[i,0]-x0)/c));a1=min(nx-1,int((hi[i,0]-x0)/c));b0=max(0,int((lo[i,2]-z0)/c));b1=min(nz-1,int((hi[i,2]-z0)/c))
        for a in range(a0,a1+1):
            for b in range(b0,b1+1):
                if p==0: n[a*nz+b+1]+=1
                else: I[w[a*nz+b]]=i;w[a*nz+b]+=1
def grid(lo,hi,x0,z0,c,nx,nz):
    n=np.zeros(nx*nz+1,np.int64);e=np.zeros(1,np.int32);grid_(lo,hi,x0,z0,c,nx,nz,n,e,n,0);n=np.cumsum(n);I=np.empty(n[-1],np.int32);grid_(lo,hi,x0,z0,c,nx,nz,n,I,n[:-1].copy(),1);return n,I
@nb.njit(cache=True)
def sample(T,Ly,step,lo,hi):
    """points on the triangles inside a box (own axes of the box)"""
    out=[];ly=[]
    for i in range(len(T)):
        a=T[i,0];b=T[i,1]-a;c=T[i,2]-a;lb=math.sqrt((b*b).sum());lc=math.sqrt((c*c).sum());d=T[i,2]-T[i,1];ld=math.sqrt((d*d).sum());n=int(max(lb,lc,ld)/step)+1
        if n>1200: n=1200
        for u in range(n+1):
            for v in range(n+1-u):
                x=a[0]+b[0]*u/n+c[0]*v/n;y=a[1]+b[1]*u/n+c[1]*v/n;z=a[2]+b[2]*u/n+c[2]*v/n
                if x>=lo[0] and x<=hi[0] and y>=lo[1] and y<=hi[1] and z>=lo[2] and z<=hi[2]: out.append((x,y,z));ly.append(Ly[i])
    return out,ly
@nb.njit(cache=True)
def cells(P,Ly,lo,g,n,shut):
    """tight bounds of what lies in every cell; what cannot be reached from outside is filled"""
    N=n[0]*n[1]*n[2];B=np.empty((N,6));B[:,:3]=1e9;B[:,3:]=-1e9;st=np.zeros(N,np.int8);mt=np.zeros((N,6),np.int32)
    for i in range(len(P)):
        a=min(n[0]-1,max(0,int((P[i,0]-lo[0])/g[0])));b=min(n[1]-1,max(0,int((P[i,1]-lo[1])/g[1])));c=min(n[2]-1,max(0,int((P[i,2]-lo[2])/g[2])));k=(a*n[1]+b)*n[2]+c;st[k]=1;mt[k,Ly[i]]+=1
        for j in range(3): B[k,j]=min(B[k,j],P[i,j]);B[k,3+j]=max(B[k,3+j],P[i,j])
    # flood from the outside
    Q=np.empty(N,np.int64);q=0
    for a in range(n[0]):
        for b in range(n[1]):
            for c in range(n[2]):
                if a==0 or a==n[0]-1 or c==0 or c==n[2]-1 or b==n[1]-1 or (b==0 and not shut):
                    k=(a*n[1]+b)*n[2]+c
                    if st[k]==0: st[k]=2;Q[q]=k;q+=1
    r=0
    while r<q:
        k=Q[r];r+=1;c=k%n[2];b=(k//n[2])%n[1];a=k//(n[1]*n[2])
        for da,db,dc in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            x,y,z=a+da,b+db,c+dc
            if 0<=x<n[0] and 0<=y<n[1] and 0<=z<n[2]:
                m=(x*n[1]+y)*n[2]+z
                if st[m]==0: st[m]=2;Q[q]=m;q+=1
    for a in range(n[0]):
        for b in range(n[1]):
            for c in range(n[2]):
                k=(a*n[1]+b)*n[2]+c;e=(a,b,c)
                if st[k]==0:
                    for j in range(3): B[k,j]=lo[j]+e[j]*g[j];B[k,3+j]=lo[j]+(e[j]+1)*g[j]
                elif st[k]==1:
                    for j in range(3):
                        for s in (-1,1):
                            f=[a,b,c];f[j]+=s
                            if 0<=f[j]<n[j] and st[(f[0]*n[1]+f[1])*n[2]+f[2]]==0:
                                if s<0: B[k,j]=lo[j]+e[j]*g[j]
                                else: B[k,3+j]=lo[j]+(e[j]+1)*g[j]
    return B,st,mt
@nb.njit(cache=True)
def runs(E,B,M,ax,tol,gap):
    """neighbours along an axis with the same outline become one; E index extents (sorted), B bounds"""
    o=[(ax+1)%3,(ax+2)%3];n=len(E);keep=np.ones(n,np.bool_);last=-1
    for i in range(n):
        if last>=0:
            l=last;ok=E[i,2*ax]==E[l,2*ax+1]+1
            for j in o: ok=ok and E[i,2*j]==E[l,2*j] and E[i,2*j+1]==E[l,2*j+1] and abs(B[i,j]-B[l,j])<=tol and abs(B[i,3+j]-B[l,3+j])<=tol
            ok=ok and B[i,ax]-B[l,3+ax]<=gap
            if ok:
                E[l,2*ax+1]=E[i,2*ax+1];M[l]+=M[i]
                for j in range(3): B[l,j]=min(B[l,j],B[i,j]);B[l,3+j]=max(B[l,3+j],B[i,3+j])
                keep[i]=False;continue
        last=i
    return keep
def merge(ix,B,M,tol,gap):
    best=None
    for od in ((0,2,1),(2,0,1),(1,0,2),(1,2,0),(0,1,2),(2,1,0)):
        E=np.repeat(ix,2,1).astype(np.int64).copy();b=B.copy();m=M.copy()
        for r in range(2):
            for ax in od:
                o=[(ax+1)%3,(ax+2)%3];s=np.lexsort((E[:,2*ax],E[:,2*o[1]+1],E[:,2*o[1]],E[:,2*o[0]+1],E[:,2*o[0]]));E=E[s];b=b[s];m=m[s];k=runs(E,b,m,ax,tol,gap);E=E[k];b=b[k];m=m[k]
        if best is None or len(b)<len(best[0]): best=(b,m)
    return best
def fit(T,Ly,hw,y0,y1,shut,g0=.17,most=18):
    """small boxes (x0 y0 z0 x1 y1 z1 in the axes of the box, material) for the triangles inside a box"""
    lo=np.array([-hw[0]-.03,y0-.02,-hw[1]-.03]);hi=np.array([hw[0]+.03,y1+.03,hw[1]+.03]);d=hi-lo;area=.5*np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)
    k=area>1e-7;T=T[k];Ly=Ly[k]
    if not len(T): return np.zeros((0,6)),np.zeros(0,int)
    vol=float(np.prod(d));step=.028 if vol<4 else .04 if vol<30 else .06;P,l=sample(T,Ly,step,lo,hi)
    if not len(P): return np.zeros((0,6)),np.zeros(0,int)
    P=np.array(P);l=np.array(l);g=max(g0,(vol/9000)**(1/3));R=None
    for _ in range(6):
        n=np.maximum(1,np.ceil(d/g-.2).astype(int));gg=d/n;B,st,mt=cells(P,l,lo,gg,n,shut);k=np.where(st!=2)[0];ix=np.stack([k//(n[1]*n[2]),(k//n[2])%n[1],k%n[2]],1);b,m=merge(ix,B[k],mt[k],min(.04,.3*g),.06)
        s=np.sort(b[:,3:]-b[:,:3],1);u=(s[:,2]>.09)&(s[:,1]>.022);b=b[u];m=m[u];R=(b,np.where(m.sum(1)>0,m.argmax(1),0))
        if len(b)<=most: break
        g*=1.32
    b=R[0];c=(b[:,3:]+b[:,:3])/2;e=np.maximum((b[:,3:]-b[:,:3])/2,.008);return np.concatenate([c-e,c+e],1),R[1]
@nb.njit(cache=True)
def clip(ox,oy,oz,dx,dy,dz,B,k,R):
    c=B[k,4];s=B[k,5];X=ox-B[k,0];Z=oz-B[k,1];t0=-1e9;t1=1e9
    for j in range(3):
        if j==0: p=X*c-Z*s;d=dx*c-dz*s;lo=-B[k,2];hi=B[k,2]
        elif j==1: p=X*s+Z*c;d=dx*s+dz*c;lo=-B[k,3];hi=B[k,3]
        else: p=oy;d=dy;lo=B[k,6];hi=B[k,7]
        if abs(d)<1e-9:
            if p<lo or p>hi: return -1.
            continue
        u=(lo-p)/d;v=(hi-p)/d
        if u>v: u,v=v,u
        if u>t0: t0=u
        if v<t1: t1=v
        if t0>t1: return -1.
    if B[k,8]>0:
        r=int(B[k,8])-1;g=oy-R[r,0]-R[r,1]*ox-R[r,2]*oz;e=dy-R[r,1]*dx-R[r,2]*dz
        if abs(e)<1e-9:
            if g>0: return -1.
        else:
            t=-g/e
            if e<0: t0=max(t0,t)
            else: t1=min(t1,t)
            if t0>t1: return -1.
    return t0 if t0>=0 else -1.
@nb.njit(parallel=True,cache=True)
def cast(O,D,B,R,far):
    """nearest body along every ray (cells of 4 m)"""
    X0=-160.;Z0=-160.;C=4.;N=80;m=len(B);ex=np.abs(B[:,2]*B[:,4])+np.abs(B[:,3]*B[:,5]);ez=np.abs(B[:,2]*B[:,5])+np.abs(B[:,3]*B[:,4]);n=np.zeros(N*N+1,np.int64);I=np.zeros(1,np.int32);w=n.copy()
    for p in range(2):
        for k in range(m):
            a0=max(0,int((B[k,0]-ex[k]-X0)/C));a1=min(N-1,int((B[k,0]+ex[k]-X0)/C));b0=max(0,int((B[k,1]-ez[k]-Z0)/C));b1=min(N-1,int((B[k,1]+ez[k]-Z0)/C))
            for a in range(a0,a1+1):
                for b in range(b0,b1+1):
                    if p==0: n[a*N+b+1]+=1
                    else: I[w[a*N+b]]=k;w[a*N+b]+=1
        if p==0:
            for k in range(N*N): n[k+1]+=n[k]
            I=np.zeros(n[-1]+1,np.int32);w=n.copy()
    T=np.empty(len(O),np.float32);W=np.empty(len(O),np.int32)
    for q in nb.prange(len(O)):
        ox,oy,oz=O[q,0],O[q,1],O[q,2];dx,dy,dz=D[q,0],D[q,1],D[q,2];best=far[q];hit=-1;i=int((ox-X0)/C);j=int((oz-Z0)/C);si=1 if dx>0 else -1;sj=1 if dz>0 else -1;ax=C/abs(dx) if dx else 1e9;az=C/abs(dz) if dz else 1e9
        tx=(X0+(i+(1 if dx>0 else 0))*C-ox)/dx if dx else 1e9;tz=(Z0+(j+(1 if dz>0 else 0))*C-oz)/dz if dz else 1e9
        for _ in range(200):
            if i<0 or j<0 or i>=N or j>=N: break
            for e in range(n[i*N+j],n[i*N+j+1]):
                k=I[e];t=clip(ox,oy,oz,dx,dy,dz,B,k,R)
                if t>=0 and t<best: best=t;hit=k
            if min(tx,tz)>best: break
            if tx<tz: tx+=ax;i+=si
            else: tz+=az;j+=sj
        T[q]=best;W[q]=hit
    return T,W
class World:
    def __init__(s,f):
        o=json.load(open(f));s.h=h=o['h'];s.B=zlib.decompress(base64.b64decode(o['d']),-15);s.D=D=lambda k:dec(h,s.B,k);T,L,S,C=tris(h,D);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1);k=a>1e-9;s.T=T[k];s.N=n[k]/a[k][:,None];s.C=C[k];s.S=S[k];s.Lr=L[k];s.L=np.array([MAT.get(q,0) for q in h['lay']])[s.Lr]
        k=np.where(s.S)[0];s.k=k;lo=s.T[k].min(1);hi=s.T[k].max(1);s.x0,s.z0,s.c=-140.,-140.,2.;s.nx=s.nz=140;s.lo,s.hi=lo,hi;s.n,s.I=grid(lo,hi,s.x0,s.z0,s.c,s.nx,s.nz)
        F=np.arange(len(s.T)*3).reshape(-1,3);s.rt=RT(s.T.reshape(-1,3),F)
    def inside(s,b,e=.04):
        """solid triangles that touch a box (x z hx hz ang y0 y1)"""
        c,q=abs(math.cos(b[4])),abs(math.sin(b[4]));ex=b[2]*c+b[3]*q+e;ez=b[2]*q+b[3]*c+e;a0=max(0,int((b[0]-ex-s.x0)/s.c));a1=min(s.nx-1,int((b[0]+ex-s.x0)/s.c));c0=max(0,int((b[1]-ez-s.z0)/s.c));c1=min(s.nz-1,int((b[1]+ez-s.z0)/s.c))
        I=[s.I[s.n[a*s.nz+c0]:s.n[a*s.nz+c1+1]] for a in range(a0,a1+1)];I=np.unique(np.concatenate(I)) if I else np.zeros(0,int);L,H=s.lo[I],s.hi[I]
        return s.k[I[(L[:,0]<b[0]+ex)&(H[:,0]>b[0]-ex)&(L[:,2]<b[1]+ez)&(H[:,2]>b[1]-ez)&(L[:,1]<b[6]+e)&(H[:,1]>b[5]-e)]]
    def front(s,o,d,far):
        """distance to the first solid front face, 1e9 if there is none; what copy it is"""
        v=np.full(len(o),1e9);w=np.full(len(o),-2);t=np.zeros(len(o));A=np.arange(len(o));p=o.copy()
        for _ in range(60):
            i,tf,_a,_b=s.rt.hit(p[A].astype(np.float32),d[A].astype(np.float32));i=i.astype(np.int64);m=(i>=0)&(i<4294967295);A=A[m];i=i[m];t[A]+=tf[m];m=t[A]<far;A=A[m];i=i[m]
            if not len(A): break
            f=((s.N[i]*d[A]).sum(1)<0)&s.S[i];v[A[f]]=t[A[f]];w[A[f]]=s.C[i[f]];A=A[~f];t[A]+=1.5e-3;p[A]=o[A]+d[A]*t[A][:,None]
            if not len(A): break
        return v,w
def loc(T,b):
    c,s=math.cos(b[4]),math.sin(b[4]);x=T[...,0]-b[0];z=T[...,2]-b[1];return np.stack([x*c-z*s,T[...,1],x*s+z*c],-1)
def glob(b,lx,lz):
    c,s=math.cos(b[4]),math.sin(b[4]);return b[0]+lx*c+lz*s,b[1]-lx*s+lz*c
def depth(W,b,step=.16):
    """how deep one looks into a box from its four sides: list of (axis, side, depths[nv,nu], us, vs)"""
    R=[]
    for ax in (0,1):
        for sg in (-1,1):
            ha,hu=(b[2],b[3]) if ax==0 else (b[3],b[2]);nu=max(3,min(60,int(2*hu/step)+1));nv=max(3,min(60,int((b[6]-b[5])/step)+1));u=(np.arange(nu)+.5)/nu*2*hu-hu;v=b[5]+(np.arange(nv)+.5)/nv*(b[6]-b[5]);U,V=np.meshgrid(u,v)
            a=np.full(U.size,sg*(ha+.03));lx,lz=(a,U.ravel()) if ax==0 else (U.ravel(),a);x,z=glob(b,lx,lz);dx,dz=glob([0,0,0,0,b[4]],np.full(1,-sg*1.) if ax==0 else np.zeros(1),np.zeros(1) if ax==0 else np.full(1,-sg*1.));o=np.stack([x,V.ravel(),z],1);d=np.tile([dx[0],0.,dz[0]],(len(o),1));v_,w=W.front(o,d,2*ha+.06);R.append((ax,sg,np.minimum(v_-.03,2*ha+.03).reshape(nv,nu),u,v))
    return R
@nb.njit(parallel=True,cache=True)
def inbody(P,B,skip):
    """is a place inside any box but the one it was made for"""
    r=np.zeros(len(P),np.bool_)
    for i in nb.prange(len(P)):
        for k in range(len(B)):
            if k==skip or P[i,1]<=B[k,6] or P[i,1]>=B[k,7]: continue
            dx=P[i,0]-B[k,0];dz=P[i,2]-B[k,1]
            if abs(dx*B[k,4]-dz*B[k,5])<B[k,2]-.005 and abs(dx*B[k,5]+dz*B[k,4])<B[k,3]-.005: r[i]=True;break
    return r
def rects(Z):
    """equal cells of a map joined to rectangles: (v0,v1,u0,u1,class)"""
    nv,nu=Z.shape;done=np.zeros_like(Z,bool);R=[]
    for v in range(nv):
        for u in range(nu):
            if done[v,u]: continue
            c=Z[v,u];a=u
            while a+1<nu and Z[v,a+1]==c and not done[v,a+1]: a+=1
            b=v
            while b+1<nv and (Z[b+1,u:a+1]==c).all() and not done[b+1,u:a+1].any(): b+=1
            done[v:b+1,u:a+1]=True;R.append((v,b+1,u,a+1,int(c)))
    return R
def face(W,B,i,b,ax,sg,cu,cv,top,deep):
    """map of how far behind a side of a wall the wall can be seen (nan: the side is covered)"""
    ha,hu=(b[2],b[3]) if ax==0 else (b[3],b[2]);y0=max(b[5],-4.);y1=min(b[6],top);nu=max(1,int(round(2*hu/cu)));nv=max(1,int(round((y1-y0)/cv)));U=np.linspace(-hu,hu,nu+1);V=np.linspace(y0,y1,nv+1);D=np.full((3,nv,nu),np.nan)
    dx,dz=glob([0,0,0,0,b[4]],np.full(1,-sg*1.) if ax==0 else np.zeros(1),np.zeros(1) if ax==0 else np.full(1,-sg*1.))
    for q,(fu,fv) in enumerate(((.5,.5),(.2,.25),(.8,.75))):
        u=U[:-1]+(U[1:]-U[:-1])*fu;v=V[:-1]+(V[1:]-V[:-1])*fv;uu,vv=np.meshgrid(u,v);a=np.full(uu.size,sg*(ha+.03));x,z=glob(b,a,uu.ravel()) if ax==0 else glob(b,uu.ravel(),a);o=np.stack([x,vv.ravel(),z],1);t,w=W.front(o,np.tile([dx[0],0.,dz[0]],(len(o),1)),2*ha+deep);c=inbody(o,B,i);t=np.where(c,np.nan,t-.03);D[q]=t.reshape(nv,nu)
    with np.errstate(all='ignore'):
        import warnings;warnings.simplefilter('ignore');return np.nanmedian(D,0),U,V
def cut(W,B,i,b,top,cell=.25,q=.12,least=.2):
    """a wall box with niches, windows or uneven rock -> boxes that end where the wall can be seen"""
    th=0 if b[2]<=b[3] else 1;ha,hu=(b[2],b[3]) if th==0 else (b[3],b[2]);T=2*ha;cu=max(cell,2*hu/46);cv=max(cell,(min(b[6],top)-max(b[5],-4))/26);O=[]
    def add(ax,sg,a0,a1,u0,u1,v0,v1): # from the side sg of the axis: depths a0..a1
        A=(b[2] if ax==0 else b[3]);x0,x1=sorted((sg*(A-a0),sg*(A-a1)));lo,hi=((x0,v0,u0),(x1,v1,u1)) if ax==0 else ((u0,v0,x0),(u1,v1,x1));O.append([*lo,*hi])
    if T<=1.3:
        F=[face(W,B,i,b,th,s,cu,cv,top,2.6) for s in (1,-1)];U,V=F[0][1:];Z=[]
        for d,_,_ in F: Z.append(np.where(np.isnan(d)|(d<least),0,np.minimum(np.round(d/q),99)).astype(int))
        a,c=Z;Tq=T/q;full=a+c;key=a*100+c;hole=full>=Tq-.5;key=np.where(hole,-1,key)
        for v0,v1,u0,u1,k in rects(key):
            if k>=0: x,y=k//100,k%100;add(th,1,x*q if x else 0.,T-(y*q if y else 0.),U[u0],U[u1],V[v0],V[v1])
        # what is seen behind the wall itself (rock that lies further back, a shallow recess that goes through)
        for d,s in ((F[0][0],1),(F[1][0],-1)):
            z=np.where(hole&~np.isnan(d)&(d<T+2.5)&(d>least),np.round(np.nan_to_num(d)/.15),-1).astype(int)
            for v0,v1,u0,u1,k in rects(z):
                if k>=0: add(th,s,k*.15,k*.15+.3,U[u0],U[u1],V[v0],V[v1])
        ch=(key!=0).mean()
    else:
        F={};ch=0
        for ax in (0,1):
            for s in (1,-1): d,U,V=face(W,B,i,b,ax,s,max(cell,2*(b[3] if ax==0 else b[2])/46),cv,top,.5);z=np.where(np.isnan(d)|(d<least),0,np.minimum(np.round(np.nan_to_num(d)/q),99)).astype(int);lim=int(min((b[2] if ax==0 else b[3])*.9,2.2)/q);z=np.minimum(z,lim);F[ax,s]=(z,U,V,z.max()*q);ch=max(ch,(z>0).mean())
        r=lambda ax,s:F[ax,s][3];O.append([-b[2]+r(0,-1),V[0],-b[3]+r(1,-1),b[2]-r(0,1),V[-1],b[3]-r(1,1)])
        for (ax,s),(z,U,V,m) in F.items():
            if m>0:
                for v0,v1,u0,u1,k in rects(z):
                    if k*q<m-1e-6: add(ax,s,k*q,m,U[u0],U[u1],V[v0],V[v1])
    if b[6]>top: O.append([-b[2],top,-b[3],b[2],b[6],b[3]])
    if b[5]<-4: O.append([-b[2],b[5],-b[3],b[2],-4.,b[3]])
    return np.array(O),ch
def place(b,X,mt,fl):
    """boxes in the axes of b -> rows of the file"""
    if not len(X): return np.zeros((0,9))
    cx,cz=(X[:,0]+X[:,3])/2,(X[:,2]+X[:,5])/2;x,z=glob(b,cx,cz);return np.stack([x,z,(X[:,3]-X[:,0])/2,(X[:,5]-X[:,2])/2,np.full(len(X),b[4]),X[:,1],X[:,4],np.broadcast_to(mt,len(X)).astype(float),np.full(len(X),float(fl))],1)
def tightness(W,B9,R,Q,mask,ne=2600,nr=700,seed=1):
    """random views: hits, hits in the air (>.3 m before anything can be seen) and tight hits of every box"""
    h,D=W.h,W.D;H=D('nH').reshape(-1);nx,nz,st,na,nb_,nl=h['nav'];cell=np.where(H>0)[0];r=np.random.default_rng(seed);cell=r.choice(cell,min(ne,len(cell)),replace=False);l=cell//(na*nb_);c=cell%(na*nb_);E=np.stack([nx+(c//nb_+.5)*st,(H[cell].astype(float)-1)/20-3+np.where(r.random(len(cell))<.75,1.6,1.05),nz+(c%nb_+.5)*st],1)
    o=np.repeat(E,nr,0);yaw=r.random(len(o))*2*np.pi;pt=r.normal(0,.16,len(o));d=np.stack([-np.sin(yaw)*np.cos(pt),np.sin(pt),-np.cos(yaw)*np.cos(pt)],1);far=np.full(len(o),60.);ix=np.where(mask)[0];T,w=cast(o,d,B9[ix].copy(),Q,far);w=np.where(w>=0,ix[np.maximum(w,0)],-1);v,wo=W.front(o,d,60.);v=np.minimum(v,60.)
    n=len(B9);hit=w>=0;air=hit&(T<v-.30);return dict(o=o,d=d,T=T,W=w,v=v,wo=wo,tot=np.bincount(w[hit],minlength=n),air=np.bincount(w[air],minlength=n),tight=np.bincount(w[hit&(np.abs(T-v)<.12)],minlength=n),mid=np.bincount(w[hit&(T<v-.12)],minlength=n))
def report(s,W,n,tag):
    hit=s['W']>=0;air=hit&(s['T']<s['v']-.3);mid=hit&(s['T']<s['v']-.12);th=(s['v']<s['T']-.5)&(s['v']<35);print(f"{tag}: boxes {n} hits {hit.sum()} air>.3 {100*air.sum()/hit.sum():.2f}% >.12 {100*mid.sum()/hit.sum():.2f}% seen without body {100*th.mean():.2f}%")
@nb.njit(parallel=True,cache=True)
def inbody_(P,B,sk):
    r=np.zeros(len(P),np.bool_)
    for i in nb.prange(len(P)):
        for k in range(len(B)):
            if k==sk[i] or P[i,1]<=B[k,6] or P[i,1]>=B[k,7]: continue
            dx=P[i,0]-B[k,0];dz=P[i,2]-B[k,1]
            if abs(dx*B[k,4]-dz*B[k,5])<B[k,2]-.005 and abs(dx*B[k,5]+dz*B[k,4])<B[k,3]-.005: r[i]=True;break
    return r
def loose(W,bx,Bb,ks,step=.17):
    """share of the sides of every box that has nothing to be seen within 15 cm (sides covered by others are left out)"""
    O=[];Dd=[];K=[];G=[];Fr=[]
    for k in ks:
        b=bx[k]
        for ax in (0,1):
            for sg in (-1,1):
                ha,hu=(b[2],b[3]) if ax==0 else (b[3],b[2]);y1=min(b[6],b[5]+7 if b[5]>-5 else 7.);y0=max(b[5],-4.);nu=max(3,min(26,int(2*hu/step)+1));nv=max(3,min(22,int((y1-y0)/step)+1));u=(np.arange(nu)+.5)/nu*2*hu-hu;v=y0+(np.arange(nv)+.5)/nv*(y1-y0);U,V=np.meshgrid(u,v);U=U.ravel();a=np.full(U.size,sg*(ha+.03));x,z=glob(b,a,U) if ax==0 else glob(b,U,a);dx,dz=glob([0,0,0,0,b[4]],-sg*1. if ax==0 else 0.,0. if ax==0 else -sg*1.)
                O.append(np.stack([x,V.ravel(),z],1));Dd.append(np.broadcast_to(np.array([dx,0.,dz]),(U.size,3)));K.append(np.full(U.size,k));G.append(np.full(U.size,2*hu*(y1-y0)/U.size));Fr.append(np.full(U.size,2*ha+.06))
    O=np.concatenate(O);Dd=np.concatenate(Dd).copy();K=np.concatenate(K);G=np.concatenate(G);Fr=np.concatenate(Fr);v,_=W.front(O,Dd,4.);c=inbody_(O,Bb,K);e=~c;b=e&(np.minimum(v,Fr+.1)>.33);n=len(bx);t=np.bincount(K[e],weights=G[e],minlength=n);return np.where(t>1e-6,np.bincount(K[b],weights=G[b],minlength=n)/np.maximum(t,1e-9),0),t
_G={}
def _fit(k):
    W,bx=_G['W'],_G['bx'];b=bx[k];t=W.inside(b[[0,1,2,3,4,5,6]]);X,m=fit(loc(W.T[t],b),W.L[t],b[2:4],b[5],b[6],True);return k,place(b,X,m if len(X) else 0,2)
def main(i,out=None):
    import multiprocessing as mp
    t0=time.time();f=f'/home/user/horrer/m/{i}.json';W=World(f);B9,Q,fl,mt,n=boxes(W.h,W.D);bx=W.D('bx').astype(float);S=tightness(W,B9,None,Q,(fl&2)>0);report(S,W,n,f'map {i} before');keep=[];new=[];Bb=B9[:n,:8].copy();print('views',round(time.time()-t0,1))
    Hf=W.D('nH').reshape(-1);nx,nz,st,na,nb_,nl=W.h['nav'];FL=np.where(Hf>0,(Hf.astype(float)-1)/20-3,-99).reshape(nl,na,nb_).max(0);ks=np.where((bx[:,8].astype(int)&2)>0)[0];R,area=loose(W,bx,Bb,ks);print('sides',round(time.time()-t0,1));cuts=[];fits=[]
    for k in range(n):
        b=bx[k]
        if not int(b[8])&2: keep.append(b);continue
        r=R[k];air=S['air'][k]/max(1,S['tot'][k])
        if r<.10 and (air<.10 or S['air'][k]<12): keep.append(b);continue
        L=2*max(b[2],b[3]);H=b[6]-b[5];(cuts if abs(b[4])<1e-6 and (L>3.2 or H>4.5) and r<.75 or b[5]<=-9.9 else fits).append(k)
    for k in list(cuts):
        b=bx[k];i0,i1=int((b[0]-b[2]-nx)/st)-4,int((b[0]+b[2]-nx)/st)+5;j0,j1=int((b[1]-b[3]-nz)/st)-4,int((b[1]+b[3]-nz)/st)+5;a=FL[max(0,i0):max(0,i1),max(0,j0):max(0,j1)];top=max(b[5]+1.5,min(b[6],(a.max() if a.size else 0)+6.));X,ch=cut(W,Bb,k,b,top)
        if len(X)<=1 and ch==0: keep.append(b);cuts.remove(k);continue
        new.append(place(b,X,b[7],2))
    print('cut',len(cuts),'->',sum(map(len,new)),round(time.time()-t0,1));_G.update(W=W,bx=bx);nb.set_num_threads(1);none=0
    with mp.get_context('fork').Pool(4) as P:
        for k,r in P.imap_unordered(_fit,fits,chunksize=8): new.append(r);none+=not len(r)
    th=(S['v']<S['T']-.5)&(S['v']<34)&(S['wo']>=0);u,cn=np.unique(S['wo'][th],return_counts=True);bare=[int(a) for a,c in zip(u,cn) if c>=40];A=W.D('iA').astype(float);mb=0;nb_1=0
    for c in bare:
        t=np.where((W.C==c)&W.S)[0]
        if not len(t): continue
        m=A[c].reshape(3,4)[:,:3];a=math.atan2(m[0,2],m[0,0]);b=np.array([0.,0,0,0,a,0,0]);p=loc(W.T[t],b).reshape(-1,3);lo,hi=p.min(0),p.max(0);y0=max(lo[1],-6.);y1=min(hi[1],14.)
        if y1<=y0+.05: continue
        cx,cz=glob(b,(lo[0]+hi[0])/2,(lo[2]+hi[2])/2);b=np.array([cx,cz,(hi[0]-lo[0])/2,(hi[2]-lo[2])/2,a,y0,y1]);big=max(b[2],b[3])>6;X,mm=fit(loc(W.T[t],b),W.L[t],b[2:4],y0,y1,True,.17 if not big else .5,18 if not big else 70);new.append(place(b,X,mm if len(X) else 0,6 if big else 2));mb+=len(X);nb_1+=1
    print('bare things',nb_1,'boxes',mb,round(time.time()-t0,1))
    for k in cuts+fits:
        q=bx[k].copy();q[8]=int(q[8])&~2
        if q[8]: keep.append(q)
    N=np.concatenate(new) if new else np.zeros((0,9));N[:,[0,1,2,3,5,6]]=np.round(N[:,[0,1,2,3,5,6]]*64)/64;N[:,2:4]=np.maximum(N[:,2:4],1/64);N[:,6]=np.maximum(N[:,6],N[:,5]+1/64);o=np.concatenate([np.array(keep),N]);print('fitted',len(fits),'empty',none,'made',len(N),'boxes, all',len(o),'time',round(time.time()-t0,1));return W,o,S
def table(W,b):
    n=len(b);r=W.D('rp').astype(float);B=np.zeros((n+len(r),9));B[:n,:4]=b[:,:4];B[:n,4]=np.cos(b[:,4]);B[:n,5]=np.sin(b[:,4]);B[:n,6:8]=b[:,5:7];B0,Q,_,_,n0=boxes(W.h,W.D);B[n:]=B0[n0:];return B,Q,np.concatenate([b[:,8].astype(int),np.full(len(r),3)]),n
if __name__=='__main__':
    i=int(sys.argv[1]);t0=time.time();W,b,S=main(i);nb.set_num_threads(4);B,Q,fl,n=table(W,b);S2=tightness(W,B,None,Q,(fl&2)>0,2600,700,2);report(S2,W,n,f'map {i} after');T=S2['tot'][:n];g=S2['tight'][:n]/np.maximum(T,1);k=(T>=5)&(g<.55);b[k,8]=b[k,8].astype(int)|4;print('without marks',int(k.sum()),'hits on them',round(100*T[k].sum()/T.sum(),2),'% time',round(time.time()-t0,1));np.save(f'../qk/fit{i}.npy',b)
    a=S2['air'][:n]
    for j in np.argsort(-a)[:8]: print(int(a[j]),int(T[j]),np.round(b[j],2).tolist())
    if 'write' in sys.argv: import fitput;fitput.put(i,b)
