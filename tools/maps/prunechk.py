"""models through which one can see because hidden-looking faces were dropped: python3 prunechk.py mapN [rays per model]"""
import sys,pickle,importlib,time,numpy as np
def rays(V,n,r):
    c=(V.min(0)+V.max(0))/2;R=np.linalg.norm(V.max(0)-V.min(0))/2+.05;d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,1]=-np.abs(d[:,1])*np.where(r.random(n)<.7,1,-1);p=V[r.integers(len(V),size=n)]*.0+c+(r.random((n,3))-.5)*(V.max(0)-V.min(0));return (p-d*(2.2*R)).astype(np.float32),d.astype(np.float32)
def first(g,o,d):
    from rt import RT
    F=g.F;k=np.abs(g.K[F[:,0]])<1.5;S=F[k];h=RT(g.V.astype(np.float32),S).hit(o,d);i=np.asarray(h[0]).astype(np.int64);ok=(i>=0)&(i<len(S));j=np.where(ok,i,0);n=np.cross(g.V[S[j,1]]-g.V[S[j,0]],g.V[S[j,2]]-g.V[S[j,0]]);fr=ok&((n*d).sum(1)<0);return ok,fr,np.asarray(h[1]),np.where(k)[0][j]
if __name__=='__main__':
    t0=time.time();name=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 60000;m=importlib.import_module(name)
    import place,facp,kit1,arch
    src=open('pkup.py').read();a=src.index('def new(k):');b=src.index('import inspect');exec(src[a:b])
    M=pickle.load(open(f'{name}_1.pk','rb'))[0];cnt={}
    for q in M.inst: cnt[q['k']]=cnt.get(q['k'],0)+1
    r=np.random.default_rng(3);out=[];nob=0
    for k,g in M.lib.items():
        if k not in cnt or len(g.F)<20: continue
        o,d=rays(g.V,n,r);ok,fr,t,_=first(g,o,d);bk=(ok&~fr).sum()/max(1,ok.sum());f=None
        try: f=new(k)
        except Exception: pass
        if f is None: nob+=1;out.append((bk,0,k,cnt[k],len(g.F),0));continue
        f=arch.fin_(f);ok2,fr2,t2,j2=first(f,o,d);lost=fr2&~(fr&(np.abs(t-t2)<.004));bk2=(ok2&~fr2).sum()/max(1,ok2.sum());out.append((bk-bk2,lost.sum()/max(1,ok2.sum()),k,cnt[k],len(g.F),len(f.F),bk,bk2))
    print(name,'models',len(out),'without builder',nob,'time',round(time.time()-t0,1))
    B=[q for q in out if len(q)>6];print('own back sides (present, unpruned) of models with a builder');
    for bk,lo,k,c,a,b,x,y in sorted(B,key=lambda q:-max(q[6],q[1])*q[3])[:int(sys.argv[3]) if len(sys.argv)>3 else 40]: print('  back %.4f full %.4f lost %.4f'%(x,y,lo),str(k)[:44].ljust(45),'copies',c,'faces',a,'of',b)
    out=[q for q in out if len(q)==6] if '-n' in sys.argv else []
    for bk,lo,k,c,a,b in sorted(out,key=lambda q:-max(q[0],q[1])*q[3])[:45]: print('  back %.4f lost %.4f'%(bk,lo),str(k)[:44].ljust(45),'copies',c,'faces',a,'of',b)
