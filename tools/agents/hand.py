"""Hands that hold a weapon. Local frame: columns across (to the thumb), back of the hand, along the fingers."""
import numpy as np
from sdf import *
from body import WR,EL,_f,mx
def frame(s,roll):
    """right hand s=1: thumb up at roll 0, positive roll turns the palm upwards"""
    a=mx(_f,s);up=np.array([0,1.,0]);t=up-(up@a)*a;t/=np.linalg.norm(t);b=np.cross(a,t)*1.
    if b[0]*s<0: b=-b
    c,k=np.cos(roll),np.sin(roll);T=t*c+b*k;B=b*c-t*k;return np.stack([T,B,a],1),mx(WR,s)
FN=[(.030,.002,.092,.0098,(.044,.026,.021)),(.0095,.004,.096,.0102,(.048,.030,.023)),(-.0115,.003,.092,.0098,(.044,.028,.022)),(-.0315,-.001,.084,.0088,(.036,.021,.019))]
GR={'grip':((62,80,38),(58,82,42),(56,84,44),(54,82,44)),'fore':((38,62,34),(40,64,36),(42,64,36),(44,62,34)),'trig':((22,48,22),(58,82,42),(56,84,44),(54,82,44))}
TH={'grip':((.036,-.012,.034),(.047,-.030,.068),(.034,-.046,.092),(.016,-.052,.104)),'fore':((.036,-.010,.034),(.056,-.026,.066),(.060,-.046,.090),(.056,-.060,.108)),'trig':((.036,-.012,.034),(.047,-.030,.068),(.034,-.046,.092),(.016,-.052,.104))}
def chains(g):
    C=[]
    for (x,y,z,r,L),A in zip(FN,GR[g]):
        p=np.array([x,y,z]);a=0.;c=[p.copy()]
        for l,d in zip(L,A): a+=np.radians(d);p=p+l*np.array([-.02*(x>0)+.02*(x<0),-np.sin(a),np.cos(a)]);c.append(p.copy())
        C.append((c,r))
    return C
def local(p,s,roll): R,o=frame(s,roll);return (p-o.astype(f32))@R.astype(f32)
def hand(q,g='grip',o=0.):
    """-> distance, how far along the fingers (0 knuckle, 1..3 joints), palm distance"""
    d=ecap(q,(0,0,-.03),(.0,.001,.012),(.0295+o,.0205+o),(.0315+o,.0190+o),np.eye(3));d=smin(d,box(q,(.000,-.001,.052),(.0405+o,.0150+o,.0430+o),r=.0135+o*.9),.02);d=smin(d,ell(q,(.026,-.012,.036),(.0185+o,.0155+o,.0300+o)),.012);d=smin(d,ell(q,(-.026,-.011,.036),(.0130+o,.0130+o,.0330+o)),.012)
    f=np.full(d.shape,0.,f32);fd=np.full(d.shape,9.,f32)
    for c,r in chains(g):
        d=smin(d,sph(q,c[0]+np.array([0,.002,0]),r*1.16+o),.012);e=None
        for i in range(3):
            x=cap(q,c[i],c[i+1],r*(1-.06*i)+o,r*(1-.06*(i+1))+o);a=V(*c[i]);b=V(*c[i+1])-a;t=np.clip(((q-a)@b)/float(b@b),0,1)
            if e is None: e=x;k=t
            else: k=np.where(x<e,i+t,k);e=smin(e,x,.003)
        m=e<fd;f=np.where(m,k,f);fd=np.minimum(fd,e);d=smin(d,e,.0035)
    T=TH[g];e=None
    for i in range(3):
        r=(.0135,.0112,.0098,.0088);x=cap(q,T[i],T[i+1],r[i]+o,r[i+1]+o);a=V(*T[i]);b=V(*T[i+1])-a;t=np.clip(((q-a)@b)/float(b@b),0,1)
        if e is None: e=x;k=t
        else: k=np.where(x<e,i+t,k);e=smin(e,x,.004)
    m=e<fd;f=np.where(m,k+.25,f);fd=np.minimum(fd,e);return smin(d,e,.006),f,fd
def glove(q,g='grip',o=.0022,cut=None,strap=True):
    """cut: place on the fingers where the glove ends (None = whole)"""
    d,f,fd=hand(q,g,o)
    # seams and knuckle padding
    for c,r in chains(g):
        a=V(*c[0]);d=smin(d,ell(q,a+V(0,.0085,-.004),(.0088,.0042,.0125)),.003)
    if cut is not None:
        near=np.maximum(fd-.010,0)*9;d=smax(d,(f-cut)*.028-near,.0015)
    z=q[...,2];d=smax(d,-.030-z,.002)
    if strap:
        w,_,_=hand(q,g,o+.0024);d=smin(d,smax(w,np.abs(z+.006)-.0125,.0015),.001);d=smin(d,box(q,(-.004,.0215,-.006),(.015,.0022,.0100),r=.0015),.001)
    e,_,_=hand(q,g,o+.0010);return smin(d,smax(e,np.abs(z+.0285)-.0035,.001),.001)
def plate(q,g='grip'):
    """hard knuckle guard"""
    d=None
    for c,r in chains(g):
        a=V(*c[0]);x=ell(q,a+V(0,.0110,-.003),(.0100,.0062,.0135));d=x if d is None else smin(d,x,.005)
    return smin(d,box(q,(-.001,.0168,.072),(.034,.0030,.0110),r=.0025),.006)
