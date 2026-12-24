"""from all places of the walk grid: what is seen from its back side (holes) or not at all, and things that hang in the air: python3 holes.py map0 [name of the picture]"""
import sys,pickle,numpy as np,time
import arch,nav,vis,bake
from rt import RT
def run(name,n=1500):
    import importlib;m_=importlib.import_module(name)
    M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));F=D['F'];K=D['K'][F[:,0]];sol=F[K<1.5];V=D['V'];rt=RT(V,sol);g=np.cross(V[sol[:,1]]-V[sol[:,0]],V[sol[:,2]]-V[sol[:,0]]);g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;ob=vo[sol[:,0]]
    H,ok=N['H'],N['ok'];C=np.argwhere(ok);r=np.random.default_rng(3);C=C[r.choice(len(C),min(900,len(C)),False)];E=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]]+1.62,N['z0']+(C[:,1]+.5)*N['st']],1);R={};void={}
    names=lambda o:('wall',) if o<nb else M.inst[o-nb]['k']
    lay=D['L'][sol[:,0]];from geo import LAY
    for e in E:
        d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=np.tile(e,(n,1)).astype(np.float32);p,t,_,_=rt.hit(o,d.astype(np.float32));h=p>=0;b=h.copy();b[h]=(g[p[h]]*d[h]).sum(1)>.03
        for i in np.where(b)[0]:
            P=e+d[i]*t[i];k=(names(ob[p[i]])[:2] if ob[p[i]]>=nb else ('wall',LAY[lay[p[i]]]),tuple((np.round(P/2)*2).astype(int)));q=R.setdefault(k,[0,P,e,0.]);q[0]+=1;q[3]+=1/(t[i]+1)
        w=(~h)&(d[:,1]<-.03)
        for i in np.where(w)[0]: k=tuple((np.round(e/4)*4).astype(int));void.setdefault(k,[0,d[i]])[0]+=1
    L=sorted(R.items(),key=lambda x:-x[1][3]);A={}
    for k,q in R.items(): a=A.setdefault(k[0],[0,0,q[1],q[2]]);a[0]+=q[0];a[1]+=q[3];(q[3]>a[1]/2) and a.__setitem__(slice(2,4),[q[1],q[2]])
    L=sorted(A.items(),key=lambda x:-x[1][1]);print('back sides seen: kinds',len(L))
    for k,q in L[:40]: print(q[0],round(q[1],2),k,'at',np.round(q[2],1).tolist(),'from',np.round(q[3],1).tolist())
    print('nothing below the horizon:',sorted(((a,b[0],np.round(b[1],2).tolist()) for a,b in void.items()),key=lambda x:-x[1])[:12])
    # things in the air
    hang=set(getattr(m_,'SOFT',()))|{'cname','stan','crail','track','fender','kerb','Ltube','Lhall','Lwall','lampw','cleaf','Lhang','Lbulb','Llantern','uniq','intr','vault','dome','minaret','badgir','laundry','viga','span','vous','beam'};out=[]
    for i,q in enumerate(M.inst):
        if q['lm'] or q.get('wm') or q['k'][0] in hang or q['tag']=='hang': continue
        P=V[q['v0']:q['v0']+q['nv']];lo=P[:,1].min();c=P.mean(0)
        if M_near(M,c)>12: continue
        b=P[P[:,1]<lo+.04];b=b[r.choice(len(b),min(16,len(b)),False)];o=b.copy();o[:,1]=lo+.03;dn=np.tile([0,-1.,0],(len(b),1)).astype(np.float32);T=np.zeros(len(b));go=np.ones(len(b),bool)
        for _ in range(8):
            p,t,_a,_b=rt.hit(o.astype(np.float32),dn);t=np.where(p>=0,t,9.);T[go]+=t[go];me=(p>=0)&(ob[np.maximum(p,0)]==nb+i)&go;go=me
            if not me.any(): break
            o[me,1]-=t[me]+.002;T[me]+=.002
        T-=.03
        if T.min()>.06 and not any(arch_solid(M,[q_[0],lo-.03,q_[2]]) for q_ in b): out.append((round(float(T.min()),2),q['k'],np.round(c,1).tolist()))
    print('in the air',len(out))
    for a in sorted(out,key=lambda x:-x[0])[:40]: print(*a)
def arch_solid(M,P):
    from fac import solid_at
    return solid_at(M,P)
def M_near(M,c):
    B=np.array([q['b'] for q in M.ops if q['a']]);return float(np.hypot(np.maximum(np.maximum(B[:,0]-c[0],c[0]-B[:,2]),0),np.maximum(np.maximum(B[:,1]-c[2],c[2]-B[:,3]),0)).min())
if __name__=='__main__': run(sys.argv[1])
