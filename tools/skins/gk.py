"""Kit for weapons built by code. Metres; x forward, y up, z to the right hand side; the bore is y=0. Every call makes its own part of a class:
P Q paint, A accent, M dark metal, B bright metal, K black polymer, R rubber, G glass."""
import numpy as np,math,sys
from hawk import H,lathe,tri,smoothw
from msh import loft,curve
from shapely.geometry import Polygon,box as sbox
from shapely.geometry.polygon import orient
A_=np.array
def nrm(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def area2(c): x,y=c[:,0],c[:,1];return (x*np.roll(y,-1)-np.roll(x,-1)*y).sum()
def rnd(P,k=4,r0=0.):
    """outline with round corners: points (x,y) or (x,y,r)"""
    P=[(p[0],p[1],p[2] if len(p)>2 else r0) for p in P];n=len(P);O=[]
    for i in range(n):
        a,b,c=(A_(P[j%n][:2],float) for j in (i-1,i,i+1));r=P[i][2];u,v=a-b,c-b;lu,lv=np.linalg.norm(u),np.linalg.norm(v)
        if min(lu,lv)<1e-9: continue
        u/=lu;v/=lv;th=math.acos(np.clip(u@v,-1,1))
        if r<=0 or th>math.pi-.03 or th<.02: O.append(b);continue
        t=min(r/math.tan(th/2),lu*.495,lv*.495);rr=t*math.tan(th/2);w=nrm(u+v);ce=b+w*(rr/math.sin(th/2));p0,p1=b+u*t-ce,b+v*t-ce;a0,a1=math.atan2(p0[1],p0[0]),math.atan2(p1[1],p1[0]);d=(a1-a0+math.pi)%(2*math.pi)-math.pi
        q=max(1,int(round(k*abs(d)/(math.pi/2)+.35)))
        for j in range(q+1): g=a0+d*j/q;O.append(ce+rr*A_([math.cos(g),math.sin(g)]))
    O=A_(O);keep=np.linalg.norm(O-np.roll(O,1,0),axis=1)>1e-6;return O[keep]
def bis(c):
    """direction to the left of the way at every corner, long enough to move both edges by one"""
    d1=nrm(np.roll(c,-1,0)-c);d0=np.roll(d1,1,0);n1=np.stack([-d1[:,1],d1[:,0]],1);n0=np.stack([-d0[:,1],d0[:,0]],1);b=n0+n1;l=np.maximum((b*n1).sum(1),.42);return b/l[:,None]
def inset(c,d):
    """ring moved to its left by d; where round corners are smaller than d the points gather in the corner instead of making a loop"""
    if d==0: return c
    q=c+bis(c)*d;e0=np.roll(c,-1,0)-c;e1=np.roll(q,-1,0)-q
    if ((e0*e1).sum(1)>=-1e-15).all() and Polygon(dedup(q)).is_valid: return q
    from shapely.geometry import Point,LineString
    sg=1 if area2(c)>0 else -1;B=Polygon(c).buffer(-d*sg,join_style=2,mitre_limit=2.5)
    if B.is_empty: return q
    if hasattr(B,'geoms'): B=max(B.geoms,key=lambda g:g.area)
    X=A_(B.exterior.coords);X=X if (area2(X[:-1])>0)==(sg>0) else X[::-1];L=LineString(X);T=L.length;k=int(np.argmax(np.linalg.norm(e0,axis=1)));n=len(q);w=[L.project(Point(q[(k+1+i)%n])) for i in range(n)];t=[0.]
    # the way along the ring never turns back
    for a,b in zip(w,w[1:]): t.append(t[-1]+(b-a+T/2)%T-T/2)
    t=np.minimum(np.maximum.accumulate(t),T);o=np.empty_like(q)
    for i in range(n): g=L.interpolate((w[0]+t[i])%T);o[(k+1+i)%n]=(g.x,g.y)
    return o
def dedup(o):
    o=A_(o);k=np.linalg.norm(o-np.roll(o,1,0),axis=1)>1e-7;return o[k]
def cap(m,o,hs,z,s,ax,f):
    P=Polygon(dedup(o),[dedup(h) for h in hs])
    if not P.is_valid: P=P.buffer(0);P=max(P.geoms,key=lambda g:g.area) if hasattr(P,'geoms') else P
    v,t=tri(P);t=np.asarray(t);a=v[t];q=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]);t=np.where((q*s>0)[:,None],t,t[:,::-1]);m.add(put(np.column_stack([v,np.full(len(v),z)]),ax,f),t)
