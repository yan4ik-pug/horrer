"""narrow gaps with sky (or back sides) between rocks, ground and houses: python3 slits.py map2 [viewers] [kinds]"""
import sys,pickle,importlib,numpy as np
from rt import RT
from geo import LAY
name=sys.argv[1];importlib.import_module(name);nv=int(sys.argv[2]) if len(sys.argv)>2 else 700
M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'));F=D['F'];K=D['K'][F[:,0]];sol=F[K<1.5];V=D['V'];rt=RT(V,sol);g=np.cross(V[sol[:,1]]-V[sol[:,0]],V[sol[:,2]]-V[sol[:,0]]);g/=np.linalg.norm(g,axis=1)[:,None]+1e-12;ob=vo[sol[:,0]]
BIG=set(sys.argv[3].split(',')) if len(sys.argv)>3 else {'rockw','field','cliff','ridge','hills','terr'}
kn=np.array([1 if o<nb else (1 if M.inst[o-nb]['k'][0] in('uniq','vault') and (len(M.inst[o-nb]['k'])<2 or str(M.inst[o-nb]['k'][1]) in BIG) else 0) for o in range(nb+len(M.inst))])[ob]
nm=lambda o:'wall' if o<nb else str(M.inst[o-nb]['k'][:3])
H,ok=N['H'],N['ok'];C=np.argwhere(ok);r=np.random.default_rng(5);C=C[r.choice(len(C),min(nv,len(C)),False)];E=np.stack([N['x0']+(C[:,0]+.5)*N['st'],H[C[:,0],C[:,1],C[:,2]]+1.62,N['z0']+(C[:,1]+.5)*N['st']],1)
ny,np_=150,220;ya=np.linspace(0,2*np.pi,ny,False);pi_=np.radians(np.linspace(-4,51,np_));Yg,Pg=np.meshgrid(ya,pi_,indexing='ij');R={}
for e in E:
    y0=r.random()*.04;d=np.stack([np.cos(Pg)*np.sin(Yg+y0),np.sin(Pg),np.cos(Pg)*np.cos(Yg+y0)],-1).reshape(-1,3).astype(np.float32);o=np.tile(e,(len(d),1)).astype(np.float32);p,t,_,_=rt.hit(o,d);p=p.copy();t=t.copy();h=p>=0;s=np.zeros(len(d),np.int8);fr=np.zeros(len(d),bool);fr[h]=(g[p[h]]*d[h]).sum(1)<=.0
    for _i in range(5): # through the back sides, as the game draws it
        w=np.flatnonzero((p>=0)&~fr)
        if not len(w): break
        o2=o[w]+d[w]*(t[w,None]+.004);p2,t2,_,_=rt.hit(o2.astype(np.float32),d[w]);t[w]=t[w]+.004+t2;p[w]=p2;h2=p2>=0;fr[w[h2]]=(g[p2[h2]]*d[w[h2]]).sum(1)<=.0
    s[~fr]=1;S=s.reshape(ny,np_);Pq=p.reshape(ny,np_);T=t.reshape(ny,np_)
    for j in range(ny):
        a=np.flatnonzero(np.diff(S[j]));
        for q in range(len(a)-1):
            i0,i1=a[q],a[q+1]
            if S[j,i0]==0 and S[j,i1+1]==0 and i1-i0<=14 and kn[Pq[j,i0]] and kn[Pq[j,i1+1]] and max(T[j,i0],T[j,i1+1])<90:
                P=e+d.reshape(ny,np_,3)[j,i0]*T[j,i0];k=(tuple((np.round(P/3)*3).astype(int)),nm(ob[Pq[j,i0]]),nm(ob[Pq[j,i1+1]]));z=R.setdefault(k,[0,0,e,P]);z[0]+=1;z[1]=max(z[1],i1-i0)
print('gaps',len(R),'hits',sum(z[0] for z in R.values()))
for k,z in [q for q in sorted(R.items(),key=lambda x:-x[1][0]) if q[0][1]!="wall" or q[0][2]!="wall"][:40]: print(z[0],'wide',round(z[1]*.25,2),'at',np.round(z[3],1).tolist(),k[1],'/',k[2],'from',np.round(z[2],1).tolist())
