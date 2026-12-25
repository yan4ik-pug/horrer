"""second half: drops the unseen, bakes the light, makes lists for drawing, packs"""
import unst
import sys,importlib,time,pickle,json,zlib,base64,os,numpy as np,math
import arch,nav,vis,bake,dor
from geo import *
from arch import SKY
t0=time.time();log=lambda *a:print(*a,'|',round(time.time()-t0,1),flush=True)
def prune(M,D,vo,v,nb):
    keep=v[vo];nw=np.cumsum(keep)-1;F=D['F'];F=nw[F[keep[F[:,0]]]];D2={k:a[keep] for k,a in D.items() if k!='F'};D2['F']=F;I=[]
    for i,q in enumerate(M.inst):
        if v[nb+i]: q['v0']=int(nw[q['v0']]);I.append(q)
    M.inst=I;D2['na']=int(keep[:len(M.g.V)].sum());b=M.g.blk;kb=v[:nb];D2['blk']=np.repeat(np.arange(nb),np.diff(b))[keep[:len(M.g.V)]];return D2
def density(M,D):
    """texels only where somebody can look"""
    n=len(M.charts);lo=np.full((n,2),1e9);hi=np.full((n,2),-1e9);k=D['C']>=0;C=D['C'][k];Q=D['Q'][k]
    for j in range(2): np.minimum.at(lo[:,j],C,Q[:,j]);np.maximum.at(hi[:,j],C,Q[:,j])
    for i,c in enumerate(M.charts):
        if lo[i,0]>hi[i,0]: c['den']=.02;continue
        d=M.near(c['p']);d=(1-d)*9.;e=1. if d<4 else .5 if d<12 else .28 if d<30 else .15
        if c['kind']=='w' and c['v0']>6.: e=min(e,.6)
        if c['kind']=='f' and c['p'].at>5.5: e=min(e,.4)
        c['den']=e;a,b=c['u0'],c['v0'];w=c['u1']-a;h=c['v1']-b;lu,lv=max(0,lo[i,0]),max(0,lo[i,1]);hu,hv=min(w,hi[i,0]),min(h,hi[i,1])
        if hu-lu<.02 or hv-lv<.02: c['den']=.05;continue
        c['u0']=a+lu;c['u1']=a+hu;c['v0']=b+lv;c['v1']=b+hv;s=k.copy();c['_m']=(lu,lv)
    m=np.array([c.get('_m',(0.,0.)) for c in M.charts]);D['Q'][k]-=m[C]
def chunks(M,D):
    """number of the draw list of every triangle of the walls and of every copy"""
    pl=[q for q in M.ops if q['a']];x0=min(q['b'][0] for q in pl);x1=max(q['b'][2] for q in pl);z0=min(q['b'][1] for q in pl);z1=max(q['b'][3] for q in pl);room=np.array([q['a']==1 and q['y1']<SKY-1 and q['tag']!='door' and (q['tag']=='closet' or (q['b'][2]-q['b'][0])*(q['b'][3]-q['b'][1])>12) for q in M.ops]+[False])
    def key(P):
        i=np.clip(np.searchsorted(M.X,P[:,0])-1,0,M.nx-1);j=np.clip(np.searchsorted(M.Y,P[:,1])-1,0,M.ny-1);k=np.clip(np.searchsorted(M.Z,P[:,2])-1,0,M.nz-1);a=M.air_[i,j,k];r=room[a]&~M.sol[i,j,k];d=np.maximum(np.maximum(x0-P[:,0],P[:,0]-x1),np.maximum(z0-P[:,2],P[:,2]-z1));far=d>14;g=np.where(far,60.,17.);K=np.floor((P[:,0]+200)/g)*100+np.floor((P[:,2]+200)/g)+np.where(far,50000,0);B=np.array([q['b'] for q in M.ops]+[(0,0,1,1)],float)[a];nx=np.maximum(1,np.round((B[:,2]-B[:,0])/12.5));nz=np.maximum(1,np.round((B[:,3]-B[:,1])/12.5));cx=np.clip(np.floor((P[:,0]-B[:,0])/(B[:,2]-B[:,0])*nx),0,nx-1);cz=np.clip(np.floor((P[:,2]-B[:,1])/(B[:,3]-B[:,1])*nz),0,nz-1);return np.where(r,100000+a*64+cx*8+cz,K).astype(int)
    F=D['F'];na=D['na'];fa=F[F[:,0]<na];b=D['blk'][fa[:,0]];nb=b.max()+1;c=D['V'][fa].mean(1)+D['N'][fa[:,0]]*.12;n=np.bincount(b,minlength=nb);C=np.stack([np.bincount(b,c[:,j],nb)/np.maximum(n,1) for j in range(3)],1);kb=key(C)[b]
    # big outer walls are cut by their triangles
    I=[]
    for q in M.inst: v=D['V'][q['v0']:q['v0']+q['nv']];p=(v.min(0)+v.max(0))/2;p=p+(q['lm'][0].Nn*.3 if q['lm'] else 0);I.append(p)
    ki=key(np.array(I));al=np.concatenate([kb,ki]);u,inv=np.unique(al,return_inverse=True);inv=inv.ravel()
    # order along a curve so that lists seen together lie together
    cx=np.zeros((len(u),2));P=np.concatenate([c,np.array(I)]);cn=np.bincount(inv,minlength=len(u))
    for j,a in enumerate((0,2)): cx[:,j]=np.bincount(inv,P[:,a],len(u))/cn
    q=np.clip((cx+130)/260*63,0,63).astype(int);m=sum((((q[:,0]>>i)&1)<<(2*i))|(((q[:,1]>>i)&1)<<(2*i+1)) for i in range(6));o=np.argsort(m);rk=np.empty(len(u),int);rk[o]=np.arange(len(u));return rk[inv[:len(kb)]],rk[inv[len(kb):]],len(u)
