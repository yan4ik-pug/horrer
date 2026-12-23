"""quick look at meshes: rays, one lamp, sky light and occlusion. show([(V,F,col or per-vertex col[,N])],path,views)"""
import numpy as np
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
from PIL import Image
def scene(P,F): s=rtcs.EmbreeScene();TriangleMesh(s,P[F].astype(np.float32));return s
def hemi(n): i=np.arange(n)+.5;ph=i*np.pi*(1+5**.5);z=np.sqrt(1-i/n);r=np.sqrt(i/n);return np.stack([r*np.cos(ph),r*np.sin(ph),z],1)
def frame(N): s=np.where(N[:,2]>=0,1.,-1.);a=-1/(s+N[:,2]);b=N[:,0]*N[:,1]*a;return np.stack([1+s*N[:,0]**2*a,s*b,-s*N[:,0]],1),np.stack([b,s+N[:,1]**2*a,-N[:,1]],1)
def show(M,path,views=(0,90,180),box=None,px=420,ao=24,pitch=0,bg=(52,54,58)):
    P=[];F=[];C=[];N=[];n=0
    for m in M:
        v,f,c=m[:3];P.append(v);F.append(f+n);n+=len(v);c=np.asarray(c,float);C.append(np.tile(c,(len(v),1)) if c.ndim==1 else c)
        if len(m)>3 and m[3] is not None: N.append(m[3])
        else:
            fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);o=np.zeros((len(v),3))
            for i in range(3): np.add.at(o,f[:,i],fn)
            N.append(o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-12))
    P=np.concatenate(P);F=np.concatenate(F);C=np.concatenate(C);N=np.concatenate(N);lo,hi=(P.min(0),P.max(0)) if box is None else map(np.array,box);c=(lo+hi)/2;h=(hi[1]-lo[1])*1.04;wd=max(hi[0]-lo[0],hi[2]-lo[2])*1.04;sc=scene(P,F);out=[];rng=np.random.default_rng(0);H=int(px*h/wd) if h/wd<3 else px*3;W=px
    for a in views:
        r=np.radians(a);fw=np.array([np.sin(r),0,np.cos(r)]);rt=np.array([-np.cos(r),0,np.sin(r)])*1.;up=np.array([0,1.,0])
        if pitch: q=np.radians(pitch);up2=up*np.cos(q)+fw*np.sin(q);fw=fw*np.cos(q)-up*np.sin(q);up=up2
        X,Y=np.meshgrid((np.arange(W)+.5)/W-.5,.5-(np.arange(H)+.5)/H);O=c+X.reshape(-1,1)*wd*rt+Y.reshape(-1,1)*h*up-fw*4;D=np.tile(fw,(len(O),1));res=sc.run(O.astype(np.float32),D.astype(np.float32),output=True)
        t=res['primID'];hit=t>=0;t=t[hit];u,v=res['u'][hit][:,None],res['v'][hit][:,None];w=1-u-v;f=F[t];p=P[f[:,0]]*w+P[f[:,1]]*u+P[f[:,2]]*v;nn=N[f[:,0]]*w+N[f[:,1]]*u+N[f[:,2]]*v;nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);cc=C[f[:,0]]*w+C[f[:,1]]*u+C[f[:,2]]*v
        bk=(nn*fw).sum(1)>0;nn[bk]*=-1;fn=np.cross(P[f[:,1]]-P[f[:,0]],P[f[:,2]]-P[f[:,0]]);fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12);fn*=np.sign(-(fn*fw).sum(1))[:,None];fn[(fn==0).all(1)]=-fw
        T,B=frame(fn);oc=np.zeros(len(p));rr=rng.random(len(p))*6.283;cs,sn=np.cos(rr),np.sin(rr);o=(p+fn*8e-4).astype(np.float32)
        for d in hemi(ao): x=d[0]*cs-d[1]*sn;y=d[0]*sn+d[1]*cs;ww=(T*x[:,None]+B*y[:,None]+fn*d[2]);g=sc.run(o,ww.astype(np.float32),np.full(len(p),.5,np.float32),query='OCCLUDED');oc+=(g==-1)
        oc/=ao;L=-fw*.75-rt*.55+up*.75;L/=np.linalg.norm(L);sh=sc.run(o,np.tile(L,(len(p),1)).astype(np.float32),np.full(len(p),4.,np.float32),query='OCCLUDED')==-1
        e=np.clip((nn*L).sum(1),0,None)*sh*1.5+oc*(.55+.35*nn[:,1])+.06;k=cc**2.2*e[:,None];k=np.sqrt(k/(k+.45)*1.35);im=np.tile(np.array(bg)/255.,(W*H,1));im[hit]=np.clip(k,0,1);out.append(im.reshape(H,W,3))
    im=np.concatenate(out,1);Image.fromarray((im*255).astype(np.uint8)).save(path,quality=90);return im.shape
