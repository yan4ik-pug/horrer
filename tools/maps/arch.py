"""solid city minus boxes of air -> panels of walls, floors, ceilings"""
import numpy as np,math
from scipy import ndimage as ndi
from geo import *
SKY=60.
class Spec(dict):
    __getattr__=dict.get
def spec(l,t=W,b=None,dmg=0.,**k): return Spec(l=l,t=hx(t),b=b,dmg=dmg,**k)
class Panel: pass
class Map:
    def __init__(s,seed=1,base=0.):
        s.r=np.random.default_rng(seed);s.zones=[];s.ops=[];s.ramps=[];s.arches=[];s.specs=[];s.base=base;s.g=G();s.charts=[];s.panels=[];s.col=[];s.pits=[];s.inst=[];s.marks=[];s.lib={};s.den=1.
    def sp(s,q):
        if q is None: return -1
        for i,x in enumerate(s.specs):
            if x is q: return i
        s.specs.append(q);return len(s.specs)-1
    def zone(s,x0,z0,x1,z1,H,wall,roof=None,**k): s.zones.append(dict(b=(x0,z0,x1,z1),H=H,w=s.sp(wall),r=s.sp(roof),k=k));return len(s.zones)-1
    def air(s,x0,z0,x1,z1,y0=0.,y1=None,fl=None,wl=None,cl=None,tag='',**k): s.ops.append(dict(a=1,b=(min(x0,x1),min(z0,z1),max(x0,x1),max(z0,z1)),y0=y0,y1=SKY if y1 is None else y1,f=s.sp(fl),w=s.sp(wl),c=s.sp(cl),tag=tag,k=k));return len(s.ops)-1
    def solid(s,x0,z0,x1,z1,y0,y1,wall,top=None,bot=None,**k): s.ops.append(dict(a=0,b=(min(x0,x1),min(z0,z1),max(x0,x1),max(z0,z1)),y0=y0,y1=y1,w=s.sp(wall),f=s.sp(top or wall),c=s.sp(bot or top or wall),nt=top is None,nb=bot is None,k=k));return len(s.ops)-1
    def ramp(s,x0,z0,x1,z1,y0,y1,ax,fl,steps=0,side=None,**k):
        """sloping floor over the area: y0 at the low coordinate of the axis, y1 at the high one"""
        s.ramps.append(dict(b=(x0,z0,x1,z1),y0=y0,y1=y1,ax=ax,f=fl,steps=steps,side=side,k=k))
    def door(s,x0,z0,x1,z1,y=0.,h=2.4,fl=None,wl=None,arch=0,**k):
        """opening through a wall; arch = rise of a round top inside the height"""
        i=s.air(x0,z0,x1,z1,y,y+h,fl,wl,wl,tag='door',**k)
        s.arches.append(dict(op=i,b=(x0,z0,x1,z1),y=y,h=h,rise=arch,k=k));return i
    # ---------------------------------------------------------------- grid
    def build(s):
        X=set();Z=set();Y={s.base-6,s.base,SKY}
        for q in s.zones: X|={q['b'][0],q['b'][2]};Z|={q['b'][1],q['b'][3]};Y.add(q['H'])
        for q in s.ops: X|={q['b'][0],q['b'][2]};Z|={q['b'][1],q['b'][3]};Y|={q['y0'],q['y1']}
        R3=lambda S:np.array(sorted({round(float(v),3) for v in S}));X,Y,Z=R3(X),R3(Y),R3(Z);s.X,s.Y,s.Z=X,Y,Z;nx,ny,nz=len(X)-1,len(Y)-1,len(Z)-1
        ix=lambda v:int(np.searchsorted(X,round(float(v),3)));iy=lambda v:int(np.searchsorted(Y,round(float(v),3)));iz=lambda v:int(np.searchsorted(Z,round(float(v),3)))
        sol=np.zeros((nx,ny,nz),bool);own=np.full((nx,ny,nz),-1);air=np.full((nx,ny,nz),-1);zn=np.full((nx,nz),-1)
        for k,q in enumerate(s.zones): a=slice(ix(q['b'][0]),ix(q['b'][2])),slice(iz(q['b'][1]),iz(q['b'][3]));zn[a]=k
        for k,q in enumerate(s.zones):
            m=zn==k;h=iy(q['H']);sol[:,:h,:]|=m[:,None,:];o=own[:,:,:];o[np.broadcast_to(m[:,None,:],own.shape)]=k
        for k,q in enumerate(s.ops):
            a=(slice(ix(q['b'][0]),ix(q['b'][2])),slice(iy(q['y0']),iy(q['y1'])),slice(iz(q['b'][1]),iz(q['b'][3])))
            if q['a']:
                sol[a]=False;air[a]=k
                # ground under the air
                b=(a[0],slice(0,iy(q['y0'])),a[2])
                if q['k'].get('fill',1): t=~sol[b]&(air[b]<0);sol[b]|=t;assert (own[b][t]>=0).all(),('no zone under the air',k,q['b'])
            else: sol[a]=True;own[a]=1000+k
        s.sol,s.own,s.air_,s.zn=sol,own,air,zn;s.nx,s.ny,s.nz=nx,ny,nz;s.ix,s.iy,s.iz=ix,iy,iz
        s._faces();return s
    def _spec_wall(s,o,a):
        """spec of a wall: inner walls of a room or the outer look of the house"""
        if a>=0 and s.ops[a]['w']>=0 and o<1000: return s.ops[a]['w']
        return s.ops[o-1000]['w'] if o>=1000 else s.zones[o]['w']
    def _faces(s):
        sol,own,air=s.sol,s.own,s.air_;P=[]
        open_=np.array([q['y1']>=SKY-1e-6 if q['a'] else False for q in s.ops]+[True])
        for ax in (0,2):
            L=s.X if ax==0 else s.Z;U=s.Z if ax==0 else s.X
            for i in range(1,len(L)-1):
                A=np.take(sol,i-1,ax),np.take(own,i-1,ax),np.take(air,i-1,ax);B=np.take(sol,i,ax),np.take(own,i,ax),np.take(air,i,ax)
                for sg,(S,O,_),(E,_,R_) in ((1,A,B),(-1,B,A)):
                    f=S&~E
                    if not f.any(): continue
                    f,O,R_=(f.T,O.T,R_.T) if ax==0 else (f,O,R_)   # -> (u,y)
                    if ax==2: pass
                    f=np.asarray(f);O=np.asarray(O);R_=np.asarray(R_)
                    if f.shape!=(len(U)-1,s.ny): f,O,R_=f.T,O.T,R_.T
                    op=open_[R_];key=np.where(f,O*4000+np.where(op,3999,R_)+1,0)
                    for q in np.unique(key[f]):
                        lb,n=ndi.label(key==q)
                        for j,sl in enumerate(ndi.find_objects(lb)):
                            m=(lb[sl]==j+1);p=Panel();p.kind='w';p.ax=ax;p.sg=sg;p.at=float(L[i]);p.m=m;p.uw=U[sl[0].start:sl[0].stop+1];p.vs=s.Y[sl[1].start:sl[1].stop+1];o=int((q-1)//4000);a=int((q-1)%4000);p.o=o;p.a=-1 if a==3999 else a;p.open=a==3999;p.s=s.specs[s._spec_wall(o,p.a)]
                            p.H=s.zones[o]['H'] if o<1000 else s.ops[o-1000]['y1'];s._frame(p);P.append(p)
        for i in range(1,s.ny):
            lo,hi=i-1,i
            for sg,S,E in ((1,lo,hi),(-1,hi,lo)):
                f=sol[:,S,:]&~sol[:,E,:]
                if not f.any(): continue
                O,R_=own[:,S,:],air[:,E,:]
                if sg>0: sp=np.where(R_>=0,np.array([q['f'] for q in s.ops]+[-1])[R_],-1);zr=np.array([q['r'] if q['r']>=0 else q['w'] for q in s.zones]+[-1]);bl=np.array([q['f'] for q in s.ops]+[-1]);sp2=np.where(O>=1000,bl[np.clip(O-1000,0,None)],zr[np.minimum(O,len(s.zones)-1)]);own_=np.array([bool(q.get('nt')) for q in s.ops]+[False])[np.clip(O-1000,0,None)]&(R_>=0)&~open_[R_];sp=np.where((sp>=0)&((O<1000)|own_),sp,sp2)
                else: sp=np.where(R_>=0,np.array([q['c'] for q in s.ops]+[-1])[R_],-1);zr=np.array([q['w'] for q in s.zones]+[-1]);bl=np.array([q['c'] for q in s.ops]+[-1]);sp2=np.where(O>=1000,bl[np.clip(O-1000,0,None)],zr[np.minimum(O,len(s.zones)-1)]);own_=np.array([bool(q.get('nb')) for q in s.ops]+[False])[np.clip(O-1000,0,None)]&(R_>=0)&~open_[R_];sp=np.where((sp>=0)&((O<1000)|own_),sp,sp2)
                op=open_[R_];roof=(R_<0)&(sg>0);key=np.where(f,(sp+1)*4+op*2+roof+1,0)
                for q in np.unique(key[f]):
                    lb,n=ndi.label(key==q)
                    for j,sl in enumerate(ndi.find_objects(lb)):
                        m=(lb[sl]==j+1);p=Panel();p.kind='f' if sg>0 else 'c';p.ax=1;p.sg=sg;p.at=float(s.Y[i]);p.m=m;p.uw=s.X[sl[0].start:sl[0].stop+1];p.vs=s.Z[sl[1].start:sl[1].stop+1];p.s=s.specs[int((q-1)//4)-1];p.open=bool((q-1)//2%2);p.roof=bool((q-1)%2);p.o=-1;p.H=0;p.a=-1;s._frame(p);P.append(p)
        s.panels=P
    def _frame(s,p):
        """own axes of a panel: origin, right, up, outward; u grows to the right seen from outside"""
        a=p.at;u0,u1=p.uw[0],p.uw[-1];v0=p.vs[0]
        if p.ax==0:
            if p.sg>0: p.O=np.array([a,0,u1]);p.R=np.array([0,0,-1.]);p.us=u1-p.uw[::-1];p.m=p.m[::-1]
            else: p.O=np.array([a,0,u0]);p.R=np.array([0,0,1.]);p.us=p.uw-u0
            p.Nn=np.array([float(p.sg),0,0]);p.Up=np.array([0,1.,0])
        elif p.ax==2:
            if p.sg>0: p.O=np.array([u0,0,a]);p.R=np.array([1.,0,0]);p.us=p.uw-u0
            else: p.O=np.array([u1,0,a]);p.R=np.array([-1.,0,0]);p.us=u1-p.uw[::-1];p.m=p.m[::-1]
            p.Nn=np.array([0,0,float(p.sg)]);p.Up=np.array([0,1.,0])
        else:
            # floors: u=x, up = -z for the top side, +z for the under side
            if p.sg>0: p.O=np.array([0,a,0.]);p.R=np.array([1.,0,0]);p.Up=np.array([0,0,-1.]);p.vs=-p.vs[::-1];p.m=p.m[:,::-1]
            else: p.O=np.array([0,a,0.]);p.R=np.array([1.,0,0]);p.Up=np.array([0,0,1.])
            p.us=p.uw;p.Nn=np.array([0,float(p.sg),0])
        p.w=p.us[-1]-p.us[0];p.det=[];p.holes=[]
    # ---------------------------------------------------------------- helpers of panels
    def pt(s,p,u,v,n=0.): return p.O+p.R*u+p.Up*v+p.Nn*n
    def free(s,p,u0,u1,v0,v1):
        """is the rectangle inside the panel (and not taken by another thing)"""
        if u0<p.us[0]-1e-6 or u1>p.us[-1]+1e-6 or v0<p.vs[0]-1e-6 or v1>p.vs[-1]+1e-6: return False
        a,b=np.searchsorted(p.us,u0+1e-5)-1,np.searchsorted(p.us,u1-1e-5);c,d=np.searchsorted(p.vs,v0+1e-5)-1,np.searchsorted(p.vs,v1-1e-5)
        if not p.m[max(a,0):b,max(c,0):d].all(): return False
        return not any(u0<h[1]-1e-6 and u1>h[0]+1e-6 and v0<h[3]-1e-6 and v1>h[2]+1e-6 for h in p.holes+p.det)
def greedy(m):
    """rectangles that cover a mask"""
    m=m.copy();out=[];A,B=m.shape
    while m.any():
        i,j=np.argwhere(m)[0];b=j
        while b<B and m[i,b]: b+=1
        a=i
        while a<A and m[a,j:b].all(): a+=1
        # other way
        a2=i
        while a2<A and m[a2,j]: a2+=1
        b2=j
        while b2<B and m[i:a2,b2].all(): b2+=1
        if (a2-i)*(b2-j)>(a-i)*(b-j): a,b=a2,b2
        m[i:a,j:b]=False;out.append((i,a,j,b))
    return out
def greedy3(m,X,Y,Z):
    """boxes that cover the solid cells; grows the largest way first"""
    m=m.copy();out=[];A,B,C=m.shape
    for i in range(A):
        for k in range(C):
            for j in range(B):
                if not m[i,j,k]: continue
                j1=j
                while j1<B and m[i,j1,k]: j1+=1
                a=i
                while a<A and m[a,j:j1,k].all(): a+=1
                c=k
                while c<C and m[i:a,j:j1,c].all(): c+=1
                c2=k
                while c2<C and m[i,j:j1,c2].all(): c2+=1
                a2=i
                while a2<A and m[a2,j:j1,k:c2].all(): a2+=1
                if (X[a2]-X[i])*(Z[c2]-Z[k])>(X[a]-X[i])*(Z[c]-Z[k]): a,c=a2,c2
                m[i:a,j:j1,k:c]=False;out.append((X[i],X[a],Y[j],Y[j1],Z[k],Z[c]))
    return out
# -------------------------------------------------------------------- surfaces with charts
def chart(s,p,u0,u1,v0,v1,den=1.):
    s.charts.append(dict(O=p.O,R=p.R,U=p.Up,N=p.Nn,u0=u0,u1=u1,v0=v0,v1=v1,den=den,s=p.s,dep=[],kind=p.kind,p=p));return len(s.charts)-1
def alloc(s):
    """charts of all panels; a thin or ragged panel gets one per rectangle"""
    for p in s.panels:
        A=(p.us[1:]-p.us[:-1])[:,None]*(p.vs[1:]-p.vs[:-1])[None];fill=(A*p.m).sum()/A.sum();hi=p.at if p.kind!='w' else p.vs[0];d=1.
        if getattr(p,'roof',False): d=.25
        if p.kind=='w' and p.vs[0]>6.5: d=.5
        if s.far(p): d=.2
        if p.s is None or p.s.l is None: d=.02
        p.ch=[]
        if fill>.52 or A.sum()<9: p.ch.append((p.us[0],p.us[-1],p.vs[0],p.vs[-1],chart(s,p,p.us[0],p.us[-1],p.vs[0],p.vs[-1],d)))
        else:
            for i,a,j,b in greedy(p.m): q=(p.us[i],p.us[a],p.vs[j],p.vs[b]);p.ch.append((*q,chart(s,p,*q,d)))
def chat(p,u,v):
    """chart of the panel that holds the point (or the nearest)"""
    b=None
    for q in p.ch:
        d=max(q[0]-u,u-q[1],q[2]-v,v-q[3],0)
        if b is None or d<b[0]-1e-9: b=(d,q)
    return b[1]
def emit(s,p):
    sp=p.s
    if sp is None or sp.l is None: return
    us=np.unique(np.round(np.concatenate([p.us]+[np.array([h[0],h[1]]) for h in p.holes]+[np.array([q[0],q[1]]) for q in p.ch]),4));vs=np.unique(np.round(np.concatenate([p.vs]+[np.array([h[2],h[3]]) for h in p.holes]+[np.array([q[2],q[3]]) for q in p.ch]),4))
    uc,vc=(us[1:]+us[:-1])/2,(vs[1:]+vs[:-1])/2;iu=np.clip(np.searchsorted(p.us,uc)-1,0,p.m.shape[0]-1);iv=np.clip(np.searchsorted(p.vs,vc)-1,0,p.m.shape[1]-1);m=p.m[np.ix_(iu,iv)].copy()
    for h in p.holes: m[np.ix_((uc>h[0])&(uc<h[1]),(vc>h[2])&(vc<h[3]))]=False
    for q in p.ch:
        k=m&(((uc>q[0])&(uc<q[1]))[:,None]&((vc>q[2])&(vc<q[3]))[None]);m&=~k
        for i,a,j,b in greedy(k):
            # no piece longer than 50 m: texture places must stay small
            au,av=us[i:a+1],vs[j:b+1];cut=lambda w,x0,x1:np.round(np.linspace(x0,x1,max(1,math.ceil((x1-x0)/50.-1e-6))+1),4)
            U,V=cut(au,us[i],us[a]),cut(av,vs[j],vs[b])
            for u0,u1 in zip(U[:-1],U[1:]):
                for v0,v1 in zip(V[:-1],V[1:]): P=[s.pt(p,u0,v0),s.pt(p,u1,v0),s.pt(p,u1,v1),s.pt(p,u0,v1)];s.wq.append((P,p,q[4],[(u0-q[0],v0-q[2]),(u1-q[0],v0-q[2]),(u1-q[0],v1-q[2]),(u0-q[0],v1-q[2])]))
def wuv(P,n):
    """metres of texture by the place in the world: walls run along, floors by x and z"""
    P=np.asarray(P);n=np.asarray(n)
    if abs(n[1])>.7: return np.stack([P[:,0],-P[:,2]],1)
    return np.stack([P[:,0]*(1 if n[2]>0 else -1),P[:,1]],1) if abs(n[2])>.7 else np.stack([P[:,2]*(-1 if n[0]>0 else 1),P[:,1]],1)
def flush(s):
    """writes the big surfaces; corners that lie on an edge of a neighbour are added to that edge, so no light leaks through seams"""
    K=lambda v:tuple(np.round(np.asarray(v)*1000).astype(int));L={}
    for P,p,c,q in s.wq:
        for a in P:
            k=K(a)
            for ax in range(3): L.setdefault((ax,)+tuple(k[j] for j in range(3) if j!=ax),set()).add(k[ax])
    L={k:np.array(sorted(v)) for k,v in L.items()}
    for P,p,c,q in s.wq:
        P=np.array(P);q=np.array(q);R=[];Q=[]
        for i in range(4):
            a,b=P[i],P[(i+1)%4];R.append(a);Q.append(q[i]);ka,kb=K(a),K(b);ax=int(np.argmax(np.abs(b-a)));w=L[(ax,)+tuple(ka[j] for j in range(3) if j!=ax)];lo,hi=min(ka[ax],kb[ax]),max(ka[ax],kb[ax]);t=w[(w>lo)&(w<hi)]
            if kb[ax]<ka[ax]: t=t[::-1]
            for v in t: f=(v-ka[ax])/(kb[ax]-ka[ax]);R.append(a+(b-a)*f);Q.append(q[i]+(q[(i+1)%4]-q[i])*f)
        n=len(R);R=np.array(R);Q=np.array(Q);sp=p.s;uv=wuv(R,p.Nn)+(sp.uo or (0,0))
        if sp.rot: uv=uv[:,::-1]
        if n==4: F=[(0,1,2),(0,2,3)]
        else:
            # ears without zero triangles
            I=list(range(n));F=[];g=0
            while len(I)>3 and g<9999:
                g+=1;ok=False
                for j in range(len(I)):
                    a,b,d=I[j-1],I[j],I[(j+1)%len(I)];x=np.cross(R[b]-R[a],R[d]-R[b])@p.Nn
                    if x>1e-6:
                        rest=[t for t in I if t not in(a,b,d)];A=R[[a,b,d]];bad=False
                        for t in rest:
                            z=[np.cross(A[(e+1)%3]-A[e],R[t]-A[e])@p.Nn for e in range(3)]
                            if min(z)>-1e-7: bad=True;break
                        if not bad: F.append((a,b,d));I.pop(j);ok=True;break
                if not ok: break
            if len(I)==3: F.append(tuple(I))
        s.g.add(R,np.tile(p.Nn,(n,1)),uv,F,sp.l,sp.t,b=sp.b if sp.b else 255,m=1. if sp.b else 0.,c=c,q=Q,k=sp.gl or 0.)
import pickle,hashlib,os,types
KITF=('geo.py','kit1.py','kit2.py','kit3.py','kitp.py','kitq.py','kitr.py');KITM={f[:-3] for f in KITF}
LIBH=hashlib.md5(b''.join(open(f,'rb').read() for f in KITF)).hexdigest()[:10];LIBF='cache_lib_%s.pk'%LIBH;LIBC=pickle.load(open(LIBF,'rb')) if os.path.exists(LIBF) else {};LIBN=[0]
def _lk():
    import kit1
    return hashlib.md5(repr((LAY,FILE,sorted(kit1.CELL.items()))).encode()).hexdigest()[:6]
def _fh(f,seen=None):
    """code of a function and of its helpers that are not in the kits: a changed model is made again"""
    seen=set() if seen is None else seen
    if not isinstance(f,types.FunctionType) or f in seen: return ''
    seen.add(f);o=[]
    def code(c):
        o.append(c.co_code.hex());o.extend(repr(q) for q in c.co_consts if not isinstance(q,types.CodeType))
        for n in c.co_names:
            g=f.__globals__.get(n)
            if isinstance(g,types.FunctionType) and g.__module__ not in KITM: o.append(_fh(g,seen))
            elif isinstance(g,(int,float,str,tuple)): o.append(repr(g))
        for q in c.co_consts:
            if isinstance(q,types.CodeType): code(q)
    code(f.__code__)
    for q in list(f.__defaults__ or ())+[c.cell_contents for c in (f.__closure__ or ()) if _full(c)]:
        if isinstance(q,types.FunctionType): o.append(_fh(q,seen) if q.__module__ not in KITM else q.__name__)
        elif isinstance(q,(int,float,str,tuple,bool,type(None))): o.append(repr(q))
    return hashlib.md5('|'.join(o).encode()).hexdigest()[:8]
def _full(c):
    try: c.cell_contents;return True
    except ValueError: return False
def fin_(g):
    g=g.fin()
    if hasattr(g,'_half'): del g._half
    return g
_HD=None
def prune(g,far=.30,n=44,q_=.92):
    """drops triangles that lie hidden between other parts"""
    global _HD
    from rt import RT
    g.fin();F=g.F;V=g.V
    if len(F)<60: return g
    if _HD is None: i=np.arange(n)+.5;y=.04+.96*(1-i/n);r=np.sqrt(1-y*y);a=i*2.39996;_HD=np.stack([r*np.cos(a),r*np.sin(a),y],1)
    K=g.K[F[:,0]];e=np.where(np.abs(K)<1.5)[0];S=F[(K<1.5)];rt=RT(V.astype(np.float32),S);A,B,C=(V[F[e,j]] for j in range(3));N=np.cross(B-A,C-A);l=np.linalg.norm(N,axis=1);ok=l>1e-10;e=e[ok];A,B,C,N=A[ok],B[ok],C[ok],N[ok]/l[ok][:,None];T=(B-A)/np.linalg.norm(B-A,axis=1)[:,None];U=np.cross(N,T);c=(A+B+C)/3;hid=np.ones(len(e),bool)
    big=np.max([np.linalg.norm(B-A,axis=1),np.linalg.norm(C-B,axis=1),np.linalg.norm(A-C,axis=1)],0);nn=np.clip(np.ceil(big/.045),2,14).astype(int);hid&=big<2.2
    for step in range(120):
        k=np.where(hid)[0]
        if not len(k): break
        # places spread over the triangle: middle first, then a grid of its own size
        if step==0: w=np.tile((1/3,1/3,1/3),(len(k),1))
        else:
            m=nn[k];tot=m*(m+1)//2;done=step-1>=tot;k=k[~done];m=m[~done]
            if not len(k): break
            j=step-1;row=np.floor((np.sqrt(8*j+1)-1)/2);col=j-row*(row+1)/2;u=(row+.33)/m;v=(col+.33)/m;w=np.stack([1-u,u-v,v],1);w=np.clip(w,.02,1);w/=w.sum(1)[:,None]
        q=A[k]*w[:,:1]+B[k]*w[:,1:2]+C[k]*w[:,2:];d=(_HD[None,:,0,None]*T[k][:,None]+_HD[None,:,1,None]*U[k][:,None]+_HD[None,:,2,None]*N[k][:,None]).reshape(-1,3);o=np.repeat(q+N[k]*.002,len(_HD),0);bl=rt.occ(o.astype(np.float32),d.astype(np.float32),far).reshape(len(k),-1).mean(1)>=q_;hid[k[~bl]]=False
    if not hid.any(): return g
    m=np.ones(len(F),bool);m[e[hid]]=False;F=F[m];u,i=np.unique(F,return_inverse=True);nv=len(V)
    for k,v in list(g.__dict__.items()):
        if isinstance(v,np.ndarray) and k!='F' and len(v)==nv: setattr(g,k,v[u])
    g.F=i.reshape(-1,3);g.n=len(u);return g
def lib_(key,fn):
    if key[0] in('intr','vault','uniq'): return fin_(fn())
    k=repr((_lk(),key,_fh(fn)))
    if k not in LIBC: LIBC[k]=prune(fin_(fn()));LIBN[0]+=1
    return LIBC[k]
def libsave():
    if LIBN[0]:
        T_=LIBF+'.t%d'%os.getpid()
        with open(T_,'wb') as f: pickle.dump(LIBC,f)
        os.replace(T_,LIBF);LIBN[0]=0
def lib2(key,fn):
    """shape whose paint (slot 1) and wall colour (slot 2) are given by every copy"""
    k=repr((_lk(),'2',key,_fh(fn)))
    if k not in LIBC:
        A=fn(W,W).fin();B=fn(W*.5,W).fin();C=fn(W,W*.5).fin();S=np.zeros(len(A.V),int)
        if len(B.V)==len(A.V): S[(np.abs(B.T-A.T*.5)<.02).all(1)]=1
        if len(C.V)==len(A.V): S[(np.abs(C.T-A.T*.5)<.02).all(1)&(S==0)]=2
        A.S=S;LIBC[k]=prune(A);LIBN[0]+=1
    return LIBC[k]
def put(s,key,fn,M_,lm=None,t=None,uo=None,col=None,tag='',pt=None,li=0):
    """one copy of a model; lm=(panel,u,v): lies on the wall and takes its light map, else light per corner"""
    if key not in s.lib: s.lib[key]=lib_(key,fn) if pt is None else lib2(key,fn)
    s.inst.append(dict(pt=None if pt is None else [hx(q) for q in pt],li=li,k=key,M=np.asarray(M_,float),lm=lm,t=np.ones(3) if t is None else hx(t),uo=np.zeros(2) if uo is None else np.asarray(uo,float),tag=tag))
    for c in (col or []): s.col.append(c)
def onw(p,u,v,n=0.,sx=1.):
    """matrix that puts a model (x right, y up, z out of the wall) on a panel"""
    O=p.O+p.R*u+p.Up*v+p.Nn*n;return np.stack([p.R*sx,p.Up,p.Nn,O],1)
Map.far=lambda s,p:False
Map.put=put;Map.emit=emit;Map.alloc=alloc;Map.flush=flush