def probes(M,N,D,L):
    """light for moving things, every metre"""
    H,ok=N['H'],N['ok'];C=np.argwhere(ok);C=C[(C[:,0]%2==0)&(C[:,1]%2==0)];P=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]]+1.15,N['z0']+(C[:,1]+.5)*N['st']],1);E=np.zeros((len(P),3))
    for n,w in (((0,1,0),.36),((1,0,0),.16),((-1,0,0),.16),((0,0,1),.16),((0,0,-1),.16)):
        nn=np.tile(np.array(n,float),(len(P),1));e,_=bake.par(bake._gi,len(P),lambda a,b,i:(P[a:b],nn[a:b],36,3,i+90),4000);e+=bake.par(bake._lam,len(P),lambda a,b,i:(P[a:b],nn[a:b]));E+=e*w
    E=bake.lift(E,L)
    s=np.zeros(len(P))
    for y in (-.4,.0,.45): Q=P+[0,y,0];s+=bake.par(bake._sun,len(P),lambda a,b,i:(Q[a:b],np.tile(np.array([1.,0,0]),(b-a,1)),np.tile(np.array([0,0,1.]),(b-a,1)),np.tile(bake.S['sun'],(b-a,1)),np.full(b-a,.35),i+33,9))/3
    return C,E,s
class Out:
    def __init__(s): s.b=[];s.h={};s.n=0
    def add(s,k,a,d=0):
        """array as bytes: planes of bytes, with differences if d"""
        a=np.ascontiguousarray(a);sh=a.shape;t=a.dtype.str[1:];w=a.dtype.itemsize;c=1 if a.ndim==1 else sh[1];x=a.reshape(-1,c)
        if d and x.dtype.kind in 'iu': x=x.copy();y=x.copy();y[1:]=x[1:]-x[:-1];x=y
        r=x.T.copy().view(np.uint8).reshape(-1,w)
        r=r.T.copy() if w>1 else r;b=r.tobytes();s.h[k]=[s.n,sh[0],c,t,int(d)];s.b.append(b);s.n+=len(b);return len(zlib.compress(b,6))
def octa(n):
    n=n/(np.abs(n).sum(1)[:,None]+1e-12);x,y,z=n.T;sg=lambda v:np.where(v>=0,1.,-1.);a=np.where(z<0,(1-np.abs(y))*sg(x),x);b=np.where(z<0,(1-np.abs(x))*sg(y),y);return np.clip(np.round(np.stack([a,b],1)*127),-127,127).astype(np.int8)
