import sys,numpy as np,fitbox as f
i=int(sys.argv[1]);W=f.World(f'/home/user/horrer/m/{i}.json');B9,Q,fl,mt,n=f.boxes(W.h,W.D);S=f.tightness(W,B9,None,Q,(fl&2)>0,1600,500);th=(S['v']<S['T']-.5)&(S['v']<30);P=S['o']+S['d']*S['v'][:,None];c=S['wo'];print('map',i,'share',round(100*th.mean(),2),'walls',round(100*(th&(c==-1)).mean(),2),'things',round(100*(th&(c>=0)).mean(),2))
lib=W.D('lib');iB=W.D('iB').astype(int);lP=W.D('lP').astype(float);v0=np.concatenate([[0],np.cumsum(lib[:,0])]).astype(int)
u,k=np.unique(c[th&(c>=0)],return_counts=True);kid=iB[u,0];K={}
for a,b,q in zip(u,k,kid): K.setdefault(int(q),[0,0,None]);K[int(q)][0]+=b;K[int(q)][1]+=1;K[int(q)][2]=np.round(np.median(P[th&(c==a)],0),1).tolist()
for q,(a,b,p) in sorted(K.items(),key=lambda x:-x[1][0])[:26]: e=lP[v0[q]:v0[q+1]]/lib[q,3];print('thing',q,'rays',a,'copies',b,'size',np.round(e.max(0)-e.min(0),2).tolist(),'at',p)
w=th&(c==-1);X=np.floor(P[w]/np.array([3,1.5,3])).astype(int);u,ix,k=np.unique(X,axis=0,return_index=True,return_counts=True)
for a in np.argsort(-k)[:12]: print('wall',k[a],np.round(np.median(P[w][(X==u[a]).all(1)],0),1).tolist(),'from',np.round(S['o'][w][ix[a]],1).tolist())
