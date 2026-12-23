"""Packing of ready charts by their outline, many orders tried, the largest scale wins."""
import numpy as np,cv2,math,sys
f32=np.float32
def packbest(UV3,ch,w,R=1024,pad=3,tries=40,D=4,seed=0,log=True):
    n=ch.max()+1;C=[];rg=np.random.default_rng(seed)
    for c in range(n):
        f=np.flatnonzero(ch==c);u=UV3[f].reshape(-1,2)*w[c];h=cv2.convexHull(u.astype(f32)*1000)[:,0];r=cv2.minAreaRect(h);an=np.radians(r[2]);m=np.array([[np.cos(an),np.sin(an)],[-np.sin(an),np.cos(an)]]);q=u@m.T;q-=q.min(0);C.append((f,q.reshape(-1,3,2)))
    area=np.array([np.abs((q[:,1,0]-q[:,0,0])*(q[:,2,1]-q[:,0,1])-(q[:,1,1]-q[:,0,1])*(q[:,2,0]-q[:,0,0])).sum()/2 for f,q in C]);size=np.array([np.sqrt(q.reshape(-1,2).max(0).prod())+q.max() for f,q in C])
    H=R//D
    def mask(q,t,k):
        p=q*t
        for _ in range(k): p=np.stack([p[...,1],-p[...,0]],-1)
        p=p-p.reshape(-1,2).min(0);wh=p.reshape(-1,2).max(0);W_,H_=int(math.ceil((wh[0]+2*pad)/D)),int(math.ceil((wh[1]+2*pad)/D));s=8
        ms=np.zeros((H_*D,W_*D),np.uint8);
        for a in np.round((p+pad)*s).astype(np.int32): cv2.fillConvexPoly(ms,a,1,lineType=cv2.LINE_8,shift=3)
        ms=cv2.dilate(ms,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*pad+1,)*2));return ms.reshape(H_,D,W_,D).max((1,3)),p
    def go(o,t,M):
        occ=np.zeros((H,H),np.uint8);out=[None]*n
        for c in o:
            best=None
            for k in range(4):
                if (c,k) not in M: M[c,k]=mask(C[c][1],t,k)
                ms,p=M[c,k]
                if ms.shape[0]>H or ms.shape[1]>H: continue
                r=cv2.matchTemplate(occ.astype(f32),ms.astype(f32),cv2.TM_CCORR);y,x=np.nonzero(r<.5)
                if not len(y): continue
                sc=np.maximum(x+ms.shape[1],y+ms.shape[0])*30+x+y;i=sc.argmin()
                if best is None or sc[i]<best[0]: best=(sc[i],x[i],y[i],ms,p)
            if best is None: return None
            _,x,y,ms,p=best;occ[y:y+ms.shape[0],x:x+ms.shape[1]]|=ms;out[c]=p+pad+np.array([x,y])*D
        return out
    o0=list(np.argsort(-size));t=math.sqrt(.60/area.sum())*R;M={};r=None
    while r is None: r=go(o0,t,M);t0=t;t*=.97;M={}
    bt,bo,br=t0,o0,r;k=0
    for it in range(tries):
        t=bt*1.012
        if it==0 or grew: M={}
        q=size*np.exp(rg.normal(0,.10+.25*(it%4==3),n));o=list(np.argsort(-q));r=go(o,t,M);grew=False
        if r is not None:
            grew=True;bt,bo,br=t,o,r
            while True:
                M={};r=go(o,bt*1.012,M)
                if r is None: break
                bt*=1.012;br=r
    if log: print('texels per metre %.0f'%bt,'filled %.2f'%(area.sum()*bt*bt/R/R))
    UV=np.zeros_like(UV3,dtype=f32)
    for (f,_),p in zip(C,br): UV[f]=p/R
    return UV
