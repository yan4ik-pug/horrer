"""surfaces that lie in one plane and flicker (z-fighting), as the game stores them (places in 1/128 m): python3 zf.py map3"""
import sys,time,pickle,numpy as np,importlib
import arch,bake
from rt import RT
def run(name,n=1500):
    importlib.import_module(name);M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));F=D['F'];K=D['K'][F[:,0]];F=F[K<1.5];V=D['V'];w=vo<nb;Q=V.copy();Q[w]=np.round(Q[w]*128)/128
    if 'fix' in sys.argv: # as packed now
        import unst;nw_=int(w.sum());Fw=D['F'];Fw=Fw[vo[Fw[:,0]]<nb];t_=time.time();Q[w]=unst.walls(V[w],Fw,D['L'][w],D['T'][w],M,log=print)/128.;print('time',round(time.time()-t_,1));C_={}
        for q in M.inst:
            if q['nv']!=len(M.lib[q['k']].V): continue
            if q['k'] not in C_: g_=M.lib[q['k']];C_[q['k']]=np.round(unst.unstick(g_.V,g_.F,g_.L,g_.T)[0]*1024)/1024
            Q[q['v0']:q['v0']+q['nv']]=C_[q['k']]@q['M'][:,:3].T+q['M'][:,3]
    # places inside a model are kept in 1/1024 m
    g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(g,axis=1);k=a>1e-9;F=F[k];g=g[k]/a[k][:,None];rt=RT(V,F);ob=vo[F[:,0]];lay=D['L'][F[:,0]];T=D['T'][F].mean(1)
    G=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);G/=np.linalg.norm(G,axis=1)[:,None]+1e-12
    H,ok=N['H'],N['ok'];C=np.argwhere(ok);r=np.random.default_rng(5);C=C[r.choice(len(C),min(1100,len(C)),False)];E=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]]+1.62,N['z0']+(C[:,1]+.5)*N['st']],1);R={};tot=0
    nm=lambda o:'wall' if o<nb else str(M.inst[o-nb]['k'][0] if M.inst[o-nb]['k'][0] not in('uniq','big') else M.inst[o-nb]['k'][:2])
    from geo import LAY
    for e in E:
        d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=np.tile(e,(n,1));p,t,_,_=rt.hit(o.astype(np.float32),d.astype(np.float32));h=np.where((p>=0)&(t<40))[0];c1=(g[p[h]]*d[h]).sum(1);h=h[c1<-.05];p1=p[h];t1=t[h];tot+=len(h);X=o[h]+d[h]*t1[:,None]
        # what lies right behind (up to 3 cm), also in the very same plane
        p2,t2,_,_=rt.hit((X-g[p1]*.03).astype(np.float32),g[p1].astype(np.float32));q=(p2>=0)&(t2<.0302);bad=np.zeros(len(h),bool);B=np.where(p2>=0,p2,0);same=(g[p1]*g[B]).sum(1)>.99
        # a surface of the same side met from behind: is it another one, and how far apart are they as stored
        sA=((Q[F[p1,0]]-X)*g[p1]).sum(1);sB=((Q[F[B,0]]-X)*g[p1]).sum(1);fl=np.abs((G[p1]*g[p1]).sum(1))>.999
        gap=sA-sB;z=q&same&(B!=p1)&(np.abs(gap)<.0022)&fl
        for i in np.where(z)[0]:
            A,C_=p1[i],B[i]
            if lay[A]==lay[C_] and np.abs(T[A]-T[C_]).max()<.03: continue
            k_=(nm(ob[A])+' '+LAY[lay[A]],nm(ob[C_])+' '+LAY[lay[C_]]);k_=tuple(sorted(k_));x=R.setdefault(k_,[0,0.,None,None]);x[0]+=1;x[1]+=1/(t1[i]+1)
            if x[2] is None or r.random()<.05: x[2]=X[i];x[3]=e
    print(name,'rays',tot,'in one plane',sum(x[0] for x in R.values()))
    for k_,x in sorted(R.items(),key=lambda q:-q[1][1])[:26]: print(x[0],round(x[1],1),k_,np.round(x[2],2).tolist(),'from',np.round(x[3],1).tolist())
if __name__=='__main__': run(sys.argv[1])
