"""Small modelling kit: sweeps, plates, blades; smooth normals by angle."""
import numpy as np,math
class M:
    def __init__(s): s.V=[];s.F=[];s.G=[];s.g=0
    def part(s): s.g+=1;return s
    def add(s,V,F):
        o=sum(len(v) for v in s.V);V=np.asarray(V,float);F=np.asarray(F,int);s.V.append(V);s.F.append(F+o);s.G.append(np.full(len(F),s.g));return s
    def get(s): return np.vstack(s.V),np.vstack(s.F),np.concatenate(s.G)
def ring(cx,cy,cz,ry,rz,n=20,e=2.,a0=0.):
    """superellipse in the y-z plane"""
    t=np.arange(n)/n*2*np.pi+a0;c,q=np.cos(t),np.sin(t);return np.stack([np.full(n,cx),cy+ry*np.sign(c)*np.abs(c)**(2/e),cz+rz*np.sign(q)*np.abs(q)**(2/e)],1)
def loft(m,R,cap0=True,cap1=True):
    """skin over rings with the same number of points"""
    n=len(R[0]);V=np.vstack(R);F=[]
    for i in range(len(R)-1):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    k=len(V);ex=[]
    if cap0: ex.append(R[0].mean(0));F+=[(k,(j+1)%n,j) for j in range(n)];k+=1
    if cap1: ex.append(R[-1].mean(0));o=(len(R)-1)*n;F+=[(k,o+j,o+(j+1)%n) for j in range(n)]
    return m.add(np.vstack([V]+([np.array(ex)] if ex else [])),F)
def plate(m,pts,z0,z1,bev=.0,holes=()):
    """flat shape in the x-y plane with thickness and chamfered rims"""
    from shapely.geometry import Polygon;import shapely
    P=Polygon(pts,holes)
    import trimesh
    def tri(p):
        v,f=trimesh.creation.triangulate_polygon(p,engine='earcut');return v,f
    if bev>0:
        I=P.buffer(-bev,join_style=2)
    else: I=P
    for s,z in ((1,z1),(-1,z0)):
        v,f=tri(I);f=np.asarray(f);a=v[f];d1_,d2_=a[:,1]-a[:,0],a[:,2]-a[:,0];q=d1_[:,0]*d2_[:,1]-d1_[:,1]*d2_[:,0];f=np.where((q*s>0)[:,None],f,f[:,::-1]);m.add(np.column_stack([v,np.full(len(v),z)]),f)
    def wall(p,zlo,zhi,p2=None):
        for ri,r in enumerate([p.exterior]+list(p.interiors)):
            c=np.array(r.coords)[:-1];n=len(c);A=Polygon(c).exterior.is_ccw;V=np.vstack([np.column_stack([c,np.full(n,zlo)]),np.column_stack([c,np.full(n,zhi)])]);F=[]
            for j in range(n):
                a,b=j,(j+1)%n;q=[(a,b,b+n),(a,b+n,a+n)]
                ccw=A if ri==0 else not A
                F+=q if ccw else [t[::-1] for t in q]
            m.add(V,F)
    if bev>0:
        wall(P,z0+bev,z1-bev)
        for s,z,zz in ((1,z1,z1-bev),(-1,z0,z0+bev)):
            for ri,r in enumerate([P.exterior]+list(P.interiors)):
                c=np.array(r.coords)[:-1];n=len(c);A=Polygon(c).exterior.is_ccw;sgn=1 if (A==(ri==0)) else -1
                # inner offset of every corner along the bisector
                d1=np.roll(c,-1,0)-c;d1/=np.maximum(np.linalg.norm(d1,axis=1,keepdims=True),1e-9);d0=np.roll(d1,1,0);n1=np.stack([-d1[:,1],d1[:,0]],1)*sgn;n0=np.stack([-d0[:,1],d0[:,0]],1)*sgn;b=n0+n1;l=np.maximum((b*n1).sum(1),.35);ci=c+b/l[:,None]*bev
                V=np.vstack([np.column_stack([c,np.full(n,zz)]),np.column_stack([ci,np.full(n,z)])]);F=[]
                for j in range(n):
                    a,b_=j,(j+1)%n;q=[(a,b_,b_+n),(a,b_+n,a+n)];F+=q if (sgn*s>0) else [t[::-1] for t in q]
                m.add(V,F)
    else: wall(P,z0,z1)
    return m
def smooth(V,F,deg=38,tol=1e-5):
    """split the corners: faces that meet at a small angle share a normal"""
    q=np.round(V/tol).astype(np.int64);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);W=V[f];F=inv[F];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);F=F[ok]
    a=W[F];n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);ar=np.linalg.norm(n,axis=1);k=ar>1e-13;F=F[k];a=a[k];n=n[k]/ar[k,None];kk=np.nonzero(ok)[0][k]
    ang=np.zeros((len(F),3))
    for i in range(3): u=a[:,(i+1)%3]-a[:,i];v=a[:,(i+2)%3]-a[:,i];ang[:,i]=np.arccos(np.clip((u*v).sum(1)/np.maximum(np.linalg.norm(u,axis=1)*np.linalg.norm(v,axis=1),1e-14),-1,1))
    cv=F.reshape(-1);cf=np.repeat(np.arange(len(F)),3);w=ang.reshape(-1);o=np.argsort(cv,kind='stable');st=np.r_[0,np.nonzero(np.diff(cv[o]))[0]+1,len(o)];cs=math.cos(math.radians(deg));N=np.zeros((len(cv),3))
    for s,e in zip(st[:-1],st[1:]): c=o[s:e];nn=n[cf[c]];d=(nn@nn.T)>cs;r=(d*w[c][None,:])@nn;N[c]=r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-9)
    P=W[cv];key=np.concatenate([np.round(P/tol),np.round(N*50)],1);_,f2,i2=np.unique(key,axis=0,return_index=True,return_inverse=True);return P[f2],N[f2],i2.reshape(-1,3),kk
def curve(p,n):
    """Catmull-Rom through the points"""
    P=np.array(p,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[];k=len(P)-3
    for q in np.linspace(0,k-1e-9,n): i=int(q)+1;t=q-int(q);a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def tube(m,p0,p1,r,n=14,r1=None,cap=True):
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;d/=np.linalg.norm(d);u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]);u/=np.linalg.norm(u);v=np.cross(d,u);t=np.arange(n)/n*2*np.pi;r1=r if r1 is None else r1
    R=[p0+(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)*r,p1+(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)*r1];return loft(m,R,cap,cap)
