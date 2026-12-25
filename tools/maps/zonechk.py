"""is every building of a map really there? share of the outer wall of every zone that is solid: python3 zonechk.py mapN"""
import sys,importlib,numpy as np
name=sys.argv[1];m=importlib.import_module(name);M=m.layout();hasattr(M,'sol') or M.build()
X,Y,Z=M.X,M.Y,M.Z;xc=(X[1:]+X[:-1])/2;yc=(Y[1:]+Y[:-1])/2;zc=(Z[1:]+Z[:-1])/2;S=M.sol
L=getattr(M,'zones',None) or M.z;print(name,'zones',len(L));n=0
def at(x,y,z): return S[np.clip(np.searchsorted(X,x)-1,0,len(X)-2),np.clip(np.searchsorted(Y,y)-1,0,len(Y)-2),np.clip(np.searchsorted(Z,z)-1,0,len(Z)-2)]
for q in L:
    b=q['b'] if isinstance(q,dict) else q[:4];H=q['H'] if isinstance(q,dict) and 'H' in q else (q['y1'] if isinstance(q,dict) else q[4])
    if H<1.5 or b[2]-b[0]>150: continue
    t=np.linspace(.03,.97,60);w=.1;P=[]
    for y in np.linspace(.4,H-.35,8):
        P+=[(b[0]+(b[2]-b[0])*u,y,b[1]+w) for u in t]+[(b[0]+(b[2]-b[0])*u,y,b[3]-w) for u in t]+[(b[0]+w,y,b[1]+(b[3]-b[1])*u) for u in t]+[(b[2]-w,y,b[1]+(b[3]-b[1])*u) for u in t]
    P=np.array(P);s=at(P[:,0],P[:,1],P[:,2]).reshape(8,4,60).mean((0,2))
    if s.min()<.6: print(' zone',np.round(b,1).tolist(),'H',round(float(H),1),'solid n s w e',np.round(s,2).tolist());n+=1
print('weak',n)
