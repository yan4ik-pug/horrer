"""collision boxes, floor heights every half metre, way points"""
import numpy as np,math,time
from numba import njit
from arch import greedy3,SKY
ST=.5
def solids(M):
    """boxes of the city that touch the air of the game"""
    pl=np.array([bool(q['a']) for q in M.ops]+[False]);air=pl[M.air_]&~M.sol;d=air.copy()
    for ax in range(3):
        a=np.swapaxes(air,0,ax);b=np.zeros_like(a);b[1:]|=a[:-1];b[:-1]|=a[1:];d|=np.swapaxes(b,0,ax)
    # only columns near the game
    use=np.zeros((M.nx,M.nz),bool);u=d.any(1);use=u.copy();use[1:]|=u[:-1];use[:-1]|=u[1:];use[:,1:]|=u[:,:-1];use[:,:-1]|=u[:,1:]
    I=np.where(use.any(1))[0];K=np.where(use.any(0))[0];i0,i1,k0,k1=I[0],I[-1]+1,K[0],K[-1]+1;s=M.sol[i0:i1,:,k0:k1]&use[i0:i1,None,k0:k1]
    X,Y,Z=M.X[i0:i1+1],M.Y,M.Z[k0:k1+1]
    # lines that change nothing are dropped
    def thin(s,ax,X):
        a=np.moveaxis(s,ax,0);o=np.moveaxis(own[i0:i1,:,k0:k1],ax,0);k=[0]+[i for i in range(1,len(a)) if (a[i]!=a[i-1]).any() or (o[i]!=o[i-1]).any()];return np.moveaxis(a[k],0,ax),np.array([X[i] for i in k]+[X[-1]])
    own=np.zeros_like(M.own)
    for ax,g in ((0,0),(2,2),(1,1)):
        G_={0:X,1:Y,2:Z}[g];a=np.moveaxis(s,ax,0);k=[0]+[i for i in range(1,len(a)) if (a[i]!=a[i-1]).any()];s=np.moveaxis(a[k],0,ax);G2=np.array([G_[i] for i in k]+[G_[-1]])
        if g==0: X=G2
        elif g==1: Y=G2
        else: Z=G2
    B=greedy3(s,X,Y,Z);O=[]
    ax_=[(q['b'],q['y0'],min(q['y1'],14.)) for q in M.ops if q['a']]
    for b in B:
        for (x0,z0,x1,z1),y0,y1 in ax_:
            if b[0]<x1+.02 and b[1]>x0-.02 and b[4]<z1+.02 and b[5]>z0-.02 and b[2]<y1+.02 and b[3]>y0-.02: O.append(b);break
    return O
def floors(M,x,z):
    """heights of floors above a place"""
    i=int(np.searchsorted(M.X,x)-1);k=int(np.searchsorted(M.Z,z)-1)
    if not(0<=i<M.nx and 0<=k<M.nz): return []
    c=M.sol[i,:,k];a=M.air_[i,:,k];F=[float(M.Y[j+1]) for j in range(M.ny-1) if c[j] and not c[j+1] and a[j+1]>=0];r=[]
    for q in M.ramps:
        a,b,c,d=q['b']
        if a<=x<=c and b<=z<=d: f=(x-a)/(c-a) if q['ax']=='x' else (z-b)/(d-b);r.append(q['y0']+(q['y1']-q['y0'])*f)
    for y in r: F=[f for f in F if f>y+.05 or f<y-2.6 or f<min(y,0)-9];F=[f for f in F if not (y-3.6<f<y+.05)];F.append(y)
    return sorted(F)
@njit(cache=True)
def _rect(x,z,b):
    """distance from a point to a turned rectangle (0 inside)"""
    dx=x-b[0];dz=z-b[1];c=b[4];s=b[5];u=abs(dx*c-dz*s)-b[2];v=abs(dx*s+dz*c)-b[3]
    return math.hypot(max(u,0.),max(v,0.))
