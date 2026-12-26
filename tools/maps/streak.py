"""streaked pictures (uv stands still in one direction) that are really seen from places to walk: python3 streak.py file.json [M rays] [least share of 1e-6]"""
import sys,json,zlib,base64,time,numpy as np
from lod import dec
from zfj import world
from rt import RT
from uvdeg import stretch
def worldu(f):
    h,D,V,F,L,K,C,O=world(f);U=[D('aU').astype(float)/512];lib=D('lib');v0=np.concatenate([[0],np.cumsum(lib[:,0])]).astype(int);lU=D('lU').astype(float)/512
    for k in D('iB')[:,0].astype(int): U.append(lU[v0[k]:v0[k+1]])
    return h,D,V,F,L,K,C,O,np.concatenate(U)
def flags(h,V,F,L,K,U,lo=.12,hi=.2):
    lay=h['lay'];sk=[i for i,k in enumerate(lay) if k[:3]=='atl' or k in('plain','water','glz')];s0,s1,A,n=stretch(V,U,F);l=L[F[:,0]];return (~np.isin(l,sk))&((K[F[:,0]]&128)==0)&(A>1e-6)&(s0<lo)&(s1>hi),s0,s1,A,n
def run(f,N=3000000,least=8):
    t=time.time();h,D,V,F,L,K,C,O,U=worldu(f);b,s0,s1,A,n=flags(h,V,F,L,K,U);T=np.where((K[F[:,0]]&128)==0)[0];rt=RT(V,F[T]);x0,z0,st,nx,nz,nl=h['nav'];H=D('nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1);r=np.random.default_rng(7);R={};tot=0;lay=h['lay']
    for _ in range(0,N,1000000):
        m=1000000;e=E[r.integers(len(E),size=m)]+[0,1.6,0];a=r.random(m)*2*np.pi;p=r.normal(0,.28,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);hh=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(hh[0]).astype(np.int64);ok=(i>=0)&(i<len(T));j=T[i[ok]];e,d,l=e[ok],d[ok],np.asarray(hh[1])[ok];tot+=len(j);w=np.where(b[j])[0]
        for x in w:
            k=(int(O[j[x]]),lay[L[F[j[x],0]]]);z=R.setdefault(k,[0,[],0.]);z[0]+=1
            if len(z[1])<40: z[1].append((float(l[x]),e[x],e[x]+d[x]*l[x],n[j[x]],float(s0[j[x]]),float(s1[j[x]])))
    s=sum(z[0] for z in R.values());print(f.split('/')[-1],'looks',tot,'streaked %.3f %%'%(100*s/tot),'kinds',len(R),'time',round(time.time()-t,1));out=[]
    for k,z in sorted(R.items(),key=lambda q:-q[1][0]):
        if z[0]/tot*1e6<least: break
        c=sorted(z[1],key=lambda q:q[0]);c=c[len(c)//4];print('  %6.0f ppm'%(z[0]/tot*1e6),k,'far %.1f'%c[0],'eye',np.round(c[1],1).tolist(),'at',np.round(c[2],2).tolist(),'n',np.round(c[3],1).tolist(),'s %.2f %.2f'%c[4:]);out.append((k,c))
    return out
if __name__=='__main__': run(sys.argv[1],int(float(sys.argv[2])*1e6) if len(sys.argv)>2 else 3000000,float(sys.argv[3]) if len(sys.argv)>3 else 30)
