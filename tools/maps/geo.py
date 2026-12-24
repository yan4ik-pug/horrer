"""mesh builder: every corner has place, normal, metres of texture, layer, tint; lm = chart of the light map (or -1: light per corner)"""
import numpy as np,math
LAY=['plaster','brick','ashlar','rubble','pave','sand','dirt','wood','pwood','metal','corr','cloth','tiles','conc','plain','atl']
TILE=dict(plaster=4.,brick=2.,ashlar=3.2,rubble=3.,pave=3.6,sand=4.,dirt=3.,wood=1.6,pwood=1.6,metal=2.,corr=2.,cloth=1.,tiles=1.6,conc=4.,plain=2.,atl=1.)
LI={k:i for i,k in enumerate(LAY)}
FILE={} # surface of a theme -> its picture
def tfile(k): return f'tex/{FILE.get(k,k)}.npz'
def setlay(L,T):
    """another theme: list of layers and sizes of their tiles"""
    LAY[:]=L;TILE.clear();TILE.update(T);LI.clear();LI.update({k:i for i,k in enumerate(LAY)})
    for k,v in [*dict(sand='gravel',dirt='gravel',ashlar='conc',rubble='conc',pave='slab',tiles='plain').items(),*dict(sand='snow',gravel='rock',dirt='rock',water='plain').items()]:
        if k not in LI and v in LI: LI[k]=LI[v];TILE[k]=TILE[v]
def hx(c):
    if isinstance(c,str): c=c.lstrip('#');return np.array([int(c[i:i+2],16) for i in (0,2,4)])/255.
    return np.asarray(c,float)
