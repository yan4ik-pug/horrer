# every place of the start against every place of the other team: nobody may see the other start.  python3 spn3.py '<table of V2SP>' map…
import sys,json,re,math,numpy as np
from concurrent.futures import ProcessPoolExecutor
from zfj import world
from rt import RT
TB=eval(sys.argv[1].replace('CT:','"CT":').replace(' T:',' "T":').replace('{T:','{"T":'))
def one(i):
    h,D,V,F,L,K,C,O=world(f'/home/user/horrer/m/{i}.json');R=RT(V,F);q0=json.load(open(f'../qk/sp{i}.txt'));P={t:[list(q) for q in q0[t]] for t in ('ct','t')}
    for t,T in TB.get(i,{}).items():
        for k,(x,z) in T.items(): P[t.lower()][k][0]=x;P[t.lower()][k][2]=z
    r=np.random.default_rng(2);n=1500
    def lines(a,b):
        a,b=np.array(a),np.array(b);o=a+np.stack([r.uniform(-.35,.35,n),r.uniform(.9,1.72,n),r.uniform(-.35,.35,n)],1);t=b+np.stack([r.uniform(-.35,.35,n),r.uniform(.15,1.72,n),r.uniform(-.35,.35,n)],1);d=t-o;l=np.linalg.norm(d,axis=1);q=R.hit(o,d/l[:,None]);k=np.asarray(q[0]).astype(np.int64);T=np.where((k<0)|(k==4294967295),999.,q[1]);return int((T>l-.3).sum())
    bad=[]
    for j,a in enumerate(P['t']):
        for k,b in enumerate(P['ct']):
            s=lines(a,b)
            if s: bad.append((j,k,s))
    fix=[]
    for j in sorted({q[0] for q in bad}):
        x,y,z=P['t'][j];best=None
        for dx in np.arange(-3,3.1,.5):
            for dz in np.arange(-3,3.1,.5):
                X,Z=x+dx,z+dz;e=math.hypot(dx,dz)
                if e<.4 or best and e>=best[0]: continue
                g=R.hit(np.array([[X,y+1.5,Z]]),np.array([[0.,-1.,0]]))[1][0]
                if abs(g-1.5)>.08 or min(math.hypot(X-c[0],Z-c[2]) for m,c in enumerate(P['t']) if m!=j)<1.8: continue
                A=np.arange(0,6.28,.09);nn=min(R.hit(np.tile([[X,y+u,Z]],(len(A),1)),np.stack([np.sin(A),0*A,np.cos(A)],1))[1].min() for u in (.5,1.,1.6))
                if nn<1.3 or any(lines((X,y,Z),b) for b in P['ct']): continue
                best=(e,round(float(X),2),round(float(Z),2))
        fix.append((j,(x,z),'->',best))
    return i,bad,fix
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex:
        for i,b,f in ex.map(one,[int(a) for a in sys.argv[2:]] or range(6)): print('map',i,'pairs that see each other (T, CT, lines of 1500):',b,'better:',f)
