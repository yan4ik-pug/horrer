"""Boots. Local frame: x to the outer side of a right foot, z back, origin on the ground under the ankle."""
import numpy as np
from sdf import *
from body import AN
TOE=.14
def loc(p,s):
    """world -> boot frame of the side s"""
    q=p-V(AN[0]*s,0,AN[2]);q=q@rot(0,-TOE*s,0);q=q*V(s,1,1);return q
def outline(q,o=0.):
    x,z=q[...,0],q[...,2];c=lambda cx,cz,r:np.sqrt((x-cx)**2+(z-cz)**2)-r-o
    def cp(ax,az,bx,bz,ra,rb):
        dx,dz=bx-ax,bz-az;t=np.clip(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz),0,1);return np.sqrt((x-ax-dx*t)**2+(z-az-dz*t)**2)-ra-(rb-ra)*t-o
    d=smin(c(0,.047,.037),c(.004,-.095,.049),.10);d=smin(d,c(-.006,-.140,.039),.05);return smin(d,cp(0,.047,0,-.1,.031,.044),.02)
def sole(q):
    y=q[...,1];d=outline(q,.004);u=np.abs(y-.015)-.015
    d=smax(d,u,.008);arch=box(q,(0,.0,-.022),(.09,.0085,.026),r=.006);d=smax(d,-arch,.006);o=outline(q,.004);z=q[...,2]
    # tread blocks on the side of the sole
    g=np.abs((z/.0165)%1-.5)*.0165-.0021;return smax(d,-np.maximum(np.maximum(g,np.abs(y-.006)-.0065),-.0035-o),.0012)
def upper(q,h=.17,r=.050,o=0.):
    d=ell(q,(-.002,.040,-.125),(.0465+o,.043+o,.060+o));d=smin(d,ell(q,(.003,.046,-.075),(.050+o,.050+o,.075+o)),.03);d=smin(d,cap(q,(0,.058,-.055),(0,.115,.004),.044+o,.046+o),.04)
    d=smin(d,ell(q,(0,.050,.045),(.0385+o,.055+o,.042+o)),.03);d=smin(d,Tube([(0,.07,.016),(0,.12,.014),(0,h*.75+.04,.012),(0,h,.010)],[(.043,.043,.052,.044),(.041,.041,.048,.042),(r,r,r*1.08,r*1.02),(r*1.05,r*1.05,r*1.12,r*1.06)],n=60)(q,o),.03)
    return smax(d,-(q[...,1]-.012),.006)
def lacez(h):
    """rows of the laces: height -> (y,z) on the front line"""
    ys=np.array([.083,.094,.107,.121,.136]+[.136+.0165*k for k in range(1,int((h-.142)/.0165)+1)]);return ys
def detail(q,h=.17,r=.05,high=False):
    """leather parts on top of the upper: toe cap, heel, lace flaps, laces, collar"""
    x,y,z=q[...,0],q[...,1],q[...,2];d=upper(q,h,r);o=outline(q,.0)
    toe=smax(d-.0026,z+.128-.10*np.maximum(y-.02,0)*0-.35*x*x*6,.002);heel=smax(d-.0026,smax(.052-z+.0*y,y-.088,.006),.002);rnd=smax(d-.0024,y-.036,.002);a=smin(smin(smin(d,toe,.0012),heel,.0012),rnd,.0012)
    # two flaps with eyelets beside the tongue
    ax=np.abs(x);fl=smax(smax(d-.0034,np.maximum(.0135-ax,ax-.034-.10*np.maximum(y-.10,0)),.0015),np.maximum(z-.018-.0*y,-(z+.088)),.003);fl=smax(fl,y-h+.012,.002);a=smin(a,fl,.0008);t=smax(d-.0022,ax-.0145,.002);t=smax(t,np.maximum(z-.0,-(z+.090)),.004);a=smin(a,t,.001)
    a=smin(a,smax(d-.0055+np.abs(y-h+.010)*.12,np.abs(y-h+.011)-.0105,.003),.002)
    return a
def laces(q,h=.17,r=.05,top=9.):
    x,y,z=q[...,0],q[...,1],q[...,2];d=upper(q,h,r);o=None;ax=np.abs(x);zc=np.linspace(-.10,.02,50);F=[]
    for k,yy in enumerate(lacez(h)):
        if yy>top: continue
        sl=(.20 if k%2 else -.20);w=np.abs(y-yy-x*sl)*.9;e=np.sqrt(np.maximum(w-.0004,0)**2+(d-.0052)**2)-.0021;e=smax(e,ax-.0195,.001);e=np.where(z<.03,e,1.);o=e if o is None else np.minimum(o,e)
    kn=np.sqrt((ax-.013)**2/.9+(y-h+.022)**2+(d-.008)**2);bow=np.abs(np.sqrt(((ax-.016)/1.5)**2+(y-h+.030)**2)-.0095)-.0;bow=np.sqrt(np.maximum(bow,0)**2+(d-.0075)**2)-.0019;bow=np.where(z<.02,bow,1.);return np.minimum(o,bow) if top>1 else o
def solid(p,h=.17,r=.05):
    d=None
    for s in (1,-1): q=loc(p,s);x=np.minimum(upper(q,h,r),sole(q));d=x if d is None else np.minimum(d,x)
    return d
