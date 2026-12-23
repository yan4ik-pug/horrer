"""Heads: face, masks, scarf, helmet, goggles, glasses. Each part is a function of distance; parts() lists meshes with materials."""
import numpy as np
from sdf import *
def sx(p): return np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1)
def skull(p,o=0.):
    """head without the small features, for everything that is worn over it"""
    q=sx(p);d=ell(q,(0,1.745,.012),(.0765+o,.087+o,.096+o));d=smin(d,ell(q,(0,1.700,-.034),(.066+o,.084+o,.068+o)),.03);d=smin(d,ell(q,(0,1.642,-.040),(.051+o,.046+o,.056+o)),.03);d=smin(d,ell(q,(.044,1.648,-.016),(.022+o,.036+o,.036+o)),.03)
    d=smin(d,ell(q,(0,1.768,-.046),(.056+o,.046+o,.043+o)),.03);d=smin(d,ell(q,(0,1.655,-.069),(.036+o,.034+o,.035+o)),.025)
    d=smin(d,sph(q,(0,1.616,-.081),.019+o),.03);d=smin(d,cap(q,(0,1.66,.018),(0,1.50,.020),.055+o,.060+o),.03);return d
def nose(q,o=0.):
    d=cap(q,(0,1.722,-.1005),(0,1.686,-.1150),.0068+o,.0085+o);d=smin(d,sph(q,(0,1.6815,-.1165),.0098+o),.010);d=smin(d,ell(q,(.0102,1.6785,-.1085),(.0070+o,.0066+o,.0090+o)),.007);return d
def face(p):
    q=sx(p);d=skull(p);d=smin(d,cap(q,(.010,1.7285,-.0985),(.046,1.7315,-.0800),.0095,.0085),.018);d=smin(d,ell(q,(.044,1.690,-.0660),(.022,.015,.022)),.022)
    d=smax(d,-ell(q,(.0315,1.7085,-.1065),(.0185,.0120,.0150)),.014);d=smin(d,nose(q),.010);d=smax(d,-ell(q,(.0062,1.6735,-.1120),(.0034,.0026,.0055)),.003)
    # lids around the eyeballs, half open
    e=sph(q,(.0315,1.7090,-.0845),.0148);yy=q[...,1]-1.7090;xx=(q[...,0]-.0315)/.0135;op=np.sqrt(np.maximum(1-xx*xx,0));slit=np.maximum(yy-.0034*op-.0006*xx,-yy-.0046*op);d=smin(d,smax(np.abs(e+.0004)-.0011,-slit,.0012),.004)
    # lips
    m=ell(q,(0,1.6472,-.0995),(.0250,.0048,.0080));m2=ell(q,(0,1.6388,-.0985),(.0215,.0056,.0080));d=smin(d,smin(m,m2,.002),.008);d=smax(d,-box(q,(0,1.6430,-.110),(.0240,.0004,.007),r=.0003),.0022)
    d=smin(d,ear(q),.006);return d
def ear(q):
    R=rot(0,.42,0)@rot(.12,0,0);e=ell(q,(.0800,1.7010,.0120),(.0060,.0300,.0170),R);c=ell(q,(.0855,1.7030,.0100),(.0050,.0200,.0100),R);return smax(e,-c,.004)
def eyes(p): return sph(sx(p),(.0315,1.7090,-.0845),.0136)
def ymask(p,o=.0045):
    """knitted mask that follows the face softly"""
    q=sx(p);d=skull(p,o);d=smin(d,cap(q,(.010,1.7285,-.0975),(.046,1.7315,-.0790),.0095+o,.0085+o),.026);d=smin(d,ell(q,(.044,1.690,-.0650),(.022+o,.015+o,.022+o)),.03);d=smax(d,-ell(q,(.0315,1.7085,-.112),(.0185,.0120,.0150)),.020);d=smin(d,nose(q,o*.9),.020);d=smin(d,ell(q,(0,1.643,-.100),(.024+o,.014+o,.010+o)),.02)
    return smin(d,ell(q,(.0785,1.7010,.0120),(.0075+o,.028+o,.018+o)),.022)
def hole2(q,c,h): return np.sqrt(((q[...,0]-c[0])/h[0])**2+((q[...,1]-c[1])/h[1])**2)
def cut_t1(p):
    """under zero inside the openings of the raider mask: two eyes and the mouth"""
    q=sx(p);qy=q[...,1]-.16*(q[...,0]-.032)+.16*np.maximum(.020-q[...,0],0);a=(np.sqrt(((q[...,0]-.0330)/.0225)**2+((qy-1.7080)/np.where(qy>1.7080,.0090,.0115))**2)-1)*.0100;b=(hole2(q,(0,1.6425),(.0285,.0105))-1)*.0105;f=q[...,2]+.045;return np.maximum(np.minimum(a,b),f)
def cut_ct(p):
    q=sx(p);y=q[...,1]-(1.7105-.10*np.maximum(q[...,0]-.03,0));return np.maximum(box2(q[...,0],y,.0665,.0165,.014),q[...,2]+.020)
