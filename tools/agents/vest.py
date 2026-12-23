"""Vests of the four main agents and the variations. A vest: list of (name, distance function)."""
from gear import *
def hole(x,y,yb,r):
    """over zero inside the opening for the neck"""
    yc=yb+r;return np.where(y<yc,r-np.sqrt(x*x+(y-yc)**2),r-np.abs(x))
class Vest1:
    """soft light vest of the raider"""
    o=.0125;th=.021
    def reg(s,p,g=0.):
        x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];yb=np.where(z<0,1.402,1.476);k=np.clip((z+.06)/.12,0,1);yb=1.398+.075*k;r=.076
        n=hole(x,y,yb,r);ya=1.262;ra=.095;xa=.1585+ra;arm=np.where(y<ya+ra,ra-np.sqrt((x-xa)**2+(y-ya-ra)**2),ra-np.abs(x-xa));arm=np.where(x>xa,np.where(y<ya+ra,ra-np.abs(y-ya-ra),ra),arm)
        return np.maximum(smax(smax(n,arm,.02),(1.046-y),.025),y-1.62)-g
    def body(s,p):
        d=VT(p);x,y=np.abs(p[...,0]),p[...,1];pad=.004*np.clip(1-(x/.13)**4,0,1)*np.clip((y-1.19)/.03,0,1)*np.clip((1.42-y)/.03,0,1);b=panel(d-pad,s.reg(p),s.o,s.th,.010)
        g=np.min([np.abs(y-1.189),np.maximum(np.abs(np.abs(p[...,0])-.074),1.19-y),],0)-.0011;return smax(b,-np.maximum(g,s.o+s.th-.0035-(d-pad)),.002)
    def edge(s,p): return bind(VT(p),s.reg(p,.0),s.o,s.th,.0075,.0030)
    def band(s,p):
        """belly band with two lids in front"""
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];o=s.o+s.th-.002;b=panel(d,np.abs(y-1.118)-.050,o,.0075,.004);f=panel(d,np.maximum(box2(x-.0880,y-1.120,.0560,.0455,.007),z+.02),o+.0055,.0068,.0035);return smin(b,f,.0012)
    def pads(s,p):
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];r=np.maximum(np.abs(x-.1165-.05*(y-1.45)*0)-.0305,1.432-y);r=smax(r,-hole(x,y,1.3,.0855)*-1.*0-1,.004);return panel(d,np.maximum(r,s.reg(p,-.006)),s.o+s.th-.003,.0095,.0045)
    def trim(s,p): d=VT(p);y=p[...,1];return panel(d,np.abs(y-1.0545)-.0085,s.o-.001,s.th+.004,.003)
    def parts(s):
        c=On(VT,0,1.312,s.o+s.th+.003,x=.075,tilt=.5);b1=On(VT,180,1.150,s.o+s.th+.004,x=.040,tilt=.4);b2=On(VT,180,1.150,s.o+s.th+.004,x=-.040,tilt=.4);h=On(VT,180,1.432,s.o+s.th,x=0,tilt=.6);s.fr=dict(c=c,b1=b1,b2=b2,h=h)
        bag=lambda p:pouch(c(p),.070,.052,.017,r=.005,flap=.42,lift=.003,belly=.002)
        bk=lambda p:np.minimum(pouch(b1(p),.062,.112,.024,r=.008,flap=.36,lift=.004),pouch(b2(p),.062,.112,.024,r=.008,flap=.36,lift=.004))
        def handle(p): q=h(p);x,y,z=q[...,0],q[...,1],q[...,2];zz=.018*np.clip(1-(x/.052)**4,0,1)+.0005;return smax(box2(y+.10*x*x*4,z-zz,.0115,.0028,.002),np.abs(x)-.058,.003)
        return [('vest',s.body),('edge',s.edge),('band',s.band),('pads',s.pads),('trim',s.trim),('bag',bag),('back',bk),('handle',handle)]
