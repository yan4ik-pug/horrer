"""Gear that sits on the person: vests, pouches, belts, holsters, pads, cuffs, collars. Everything is a distance function of the world position."""
import numpy as np,os
from sdf import *;from body import *;from body import _u,_f
from scipy.ndimage import map_coordinates
BD=Body()
class G3:
    """distance grid read back smoothly"""
    def __init__(s,D,lo,h): s.D=D;s.lo=np.array(lo,f32);s.h=h
    def __call__(s,p):
        sh=p.shape[:-1];q=((p.reshape(-1,3)-s.lo)/s.h).T;n=np.array(s.D.shape)[:,None]-1;c=np.clip(q,0,n-1e-3);o=np.sqrt((((q-c)*s.h)**2).sum(0));return (map_coordinates(s.D,c,order=1,mode='nearest')+o).reshape(sh).astype(f32)
def cached(name,f,lo,hi,h):
    fn=f'g_{name}.npz'
    if not os.path.exists(fn): D,ax=field(f,lo,hi,h);np.savez(fn,D=D,lo=[a[0] for a in ax],h=h)
    z=np.load(fn);return G3(z['D'],z['lo'],float(z['h']))
def _trunk(p):
    d=smin(BD.trunk(p),BD.neck(p),.04)
    for s in (1,-1): d=smin(d,BD.arm[s][0](p)+np.maximum(0,(p-V(*mx(SH,s)))@V(*mx(_u,s))-.03)*3,.05)
    return d
def _hips(p): return smin(smin(BD.trunk(p),BD.leg[1](p),.05),BD.leg[-1](p),.05)
def _vtrunk(p):
    x=np.abs(p[...,0]);return smax(_trunk(p),p[...,1]-(1.506-.22*np.maximum(x-.075,0)-1.2*np.maximum(x-.17,0)),.05)
VT=cached('vtrunk',_vtrunk,(-.34,.92,-.30),(.34,1.66,.30),.006)
TR=cached('trunk',_trunk,(-.34,.80,-.30),(.34,1.72,.30),.007);HP=cached('hips',_hips,(-.34,.60,-.30),(.34,1.20,.30),.007)
def S3(p,s): return p*V(s,1,1)
def unit(v): return v/np.linalg.norm(v)
class On:
    """a place on a surface: look from the axis at the angle a (0 front, 90 right), height y; frame X right (seen from outside: to the left hand), Y up, Z out"""
    def __init__(s,surf,a,y,off=0.,c=(0,0,0),tilt=1.,roll=0.,x=None):
        a=np.radians(a);d=np.array([np.sin(a),0,-np.cos(a)]);o=np.array([c[0],y,c[2]],float)
        if x is not None: o=np.array([x,y,0.]);d=np.array([0,0,-1. if np.cos(a)>0 else 1.])
        t=np.linspace(0,.4,400);v=surf((o+t[:,None]*d).astype(f32))-off;k=np.where(v[:-1]*v[1:]<=0)[0];i=k[-1] if len(k) else 200;t0=t[i]+(t[1]-t[0])*(v[i]/(v[i]-v[i+1]) if v[i]!=v[i+1] else 0);s.o=o+t0*d;n=grad(surf,s.o[None].astype(f32),.012)[0].astype(float);n[1]*=tilt;n=unit(n);X=unit(np.cross([0,1,0],n));Y=np.cross(n,X)
        if roll: r=np.radians(roll);X,Y=X*np.cos(r)+Y*np.sin(r),Y*np.cos(r)-X*np.sin(r)
        s.R=np.stack([X,Y,n],1).astype(f32)
    def __call__(s,p): return (p-s.o.astype(f32))@s.R
def rbox(q,c,h,r): return box(q,c,h,r=r)
def panel(d,reg,o,th,r=.005): return smax(np.abs(d-o-th/2)-th/2,reg,r)
def bind(d,reg,o,th,w=.0055,r=.0032):
    """ribbon sewn over an edge"""
    a=np.maximum(np.abs(d-o-th/2)-(th/2+.001),0);b=np.maximum(np.abs(reg+w)-w,0);return np.sqrt(a*a+b*b)-r
def slot(y,ys,w): return np.min([np.abs(y-k) for k in ys],0)-w
def pouch(q,w,h,d,r=.007,flap=.4,lift=.004,snap=True,belly=.004):
    """bag with a lid: back side at z=0, w,h full sizes"""
    x,y,z=q[...,0],q[...,1],q[...,2];b=belly*np.clip(1-(x/(w/2))**2,0,1)*np.clip(1-(y/(h/2))**2,0,1);qq=np.stack([x,y,z-b],-1)
    a=rbox(qq,(0,-lift/2,d/2),(w/2,h/2-lift/2,d/2),r)
    if not flap: return a
    fy=h/2-h*flap/2+.001;f=rbox(qq,(0,fy,d/2+lift/2),(w/2+.0015,h*flap/2+.002,d/2+lift/2+.0005),r*.8);f=smax(f,-rbox(qq,(0,fy-.012,d/2-lift*.7),(w/2-.004,h*flap/2+.006,d/2),r*.7),.002);o=smin(a,f,.0012)
    if snap: o=smin(o,ell(q,(0,h/2-h*flap+.012,d+lift+.001+belly*.7),(.0062,.0062,.0028)),.0008)
    return o