W=np.ones(3)
def cr(a,b): return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def nm(a): return math.sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])
_AX=dict(x=(1.,0.,0.),y=(0.,1.,0.),z=(0.,0.,1.))
class G:
    """flat shaded quads and smooth sheets; keys: V N U L(layer) B(second layer or 255) T(tint) M(blend) K(gloss) C(chart) Q(chart uv in metres)"""
    def __init__(s): s.V=[];s.N=[];s.U=[];s.L=[];s.B=[];s.T=[];s.M=[];s.K=[];s.C=[];s.Q=[];s.F=[];s.n=0
    def add(s,V,N,U,F,l,t=W,b=255,m=0.,k=0.,c=-1,q=None):
        n=len(V);s.V.append(np.asarray(V,float));s.N.append(np.asarray(N,float));s.U.append(np.asarray(U,float));s.L.append(np.full(n,LI[l] if isinstance(l,str) else l));s.B.append(np.full(n,LI[b] if isinstance(b,str) else b))
        t=hx(t);s.T.append(np.tile(t,(n,1)) if t.ndim==1 else t);s.M.append(np.full(n,m) if np.ndim(m)==0 else m);s.K.append(np.full(n,k));s.C.append(np.full(n,c));s.Q.append(np.zeros((n,2)) if q is None else np.asarray(q,float));s.F.append(np.asarray(F,int).reshape(-1,3)+s.n);s.n+=n
    def quad(s,a,b,c,d,l,t=W,uv=None,n=None,**k):
        """corners against the clock seen from outside; uv: metres, by default along a-b and a-d"""
        P=np.array([a,b,c,d],float)
        if n is None:
            n=cr(P[1]-P[0],P[2]-P[0]);z=nm(n)
            if z<1e-9: n=cr(P[2]-P[0],P[3]-P[0]);z=nm(n)
            n=n/(z+1e-12)
        if uv is None:
            u=P[1]-P[0];lu=nm(u);u=u/(lu+1e-9);v=cr(n,u);R=P-P[0];uv=np.stack([R@u,R@v],1)
        s.add(P,np.tile(n,(4,1)) if np.ndim(n)==1 else n,uv,[(0,1,2),(0,2,3)],l,t,**k)
    def box(s,x0,x1,y0,y1,z0,z1,l,t=W,c=0.,skip='',grain=None,uo=None,dark=.0,**k):
        """box with chamfer c; grain x/y/z = way of the wood; skip: l r b t k f"""
        t=hx(t);i=c;D=(x1-x0,y1-y0,z1-z0);g=grain or 'xyz'[D.index(max(D))];uo=uo if uo is not None else (0,0)
        if c<=0:
            V=[];N=[];U=[];T=[];wd=l in('wood','pwood')
            for f,n,p in (('f',(0.,0.,1.),((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))),('k',(0.,0.,-1.),((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0))),('r',(1.,0.,0.),((x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1))),('l',(-1.,0.,0.),((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0))),('t',(0.,1.,0.),((x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0))),('b',(0.,-1.,0.),((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)))):
                if f in skip: continue
                if wd:
                    a=_AX[g]
                    if abs(a[0]*n[0]+a[1]*n[1]+a[2]*n[2])>.7: a=(0.,1.,0.) if abs(n[1])<.7 else (1.,0.,0.)
                else: a=(1.,0.,0.) if abs(n[1])>.7 or n[2]>.7 else (-1.,0.,0.) if n[2]<-.7 else (0.,0.,-1.) if n[0]>.7 else (0.,0.,1.)
                v=(n[1]*a[2]-n[2]*a[1],n[2]*a[0]-n[0]*a[2],n[0]*a[1]-n[1]*a[0]);V+=p;N+=(n,)*4;U+=[(q[0]*a[0]+q[1]*a[1]+q[2]*a[2]+uo[0],q[0]*v[0]+q[1]*v[1]+q[2]*v[2]+uo[1]) for q in p];T+=[1-dark if n[1]<-.5 else 1.]*4
            m=len(V)//4
            if m: j=np.arange(m)[:,None]*4;s.add(V,N,U,np.concatenate([j+(0,1,2),j+(0,2,3)],1).reshape(-1,3),l,t[None]*np.array(T)[:,None],**k)
            return
        def f(n,p):
            P=np.array(p,float);n=np.array(n,float);a=dict(x=(1,0,0),y=(0,1,0),z=(0,0,1))[g] if l in('wood','pwood') else ((1,0,0) if abs(n[0])<.7 else (0,0,1));a=np.array(a,float)
            if abs(a@n)>.7: a=np.array((0,1,0),float) if abs(n[1])<.7 else np.array((1,0,0),float)
            if l not in('wood','pwood') and abs(n[1])<.7: a=np.array([-1.,0,0]) if n[2]<-.7 else np.array([0,0,-1.]) if n[0]>.7 else a
            v=cr(n,a);uv=np.stack([P@a,P@v],1)+uo;s.quad(*P,l,t*(1-dark) if n[1]<-.5 else t,uv=uv,n=n,**k)
        if 'f' not in skip: f((0,0,1),[(x0+i,y0+i,z1),(x1-i,y0+i,z1),(x1-i,y1-i,z1),(x0+i,y1-i,z1)])
        if 'k' not in skip: f((0,0,-1),[(x1-i,y0+i,z0),(x0+i,y0+i,z0),(x0+i,y1-i,z0),(x1-i,y1-i,z0)])
        if 'r' not in skip: f((1,0,0),[(x1,y0+i,z1-i),(x1,y0+i,z0+i),(x1,y1-i,z0+i),(x1,y1-i,z1-i)])
        if 'l' not in skip: f((-1,0,0),[(x0,y0+i,z0+i),(x0,y0+i,z1-i),(x0,y1-i,z1-i),(x0,y1-i,z0+i)])
        if 't' not in skip: f((0,1,0),[(x0+i,y1,z1-i),(x1-i,y1,z1-i),(x1-i,y1,z0+i),(x0+i,y1,z0+i)])
        if 'b' not in skip: f((0,-1,0),[(x0+i,y0,z0+i),(x1-i,y0,z0+i),(x1-i,y0,z1-i),(x0+i,y0,z1-i)])
        if c>0:
            hi=np.minimum(1.25,t*1.13);r=.7071
            def e(p,n):
                p=[np.array(q,float) for q in p];q=cr(p[1]-p[0],p[2]-p[0]);p=p if q@np.array(n,float)>0 else p[::-1];P=np.array(p);d=P[1]-P[0];d2=P[-1]-P[0];d=d if np.linalg.norm(d)>np.linalg.norm(d2) else d2;d=d/(np.linalg.norm(d)+1e-9);w=cr(n,d);uv=np.stack([P@d,P@w],1)+uo
                if len(p)==4: s.quad(*p,l,hi,uv=uv,n=n,**k)
                else: s.add(P,np.tile(n,(3,1)),uv,[(0,1,2)],l,hi,**k)
            sk=lambda *q:any(w in skip for w in q)
            X=((-1,x0,'l'),(1,x1,'r'));Y=((-1,y0,'b'),(1,y1,'t'));Z=((-1,z0,'k'),(1,z1,'f'))
            for sx,x,a in X:
                for sz,z,b in Z:
                    if not sk(a,b): e([(x-sx*i,y0+i,z),(x,y0+i,z-sz*i),(x,y1-i,z-sz*i),(x-sx*i,y1-i,z)],(sx*r,0,sz*r))
                for sy,y,b in Y:
                    if not sk(a,b): e([(x-sx*i,y,z0+i),(x-sx*i,y,z1-i),(x,y-sy*i,z1-i),(x,y-sy*i,z0+i)],(sx*r,sy*r,0))
            for sz,z,a in Z:
                for sy,y,b in Y:
                    if not sk(a,b): e([(x0+i,y,z-sz*i),(x1-i,y,z-sz*i),(x1-i,y-sy*i,z),(x0+i,y-sy*i,z)],(0,sy*r,sz*r))
            for sx,x,a in X:
                for sy,y,b in Y:
                    for sz,z,d in Z:
                        if not sk(a,b,d): e([(x-sx*i,y-sy*i,z),(x,y-sy*i,z-sz*i),(x-sx*i,y,z-sz*i)],np.array((sx,sy,sz))*.57735)
    def plank(s,x0,x1,y0,y1,z0,z1,r,t=W,l='wood',c=0.,skip='',**k):
        """one board: every face shows one board of the picture"""
        D=[x1-x0,y1-y0,z1-z0];g=int(np.argmax(D));m0=s.n;s.box(x0,x1,y0,y1,z0,z1,l,t,c,skip,'xyz'[g],**k);row=r.integers(8);off=r.random()*1.6
        for j,U in enumerate(s.U):
            pass
        # remap across the board
        acc=0
        for j in range(len(s.U)):
            n=len(s.U[j])
            if acc>=m0:
                u=np.array(s.U[j],float)
                for b in range(0,n,4):
                    v=u[b:b+4,1];lo,hi=v.min(),v.max();w=hi-lo;f=(v-lo)/w if w>1e-6 else v*0;q=min(w,.17);u[b:b+4,1]=row*.2+.015+(.17-q)*.5+f*q
                u[:,0]+=off;s.U[j]=u
            acc+=n
    def lathe(s,prof,l,t=W,n=12,c=(0,0),uv=1.,**k):
        """prof: (r,y[,tint]); smooth"""
        pr=np.array([(p[0],p[1]) for p in prof],float);tt=[hx(p[2]) if len(p)>2 else hx(t) for p in prof];d=np.diff(pr,axis=0);nn=np.stack([d[:,1],-d[:,0]],1);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
        a=np.linspace(0,2*np.pi,n+1);ln=np.concatenate([[0],np.cumsum(np.hypot(d[:,0],d[:,1]))]);R=max(pr[:,0].max(),.05)
        for i in range(len(pr)-1):
            if np.hypot(*d[i])<1e-6: continue
            n0=nn[i];n1=nn[i]
            if i>0 and nn[i-1]@nn[i]>.62: n0=nn[i-1]+nn[i];n0=n0/np.linalg.norm(n0)
            if i<len(nn)-1 and nn[i+1]@nn[i]>.62: n1=nn[i+1]+nn[i];n1=n1/np.linalg.norm(n1)
            V=[];N=[];U=[];T=[]
            for (r,y),q,v,tc in ((pr[i],n0,ln[i],tt[i]),(pr[i+1],n1,ln[i+1],tt[i+1])):
                V.append(np.stack([c[0]+r*np.sin(a),np.full(n+1,y),c[1]+r*np.cos(a)],1));N.append(np.stack([q[0]*np.sin(a),np.full(n+1,q[1]),q[0]*np.cos(a)],1));U.append(np.stack([a*R*uv,np.full(n+1,v)],1));T.append(np.tile(tc,(n+1,1)))
            j=np.arange(n);F=np.concatenate([np.stack([j,j+1,j+n+2],1),np.stack([j,j+n+2,j+n+1],1)])
            if pr[i,0]<1e-6: F=F[n:]
            elif pr[i+1,0]<1e-6: F=F[:n]
            s.add(np.vstack(V),np.vstack(N),np.vstack(U),F,l,np.vstack(T),**k)
    def tube(s,pts,rad,l,t=W,n=6,cap=False,uv=1.,**k):
        pts=np.array(pts,float);m=len(pts);rad=np.full(m,rad,float) if np.ndim(rad)==0 else np.array(rad,float);T=np.gradient(pts,axis=0) if m>2 else np.tile(pts[1]-pts[0],(2,1));T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        u=np.cross(T[0],(0,0,1) if abs(T[0][2])<.9 else (1,0,0));u/=np.linalg.norm(u);a=np.linspace(0,2*np.pi,n+1);V=[];N=[];U=[];ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))])
        for i in range(m):
            u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);q=u*np.cos(a)[:,None]+w*np.sin(a)[:,None];V.append(pts[i]+q*rad[i]);N.append(q);U.append(np.stack([np.full(n+1,ln[i]),a*rad.max()*uv],1))
        j=np.arange(n);F=[]
        for i in range(m-1): o=i*(n+1);F+=[np.stack([o+j,o+j+1,o+n+2+j],1),np.stack([o+j,o+n+2+j,o+n+1+j],1)]
        s.add(np.vstack(V),np.vstack(N),np.vstack(U),np.vstack(F),l,t,**k)
        if cap:
            for i,sg in ((0,-1),(m-1,1)):
                V=np.vstack([pts[i],s.V[-1][i*(n+1):(i+1)*(n+1)]]) if i==0 else np.vstack([pts[i],s.V[-2][i*(n+1):(i+1)*(n+1)]]);F=np.stack([0*j,j+1,j+2],1) if sg>0 else np.stack([0*j,j+2,j+1],1);s.add(V,np.tile(T[i]*sg,(n+2,1)),V[:,[0,2]],F,l,t,**k)
    def sheet(s,P,l,t=W,uv=None,two=False,flip=False,**k):
        """grid of points (a,b,3) as a smooth sheet"""
        P=np.asarray(P,float);A,B=P.shape[:2];du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2)[...,None]+1e-9
        if flip: N=-N
        if uv is None: lu=np.concatenate([np.zeros((A,1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2),1)],1);lv=np.concatenate([np.zeros((1,B)),np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2),0)],0);uv=np.stack([lu,lv],-1)
        i,j=np.meshgrid(np.arange(A-1),np.arange(B-1),indexing='ij');o=(i*B+j).ravel();F=np.concatenate([np.stack([o,o+1,o+B+1],1),np.stack([o,o+B+1,o+B],1)])
        if flip: F=F[:,::-1]
        t=hx(t);tt=t.reshape(-1,3) if t.ndim==3 else t;s.add(P.reshape(-1,3),N.reshape(-1,3),np.asarray(uv).reshape(-1,2),F,l,tt,**k)
        if two: s.add(P.reshape(-1,3)-N.reshape(-1,3)*.002,-N.reshape(-1,3),np.asarray(uv).reshape(-1,2),F[:,::-1],l,tt*.92,**k)
    def fin(s):
        if isinstance(s.V,np.ndarray): return s
        s.blk=np.concatenate([[0],np.cumsum([len(v) for v in s.V])]).astype(int)
        for k in 'VNULBTMKCQF':
            a=getattr(s,k);setattr(s,k,np.concatenate(a) if a else np.zeros((0,3) if k in 'VNTF' else (0,2) if k in 'UQ' else 0,int if k in 'FLBC' else float))
        # winding by the normals
        q=np.einsum('ij,ij->i',np.cross(s.V[s.F[:,1]]-s.V[s.F[:,0]],s.V[s.F[:,2]]-s.V[s.F[:,0]]),s.N[s.F].sum(1));s.F[q<0]=s.F[q<0][:,::-1];return s
    def join(s,g,M=None,t=None,uo=None):
        """another mesh moved by a 3x4 matrix"""
        g.fin();V,N=g.V,g.N
        if M is not None: A=M[:,:3];V=V@A.T+M[:,3];N=N@np.linalg.inv(A);N=N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
        F=g.F if M is None or np.linalg.det(M[:,:3])>0 else g.F[:,::-1]
        for k,a in zip('VNULBTMKCQF',(V,N,g.U if uo is None else g.U+uo,g.L,g.B,g.T if t is None else g.T*t,g.M,g.K,g.C,g.Q,F+s.n)): getattr(s,k).append(a)
        s.n+=len(V);return s
