"""flat faces of a finished map whose picture is pulled into streaks (tops and thresholds of door and window holes) get a proper one: python3 uvfix.py file.json [write]"""
import sys,json,zlib,base64,numpy as np
from lod import dec,_idx,unoct
from uvdeg import stretch
def fix(P,N,U,M,X,tile,sk):
    """P metres, N unit normals, U int16 (1/512 m), M rows with the layer first; changes U; returns corners, area"""
    u=U.astype(float)/512;l=M[X[:,0],0];lf=(M[X[:,0],2]&128)>0;s0,s1,A,n=stretch(P,u,X);bad=(~np.isin(l,sk))&~lf&(A>1e-6)&(s0<.12)&(s1>.2)
    flat=(np.einsum('ijk,ik->ij',N[X],n)>.97).all(1);bad&=flat&(np.abs(n).max(1)>.97)      # only flat faces that look along an axis
    good=np.zeros(len(P),bool);good[X[~bad&(A>1e-9)].ravel()]=True;c=np.zeros(len(P),bool);c[X[bad].ravel()]=True
    # faces that share a corner with a proper one stay as they are, and so do their neighbours
    while 1:
        w=bad&good[X].any(1)
        if not w.any(): break
        bad&=~w;good[X[w].ravel()]=True
    c=np.unique(X[bad].ravel())
    if not len(c): return 0,0.
    nn=np.zeros_like(P);nn[X[bad].ravel()]=np.repeat(n[bad],3,0);a=np.abs(nn[c]).argmax(1);p=P[c];q=np.where((a==1)[:,None],p[:,[0,2]],np.where((a==0)[:,None],p[:,[2,1]],p[:,[0,1]]));t=np.asarray(tile,float)[M[c,0]]
    # keep the numbers small: whole tiles off, the same for all corners of a piece
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    f=X[bad];_,g=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),(len(P),len(P))),directed=False);g=np.unique(g[c],return_inverse=True)[1]
    for k in (0,1): m=np.full(g.max()+1,1e9);np.minimum.at(m,g,q[:,k]);q[:,k]-=np.floor(m[g]/t)*t
    assert np.abs(q).max()<63,np.abs(q).max()
    U[c]=np.round(q*512).astype(np.int16);return len(c),float(A[bad].sum())
def run(f,write=0):
    o=json.load(open(f));h=o['h'];B=bytearray(zlib.decompress(base64.b64decode(o['d']),-15));D=lambda k:dec(h,bytes(B),k);lay=h['lay'];sk=[i for i,k in enumerate(lay) if k[:3]=='atl' or k in('plain','water','glz')]
    def put(k,A):
        q,r,c,t,d=h['s'][k];x=A.T.copy()
        if d: y=x.copy();y[:,1:]=x[:,1:]-x[:,:-1];x=y
        w=x.dtype.itemsize;b=np.ascontiguousarray(x).view(np.uint8).reshape(-1,w).T.tobytes();assert len(b)==r*c*w;B[q:q+len(b)]=b
    L=D('lib');I=D('lI').astype(np.int32);X=np.zeros_like(I);v0=np.concatenate([[0],np.cumsum(L[:,0])]).astype(int);t0=np.concatenate([[0],np.cumsum(L[:,1]+L[:,2])]).astype(int)
    for m in range(len(L)): _idx(I,t0[m],t0[m+1]-t0[m],X);X[t0[m]:t0[m+1]]+=v0[m]
    U=D('lU').copy();chk=U.copy();put('lU',U);assert (D('lU')==chk).all()
    a=fix(D('lP').astype(float)/np.repeat(L[:,3].astype(float),L[:,0].astype(int))[:,None],unoct(D('lN')),U,D('lM').astype(int),X,h['tile'],sk);put('lU',U);assert (D('lU')==U).all()
    U=D('aU').copy();I=D('aI').astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);b=fix(D('aP').astype(float)/128,unoct(D('aN')),U,D('aM').astype(int),X,h['tile'],sk);put('aU',U);assert (D('aU')==U).all()
    if write: o['d']=base64.b64encode(zlib.compress(bytes(B),9)[2:-4]).decode();json.dump(o,open(f,'w'),separators=(',',':'))
    return 'models: corners %d area %.1f m2, walls: corners %d area %.1f m2'%(*a,*b)
if __name__=='__main__': print(sys.argv[1].split('/')[-1],run(sys.argv[1],len(sys.argv)>2))