def cut_low(p):
    """half mask: everything above the nose is open"""
    q=sx(p);y=q[...,1]-(1.6925+.004*np.cos(q[...,0]*40)-.12*np.maximum(q[...,0]-.045,0));return -y
def shell(f,p,th=.0045,cut=None,rim=.0022,lo=1.452):
    d=f(p);s=np.maximum(d,-(d+th))
    if cut is not None: c=cut(p);s=smax(s,-c,.003);s=smin(s,np.sqrt((d+th*.45)**2+(c-.0015)**2)-rim*1.25,.002)
    return smax(s,lo-p[...,1],.003)

# ---------------------------------------------------------------- scarf round the head and the neck
def wave(t,s=1.35): return (.5+.5*np.cos(t))**s
def wv(p,k,s): x,y,z=p[...,0],p[...,1],p[...,2];return np.sin(x*k*1.1+y*k*.7+s)*np.cos(z*k*.9-y*k*.5+s*2.1)+.5*np.sin(x*k*2.3-z*k*1.7+s*3.3)
def wrap_cut(p):
    """opening for the eyes, under zero inside"""
    x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];return np.maximum(box2(x,y-1.7175-.05*np.maximum(x-.05,0),.083,.0235,.014),z+.018)
def crease(t,a=.32):
    """uneven fold: steep on one side; t in turns"""
    f=t-np.floor(t);return np.where(f<a,f/a,(1-f)/(1-a))**1.5
def wrap(p):
    """the scarf on the head: cap with slanting folds, two rolls over the brow, cloth over the nose and the mouth"""
    x,y,z=p[...,0],p[...,1],p[...,2];n=wv(p,19,1.);m=wv(p,33,4.);up=np.clip((y-1.735)/.03,0,1);am=.55+.45*np.clip(m,-1,1)
    w=y+.50*x+.22*z+.012*n;f=crease(w/.034)*.0050*up*am+crease((y-.55*np.abs(x)+.55*z+.010*n)/.030+.3)*.0046*(1-up)*am
    top=.0085*np.clip((y-1.79)/.05,0,1);q=sx(p);d=smin(skull(p,.0110),ell(q,(.0785,1.7010,.0120),(.0125,.0385,.0290)),.02)-top-f
    d=smin(d,nose(q,.0085),.03);r=np.sqrt((skull(p,.0140))**2+(y-1.7610-.13*x-.05*z-.0035*n)**2)-.0145-.0030*crease((np.arctan2(x,-z)*.055+y*2.2+.004*m)/.020);r2=np.sqrt((skull(p,.0125))**2+(y-1.7870-.24*x-.02*z-.004*n)**2)-.0115-.002*crease((np.arctan2(x,-z)*.06-y*2)/.022);d=smin(d,smin(r,r2,.004),.008)
    kn=ell(p,(.012,1.745,.118),(.028,.019,.019))-.003*crease((x+y)/.014);d=smin(d,kn,.010);return d
def wrapped(p):
    d=wrap(p);c=wrap_cut(p);s=smax(np.maximum(d,-(d+.0085)),-c,.004);s=smin(s,np.sqrt((d+.0045)**2+(c-.003)**2)-.0046,.003);return smax(s,1.545-p[...,1],.01)
def drape_uv(p): x,y,z=p[...,0],p[...,1],p[...,2];return x,y
def ktip(p): x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];return np.where(z<.0,np.maximum(smax(x-(y-1.272)*.60,x-.112,.03),y-1.535),1.)
def kerchief(TRf):
    """the scarf on the neck and the chest; TRf - distance to the trunk"""
    def f(p):
        x,y,z=p[...,0],p[...,1],p[...,2];ax=np.abs(x);r=np.sqrt((x/1.05)**2+((z-.012)/1.02)**2);n=wv(p,14,2.);m=wv(p,24,6.);fr=np.clip(-z/.05,0,1);sk=np.clip((y-1.27)/.2,0,1);c=y-(6.5-2.*sk)*x*x*fr+.18*x*fr-(1-fr)*(.16*z)+.010*n;am=(.60+.40*np.clip(m,-1,1));fo=crease(c/.041+.15,.36)*.0135*am+.0030*crease((c+.012*m)/.0185,.4)
        ring=np.sqrt(np.maximum(r-.0835-.020*np.clip((1.545-y)/.06,0,1),0)**2+(np.maximum(np.abs(y-1.545+.14*z)-.032,0))**2)-.0165-fo*.85;ring=np.where(r<.0835,np.maximum(ring,.052-r),ring)
        td=TRf(p);reg=ktip(p)+.002*np.sin(y*70);b=smax(np.abs(td-.0165-.012*np.clip((y-1.30)/.14,0,1)-fo*.62*np.clip((y-1.285)/.06,0,1))-.0085,reg,.007)
        rb=np.maximum(ax-(y-1.392)*1.05,y-1.53);rb=np.where(z>.0,rb,1.);b2=smax(np.abs(td-.0165-fo*.40)-.0080,rb,.007);return smin(ring,smin(b,b2,.02),.028)
    return f