def put(V,ax,f=None):
    """shape in (a,b,c) to the world: ax 'z' = side view, 'y' = seen from above (x,z,y), 'x' = section (z,y,x)"""
    if ax=='y': V=V[:,[0,2,1]]
    elif ax=='x': V=V[:,[2,1,0]]
    return f(V) if f else V
def wall(m,c,lv,ax,f):
    n=len(c);V=np.vstack([np.column_stack([inset(c,d),np.full(n,z)]) for d,z in lv]);F=[]
    for i in range(len(lv)-1):
        for j in range(n): a,q=i*n+j,i*n+(j+1)%n;F+=[(a,q,q+n),(a,q+n,a+n)]
    m.add(put(V,ax,f),F)
def rp(m,c,P,z0,z1,r=.002,n=2,H=(),pk=(),ax='z',f=None):
    """plate with round rims. H = through holes, pk = pockets (outline, side +1/-1, depth[, rim])"""
    m.part(c);z0,z1=min(z0,z1),max(z0,z1);c0=A_(P,float)[:,:2];c0=c0 if area2(c0)>0 else c0[::-1];hs=[A_(h,float)[:,:2] for h in H];hs=[h[::-1] if area2(h)>0 else h for h in hs];r=min(r,(z1-z0)*.499)
    st=[(r*(1-math.cos(a)),r*(1-math.sin(a))) for a in np.linspace(0,math.pi/2,n+1)] if r>0 else [(0,0)];lv=[(d,z0+h) for d,h in st[::-1]]+[(d,z1-h) for d,h in st]
    for q in [c0]+hs: wall(m,q,lv,ax,f)
    pq=[]
    for p in pk:
        q=A_(p[0],float)[:,:2];q=q[::-1] if area2(q)>0 else q;pq.append((q,p[1],p[2],p[3] if len(p)>3 else min(.0006,p[2]*.4)))
    for s,z in ((1,z1),(-1,z0)):
        L=[(q,d,e) for q,ss,d,e in pq if ss==s];cap(m,inset(c0,r),[inset(h,r) for h in hs]+[inset(q,e) for q,d,e in L],z,s,ax,f)
        for q,d,e in L:
            lv2=[(0,z-d),(0,z-e),(e,z)] if s>0 else [(e,z),(0,z+e),(0,z+d)];wall(m,q,lv2,ax,f);cap(m,q,[],z-s*d,s,ax,f)
    return m
def bx(m,c,x0,x1,y0,y1,z0,z1,r=.0015,n=1,cr=0.,k=3,**q): return rp(m,c,rnd([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],k,cr),z0,z1,r,n,**q)
def rrs(hy,hz,r,k=3,cy=0.,cz=0.,e=None):
    """rounded rectangle (y,z), always 4(k+1) points from the top right round to the left"""
    O=[];r=min(r,hy*.999,hz*.999)
    for sy,sz,a0 in ((1,1,0.),(-1,1,90.),(-1,-1,180.),(1,-1,270.)):
        for j in range(k+1): a=math.radians(a0+90*j/k);O.append((cy+sy*(hy-r)+r*math.cos(a),cz+sz*(hz-r)+r*math.sin(a)))
    return A_(O)
def sl(hy,hz,e,k=20,cy=0.,cz=0.):
    t=np.arange(k)/k*2*np.pi;c,q=np.cos(t),np.sin(t);return np.stack([cy+hy*np.sign(c)*np.abs(c)**(2/e),cz+hz*np.sign(q)*np.abs(q)**(2/e)],1)
def ends(L,e,n=2):
    """round the ends of a list of stations (pos,section): the first and the last shrink"""
    if e<=0: return L
    def sh(p,S,s):
        c=S.mean(0);h=np.abs(S-c).max(0);o=[]
        for a in np.linspace(0,math.pi/2,n+1)[1:]: d=e*(1-math.cos(a));o.append((p+s*e*math.sin(a),c+(S-c)*(1-d/h)))
        return o
    a,b=L[0],L[-1];sg=1 if b[0]>a[0] else -1;x0,x1=a[0]+sg*e,b[0]-sg*e;return [*sh(x0,a[1],-sg)[::-1],(x0,a[1]),*L[1:-1],(x1,b[1]),*sh(x1,b[1],sg)]