@njit(cache=True)
def _walk(H,bx,x0,z0,rad,st):
    A,B,L=H.shape;ok=np.zeros((A,B,L),np.bool_)
    for i in range(A):
        for j in range(B):
            x=x0+(i+.5)*st;z=z0+(j+.5)*st
            for l in range(L):
                y=H[i,j,l]
                if y<-90: continue
                g=True
                for k in range(len(bx)):
                    b=bx[k]
                    if b[7]>y+.46 and b[6]<y+1.74 and abs(b[0]-x)<b[8]+rad and abs(b[1]-z)<b[8]+rad and _rect(x,z,b)<rad: g=False;break
                ok[i,j,l]=g
    return ok
@njit(cache=True)
def near_(H,ok,i,j,y,tol):
    A,B,L=H.shape
    if i<0 or j<0 or i>=A or j>=B: return -1
    b=-1;d=tol
    for l in range(L):
        if ok[i,j,l] and abs(H[i,j,l]-y)<=d: d=abs(H[i,j,l]-y);b=l
    return b
@njit(cache=True)
def line(H,ok,i0,j0,l0,i1,j1,l1):
    """can one walk straight"""
    n=int(max(abs(i1-i0),abs(j1-j0))*2)
    if n==0: return l0==l1
    y=H[i0,j0,l0]
    for k in range(1,n+1):
        t=k/n;a=i0+(i1-i0)*t;b=j0+(j1-j0)*t;i=int(math.floor(a+.5));j=int(math.floor(b+.5));l=near_(H,ok,i,j,y,.45)
        if l<0: return False
        y=H[i,j,l]
        # corners: do not cut them
        fa=a+.5-math.floor(a+.5);fb=b+.5-math.floor(b+.5)
        if abs(fa-.5)>.32 and near_(H,ok,i+(1 if fa>.5 else -1),j,y,.6)<0: return False
        if abs(fb-.5)>.32 and near_(H,ok,i,j+(1 if fb>.5 else -1),y,.6)<0: return False
    return abs(y-H[i1,j1,l1])<.3
@njit(cache=True)
def flood(H,ok,I,J,L_):
    A,B,L=H.shape;S=np.zeros((A,B,L),np.bool_);st=[(I,J,L_)];S[I,J,L_]=True
    while st:
        i,j,l=st.pop()
        for a in range(-1,2):
            for b in range(-1,2):
                if a==0 and b==0: continue
                k=near_(H,ok,i+a,j+b,H[i,j,l],.45)
                if k<0 or S[i+a,j+b,k]: continue
                if a!=0 and b!=0 and (near_(H,ok,i+a,j,H[i,j,l],.5)<0 or near_(H,ok,i,j+b,H[i,j,l],.5)<0): continue
                S[i+a,j+b,k]=True;st.append((i+a,j+b,k))
    return S
@njit(cache=True)
def cover(H,ok,C,P,R):
    """which cells every candidate sees along the floor"""
    n=len(C);m=len(P);O=np.zeros((n,m),np.bool_)
    for a in range(n):
        for b in range(m):
            dx=C[a,0]-P[b,0];dz=C[a,1]-P[b,1]
            if dx*dx+dz*dz>R*R: continue
            O[a,b]=line(H,ok,C[a,0],C[a,1],C[a,2],P[b,0],P[b,1],P[b,2])
    return O
def track(H,ok,A,G,wd):
    """the shortest way over the squares from one of A to one of G, off the walls where it can be"""
    import heapq
    A=[tuple(int(v) for v in q) for q in A];D={q:0. for q in A};pr={};h=[(0.,q) for q in A];heapq.heapify(h);done=set()
    while h:
        c,q=heapq.heappop(h)
        if q in done: continue
        done.add(q)
        if q in G and q not in A:
            P=[q]
            while q in pr: q=pr[q];P.append(q)
            return P[::-1]
        i,j,l=q;y=H[i,j,l]
        for a in range(-1,2):
            for b in range(-1,2):
                if a==0 and b==0: continue
                k=near_(H,ok,i+a,j+b,y,.45)
                if k<0: continue
                if a and b and (near_(H,ok,i+a,j,y,.5)<0 or near_(H,ok,i,j+b,y,.5)<0): continue
                w=(i+a,j+b,int(k));e=c+math.hypot(a,b)*(1+.6/max(float(wd[w]),.5))
                if e<D.get(w,1e9): D[w]=e;pr[w]=q;heapq.heappush(h,(e,w))
    return None
