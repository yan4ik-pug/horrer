"""Shirts: python3 shirt.py name"""
import numpy as np,time,sys,os
from sdf import *;from body import *;from body import _u,_f;import cloth;from rv import show;from pants import SS,noise3
P0=dict(up=(.072,.070,.066),fore=(.062,.056,.044),end=1.0,cut=None,tors=.014,longb=.09,longs=.13,longf=.14,wide=.05,bend=1.6e-6,mu=1.,grav=2.5,steps=30,size=.0068,ang=.95,pose=.33,bands=[],bot=.985)
P={'long':dict(cut=.985,bands=[]),'t1':dict(end=.80,longs=.10),'t2':dict(end=.90,longs=.16,longb=.075,tors=.012)}
def rotm(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def grid0(h=.007):
    fn='grid_top.npz'
    if not os.path.exists(fn):
        b=Body();D,ax=field(b.nude,(-.42,.88,-.50),(.42,1.66,.24),h);np.savez(fn,D=D,lo=[a[0] for a in ax],h=h)
    z=np.load(fn);return z['D'],z['lo'],float(z['h'])
def arms(v):
    """place along the arm: how much of it belongs to the arm, to the forearm; metres from the shoulder; angle around"""
    s=np.where(v[:,0]>0,1.,-1.);q=v*np.stack([s,np.ones_like(s),np.ones_like(s)],1);d=q-SH;tu=d@_u;ru=np.linalg.norm(d-tu[:,None]*_u,axis=1);e=q-EL;tf=e@_f;rf=np.linalg.norm(e-tf[:,None]*_f,axis=1)
    n=_u+_f;n/=np.linalg.norm(n);wf=SS(-.03,.03,e@n);wa=np.maximum(SS(.0,.085,tu)*(1-SS(.088,.125,ru)),SS(.05,.09,tf)*(1-SS(.085,.12,rf)));wa=np.maximum(wa,wf*(1-SS(.10,.13,rf))*(tf>-.05))
    t=np.where(wf>.5,UA+np.maximum(tf,0),np.minimum(tu,UA));ax=np.cross(_u,_f);ax/=np.linalg.norm(ax);up1=np.cross(ax,_u);up2=np.cross(ax,_f);p=np.where(wf>.5,1,0);a1=np.arctan2(d@ax,-(d@up1));a2=np.arctan2(e@ax,-(e@up2));return wa,wf,t,np.where(p==1,a2,a1),s
def start(q):
    b=Body();U={}
    for s in (1,-1):
        S,E,W=mx(SH,s),mx(EL,s),mx(WR,s);m=lambda A,B,t:A+(B-A)*t;r=lambda x:(x,x,x*1.04,x*1.04);u,f=q['up'],q['fore']
        U[s]=(Tube([m(S,E,-.05),m(S,E,.2),m(S,E,.55),m(S,E,1.06)],[r(u[0]*.98),r(u[0]),r(u[1]),r(u[2])],fwd=(0,.55,-.83)),Tube([m(E,W,-.12),m(E,W,.15),m(E,W,.55),m(E,W,1.06)],[r(u[2]*.94),r(f[0]),r(f[1]),r(f[2])],fwd=(0,1,0)))
    o=q['tors']
    def f(p):
        d=smin(b.torso(p,o),b.neck(p,.010),.03)
        for s in (1,-1):
            S=mx(SH,s);d=smin(d,ell(p,S+[-.012*s,.002,.002],(.064+o*.7,.060+o*.6,.066+o*.7)),.05);d=smin(d,cap(p,(.055*s,1.515,.03),(.15*s,1.485,.022),.034+o*.6,.030+o*.6),.05);d=smin(d,ell(p,(.078*s,1.335,-.088),(.085+o,.062+o,.042+o),rot(0,.25*s,0)),.04)
            d=smin(d,smin(U[s][0](p),U[s][1](p),.02),.025)
        return d
    return f
def pattern(v,q):
    wa,wf,t,an,s=arms(v);R=v.astype(np.float64).copy();F=np.stack([s,np.ones_like(s),np.ones_like(s)],1);p=R*F;a=q['ang'];D=np.array([np.sin(a),-np.cos(a),-.12]);D/=np.linalg.norm(D);Du=_u*(1-q['pose'])+D*q['pose'];Du/=np.linalg.norm(Du);Df=_f*(1-q['pose'])+D*q['pose'];Df/=np.linalg.norm(Df);Mu,Mf=rotm(_u,Du),rotm(_f,Df)
    d=p-SH;tu=d@_u;pu=SH+(d+_u*(tu*q['longs']*(tu>0))[:,None]+(d-tu[:,None]*_u)*q['wide'])@Mu.T;E2=SH+Du*(UA*(1+q['longs']));e=p-EL;tf=e@_f;pf=E2+(e+_f*(tf*q['longf']*(tf>0))[:,None]+(e-tf[:,None]*_f)*q['wide'])@Mf.T
    y=p[:,1];b=p.copy();b[:,1]=1.45+(y-1.45)*(1+q['longb']*SS(1.45,1.1,y));b[:,0]*=1+q['wide']*.6;b[:,2]*=1+q['wide']*.6
    A=pu*(1-wf[:,None])+pf*wf[:,None];R=b*(1-wa[:,None])+A*wa[:,None];R+=noise3(v*np.array([10,7,10])+3,5)*.009;return R*F
def neck(v): return 1.512-.03*SS(.03,-.06,v[:,2])-SS(-.03,-.07,v[:,2])*np.maximum(.062-np.abs(v[:,0])*1.25,0)
def make(name,verb=True):
    q={**P0,**P[name]};t0=time.time();f=start(q);v,F=mesh(f,(-.42,.90,-.52),(.42,1.60,.24),.009,nrm=False);v,F=cloth.remesh(v,F,q['size']);wa,wf,t,an,s=arms(v);b=Body();nk=b.neck(v,0.)
    end=UA+FA*.97 if q['cut'] else UA*q['end'];k=(v[:,1]>.965)&((wa<.5)|(t<end))&~((v[:,1]>neck(v))&(np.hypot(v[:,0],v[:,2]-.015)<.115));u,F=cloth.keep(v,F,k)
    # only the largest piece
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    v=v[u];e=cloth.topo(F)[0];c,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2),directed=False);u,F=cloth.keep(v,F,l==np.bincount(l).argmax());v=v[u]
    # even edges: the border corners go exactly to the cut line
    bd=cloth.topo(F)[3];nb=np.zeros(len(v),bool);nb[bd]=True;wa,wf,t,an,s=arms(v);S3=np.stack([s,s*0+1,s*0+1],1);ax=np.where(wf[:,None]>.5,_f,_u)*S3;k=nb&(wa>.5)&(v[:,1]>1.05);v[k]+=((end-t)[:,None]*ax)[k].astype(np.float32);k=nb&(v[:,1]<1.0);v[k,1]=.965
    k=nb&(wa<.5)&(v[:,1]>1.4);v[k,1]=neck(v)[k]
    wa,wf,t,an,s=arms(v);y=v[:,1];par=np.stack([np.arctan2(v[:,0],-(v[:,2]-.0)),y,wa,t,an,s],1).astype(np.float32);R=pattern(v,q);D,lo,h=grid0();pin=np.where(y<q['bot']+.01,1.,0.);tgt=v.copy();bd=cloth.topo(F)[3];nb=np.zeros(len(v),bool);nb[bd]=True;pin[nb&(y>1.40)]=1
    # the waist goes under the belt
    k=y<1.0;r=.94+.06*SS(.99,1.0,y);tgt[k,0]*=r[k];tgt[k,2]*=r[k];pin[y<.995]=.6
    if q['cut']:
        k=(wa>.5)&(t>UA+FA*.86);p=v*np.stack([s,s*0+1,s*0+1],1);e=p-EL;tf=e@_f;c=EL+tf[:,None]*_f;rr=np.linalg.norm(p-c,axis=1);g=c+(p-c)*np.minimum(1,.036/rr)[:,None];tgt[k]=(g*np.stack([s,s*0+1,s*0+1],1))[k];pin[k]=.4
    else: pin[nb&(wa>.5)]=.15
    x=cloth.drape(v,F,R,D,lo,h,pin=pin,tgt=tgt,steps=q['steps'],sub=14,bend=q['bend'],mu=q['mu'],grav=0.,th=.004,rs=.0062,verb=verb,damp=.985)
    x=cloth.drape(x,F,R,D,lo,h,pin=pin,tgt=tgt,steps=q['steps'],sub=14,bend=q['bend'],mu=q['mu'],grav=q['grav'],th=.004,rs=.0062,verb=verb,damp=.985)
    np.savez(f'shirt_{name}.npz',v=v,x=x,F=F,par=par);print(name,len(v),'%.1f s'%(time.time()-t0));return v,x,F,par
if __name__=='__main__':
    n=sys.argv[1];v,x,F,par=make(n);x2,F2=cloth.loop(cloth.lap(x,F,1,.4),F);print(show([(x2,F2,(.42,.36,.28))],f's_{n}.jpg',views=(0,90,180),px=360,ao=8))
