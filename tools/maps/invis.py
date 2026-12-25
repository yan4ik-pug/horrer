"""python3 invis.py N [eyes] [rays] : what stops bullets although nothing can be seen there, and what can be seen but lets them through
   compares the boxes and ramps of m/N.json with its front faces; door leaves are left out. Result also in ../qk/invisN.npz (share of tight hits per box)"""
import sys,time,json,numpy as np,numba as nb
from zfj import world
from rt import RT
@nb.njit(parallel=True,fastmath=True,cache=True)
def cast(O,D,B,R,far):
    n=len(O);T=np.empty(n,np.float32);W=np.empty(n,np.int32)
    for i in nb.prange(n):
        ox,oy,oz=O[i];dx,dy,dz=D[i];best=far[i];hit=-1
        for k in range(len(B)):
            c=B[k,4];s=B[k,5];X=ox-B[k,0];Z=oz-B[k,1];t0=-1e9;t1=1e9;ok=True
            for j in range(3):
                if j==0: p=X*c-Z*s;d=dx*c-dz*s;lo=-B[k,2];hi=B[k,2]
                elif j==1: p=X*s+Z*c;d=dx*s+dz*c;lo=-B[k,3];hi=B[k,3]
                else: p=oy;d=dy;lo=B[k,6];hi=B[k,7]
                if abs(d)<1e-9:
                    if p<lo or p>hi: ok=False;break
                    continue
                u=(lo-p)/d;v=(hi-p)/d
                if u>v: u,v=v,u
                if u>t0: t0=u
                if v<t1: t1=v
                if t0>t1: ok=False;break
            if not ok or t1<0: continue
            if B[k,8]>0:
                r=int(B[k,8])-1;g=oy-R[r,0]-R[r,1]*ox-R[r,2]*oz;e=dy-R[r,1]*dx-R[r,2]*dz
                if abs(e)<1e-9:
                    if g>0: continue
                else:
                    t=-g/e
                    if e<0: t0=max(t0,t)
                    else: t1=min(t1,t)
                    if t0>t1: continue
            if t0<0 or t0>=best: continue
            best=t0;hit=k
        T[i]=best;W[i]=hit
    return T,W
def boxes(h,D):
    b=D('bx').astype(float);r=D('rp').astype(float);n=len(b);B=np.zeros((n+len(r),9),np.float64);B[:n,0]=b[:,0];B[:n,1]=b[:,1];B[:n,2]=b[:,2];B[:n,3]=b[:,3];B[:n,4]=np.cos(b[:,4]);B[:n,5]=np.sin(b[:,4]);B[:n,6]=b[:,5];B[:n,7]=b[:,6]
    fl=np.concatenate([b[:,8],np.full(len(r),3)]);mt=np.concatenate([b[:,7],np.zeros(len(r))]);Q=np.zeros((max(1,len(r)),3))
    for i,q in enumerate(r):
        x0,z0,x1,z1,y0,y1,z,bot=q[:8];B[n+i]=[(x0+x1)/2,(z0+z1)/2,(x1-x0)/2,(z1-z0)/2,1,0,max(bot,min(y0,y1)-6),max(y0,y1),i+1];s=(y1-y0)/((z1-z0) if z else (x1-x0));Q[i]=[y0-s*(z0 if z else x0),0 if z else s,s if z else 0]
    return B,Q,fl.astype(int),mt.astype(int),n
