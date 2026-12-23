"""Distance-field modelling: smooth shapes on a grid -> triangle mesh. Units: metres, y up, the agent looks to -z."""
import numpy as np
from skimage.measure import marching_cubes
f32=np.float32
def V(*a): return np.array(a,f32)
def ln(p): return np.sqrt((p*p).sum(-1))
def smin(a,b,k): h=np.clip(k-np.abs(a-b),0,None)/k;return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
    X=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Y=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Z=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]);return (Z@Y@X).astype(f32)
def look(d,up=(0,1,0)):
    """columns: right, up, along"""
    d=np.array(d,float);d/=np.linalg.norm(d);r=np.cross(up,d);r/=np.linalg.norm(r);u=np.cross(d,r);return np.stack([r,u,d],1).astype(f32)
def sph(p,c,r): return ln(p-V(*c))-r
def ell(p,c,r,R=None):
    q=p-V(*c)
    if R is not None: q=q@R
    r=V(*r);k0=ln(q/r);k1=ln(q/(r*r));return k0*(k0-1)/np.maximum(k1,1e-6)
def cap(p,a,b,r0,r1=None):
    r1=r0 if r1 is None else r1;a=V(*a);b=V(*b);d=b-a;t=np.clip(((p-a)@d)/float(d@d),0,1);return ln(p-a-t[...,None]*d)-(r0+(r1-r0)*t)
def ecap(p,a,b,ra,rb,R):
    """capsule with an elliptic section: ra,rb=(w,h) at the ends, R columns = across, up, along"""
    a=V(*a);b=V(*b);d=b-a;t=np.clip(((p-a)@d)/float(d@d),0,1);q=(p-a-t[...,None]*d)@R;w=ra[0]+(rb[0]-ra[0])*t;h=ra[1]+(rb[1]-ra[1])*t;m=np.minimum(w,h)
    r=np.stack([w,h,m],-1);k0=ln(q/r);k1=ln(q/(r*r));return k0*(k0-1)/np.maximum(k1,1e-6)
def box(p,c,h,R=None,r=0.):
    q=p-V(*c)
    if R is not None: q=q@R
    q=np.abs(q)-(V(*h)-r);return ln(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def box2(x,y,w,h,r): qx=np.abs(x)-(w-r);qy=np.abs(y)-(h-r);return np.sqrt(np.maximum(qx,0)**2+np.maximum(qy,0)**2)+np.minimum(np.maximum(qx,qy),0)-r
def cyl(p,a,b,r,rd=0.):
    a=V(*a);b=V(*b);d=b-a;L=float(np.sqrt(d@d));n=d/L;t=(p-a)@n;s=ln(p-a-t[...,None]*n)-(r-rd);u=np.abs(t-L/2)-(L/2-rd);return np.sqrt(np.maximum(s,0)**2+np.maximum(u,0)**2)+np.minimum(np.maximum(s,u),0)-rd
def torus(p,c,R0,r,ax=1):
    q=p-V(*c);o=[i for i in range(3) if i!=ax];return np.sqrt((np.sqrt(q[...,o[0]]**2+q[...,o[1]]**2)-R0)**2+q[...,ax]**2)-r
def pchip(xs,ys):
    from scipy.interpolate import PchipInterpolator;return PchipInterpolator(np.array(xs,float),np.array(ys,float),axis=0,extrapolate=True)
class Tube:
    """a limb: points of the axis with radii to four sides (left, right, front, back); right and front directions are given by a frame"""
    def __init__(s,pts,rad,fwd=(0,0,-1),n=120,ex=2.):
        pts=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];s.L=t[-1];T=np.linspace(0,s.L,n);s.T=T;s.C=pchip(t,pts)(T);s.R=np.maximum(pchip(t,np.array(rad,float))(T),1e-4)
        D=np.gradient(s.C,T,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True);F=np.array(fwd,float)[None]-(D@np.array(fwd,float))[:,None]*D;F/=np.linalg.norm(F,axis=1,keepdims=True);s.D=D;s.F=F;s.X=np.cross(D,F);s.t=t;s.ex=ex
        if s.X[0,0]<0: s.X=-s.X
    def near(s,p):
        from scipy.spatial import cKDTree
        sh=p.shape[:-1];q=p.reshape(-1,3);_,i=cKDTree(s.C).query(q,workers=-1);d=q-s.C[i];a=(d*s.D[i]).sum(1);t=s.T[i]+a;return q,np.clip(t,0,s.L),np.maximum(np.maximum(-t,t-s.L),0),sh
    def at(s,A,t): 
        x=t/s.L*(len(s.T)-1);i=np.clip(x.astype(int),0,len(s.T)-2);f=(x-i)[:,None];return A[i]*(1-f)+A[i+1]*f
    def ev(s,p,off=0.):
        """distance, angle (0 front, + to the right), place along the axis"""
        q,t,ov,sh=s.near(p);C=s.at(s.C,t);D=s.at(s.D,t);F=s.at(s.F,t);X=s.at(s.X,t);R=s.at(s.R,t)+off;d=q-C;x=(d*X).sum(1);f=(d*F).sum(1);a=(d*D).sum(1)
        w=np.where(x>0,R[:,1],R[:,0]);h=np.where(f>0,R[:,2],R[:,3]);e=s.ex;k=((np.abs(x)/w)**e+(np.abs(f)/h)**e)**(1/e);rr=np.sqrt(x*x+f*f);sd=np.where(k>1e-5,rr*(1-1/np.maximum(k,1e-5)),-np.minimum(w,h));sd=np.maximum(sd,-np.minimum(w,h))
        sd=np.where(ov>0,np.where(sd>0,np.sqrt(np.maximum(sd,0)**2+ov*ov),np.maximum(ov,sd)),sd)
        return sd.reshape(sh).astype(f32),np.arctan2(x,f).reshape(sh).astype(f32),t.reshape(sh).astype(f32)
    def __call__(s,p,off=0.): return s.ev(p,off)[0]
