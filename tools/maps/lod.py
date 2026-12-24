"""simpler versions of the models for far away: the same corners, fewer triangles"""
import numpy as np,subprocess,tempfile,os,json,zlib,base64,sys
from numba import njit
from geo import *
S='/tmp/claude-0/s/820588600785/scratchpad/'
LV=((.022,.05),(.075,.17))    # (error, smallest part) in metres for the middle and the far distance
def _parts(V,F):
    """size of the connected part of every triangle"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    _,w=np.unique(np.round(V*2000).astype(np.int64),axis=0,return_inverse=True);w=w.ravel();n=w.max()+1;f=w[F];g=coo_matrix((np.ones(len(f)*2),(np.concatenate([f[:,0],f[:,1]]),np.concatenate([f[:,1],f[:,2]]))),(n,n));_,l=connected_components(g,directed=False);m=l.max()+1;lo=np.full((m,3),1e9);hi=-lo
    for j in range(3): np.minimum.at(lo[:,j],l,np.array([np.nan]*0) if 0 else _pos(V,w,n)[:,j]);np.maximum.at(hi[:,j],l,_pos(V,w,n)[:,j])
    return np.linalg.norm(hi-lo,axis=1)[l[f[:,0]]]
def _pos(V,w,n):
    P=np.zeros((n,3));P[w]=V;return P
def lods(G_,log=None):
    """G_: list of (V,N,T,L,F solid, F leaf, scale) -> list of (F1,F2,leaf2)"""
    J=[];who=[];atl_=[i for i,k in enumerate(LAY) if k=='atl']
    for i,(V,N,T,L,F,E,s) in enumerate(G_):
        for q,(er,pr) in enumerate(LV):
            er,pr=er/s,pr/s;l=L[F[:,0]] if len(F) else np.zeros(0,int)
            for k in np.unique(l):
                f=F[l==k];u,x=np.unique(f,return_inverse=True);a=k in atl_
                J.append((V[u],np.c_[N[u],T[u]],x.reshape(-1),0. if a else er,pr));who.append((i,q,u))
    b=[np.array([len(J)],np.int32).tobytes()]
    for P,A,x,er,pr in J: b+=[np.array([len(P),len(x),round(er*1e6),round(pr*1e6)],np.int32).tobytes(),P.astype(np.float32).tobytes(),A.astype(np.float32).tobytes(),x.astype(np.uint32).tobytes()]
    d=tempfile.mkdtemp(dir=S);open(d+'/i','wb').write(b''.join(b));subprocess.run(['node',S+'n2/lod.mjs',d+'/i',d+'/o'],check=True);R=np.frombuffer(open(d+'/o','rb').read(),np.int32);os.remove(d+'/i');os.remove(d+'/o');os.rmdir(d)
    out=[[[],[],None] for _ in G_];o=0
    for i,q,u in who: n=R[o];out[i][q].append(u[R[o+1:o+1+n]].reshape(-1,3));o+=1+n
    for i,(V,N,T,L,F,E,s) in enumerate(G_):
        for q in (0,1): out[i][q]=np.concatenate(out[i][q]) if out[i][q] else np.zeros((0,3),int)
        out[i][2]=E[_parts(V,E)>.34/s] if len(E) else E
    return out

# ---------------------------------------------------------------- finished files of maps
T_={'i1':np.int8,'u1':np.uint8,'i2':np.int16,'u2':np.uint16,'i4':np.int32,'u4':np.uint32,'f4':np.float32}
def dec(h,B,k):
    """array of a map file: rows x columns"""
    o,r,c,t,d=h['s'][k];w=np.dtype(T_[t]).itemsize;a=np.frombuffer(B[o:o+r*c*w],np.uint8).reshape(w,-1).T.copy().view(T_[t]).reshape(c,r)
    if d: a=np.cumsum(a,1,dtype=a.dtype)
    return a.T
@njit(cache=True)
def _idx(A,t0,n,O):
    m=0
    for t in range(t0,t0+n):
        for c in range(3):
            x=m+A[t,c]
            if x>m: m=x
            O[t,c]=x
def unoct(a):
    x=a[:,0]/127.;y=a[:,1]/127.;z=1-np.abs(x)-np.abs(y);k=z<0;x2=np.where(k,(1-np.abs(y))*np.where(x<0,-1,1),x);y2=np.where(k,(1-np.abs(x))*np.where(y<0,-1,1),y);n=np.stack([x2,y2,z],1);return n/np.linalg.norm(n,axis=1)[:,None]
def addlod(f):
    from mk2 import Out
    o=json.load(open(f));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);lay=h['lay'];lib=dec(h,B,'lib');P=dec(h,B,'lP');N=unoct(dec(h,B,'lN').astype(float));T=dec(h,B,'lT')/196.;L=dec(h,B,'lM')[:,0];I=dec(h,B,'lI').astype(np.int32);iA=dec(h,B,'iA');iB=dec(h,B,'iB');X=np.zeros_like(I);LAY[:]=['atl' if k[:3]=='atl' else k for k in lay]
    v0=np.concatenate([[0],np.cumsum(lib[:,0])]);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])]);sc=np.zeros(len(lib));np.maximum.at(sc,iB[:,0],np.cbrt(np.abs(np.linalg.det(iA.reshape(-1,3,4)[:,:,:3]))));sc[sc==0]=1;A=[]
    for m in range(len(lib)):
        _idx(I,t0[m],t0[m+1]-t0[m],X);a,b=v0[m],v0[m+1];F=X[t0[m]:t0[m+1]];n=lib[m,1];A.append((P[a:b]/float(lib[m,3]),N[a:b],T[a:b],L[a:b],F[:n],F[n:],max(sc[m],1e-3)))
    R=lods(A);O=Out();O.n=len(B)
    for j in range(3):
        J=[np.diff(r[j].reshape(-1),prepend=0) for r in R];J=np.concatenate(J) if J else np.zeros(0,int);assert np.abs(J).max(initial=0)<32768;O.add('lJ%d'%(j+1),J.astype(np.int16),0)
    lb=np.concatenate([lib[:,:4],np.array([[len(r[0]),len(r[1]),len(r[2])] for r in R])],1).astype(np.int32);O.add('lib',lb,0);h['s'].update(O.h);b=B+b''.join(O.b);h['n']=len(b);o['d']=base64.b64encode(zlib.compress(b,9)[2:-4]).decode();json.dump(o,open(f,'w'),separators=(',',':'));k=iB[:,0]
    return dict(near=int((lb[k,1]).sum()),mid=int(lb[k,4].sum()),far=int(lb[k,5].sum()),leaf=int(lb[k,2].sum()),leaf_far=int(lb[k,6].sum()),kb=os.path.getsize(f)//1024)
if __name__=='__main__': print(addlod(sys.argv[1]))
