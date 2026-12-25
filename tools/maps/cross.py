"""things inside one model that cut through each other at a flat angle (hoops through a cloth and so on): python3 cross.py map5 [top]"""
import sys,pickle,numpy as np
from numba import njit
from geo import *
THIN=len(sys.argv)>3
@njit
def seg(A,B,C,D,E,F_):
    """length and middle of the line where two triangles meet"""
    n1=np.cross(B-A,C-A);n2=np.cross(E-D,F_-D);l1=np.sqrt((n1**2).sum());l2=np.sqrt((n2**2).sum())
    if l1<1e-9 or l2<1e-9: return 0.,0.,A
    n1/=l1;n2/=l2;c=abs((n1*n2).sum())
    if c>.9998 or (c<.90 and not THIN): return 0.,c,A
    T=(A,B,C);U=(D,E,F_);d=np.zeros(3);e=np.zeros(3)
    for i in range(3): d[i]=((U[i]-A)*n1).sum();e[i]=((T[i]-D)*n2).sum()
    if d.min()>-4e-4 or d.max()<4e-4 or e.min()>-4e-4 or e.max()<4e-4: return 0.,c,A
    if THIN and min(min(d.max(),-d.min()),min(e.max(),-e.min()))>.022: return 0.,c,A
    dr=np.cross(n1,n2);dr/=np.sqrt((dr**2).sum())+1e-12;P=np.zeros((4,3));n=0
    for i in range(3):
        j=(i+1)%3
        if d[i]*d[j]<0 and n<2: P[n]=U[i]+(U[j]-U[i])*(d[i]/(d[i]-d[j]));n+=1
    m=n
    for i in range(3):
        j=(i+1)%3
        if e[i]*e[j]<0 and m<4: P[m]=T[i]+(T[j]-T[i])*(e[i]/(e[i]-e[j]));m+=1
    if n<2 or m<4: return 0.,c,A
    a,b=(P[0]*dr).sum(),(P[1]*dr).sum();p,q=(P[2]*dr).sum(),(P[3]*dr).sum();lo=max(min(a,b),min(p,q));hi=min(max(a,b),max(p,q))
    if hi<=lo: return 0.,c,A
    return hi-lo,c,P[0]+dr*((lo+hi)/2-a)
@njit
def run(V,F,L,T,out):
    n=len(F);lo=np.zeros((n,3));hi=np.zeros((n,3))
    for i in range(n):
        for k in range(3):
            lo[i,k]=min(V[F[i,0],k],V[F[i,1],k],V[F[i,2],k]);hi[i,k]=max(V[F[i,0],k],V[F[i,1],k],V[F[i,2],k])
    o=np.argsort(lo[:,0]);m=0;tot=0.
    for a in range(n):
        i=o[a]
        for b in range(a+1,n):
            j=o[b]
            if lo[j,0]>hi[i,0]: break
            if lo[j,1]>hi[i,1] or lo[i,1]>hi[j,1] or lo[j,2]>hi[i,2] or lo[i,2]>hi[j,2]: continue
            s=np.abs(T[F[i,0]]-T[F[j,0]]).sum()
            if L[F[i,0]]==L[F[j,0]] and s<.18: continue
            l,c,p=seg(V[F[i,0]],V[F[i,1]],V[F[i,2]],V[F[j,0]],V[F[j,1]],V[F[j,2]])
            if l>.004:
                tot+=l
                if m<len(out): out[m,0]=l;out[m,1]=p[0];out[m,2]=p[1];out[m,3]=p[2];out[m,4]=L[F[i,0]];out[m,5]=L[F[j,0]];m+=1
    return tot,m
if __name__=='__main__':
    name=sys.argv[1];top=int(sys.argv[2]) if len(sys.argv)>2 else 25;M=pickle.load(open(f'{name}_2.pk','rb'))[0];cnt={}
    for q in M.inst: cnt.setdefault(q['k'],[]).append(q['M'][:,3])
    import json;lay=json.load(open(f'/home/user/horrer/m/{name[3:]}.json'))['h']['lay'];R=[]
    for k,g in M.lib.items():
        if k not in cnt or len(g.F)>9000: continue
        f=g.F[g.K[g.F[:,0]]<=1.5]
        if not len(f): continue
        out=np.zeros((4000,6));t,m=run(g.V.astype(float),f,g.L.astype(np.int64),g.T.astype(float),out)
        if t>.25:
            q=out[:m];w=int(np.argmax(q[:,0]));p={}
            for z in q: a=tuple(sorted((int(z[4]),int(z[5]))));p[a]=p.get(a,0)+z[0]
            R.append((t,k,len(cnt[k]),cnt[k][0].round(1),q[w,1:4].round(2),sorted(((round(v,1),lay[a],lay[b]) for (a,b),v in p.items()),reverse=True)[:3]))
    R.sort(key=lambda x:-x[0]*min(x[2],4)**.5)
    for t,k,n,a,p,z in R[:top]: print(f'{t:7.2f} m  x{n:<3d}',str(k)[:70],a.tolist(),'at',p.tolist(),z)
    print(name,'models',len(R))
