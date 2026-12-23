"""whole map as one mesh, kept in a file for pictures"""
import sys,pickle,importlib,time
from fac import *
def whole(M):
    g=G();g.join(M.g)
    for q in M.inst:
        m=M.lib[q['k']];t=q['t']
        if q['pt'] is not None: t=t*np.stack([W,q['pt'][0],q['pt'][1]])[m.S]
        g.join(m,q['M'],t,q['uo'])
    return g.fin()
def save(M,f):
    g=whole(M);np.savez(f,**{k:getattr(g,k) for k in 'VNULBTKF'});return g
def load(f):
    d=np.load(f);g=G()
    for k in 'VNULBTKF': setattr(g,k,d[k])
    g.n=len(g.V);return g
if __name__=='__main__':
    m=importlib.import_module(sys.argv[1]);t=time.time();M=m.layout();M.build();hasattr(m,'pre') and m.pre(M);M.dress(3)
    if hasattr(m,'props'): m.props(M)
    g=save(M,sys.argv[1]+'.npz');pickle.dump(dict(X=M.X,Y=M.Y,Z=M.Z,sol=M.sol),open(sys.argv[1]+'.pk','wb'));print(len(g.F),round(time.time()-t,1))