def crease(V,F,ang=35.):
    """corners with smooth normals where faces meet at less than ang degrees"""
    V=np.asarray(V,float);F=np.asarray(F,int);k=np.round(V*2000).astype(np.int64);_,w=np.unique(k,axis=0,return_inverse=True);w=w.ravel()[F];n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(n,axis=1);u=n/(a[:,None]+1e-12);c=math.cos(math.radians(ang));O={}
    for i,f in enumerate(w):
        for j in f: O.setdefault(j,[]).append(i)
    N=np.zeros((len(F)*3,3))
    for i,f in enumerate(w):
        for j in range(3): q=O[f[j]];m=[t for t in q if u[t]@u[i]>c];v=n[m].sum(0);N[i*3+j]=v/(np.linalg.norm(v)+1e-12)
    P=V[F].reshape(-1,3);K=np.round(np.concatenate([P*2000,N*50],1)).astype(np.int64);_,i,j=np.unique(K,axis=0,return_index=True,return_inverse=True);return P[i],N[i],j.ravel().reshape(-1,3),i//3
def mv(x=0,y=0,z=0,ry=0,s=1.,rx=0,rz=0):
    c,q=math.cos(ry),math.sin(ry);R=np.array([[c,0,q],[0,1,0],[-q,0,c]])
    if rx: a,b=math.cos(rx),math.sin(rx);R=R@np.array([[1,0,0],[0,a,-b],[0,b,a]])
    if rz: a,b=math.cos(rz),math.sin(rz);R=R@np.array([[a,-b,0],[b,a,0],[0,0,1]])
    S=np.diag([s]*3 if np.ndim(s)==0 else s);return np.concatenate([R@S,[[x],[y],[z]]],1)
