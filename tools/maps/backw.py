"""back sides (= holes in things) that are really seen from places to walk, per model: python3 backw.py file.json [M rays] [least ppm] [far m]"""
import sys,time,numpy as np
from zfj import world
from rt import RT
def run(f,N=4000000,least=4,far=60.):
    t=time.time();h,D,V,F,L,K,C,O=world(f);T=np.where((K[F[:,0]]&128)==0)[0];rt=RT(V,F[T]);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None]
    x0,z0,st,nx,nz,nl=h['nav'];H=D('nH').astype(int).reshape(int(nl),int(nx),int(nz));q=np.argwhere(H>0);E=np.stack([x0+(q[:,1]+.5)*st,(H[q[:,0],q[:,1],q[:,2]]-1)/20-3,z0+(q[:,2]+.5)*st],1);r=np.random.default_rng(11);R={};tot=0;lay=h['lay']
    for _ in range(0,N,1000000):
        m=1000000;e=E[r.integers(len(E),size=m)]+np.stack([r.uniform(-.2,.2,m),np.array([1.,1.6,1.6])[r.integers(3,size=m)],r.uniform(-.2,.2,m)],1);a=r.random(m)*2*np.pi;p=r.normal(0,.3,m);d=np.stack([np.cos(a)*np.cos(p),np.sin(p),np.sin(a)*np.cos(p)],1);hh=rt.hit(e.astype(np.float32),d.astype(np.float32));i=np.asarray(hh[0]).astype(np.int64);l=np.asarray(hh[1]);k=(i>=0)&(i<len(T))&(l<far);j=T[i[k]];e,d,l=e[k],d[k],l[k];tot+=m;b=(n[j]*d).sum(1)>.02
        for x in np.where(b)[0]:
            y=j[x];z=R.setdefault((int(O[y]),lay[L[F[y,0]]]),[0,[]]);z[0]+=1
            if len(z[1])<40: z[1].append((float(l[x]),e[x],e[x]+d[x]*l[x],n[y]))
    print(f.split('/')[-1],'back sides seen %.4f %%'%(100*sum(z[0] for z in R.values())/tot),'kinds',len(R),'time',round(time.time()-t,1))
    Q=[]
    import kidn,re
    try:
        nm,nf=kidn.names(int(re.search(r'(\d)\.json',f).group(1)));lb=D('lib');assert len(nm)==len(lb),(len(nm),len(lb));miss=sum(int(a)!=int(b) for a,b in zip(nf,lb[:,1]+lb[:,2]));print('names: other sizes',miss)
    except Exception as e: nm=None;print('no names',repr(e)[:80])
    if nm:
        G={}
        for k,z in R.items(): q=re.split(r"[',()]+",nm[k[0]-1])[1] if k[0] else 'WALLS';G[q]=G.get(q,0)+z[0]/tot*1e6
        print('kinds:',', '.join('%s %.0f'%(a,b) for a,b in sorted(G.items(),key=lambda q:-q[1])[:30]))
    for k,z in sorted(R.items(),key=lambda q:-q[1][0]):
        if z[0]/tot*1e6<least: break
        c=sorted(z[1],key=lambda q:q[0]);c=c[len(c)//4];print('  %5.0f ppm'%(z[0]/tot*1e6),k,(nm[k[0]-1][:34] if nm and k[0] else ''),'far %.1f'%c[0],'eye',np.round(c[1],1).tolist(),'at',np.round(c[2],2).tolist(),'n',np.round(c[3],1).tolist());v=c[2]-c[1];Q.append([round(float(c[1][0]),2),round(float(c[1][1])-1.6,2),round(float(c[1][2]),2),round(float(np.degrees(np.arctan2(-v[0],-v[2]))),1),round(float(np.degrees(np.arcsin(v[1]/np.linalg.norm(v)))),1),34])
    import json;json.dump(Q[:24],open('../qk/bw_%s.json'%f.split('/')[-1].split('.')[0],'w'))
if __name__=='__main__': run(sys.argv[1],int(float(sys.argv[2])*1e6) if len(sys.argv)>2 else 4000000,float(sys.argv[3]) if len(sys.argv)>3 else 4,float(sys.argv[4]) if len(sys.argv)>4 else 60.)
