"""Trousers: start shape, pattern, cloth. python3 pants.py name"""
import numpy as np,time,sys,os
from sdf import *;from body import *;import boots,cloth;from rv import show
SS=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def legax(y): return np.where(y<KN[1],np.interp(y,[AN[1],KN[1]],[AN[0],KN[0]]),np.interp(y,[KN[1],HIP[1]],[KN[0],HIP[0]]))
def legz(y): return np.where(y<KN[1],np.interp(y,[AN[1],KN[1]],[AN[2],KN[2]]),np.interp(y,[KN[1],HIP[1]],[KN[2],HIP[2]]))
P0=dict(th=(.099,.106,.112),mid=(.094,.100,.098),kn=(.080,.086,.082),sh=(.077,.080,.086),hem=(.073,.079,.080),cut=.100,cutb=.075,long=(.13,.12,.10,.065,.03),wide=.035,ang=.17,bend=1.6e-6,mu=1.,grav=2.5,steps=36,straps=[],boot='low',tuck=0,size=.0068)
P={'t':{},'jn':dict(th=(.097,.104,.110),mid=(.089,.096,.093),kn=(.074,.081,.076),sh=(.070,.074,.078),hem=(.074,.080,.082),cut=.085,cutb=.060,long=(.17,.15,.10,.06,.03),wide=.03,bend=2.2e-6,straps=[(1,.745,.094,.099),(1,.660,.089,.094)]),'ct':dict(boot='high',tuck=1,sh=(.080,.084,.088),hem=(.066,.070,.072),cut=.215,cutb=.215,long=(.15,.14,.12,.085,.03),wide=.05,mu=1.,straps=[(0,.535,.071,.074),(0,.425,.066,.070),(1,.745,.094,.099),(1,.665,.089,.094)])}
BT={'low':(.17,.05),'high':(.275,.052)}
def grid0(boot,h=.007):
    fn=f'grid_{boot}.npz'
    if not os.path.exists(fn):
        b=Body();D,ax=field(lambda p:np.minimum(np.minimum(b.trunk(p),np.minimum(b.leg[1](p),b.leg[-1](p))),boots.solid(p,*BT[boot])),(-.36,-.03,-.26),(.36,1.12,.28),h);np.savez(fn,D=D,lo=[a[0] for a in ax],h=h)
    z=np.load(fn);return z['D'],z['lo'],float(z['h'])
def start(q):
    def leg(s):
        H,K,A=mx(HIP,s),mx(KN,s),mx(AN,s);m=lambda A,B,t:A+(B-A)*t;r=lambda t:(t[0],t[0],t[1],t[2])
        return Tube([m(H,K,-.2),m(H,K,.10),m(H,K,.3),m(H,K,.65),K,m(K,A,.35),m(K,A,.75),m(K,A,1.25)],[(.09,.09,.105,.12),r(q['th']),(.097,.097,.106,.108),r(q['mid']),r(q['kn']),r(q['sh']),r(q['hem']),r(q['hem'])])
    L={s:leg(s) for s in (1,-1)};pel=Tube([(0,.835,.004),(0,.90,.002),(0,.97,0),(0,1.03,0),(0,1.09,0)],[(.150,.150,.088,.110),(.178,.178,.108,.136),(.172,.172,.110,.126),(.165,.165,.108,.110),(.163,.163,.108,.106)],ex=2.4)
    return lambda p:smin(smin(smin(L[1](p),L[-1](p),.02),pel(p),.035),ell(p,(0,.845,.006),(.060,.050,.085)),.03)
def noise3(p,seed=3):
    r=np.random.default_rng(seed);o=np.zeros((len(p),3))
    for k in range(3):
        for i in range(5): d=r.normal(size=3);o[:,k]+=np.sin(p@d*(1+i*.35)+r.random()*6.28)/(1+i*.4)
    return o/2.2
