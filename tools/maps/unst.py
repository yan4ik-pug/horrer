"""surfaces that would lie in one plane in the finished file and flicker: snap() for walls, unstick() for models"""
import numpy as np
def snap(V,M,q=128):
    """places of the walls in 1/q m; what lies up to 12 mm before a wall stays at least one step before it"""
    o=np.round(V*q)
    for a,L in ((0,M.X),(1,M.Y),(2,M.Z)):
        L=np.unique(np.asarray(L,float));c=V[:,a].astype(float);i=np.clip(np.searchsorted(L,c),1,len(L)-1);g=np.where(np.abs(c-L[i-1])<np.abs(c-L[i]),L[i-1],L[i]);d=c-g;k=(np.abs(d)>.0009)&(np.abs(d)<.0125);o[k,a]=np.round(g[k]*q)+np.sign(d[k])*np.maximum(1,np.round(np.abs(d[k])*q))
    return o.astype(np.int16)
def unstick(V,F,L,T,up=.0028,tol=.0014):
    """V places, F triangles, L layers, T tints of a model -> new places; of two faces in one plane that look different the smaller one is lifted a little"""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    from shapely.strtree import STRtree
    P=V[F];n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);A=np.linalg.norm(n,axis=1);ok=A>2e-6;idx=np.where(ok)[0]
    if len(idx)<2: return V,0
    n=n[ok]/A[ok][:,None];P=P[ok];f=F[ok];A=A[ok]/2;d=(n*P[:,0]).sum(1)
    key=np.round(n*50).astype(int);od=np.lexsort((d,key[:,2],key[:,1],key[:,0]));kk=key[od];dd=d[od];br=np.concatenate([[True],(kk[1:]!=kk[:-1]).any(1)|(dd[1:]-dd[:-1]>tol)]);gr=np.cumsum(br)-1;out=V.copy();cnt=0
    st=np.where(br)[0];en=np.append(st[1:],len(od))
    for a,b in zip(st,en):
        if b-a<2: continue
        t=od[a:b];lo=L[f[t,0]];ti=T[f[t]].mean(1)
        if len(t)>900 or ((lo==lo[0]).all() and np.ptp(ti,axis=0).max()<.03): continue
        # pieces that hang together
        lab=np.arange(len(t));own={}
        for i,q in enumerate(t):
            for v in f[q]:
                if v in own:
                    x,y=lab[i],lab[own[v]]
                    if x!=y: lab[lab==max(x,y)]=min(x,y)
                else: own[v]=i
        U=np.unique(lab)
        if len(U)<2: continue
        m=n[t[0]];e1=np.cross(m,[0,1.,0] if abs(m[1])<.9 else [1.,0,0]);e1/=np.linalg.norm(e1);e2=np.cross(m,e1);pc=[]
        for u in U:
            q=t[lab==u];S=[Polygon(np.stack([P[z]@e1,P[z]@e2],1)) for z in q];g=unary_union([s for s in S if s.is_valid and s.area>1e-7]);pc.append((g,A[q].sum(),L[f[q[0],0]],T[f[q]].mean((0,1)),q))
        tr=STRtree([p[0] for p in pc]);lift=np.zeros(len(pc))
        for i in np.argsort([-p[1] for p in pc]): # from the biggest: later ones go over it
            for j in tr.query(pc[i][0]):
                if j==i or pc[j][1]>pc[i][1] or (pc[j][1]==pc[i][1] and j<i): continue
                if pc[i][2]==pc[j][2] and np.abs(pc[i][3]-pc[j][3]).max()<.03: continue
                if pc[i][0].is_empty or pc[j][0].is_empty: continue
                x=pc[i][0].intersection(pc[j][0]).area
                if x>1.2e-4: lift[j]=max(lift[j],lift[i]+up)
        for p,h in zip(pc,lift):
            if h>0: v=np.unique(f[p[4]]);out[v]+=m*min(h,.0085);cnt+=1
    return out,cnt
def walls(V,F,L,T,M,q=128,log=None):
    """places of the walls in 1/q m (whole numbers): snap(), then pieces that still fall into one plane and look different are put one step apart, the one that is really in front stays in front"""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    from shapely.strtree import STRtree
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    Z=snap(V,M,q).astype(np.int32);P=Z[F];same=(P==P[:,:1]).all(1);tot=0
    for a in range(3):
        b,c=[(1,2),(0,2),(0,1)][a];k=np.where(same[:,a]&~(same[:,b]|same[:,c]))[0];X=V[F[k]];n=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0])[:,a];g=np.abs(n)>1e-5;k=k[g];n=n[g];key=P[k,0,a]*2+(n>0);od=np.argsort(key,kind='stable');kk=key[od];st=np.where(np.concatenate([[True],kk[1:]!=kk[:-1]]))[0];en=np.append(st[1:],len(kk))
        for i0,i1 in zip(st,en):
            t=k[od[i0:i1]];sg=1 if kk[i0]&1 else -1
            if len(t)<2 or ((L[F[t,0]]==L[F[t[0],0]]).all() and np.ptp(T[F[t]].mean(1),axis=0).max()<.03): continue
            u,ix=np.unique(F[t],return_inverse=True);ix=ix.reshape(-1,3);_,lab=connected_components(coo_matrix((np.ones(len(t)*2),(np.concatenate([ix[:,0],ix[:,1]]),np.concatenate([ix[:,1],ix[:,2]]))),(len(u),len(u))),directed=False);lab=lab[ix[:,0]];pc=[]
            for m in np.unique(lab):
                w=t[lab==m];S=[s for s in (Polygon(V[F[z]][:,[b,c]]) for z in w) if s.is_valid and s.area>1e-6]
                if S: G=unary_union(S) if len(S)>1 else S[0];pc.append((G,float(G.area),L[F[w[0],0]],T[F[w]].mean((0,1)),w,float(V[F[w],a].mean()*sg)))
            if len(pc)<2: continue
            tr=STRtree([p[0] for p in pc]);up=np.zeros(len(pc),int);od_=sorted(range(len(pc)),key=lambda i:(round(pc[i][5],4),-pc[i][1]));rk={i:j for j,i in enumerate(od_)}
            for i in od_:
                for j in tr.query(pc[i][0]):
                    if j==i or rk[j]<rk[i] or (pc[i][2]==pc[j][2] and np.abs(pc[i][3]-pc[j][3]).max()<.03): continue
                    if pc[i][0].intersection(pc[j][0]).area>4e-4: up[j]=max(up[j],up[i]+1)
            for p,h in zip(pc,up):
                if h: Z[np.unique(F[p[4]]),a]+=sg*min(int(h),2);tot+=1
    if log: log('pieces of walls lifted',tot)
    return Z.astype(np.int16)
