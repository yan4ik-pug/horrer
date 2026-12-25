"""new shapes of single models put into a finished map file without a new bake (same corners and faces, only places, normals and uv change):
python3 libfix.py map5 "roof;stallK;stab5;wagonc" [write]   (texts of the keys)"""
import sys,pickle,json,zlib,base64,importlib,numpy as np
OLD='old' in sys.argv;sys.path[:0]=['../bt/mk24','.'] if OLD else ['.'];name=sys.argv[1];T=sys.argv[2].split(';');wr='write' in sys.argv
m=importlib.import_module(name);import geo,unst,place,facp,kit1,mk2;from mk2 import wrapuv,octa;from lod import dec,unoct
f=f'/home/user/horrer/m/{name[3:]}.json';import os;f0=f'../bt/m24/{name[3:]}.json';o=json.load(open(f0 if os.path.exists(f0) else f));h=o['h'];B=bytearray(zlib.decompress(base64.b64decode(o['d']),-15));M=pickle.load(open(f'{name}_2.pk','rb'))[0]
def new(k):
    if k[0]=='big' and k[1]=='roof':
        import map5 as m5;from kitf import house;from geo import hx
        if not m5.HOUSES: m5.layout()
        q=m5.HOUSES[k[2]];b=q.get('big',0);return house(q['w'],q['d'],q['h'],q['s'],hx(q['t']) if isinstance(q['t'],str) else q['t'],.55 if not b else .45,.45,q.get('chim',1),q.get('dorm',0),q.get('gab',3))
    if k[0]=='awn': return kit1.awning(k[2],1.1 if k[2]<2.5 else 1.4,.42 if k[2]<2.5 else .5,('b5452f','2f6f7a','c08a2e','5a7a4a')[k[1]],seed=k[1])
    if k[0]=='canopy': return facp.canopy(k[1],1.1 if k[1]==2. else 1.3 if k[1]==2.4 else 1.6)
    return place.KIND[k[0]][0](k[1],k[2])
keys=[];kid={}
for q in M.inst:
    if q['k'] not in kid: kid[q['k']]=len(keys);keys.append(q['k'])
if OLD:
    R={}
    for k in keys:
        if any(t in str(k) for t in T): g=new(k);g.fin();R[k]=(g.V,g.F,g.L,g.N,g.U,g.T)
    pickle.dump(R,open(f'../qk/_old_{name}.pk','wb'));print('old models',len(R));sys.exit()
OM=pickle.load(open(f'../qk/_old_{name}.pk','rb'))
def corners(g,q):
    """which corners of the whole old model q are left in the pruned one g, in order"""
    V,F,L,N,U=q[:5];K=lambda v,n,l,u:np.round(np.concatenate([v,n,l[:,None],u],1),5);a,b=K(g.V,g.N,g.L,g.U),K(V,N,L,U);j=0;out=np.empty(len(a),int)
    if len(a)==len(b) and np.abs(a-b).max()<2e-5: return np.arange(len(a))
    for i in range(len(a)):
        while j<len(b) and np.abs(a[i]-b[j]).max()>2e-5: j+=1
        if j>=len(b): return None
        out[i]=j;j+=1
    return out
A={k:dec(h,B,k).copy() for k in('lP','lN','lU','lT')};lib=dec(h,B,'lib');at=np.concatenate([[0],np.cumsum(lib[:,0])]);n=0;ndoor=len(lib)-len(keys)
def put(k,a):
    o_,r,c,t,d=h['s'][k];a=np.ascontiguousarray(a.astype(t));assert a.shape==(r,c);x=a
    if d: y=x.copy();y[1:]=x[1:]-x[:-1];x=y
    w=a.dtype.itemsize;b=(x.T.copy().view(np.uint8).reshape(-1,w).T.copy() if w>1 else x.T.copy().view(np.uint8)).tobytes();assert len(b)==r*c*w;B[o_:o_+len(b)]=b
for k in('lP','lN','lU','lT'): z=bytes(B);put(k,A[k]);assert z==bytes(B),k     # the encoder gives back the same bytes
print('models',len(keys),'+ doors',ndoor)
live=unoct(A['lN'][:,:2].astype(float));LL=dec(h,B,'lM')[:,0]
from scipy.spatial import cKDTree
def find(q):
    """the model of the live file that is made of corners of q (when the pickle belongs to another state): number, corners"""
    V,F,L,N,U=q[:5];t=cKDTree(np.concatenate([V,N*.08,L[:,None]*9.],1));R=[]
    for i in range(len(lib)):
        n_=lib[i,0]
        if n_>len(V) or n_<.45*len(V): continue
        r=slice(at[i],at[i+1]);d,c=t.query(np.concatenate([A['lP'][r]/lib[i,3],live[r]*.08,LL[r,None]*9.],1),distance_upper_bound=.012)
        if np.isfinite(d).all(): R.append((-n_,i,c))
    return sorted(R,key=lambda x:x[:2])