def pattern(v,q):
    y=v[:,1];R=v.copy().astype(np.float64);s=np.sign(v[:,0]);wl=1-SS(.80,.92,y);ax=legax(y)*s;az=legz(y);R[:,0]+=(R[:,0]-ax)*q['wide']*wl;R[:,2]+=(R[:,2]-az)*q['wide']*wl;l=q['long']
    ys=np.linspace(0,1.1,111);g=np.interp(ys,[.08,.22,.42,.62,.85,.97],[l[0],l[1],l[2],l[3],l[4],0]);c=np.cumsum(g[::-1])[::-1]*(ys[1]-ys[0]);R[:,1]-=np.interp(y,ys,c)
    R+=noise3(v*np.array([9,5,9])+7)*.012*wl[:,None]*np.array([1,1.6,1]);a=q['ang']*wl*s;cx=HIP[0]*s;dx=R[:,0]-cx;dy=R[:,1]-HIP[1];R[:,0]=cx+dx*np.cos(a)-dy*np.sin(a);R[:,1]=HIP[1]+dx*np.sin(a)+dy*np.cos(a);return R
def make(name,verb=True):
    q={**P0,**P[name]};f=start(q);t=time.time();v,F=mesh(f,(-.32,-.03,-.22),(.32,1.12,.24),.009,nrm=False);v,F=cloth.remesh(v,F,q['size'])
    hem=q['cut']+(q['cutb']-q['cut'])*SS(-.05,.09,v[:,2]);u,F=cloth.keep(v,F,(v[:,1]>hem)&(v[:,1]<1.035));v=v[u];bd=cloth.topo(F)[3];nb=np.zeros(len(v),bool);nb[bd]=True;hem=q['cut']+(q['cutb']-q['cut'])*SS(-.05,.09,v[:,2]);k=nb&(v[:,1]<.4);v[k,1]=hem[k];v[nb&(v[:,1]>.9),1]=1.035;y=v[:,1];s=np.sign(v[:,0])
    # places in the cloth for the painter: around the leg from the inner seam, height, side
    par=np.stack([np.arctan2((v[:,0]-legax(y)*s)*s,-(v[:,2]-legz(y))),y,s],1).astype(np.float32)
    D,lo,h=grid0(q['boot']);R=pattern(v,q);pin=np.where(y>.985,1.,0.);tgt=v.copy()
    if q['tuck']:
        # the ends sit in the boots
        k=y<.245;pin[k]=1;ax=legax(y)*s;az=legz(y);r=np.sqrt((v[:,0]-ax)**2+(v[:,2]-az)**2);m=.047/r;tgt[k,0]=(ax+(v[:,0]-ax)*m)[k];tgt[k,2]=(az+(v[:,2]-az)*m*1.02)[k];pin[k]=.4
    for sd,yy,rx,rz in q['straps']:
        # belts around the leg press the cloth to it
        k=(np.abs(y-yy)<.013)&((sd==0)|(s==sd));ax=legax(y)*s;az=legz(y);dx,dz=v[:,0]-ax,v[:,2]-az;m=1/np.sqrt((dx/rx)**2+(dz/rz)**2);m=np.minimum(m,1);tgt[k,0]=(ax+dx*m)[k];tgt[k,2]=(az+dz*m)[k];tgt[k,1]=yy+(y[k]-yy)*.9;pin[k]=.35
    x=cloth.drape(v,F,R,D,lo,h,pin=pin,tgt=tgt,steps=q['steps'],sub=14,bend=q['bend'],mu=q['mu'],grav=0.,th=.004,rs=.0062,verb=verb,damp=.985)
    x=cloth.drape(x,F,R,D,lo,h,pin=pin,tgt=tgt,steps=q['steps'],sub=14,bend=q['bend'],mu=q['mu'],grav=q['grav'],th=.004,rs=.0062,verb=verb,damp=.985)
    np.savez(f'pants_{name}.npz',v=v,x=x,F=F,par=par);print(name,len(v),'%.1f s'%(time.time()-t));return v,x,F,par
if __name__=='__main__':
    n=sys.argv[1];v,x,F,par=make(n);x2,F2=cloth.loop(cloth.lap(x,F,1,.4),F);bt=mesh(lambda p:boots.solid(p,*BT[{**P0,**P[n]}['boot']]),(-.3,-.01,-.26),(.3,.33,.14),.005,nrm=False);print(show([(x2,F2,(.33,.31,.22)),(bt[0],bt[1],(.5,.42,.3))],f'p_{n}.jpg',views=(0,90,180),px=360,ao=10))
