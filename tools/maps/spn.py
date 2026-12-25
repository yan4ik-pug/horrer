# places of the start as the page has them (qk/spN.txt): how much of the first view is filled by near things, how near things and fires are, better places not far away; no line of sight from start to start
# python3 spn.py map…   -> table of changes for V2SP in v2/v2c.js
import sys,json,math,numpy as np
from concurrent.futures import ProcessPoolExecutor
from zfj import world
from rt import RT
A=np.arange(0,6.2832,.0873)
def one(i):
    h,D,V,F,L,K,C,O=world(f'/home/user/horrer/m/{i}.json');R=RT(V,F);q0=json.load(open(f'../qk/sp{i}.txt'));out={}
    fl=V[(K&65)==65];rows=[]
    def ray(o,d):
        r=R.hit(o,d);k=np.asarray(r[0]).astype(np.int64);return np.where((k<0)|(k==4294967295),99.,r[1])
    def near(x,y,z):
        o=[];d=[]
        for e in (.45,.9,1.35,1.75): o.append(np.tile([[x,y+e,z]],(len(A),1)));d.append(np.stack([np.sin(A),0*A,np.cos(A)],1))
        return float(ray(np.concatenate(o),np.concatenate(d)).min())
    def fire(x,y,z):
        if not len(fl): return 99.
        m=np.abs(fl[:,1]-y-1.4)<1.6;return float(np.hypot(fl[m,0]-x,fl[m,2]-z).min()) if m.any() else 99.
    def fill(x,y,z):
        yaw=math.atan2(x,z);U,W=np.meshgrid(np.linspace(-1.55,1.55,62),np.linspace(-.72,.72,30));c,s=math.cos(yaw),math.sin(yaw);d=np.stack([U.ravel(),W.ravel(),-np.ones(U.size)],1);d/=np.linalg.norm(d,axis=1)[:,None];dw=np.stack([d[:,0]*c+d[:,2]*s,d[:,1],-d[:,0]*s+d[:,2]*c],1)
        t=ray(np.tile([[x,y+1.62,z]],(len(dw),1)),dw);return float(((t<2.2)&(dw[:,1]*t>-1.5)).mean())*100
    P={t:[tuple(q) for q in q0[t]] for t in ('ct','t')}
    for tm in ('ct','t'):
        for k,(x,y,z) in enumerate(q0[tm]):
            n,f,g=near(x,y,z),fill(x,y,z),fire(x,y,z)
            if n>=1.1 and f<=4 and g>=2.4: continue
            best=None
            for dx in np.arange(-9,9.1,.5):
                for dz in np.arange(-5,5.1,.5):
                    X,Z=x+dx,z+dz;r=math.hypot(dx,dz)
                    if r<.4 or r>9.3 or (best and r>=best[0]): continue
                    if abs(ray(np.array([[X,y+1.5,Z]]),np.array([[0.,-1.,0]]))[0]-1.5)>.08: continue
                    if n>.3 and ray(np.array([[x,y+1.75,z]]),np.array([[dx/r,0,dz/r]]))[0]<r: continue
                    if min([99]+[math.hypot(X-a[0],Z-a[2]) for j,a in enumerate(P[tm]) if j!=k])<1.8: continue
                    m=near(X,y,Z)
                    if m<1.45 or fire(X,y,Z)<2.8 or fill(X,y,Z)>1.: continue
                    best=(r,X,Z,m)
            if best: P[tm][k]=(round(float(best[1]),2),y,round(float(best[2]),2));out.setdefault(tm.upper(),{})[k]=[round(float(best[1]),2),round(float(best[2]),2)]
            rows.append((tm,k,(x,z),'near',round(n,2),'fill',round(f,1),'fire',round(g,2),'->',P[tm][k] if best else 'NO PLACE'))
    # nobody may see the other start
    o=[];d=[];L_=[]
    for a in P['t']:
        for b in P['ct']:
            for e in (1.62,1.0):
                for ux in (-.25,.25):
                    for u in (.4,1.2,1.7): s=np.array([a[0]+ux,a[1]+e,a[2]]);t=np.array([b[0]-ux,b[1]+u,b[2]]);q=t-s;l=np.linalg.norm(q);o.append(s);d.append(q/l);L_.append(l)
    t=ray(np.array(o),np.array(d));see=int((t>np.array(L_)-.4).sum());[print('SEES',i,np.round(o[j],1),np.round(o[j]+d[j]*L_[j],1)) for j in np.where(t>np.array(L_)-.4)[0][:4]];return i,rows,out,see
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]] or list(range(6));T={}
    with ProcessPoolExecutor(3) as ex:
        for i,o,t,see in ex.map(one,ids):
            print('map',i,'lines from start to start:',see);[print('  ',*q) for q in o]
            if t: T[i]=t
    print(json.dumps(T).replace('"',''))
