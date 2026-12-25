"""where the longest lines of sight pass: python3 longs.py map4 [metres] ; best places for something tall"""
import sys,pickle,importlib,numpy as np
from rt import RT
name=sys.argv[1];lim=float(sys.argv[2]) if len(sys.argv)>2 else 75;M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));K=D['K'];F=D['F'][K[D['F'][:,0]]<1.5];R=RT(D['V'],F);H,ok=N['H'],N['ok'];C=np.argwhere(ok);P=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]],N['z0']+(C[:,1]+.5)*N['st']],1).astype(np.float32) if C.shape[1]==3 else None
r=np.random.default_rng(1);A=[];B=[]
for _ in range(10):
    n=1500000;a=P[r.integers(len(P),size=n)]+np.array([0,1.6,0],np.float32);b=P[r.integers(len(P),size=n)]+np.array([0,1.3,0],np.float32);d=b-a;l=np.linalg.norm(d,axis=1);q=l>lim;a,b,d,l=a[q],b[q],d[q],l[q];s=~R.occ(a,(d/l[:,None]).astype(np.float32),(l-.05).astype(np.float32));A.append(a[s]);B.append(b[s])
A=np.concatenate(A);B=np.concatenate(B);L=np.linalg.norm(B-A,axis=1);print('lines over',lim,':',len(A),'most',L.max().round(1));alive=np.ones(len(A),bool)
def cells(k):
    a,b=A[k],B[k];l=np.linalg.norm(b-a);t=np.arange(0,l,.25)/l;p=a+(b-a)*t[:,None];return p
P_=[cells(k) for k in range(min(len(A),6000))];n=len(P_);alive=np.ones(n,bool)
for it in range(8):
    G={}
    for k in range(n):
        if not alive[k]: continue
        p=P_[k];q=(p[:,1]<9);c=set(map(tuple,np.floor(p[q][:,[0,2]]/1.).astype(int)))
        for x in c: G.setdefault(x,[]).append(k)
    if not G: break
    # a tall thing 1x1 m
    best=sorted(G.items(),key=lambda x:-len(x[1]))[:400];x,ks=best[0];e=[k for k in ks];l=max(np.linalg.norm(B[k]-A[k]) for k in e);k=e[int(np.argmax([np.linalg.norm(B[k]-A[k]) for k in e]))];y=np.mean([P_[k][np.argmin(np.abs(P_[k][:,0]-x[0]-.5)+np.abs(P_[k][:,2]-x[1]-.5)),1] for k in e])
    print('left',int(alive.sum()),'| cell',x,'covers',len(ks),'height %.1f'%y,'longest %.0f'%l,A[k].round(0).tolist(),B[k].round(0).tolist(),'| others',[(tuple(int(i) for i in z),len(w)) for z,w in best[1:9]])
    alive[ks]=False
