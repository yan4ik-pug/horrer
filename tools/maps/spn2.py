import sys,json,math,numpy as np
from concurrent.futures import ProcessPoolExecutor
from zfj import world
from rt import RT
A=np.arange(0,6.2832,.0873)
def ray(R,o,d):
    r=R.hit(o,d);k=np.asarray(r[0]).astype(np.int64);return np.where((k<0)|(k==4294967295),99.,r[1])
def places():
    h,D,V,F,L,K,C,O=world('/home/user/horrer/m/5.json');R=RT(V,F);fl=V[(K&65)==65];X=np.arange(-20,20.1,1.);Z=np.arange(45,61,1.);out=[]
    for z in Z:
        row=''
        for x in X:
            if abs(ray(R,np.array([[x,1.5,z]]),np.array([[0.,-1.,0]]))[0]-1.5)>.08: row+=' #';continue
            o=[];d=[]
            for e in (.45,.9,1.35,1.75): o.append(np.tile([[x,e,z]],(len(A),1)));d.append(np.stack([np.sin(A),0*A,np.cos(A)],1))
            n=ray(R,np.concatenate(o),np.concatenate(d)).min();m=np.abs(fl[:,1]-1.4)<1.6;g=np.hypot(fl[m,0]-x,fl[m,2]-z).min();row+=' F' if g<2.8 else ' .' if n<1.45 else ' O'
        out.append('%5.0f %s'%(z,row))
    return '      '+''.join('%2d'%(abs(int(x))%10) for x in X)+'\n'+'\n'.join(out)
def slit():
    h,D,V,F,L,K,C,O=world('/home/user/horrer/m/0.json');R=RT(V,F);r=np.random.default_rng(1);n=60000;a=np.array([-.75,1.,50.75]);b=np.array([-7.75,1.,-45.75]);o=a+np.stack([r.uniform(-.3,.3,n),r.uniform(0,.75,n),r.uniform(-.3,.3,n)],1);t=b+np.stack([r.uniform(-.3,.3,n),r.uniform(-.8,.75,n),r.uniform(-.3,.3,n)],1);d=t-o;l=np.linalg.norm(d,axis=1);h_=R.hit(o,d/l[:,None]);k=np.asarray(h_[0]).astype(np.int64);T=np.where((k<0)|(k==4294967295),999.,h_[1]);see=T>l-.3;return 'map 0 slit: %d of %d, eyes at height %s'%(see.sum(),n,np.round(o[see][:,1].mean(),2) if see.any() else '')
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: a=ex.submit(places);b=ex.submit(slit);print(a.result());print(b.result())
