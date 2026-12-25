"""surfaces in one plane in a FINISHED map file (as the phone gets it): python3 zfj.py file.json [n eyes]"""
import sys,json,zlib,base64,time,numpy as np
from lod import dec,_idx
from rt import RT
def world(f):
    o=json.load(open(f));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);D=lambda k:dec(h,B,k)
    P=D('aP').astype(float)/128;I=D('aI').astype(np.int32);X=np.zeros_like(I);_idx(I,0,len(I),X);M=D('aM');T=D('aT')[:,:3]/196.
    V=[P];F=[X];L=[M[:,0].astype(int)];K=[M[:,2].astype(int)];C=[T];O=[np.zeros(len(X),int)]
    lib=D('lib');v0=np.concatenate([[0],np.cumsum(lib[:,0])]);t0=np.concatenate([[0],np.cumsum(lib[:,1]+lib[:,2])]);lP=D('lP').astype(float);lI=D('lI').astype(np.int32);Y=np.zeros_like(lI)
    for m in range(len(lib)): _idx(lI,t0[m],t0[m+1]-t0[m],Y)
    lM=D('lM').astype(int);lT=D('lT')[:,:3]/196.;A=D('iA').astype(float);iB=D('iB').astype(int);n=len(P)
    for i in range(len(A)):
        k=iB[i,0];a,b=v0[k],v0[k+1];m=A[i].reshape(3,4);R=m[:,:3];v=lP[a:b]/lib[k,3]@R.T+m[:,3];f_=Y[t0[k]:t0[k+1]]
        if np.linalg.det(R)<0: f_=f_[:,::-1]
        V.append(v);F.append(f_+n);L.append(lM[a:b,0]);K.append(lM[a:b,2]);C.append(lT[a:b]);O.append(np.full(len(f_),k+1));n+=b-a
    return h,D,np.concatenate(V),np.concatenate(F),np.concatenate(L),np.concatenate(K),np.concatenate(C),np.concatenate(O)
def run(f,m=900,n=1500,names=None):
    t=time.time();h,D,V,F,L,K,C,O=world(f);k=(K[F[:,0]]&128)==0;F=F[k];O=O[k];g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(g,axis=1);k=a>1e-9;F=F[k];O=O[k];g=g[k]/a[k][:,None];rt=RT(V,F);E=D('wp')[:,:3].astype(float);r=np.random.default_rng(3);E=E[r.choice(len(E),min(m,len(E)),False)]+[0,1.6,0];lay=L[F[:,0]];T=C[F].mean(1);R={};tot=0;lk=h['lay']
    for e in E:
        d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=np.tile(e,(n,1));p,t_,_,_=rt.hit(o.astype(np.float32),d.astype(np.float32));q=np.where((p>=0)&(t_<40))[0];q=q[(g[p[q]]*d[q]).sum(1)<-.05];p1=p[q];X=o[q]+d[q]*t_[q][:,None];tot+=len(q)
        p2,t2,_,_=rt.hit((X-g[p1]*.02).astype(np.float32),g[p1].astype(np.float32));B=np.where(p2>=0,p2,0);u=(p2>=0)&(t2<.0202)&((g[p1]*g[B]).sum(1)>.999)&(p2!=p1);gap=((V[F[p1,0]]-X)*g[p1]).sum(1)-((V[F[B,0]]-X)*g[p1]).sum(1);u&=np.abs(gap)<t_[q]**2/2.0e6*4+2e-4
        for i in np.where(u)[0]:
            x,y=p1[i],B[i]
            if lay[x]==lay[y] and np.abs(T[x]-T[y]).max()<.03: continue
            key=tuple(sorted(((int(O[x]),lk[lay[x]]),(int(O[y]),lk[lay[y]]))));z=R.setdefault(key,[0,0.,X[i],e]);z[0]+=1;z[1]+=1/(t_[q[i]]+1)
    print(f,'rays',tot,'flicker',sum(z[0] for z in R.values()),'weight',round(sum(z[1] for z in R.values()),1),'time',round(time.time()-t,1))
    for key,z in sorted(R.items(),key=lambda x:-x[1][1])[:10]: print(z[0],round(z[1],1),key,np.round(z[2],2).tolist(),'from',np.round(z[3],1).tolist())
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 900)