def grid(lo,hi,h):
    ax=[np.arange(l,u+h,h,dtype=f32) for l,u in zip(lo,hi)];return ax
def field(f,lo,hi,h,ch=48):
    """values of f on the grid; far blocks are skipped"""
    ax=grid(lo,hi,h);n=[len(a) for a in ax];D=np.full(n,1e3,f32);R=ch*h*.5*3**.5+h*2
    for i in range(0,n[0],ch):
        for j in range(0,n[1],ch):
            C=[];K=[]
            for k in range(0,n[2],ch): K.append(k)
            for k in K:
                a,b,c=ax[0][i:i+ch],ax[1][j:j+ch],ax[2][k:k+ch];m=np.array([[a.mean(),b.mean(),c.mean()]],f32);d=float(f(m)[0])
                if abs(d)>R*1.6: D[i:i+ch,j:j+ch,k:k+ch]=np.sign(d);continue
                P=np.stack(np.meshgrid(a,b,c,indexing='ij'),-1);D[i:i+ch,j:j+ch,k:k+ch]=f(P)
    return D,ax
def mesh(f,lo,hi,h,nrm=True,ch=48):
    D,ax=field(f,lo,hi,h,ch)
    for a in range(3):
        for i in (0,-1): q=[slice(None)]*3;q[a]=i;D[tuple(q)]=np.maximum(D[tuple(q)],h*.02)
    if D.min()>=0 or D.max()<=0: raise ValueError('empty %g %g'%(D.min(),D.max()))
    v,F,_,_=marching_cubes(D,0.);v=(v*h+np.array([a[0] for a in ax])).astype(f32);F=F[:,::-1].copy()
    # drop needles, face the triangles outwards
    a=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);
    if (a*v[F].mean(1)).sum()<0: F=F[:,::-1].copy()
    if nrm: return v,F.astype(np.int64),grad(f,v,h*.6)
    return v,F.astype(np.int64)
def grad(f,v,e=.001):
    o=[]
    for i in range(3):
        d=np.zeros(3,f32);d[i]=e;o.append(f(v+d)-f(v-d))
    n=np.stack(o,1);return n/np.maximum(ln(n),1e-9)[:,None]
def vnorm(v,F):
    n=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);o=np.zeros_like(v)
    for i in range(3): np.add.at(o,F[:,i],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-12)
def join(L):
    v=[];F=[];n=0
    for a in L: v.append(a[0]);F.append(a[1]+n);n+=len(a[0])
    return np.concatenate(v),np.concatenate(F)
