"""The other ten agents: the same parts, each with his own clothes and things. python3 agent2.py a12 -> hi_a12.npz, a_a12.jpg"""
import sys,time,numpy as np
from agent import *;import agent as A0;import head2 as H2
look3=A0.look
class Rig:
    """chest rig: a belt of magazine bags on the straps"""
    o=.0105;th=.006
    def band(s,p): x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];a=np.arctan2(x,-z);return smax(np.abs(y-1.158-.02*np.clip(a-1.2,0,1))-.075+.045*np.clip((a-1.15)/.6,0,1),(a-2.2)*.15,.01)
    def reg(s,p,g=0.): return np.minimum(s.band(p),hreg(p))-g
    def body(s,p): b=panel(VT(p),s.band(p),s.o,s.th,.003);a=np.arctan2(np.abs(p[...,0]),-p[...,2]);w=panel(VT(p),np.maximum(np.abs(p[...,1]-1.176)-.0125,2.0-a),s.o,.0042,.0016);return smin(b,w,.002)
    def parts(s):
        F=lambda x,y=1.155,off=.002:On(VT,0,y,s.o+s.th+off,x=x,tilt=.35);s.m=[F(k*.0725) for k in (-1.5,-.5,.5,1.5)];s.si=[On(VT,a,1.165,s.o+s.th+.002,tilt=.3) for a in (86,-86)]
        return [('rig',s.body),('strap',harness),('buckle',hbuckle),('mag',lambda p:np.min([pouch(k(p),.066,.138,.034,r=.008,flap=.40,lift=.0045,belly=.005) for k in s.m],0)),('side',lambda p:np.min([pouch(k(p),.082,.100,.036,r=.011,flap=.40,lift=.004,belly=.006) for k in s.si],0))]
class VestH(Vest2):
    """heavy armour: chest and back plates, belly in three belts, groin flap"""
    o=.0130;th=.026
    def reg(s,p,g=0.): return Vest2.reg(s,p,g)
    def seg(s,p):
        y=p[...,1];return np.minimum.reduce([smax(1.206-y,-9.,.001),*(np.abs(y-c)-.0245 for c in (1.176,1.120,1.064))])
    def body(s,p): d=VT(p);r=s.reg(p);return panel(d,smax(r,s.seg(p),.004),s.o,s.th,.010)
    def edge(s,p): return panel(VT(p),s.reg(p,.004),s.o-.001,s.th*.62,.006)
    def plate(s,p):
        d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];f=smax(box2(x,y-1.302,.112,.080,.030),(x-.060)*.7+(y-1.362)*.7,.012);r=np.where(z<0,f,smax(box2(x,y-1.330,.120,.092,.030),(x-.070)*.7+(y-1.402)*.7,.012));o=panel(d,r,s.o+s.th-.004,.0165,.007);g=np.where(z<0,np.maximum(np.abs(y-1.268)-.0012,x-.09),9.);return smax(o,-np.maximum(g,s.o+s.th+.009-d),.002)
    def groin(s,p): d=HP(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];r=smax(np.maximum(y-.985,.800+3.2*x*x-y),x-.070+.10*np.maximum(.95-y,0),.018);r=np.where(z<.0,r,9.);a=panel(d-.35*np.maximum(.93-y,0)*0,r,.0290,.0140,.006);return smax(a,-np.maximum(np.minimum(np.abs(y-.925)-.0014,np.abs(y-.870)-.0014),.0375-d),.002)
    def pads(s,p): d=VT(p);x,y,z=np.abs(p[...,0]),p[...,1],p[...,2];r=np.maximum(np.abs(x-.1200)-.0290,np.where(z<0,1.418-y,1.430-y));return panel(d,np.maximum(r,s.reg(p,-.004)),s.o+s.th-.004,.0125,.005)
    def parts(s):
        F=lambda a,y,off=.003,tilt=.3,x=None:On(VT,a,y,s.o+s.th+off,tilt=tilt,x=x);s.m=[F(0,1.112,x=k) for k in (-.084,-.0,.084)];s.ra=F(0,1.400,x=.118,off=.010,tilt=.6)
        rad=lambda p:(lambda q:np.minimum(smin(rbox(q,(0,-.004,.0135),(.0235,.036,.0125),.004),cap(q,(-.011,.030,.013),(-.011,.039,.013),.0055),.002),cap(q,(.013,.03,.012),(.013,.105,.004),.0040,.0026)))(s.ra(p))
        return [('vest',s.body),('edge',s.edge),('plate',s.plate),('groin',s.groin),('pads',s.pads),('mag',lambda p:np.min([pouch(k(p),.072,.128,.036,r=.009,flap=.42,lift=.0045,belly=.005) for k in s.m],0)),('radio',rad)]
