"""models of a finished map file swapped for ones of another shape, without a new bake: the light of the new corners comes from the old ones beside them
python3 libswap.py N [write]   : round fruits in the boxes (kit2.fruits), brass lamps turned the right side out (place.hanglamp)"""
import sys,json,zlib,base64,importlib.util,numpy as np
from scipy.spatial import cKDTree
import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components
n_=int(sys.argv[1]);wr='write' in sys.argv;sys.argv=[sys.argv[0]]
import geo,kit2,place,mk2,rt;from geo import G,mv,hx,LAY,setlay;from lod import dec,_idx,unoct,addlod
def old(mod):
    q=importlib.util.spec_from_file_location('old_'+mod,f'../bt/mk24/{mod}.py');m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
K2=old('kit2')
f=f'/home/user/horrer/m/{n_}.json';import os;f0=f'../bt/m24/_live{n_}.json';o=json.load(open(f0 if os.path.exists(f0) else f));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15)
A={k:np.array(dec(h,B,k)) for k in h['s'] if not k.startswith('lJ')};lib=A['lib'][:,:4].copy();lay=['atl' if k[:3]=='atl' else k for k in h['lay']];PL=lay.index('plain')
v0=np.concatenate([[0],np.cumsum(lib[:,0])]);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])]);X=np.zeros(A['lI'].shape,np.int32);I_=A['lI'].astype(np.int32)
for i in range(len(lib)): _idx(I_,t0[i],t0[i+1]-t0[i],X)
NN=unoct(A['lN'].astype(float));iB=A['iB'];m1=iB[:,2]==1;off=np.concatenate([[0],np.cumsum(np.where(m1,lib[iB[:,0],0],0))])
def balls(P,N,L,F,pl):
    """fruits of the old kind: loose pieces of 4-9 corners that lie on a ball: [(corners, middle, radius)] in order"""
    f=F[(L[F]==pl).all(1)];n=len(P)
    if len(f)<20: return []
    g=sp.coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),(n,n));_,lab=connected_components(g,False);u,c=np.unique(lab[np.unique(f)],return_counts=True);R=[]
    for q in u[(c>=4)&(c<=9)]:
        j=np.flatnonzero(lab==q);p,nn=P[j],N[j];pm,nm=p.mean(0),nn.mean(0);r=((p-pm)*(nn-nm)).sum()/max(((nn-nm)**2).sum(),1e-9);m=pm-r*nm
        if .02<r<.09 and np.abs(p-m-r*nn).max()<.004: R.append((j,m,r))
    return sorted(R,key=lambda x:x[0][0])
def fit(a,b):
    """b = s R a + t"""
    ma,mb=a.mean(0),b.mean(0);x,y=a-ma,b-mb;U,S,W=np.linalg.svd(y.T@x);D=np.diag([1,1,np.sign(np.linalg.det(U@W))]);R=U@D@W;s=np.trace(np.diag(S)@D)/(x**2).sum();t=mb-s*R@ma;return s,R,t,np.abs(b-(s*(R@a.T).T+t)).max()
LAY0=list(LAY);PAL=(('c8542a','e08a2e'),('8a2a20','c03a2a'),('6a8a34','9ab84a'),('d8a838','ecd06a'));OLD={}
def oldc(sd):
    if sd not in OLD:
        g=K2.fruitbox(sd);g.fin();OLD[sd]=np.array([m for _,m,_ in balls(g.V,g.N,g.L,g.F,LAY.index('plain'))])
    return OLD[sd]
class Mdl: pass
def get(i):
    m=Mdl();r=slice(v0[i],v0[i+1]);m.P=A['lP'][r]/float(lib[i,3]);m.N=NN[r];m.N8=A['lN'][r];m.U=A['lU'][r];m.T=A['lT'][r];m.M=A['lM'][r];m.F=X[t0[i]:t0[i+1]];m.ns=lib[i,1];return m
