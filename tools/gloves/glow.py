"""High glove -> light glove: fewer triangles, bone shares, charts and one common picture for both hands."""
import numpy as np,sys,time
sys.path.insert(0,'../ag')
import low as LW,cloth
from sdf import vnorm,f32
from rig import *;import rig,gshape as G
from scipy.spatial import cKDTree
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def weights(P):
    """shares of the bones for points of the open glove"""
    e=G.ev(P,full=True);F=e['F'];n=len(P);W=np.zeros((n,NB));x,y,z=P.T;fd=np.stack([F[i]['d'] for i in range(5)],1)
    # fingers: who is near; the web is shared by its two neighbours
    f4=fd[:,:4];m=f4.min(1,keepdims=True);q=np.exp(-(f4-m)/.0021);o=np.sort(q,1)[:,-2:-1];q=np.where(q<o,0,q);q/=q.sum(1,keepdims=True)
    T=np.zeros((n,NB))
    for i in range(5):
        s,ly=F[i]['s'],F[i]['y']
        if i<4: hd=.010;s=s-(.0085*ss(-.004,.008,ly)-.0010)*np.exp(-np.maximum(s-.010,0)/.012) # the back of the knuckle follows later
        K=KN[i];s=np.clip(s,K[0],K[-1]);k=np.clip(np.searchsorted(K,s)-1,0,len(K)-2);t=(s-K[k])/(K[k+1]-K[k]);w=np.zeros((n,NB));r=np.arange(n);w[r,OFS[i]+k]=1-t;w[r,OFS[i]+k+1]=t
        if i<4: T+=w*q[:,i:i+1]
        else: th=w
    # the thumb against the rest of the hand
    s=F[4]['s'];d4=fd[:,4];lat=np.maximum(d4,0);along=np.clip(s,0,None);a=ss(.000,.040,s+ .25*np.clip(x-.030,-.02,.02))*ss(.019,.004,lat);a=np.where(s>.046,np.maximum(a,ss(.006,.002,lat)),a);oth=np.minimum(f4.min(1),9.);a=np.where(s>.040,a*ss(-.004,.004,oth-lat+.004),a)
    A=a[:,None];W=T*(1-A)+th*A
    # the wrist
    k=np.clip(np.searchsorted(-WZ,-z)-1,0,len(WZ)-2);t=np.clip((z-WZ[k])/(WZ[k+1]-WZ[k]),0,1);w=np.zeros((n,NB));r=np.arange(n);w[r,OFS[5]+k]=1-t;w[r,OFS[5]+k+1]=t;b=z<WZ[0];W[b]=w[b];W[~b,0]+=0
    return W
def smoothw(P,F,W,it=6):
    """a few steps of smoothing over the edges"""
    n=len(P);E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=np.unique(np.sort(E,1),axis=0)
    from scipy.sparse import coo_matrix
    l=1/np.maximum(np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1),1e-4);A=coo_matrix((np.r_[l,l],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr();d=np.asarray(A.sum(1)).ravel()
    for _ in range(it): W=.5*W+.5*(A@W)/d[:,None]
    return W
def top4(W):
    I=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,I,1);w[w<.004]=0;w/=w.sum(1)[:,None];b=np.round(w*255).astype(int);b[:,0]+=255-b.sum(1);I[b==0]=0;return I.astype(np.uint8),b.astype(np.uint8)
import fast_simplification as fs
def stretch(P,k=1):
    """more room along the fingers near the joints, so that more edges stay there"""
    return P
def light(n=4200):
    z=np.load('hi.npz');V,F=z['V'],z['F'];P,G_=fs.simplify(V.astype(f32),F.astype(np.uint32),target_count=n,agg=2);G_=G_.astype(np.int64);fn,a=LW.fnorm(P,G_);G_=G_[a>1e-10];u,j=np.unique(G_,return_inverse=True);return P[u],j.reshape(-1,3)
FIST=[(2,70,95,55),(0,72,98,58),(-2,74,98,58),(-5,76,95,55),(18,-30,-75,0,32,38),(0,0,0)]
GRIP=[(3,20,38,20),(0,52,62,35),(-2,55,64,35),(-5,58,62,35),(22,-28,-70,0,18,25),(-12,-6,0)]
SHOWP=[(4,16,22,14),(0,18,26,16),(-4,21,30,18),(-9,25,34,20),(37,-9,-50,0,12,14),(0,0,0)]
if __name__=='__main__':
    t=time.time();P,F=light(int(sys.argv[1]) if len(sys.argv)>1 else 4200);W=smoothw(P,F,weights(P),3);I,b=top4(W);print(len(P),len(F),time.time()-t);np.savez('lt.npz',P=P,F=F,I=I,W=b)
    from rv import show
    from PIL import Image
    R=np.array([[-1,0,0],[0,0,1],[0,1,0]],f32);A=[]
    for nm,ps in (('open',OPEN+[] if len(OPEN)==6 else OPEN),('fist',FIST),('grip',GRIP),('show',SHOWP)):
        X=pose_pts(P,I,b/255.,ps).astype(f32);a=(X@R.T)*np.array([1,1,-1],f32);show([(a,F[:,::-1],(.50,.50,.52))],'q.jpg',views=(0,60,120,180,240,300),px=330,ao=12,pitch=18);A.append(Image.open('q.jpg').copy())
    w=max(a.width for a in A);im=Image.new('RGB',(w,sum(a.height for a in A)));y=0
    for a in A: im.paste(a,(0,y));y+=a.height
    im.save('s1.jpg',quality=88);print(im.size,time.time()-t)