def wrapuv(U,F,L,n):
    """texture places moved by whole tiles so that they stay small; per connected face"""
    U=U.copy();lab=np.arange(n)
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    g=coo_matrix((np.ones(len(F)*2),(np.concatenate([F[:,0],F[:,1]]),np.concatenate([F[:,1],F[:,2]]))),(n,n));_,lab=connected_components(g,directed=False);m=lab.max()+1;T=np.array([TILE[k] for k in LAY])[L]
    for j in range(2):
        lo=np.full(m,1e9);np.minimum.at(lo,lab,U[:,j]);t=T if j==0 else T;tt=np.zeros(m);tt[lab]=t;k=np.floor(lo/tt)*tt;U[:,j]-=k[lab]
    return U
def water(m):
    """net of the sea: places, sun, open sky, foam at the walls; m.SEA=dict(y, X lines, Z lines, on(x,z) -> is there water)"""
    W_=m.SEA;y=W_['y'];X=np.array(W_['X'],float);Z=np.array(W_['Z'],float);cx,cz=np.meshgrid((X[:-1]+X[1:])/2,(Z[:-1]+Z[1:])/2,indexing='ij');on=W_['on'](cx,cz);nx,nz=len(X),len(Z);idx=np.arange(nx*nz).reshape(nx,nz);c=np.argwhere(on);q=np.stack([idx[c[:,0],c[:,1]],idx[c[:,0],c[:,1]+1],idx[c[:,0]+1,c[:,1]+1],idx[c[:,0]+1,c[:,1]]],1);F=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]);u,I=np.unique(F,return_inverse=True);I=I.reshape(-1);P=np.stack([X[u//nz],np.full(len(u),y+.03),Z[u%nz]],1)
    # samples lie a little inside the water
    s=np.zeros((len(u),2));k=np.zeros(len(u));C=np.stack([cx[c[:,0],c[:,1]],cz[c[:,0],c[:,1]]],1);iv=np.full(nx*nz,-1);iv[u]=np.arange(len(u))
    for j in range(4): np.add.at(s,iv[q[:,j]],C);np.add.at(k,iv[q[:,j]],1)
    d=s/k[:,None]-P[:,[0,2]];l=np.linalg.norm(d,axis=1)[:,None]+1e-9;P2=P.copy();P2[:,[0,2]]+=d/l*np.minimum(l,.22)
    r=np.random.default_rng(5);n=len(P2);S=bake.S;sv=np.zeros(n);op=np.zeros(n);up=np.tile([0,1.,0],(n,1))
    for i in range(16): o=P2+np.c_[r.normal(size=n)*.22,np.zeros(n),r.normal(size=n)*.22];o[l[:,0]<.5]=P2[l[:,0]<.5];sv+=bake.sunray(o.astype(np.float32),np.tile(S['sun'],(n,1)).astype(np.float32))/16
    for i in range(100): op+=~S['rt'].occ(P2.astype(np.float32),bake.cosd(up,r,i,10).astype(np.float32))/100
    di=np.full(n,9.)
    for a in np.linspace(0,2*np.pi,16,endpoint=False): p,t,_,_=S['rt'].hit((P+[0,.12,0]).astype(np.float32) if 0 else (P2+[0,.12,0]).astype(np.float32),np.tile([math.cos(a),0,math.sin(a)],(n,1)).astype(np.float32));di=np.where(p>=0,np.minimum(di,t),di)
    A=np.stack([sv,op,np.clip(1-di/1.1,0,1),np.clip(W_['clear'](P[:,0],P[:,2]),0,1) if 'clear' in W_.keys() else np.zeros(n)],1);return P,np.round(np.clip(A,0,1)*255).astype(np.uint8),I
def packit(M,N,D,ct,ci,nc,m,out,L,log=log):
    O=Out();S={};na=D['na'];F=D['F'];hd={}
    # ---- walls: corners sorted by their draw list
    fa=F[F[:,0]<na];K=D['K'];leaf=K[fa[:,0]]>1.5;o=np.lexsort((np.arange(len(fa)),leaf,ct));fa=fa[o];cs=ct[o];lf=leaf[o];od=fa.ravel();_,ix=np.unique(od,return_index=True);vs=od[np.sort(ix)];nw=np.full(na,-1);nw[vs]=np.arange(len(vs));fa=nw[fa];X=lambda k:D[k][vs]
    U=wrapuv(X('U'),fa,X('L'),len(vs));assert np.abs(U).max()<63.9,np.abs(U).max();q8=lambda a,s:np.clip(np.round(a*s),0,255).astype(np.uint8)
    sz={}
    sz['pos']=O.add('aP',unst.walls(X('V'),fa,X('L'),X('T'),M,log=log),1);sz['n']=O.add('aN',octa(X('N')),1);sz['uv']=O.add('aU',np.round(U*512).astype(np.int16),1);lm=np.round(X('X')*65535).astype(np.uint16);own=X('C')<0;lt=light8(X('lit'));w=np.where(own[:,None],lt.astype(np.uint32)@np.array([1,256,65536,16777216],np.uint32)[:,None],(lm[:,:1].astype(np.uint32)|(lm[:,1:].astype(np.uint32)<<16)))[:,0].astype(np.uint32);sz['lm']=O.add('aL',w.view(np.uint16).reshape(-1,2),1);sz['t']=O.add('aT',np.concatenate([q8(X('T'),196),q8(X('M'),255)[:,None]],1),1);sz['m']=O.add('aM',np.stack([X('L').astype(np.uint8),X('B').astype(np.uint8),flag(X('K'),own)],1),1);sz['i']=O.add('aI',(fa.astype(np.int32)-np.maximum.accumulate(np.concatenate([[0],fa.ravel()[:-1]])).reshape(-1,3)).astype(np.int32).astype(np.int16),0)
    # ---- models
    keys=[];kid={}
    for q in M.inst:
        if q['k'] not in kid: kid[q['k']]=len(keys);keys.append(q['k'])
    dr=getattr(M,'dor',None)
    for q in (dr['L'] if dr else []):
        for k in q['key']:
            if k not in kid: kid[k]=len(keys);keys.append(k)
    P=[];lib=[];tot=dict(V=0,F=0)
    LV,LN,LU,LT,LM,LF=[],[],[],[],[],[]
    for k in keys:
        g=M.lib[k];f=g.F;kk=g.K[f[:,0]]>1.5;f=np.concatenate([f[~kk],f[kk]]);od=f.ravel();_,ix=np.unique(od,return_index=True);vs=od[np.sort(ix)];nw=np.full(len(g.V),-1);nw[vs]=np.arange(len(vs));f=nw[f];V=g.V[vs];r=np.abs(V).max();sc=1024 if r<31 else 512 if r<63 else 120;U=wrapuv(g.U[vs],f,g.L[vs],len(vs));S_=getattr(g,'S',np.zeros(len(g.V),int))[vs];LV.append(np.round((unst.unstick(V,f,g.L[vs],g.T[vs])[0] if sc==1024 else V)*sc).astype(np.int16));LN.append(octa(g.N[vs]));LU.append(np.clip(np.round(U*512),-32767,32767).astype(np.int16));LT.append(q8(g.T[vs],196));LM.append(np.stack([g.L[vs].astype(np.uint8),(S_|(np.round(np.clip(getattr(g,'Sn',np.zeros(len(g.V)))[vs],0,1)*63).astype(int)<<2)).astype(np.uint8),flag(g.K[vs],np.zeros(len(vs),bool))],1));LF.append((f.astype(np.int32)-np.maximum.accumulate(np.concatenate([[0],f.ravel()[:-1]])).reshape(-1,3)).astype(np.int16));lib.append((len(vs),int((~kk).sum()),int(kk.sum()),sc));g._vs=vs
    sz['LV']=O.add('lP',np.concatenate(LV),1);sz['LN']=O.add('lN',np.concatenate(LN),1);sz['LU']=O.add('lU',np.concatenate(LU),1);sz['LT']=O.add('lT',np.concatenate(LT),1);sz['LM']=O.add('lM',np.concatenate(LM),1);sz['LF']=O.add('lI',np.concatenate(LF),0);O.add('lib',np.array(lib,np.int32),0)
    # ---- copies, sorted by draw list; the light of their corners
    oi=np.argsort(ci,kind='stable');I=[M.inst[i] for i in oi];cI=ci[oi];A=np.zeros((len(I),12),np.float32);B=np.zeros((len(I),4),np.int16);pt=np.full((len(I),9),196,np.uint8);uo=np.zeros((len(I),2),np.float32);lM=[];lgt=[];own1=[]
    for i,q in enumerate(I):
        A[i]=q['M'].ravel();mode=0 if q['lm'] else 2 if q['li'] else 1;B[i]=(kid[q['k']],cI[i],mode,len(lM) if mode==0 else 0);uo[i]=q['uo'];pt[i,:3]=q8(np.asarray(q['t'])*(q['pt'][0]*0+1 if q['pt'] is not None else 1),196)
        if q['pt'] is not None: pt[i,3:6]=q8(q['pt'][0],196);pt[i,6:]=q8(q['pt'][1],196)
        vs=M.lib[q['k']]._vs
        if mode==0: lM.append(lmtrans(M,q))
        elif mode==2: own1.append(light8(D['lit'][q['v0']:q['v0']+1])[0])
        else: lgt.append(light8(D['lit'][q['v0']+vs]))
    O.add('iA',A,0);O.add('iB',B,1);O.add('iT',pt,0);O.add('iO',uo,0);O.add('iL',np.array(lM,np.float32),0);O.add('i1',np.array(own1,np.uint8).reshape(-1,4),0);sz['light']=O.add('iV',np.concatenate(lgt),1)
    # ---- draw lists
    T=np.zeros((nc,6),np.int32)
    for c in range(nc): k=np.where(cs==c)[0];T[c,0]=k[0] if len(k) else 0;T[c,1]=int((~lf[k]).sum());T[c,2]=int(lf[k].sum());k=np.where(cI==c)[0];T[c,3]=k[0] if len(k) else 0;T[c,4]=len(k)
    O.add('ch',T,0)
    F_=D['F'];E=vis.eyes(N,None);cht=np.zeros(len(F_),int);ma=F_[:,0]<na;cht[ma]=ct;iv=np.zeros(len(D['V']),int)
    for i,q in enumerate(M.inst): iv[q['v0']:q['v0']+q['nv']]=ci[i]
    cht[~ma]=iv[F_[~ma][:,0]];cells,Q=vis.pvs(D['V'],F_,D['K'],cht,E);kc={(int(a),int(b)):i for i,(a,b) in enumerate(cells)};pq=vis.look(D['V'],F_,D['K'],cht,E,24000000)[1];pq=np.array([(kc[(int(a),int(b))],c) for a,b,c in pq if (int(a),int(b)) in kc]);log('lists: second look adds',int((~Q[pq[:,0],pq[:,1]]).sum()));Q[pq[:,0],pq[:,1]]=True;tc=np.bincount(cht,minlength=nc);t=Q@tc;log('lists',nc,'cells',len(cells),'triangles in sight: mean',int(t.mean()),'most',int(t.max()),'lists mean',round(Q.sum(1).mean(),1));O.add('pC',cells.astype(np.int16),1);Q=np.concatenate([Q,dor.pvs(M,D,E)],1) if dr and dr['L'] else Q;O.add('pV',np.packbits(Q,axis=1,bitorder='little'),0)
    if dr and dr['L']: dor.pack(M,O,hd,kid,D['dlit'],nc,ci,light8);log('doors',len(dr['L']))
    # ---- ways and bodies
    H=np.where(N['ok'],np.round((N['H']+3)*20)+1,0).astype(np.uint8);L_=[l for l in range(H.shape[2]) if H[...,l].any()];hd['nav']=[N['x0'],N['z0'],N['st'],H.shape[0],H.shape[1],len(L_)]
    O.add('nH',np.concatenate([H[...,l].ravel() for l in L_]),1);O.add('nW',np.concatenate([N['own'][...,l].ravel() for l in L_]),1);O.add('wp',N['W'].astype(np.float32),0);e=np.argwhere(np.triu(N['E'])>0);O.add('we',np.concatenate([e,np.round(N['E'][e[:,0],e[:,1]]*20)[:,None]],1).astype(np.int16),0);O.add('bx',N['box'].astype(np.float32),0);O.add('rp',np.array([[*q['b'],q['y0'],q['y1'],q['ax']=='z',q['k'].get('bot',-9)] for q in M.ramps],np.float32).reshape(-1,8),0)
    if hasattr(m,'SEA'): P_,A_,I_=D['sea'];O.add('wP',np.round(P_[:,[0,2]]*64).astype(np.int16),0);O.add('wA',A_,0);O.add('wI',I_.astype(np.uint16),0);hd['sea']=float(m.SEA['y']);log('sea',len(P_),len(I_)//3)
    C,Eg,s=D['prb'];g=np.zeros((H.shape[0]//2+1,H.shape[1]//2+1,len(L_),4),np.uint8)
    for (i,j,l),e,a in zip(C,Eg,s): g[i//2,j//2,l]=[*np.maximum(1,np.clip(np.round(np.sqrt(e/2)*255),0,255)),round(a*255)]
    O.add('pb',g.reshape(-1,4),1);hd['pb']=list(g.shape);hd['sn']=LI.get('snow',0);hd['s']=O.h;hd['gs']=2.;hd['lay']=[FILE.get(k,k) for k in LAY];hd['tile']=[TILE[k] for k in LAY];hd['sc']=[round(float(v),4) for v in L['sun']];hd.update(m.head(M,N));b=b''.join(O.b);z=zlib.compress(b,9)[2:-4];hd['n']=len(b);J=json.dumps(dict(h=hd,d=base64.b64encode(z).decode()),separators=(',',':'),default=float);open(out,'w').write(J);import lod;log('far versions',lod.addlod(out));log('file',len(J)//1024,'KB raw',len(b)//1024,'corners',len(X('V')),'+',sum(lib[kid[q['k']]][0] for q in I),{k:v//1024 for k,v in sz.items()})
def light8(l):
    e=np.sqrt(np.clip(l[:,:3]/2.,0,1))*255;return np.concatenate([np.round(e/6)*6,np.round(l[:,3:]*15)*17],1).clip(0,255).astype(np.uint8)
def flag(K,own): return (np.where(K<0,64,0)+np.where(K<-1.5,1,0)+np.where(K>1.5,128,0)+np.where((K>0)&(K<1.5),np.round(np.clip(K,0,1)*15),0)+np.where(own,32,0)).astype(np.uint8)
def lmtrans(M,q):
    """matrix world -> light map, with limits"""
    p,u,v=q['lm'];z=arch.chat(p,u,v);c=M.charts[z[4]];d=c['d'];du,dv=c.get('_m',(0,0))
    # a = ((P-O).R)*d-a0 ; b = ((P-O).U)*d-b0
    a=np.append(p.R*d,-(p.O@p.R)*d-c['a0']);b=np.append(p.Up*d,-(p.O@p.Up)*d-c['b0']);x,y,w,h=c['X'],c['Y'],c['w'],c['h'];r=np.array([*a,*b,.5,w-.5,.5,h-.5]);
    if c['rot']: r=np.array([*b,*a,.5,h-.5,.5,w-.5])
    r[3]+=x;r[7]+=y;r[8]+=x;r[9]+=x;r[10]+=y;r[11]+=y;return r/2048
def run(name,idx,fast,outdir):
    m=importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));M.near=m.near_of(M);log('loaded');pk_=next((a[3:] for a in sys.argv if a.startswith('pk=')),f'{name}_2.pk');only=os.path.exists(pk_) and 'pack' in sys.argv;D=prune(M,D,vo,v,nb) if not only else D;density(M,D) if not only else 0;log('left: corners',len(D['V']),'triangles',len(D['F']));L=getattr(m,'LOOK',bake.LOOK0);
    if only: M,N,D=pickle.load(open(pk_,'rb'));M.near=m.near_of(M)
    else:
        D=bake.bake(M,L,fast=fast,D=D,gs=16 if fast else 100,log=log);D['prb']=probes(M,N,D,L);log('probes');D['dlit']=dor.light(M,L,log) if getattr(M,'dor',None) else None;[M.__dict__.pop(k) for k,x in list(M.__dict__.items()) if callable(x)]
        if hasattr(m,'SEA'): D['sea']=water(m)
        pickle.dump((M,N,D),open(f'{name}_2.pk','wb'),protocol=4);M.near=m.near_of(M)
    ct,ci,nc=chunks(M,D);os.makedirs(outdir,exist_ok=True);packit(M,N,D,ct,ci,nc,m,f'{outdir}/{idx}.json',L)
    from PIL import Image
    Image.fromarray((np.clip(D['im'],0,1)*255).astype(np.uint8)).save(f'{outdir}/{idx}l.jpg',quality=84,subsampling=0,optimize=True);Image.fromarray((np.sqrt(np.clip(D['gi']/2.,0,1))*255).astype(np.uint8)).save(f'{outdir}/{idx}g.jpg',quality=90,subsampling=0,optimize=True);log('pictures',[os.path.getsize(f'{outdir}/{idx}{k}')//1024 for k in ('.json','l.jpg','g.jpg')])
if __name__=='__main__': run(sys.argv[1],sys.argv[2],len(sys.argv)>4,sys.argv[3])