class Thigh:
    """hard plate on the front of the thigh"""
    def __init__(s,sd,y=.672,o=.0165): s.sd=sd;s.at=legat(sd,12*sd if 0 else 8,y,o,tilt=.4)
    def loc(s,p): q=s.at(p);x,y,z=q[...,0],q[...,1],q[...,2];return x,y,z+x*x*4.4
    def __call__(s,p):
        x,y,z=s.loc(p);e=smax(box2(x,y,.066,.088,.024),(np.abs(x)-.040)*.7+(np.abs(y)-.070)*.7,.01);a=smax(e,np.abs(z-.0035)-.0045,.004);b=smax(smax(box2(x,y-.004,.050,.066,.016),(np.abs(x)-.030)*.7+(np.abs(y)-.052)*.7,.008),np.abs(z-.0100)-.0050,.004);return smax(smin(a,b,.002),-np.maximum(np.abs(y+.012)-.0012,.0125-z),.0015)
def add(m,L,h=.0033,skip=(),pre='v_',box=VB):
    for n,f in L:
        if n not in skip: m.add(pre+n,f,*box,h)
def buckle_(m,o=.0245,big=True):
    k=On(HP,0,1.003,o,x=0,tilt=.3);m.at('buckle',k,.06,(lambda p:smax(rbox(k(p),(0,0,.006),(.031,.0255,.0065),.005),-smax(box2(np.abs(k(p)[...,0])-.017,k(p)[...,1],.004,.015,.002),.007-k(p)[...,2],.001),.001)) if big else (lambda p:buckle(k(p),.056,.042,.0065)),h=.002)
def pous(m,L,o=.022):
    for i,(a,w,h_,y,dp) in enumerate(L): q=On(HP,a,y,o,tilt=.2);m.at(f'pou{i}',q,.09,lambda p,q=q,w=w,h_=h_,dp=dp:pouch(q(p),w,h_,dp,r=.009,flap=.42))
PO1=((-75,.070,.090,.995,.034),(-118,.078,.080,1.0,.034),(118,.078,.080,1.0,.034));PO2=((-88,.070,.098,.992,.034),(-140,.086,.088,.995,.036),(148,.062,.078,1.0,.030))
HB2=((-.150,1.56,-.20),(.150,1.92,.18))
def helmet(m,h,rails=True,ears=True,chin=True):
    m.add('helmet',h.shell,*HB2,.0026)
    if rails: m.add('rails',h.rails,*HB2,.0024)
    if ears: m.add('ears',h.pads,(-.13,1.64,-.05),(.13,1.75,.06),.0026)
    if chin: m.add('chin',h.strap,(-.11,1.58,-.15),(.11,1.76,.06),.0022)
def gogg(m,y=1.7110,z=-.1150,tilt=.02,sk=lambda p:H.skull(p,.0135)):
    c=(0,y,z);b=((-.12,y-.06,-.19),(.12,y+.06,.0));m.add('goggles',lambda p:H.goggles(p,c,tilt)[0],*b,.0024);m.add('lens',lambda p:H.goggles(p,c,tilt)[1],*b,.0020)
    m.add('gstrap',lambda p:smax(smax(np.abs(smin(sk(p),ell(H.sx(p),(.0785,1.7010,.0120),(.0125,.0330,.0220)),.02))-.0022,np.abs(p[...,1]-y-.10*(p[...,2]+.08))-.0130,.0015),-(p[...,2]+.074),.002),(-.13,y-.03,-.10),(.13,y+.06,.16),.0026)
def lowmask(m): m.add('mask',lambda p:H.shell(H.ymask,p,cut=H.cut_low),*HB,.0026)
def eyemask(m): m.add('mask',lambda p:H.shell(H.ymask,p,cut=H.cut_ct),*HB,.0026)
def tdisp(a):
    an=np.arctan2(a[:,1],a[:,0]);y=a[:,2];w=an-1.72;h=pocket(w*.108,y-.690,.150,.185,.27);b=(an-2.50);b=pocket(b*.125,y-.862,.125,.120,.33,th=.0032,lf=.0026)*(y>.7);return np.maximum(h,b)