# ---------------------------------------------------------------- glasses, helmet, goggles, hats
def lens(q,o=0.):
    x,y,z=q[...,0],q[...,1],q[...,2];zc=-.1165+6.2*np.maximum(x-.012,0)**2*1.6;e=box2(x-.0350,y-1.7120+.06*(x-.035),.0275+o,.0185+o,.0135+o);return e,z-zc
def shades(p):
    """dark glasses: frame"""
    q=sx(p);x,y,z=q[...,0],q[...,1],q[...,2];e,h=lens(q);f=smax(np.maximum(e-.0028,-(e+.0012)),np.abs(h)-.0024,.0014);br=cap(q,(0,1.7175,-.1165),(.011,1.7155,-.1160),.0022);arm=box(q,(.0765,1.7165,-.040),(.0018,.0046,.052),R=rot(0,-.085,0),r=.0012);h2=cap(q,(.0605,1.7170,-.1000),(.0725,1.7168,-.0880),.0040,.0036);return smin(smin(f,br,.003),smin(arm,h2,.004),.003)
def glass(p): e,h=lens(sx(p));return smax(e,np.abs(h+.0004)-.0013,.001)
class Helmet:
    """combat helmet with ear cuts"""
    def __init__(s,o=0.,cut=1): s.o=o;s.cut=cut
    def dome(s,p,o=0.):
        q=sx(p);d=ell(q,(0,1.7560,.0125),(.1085+o,.1165+o,.1290+o));d=smin(d,ell(q,(0,1.735,.030),(.1080+o,.085+o,.1130+o)),.03);return d
    def low(s,p):
        """height of the edge"""
        x,z=np.abs(p[...,0]),p[...,2];f=1.7530;a=np.clip((z+.055)/.030,0,1);a=a*a*(3-2*a);return f-(.045 if s.cut else .062)*a-.018*np.clip((z-.02)/.06,0,1)
    def shell(s,p):
        d=s.dome(p);h=s.low(p)-p[...,1];r=smax(np.maximum(d,-(d+.0095)),h,.005);rim=np.sqrt(np.maximum(np.abs(d+.0045)-.0015,0)**2+(h+.002)**2)-.0052;brim=smax(s.dome(p,.010),np.maximum(np.abs(p[...,1]-1.7545-.22*(p[...,2]+.116))-.0026,p[...,2]+.094),.004);return smin(smin(r,rim,.003),brim,.008)
    def rails(s,p):
        q=sx(p);d=s.dome(p);x,y,z=q[...,0],q[...,1],q[...,2];r=smax(np.abs(d-.0035)-.0045,box2(z-.012,y-1.7400-.05*(z-.012),.0430,.0085,.004),.002);r=smax(r,-smax(np.abs(d-.009)-.004,box2(((z+.012)%.0145)-.00725,y-1.7400-.05*(z-.012),.0040,.0045,.001),.001),.001);m=smax(np.abs(d-.0035)-.0045,np.maximum(box2(x,y-1.800,.0190,.0190,.005),z),.002);m=smax(m,-smax(np.abs(d-.010)-.0045,np.maximum(box2(x,y-1.797,.0095,.0130,.002),z),.001),.001);return np.minimum(r,m)
    def pads(s,p):
        """covers over the ears"""
        q=sx(p);e=ell(q,(.0905,1.6960,.0110),(.0165,.0345,.0320));return smax(e,1.6-p[...,1],.004)
    def strap(s,p):
        q=sx(p);x,y,z=q[...,0],q[...,1],q[...,2];d=ymask(p,.0075);a=np.abs((z+.012)*.86+(y-1.665)*.51)-.0075;a=np.maximum(a,np.maximum(y-1.735,1.622-y));b=np.abs(y-1.618-.55*np.maximum(x-.018,0)-.0)-.0080;b=np.maximum(b,np.maximum(x-.075,z+.02));r=smax(np.abs(d-.001)-.0018,np.minimum(a,b),.001);cup=smax(np.abs(ymask(p,.010))-.0035,np.sqrt((x/.030)**2+((y-1.618)/.0160)**2)*.016-.016,.003);cup=np.where(z<-.04,cup,1.);return smin(r,cup,.002)
def goggles(p,c=(0,1.792,-.118),tilt=.42,o=0.,H_=None):
    """-> frame, lens, strap"""
    R=rot(-tilt,0,0);q=(p-V(*c))@R;x,y,z=q[...,0],q[...,1],q[...,2];zz=z-7.0*x*x;ax=np.abs(x);e=box2(x,y-.004*np.cos(x*42)+.010*np.exp(-(x/.013)**2)*(y<0),.0800,.0355,.022);fr=smax(e,np.abs(zz-.004)-.0170,.006);fr=smax(fr,-smax(e+.0095,np.abs(zz+.016)-.0085,.003),.003);ln=smax(e+.0085,np.abs(zz+.0085)-.0022,.001);return fr,ln
def gstrap(p,H_,y0=1.783,w=.0165,sl=.16):
    d=H_.dome(p);y=p[...,1]-y0+sl*(p[...,2]+.10)*1.;s=smax(np.abs(d-.0025)-.0022,np.abs(y)-w,.0015);return smax(s,-(p[...,2]+.088),.002)
