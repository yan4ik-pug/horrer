"""things of a map that go through one another or through walls: python3 clash.py map0 [walls]"""
import sys,importlib,time,numpy as np
from mk1 import model
from fac import solid_at
def pts(m,n=160):
    """places on the surface of a model"""
    F=m.F;V=m.V;a=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)+1e-9;r=np.random.default_rng(1);i=r.choice(len(F),n,p=a/a.sum());u=r.random((n,2));k=u.sum(1)>1;u[k]=1-u[k];return V[F[i,0]]+(V[F[i,1]]-V[F[i,0]])*u[:,:1]+(V[F[i,2]]-V[F[i,0]])*u[:,1:]
SOFT_={'cname','stan','crail','track','fender','kerb','Ltube','Lhall','Lwall','lampw','cleaf'}
SOFT={'bush','agave','tuft','palm','palmS','uniq','hills','laundry','intr','vault','Lhang','potL','planter','viga'}
def run(name,wall=1):
    m,M=model(name);I=[];SOFT.update(getattr(m,'SOFT',()))
    for k,m_ in M.lib.items():
        m_.fin()
        if not np.isfinite(m_.V).all() or not len(m_.F): print('BAD',k,len(m_.F),int((~np.isfinite(m_.V)).sum()));m_.V=np.nan_to_num(m_.V)
        m_._p=pts(m_) if len(m_.F) else np.zeros((1,3));m_._b=(m_.V.min(0),m_.V.max(0)) if len(m_.V) else (np.zeros(3),np.zeros(3))
    for i,q in enumerate(M.inst):
        n=q['k'][0]
        if n in SOFT or n in SOFT_ or q['lm']: continue
        L=M.lib[q['k']];A=q['M'];P=L._p@A[:,:3].T+A[:,3]
        if M.near_xz(P[:,0].mean(),P[:,2].mean())>9: continue
        I.append((i,q,P,P.min(0),P.max(0),L))
    lo=np.array([a[3] for a in I]);hi=np.array([a[4] for a in I]);R=[]
    for a in range(len(I)):
        k=np.where((lo<hi[a]-.02).all(1)&(hi>lo[a]+.02).all(1))[0]
        for b in k:
            if b==a: continue
            q=I[b][1];Mi=np.linalg.inv(np.vstack([q['M'],[0,0,0,1]]));x=I[a][2]@Mi[:3,:3].T+Mi[:3,3];l,h=I[b][5]._b;s=.025;w=((x>l+s)&(x<h-s)).all(1).mean()
            if w>.02: R.append((round(float(w),2),I[a][1]['k'],I[b][1]['k'],np.round(I[a][2].mean(0),1).tolist(),np.round(I[b][2].mean(0),1).tolist()))
    S={}
    for w,a,b,c,d in R:
        k=tuple(sorted([(str(a),tuple(c)),(str(b),tuple(d))]))
        if k not in S or S[k]<w: S[k]=w
    print('pairs',len(S))
    for k,w in sorted(S.items(),key=lambda x:-x[1]): print(w,k[0][0][:44],k[0][1],'|',k[1][0][:44],k[1][1])
    # props that go into walls
    if wall:
        out=[]
        for i,q,P,l,h,L in I:
            if q['lm'] or q['tag']=='w': continue
            w=np.mean([solid_at(M,p+[0,.06,0]) for p in P])
            if w>.06: out.append((round(float(w),2),str(q['k'])[:44],np.round(P.mean(0),1).tolist()))
        print('in walls',len(out))
        for o in sorted(out,reverse=True)[:60]: print(*o)
    return M
if __name__=='__main__': run(sys.argv[1])