def nav(M,start,log=print):
    t=time.time();S=solids(M);bx=[]
    for b in S: bx.append(((b[0]+b[1])/2,(b[4]+b[5])/2,(b[1]-b[0])/2,(b[5]-b[4])/2,0.,b[2],b[3],getattr(M,'gm',0) if b[3]<.01 else 0,3))
    for c in M.col: bx.append((c['x'],c['z'],c['hx'],c['hz'],c['a'],c['y0'],c['y1'],c['m'],c['f']))
    bx=np.array(bx,float);q=np.stack([bx[:,0],bx[:,1],bx[:,2],bx[:,3],np.cos(bx[:,4]),np.sin(bx[:,4]),bx[:,5],bx[:,6],np.hypot(bx[:,2],bx[:,3])],1);P=[o for o in M.ops if o['a']];x0=math.floor(min(o['b'][0] for o in P))-1;x1=math.ceil(max(o['b'][2] for o in P))+1;z0=math.floor(min(o['b'][1] for o in P))-1;z1=math.ceil(max(o['b'][3] for o in P))+1;A,B=int((x1-x0)/ST),int((z1-z0)/ST);L=3;H=np.full((A,B,L),-99.);log('boxes',len(S),'+',len(M.col),round(time.time()-t,1))
    for i in range(A):
        for j in range(B):
            F=[f for f in floors(M,x0+(i+.5)*ST,z0+(j+.5)*ST) if f>-2.6 and f<9]
            for l,y in enumerate(F[:L]): H[i,j,l]=y
    ok=_walk(H,q,x0,z0,.36,ST)
    if getattr(M,'dor',None):
        import dor;dor.forced(M,H,ok,x0,z0,q)
    def at(x,z,y=None):
        i,j=int((x-x0)/ST),int((z-z0)/ST);b=[l for l in range(L) if ok[i,j,l]]
        return i,j,(b[0] if y is None else min(b,key=lambda l:abs(H[i,j,l]-y))) if b else None
    s=at(*start);R=flood(H,ok,*s);log('walkable',ok.sum(),'reached',R.sum(),round(time.time()-t,1));std=ok.copy();ok=R
    # way points
    C=np.argwhere(ok);from scipy import ndimage as ndi
    d=np.zeros(ok.shape)
    for l in range(L): d[...,l]=ndi.distance_transform_edt(ok[...,l] if l==0 else ok.any(2))
    wd=d[C[:,0],C[:,1],C[:,2]];c=C[(C[:,0]%2==0)&(C[:,1]%2==0)|(wd<2.1)&((C[:,0]+C[:,1])%2==0)];cd=d[c[:,0],c[:,1],c[:,2]];O=cover(H,ok,c.astype(np.int64),C.astype(np.int64),17.);log('views',O.shape,round(time.time()-t,1))
    un=np.ones(len(C),bool);W_=[];w=(.4+.6*np.minimum(cd/4,1))
    OT=O.T.copy();cnt=O.sum(1).astype(np.int64)
    while un.any():
        g=cnt*w;k=int(np.argmax(g))
        if g[k]<=1.5: break
        W_.append(k);nw=un&O[k];un&=~O[k];cnt-=OT[nw].sum(0)
    W_=[tuple(c[k]) for k in W_];log('points',len(W_),'left',un.sum())
    # links; join the parts through cells that both see
    def links(W_):
        n=len(W_);E=np.zeros((n,n))
        for a in range(n):
            for b in range(a):
                D=math.hypot(W_[a][0]-W_[b][0],W_[a][1]-W_[b][1])*ST
                if D<17 and line(H,ok,*W_[a],*W_[b]) and line(H,ok,*W_[b],*W_[a]): E[a,b]=E[b,a]=D+abs(H[W_[a]]-H[W_[b]])
        return E
    from scipy.sparse.csgraph import dijkstra,connected_components
    CC=C.astype(np.int64);sub=(C[:,0]+C[:,1])%2==0;sub|=wd<2.1;CC=CC[sub];wd=wd[sub];C=C[sub];E=links(W_);V=cover(H,ok,np.array(W_,np.int64),CC,17.);cost=.8/np.maximum(wd,.5);dd=lambda w:np.hypot(w[0]-CC[:,0],w[1]-CC[:,1])*ST;DD=np.array([dd(w) for w in W_]);DD[~V]=1e9;PM={}
    for it in range(90):
        G=dijkstra(E);best=(1.35 if it>25 else 1.22,None);n=len(W_)
        for a in range(n):
            for b in range(a):
                if E[a,b]>0: continue
                if (a,b) not in PM: s_=DD[a]+DD[b];k=int(np.argmin(s_+cost));PM[a,b]=(k,s_[k])
                k,sv=PM[a,b]
                if sv>1e8: continue
                r=min(G[a,b],999)/max(sv,1.)
                if r>best[0]: best=(r,k)
        if best[1] is None: break
        w=tuple(C[best[1]]);n=len(W_);W_.append(w);E2=np.zeros((n+1,n+1));E2[:n,:n]=E
        for b in range(n):
            D=math.hypot(w[0]-W_[b][0],w[1]-W_[b][1])*ST
            if D<17 and line(H,ok,*w,*W_[b]) and line(H,ok,*W_[b],*w): E2[n,b]=E2[b,n]=D+abs(H[w]-H[W_[b]])
        E=E2;v=cover(H,ok,np.array([w],np.int64),CC,17.)[0];d1=dd(w);d1[~v]=1e9;DD=np.vstack([DD,d1])
    # a part that nobody sees through one cell: along the shortest way over the squares
    dead=set()
    for it in range(40):
        nc,lb=connected_components(E)
        if nc<2: break
        big=np.argmax(np.bincount(lb));sm=[i for i in range(len(W_)) if lb[i]!=big and i not in dead]
        if not sm: break
        P=track(H,ok,[W_[i] for i in sm if lb[i]==lb[sm[0]]],{tuple(W_[i]):i for i in range(len(W_)) if lb[i]!=lb[sm[0]]},d)
        if P is None: log('NOT JOINED',W_[sm[0]]);dead|={i for i in sm if lb[i]==lb[sm[0]]};continue
        k=0;new=[]
        while k<len(P)-1:
            j=len(P)-1
            while j>k+1 and not (math.hypot(P[k][0]-P[j][0],P[k][1]-P[j][1])*ST<16.5 and line(H,ok,*P[k],*P[j]) and line(H,ok,*P[j],*P[k])): j-=1
            k=j
            if k<len(P)-1: new.append(P[k])
        n0=len(W_);W_+=[tuple(int(v) for v in q) for q in new];E2=np.zeros((len(W_),len(W_)));E2[:n0,:n0]=E
        for a in range(n0,len(W_)):
            for b in range(a):
                D=math.hypot(W_[a][0]-W_[b][0],W_[a][1]-W_[b][1])*ST
                if D<17 and line(H,ok,*W_[a],*W_[b]) and line(H,ok,*W_[b],*W_[a]): E2[a,b]=E2[b,a]=D+abs(H[W_[a]]-H[W_[b]])
        for u_,v_ in zip([P[0]]+new,new+[P[-1]]): # the pieces of the way itself are links for sure
            a_,b_=W_.index(tuple(u_)),W_.index(tuple(v_));E2[a_,b_]=E2[b_,a_]=max(E2[a_,b_],math.hypot(u_[0]-v_[0],u_[1]-v_[1])*ST+abs(H[tuple(u_)]-H[tuple(v_)]))
        E=E2;log('joined by',len(new),'points at',[(round(x0+(a+.5)*ST,1),round(float(H[a,b,l]),1),round(z0+(b+.5)*ST,1)) for a,b,l in new[:6]])
    C=np.argwhere(ok);CC=C.astype(np.int64);nc,_=connected_components(E);log('points',len(W_),'links',int((E>0).sum()/2),'parts',nc,round(time.time()-t,1));V=cover(H,ok,np.array(W_,np.int64),CC,17.);PW=np.array(W_,float);DD=np.hypot(PW[:,None,0]-CC[None,:,0],PW[:,None,1]-CC[None,:,1]);DD[~V]=1e9;no,ty=(255,np.uint8) if len(W_)<255 else (65535,np.uint16);own=np.full(ok.shape,no,ty);own[C[:,0],C[:,1],C[:,2]]=np.where(DD.min(0)<1e8,DD.argmin(0),no);log('cells without a point',int((own[ok]==no).sum()))
    return dict(H=H,ok=ok,std=std,x0=x0,z0=z0,st=ST,box=bx,own=own,W=np.array([(x0+(a+.5)*ST,H[a,b,l],z0+(b+.5)*ST) for a,b,l in W_]),E=E,cells=C)
