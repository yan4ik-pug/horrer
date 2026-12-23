import sys,importlib,time
from tn import *
from PIL import Image
from multiprocessing import Pool
def lit(rgb,h,k=3.2,sd=(-.55,.6,.58)):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k*.5*N/256;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k*.5*N/256;n=np.stack([-gx,gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=2)[...,None];l=np.clip(n@(np.array(sd)/np.linalg.norm(sd)),0,1);c=np.clip(rgb,0,1)**2.0*(l[...,None]*np.array([1.75,1.62,1.4])+np.array([.24,.28,.36]));return np.sqrt(np.clip(c/(1+.25*c),0,1))
def one(a):
    mod,f=a;t=time.time();m=importlib.import_module(mod);rgb,h=getattr(m,f)();h=(h-np.percentile(h,.3))/(np.percentile(h,99.7)-np.percentile(h,.3)+1e-9);h=np.clip(h,0,1);L=lit(rgb,h)
    A=np.tile(L,(2,2,1));A=np.asarray(Image.fromarray((A*255).astype(np.uint8)).resize((420,420),Image.LANCZOS));B=(L[:420,:420]*255).astype(np.uint8);return f,np.concatenate([A,B],0),round(time.time()-t,1)
if __name__=='__main__':
    mod=sys.argv[1];F=sys.argv[2].split(',')
    with Pool(4) as p: R=p.map(one,[(mod,f) for f in F],chunksize=1)
    n=len(R);W=np.zeros((840,420*n,3),np.uint8)
    for i,(f,a,t) in enumerate(R): W[:,i*420:i*420+420]=a;print(f,t,end='; ')
    im=Image.fromarray(W);im=im.resize((int(im.width*.72),int(im.height*.72)),Image.LANCZOS) if n>4 else im;im.save('../qk/_x.jpg',quality=90)
