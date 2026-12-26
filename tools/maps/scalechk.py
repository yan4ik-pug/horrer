"""surfaces near the player whose picture is blown up or shrunk (1 = natural size): python3 scalechk.py file.json [M rays] [least ppm] [far m]"""
import sys,time,numpy as np
from streak import worldu
from uvdeg import stretch
from rt import RT
def run(f,N=2000000,least=60,far=7.,lo=.62,hi=2.2):
    t=time.time();h,D,V,F,L,K,C,O,U=worldu(f);lay=h['lay'];sk=[i for i,k in enumerate(lay) if k[:3]=='atl' or k in('plain','water','glz')];s0,s1,A,n=stretch(V,U,F);s=np.sqrt(np.maximum(s0*s1,1e-9));ok=~np.isin(L[F[:,0]],sk)&((K[F[:,0]]&128)==0)&(s1>.02)&(s0>.03);b=ok&((s<lo)|(s>hi))
    T=np.where((K[F[:,0]]&128)==0)[0];rt=RT(V,F[T]);x0,z0,st,nx,nz,nl=h['nav'];H=D('nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1);r=np.random.default_rng(9);R={};tot=0
    for _ in range(0,N,1000000):
        m=1000000;e=E[r.integers(len(E),size=m)]+[0,1.6,0];a=r.random(m)*2*np.pi;p=r.normal(0,.28,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);hh=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(hh[0]).astype(np.int64);l=np.asarray(hh[1]);k=(i>=0)&(i<len(T))&(l<far);j=T[i[k]];e,d,l=e[k],d[k],l[k];tot+=m
        for x in np.where(b[j])[0]:
            y=j[x];k=(int(O[y]),lay[L[F[y,0]]]);z=R.setdefault(k,[0,[]]);z[0]+=1
            if len(z[1])<30: z[1].append((float(l[x]),e[x],e[x]+d[x]*l[x],n[y],float(s[y])))
    print(f.split('/')[-1],'odd size %.3f %%'%(100*sum(z[0] for z in R.values())/tot),'time',round(time.time()-t,1))
    for k,z in sorted(R.items(),key=lambda q:-q[1][0]):
        if z[0]/tot*1e6<least: break
        c=sorted(z[1],key=lambda q:q[0]);c=c[len(c)//3];print('  %6.0f ppm'%(z[0]/tot*1e6),k,'size %.2f'%c[4],'far %.1f'%c[0],'eye',np.round(c[1],1).tolist(),'at',np.round(c[2],2).tolist(),'n',np.round(c[3],1).tolist())
if __name__=='__main__': run(sys.argv[1],int(float(sys.argv[2])*1e6) if len(sys.argv)>2 else 2000000,float(sys.argv[3]) if len(sys.argv)>3 else 60,float(sys.argv[4]) if len(sys.argv)>4 else 7.)