def reown(N):
    """the nearest seen way point of every cell once more (old files kept it in one byte)"""
    H,ok,W=N['H'],N['ok'],N['W'];C=np.argwhere(ok);PW=[]
    for x,y,z in W: i,j=int(round((x-N['x0'])/ST-.5)),int(round((z-N['z0'])/ST-.5));PW.append((i,j,int(np.argmin(np.where(ok[i,j],abs(H[i,j]-y),1e9)))))
    PW=np.array(PW,np.int64);V=cover(H,ok,PW,C.astype(np.int64),17.);DD=np.hypot(PW[:,None,0]-C[None,:,0],PW[:,None,1]-C[None,:,1]).astype(float);DD[~V]=1e9;no,ty=(255,np.uint8) if len(W)<255 else (65535,np.uint16);own=np.full(ok.shape,no,ty);own[C[:,0],C[:,1],C[:,2]]=np.where(DD.min(0)<1e8,DD.argmin(0),no);N['own']=own;return N
def picture(M,N,file,k=6):
    from PIL import Image,ImageDraw
    H,ok=N['H'],N['ok'];A,B,L=H.shape;im=np.full((B,A,3),40,np.uint8)
    for l in range(L):
        o=ok[...,l].T;y=H[...,l].T;im[o]=np.stack([120+np.clip(y[o]*30,0,130),150-np.clip(y[o]*10,0,60),110+0*y[o]],1).astype(np.uint8)
    I=Image.fromarray(im).resize((A*k,B*k),Image.NEAREST);d=ImageDraw.Draw(I);f=lambda x,z:((x-N['x0'])/N['st']*k,(z-N['z0'])/N['st']*k)
    for b in N['box']:
        if b[8]!=3: continue
        c,s=math.cos(b[4]),math.sin(b[4]);d.polygon([f(b[0]+u*b[2]*c+v*b[3]*s,b[1]-u*b[2]*s+v*b[3]*c) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],outline=(230,180,90))
    W_=N['W'];E=N['E']
    for a in range(len(W_)):
        for b in range(a):
            if E[a,b]>0: d.line([f(W_[a][0],W_[a][2]),f(W_[b][0],W_[b][2])],fill=(90,140,220))
    for w in W_: x,y=f(w[0],w[2]);d.ellipse([x-4,y-4,x+4,y+4],fill=(250,80,60))
    I.save(file)
if __name__=='__main__':
    import sys,importlib
    m=importlib.import_module(sys.argv[1]);M=m.layout();M.build();m.pre(M);M.dress(3);m.props(M);N=nav(M,m.START);picture(M,N,'../qk/_n.png')