VB=((-.27,.98,-.29),(.27,1.60,.27))
class Vest2:
    """black assault vest: front zip, four magazine bags, webbing, back panel"""
    o=.0125;th=.017
    def reg(s,p,g=0.):
        x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];k=np.clip((z+.06)/.12,0,1);yb=1.396+.078*k;r=.076;n=hole(x,y,yb,r);ya=1.235;ra=.100;xa=.1625+ra;arm=np.where(y<ya+ra,ra-np.sqrt((x-xa)**2+(y-ya-ra)**2),ra-np.abs(x-xa));arm=np.where(x>xa,np.where(y<ya+ra,ra-np.abs(y-ya-ra),ra),arm);return np.maximum(smax(smax(n,arm,.02),(1.034-y),.025),y-1.62)-g
    def body(s,p):
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];b=panel(d,s.reg(p),s.o,s.th,.008);g=np.where(z<0,np.abs(x)-.0016,9.);b=smax(b,-np.maximum(g,s.o+s.th-.006-d),.002);zp=np.where(z<0,smax(np.abs(d-s.o-s.th-.0005)-.0016,np.abs(x)-.0048,.001),1.);return smin(b,np.where(s.reg(p,-.012)<0,zp,1.),.001)
    def edge(s,p): return bind(VT(p),s.reg(p,.0),s.o,s.th,.0065,.0026)
    def pads(s,p):
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];r=np.maximum(np.abs(x-.1200)-.0265,np.where(z<0,1.405-y,1.400-y));a=panel(d,np.maximum(r,s.reg(p,-.006)),s.o+s.th-.003,.0100,.004);st=panel(d,np.maximum(np.abs(x-.1200)-.0150,np.where(z<0,1.330-y,9)),s.o+s.th-.002,.0045,.0018);o=smin(a,st,.001)
        for yy in (1.452,1.478): o=smin(o,np.where(z<.02,panel(d,np.maximum(np.abs(x-.1200)-.0285,np.abs(y-yy)-.0055),s.o+s.th+.005,.0050,.0018),1.),.001)
        return o
    def web(s,p):
        """rows of webbing in front and on the back"""
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];o=None;t=.0010*np.cos(p[...,0]/.036*6.283)
        for yy in (1.250,1.288,1.326): e=np.maximum(np.abs(y-yy)-.0110,np.where(z<0,np.maximum(x-.128,.012-x),x-.135));e=panel(d,e,s.o+s.th-.001,.0036,.0012);o=e if o is None else np.minimum(o,e)
        return smax(o,s.reg(p,-.014),.002)
    def parts(s):
        F=lambda a,y,off=.003,tilt=.5,roll=0.,x=None:On(VT,a,y,s.o+s.th+off,tilt=tilt,roll=roll,x=x);s.m=[F(0,1.140,x=k*.0745,tilt=.35) for k in (-1.5,-.5,.5,1.5)];s.u=[F(0,1.288,x=k) for k in (-.095,-.045,.045,.095)];s.si=[F(k,1.130,tilt=.3) for k in (72,-72)];s.bk=F(180,1.352,tilt=.5);s.bl=[F(180,1.140,x=k,tilt=.4) for k in (-.075,.075)];s.ra=F(0,1.395,x=-.118,off=.004,tilt=.6)
        mg=lambda p:np.min([pouch(k(p),.068,.150,.036,r=.008,flap=.46,lift=.0045,belly=.005) for k in s.m],0)
        um=lambda p:np.min([pouch(k(p),.044,.060,.018,r=.005,flap=.45,lift=.003,belly=.002) for k in s.u],0)
        sd=lambda p:np.min([pouch(k(p),.088,.130,.040,r=.012,flap=.38,lift=.004,belly=.006) for k in s.si],0)
        bk=lambda p:pouch(s.bk(p),.140,.112,.036,r=.012,flap=.42,lift=.004,belly=.006)
        bl=lambda p:np.min([pouch(k(p),.115,.120,.026,r=.010,flap=.36,lift=.004,belly=.005) for k in s.bl],0)
        def rad(p): q=s.ra(p);b=rbox(q,(0,-.004,.0135),(.0235,.036,.0125),.004);a=cap(q,(-.013,.03,.012),(-.013,.105,.004),.0040,.0026);return np.minimum(smin(b,cap(q,(.011,.030,.013),(.011,.039,.013),.0055),.002),a)
        return [('vest',s.body),('edge',s.edge),('pads',s.pads),('web',s.web),('mag',mg),('um',um),('side',sd),('back',bk),('bl',bl),('radio',rad)]