def jdisp(a): an=np.arctan2(a[:,1],a[:,0]);y=a[:,2];return pocket((an-2.42)*.125,y-.868,.135,.140,0.02,th=.0022,lf=0.,r=.012)*(y>.7)
def strapp(sd,ys,lim=.0145):
    """straps press the cloth to the leg"""
    return (lambda p:BD.leg[sd](p),lambda p:np.maximum(np.min([np.abs(p[...,1]-y-(.06*(p[...,0]*sd-.11) if y>.6 else 0))-.0125 for y in ys],0),-p[...,0]*sd+.004),lim)
def padp(sd,y=.480,lim=.0165): return (lambda p:BD.leg[sd](p),lambda p:np.maximum(box2((p[...,0]-KN[0]*sd),p[...,1]-y,.060,.070,.03),p[...,2]+.01),lim)
HSP=[strapp(1,(.745,.660))];KNP=[f(s) for s in (1,-1) for f in (lambda s:strapp(s,(.533,.425)),padp)]
def trous(m,pn='t',disp=tdisp,bh=.17,push=[]): V_,F,a=pants(pn,push,disp=disp);V_=outof(V_,F,lambda p:B.solid(p));m.cloth('pants',V_,F,a,'l')
def sdisp(a):
    an=np.arctan2(a[:,1],a[:,0]);u=np.abs(an)*.150;b=a[:,3]<.5;f=np.abs(an)<1.5;h=pocket(u-.080,a[:,2]-1.300,.098,.112,.36,th=.0026,lf=.0030)*b*f;return h+.0018*SS(.0165,.0150,np.abs(an)*.150)*b
def ldisp(a): w=a[:,3]>.5;an=np.arctan2(a[:,6],a[:,5]);u=(np.abs(an)-1.35)*.07;return pocket(u,a[:,4]-.135,.086,.105,.30,th=.0028,lf=.0026)*w*(a[:,4]<.24)
def rolled(m,t0,w):
    for s in (1,-1): e=mx(EL,s);m.add(f'cuff{s}',Cuff(s,UA*t0,w),e-.16,e+.16,.0028,'a');m.add(f'arm{s}',lambda p,s=s:BD.armf(p,s),e-V(.12,.12,.27),e+V(.12,.16,.12),.004,'a')
def knees(m):
    for s in (1,-1):
        k=Pad(s,o=.0175);m.at(f'pad{s}',k.at,.115,k.soft,h=.0026,grp='l');m.at(f'cup{s}',k.at,.115,k.hard,h=.0024,grp='l')
        for i,yy in enumerate((.533,.425)): b=Band(s,yy,.024,o=.016,th=.0035);c=np.array([KN[0]*s,yy,0]);m.add(f'kstrap{i}{s}',b,c-V(.12,.03,.12),c+V(.12,.03,.13),.003,'l')
def head(m,eyes=True): m.add('face',H.face,*HB,.0026);eyes and m.add('eyes',H.eyes,(-.05,1.69,-.105),(.05,1.73,-.06),.0015)
JC=dict(y1=1.572,op=30.,drop=.045,tip=.066,r0=.0690,fl=.50,tilt=.26)
def hband(h): return lambda p:smax(np.abs(h.dome(p)-.0022)-.0020,np.abs(p[...,1]-1.7790+.12*(p[...,2]+.1))-.0085,.0015)
# ================================================================ falcon, ghost, the polar man, commander, trooper: government side
def a0():
    m=M('a0');v=Vest2();add(m,v.parts());uniform(m,v);lowmask(m);h=H.Helmet();helmet(m,h,ears=False);gogg(m);belt(m,loops=None,hh=.0245,o=.0175,th=.007);buckle_(m);pous(m,PO1);holster(m);m.run()
def a1():
    m=M('a1');v=Vest3();add(m,v.parts(),skip=('pack',));uniform(m,v);eyemask(m);h=H.Helmet();helmet(m,h);m.add('nvg',H2.nvg,(-.08,1.77,-.24),(.08,1.95,-.08),.0024);m.add('nvlens',H2.nvlens,(-.08,1.88,-.23),(.08,1.94,-.15),.0018)
    k=H2.Pack(o=.030,y=1.285,w=.235,h=.310,d=.100,roll=False);add(m,k.parts(),.0034,pre='',box=((-.22,1.02,.04),(.22,1.55,.36)));belt(m,loops=None,hh=.0245,o=.0175,th=.007);buckle_(m,big=False);pous(m,PO1[:1]);holster(m);m.run()
