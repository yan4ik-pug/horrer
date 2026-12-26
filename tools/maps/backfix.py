"""gives a back to the faces of a finished map that are seen from behind (gaps between boards, sunshades from below, …): python3 backfix.py N [write]
the light of the new sides is worked out with the scene of the bake (mapN_2.pk)"""
import sys,json,zlib,base64,time,importlib,pickle,os,resource,numpy as np
from lod import dec,_idx,unoct,T_
from rt import RT
from scipy.spatial import cKDTree
resource.setrlimit(resource.RLIMIT_AS,(9<<30,9<<30));t0=time.time()
def log(*a): print(*a,'|',round(time.time()-t0,1),flush=True)
def load(f):
    o=json.load(open(f));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);return o,h,{k:dec(h,B,k).copy() for k in h['s']}
def save(o,h,A,f):
    b=[];n=0;S={}
    for k in sorted(h['s'],key=lambda k:h['s'][k][0]):
        t,d=h['s'][k][3:];a=np.asarray(A[k]).astype(T_[t]);x=np.ascontiguousarray(a.T)
        if d: y=x.copy();y[:,1:]=x[:,1:]-x[:,:-1];x=y
        w=x.dtype.itemsize;q=np.ascontiguousarray(x).reshape(-1).view(np.uint8).reshape(-1,w).T.tobytes();S[k]=[n,a.shape[0],a.shape[1],t,d];b.append(q);n+=len(q)
    b=b''.join(b);h['s']=S;h['n']=len(b);o['d']=base64.b64encode(zlib.compress(b,9)[2:-4]).decode();json.dump(o,open(f,'w'),separators=(',',':'))
def octa(n):
    n=n/np.abs(n).sum(1)[:,None];x,y,z=n.T;k=z<0;a=np.where(k,(1-np.abs(y))*np.where(x<0,-1,1),x);b=np.where(k,(1-np.abs(x))*np.where(y<0,-1,1),y);return np.round(np.stack([a,b],1)*127).astype(np.int8)
def relidx(f): f=f.astype(np.int64);r=f-np.maximum.accumulate(np.concatenate([[0],f.ravel()[:-1]])).reshape(-1,3);assert np.abs(r).max()<32768 if len(r) else 1,np.abs(r).max();return r.astype(np.int16)
class Map:
    def __init__(s,f):
        s.f=f;s.o,s.h,A=load(f);s.A=A;lib=A['lib'].astype(int);s.lib=lib;s.v0=np.r_[0,np.cumsum(lib[:,0])];s.t0=np.r_[0,np.cumsum(lib[:,1]+lib[:,2])];Y=np.zeros_like(A['lI'],dtype=np.int32);I=A['lI'].astype(np.int32)
        for m in range(len(lib)): _idx(I,s.t0[m],s.t0[m+1]-s.t0[m],Y)
        s.Y=Y;I=A['aI'].astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);s.X=X;s.nA=len(A['aP']);s.nw=len(X);P=[A['aP'].astype(float)/128];F=[X];K=[A['aM'][:,2].astype(int)];cop=[np.full(len(X),-1)];tid=[np.arange(len(X))];n=s.nA;s.kid=A['iB'][:,0].astype(int);s.R=[];s.c0=[];s.b0=[];b=len(X)
        for i,k in enumerate(s.kid):
            m=A['iA'][i].astype(float).reshape(3,4);v=A['lP'][s.v0[k]:s.v0[k+1]].astype(float)/lib[k,3]@m[:,:3].T+m[:,3];g=Y[s.t0[k]:s.t0[k+1]];d=np.linalg.det(m[:,:3]);g=g[:,::-1] if d<0 else g;P.append(v);F.append(g+n);K.append(A['lM'][s.v0[k]:s.v0[k+1],2].astype(int));cop.append(np.full(len(g),i));tid.append(np.arange(s.t0[k],s.t0[k+1]));s.R.append((m,d));s.c0.append(n);s.b0.append(b);n+=len(v);b+=len(g)
        s.P,s.F,s.K,s.cop,s.tid=map(np.concatenate,(P,F,K,cop,tid));g=np.cross(s.P[s.F[:,1]]-s.P[s.F[:,0]],s.P[s.F[:,2]]-s.P[s.F[:,0]]);s.ar=np.linalg.norm(g,axis=1);s.N=g/np.maximum(s.ar,1e-12)[:,None];s.ar/=2;s.b0=np.array(s.b0);s.leaf=(s.K[s.F[:,0]]&128)!=0;s.sol=np.where(~s.leaf)[0];s.rt=RT(s.P,s.F[s.sol])
        x0,z0,st,nx,nz,nl=s.h['nav'];H=A['nH'].astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1)
        # eyes: stooping, standing, and jumping where there is room above
        up=np.tile([0,1.,0],(len(E),1)).astype(np.float32);p,t=s.hit(E+[0,.9,0],up);t=np.where(p<0,99,t);s.E=np.concatenate([E+[0,1.,0],E[t>.8]+[0,1.6,0],E[t>.8]+[0,1.6,0],E[t>1.55]+[0,2.3,0]])
    def hit(s,o,d,far=1e4):
        h=s.rt.hit(o.astype(np.float32),d.astype(np.float32),far);i=np.asarray(h[0]).astype(np.int64);return np.where((i>=0)&(i<len(s.sol)),s.sol[np.clip(i,0,len(s.sol)-1)],-1),np.asarray(h[1]).astype(float)
