import sys,time,numpy as np,fitbox as f
i=int(sys.argv[1]);W=f.World(f'/home/user/horrer/m/{i}.json');bx=W.D('bx').astype(float);Bb=f.boxes(W.h,W.D)[0][:len(bx),:8].copy();ks=np.where((bx[:,8].astype(int)&2)>0)[0];R,ar=f.loose(W,bx,Bb,ks);f._G.update(W=W,bx=bx)
L=[k for k in ks if R[k]>=.1 and not(abs(bx[k][4])<1e-6 and max(bx[k][2:4])>1.6)];print(len(L));r=np.random.default_rng(2);t=time.time();C=[]
for k in r.choice(L,60,replace=False):
    _,b=f._fit(k);C.append((len(b),np.round(2*bx[k][2:4],2).tolist(),round(bx[k][6]-bx[k][5],2),round(R[k],2),int(bx[k][7]),np.round(bx[k][[0,5,1]],1).tolist()))
print('ms each',(time.time()-t)/60*1000);C.sort()
for c in C: print(c)