class Vest3(Vest2):
    """dark olive vest: chest pockets, double bags at the belly, strap with a buckle, pack on the back"""
    th=.015
    def straps(s,p):
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];a=panel(d,np.where(z<0,np.maximum(np.abs(x-.1180-.10*np.maximum(1.42-y,0))-.0130,np.maximum(1.335-y,s.reg(p,-.004))),np.maximum(np.abs(x-.112)-.0145,np.maximum(1.12-y,s.reg(p,-.004)))),s.o+s.th+.001,.0040,.0016);o=a
        for yy in (1.372,1.424): o=smin(o,np.where(z<0,panel(d,np.maximum(box2(x-.1180-.10*np.maximum(1.42-y,0),y-yy,.0195,.0095,.003),-(box2(x-.1180-.10*np.maximum(1.42-y,0),y-yy,.0130,.0030,.001))),s.o+s.th+.004,.0060,.0018),1.),.001)
        return o
    def pads(s,p): d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];r=np.maximum(np.abs(x-.1180)-.0285,np.where(z<0,1.448-y,1.425-y));return panel(d,np.maximum(r,s.reg(p,-.006)),s.o+s.th-.003,.0085,.004)
    def belt(s,p):
        d=VT(p);y=p[...,1];b=panel(d,np.maximum(np.abs(y-1.105)-.0125,-.0-np.abs(p[...,0])*0-1),s.o+s.th,.0040,.0015);q=s.fb(p);k=smax(box2(q[...,0],q[...,1],.0290,.0205,.005),np.abs(q[...,2]-.006)-.0060,.002);k=smax(k,-smax(box2(np.abs(q[...,0])-.0165,q[...,1],.0040,.0130,.002),.0060-q[...,2],.001),.001);return b,k
    def parts(s):
        F=lambda a,y,off=.002,tilt=.5,roll=0.,x=None:On(VT,a,y,s.o+s.th+off,tilt=tilt,roll=roll,x=x);s.fb=F(0,1.105,off=.004,x=0,tilt=.3);s.ch=[F(0,1.296,x=k,tilt=.5) for k in (-.078,.078)];s.bg=[F(0,1.105,x=k*.082,tilt=.3) for k in (-1,1)];s.b2=[F(k,1.105,tilt=.3) for k in (58,-58)];s.pk=F(180,1.272,off=.002,x=0,tilt=.35);s.pt=[F(180,1.090,x=k,tilt=.3) for k in (-.085,.085)];s.ra=F(0,1.395,x=.118,off=.004,tilt=.6)
        ch=lambda p:np.min([pouch(k(p),.092,.088,.014,r=.005,flap=.36,lift=.003,belly=.003) for k in s.ch],0)
        bg=lambda p:np.min([pouch(k(p),.074,.118,.038,r=.008,flap=.38,lift=.004,belly=.005) for k in s.bg],0);b2=lambda p:np.min([pouch(k(p),.078,.108,.036,r=.008,flap=.38,lift=.004,belly=.005) for k in s.b2],0)
        def pack(p):
            q=s.pk(p);b=rbox(q,(0,0,.030),(.092,.128,.030),.022);f=pouch(q-V(0,-.040,.056),.132,.120,.026,r=.012,flap=.36,lift=.004,belly=.005);o=smin(b,f,.004)
            for x in (-.066,.066): o=smin(o,smax(np.abs(rbox(q,(0,0,.030),(.0935,.1295,.0315),.022))-.0016,np.maximum(np.abs(q[...,0]-x)-.0105,-q[...,2]),.001),.001)
            return smin(o,smax(box2(q[...,1]-.132,q[...,2]-.030,.004,.012,.002),np.abs(q[...,0])-.03,.002),.003)
        bt=lambda p:np.min([pouch(k(p),.098,.090,.030,r=.010,flap=.4,lift=.004) for k in s.pt],0)
        def rad(p): q=s.ra(p);b=rbox(q,(0,-.004,.0135),(.0235,.036,.0125),.004);return np.minimum(smin(b,cap(q,(-.011,.030,.013),(-.011,.039,.013),.0055),.002),cap(q,(.013,.03,.012),(.013,.105,.004),.0040,.0026))
        return [('vest',s.body),('edge',s.edge),('pads',s.pads),('straps',s.straps),('web',s.web),('chest',ch),('bag',bg),('bag2',b2),('belt',lambda p:s.belt(p)[0]),('buckle',lambda p:s.belt(p)[1]),('pack',pack),('low',bt)]