def main(i,ne=2600,nr=700,seed=1):
    t0=time.time();f=f'/home/user/horrer/m/{i}.json';h,D,V,F,L,K,C,O=world(f);lk=h['lay'];B,Q,fl,mt,n=boxes(h,D);sol=(K[F[:,0]]&128)==0
    g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(g,axis=1);g/=a[:,None]+1e-12;ok=a>1e-9;Fs=F[ok];gs=g[ok];Os=O[ok];Ls=L[Fs[:,0]];ss=sol[ok];rt=RT(V,Fs)
    # eyes: walkable squares of the grid, a random place in each, standing and crouching
    H=D('nH').reshape(-1);nx,nz,st,na,nb_,nl=h['nav'];cell=np.where(H>0)[0];r=np.random.default_rng(seed);cell=r.choice(cell,min(ne,len(cell)),replace=False);l=cell//(na*nb_);c=cell%(na*nb_);E=np.stack([nx+(c//nb_+.5)*st,(H[cell].astype(float)-1)/20-3+np.where(r.random(len(cell))<.75,1.6,1.05),nz+(c%nb_+.5)*st],1)
    o=np.repeat(E,nr,0);yaw=r.random(len(o))*2*np.pi;pt=r.normal(0,.16,len(o));d=np.stack([-np.sin(yaw)*np.cos(pt),np.sin(pt),-np.cos(yaw)*np.cos(pt)],1)
    far=np.full(len(o),60.);use=(fl&2)>0;ix=np.where(use)[0];Bu=B[ix].copy();T,W=cast(o,d,Bu,Q,far);W=np.where(W>=0,ix[np.maximum(W,0)],-1)
    # the first front face (back faces are not drawn), leaves with holes do not count but are remembered
    v=np.full(len(o),60.);vo=np.full(len(o),-1);leaf=np.zeros(len(o),bool);p=o.copy();t=np.zeros(len(o));A=np.arange(len(o))
    for _ in range(40):
        pi,tf,_a,_b=rt.hit(p[A].astype(np.float32),d[A].astype(np.float32));pi=pi.astype(np.int64);m=(pi>=0)&(pi<4294967295);A=A[m];pi=pi[m];tf=tf[m];t[A]+=tf;k=t[A]<60;A=A[k];pi=pi[k]
        if not len(A): break
        fr=((gs[pi]*d[A]).sum(1)<0)&ss[pi];e=A[fr];v[e]=t[e];vo[e]=pi[fr];lf=~ss[pi];leaf[A[lf]]=True;A=A[~fr];t[A]+=2e-3;p[A]=o[A]+d[A]*t[A][:,None]
        if not len(A): break
    hit=W>=0;air=hit&(T<v-.30);tight=hit&(np.abs(T-v)<=.12);tot=np.bincount(W[hit],minlength=len(B));na_=np.bincount(W[air],minlength=len(B));nt=np.bincount(W[tight],minlength=len(B))
    print(f'== map {i} rays {len(o)} hits {hit.sum()} in the air {air.sum()} ({100*air.sum()/hit.sum():.2f}%) through visible {((v<T-.5)).sum()} ({100*(v<T-.5).mean():.2f}%) time {time.time()-t0:.0f}')
    np.savez(f'../qk/invis{i}.npz',tot=tot,air=na_,tight=nt);w=np.bincount(W[air],weights=1./(1+T[air]),minlength=len(B));nm=['stone','wood','metal','sand','water','snow']
    for b in np.argsort(-w)[:26]:
        if na_[b]<12: break
        s=air&(W==b);j=np.where(s)[0];ex=np.median(np.minimum(v[j],60)-T[j]);x=o[j]+d[j]*T[j][:,None];q=B[b];print(f'{"ramp" if b>=n else "box"} {b} {nm[mt[b]] if mt[b]<6 else mt[b]} f{fl[b]} air {na_[b]}/{tot[b]} gap {ex:.2f} at',np.round(np.median(x,0),1).tolist(),'c',np.round(q[:2],2).tolist(),'half',np.round(q[2:4],2).tolist(),'y',np.round(q[6:8],2).tolist(),'ang',round(float(np.degrees(np.arctan2(q[5],q[4])))),'from',np.round(o[j[0]],1).tolist())
    # visible but no body
    th=(v<T-.5)&(v<25);key=Os[np.maximum(vo,0)];u,cn=np.unique(key[th],return_counts=True);z=np.argsort(-cn)[:14];print('through:',[(int(u[k]),int(cn[k]),np.round(np.median((o+d*v[:,None])[th&(key==u[k])],0),1).tolist()) for k in z])
if __name__=='__main__': main(int(sys.argv[1]),*[int(x) for x in sys.argv[2:4]])
