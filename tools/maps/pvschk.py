"""do the draw lists of a finished map hold everything that is seen? python3 pvschk.py file.json [rays in millions]   counts looks at pieces that are not in the list of the place"""
import sys,numpy as np,time
from zfj import world
from rt import RT
def run(f,n=6000000,say=8):
    t=time.time();h,D,V,F,L,K,C,O=world(f);ch=D('ch').astype(int);na=int((O==0).sum());iB=D('iB').astype(int);cI=np.zeros(len(iB),int);cw=np.full(na,-1)
    for c in range(len(ch)): a,b,e,g,m=ch[c,:5];cw[a:a+b+e]=c;cI[g:g+m]=c
    # the triangles of the copies stand one copy after the other
    lib=D('lib').astype(int);nt=(lib[:,1]+lib[:,2])[iB[:,0]];ct=np.concatenate([cw,np.repeat(cI,nt)]);assert len(ct)==len(F),(len(ct),len(F))
    leaf=(K[F[:,0]]&128)!=0;T=np.where(~leaf)[0];rt=RT(V,F[T]);g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    x0,z0,st,nx,nz,nl=h['nav'];H=D('nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1)
    pC=D('pC').astype(int);pV=np.unpackbits(D('pV').astype(np.uint8),axis=1,bitorder='little')[:,:len(ch)];row={(int(a),int(b)):i for i,(a,b) in enumerate(pC)};r=np.random.default_rng(5);miss={};tot=bad=0;norow=0
    for k in range(0,n,1000000):
        m=min(n-k,1000000);e=E[r.integers(len(E),size=m)]+np.stack([r.uniform(-.25,.25,m),np.array([1.,1.6,1.6,1.6,2.4])[r.integers(5,size=m)],r.uniform(-.25,.25,m)],1);a=r.random(m)*2*np.pi;p=r.normal(0,.2,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);hh=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(hh[0]).astype(np.int64);ok=(i>=0)&(i<len(T));j=T[i[ok]];e=e[ok];d=d[ok];l=np.asarray(hh[1])[ok];fr=(g[j]*d).sum(1)<0;j=j[fr];e=e[fr];d=d[fr];l=l[fr]
        R=np.array([row.get((int(a),int(b)),-1) for a,b in np.floor(e[:,[0,2]]/4).astype(int)]);norow+=int((R<0).sum());c=ct[j];w=(R>=0)&(pV[R,c]==0);tot+=len(j);bad+=int(w.sum())
        for x in np.where(w)[0]:
            key=(int(R[x]),int(c[x]));z=miss.setdefault(key,[0,None,None,0.]);z[0]+=1
            if z[1] is None or l[x]<z[3]: z[1],z[2],z[3]=e[x],d[x],float(l[x])
    print(f.split('/')[-1],'looks',tot,'missing',bad,'= %.4f %%'%(100*bad/tot),'pairs',len(miss),'no row',norow,'time',round(time.time()-t,1))
    for k,z in sorted(miss.items(),key=lambda q:-q[1][0])[:say]: print('  ',z[0],'cell',pC[k[0]].tolist(),'list',k[1],'eye',np.round(z[1],1).tolist(),'dir',np.round(z[2],2).tolist(),'far %.1f'%z[3])
    return miss
if __name__=='__main__': run(sys.argv[1],int(float(sys.argv[2])*1e6) if len(sys.argv)>2 else 6000000)
