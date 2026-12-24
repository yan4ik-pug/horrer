"""what can be seen from the places of the game: drops the rest, draws lists for every 4 x 4 m"""
import numpy as np,math,time
from multiprocessing import Pool
from rt import RT
S={}
def eyes(N,r):
    H,ok=N['H'],N['ok'];C=np.argwhere(ok);y=H[C[:,0],C[:,1],C[:,2]];x=N['x0']+(C[:,0]+.5)*N['st'];z=N['z0']+(C[:,1]+.5)*N['st'];return np.stack([x,y,z],1)
def pts(V,F,I,r):
    """random places on the triangles"""
    a=r.random(len(I));b=r.random(len(I));k=a+b>1;a[k]=1-a[k];b[k]=1-b[k];f=F[I];return V[f[:,0]]+(V[f[:,1]]-V[f[:,0]])*a[:,None]+(V[f[:,2]]-V[f[:,0]])*b[:,None]
def _cw(V,F,o):
    a=np.sqrt(np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)*.5);return np.concatenate([[0],np.cumsum(a[o])])
def _pick(O,lo,hi,r):
    """half of the samples take any triangle, half prefer the big ones"""
    a=lo+(r.random(len(O))*(hi-lo)).astype(int);c=S['cw'];b=np.clip(np.searchsorted(c,c[lo]+r.random(len(O))*(c[hi]-c[lo]),side='right')-1,lo,hi-1);return S['T'][np.where(r.random(len(O))<.5,a,b)]
def _see(a):
    """for objects with triangle ranges: is any of the random places seen from a random eye"""
    ids,n,seed,nearf=a;r=np.random.default_rng(seed);V,F,P,gn,E=S['V'],S['F'],S['P'],S['gn'],S['E'];O=np.repeat(ids,n);lo,hi=P[O],P[O+1];T=_pick(O,lo,hi,r);p=pts(V,F,T,r);e=E[r.integers(len(E),size=len(O))]
    if nearf:
        # eyes close to the object
        c=S['c'][O];q=E[r.integers(len(E),size=(6,len(O)))];d=((q[...,[0,2]]-c[None][...,[0,2]])**2).sum(2);e=q[d.argmin(0),np.arange(len(O))]
    e=e+np.stack([r.uniform(-.5,.5,len(O)),np.array([1.,1.6,1.6,2.9,4.2])[r.integers(5,size=len(O))],r.uniform(-.5,.5,len(O))],1);d=e-p;f=((d*gn[T]).sum(1)>0)|S['two'][T];k=np.where(f)[0];l=np.linalg.norm(d[k],axis=1);u=d[k]/l[:,None];v=~S['rt'].occ((p[k]+u*.02).astype(np.float32),u.astype(np.float32),(l-.03).astype(np.float32));out=np.zeros(len(O),bool);out[k]=v;return out.reshape(-1,n).any(1)
def seen(V,F,K,obj,E,rounds=(24,60,160,400),log=print):
    """obj: number of the object of every triangle -> objects that are ever seen"""
    n=obj.max()+1;o=np.argsort(obj,kind='stable');P=np.searchsorted(obj[o],np.arange(n+1));kf=K[F[:,0]];g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;c=np.zeros((n,3));cc=V[F].mean(1);cn=np.bincount(obj,minlength=n)
    for j in range(3): c[:,j]=np.bincount(obj,cc[:,j],n)/np.maximum(cn,1)
    S.update(V=V,F=F,T=o,P=P,gn=g,E=E,rt=RT(V,F[kf<1.5]),c=c,two=kf>=1.5,cw=_cw(V,F,o));vis=np.zeros(n,bool);todo=np.where(P[1:]>P[:-1])[0]
    for i,m in enumerate(rounds):
        if not len(todo): break
        J=[(x,m,i*1000+j,j%2) for j,x in enumerate(np.array_split(np.concatenate([todo,todo]),16)) if len(x)]
        with Pool(4) as p: R=p.map(_see,J)
        for (x,_,_,_),v in zip(J,R): vis[x[v]]=True
        todo=todo[~vis[todo]]
    return vis
def _pvs(a):
    cells,n,seed=a;r=np.random.default_rng(seed);V,F,P,gn=S['V'],S['F'],S['P'],S['gn'];m=len(P)-1;out=np.zeros((len(cells),m),bool)
    for ci,c in enumerate(cells):
        E=S['cell'][c]
        for k in n:
            t=np.where(~out[ci]&(P[1:]>P[:-1]))[0]
            if not len(t): break
            O=np.repeat(t,k);lo,hi=P[O],P[O+1];T=_pick(O,lo,hi,r);p=pts(V,F,T,r);e=E[r.integers(len(E),size=len(O))]+np.stack([r.uniform(-.6,.6,len(O)),np.array([.9,1.6,1.6,2.9])[r.integers(4,size=len(O))],r.uniform(-.6,.6,len(O))],1);d=e-p;f=((d*gn[T]).sum(1)>0)|S['two'][T];q=np.where(f)[0]
            if not len(q): continue
            l=np.linalg.norm(d[q],axis=1);u=d[q]/l[:,None];v=~S['rt'].occ((p[q]+u*.02).astype(np.float32),u.astype(np.float32),(l-.03).astype(np.float32));out[ci,O[q[v]]]=True
    return out
def pvs(V,F,K,chunk,E,cs=4.,n=(40,160,500),occ=None):
    """lists of chunks for the cells of the ground plan"""
    m=chunk.max()+1;o=np.argsort(chunk,kind='stable');P=np.searchsorted(chunk[o],np.arange(m+1));kf=K[F[:,0]];g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);ar=np.linalg.norm(g,axis=1);g/=ar[:,None]+1e-12;k=np.floor(E[:,[0,2]]/cs).astype(int);u,i=np.unique(k,axis=0,return_inverse=True);i=i.ravel();cell=[E[i==j] for j in range(len(u))];S.update(cw=_cw(V,F,o),V=V,F=F,T=o,P=P,gn=g,rt=occ or RT(V,F[kf<1.5]),two=kf>=1.5,cell=cell);J=[(x,n,j) for j,x in enumerate(np.array_split(np.arange(len(u)),24))]
    with Pool(4) as p: R=np.concatenate(p.map(_pvs,J,chunksize=1))
    # neighbours are added so that nothing pops in at the border
    D={tuple(c):j for j,c in enumerate(u)};Q=R.copy()
    for (a,b),j in D.items():
        for dx in (-1,0,1):
            for dz in (-1,0,1):
                t=D.get((a+dx,b+dz))
                if t is not None: Q[j]|=R[t]
    return u,Q
