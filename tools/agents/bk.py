"""What the painter needs for every dot of the picture: place, normals, part, garment coordinates, shade."""
import numpy as np,sys,time,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sk'))
import numba as nb
from rv import scene,hemi,frame
from sdf import f32,vnorm
@nb.njit(cache=True)
def raster(uv,F,S,tid,ba):
    for t in range(len(F)):
        a,b,c=F[t];ax=uv[a,0];ay=uv[a,1];bx=uv[b,0];by=uv[b,1];cx=uv[c,0];cy=uv[c,1];d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if abs(d)<1e-9: continue
        x0=max(0,int(np.floor(min(ax,bx,cx)-.5)));x1=min(S-1,int(np.ceil(max(ax,bx,cx)+.5)));y0=max(0,int(np.floor(min(ay,by,cy)-.5)));y1=min(S-1,int(np.ceil(max(ay,by,cy)+.5)))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5;py=y+.5;v=((px-ax)*(cy-ay)-(cx-ax)*(py-ay))/d;w=((bx-ax)*(py-ay)-(px-ax)*(by-ay))/d;u=1-v-w
                if min(u,v,w)>=-1e-6: tid[y,x]=t;ba[y,x,0]=u;ba[y,x,1]=v;ba[y,x,2]=w
def curv(V,F,N,it=2):
    """over zero on ridges, under zero in folds; 1/m"""
    n=len(V);E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);c=np.bincount(E.ravel(),minlength=n).astype(float);c=np.maximum(c,1);s=np.stack([np.bincount(E[:,0],V[E[:,1],i],n)+np.bincount(E[:,1],V[E[:,0],i],n) for i in range(3)],1);d=V[E[:,0]]-V[E[:,1]];l=(d*d).sum(1);l2=(np.bincount(E[:,0],l,n)+np.bincount(E[:,1],l,n))/c;k=-((s/c[:,None]-V)*N).sum(1)*4/np.maximum(l2,1e-9)
    for _ in range(it): k=(k+(np.bincount(E[:,0],k[E[:,1]],n)+np.bincount(E[:,1],k[E[:,0]],n))/c)*.5
    return k.astype(f32)
def occ(sc,o,n,k,far,rng):
    T,B=frame(n);h=np.zeros(len(o),f32);r=rng.random(len(o))*6.283;c,s=np.cos(r),np.sin(r);o=(o+n*9e-4).astype(f32);fr=np.full(len(o),far,f32)
    for d in hemi(k): x=d[0]*c-d[1]*s;y=d[0]*s+d[1]*c;h+=sc.run(o,(T*x[:,None]+B*y[:,None]+n*d[2]).astype(f32),fr.copy(),query='OCCLUDED')==-1
    return h/k
