"""For every dot of the glove's picture: place, normals, shade, and what it is (finger, pad, cord, strap...)."""
import numpy as np,sys,time,cv2
sys.path.insert(0,'../ag');sys.path.insert(1,'../sk')
from bk import raster,curv,occ,scene
from sdf import f32
import gshape as G
S=2048
def bake():
    t0=time.time();log=lambda *a:print('%5.1f'%(time.time()-t0),*a,flush=True);h=np.load('hi.npz');V,F=h['V'],h['F'].astype(np.int64);l=np.load('lt.npz');P0,N0,F0,L=l['P'],l['N'],l['F'].astype(np.int64),l['L'];two=np.isin(L,[0,1,2,3,8,10])
    n=len(V);fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,i],3),n) for i in range(3)],1);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-14);K=curv(V,F,N,3)
    tid=np.full((S,S),-1,np.int32);ba=np.zeros((S,S,3),f32);raster((l['UR']*S).astype(f32),F0,S,tid,ba);tl=np.full((S,S),-1,np.int32);bl=np.zeros((S,S,3),f32);raster((l['UL']*S).astype(f32),F0[two],S,tl,bl)
    tl=np.where(tl>=0,np.flatnonzero(two)[np.maximum(tl,0)],-1);print('both at once',int(((tid>=0)&(tl>=0)).sum()));left=(tid<0)&(tl>=0);tid[left]=tl[left];ba[left]=bl[left];M=np.flatnonzero(tid.ravel()>=0);t=tid.ravel()[M];b=ba.reshape(-1,3)[M];lf=left.ravel()[M];log('dots',len(M),len(M)/S/S)
    f=F0[t];g=lambda X:(X[f]*b[:,:,None]).sum(1);p=g(P0).astype(f32);nl=g(N0);nl/=np.maximum(np.linalg.norm(nl,axis=1,keepdims=True),1e-9)
    e1=P0[F0[:,1]]-P0[F0[:,0]];e2=P0[F0[:,2]]-P0[F0[:,0]];TT=[]
    for U0 in (l['UR'],l['UL']): d1=U0[F0[:,1]]-U0[F0[:,0]];d2=U0[F0[:,2]]-U0[F0[:,0]];dt=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];dt=np.where(np.abs(dt)<1e-12,1e-12,dt)[:,None];TT.append(((e1*d2[:,1:]-e2*d1[:,1:])/dt,(e2*d1[:,:1]-e1*d2[:,:1])/dt))
    Tu=np.where(lf[:,None],TT[1][0][t],TT[0][0][t]);Tv=np.where(lf[:,None],TT[1][1][t],TT[0][1][t])
    sc=scene(V,F);m=len(p);tri=np.full(m,-1,np.int64);bu=np.zeros(m,f32);bv=np.zeros(m,f32)
    for off,sg,mx_ in ((.0016,-1,.0045),(.0035,-1,.009),(.0,-1,.01),(.0,1,.01)):
        q=np.flatnonzero(tri<0)
        if not len(q): break
        o=(p[q]+nl[q]*off).astype(f32);d=(nl[q]*sg).astype(f32);r=sc.run(o,d,np.full(len(q),mx_,f32),output=True);pr=r['primID'];ok=pr>=0;ok&=((fn[pr]*nl[q]).sum(1)>0)|(off==0);k=q[ok];tri[k]=pr[ok];bu[k]=r['u'][ok];bv[k]=r['v'][ok]
    q=np.flatnonzero(tri<0);log('lost',len(q))
    if len(q):
        from scipy.spatial import cKDTree
        j=cKDTree(V).query(p[q],workers=-1)[1];ft=np.zeros(n,np.int64);ft[F[:,0]]=np.arange(len(F));ft[F[:,1]]=np.arange(len(F));ft[F[:,2]]=np.arange(len(F));tri[q]=ft[j];bu[q]=bv[q]=1/3
    w=np.stack([1-bu-bv,bu,bv],1);H=F[tri];g=lambda X:(X[H]*(w[:,:,None] if X.ndim>1 else w)).sum(1);ph=g(V).astype(f32);nh=g(N);nh/=np.maximum(np.linalg.norm(nh,axis=1,keepdims=True),1e-9);cv=g(K);log('high')
    rng=np.random.default_rng(1);yy,xx=np.divmod(M,S);qs=np.flatnonzero(((yy&1)==0)&((xx&1)==0));z=np.zeros((S//2,S//2),f32);A=[z.copy() for _ in range(3)]
    A[0][yy[qs]>>1,xx[qs]>>1]=occ(sc,ph[qs],nh[qs].astype(f32),40,.05,rng);A[1][yy[qs]>>1,xx[qs]>>1]=occ(sc,ph[qs],nh[qs].astype(f32),24,.0075,rng);A[2][yy[qs]>>1,xx[qs]>>1]=1
    bl_=lambda x,s:cv2.GaussianBlur(x,(0,0),s);up=lambda x:cv2.resize(x.astype(f32),(S,S),interpolation=cv2.INTER_LINEAR).ravel()[M];W=bl_(A[2],1.2);W2=bl_(A[2],.7);ao=up(np.where(W>.02,bl_(A[0],1.2)/np.maximum(W,.02),1));a2=up(np.where(W2>.02,bl_(A[1],.7)/np.maximum(W2,.02),1));log('shade')
    e=G.ev(ph,full=True);D=e['F'];fd=np.stack([d['d'] for d in D],1);k=fd.argmin(1).astype(np.int8);r=np.arange(m);o={'fk':k,'fd':fd[r,k]}
    for nm in ('s','x','y','pad','flex','cord'): o['f_'+nm]=np.stack([d[nm] for d in D],1)[r,k].astype(f32)
    # the thumb seen from the hand as well
    o['t_s']=D[4]['s'].astype(f32);o['t_d']=D[4]['d'].astype(f32)
    for nm in ('guard','panel','loop','label','rim','palmp','dome','cord','inner'): o[nm]=np.asarray(e[nm]).astype(f32)
    np.savez('bk.npz',M=M.astype(np.int32),p=ph,pl=p,n=nh.astype(f32),nl=nl.astype(f32),left=lf,ao=ao.astype(f32),a2=a2.astype(f32),cv=cv.astype(f32),L=L[t].astype(np.int8),Tu=Tu.astype(f32),Tv=Tv.astype(f32),S=S,**o);log('saved')
if __name__=='__main__': bake()
