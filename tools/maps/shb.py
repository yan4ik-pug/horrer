"""python3 shb.py "[('heli()',{'yaw':40}),…]" cols size : pictures of models of the winter base"""
import sys,themeb
themeb.use()
import pre
from kitb import *
from kitw import *
def one(L):
    g=G()
    for q in L:
        q.fin();o=g.n;g.join(q);g._s=getattr(g,'_s',[])+[getattr(q,'Sn',np.zeros(len(q.V)))]
    g.fin();g.Sn=np.concatenate(g._s);return g
I=[(eval(a) if isinstance(a,str) else a[0],{}) if isinstance(a,str) else (eval(a[0]),a[1]) for a in eval(sys.argv[1])]
for m,o in I:
    m.fin();print(len(m.F),end=' ')
    if hasattr(m,'Sn'): k=m.Sn[m.F].mean(1)>.5;m.L=m.L.copy();u=m.F[k];V=u.ravel();n=len(m.V);m.F=m.F.copy();m.F[k]=n+np.arange(k.sum()*3).reshape(-1,3);[setattr(m,q,np.concatenate([getattr(m,q),getattr(m,q)[V]])) for q in 'VNUBTMKCQ'];m.L=np.concatenate([m.L,np.full(len(V),LI['snow'])]);m.T[n:]=1.;m.U[n:]=m.V[n:][:,[0,2]]
pre.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[2]),size=int(sys.argv[3]),ao=5)
