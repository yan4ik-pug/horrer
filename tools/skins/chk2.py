"""open edges of every part (a closed body has none): python3 chk2.py plz gdk …"""
import sys,numpy as np,importlib,models
from shapely.validation import explain_validity
import gk
from multiprocessing import Pool
def one(k):
    log=[];o=gk.cap
    def cap(m,o_,hs,z,s,ax,f):
        P=gk.Polygon(gk.dedup(o_),[gk.dedup(h) for h in hs])
        if not P.is_valid: log.append((max(m.C),m.C[max(m.C)],ax,round(z,4),explain_validity(P)[:70],P.bounds))
        return o(m,o_,hs,z,s,ax,f)
    gk.cap=cap;q=models.NEW[k];M=importlib.import_module(q[0]);m=getattr(M,q[1])();V,F,G=m.get();F=np.asarray(F);R=[]
    for g in np.unique(G):
        f=F[G==g];u,inv=np.unique(np.round(V[f.reshape(-1)]/2e-7),axis=0,return_inverse=True);f=inv.reshape(-1,3);f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);w,c=np.unique(e,axis=0,return_counts=True);b=w[c==1]
        if len(b): p=u*2e-7;R.append((int(g),m.C[g],len(b),round(float(np.linalg.norm(p[b[:,0]]-p[b[:,1]],axis=1).sum()*1000),1),(p[np.unique(b)].min(0).round(4).tolist(),p[np.unique(b)].max(0).round(4).tolist())))
    return k,log,R
if __name__=='__main__':
    with Pool(4) as p:
        for k,l,R in p.imap(one,sys.argv[1:]):
            print('==',k,'invalid caps',len(l));[print('   ',*q) for q in l[:8]];print('   open:',len(R));[print('     ',*r) for r in sorted(R,key=lambda r:-r[3])[:9]]
