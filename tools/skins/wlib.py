import json,base64,io,numpy as np,os
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));GD=json.load(open(os.path.join(HERE,'..','gamedata.json')))
FLIP={'m4','tpm','xm'}
KN=['kn0','kn1','kn2','kn3','kn4','kn5','kn6','kuk']
def dec(s,t): return np.frombuffer(base64.b64decode(s),t)
def load(k):
    d=GD['M'][k];P=dec(d['p'],np.uint16).reshape(-1,3).astype(np.float64)/65535*d['sc']+np.array(d['mn'])
    N=dec(d['n'],np.int8).reshape(-1,3).astype(np.float64)/127;N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
    U=dec(d['u'],np.uint16).reshape(-1,2).astype(np.float64)/65535
    if d.get('umn'): U=U*np.array(d['usc'])+np.array(d['umn'])
    I=dec(d['i'],np.uint32 if d.get('i32') else np.uint16).astype(np.int64).reshape(-1,3)
    gr=d.get('gr') or [[0,I.size,0]];mi=np.zeros(len(I),int)
    for s,c,m in gr: mi[s//3:(s+c)//3]=m
    keep=np.ones(len(I),bool)
    if k=='aug':
        y=P[I][:,:,1].mean(1);nx=N[I][:,:,0].mean(1);keep=~((y>12.3)&(np.abs(nx)>.85))
    I=I[keep];mi=mi[keep]
    T=[]
    for t in d['tl']:
        if t: T.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(t.split(',')[1]))).convert('RGB')).astype(np.float32)/255)
        else: T.append(None)
    # to a common frame: x forward (muzzle or blade tip), y up, z to the right hand side; length 1
    if k in KN: Q=np.stack([-P[:,2],P[:,1],P[:,0]],1);NN=np.stack([-N[:,2],N[:,1],N[:,0]],1)
    else:
        s=-1 if k in FLIP else 1;Q=np.stack([P[:,0]*s,P[:,1],P[:,2]*s],1);NN=np.stack([N[:,0]*s,N[:,1],N[:,2]*s],1)
    lo=Q[np.unique(I)].min(0);hi=Q[np.unique(I)].max(0);L=hi[0]-lo[0];Q=(Q-np.array([lo[0],lo[1],(lo[2]+hi[2])/2]))/L
    return dict(k=k,P=Q,N=NN,U=U,I=I,mi=mi,T=T,size=(hi-lo)/L,raw=P,rawN=N)
def weld(P,tol=1e-4):
    q=np.round(P/tol).astype(np.int64);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);return f,inv.reshape(-1)
def comps(P,I,tol=1e-4):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    f,inv=weld(P,tol);F=inv[I];n=len(f);e=np.concatenate([F[:,[0,1]],F[:,[1,2]]]);g=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n));c,l=connected_components(g,directed=False);return l[F[:,0]],c
def samp(T,uv):
    h,w=T.shape[:2];u=(uv[:,0]%1)*w-.5;v=(uv[:,1]%1)*h-.5;x0=np.floor(u).astype(int);y0=np.floor(v).astype(int);fx=(u-x0)[:,None];fy=(v-y0)[:,None]
    g=lambda x,y:T[y%h,x%w];return (g(x0,y0)*(1-fx)+g(x0+1,y0)*fx)*(1-fy)+(g(x0,y0+1)*(1-fx)+g(x0+1,y0+1)*fx)*fy
def mesh(m):
    import trimesh;return trimesh.Trimesh(m['P'],m['I'],process=False)
def cast(m,W,side=1,mg=.02):
    """orthographic view from the side: returns pixel grid of triangle ids and barycentrics"""
    import trimesh;from trimesh.ray.ray_pyembree import RayMeshIntersector
    t=mesh(m);sz=m['size'];x0,x1=-mg,1+mg;y0,y1=-mg,sz[1]+mg;H=int(round(W*(y1-y0)/(x1-x0)));xs=np.linspace(x0,x1,W) if side>0 else np.linspace(x1,x0,W);ys=np.linspace(y1,y0,H);X,Y=np.meshgrid(xs,ys)
    O=np.stack([X.ravel(),Y.ravel(),np.full(X.size,side*3.)],1);D=np.tile([0,0,-side],(X.size,1)).astype(float)
    r=RayMeshIntersector(t);loc,ri,ti=r.intersects_location(O,D,multiple_hits=False);tid=np.full(X.size,-1);tid[ri]=ti;hit=np.zeros((X.size,3));hit[ri]=loc;return tid.reshape(H,W),hit.reshape(H,W,3)
def bary(m,tid,hit):
    A=m['P'][m['I'][tid]];v0=A[:,1]-A[:,0];v1=A[:,2]-A[:,0];v2=hit-A[:,0];d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);dn=d00*d11-d01*d01;dn[dn==0]=1;v=(d11*d20-d01*d21)/dn;w=(d00*d21-d01*d20)/dn;return np.stack([1-v-w,v,w],1)