def bake(name,S=2048,verb=True):
    t0=time.time();log=lambda *a:verb and print('%5.1f'%(time.time()-t0),*a,flush=True);h=np.load(f'hi_{name}.npz');V,F,A,I=h['V'],h['F'],h['A'],h['I'];l=np.load(f'lo_{name}.npz');P0,N0,U0,F0=l['P0'],l['N0'],l['U0'],l['F0'].astype(np.int64)
    n=len(V);fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,i],3),n) for i in range(3)],1);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-14);K=curv(V,F,N);log('high',len(F))
    tid=np.full((S,S),-1,np.int32);ba=np.zeros((S,S,3),f32);raster(U0*S,F0,S,tid,ba);M=np.flatnonzero(tid.ravel()>=0);t=tid.ravel()[M];b=ba.reshape(-1,3)[M];log('dots',len(M))
    f=F0[t];g=lambda X:(X[f]*b[:,:,None]).sum(1);p=g(P0);nl=g(N0);nl/=np.maximum(np.linalg.norm(nl,axis=1,keepdims=True),1e-9)
    e1=P0[F0[:,1]]-P0[F0[:,0]];e2=P0[F0[:,2]]-P0[F0[:,0]];d1=U0[F0[:,1]]-U0[F0[:,0]];d2=U0[F0[:,2]]-U0[F0[:,0]];dt=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];dt=np.where(np.abs(dt)<1e-12,1e-12,dt)[:,None];Tu=(e1*d2[:,1:]-e2*d1[:,1:])/dt;Tv=(e2*d1[:,:1]-e1*d2[:,:1])/dt
    sc=scene(V,F);m=len(p);best=np.full(m,9.,f32);tri=np.full(m,-1,np.int64);bu=np.zeros(m,f32);bv=np.zeros(m,f32)
    # from outside inwards, then farther out, then from inside
    for off,sg,mx_ in ((.0055,-1,.018),(.013,-1,.03),(.0,-1,.03),(.0,1,.03)):
        q=np.flatnonzero(tri<0)
        if not len(q): break
        o=(p[q]+nl[q]*off).astype(f32);d=(nl[q]*sg).astype(f32);r=sc.run(o,d,np.full(len(q),mx_,f32),output=True);pr=r['primID'];ok=pr>=0;fnn=(fn[pr]*nl[q]).sum(1)>0;ok&=fnn|(off==0);k=q[ok];tri[k]=pr[ok];bu[k]=r['u'][ok];bv[k]=r['v'][ok]
    q=np.flatnonzero(tri<0)
    if len(q):
        from scipy.spatial import cKDTree
        j=cKDTree(V).query(p[q],workers=-1)[1];ft=np.zeros(n,np.int64);ft[F[:,0]]=np.arange(len(F));ft[F[:,1]]=np.arange(len(F));ft[F[:,2]]=np.arange(len(F));tri[q]=ft[j];bu[q]=bv[q]=1/3
    log('hits, lost',len(q));w=np.stack([1-bu-bv,bu,bv],1);G=F[tri];g=lambda X:(X[G]*(w[:,:,None] if X.ndim>1 else w)).sum(1)
    ph=g(V);nh=g(N);fl=(nh*nl).sum(1)<-.2;nh[fl]*=-1;nh/=np.maximum(np.linalg.norm(nh,axis=1,keepdims=True),1e-9);at=g(A);cv=g(K);lab=I[tri]
    # shade: every fourth dot, spread back; hands and arms do not shade the trunk
    rng=np.random.default_rng(1);yy,xx=np.divmod(M,S);sub=((yy&1)==0)&((xx&1)==0);grp=h['grp'];arm=np.isin(np.arange(len(grp)),np.flatnonzero(grp=='a'));Fa=arm[I];cen=V[F].mean(1);Fa|=(grp[I]=='s')&(np.abs(cen[:,0])>.235);sB=scene(V,F[~Fa]);qs=np.flatnonzero(sub);lA=arm[lab]|((grp[lab]=='s')&(np.abs(ph[:,0])>.235));ao=np.zeros((S//2,S//2),f32);a2=np.zeros_like(ao);wt=np.zeros_like(ao)
    for sel,scn in ((~lA[qs],sB),(lA[qs],sc)):
        k=qs[sel];a=occ(scn,ph[k],nh[k],36,.16,rng);c=occ(scn,ph[k],nh[k],20,.022,rng);ao[yy[k]>>1,xx[k]>>1]=a;a2[yy[k]>>1,xx[k]>>1]=c;wt[yy[k]>>1,xx[k]>>1]=1
    import cv2
    bl=lambda x,s:cv2.GaussianBlur(x,(0,0),s);W=bl(wt,1.1);W2=bl(wt,.7);AO=np.where(W>.02,bl(ao,1.1)/np.maximum(W,.02),1);A2=np.where(W2>.02,bl(a2,.7)/np.maximum(W2,.02),1);up=lambda x:cv2.resize(x.astype(f32),(S,S),interpolation=cv2.INTER_LINEAR).ravel()[M]
    ao=up(AO);a2=up(A2);log('shade')
    np.savez(f'bk_{name}.npz',M=M.astype(np.int32),P=ph.astype(f32),PL=p.astype(f32),Nl=nl.astype(f32),N=nh.astype(f32),A=at.astype(f32),L=lab.astype(np.int16),ao=ao,a2=a2,cv=cv.astype(f32),t=t.astype(np.int32),Tu=Tu.astype(f32),Tv=Tv.astype(f32),names=h['names'],S=S);log('saved')
if __name__=='__main__':
    for n in sys.argv[1:]: bake(n)