def lf(m,c,L,e=0.,n=2,caps=(True,True)):
    """body along x: L = [(x,section (y,z))…] with equal numbers of points"""
    m.part(c);return loft(m,[np.column_stack([np.full(len(S),x),S]) for x,S in ends([(x,A_(S,float)) for x,S in L],e,n)],*caps)
def lfy(m,c,L,e=0.,n=2,tilt=0.,caps=(True,True)):
    """body along a leaning axis (grips, magazines): L = [(x,y,hx,hz,r)…]; tilt = lean of the sections"""
    m.part(c);k=3;t=math.radians(tilt);R=[]
    L=[tuple(q)+((.4*min(q[2],q[3]),) if len(q)<5 else ()) for q in L]
    def rg(x,y,hx,hz,r): S=rrs(hx,hz,r,k);return np.column_stack([x+S[:,0]*math.cos(t),y+S[:,0]*math.sin(t),S[:,1]])
    if e>0:
        def sh(q,p):
            d=nrm(A_(q[:2])-A_(p[:2]));o=[]
            for a in np.linspace(0,math.pi/2,n+1)[1:]: g=e*(1-math.cos(a));w=e*math.sin(a);o.append((q[0]-d[0]*e+d[0]*w,q[1]-d[1]*e+d[1]*w,q[2]-g,q[3]-g,max(q[4]-g*.4,.0004)))
            return [(q[0]-d[0]*e,q[1]-d[1]*e,*q[2:])]+o
        L=sh(L[0],L[1])[::-1]+L[1:-1]+sh(L[-1],L[-2])
    return loft(m,[rg(*q) for q in L],*caps)
def sw(m,c,path,sec,closed=False,caps=True,up=None):
    """a section (n,z) led along a way in the side view (or any way in space when it has three numbers)"""
    m.part(c);P=A_(path,float);S=A_(sec,float)
    if P.shape[1]==2: P=np.column_stack([P,np.zeros(len(P))])
    n=len(P);d=nrm(np.roll(P,-1,0)-P);d0=np.roll(d,1,0)
    if not closed: d[-1]=d[-2];d0[0]=d[0]
    T=nrm(d+d0);R=[];N=None
    for i in range(n):
        if up is None and np.abs(P[:,2]-P[0,2]).max()<1e-9: U=A_([0,0,1.]);N=A_([-T[i,1],T[i,0],0])
        else:
            if N is None: a=A_(up if up is not None else [0,1.,0],float);N=nrm(a-T[i]*(a@T[i]))
            else: N=nrm(N-T[i]*(N@T[i]))
            U=np.cross(T[i],N)
        w=nrm(d[i]-d0[i]) if np.linalg.norm(d[i]-d0[i])>1e-6 else None;co=max((T[i]@d[i]),.35);Q=P[i]+S[:,:1]*N+S[:,1:2]*U
        if w is not None: g=((Q-P[i])@w);Q=Q+g[:,None]*w*(1/co-1)
        R.append(Q)
    if closed: R.append(R[0])
    return loft(m,R,caps and not closed,caps and not closed)
def circ(r,k=10,e=1.): t=np.arange(k)/k*2*np.pi;return np.stack([r*np.cos(t),r*e*np.sin(t)],1)
def lx(m,c,p,cy=0.,cz=0.,n=28): m.part(c);return lathe(m,p,cy,cz,n,'x')
def ly(m,c,x,z,p,n=20): m.part(c);return lathe(m,p,x,z,n,'y')
def lz(m,c,x,y,p,n=20): m.part(c);return lathe(m,p,x,y,n,'z')
def pin(m,c,x,y,z,s,r=.0032,h=.0010,k=12):
    """head of a pin or a screw with a hollow, s = side"""
    m.part(c);return lathe(m,[(z-s*.0004,r),(z+s*h*.6,r),(z+s*h,r*.80),(z+s*h,r*.48),(z+s*h*.25,r*.42)],x,y,k,'z')
def pins(m,c,L,z,r=.0032,h=.0010,k=12):
    for x,y in L:
        for s in (-1,1): pin(m,c,x,y,s*z,s,r,h,k)