def a4():
    m=M('a4');v=Vest3();add(m,v.parts());uniform(m,v);lowmask(m);m.add('hat',H2.fur,(-.16,1.57,-.18),(.16,1.92,.18),.0026);gogg(m,z=-.1160);belt(m,loops=None,hh=.0245,o=.0175,th=.007);buckle_(m);pous(m,PO1);m.run()
def a5():
    m=M('a5');v=Vest2();add(m,v.parts(),skip=('um',));uniform(m,v,knee=False);m.add('hat',H2.beret,(-.16,1.70,-.17),(.18,1.88,.17),.0026);m.add('badge',H2.badge,(-.07,1.76,-.12),(-.02,1.82,-.07),.0014);m.add('headset',H2.headset,(-.12,1.62,-.06),(.12,1.90,.10),.0024);m.add('mic',H2.mic,(-.11,1.62,-.13),(-.005,1.70,.0),.0014);m.add('beard',H2.beard,(-.11,1.58,-.15),(.11,1.73,.05),.0022)
    belt(m,loops=None,hh=.0245,o=.0175,th=.007);buckle_(m,big=False);pous(m,PO1);holster(m);m.run()
def a12():
    m=M('a12');v=Vest2();add(m,v.parts(),skip=('um','back'));uniform(m,v,pl=False,knee=False);h=H.Helmet();helmet(m,h,rails=False,ears=False);m.add('hband',hband(h),*HB2,.0024);belt(m,loops=None,hh=.0245,o=.0175,th=.007);buckle_(m);pous(m,PO1);holster(m);m.run()
# ================================================================ jackal, viper, caiman, rock, scout: the other side
def a2():
    m=M('a2');head(m);m.add('wrap',H.wrapped,(-.14,1.50,-.18),(.14,1.89,.16),.0024);m.add('scarf',H.kerchief(TR),(-.19,1.24,-.24),(.19,1.63,.20),.0026);hands(m,.95);boot(m);rolled(m,.92,.062);belt(m,th=.005,o=.0165);buckle_(m,.0215,False);pous(m,PO2,.019)
    b=H2.Bando();m.add('bando',b.belt,(-.24,1.00,-.24),(.24,1.62,.24),.0030);m.add('shell',b.shells,(-.2,1.06,-.24),(.2,1.48,.02),.0017);q=On(HP,-172,.975,.020,tilt=.2);m.at('flask',q,.09,lambda p:np.minimum(smax(ell(q(p),(0,-.012,.028),(.060,.068,.034)),-q(p)[...,2],.006),cyl(q(p),(0,.052,.028),(0,.076,.028),.013,.003)))
    trous(m);V_,F,a=shirt('t2',[(VT,lambda p:np.maximum(np.abs(b.uv(p)[0])-.036,1.03-p[...,1]),.0110),(TR,H.ktip,.010)],sdisp);m.cloth('shirt',V_,F,a,'s');m.run()
def a3():
    m=M('a3');v=Vest1();add(m,v.parts(),.0034);m.add('collar',Collar(),(-.13,1.42,-.13),(.13,1.61,.16),.0024);head(m,False);m.add('beard',H2.beard,(-.11,1.58,-.15),(.11,1.73,.05),.0022);m.add('hat',H2.cap_,(-.13,1.70,-.20),(.13,1.88,.15),.0022);m.add('shades',H.shades,(-.10,1.66,-.14),(.10,1.76,.04),.0015);m.add('glass',H.glass,(-.08,1.66,-.13),(.08,1.76,-.05),.0014)
    hands(m,.95);boot(m);rolled(m,.80,.052);under(m);belt(m);buckle_(m,.0225,False);pous(m,PO2[1:],.019);holster(m);trous(m,'jn',jdisp,push=HSP);V_,F,a=shirt('t1',[(VT,lambda p:v.reg(p),.011)]);m.cloth('shirt',V_,F,a,'s');m.run()
