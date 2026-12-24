"""lays small pictures on one sheet 1024 x 1024 and saves it"""
import json,numpy as np
from PIL import Image
def _fit(S,O,n):
    """places by the lowest free line; None if something has no room"""
    C={};sky=[(0,0,n)]
    for k in O:
        h,w=S[k];best=None
        for i in range(len(sky)):
            x=sky[i][0]
            if x+w>n: break
            y=0;j=i;r_=w
            while r_>0: y=max(y,sky[j][1]);r_-=sky[j][2];j+=1
            if y+h<=n and (best is None or (y+h,x)<best): best=(y+h,x)
        if not best: return None
        y,x=best[0]-h,best[1];N_=[]
        for a,b,l in sky:
            if a+l<=x or a>=x+w: N_.append((a,b,l));continue
            if a<x: N_.append((a,b,x-a))
            if a+l>x+w: N_.append((x+w,b,a+l-x-w))
        N_.append((x,y+h,w));N_.sort();sky=[]
        for q in N_:
            if sky and sky[-1][1]==q[1]: sky[-1]=(sky[-1][0],q[1],sky[-1][2]+q[2])
            else: sky.append(q)
        C[k]=(int(x),int(y),int(w),int(h))
    return C
def pack(I,name,cellf,show='../qk/_x.jpg'):
    n=1024;S={k:v[1].shape for k,v in I.items()};r=np.random.default_rng(4);C=None;print('area',round(sum(h*w for h,w in S.values())/n/n,3))
    for t in range(6000):
        if t==0: O=sorted(S,key=lambda k:(-S[k][0],-S[k][1]))
        elif t==1: O=sorted(S,key=lambda k:-S[k][0]*S[k][1])
        elif t==2: O=sorted(S,key=lambda k:-S[k][1])
        else: q={k:(S[k][0]*r.uniform(.6,1.5)+S[k][1]*r.uniform(0,.8)) for k in S};O=sorted(S,key=lambda k:-q[k])
        C=_fit(S,O,n)
        if C: break
    assert C,'no room';rgb=np.full((n,n,3),.5);A_=np.zeros((n,n))
    for k,(x,y,w,h) in C.items(): rgb[y:y+h,x:x+w]=I[k][0];A_[y:y+h,x:x+w]=I[k][1]
    print(name,'try',t,'height',max(c[1]+c[3] for c in C.values()));json.dump(C,open(cellf,'w'));c=(np.clip(rgb,0,1)*255+.5).astype(np.uint8);h=(np.clip(A_,0,1)*255+.5).astype(np.uint8);np.savez_compressed(f'tex/{name}.npz',c=c,h=h);from mktex import sv;sv(name,c,h,88)
    if show: v=rgb*A_[...,None]+np.array([.2,.25,.4])*(1-A_[...,None]);Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save(show,quality=92)
    return C