def shell(m,c,sec,x0,x1,holes=(),th=.003,f=None,ns=None):
    """thin body with a constant section (y,z) and windows: a window = outline (x, s) with s in metres along the section from its first point"""
    m.part(c);S=A_(sec,float);S=S if area2(S)>0 else S[::-1];n=len(S);d=np.linalg.norm(np.roll(S,-1,0)-S,axis=1);a=np.r_[0,np.cumsum(d)];L=a[-1];I=S+bis(S)*th;HS=[Polygon(A_(h,float)[:,:2]).buffer(0) for h in holes]
    def mp(x,s,G):
        s=np.mod(s,L);i=np.clip(np.searchsorted(a,s+1e-12,side='right')-1,0,n-1);t=((s-a[i])/d[i])[:,None];return np.column_stack([x,G[i]*(1-t)+G[(i+1)%n]*t])
    al=[]
    for h in HS:
        for o in (-L,0,L):
            q=Polygon([(x,s+o) for x,s in h.exterior.coords]);
            if q.bounds[3]>0 and q.bounds[1]<L: al.append(q)
    from shapely.ops import unary_union
    U=unary_union(al) if al else None
    for i in range(n):
        R=sbox(x0,a[i],x1,a[i+1]);R=R.difference(U) if U is not None else R
        for g in (R.geoms if hasattr(R,'geoms') else [R]):
            if g.geom_type!='Polygon' or g.area<1e-12: continue
            v,t=tri(g);t=np.asarray(t);w=(v[:,1]-a[i])/d[i];w=w[:,None];P=np.column_stack([v[:,0],S[i]*(1-w)+S[(i+1)%n]*w]);Q=np.column_stack([v[:,0],I[i]*(1-w)+I[(i+1)%n]*w]);e=P[t];nn=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);o=A_([0,*(-bis(S)[i]-bis(S)[(i+1)%n])]);ok=(nn@o)>0;t=np.where(ok[:,None],t,t[:,::-1])
            m.add(f(P) if f else P,t);m.add(f(Q) if f else Q,t[:,::-1])
    for h in HS:
        c_=A_(orient(h,1.).exterior.coords)[:-1];O=[]
        for j in range(len(c_)):
            p,q=c_[j],c_[(j+1)%len(c_)];O.append(p);cr=[]
            for o in (-L,0,L):
                for b in a[:-1]:
                    b=b+o
                    if (p[1]-b)*(q[1]-b)<-1e-14: cr.append((b-p[1])/(q[1]-p[1]))
            for t in sorted(cr): O.append(p+(q-p)*t)
        O=A_(O);k=len(O);V=np.vstack([mp(O[:,0],O[:,1],S),mp(O[:,0],O[:,1],I)]);F=[]
        for j in range(k): p,q=j,(j+1)%k;F+=[(p,q,q+k),(p,q+k,p+k)]
        # the wall of a window looks to its middle
        F=A_(F);e=V[F];nn=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);ce=mp(A_([h.centroid.x]),A_([h.centroid.y]),S)[0];F=F if ((ce-e.mean(1))*nn).sum()>0 else F[:,::-1];m.add(f(V) if f else V,F)
    for x,s in ((x0,-1),(x1,1)):
        V=np.vstack([np.column_stack([np.full(n,x),S]),np.column_stack([np.full(n,x),I])]);F=[]
        for j in range(n): p,q=j,(j+1)%n;F+=[(p,q,q+n),(p,q+n,p+n)]
        F=A_(F);e=V[F];nn=np.cross(e[:,1]-e[:,0],e[:,2]-e[:,0]);F=F if nn[:,0].sum()*s>0 else F[:,::-1];m.add(f(V) if f else V,F)
    return m
def sat(sec,y,z):
    """how far along the section the nearest point to (y,z) lies"""
    S=A_(sec,float);S=S if area2(S)>0 else S[::-1];E=np.roll(S,-1,0)-S;d=np.linalg.norm(E,axis=1);a=np.r_[0,np.cumsum(d)];t=np.clip(((A_([y,z])-S)*E).sum(1)/np.maximum(d*d,1e-18),0,1);q=np.linalg.norm(S+E*t[:,None]-A_([y,z]),axis=1);i=int(np.argmin(q));return a[i]+t[i]*d[i]