def mags(q,n,w,h,d,gap=.004,**k):
    """row of magazine bags"""
    o=None
    for i in range(n): x=(i-(n-1)/2)*(w+gap);e=pouch(q-V(x,0,0),w,h,d,**k);o=e if o is None else np.minimum(o,e)
    return o
def ladder(q,w,h,z=0.,step=.0255,th=.0022,bw=.0125):
    """rows of sewn webbing"""
    x,y=q[...,0],q[...,1];k=np.round(y/step);k=np.clip(k,-np.floor(h/2/step),np.floor(h/2/step));yy=y-k*step;t=.0008*np.cos(x/.038*2*np.pi)-.0004;return smax(box2(yy,q[...,2]-z-th/2-t,bw/2+.0045,th/2+.0004,.0008),np.abs(x)-w/2,.002)
# ---------------------------------------------------------------- waist
def beltz(p,o,th,y0,hh,surf=None,r=.0025):
    d=(surf or HP)(p);return smax(np.abs(d-o-th/2)-th/2,np.abs(p[...,1]-y0)-hh,r)
def buckle(q,w,h,t,bar=.008,r=.006,prong=True):
    a=smax(rbox(q,(0,0,t/2),(w/2,h/2,t/2),r),-rbox(q,(0,0,t/2),(w/2-bar,h/2-bar,t),r*.6),.002)
    if prong: a=smin(a,cap(q,(-w/2+bar*.5,0,t*.8),(w/2-bar*.3,0,t*1.05),.0030),.001)
    return a
# ---------------------------------------------------------------- arms: distance from the axis of a sleeve
def sleeve(s,up=(.072,.070,.066),fore=(.062,.056,.044)):
    S,E,W=mx(SH,s),mx(EL,s),mx(WR,s);m=lambda A,B,t:A+(B-A)*t;r=lambda x:(x,x,x*1.04,x*1.04)
    return Tube([m(S,E,-.05),m(S,E,.2),m(S,E,.55),m(S,E,1.06)],[r(up[0]*.98),r(up[0]),r(up[1]),r(up[2])],fwd=(0,.55,-.83)),Tube([m(E,W,-.12),m(E,W,.15),m(E,W,.55),m(E,W,1.06)],[r(up[2]*.94),r(fore[0]),r(fore[1]),r(fore[2])],fwd=(0,1,0))
class Cuff:
    """rolled up sleeve end: two turns of cloth"""
    def __init__(s,sd,t0,w,o=-.006,th=.0065,fore=False,rad=None):
        s.T=sleeve(sd)[1 if fore else 0];s.t0=t0;s.w=w;s.o=o;s.th=th;s.sd=sd
        if rad: s.o=o
    def loc(s,p):
        d,a,t=s.T.ev(p);wv=.0016*np.sin(a*3+1.3*s.sd)+.0011*np.sin(a*7+2);return d-wv,a,t-s.t0+.0035*np.sin(a*2+.7)
    def __call__(s,p):
        d,a,t=s.loc(p);w=s.w/2;A=smax(np.abs(d-s.o-s.th/2)-s.th/2,np.abs(t)-w,.0055);B=smax(np.abs(d-s.o-s.th*1.15)-s.th*.62,np.abs(t-.004-.002*np.sin(a*3))-w*.80,.005);return smin(A,B,.0016)
# ---------------------------------------------------------------- collars
class Collar:
    """shirt collar turned down; op = half angle of the opening at the throat, degrees"""
    def __init__(s,y1=1.560,op=20.,drop=.048,tip=.088,r0=.0665,fl=.62,th=.0050,z=.018,tilt=.30,open=.55): s.__dict__.update({k:v for k,v in locals().items() if k!='s'})
    def loc(s,p):
        x,z=p[...,0],p[...,2]-s.z;a=np.abs(np.arctan2(x,-z));y=p[...,1]-z*s.tilt;r=np.sqrt((x/1.02)**2+z**2);return a,y,r
    def __call__(s,p):
        a,y,r=s.loc(p);A=np.radians(s.op);u=s.y1-y;uu=np.maximum(u,0);A2=A-uu*s.open*2+.0;k=np.clip((a-A)/(np.pi-A),0,1);h=s.drop+(s.tip-s.drop)*np.exp(-(k/.16)**1.5);R=s.r0+.0030+.0085*(1-np.exp(-uu/.010))+s.fl*uu*(.62+.55*np.exp(-(k/.35)**2))
        d=np.abs(r-R)-s.th/2;arc=(A+uu*2.3-a)*r*.92;w=smax(smax(d*.86,np.maximum(-u,u-h)*.95,.003),arc,.003)
        i=smax(np.abs(r-s.r0)-.0024,np.maximum(y-s.y1-.0015,s.y1-.060-y),.003);i=smax(i,(A-.02+np.maximum(u-.004,0)*1.2-a)*r,.003);return smin(w,i,.0045)