new={};cop=lambda i:np.flatnonzero(iB[:,0]==i)
def visible(P,F,sel):
    """faces of sel that can be seen from somewhere outside"""
    R=rt.RT(P,F);c=P[F[sel]].mean(1);e1=P[F[sel][:,1]]-P[F[sel][:,0]];e2=P[F[sel][:,2]]-P[F[sel][:,0]];n=np.cross(e1,e2);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;k=np.arange(220)+.5;ph=np.arccos(.97-1.12*k/220);th=np.pi*(1+5**.5)*k;D=np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1);ok=np.zeros(len(sel),int)
    for d in D:
        q=(n@d>.08)&(ok<1)
        if q.any(): w=np.flatnonzero(q);p=np.asarray(R.hit(c[w]+n[w]*.002,np.tile(d,(len(w),1)))[0]).astype(np.int64);ok[w[(p<0)|(p>=4294967295)]]+=1
    return ok>=1
for i in range(len(lib)):
    m=get(i);b=balls(m.P,m.N,m.M[:,0],m.F,PL)
    if len(b)<5: continue
    assert len(b)%13==0,(i,len(b));V,N,T,F,src=[],[],[],[],[];dr=np.zeros(len(m.P),bool);nb=0
    for q in range(0,len(b),13):
        Q=b[q:q+13];C=np.array([x[1] for x in Q]);best=min(((*fit(oldc(sd),C),sd) for sd in range(48) if len(oldc(sd))==13),key=lambda x:x[3]);s,R,t,e,sd=best;j=np.concatenate([x[0] for x in Q]);dr[j]=True;tc=(m.T[j]/196.).mean(0);pc=min(PAL,key=lambda c:np.abs(tc-(hx(c[0])+hx(c[1]))/2*1.0).sum())
        print(f'  map {n_} model {i} box {q//13}: seed {sd} error {e*1000:.1f} mm, size {s:.2f}, colour {pc[0]}, copies {len(cop(i))}');assert e<.006
        g=kit2.fruits(sd,pc);g.fin();V.append(s*(R@g.V.T).T+t);N.append((R@g.N.T).T);T.append(g.T);F.append(g.F+nb);src.append(np.full(len(g.V),j[0]));nb+=len(g.V);m.old=np.flatnonzero(dr)
    V,N,T,F,src=[np.concatenate(x) for x in (V,N,T,F,src)];kf=~dr[m.F].any(1);S0=m.F[:m.ns][kf[:m.ns]];S1=m.F[m.ns:][kf[m.ns:]];n0=len(m.P);PP=np.concatenate([m.P,V]);allF=np.concatenate([S0,S1,F+n0]);sel=np.arange(len(S0)+len(S1),len(allF));vis=visible(PP,allF,sel);F=F[vis]
    new[i]=dict(P=PP,N8=np.concatenate([m.N8,mk2.octa(N)]),U=np.concatenate([m.U,np.round(V[:,:2]*512).astype(np.int16)]),T=np.concatenate([m.T,np.clip(np.round(T*196),0,255).astype(np.uint8)]),M=np.concatenate([m.M,m.M[src]]),S=np.concatenate([S0,F+n0]),L=S1,n0=n0,V=V,N=N,old=np.flatnonzero(dr),m=m);print(f'    triangles {len(m.F)} -> {len(S0)+len(S1)+len(F)} (unseen {int((~vis).sum())})')
