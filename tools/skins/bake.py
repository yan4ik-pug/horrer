"""New unwrap of every weapon and the maps the painters need: position, normal, part, class, occlusion, distance to sharp edges and to corners."""
import sys,time,numpy as np,numba as nb,xatlas
from wlib import *
from models import load
from scipy.spatial import cKDTree
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
S=2048
# class of every part by its rank (largest first): P paint, Q second paint, A accent, M dark metal, B bright metal, K black polymer, R rubber, G glass
CL={'ak':{0:'P',1:'P',2:'P',3:'P',4:'Q',5:'P',6:'P',7:'B',10:'M',13:'A',16:'A',17:'P',18:'P',19:'P',8:'M',22:'A',23:'A'},
'aug':{0:'P',1:'Q',2:'M',3:'K',4:'P',7:'K',10:'K',12:'R',15:'Q',8:'M',14:'B',16:'M',17:'K',20:'K',11:'A',23:'M'},
'm4':{0:'P',1:'P',2:'P',3:'Q',4:'P',5:'P',7:'P',15:'P',16:'P',17:'P',18:'P',10:'K',14:'B',9:'M',11:'A',12:'A',22:'B'},
'r870':{0:'P',1:'P',3:'P',5:'R',9:'B',6:'M'},
'p90':{0:'P',1:'P',2:'Q',5:'G',3:'A',6:'M',11:'M',9:'A',10:'A'},
'tpm':{0:'P',1:'Q',2:'P',3:'M',4:'B',5:'A',6:'M'},
'xm':{0:'P',2:'P',3:'Q',4:'P',7:'R',5:'M',12:'A',13:'A',15:'A'},
'awp':{0:'P',2:'K',4:'R',5:'P',6:'P',3:'M',9:'K',20:'A',13:'M',14:'M'},
'g17':{0:'P',1:'P',2:'B',5:'K',6:'M',7:'M'},
'usp':{0:'P',1:'P',2:'P',3:'P',6:'P',7:'P',10:'P',5:'K',8:'K',9:'K',4:'M',19:'M'},
'de':{0:'P',1:'P',2:'P',3:'P',4:'M',10:'B',5:'B',7:'B'},
'kn0':{0:'P',1:'Q',2:'A',3:'A',4:'K',5:'K',6:'K'},'kn1':{0:'P',1:'P',2:'P',3:'P',4:'P'},'kn2':{0:'K',1:'P',2:'A'},'kn3':{0:'K',1:'P'},
'kn4':{0:'P',1:'A',2:'A',3:'A',4:'K',5:'A',6:'M',7:'M',8:'M',9:'M',10:'B',11:'B',12:'B',13:'B'},'kn5':{0:'Q',1:'P'},'kn6':{0:'P'},'kuk':{0:'P',1:'K'}}
CL['m4s']={0:'P',1:'P',2:'P',**{r+1:c for r,c in CL['m4'].items() if r>1}}
DFC={'kn1':'K','kn4':'K','kn6':'K','kn5':'B'}
@nb.njit(cache=True)
def raster(uv,F,S,tid,ba):
    for t in range(len(F)):
        a,b,c=F[t];ax=uv[a,0];ay=uv[a,1];bx=uv[b,0];by=uv[b,1];cx=uv[c,0];cy=uv[c,1];d=(bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
        if abs(d)<1e-9: continue
        x0=max(0,int(np.floor(min(ax,bx,cx)-.5)));x1=min(S-1,int(np.ceil(max(ax,bx,cx)+.5)));y0=max(0,int(np.floor(min(ay,by,cy)-.5)));y1=min(S-1,int(np.ceil(max(ay,by,cy)+.5)))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5;py=y+.5;v=((px-ax)*(cy-ay)-(cx-ax)*(py-ay))/d;w=((bx-ax)*(py-ay)-(px-ax)*(by-ay))/d;u=1-v-w;m=min(u,v,w)
                if m>=-1e-6 or (tid[y,x]<0 and m>-.12 and False):
                    tid[y,x]=t;ba[y,x,0]=u;ba[y,x,1]=v;ba[y,x,2]=w
def hemi(n):
    i=np.arange(n)+.5;phi=i*np.pi*(1+5**.5);z=np.sqrt(1-i/n);r=np.sqrt(i/n);return np.stack([r*np.cos(phi),r*np.sin(phi),z],1)
def frame(N):
    s=np.where(N[:,2]>=0,1.,-1.);a=-1/(s+N[:,2]);b=N[:,0]*N[:,1]*a;return np.stack([1+s*N[:,0]**2*a,s*b,-s*N[:,0]],1),np.stack([b,s+N[:,1]**2*a,-N[:,1]],1)
def scene(P,I):
    s=rtcs.EmbreeScene();TriangleMesh(s,P[I].astype(np.float32));return s
def occl(sc,P,N,n,far,eps=1e-4,flip=False,rng=None):
    D=hemi(n);T,B=frame(N);h=np.zeros(len(P),np.float32);rot=(rng.random(len(P))*6.283) if rng is not None else np.zeros(len(P));c,s=np.cos(rot),np.sin(rot)
    O=(P+N*eps).astype(np.float32);far_=np.full(len(P),far,np.float32)
    for d in D:
        x=d[0]*c-d[1]*s;y=d[0]*s+d[1]*c;W=(T*x[:,None]+B*y[:,None]+N*d[2]).astype(np.float32);r=sc.run(O,W,far_.copy(),query='OCCLUDED');h+=(r!=-1) if r.dtype!=bool else r
    return 1-h/n
def go(k):
    t0=time.time();m=load(k);P,N,I=m['P'],m['N'],m['I'];ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1)/2
    cl,nc=comps(P,I);A=np.bincount(cl,ar,nc);rk=np.empty(nc,int);rk[np.argsort(-A)]=np.arange(nc);R=m['part'].copy() if 'part' in m else rk[cl];tab=m.get('pc') or CL[k];dc=DFC.get(k,'M');cls=np.array([ord(tab.get(int(r),dc)) for r in R],np.uint8)
    # drop triangles nobody can see (the part alone, so that a pulled magazine is still whole)
    fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12);vis=np.zeros(len(I),bool);sc=scene(P,I)
    vn=N[I].mean(1);s=np.sign((fn*vn).sum(1));s[s==0]=1;fn=fn*s[:,None]
    for w in ([1/3,1/3,1/3],[.8,.1,.1],[.1,.8,.1],[.1,.1,.8]):
        c=(P[I]*np.array(w)[None,:,None]).sum(1);vis|=occl(sc,c,fn,48,5.,2e-4)>0;vis|=occl(sc,c,-fn,24,5.,2e-4)>0
    if 'pc' in m:
        h=np.nonzero(~vis&(ar>1e-9))[0];g=[(i/7,j/7,1-i/7-j/7) for i in range(8) for j in range(8-i)]+[(.97,.015,.015),(.015,.97,.015),(.015,.015,.97),(.49,.49,.02),(.49,.02,.49),(.02,.49,.49)]
        for w in g:
            if not len(h): break
            w=np.clip(np.array(w),.012,None);w=w/w.sum();c=(P[I[h]]*w[None,:,None]).sum(1);q=(occl(sc,c,fn[h],32,5.,2e-4)>0)|(occl(sc,c,-fn[h],16,5.,2e-4)>0);vis[h[q]]=True;h=h[~q]
    vis&=ar>1e-9;big=np.isin(R,[0,1,2,3,4,5]);keep=vis|False
    I=I[keep];R=R[keep];cls=cls[keep];ar=ar[keep]
    # weld for the unwrapper; dull parts get less room in the picture
    q=np.concatenate([np.round(P/1e-5),np.round(N*20)],1);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);J=inv[I];ok=(J[:,0]!=J[:,1])&(J[:,1]!=J[:,2])&(J[:,0]!=J[:,2]);J=J[ok];R=R[ok];cls=cls[ok]
    V=P[f];VN=N[f];vr=np.zeros(len(V),int);vr[J]=R[:,None];vc=np.zeros(len(V),np.uint8);vc[J]=cls[:,None]
    X=V.copy();w=np.where(np.isin(vc,[ord('P'),ord('Q')]),1.,.62)
    for r in np.unique(vr):
        s=vr==r;c=X[s].mean(0);X[s]=(X[s]-c)*w[s][0]+c
    at=xatlas.Atlas();at.add_mesh(X.astype(np.float32),J.astype(np.uint32),VN.astype(np.float32));co=xatlas.ChartOptions();co.max_cost=14;co.normal_deviation_weight=.9;co.roundness_weight=.01;co.straightness_weight=3;co.normal_seam_weight=1;co.max_iterations=4
    po=xatlas.PackOptions();po.resolution=1024;po.padding=3;po.bilinear=True;po.rotate_charts=True;po.bruteForce=False;at.generate(co,po)
    vm,F,uv=at[0];F=F.astype(np.int64);W,H=at.width,at.height;s=max(W,H);nat=at.atlas_count if hasattr(at,'atlas_count') else 1
    uv=uv*np.array([W,H])/s;util=at.utilization if not hasattr(at,'get_utilization') else at.get_utilization(0)
    V2=V[vm];N2=VN[vm];c2=vc[vm];r2=vr[vm]
    tid=np.full((S,S),-1,np.int32);ba=np.zeros((S,S,3),np.float32);raster(uv*S,F,S,tid,ba);M=tid>=0;t=tid[M];b=ba[M]
    p=(V2[F[t]]*b[:,:,None]).sum(1);n=(N2[F[t]]*b[:,:,None]).sum(1);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
    c=c2[F[t,0]];r=r2[F[t,0]].astype(np.int16)
    # occlusion at a quarter of the resolution, then spread smoothly over the chart
    rng=np.random.default_rng(1);sub=np.zeros((S,S),bool);sub[1::3,1::3]=True;qs=sub[M];sc2=scene(V2,F);ps,ns=p[qs],n[qs]
    ao=np.maximum(occl(sc2,ps,ns,56,.16,6e-4,rng=rng),occl(sc2,ps,-ns,28,.16,6e-4,rng=rng)*.0);ao2=occl(sc2,ps,ns,32,.03,4e-4,rng=rng)
    # sharp edges and corners from the welded surface
    wf,wi=weld(V,2e-5);WF=wi[J];fv=V[J];fnm=np.cross(fv[:,1]-fv[:,0],fv[:,2]-fv[:,0]);al=np.linalg.norm(fnm,axis=1);fnm/=np.maximum(al,1e-14)[:,None];sg=np.sign((fnm*VN[J].mean(1)).sum(1));sg[sg==0]=1;fnm*=sg[:,None]
    E=np.concatenate([WF[:,[0,1]],WF[:,[1,2]],WF[:,[2,0]]]);ft=np.tile(np.arange(len(WF)),3);op=np.concatenate([WF[:,2],WF[:,0],WF[:,1]]);es=np.sort(E,1);key=es[:,0]*len(wf)+es[:,1];o=np.argsort(key,kind='stable');key=key[o];ft=ft[o];es=es[o];op=op[o];same=np.nonzero(key[1:]==key[:-1])[0];same=same[np.r_[True,np.diff(same)>1]]
    a,b_=ft[same],ft[same+1];cs=(fnm[a]*fnm[b_]).sum(1);ang=np.arccos(np.clip(cs,-1,1));VV=V[wf];e0,e1=VV[es[same,0]],VV[es[same,1]];L=np.linalg.norm(e1-e0,axis=1)
    cv=((VV[op[same+1]]-e0)*fnm[a]).sum(1)<0;hw=np.minimum(al[a],al[b_])/np.maximum(L,1e-9);rad=hw/np.maximum(ang,1e-3)
    sharp=(ang>np.radians(38))|((ang>np.radians(12))&(rad<.0035));sharp&=L>1e-6
    # open borders count as sharp edges too
    def pts(sel,st=.0012):
        out=[]
        for i in np.nonzero(sel)[0]:
            n_=max(2,int(L[i]/st)+1);tt=np.linspace(0,1,n_)[:,None];out.append(e0[i]*(1-tt)+e1[i]*tt)
        return np.concatenate(out) if out else np.array([[9.,9,9]])
    d1=cKDTree(pts(sharp&cv)).query(p,workers=2,distance_upper_bound=.05)[0];d2=cKDTree(pts(sharp&~cv)).query(p,workers=2,distance_upper_bound=.05)[0];d1=np.minimum(d1,.05);d2=np.minimum(d2,.05)
    from scipy.ndimage import gaussian_filter
    def up(v):
        a_=np.zeros((S,S),np.float32);w_=np.zeros((S,S),np.float32);sm=M&sub;a_[sm]=v;w_[sm]=1;ids=np.zeros((S,S),np.int16)
        g=gaussian_filter(a_,2.2);h=gaussian_filter(w_,2.2);return (g/np.maximum(h,1e-4))[M]
    aou=up(ao);a2u=up(ao2)
    np.savez(f'bk_{k}.npz',M=M,p=p.astype(np.float32),n=n.astype(np.float32),c=c,r=r,ao=aou.astype(np.float32),ao2=a2u.astype(np.float32),ed=d1.astype(np.float32),cv=d2.astype(np.float32),size=m['size'])
    # geometry in the model's own coordinates
    ro=f[vm];np.savez(f'geo_{k}.npz',P=m['raw'][ro],N=m['rawN'][ro],uv=uv,F=F,cls=c2,rank=r2,PN=V2)
    print(k,'tris',len(m['I']),'->',len(F),'verts',len(V2),'charts',at.chart_count,'cover',round(M.mean(),3),'util',util,'atlas',W,H,nat,round(time.time()-t0,1),'s',flush=True)
if __name__=='__main__':
    for k in sys.argv[1:]: go(k)