# ---------------------------------------------------------------- legs
def legd(p,s): return BD.leg[s](p)
class Band:
    """belt around a thigh or a knee; o = distance from the bare leg"""
    def __init__(s,sd,y,w,o=.010,th=.0035,sl=0.): s.sd,s.y,s.w,s.o,s.th,s.sl=sd,y,w,o,th,sl
    def __call__(s,p): d=BD.leg[s.sd](p);y=p[...,1]-s.y-s.sl*(p[...,0]*s.sd-.11);return smax(smax(np.abs(d-s.o-s.th/2)-s.th/2,np.abs(y)-s.w/2,.0015),-p[...,0]*s.sd+.006,.002)
def pushin(x,d,reg,lim,soft=.012,it=3):
    """cloth under stiff gear is pressed to the body"""
    x=x.copy()
    for i in range(it):
        q=x.astype(f32);D=d(q);R=reg(q);k=np.clip(-R/soft+.35,0,1)*(D<.050);m=np.maximum(D-lim,0)*k;n=grad(d,q,.006);x-=n*m[:,None]
    return x
def legat(sd,a,y,off,tilt=1.,roll=0.):
    from pants import legax,legz
    return On(lambda p:BD.leg[sd](p),a*sd if sd>0 else -a,y,off,c=(float(legax(np.array(y)))*sd,0,0),tilt=tilt,roll=roll)
class Pad:
    """knee pad: hard shell with a soft rim"""
    def __init__(s,sd,y=.480,o=.016): s.sd,s.y,s.o=sd,y,o;s.at=legat(sd,0,y,o,tilt=.6)
    def loc(s,p): q=s.at(p);x,y,z=q[...,0],q[...,1],q[...,2];return x,y,z+x*x*5.2+np.maximum(np.abs(y)-.02,0)**2*4.
    def cup(s,p,g=0.):
        x,y,z=s.loc(p);e=np.sqrt((x/(.061+g))**2+(np.abs(y)/(.083+g))**2.4+1e-9);return (e-1)*.06,z
    def soft(s,p): e,z=s.cup(p,.006);return smax(e,np.abs(z-.002)-.0085,.006)
    def hard(s,p):
        e,z=s.cup(p,-.006);x,y,_=s.loc(p);h=.0105+.005*np.clip(1-(e/.06+1)**2,0,1);r=smax(e,np.abs(z-h/2-.003)-h/2-.001,.006);g=np.min([np.abs(y-k-.10*x*x*4) for k in (-.030,.030)],0)-.0016;r=smax(r,-np.maximum(g,(.0095+.003)-z),.0015);return r
    def __call__(s,p): return smin(s.soft(p),s.hard(p),.001)
class Holster:
    """thigh holster with a pistol"""
    def __init__(s,sd=1,y=.735,a=88,o=.018,roll=4): s.at=legat(sd,a,y,o,tilt=.5,roll=roll);s.sd=sd
    def plate(s,q): x,y,z=q[...,0],q[...,1],q[...,2]+q[...,0]**2*4;return smax(box2(x,y+.005,.052,.088,.020),np.abs(z-.003)-.0035,.003)
    def case(s,q):
        x,y,z=q[...,0],q[...,1],q[...,2];b=rbox(q,(.004,-.022,.024),(.030,.070,.0165),.012);n=rbox(q,(.004,-.083,.024),(.021,.020,.0145),.011);b=smin(b,n,.012);b=smin(b,rbox(q,(.026,.022,.024),(.012,.030,.0150),.009),.01);b=smax(b,-box2(np.abs(y+.022),z-.045,.016,.0065,.003)*1.,.0015);return b
    def gun(s,q):
        g=rbox(q,(.006,.030,.024),(.0165,.040,.0125),.004);k=rbox(q-V(0,0,.024),(-.018,.072,0),(.0165,.032,.0125),.006) if 0 else box(q,(-.024,.068,.024),(.033,.0165,.0130),R=rot(0,0,-.28),r=.006);h=rbox(q,(.010,.066,.024),(.012,.012,.0115),.004);return smin(smin(g,k,.004),h,.003)
    def strap(s,q): return smax(box2(q[...,0]+.006,q[...,2]-.024,.0105,.0215,.004),np.abs(q[...,1]-.045)-.040,.003)
    def __call__(s,p): q=s.at(p);return np.minimum(np.minimum(s.plate(q),s.case(q)),np.minimum(s.gun(q),smax(s.strap(q),-smax(box2(q[...,0]+.006,q[...,2]-.024,.0085,.0195,.003),np.abs(q[...,1]-.045)-.038,.002),.001)))