# the brass lamp whose metal was inside out
ns_=dict(vars(place));exec(open('../bt/mk24/hanglamp_old.py').read(),ns_);g0=ns_['hanglamp']() if n_ in(0,1,2,3) else None
if g0:
    g0.fin();g1=place.hanglamp();g1.fin()
    for i in range(len(lib)):
        if not .3*len(g0.V)<lib[i,0]<=len(g0.V): continue
        m=get(i);d,j=cKDTree(g0.V).query(m.P)
        if d.max()>.004: continue
        print('  map',n_,'lamp: model',i,'copies',len(cop(i)),'modes',np.unique(iB[cop(i),2]));F=g1.F;b_=m.M
        a,k=cKDTree(m.P).query(g1.V);M=m.M[k];sl=np.array(lay);want=np.array([LAY.index(l) if l in LAY else 0 for l in lay]);
        tb=np.zeros(len(m.P),bool);tb[np.abs((m.N*(m.P*[1,0,1])).sum(1))>-1]=True
        new[i]=dict(P=np.concatenate([m.P,g1.V]),N8=np.concatenate([m.N8,mk2.octa(g1.N)]),U=np.concatenate([m.U,m.U[k]]),T=np.concatenate([m.T,m.T[k]]),M=np.concatenate([m.M,M]),S=F+len(m.P),L=np.zeros((0,3),int),n0=len(m.P),V=g1.V,N=g1.N,old=np.arange(len(m.P)),m=m)
if not new: print('nothing');sys.exit()
# light of the new corners of every copy
VL=[]
for q in range(len(iB)):
    i=iB[q,0]
    if not m1[q]: continue
    L=A['iV'][off[q]:off[q+1]]
    if i in new:
        w=new[i];t=cKDTree(np.concatenate([w['m'].P[w['old']],w['m'].N[w['old']]*.05],1));d,j=t.query(np.concatenate([w['V'],w['N']*.05],1),k=min(6,len(w['old'])));wt=1/(d+.01);l=(L[w['old']][j].astype(float)*wt[...,None]).sum(1)/wt.sum(1)[:,None];L=np.concatenate([L,np.clip(np.round(l),0,255).astype(np.uint8)]);L=L[None]  # put in order below
    VL.append((i,L))
O=mk2.Out();P2,N2,U2,T2,M2,I2,lb,ordr=[],[],[],[],[],[],lib.copy(),{}
for i in range(len(lib)):
    if i not in new:
        r=slice(v0[i],v0[i+1]);P2.append(A['lP'][r]);N2.append(A['lN'][r]);U2.append(A['lU'][r]);T2.append(A['lT'][r]);M2.append(A['lM'][r]);I2.append(A['lI'][t0[i]:t0[i+1]]);continue
    w=new[i];F=np.concatenate([w['S'],w['L']]).astype(int);od=F.ravel();_,ix=np.unique(od,return_index=True);vs=od[np.sort(ix)];nw=np.full(len(w['P']),-1);nw[vs]=np.arange(len(vs));F=nw[F];ordr[i]=vs;a=F.ravel();mx=np.maximum.accumulate(np.concatenate([[0],a[:-1]]));I2.append((a-mx).reshape(-1,3).astype(np.int16));sc=lib[i,3];assert np.abs(w['P'][vs]*sc).max()<32767
    P2.append(np.round(w['P'][vs]*sc).astype(np.int16));N2.append(w['N8'][vs]);U2.append(w['U'][vs]);T2.append(w['T'][vs]);M2.append(w['M'][vs]);lb[i,:3]=len(vs),len(w['S']),len(w['L'])
A2=dict(A);A2.update(lP=np.concatenate(P2),lN=np.concatenate(N2),lU=np.concatenate(U2),lT=np.concatenate(T2),lM=np.concatenate(M2),lI=np.concatenate(I2),lib=lb,iV=np.concatenate([L[0][ordr[i]] if L.ndim==3 else L for i,L in VL]))
for k in h['s']:
    if k.startswith('lJ'): continue
    x=A2[k].astype(A[k].dtype);O.add(k,x,h['s'][k][4])
b=b''.join(O.b);print('corners',len(A['lP']),'->',len(A2['lP']),'light',len(A['iV']),'->',len(A2['iV']))
if wr:
    h['s']=O.h;h['n']=len(b);o['d']=base64.b64encode(zlib.compress(b,9)[2:-4]).decode();json.dump(o,open(f,'w'),separators=(',',':'));print('written',addlod(f))