def oval(cx,cy,hx,hy,k=6):
    """long hole with round ends"""
    r=min(hx,hy);O=[]
    for j in range(4*k):
        t=(j+.5)/(4*k)*2*math.pi;c,s=math.cos(t),math.sin(t);O.append((cx+np.sign(c)*(hx-r)+r*c,cy+np.sign(s)*(hy-r)+r*s))
    return O
def para(cx,cy,hx,hy,sh=0.,r=.001,k=2): return rnd([(cx-hx-sh,cy-hy),(cx+hx-sh,cy-hy),(cx+hx+sh,cy+hy),(cx-hx+sh,cy+hy)],k,r)
def rail(m,x0,x1,y,c='M',w=.0106,h=.0092,p=.0100,base=True):
    """mounting rail with teeth, y = its underside"""
    k=w/.0106
    if base: m.part(c);S=A_([(y,-.0092*k),(y,.0092*k),(y+h-.0050,.0076*k),(y+h-.0050,-.0076*k)]);loft(m,[np.column_stack([np.full(4,x),S]) for x in (x0,x1)])
    T=A_([(y+h-.0054,-.0076*k),(y+h-.0054,.0076*k),(y+h-.0030,.0106*k),(y+h-.0018,.0106*k),(y+h,.0088*k),(y+h,-.0088*k),(y+h-.0018,-.0106*k),(y+h-.0030,-.0106*k)]);n=max(1,int((x1-x0-.0010)/p));o=(x1-x0-(n-1)*p-.0052)/2
    for i in range(n): m.part(c);x=x0+o+i*p;loft(m,[np.column_stack([np.full(8,q),T]) for q in (x,x+.0052)])
    return m
def load(k,fn,deg=50):
    """a finished model in the frame of wlib"""
    m=fn();V,F,G=m.get()
    for g in np.unique(G):
        q=G==g;a=V[F[q]]-V[F[q]].reshape(-1,3).mean(0)
        if np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()<0: F[q]=F[q][:,::-1]
    P,N,I,kk=smoothw(V,F,deg);u=np.unique(I);lo,hi=P[u].min(0),P[u].max(0);L=hi[0]-lo[0];Q=(P-A_([lo[0],lo[1],(lo[2]+hi[2])/2]))/L
    return dict(k=k,P=Q,N=N,U=np.zeros((len(P),2)),I=I,mi=np.zeros(len(I),int),T=[None],size=(hi-lo)/L,raw=P,rawN=N,part=G[kk],pc=m.C,lo=lo,hi=hi)
def lw(m,c,L,e=2.4,k=20,caps=(True,True),rd=0.):
    """body led along a way in the side view: L = [(x,y,half height,half width)…], the sections stand square to the way"""
    m.part(c);P=A_([q[:2] for q in L],float);d=nrm(np.vstack([P[1]-P[0],P[2:]-P[:-2],P[-1]-P[-2]]));R=[]
    def rg(p,t,hn,hz): S=sl(hn,hz,e,k);N=A_([-t[1],t[0]]);return np.column_stack([p[0]+N[0]*S[:,0],p[1]+N[1]*S[:,0],S[:,1]])
    for i,q in enumerate(L):
        if rd>0 and i in (0,len(L)-1):
            s=-1 if i==0 else 1;o=[]
            for a in np.linspace(0,math.pi/2,4): g=rd*(1-math.cos(a));o.append(rg(P[i]+s*d[i]*rd*(math.sin(a)-1),d[i],q[2]-g,q[3]-g))
            R+=o[::-1] if i==0 else o
        else: R.append(rg(P[i],d[i],q[2],q[3]))
    return loft(m,R,*caps)
def sector(r0,r1,a0,a1,k=5,cy=0.,cz=0.):
    """piece of a ring for a shape seen along the barrel (z,y)"""
    A=np.radians(np.linspace(a0,a1,k));o=[(cz+r1*math.sin(a),cy+r1*math.cos(a)) for a in A];i=[(cz+r0*math.sin(a),cy+r0*math.cos(a)) for a in A[::-1]];return o+i
def sweepc(L,k):
    """smooth numbers along a list of stations"""
    return [tuple(q) for q in curve(L,k)]