FIND='find' in sys.argv;used=set()
for k in keys:
    if not any(t in str(k) for t in T): continue
    g=M.lib[k];g2=new(k);g2.fin();i=kid[k]
    q=OM[k]
    if len(g2.V)!=len(q[0]) or len(g2.F)!=len(q[1]): print('NOT THE SAME',k,len(q[0]),len(g2.V),len(q[1]),len(g2.F));continue
    if (g2.F!=q[1]).any(): d=(g2.F!=q[1]).any(1).sum();s=(np.sort(g2.F,1)!=np.sort(q[1],1)).any();print('  faces turned',d,'OTHER CORNERS' if s else '',str(k)[:50])
    if FIND:
        R=[x for x in find(q) if x[1] not in used]
        if not R: print('not in the live file',k);continue
        _,i,c=R[0];used.add(i);r=slice(at[i],at[i+1]);sc=lib[i,3];V=g2.V[c];d=V-q[0][c];ch=np.abs(d).max(1)>1e-4;x=A['lP'][r].copy();x[ch]=np.round(x[ch]+d[ch]*sc);A['lP'][r]=x;N=octa(g2.N[c]);cn=np.abs(g2.N[c]-q[3][c]).max(1)>1e-3;x=A['lN'][r].copy();x[cn,:2]=N[cn];A['lN'][r]=x;n+=1
        iB=dec(h,B,'iB');print(f"{str(k)[:50]:52s} live model {i:4d} corners {len(c):5d} of {len(q[0]):5d} moved {int(ch.sum()):5d} most {np.abs(d).max():.3f} m, copies {int((iB[:,0]==i).sum())} ({sum(q_['k']==k for q_ in M.inst)}) other finds {[x[1] for x in R[1:]]}");continue
    c=corners(g,q)
    if c is None: print('NO MATCH',k,len(g.V),len(q[0]));continue
    class Q_: pass
    w_=Q_();w_.V,w_.N,w_.L,w_.U,w_.T=[getattr(g2,a_)[c] for a_ in 'VNLUT'];g2=w_
    F=g.F;kk=g.K[F[:,0]]>1.5;F=np.concatenate([F[~kk],F[kk]]);od=F.ravel();_,ix=np.unique(od,return_index=True);vs=od[np.sort(ix)];nw=np.full(len(g.V),-1);nw[vs]=np.arange(len(vs));F=nw[F]
    if lib[i,0]!=len(vs): print('OTHER NUMBER',k,lib[i,0],len(vs));continue
    sc=lib[i,3];r=slice(at[i],at[i+1]);p0=np.round(g.V[vs]*sc);e=np.abs(A['lP'][r]-p0).max()/sc
    if e>.02: print('OTHER PLACES',k,round(float(e),3));continue
    V=g2.V[vs];assert np.abs(V).max()*sc<32767,k;Q=unst.unstick(V,F,g2.L[vs],g2.T[vs])[0] if sc==1024 else V
    mv_=np.abs(V-g.V[vs]).max(1);A['lP'][r]=np.round(Q*sc).astype(np.int16);N=octa(g2.N[vs]);ch=(np.abs(g2.N[vs]-g.N[vs]).max(1)>1e-4);x=A['lN'][r].copy();x[ch,:2]=N[ch];A['lN'][r]=x
    if x.shape[1]>2: print('normals have',x.shape[1],'columns')
    U=np.clip(np.round(wrapuv(g2.U[vs],F,g2.L[vs],len(vs))*512),-32767,32767).astype(np.int16);uc=np.abs(g2.U[vs]-g.U[vs]).max(1)>1e-5;x=A['lU'][r].copy();x[uc]=U[uc] if uc.all() or True else 0;A['lU'][r]=np.where(uc.any(),U,A['lU'][r]);n+=1;rt_=g2.T/np.maximum(q[5][c],1e-3);tc_=np.abs(rt_-1).max(1)>.004;x=A['lT'][r].astype(float);x[tc_,:3]*=rt_[tc_];A['lT'][r]=np.clip(np.round(x),0,255).astype(np.uint8);mv_t=int(tc_.sum())
    print(f"{str(k)[:56]:58s} corners {len(vs):5d} moved {int((mv_>1e-4).sum()):5d} most {mv_.max():.3f} m, normals {int(ch.sum())}, tint {mv_t}, copies {sum(q['k']==k for q in M.inst)}")
if wr and n:
    for k in('lP','lN','lU','lT'): put(k,A[k])
    o['d']=base64.b64encode(zlib.compress(bytes(B),9)[2:-4]).decode();s=json.dumps(o,separators=(',',':'));open(f,'w').write(s);print('written',f,len(s)//1024,'KB')