def a6():
    m=M('a6');v=Vest3();add(m,v.parts(),skip=('pack',));m.add('collar',Collar(),(-.13,1.42,-.13),(.13,1.61,.16),.0024);head(m);m.add('hat',H2.boonie,(-.18,1.70,-.18),(.18,1.88,.19),.0026);hands(m,.95);boot(m);rolled(m,.80,.052);under(m);knees(m);belt(m);buckle_(m,.0225,False);pous(m,PO1[:1]);holster(m)
    k=H2.Pack(o=.030,y=1.270,w=.225,h=.270,d=.090,roll=True);add(m,k.parts(),.0034,pre='',box=((-.22,1.02,.04),(.22,1.60,.36)));trous(m,push=HSP+KNP);V_,F,a=shirt('t1',[(VT,lambda p:v.reg(p),.011)]);m.cloth('shirt',V_,F,a,'s');m.run()
def a7():
    m=M('a7');v=VestH();add(m,v.parts());uniform(m,v,push=[strapp(s,(.735,.620)) for s in (1,-1)]);eyemask(m);h=H2.Heavy();m.add('helmet',h.shell,(-.16,1.56,-.20),(.16,1.94,.19),.0028);m.add('visor',lambda p:h.visor(p)[0],(-.15,1.56,-.20),(.15,1.82,.03),.0022);m.add('frame',h.frame,(-.16,1.56,-.20),(.16,1.83,.04),.0024);m.add('gorget',H2.gorget,(-.14,1.45,-.14),(.14,1.64,.16),.0030)
    for s in (1,-1):
        S=mx(SH,s);m.add(f'spad{s}',lambda p,s=s:H2.spad(p,s),S-.17,S+.17,.0032,'s');t=Thigh(s);m.at(f'thigh{s}',t.at,.13,t,h=.0028,grp='l')
        for i,yy in enumerate((.735,.620)): b=Band(s,yy,.024,o=.0155,th=.0035);c=np.array([HIP[0]*s,yy,0]);m.add(f'tstrap{i}{s}',b,c-V(.15,.03,.15),c+V(.15,.03,.15),.003,'l')
    belt(m,loops=None,hh=.0245,o=.0175,th=.007);pous(m,((-118,.078,.080,1.0,.034),(118,.078,.080,1.0,.034)));m.run()
def a13():
    m=M('a13');v=Rig();add(m,v.parts());under(m);m.add('collar',Collar(**JC),(-.14,1.42,-.14),(.14,1.63,.17),.0024);head(m);lowmask(m);m.add('hat',H2.beanie,*HB2,.0026);hands(m,None);boot(m);belt(m);buckle_(m,.0225,False);pous(m,PO2[1:],.019);holster(m);trous(m,push=HSP)
    V_,F,a=shirt('long',[(VT,lambda p:v.reg(p)-.002,.0100)],ldisp);m.cloth('shirt',V_,F,a,'s');m.run()
if __name__=='__main__':
    C=A0.COL
    for k,c in dict(hat=(.4,.36,.3),badge=(.8,.7,.3),headset=(.12,.12,.12),mic=(.1,.1,.1),beard=(.16,.11,.08),nvg=(.15,.15,.15),nvlens=(.2,.5,.3),pk_body=(.34,.33,.24),pk_strap=(.2,.2,.15),pk_roll=(.42,.40,.30),pk_tie=(.2,.2,.15),bando=(.30,.19,.11),shell=(.6,.15,.1),flask=(.3,.3,.2),visor=(.1,.11,.13),frame=(.08,.08,.08),gorget=(.2,.2,.2),spad=(.24,.25,.26),thigh=(.24,.25,.26),tstrap=(.1,.1,.1),hband=(.2,.2,.2),kstrap=(.12,.12,.12),v_rig=(.27,.25,.17),v_strap=(.27,.25,.17),v_mag=(.3,.28,.2),v_side=(.3,.28,.2),v_plate=(.24,.25,.26),v_groin=(.2,.2,.2),plate=(.1,.1,.1),v_web=(.2,.19,.16),v_pack=(.25,.24,.19),v_bag=(.25,.24,.19),v_low=(.25,.24,.19),v_chest=(.25,.24,.19),v_bag2=(.25,.24,.19),v_um=(.2,.2,.2),v_bl=(.2,.2,.2),v_radio=(.1,.1,.1),v_belt=(.15,.15,.12)).items(): C[k]=c
    for n in sys.argv[1:]: globals()[n]();t=time.time();print(A0.look(n,f'a_{n}.jpg'),'%.1f s'%(time.time()-t))