def scope(m,yc,eye,obj,tube,xe,xo,xt,rings,base,rail_y,tur=.0110,acc='A',kn=.045):
    """telescope: eye=(radius,length), obj=(radius,length), tube radius, from xe to xo, turret at xt"""
    re,le=eye;ro,lo=obj
    lx(m,'R',[(xe+.0110,re-.0044),(xe+.0010,re-.0036),(xe,re-.0022),(xe+.0010,re-.0004),(xe+.0040,re),(xe+.0170,re),(xe+.0185,re-.0012)],yc,0,36)
    lx(m,'K',[(xe+.0170,re-.0014),(xe+.0180,re-.0006),(xe+.0195,re,kn),(xe+le*.62,re,kn),(xe+le*.65,re-.0006),(xe+le*.66,re-.0018),(xe+le*.84,re-.0020),(xe+le,tube),(xt-.0230,tube),(xt-.0215,tube+.0024),(xt+.0215,tube+.0024),(xt+.0230,tube),(xo-lo,tube),(xo-lo*.55,ro-.0006),(xo-lo*.52,ro),(xo-.0050,ro),(xo-.0040,ro-.0008),(xo,ro-.0010),(xo+.0004,ro-.0018),(xo-.0010,ro-.0030),(xo-.0130,ro-.0036)],yc,0,40)
    lx(m,'G',[(xe+.0110,re-.0044),(xe+.0104,re*.55),(xe+.0102,.00001)],yc,0,26);lx(m,'G',[(xo-.0130,ro-.0036),(xo-.0112,ro*.60),(xo-.0104,.00001)],yc,0,26);lx(m,acc,[(xo-lo*.40,ro+.0001),(xo-lo*.40+.0004,ro+.0006),(xo-lo*.40+.0026,ro+.0006),(xo-lo*.40+.0030,ro+.0001)],yc,0,36)
    ly(m,'M',xt,0,[(yc+tube,tur+.0022),(yc+tube+.0044,tur+.0022),(yc+tube+.0052,tur+.0012)],24);ly(m,'K',xt,0,[(yc+tube+.0048,tur-.0006),(yc+tube+.0062,tur-.0006),(yc+tube+.0068,tur+.0002,.06),(yc+tube+.0165,tur+.0002,.06),(yc+tube+.0180,tur-.0014)],28)
    for s,h in ((-1,.0150),(1,.0125)):
        lz(m,'M',xt,yc,[(s*tube,tur+.0018),(s*(tube+.0040),tur+.0018),(s*(tube+.0048),tur+.0008)],24);lz(m,'K',xt,yc,[(s*(tube+.0044),tur-.0010),(s*(tube+.0058),tur-.0010),(s*(tube+.0064),tur-.0002,.06),(s*(tube+h),tur-.0002,.06),(s*(tube+h+.0014),tur-.0018)],28)
    b0,b1=base;h=yc-tube
    rp(m,'M',rnd([(b0,rail_y-.0040),(b0,rail_y+.0045,.003),(b0+.006,min(rail_y+.0090,h),.003),(b1-.006,min(rail_y+.0090,h),.003),(b1,rail_y+.0045,.003),(b1,rail_y-.0040)],2),-.0128,.0128,.0020,2)
    for x in rings:
        bx(m,'M',x-.0080,x+.0080,rail_y+.0060,yc-tube*.55,-.0115,.0115,.0016);lx(m,'M',[(x-.0085,tube-.0002),(x-.0085,tube+.0030),(x-.0070,tube+.0044),(x+.0070,tube+.0044),(x+.0085,tube+.0030),(x+.0085,tube-.0002)],yc,0,30)
        for s in (-1,1): bx(m,'M',x-.0068,x+.0068,yc-.0058,yc+.0058,s*(tube+.0020),s*(tube+.0098),.0012);ly(m,'B',x,s*(tube+.0066),[(yc+.0056,.0025),(yc+.0072,.0025),(yc+.0078,.0019),(yc+.0078,.0012),(yc+.0060,.0011)],10)
    for x in (b0+.011,b1-.011): lz(m,'M',x,rail_y+.0010,[(-.0125,.0052),(-.0178,.0052),(-.0186,.0042)],6);pin(m,'M',x,rail_y+.0010,.0126,1,.0042,.0018)
    return m