def looks(M,N,seed=5,far=70.):
    """random looks: faces whose back is the first thing on the way"""
    r=np.random.default_rng(seed);c=np.zeros(len(M.F),int);tot=0;S={}
    for _ in range(N):
        m=1000000;e=M.E[r.integers(len(M.E),size=m)];a=r.random(m)*2*np.pi;p=r.normal(0,.32,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);j,t=M.hit(e,d);k=(j>=0)&(t<far)&(t>.3);tot+=m;j=j[k];e,d,t=e[k],d[k],t[k];b=(M.N[j]*d).sum(1)>.02;np.add.at(c,j[b],1)
        for x in np.where(b)[0][:4000]: S.setdefault(int(j[x]),(e[x].copy(),d[x].copy(),float(t[x])))
    return c,tot,S
def aimed(M,T,cp,n,r):
    """share of aimed looks at the back of the faces T (numbers of faces of models, or of walls with cp None) that arrive; n looks a face"""
    A=M.A;E=M.E;ne=128;W=E[r.permutation(len(E))[:max(4000,len(E)//12)]];got=np.zeros(len(T),int);beh=np.zeros(len(T),int);px=np.zeros(len(T))
    if cp is not None:
        kd=np.searchsorted(M.t0,T,'right')-1;us=np.unique(kd);cl={k:np.where(M.kid==k)[0] for k in us};C=np.unique(np.concatenate([cl[k] for k in us]));pos=np.full(len(M.kid),-1);pos[C]=np.arange(len(C));cen=np.array([M.P[M.c0[i]:M.c0[i]+M.lib[M.kid[i],0]].mean(0) for i in C])
        first=np.zeros(len(M.lib)+1,int);cnt=np.array([len(cl[k]) if k in cl else 0 for k in range(len(M.lib))]);first[1:]=np.cumsum(cnt);flat=np.concatenate([cl[k] for k in range(len(M.lib)) if k in cl])
    else: cen=M.P[M.F[T]].mean(1);C=None
    near=cKDTree(E).query(cen,k=ne)[1].astype(np.int32);wide=cKDTree(W).query(cen,k=ne)[1].astype(np.int32)+len(E);cand=np.concatenate([near,wide],1);E=np.concatenate([E,W])
    for a in range(0,len(T)*n,1500000):
        q=np.arange(a,min(len(T)*n,a+1500000))//n
        if cp is not None: k=kd[q];i=flat[first[k]+(r.random(len(q))*cnt[k]).astype(int)];w=M.b0[i]+T[q]-M.t0[k];row=pos[i]
        else: w=T[q];row=q
        e=E[cand[row,r.integers(cand.shape[1],size=len(q))]];u,v=r.random(len(q)),r.random(len(q));z=u+v>1;u=np.where(z,1-u,u);v=np.where(z,1-v,v);f=M.F[w];p=M.P[f[:,0]]*(1-u-v)[:,None]+M.P[f[:,1]]*u[:,None]+M.P[f[:,2]]*v[:,None];d=p-e;l=np.linalg.norm(d,axis=1);d/=l[:,None];cs=(M.N[w]*d).sum(1);k=(cs>.03)&(l>.3);np.add.at(beh,q[k],1);j,t=M.hit(e[k],d[k]);ok=(j==w[k])|(np.where(j<0,1e9,t)>l[k]-.0015);np.add.at(got,q[k][ok],1);np.add.at(px,q[k][ok],np.minimum(M.ar[w[k]][ok]*cs[k][ok]/l[k][ok]**2*4e5,2e4))
    return got,beh,px/n
def gi_(A,own,ln,p,vA,T):
    off=np.round((ln*p[vA[:,0]]).sum(1)/.02).astype(int);key=np.stack([own,A['lM'][vA[:,0],0],*np.round(ln*8).astype(int).T,off],1)[T];return np.unique(key,axis=0,return_inverse=True)[1].ravel()
def run(i,write=0,f=None,N=10,ns=160,test=0):
    f=f or f'/home/user/horrer/m/{i}.json';M=Map(f);h=M.h;lay=h['lay'];A=M.A;assert not h.get('bk'),'has its backs already'
    log('world',len(M.F),'eyes',len(M.E));c,tot,S=looks(M,N);log('back sides seen %.4f %%'%(100*c.sum()/tot),'faces',int((c>0).sum()));r=np.random.default_rng(8)
    cl=np.zeros(len(A['lI']),int);np.add.at(cl,M.tid[M.nw:],c[M.nw:]);cw=c[:M.nw];km=np.searchsorted(M.t0,np.where(cl>0)[0],'right')-1;mods=np.unique(km[np.bincount(km,minlength=len(M.lib))[km]>=1]);lf=(A['lM'][:,2]&128)!=0;own=np.repeat(np.arange(len(M.lib)),np.diff(M.t0));vA=M.Y+M.v0[own][:,None];fl=(A['lM'][vA[:,0],2]&65)==65
    T=np.where(np.isin(own,mods)&~lf[vA[:,0]]&~fl)[0];p=A['lP'].astype(float)/M.lib[np.repeat(np.arange(len(M.lib)),M.lib[:,0]),3][:,None];g=np.cross(p[vA[:,1]]-p[vA[:,0]],p[vA[:,2]]-p[vA[:,0]]);ar=np.linalg.norm(g,axis=1)/2;ln=g/np.maximum(ar*2,1e-12)[:,None];T=T[ar[T]>2e-6]
    got,beh,px=aimed(M,T,1,ns,r);log('models',len(mods),'faces tried',len(T));mark=np.zeros(len(A['lI']),bool);mark[T]=((got>=2)&(px>=1.6))|(cl[T]>=3)
    if test: return M,T,got,px,cl,own,gi_(A,own,ln,p,vA,T)
    # boards that lie in one plane go together
    gi=gi_(A,own,ln,p,vA,T)
    wt=np.where((cw>=1)&~M.leaf[:M.nw])[0];gw,bw,_=aimed(M,wt,None,ns*2,r) if len(wt) else (np.zeros(0),0,0);wt=wt[(gw>=2)&(cw[wt]>=1)];cnt=np.bincount(M.kid,minlength=len(M.lib));add=np.bincount(own[mark],minlength=len(M.lib))
    log('faces with a back: models',int(mark.sum()),'of',len(mark),'walls',len(wt),'in the world',int((add*cnt).sum()),'of',len(M.F))
    try:
        import kidn;nm=kidn.names(i)[0];assert len(nm)==len(M.lib)
        o=np.argsort(-add*cnt)[:14];print('most:',', '.join(f'{nm[k][:26]} {add[k]}/{M.lib[k,1]}x{cnt[k]}' for k in o))
    except Exception as e: print('no names',repr(e)[:60])
    if not write: return M,mark,wt,S
    # ---------------------------------------------------------------- new corners and faces of the models
    nl=len(M.lib);newc=[None]*nl;nP={k:[] for k in ('lP','lN','lU','lT','lM')};nI=[];J=[[],[],[]];lib=A['lib'].copy();ja=[A[k][:,0].astype(np.int64) for k in ('lJ1','lJ2','lJ3')];jp=[np.r_[0,np.cumsum(M.lib[:,4+q])]*3 for q in range(3)];big=np.zeros(len(mark));bb=np.bincount(gi,ar[T]);big[T]=bb[gi]
    for k in range(nl):
        a,b=M.v0[k],M.v0[k+1];ta,tb=M.t0[k],M.t0[k+1];y=M.Y[ta:tb].astype(int);ns_=M.lib[k,1];t=np.where(mark[ta:tb])[0]
        if len(t):
            assert (t<ns_).all();u,x=np.unique(y[t],return_inverse=True);x=x.reshape(-1,3)[:,::-1]+(b-a);newc[k]=(u,y[t],x-(b-a));y=np.concatenate([y[:ns_],x,y[ns_:]]);lib[k,0]+=len(u);lib[k,1]+=len(t);mm=A['lM'][a:b][u].copy();mm[:,1]&=3;mm[:,2]&=0xF0
            ex=dict(lP=A['lP'][a:b][u],lN=octa(-unoct(A['lN'][a:b][u])),lU=A['lU'][a:b][u],lT=A['lT'][a:b][u],lM=mm)
        for q in nP: nP[q].append(A[q][a:b]);len(t) and nP[q].append(ex[q])
        nI.append(relidx(y))
        for q in range(3):
            v=np.cumsum(ja[q][jp[q][k]:jp[q][k+1]])
            if len(t) and q<2:
                w=x[big[ta:tb][t]>(.12,.5)[q]].ravel()
                if len(w): v=np.concatenate([v,w]);lib[k,4+q]+=len(w)//3
            J[q].append(np.diff(np.r_[0,v]))
    # ---------------------------------------------------------------- their light
    import bake,mk2;m=importlib.import_module(f'map{i}');S_=pickle.load(open(f'map{i}_2.pk','rb'));L=getattr(m,'LOOK',bake.LOOK0);S_[0].near=m.near_of(S_[0]);bake.setup(S_[0],S_[2],L);PP,NN,where=[],[],[]
    def corners(V,F,n):
        cen=V[F].mean(1);cs=np.zeros_like(V);cn=np.zeros(len(V))
        for j in range(3): np.add.at(cs,F[:,j],cen);np.add.at(cn,F[:,j],1)
        return V+(cs/np.maximum(cn,1)[:,None]-V)*.10+n*.025
    for c_ in range(len(M.kid)):
        k=M.kid[c_]
        if newc[k] is None or A['iB'][c_,2]!=1: continue
        u,yt,x=newc[k];R,d=M.R[c_];V=M.P[M.c0[c_]+u];ni=-unoct(A['lN'][M.v0[k]+u]);co=np.linalg.inv(R[:,:3]).T*np.sign(d);n=ni@co.T;n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;PP.append(corners(V,x,n));NN.append(n);where.append((c_,len(u)))
    if len(wt):
        f_=M.X[wt];wu,wx=np.unique(f_,return_inverse=True);wx=wx.reshape(-1,3)[:,::-1];n=-unoct(A['aN'][wu]);PP.append(corners(M.P[wu],wx,n));NN.append(n);where.append((-1,len(wu)))
    P_=np.concatenate(PP);N_=np.concatenate(NN);q=np.round(np.concatenate([P_*12,N_*4],1)).astype(np.int64);_,fi,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();log('corners to light',len(P_),'places',len(fi));e,bad=bake.par(bake._gi,len(fi),lambda a,b,i:(P_[fi[a:b]],N_[fi[a:b]],36,3,i+7000),8000);e+=bake.par(bake._lam,len(fi),lambda a,b,i:(P_[fi[a:b]],N_[fi[a:b]]),8000);z=np.zeros(3);s=bake.par(bake._sun,len(P_),lambda a,b,i:(P_[a:b],np.tile(z,(b-a,1)),np.tile(z,(b-a,1)),N_[a:b],np.zeros(b-a),i+9000,9),30000);lit=mk2.light8(np.concatenate([(bake.lift(e,L)*(1-.6*np.clip(bad*1.15-.15,0,1))[:,None])[inv],s[:,None]],1));log('light',np.round(e.mean(0),2),'in solids',round(float((bad>.45).mean()),2),'sun',round(float((s>.5).mean()),3))
    # ---------------------------------------------------------------- together
    new={};at=0
    for c_,n in where: new[c_]=lit[at:at+n];at+=n
    iv=[];at=0
    for c_ in range(len(M.kid)):
        k=M.kid[c_]
        if A['iB'][c_,2]!=1: continue
        n=M.lib[k,0];iv.append(A['iV'][at:at+n]);at+=n
        if c_ in new: iv.append(new[c_])
    assert at==len(A['iV']);A['iV']=np.concatenate(iv)
    for q in nP: A[q]=np.concatenate(nP[q])
    A['lI']=np.concatenate(nI);A['lib']=lib
    for q in range(3): A['lJ%d'%(q+1)]=np.concatenate(J[q])[:,None];assert np.abs(A['lJ%d'%(q+1)]).max()<32768
    if len(wt):
        x=wx+M.nA;ch=A['ch'].copy();ex=dict(aP=A['aP'][wu],aN=octa(-unoct(A['aN'][wu])),aU=A['aU'][wu]);T4=A['aT'][wu].copy();T4[:,3]=0;ex['aT']=T4;mm=A['aM'][wu].copy();mm[:,1]=mm[:,0];mm[:,2]=(mm[:,2]&0xD0)|32;ex['aM']=mm;l=new[-1].astype(np.uint16);ex['aL']=np.stack([l[:,0]|l[:,1]<<8,l[:,2]|l[:,3]<<8],1)
        for q in ex: A[q]=np.concatenate([A[q],ex[q]])
        out=[];n=0;cc=np.array([np.where((ch[:,0]<=t)&(t<ch[:,0]+ch[:,1]+ch[:,2]))[0][0] for t in wt])
        for g_ in np.argsort(ch[:,0],kind='stable'):
            a,b,l=ch[g_,:3];k=cc==g_
            if b+l==0: continue
            out+=[M.X[a:a+b],x[k],M.X[a+b:a+b+l]];ch[g_,0]=n;ch[g_,1]=b+k.sum();n+=b+l+k.sum()
        X=np.concatenate(out);assert n==M.nw+len(wt),(n,M.nw,len(wt));od=X.ravel();_,ix=np.unique(od,return_index=True);vs=od[np.sort(ix)];nw=np.full(len(A['aP']),-1);nw[vs]=np.arange(len(vs));A['aI']=relidx(nw[X]);A['ch']=ch
        for q in ('aP','aN','aU','aT','aM','aL'): A[q]=A[q][vs]
    h['bk']=1;save(M.o,h,A,f);log('written',os.path.getsize(f)//1024,'KB');return M,mark,wt,S
if __name__=='__main__': run(int(sys.argv[1]),len(sys.argv)>2)
