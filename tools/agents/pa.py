"""Paint for the agents. Every part gives colour (sRGB 0..1), gloss and relief in metres."""
import numpy as np,sys,time,os,cv2
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(1,os.path.join(HERE,'../sk'))
from pt import fbm,rid,vor,ss,hx,mix,ramp
from sdf import V as VV,f32
from gear import *;from vest import *
from body import _u,_f
from PIL import Image
import head as H,hand as Q,boots as B
class X:
    """dots of one part"""
    def __init__(s,d,k):
        for n in ('P','N','Nl','A','ao','a2','cv'): setattr(s,n,d[n][k])
        s.n=len(s.P);s.x,s.y,s.z=s.P.T;s.s=np.where(s.x>0,1.,-1.).astype(f32)
        if s.A.any(): s.a=np.arctan2(s.A[:,1],s.A[:,0])
    def f(s,q,seed=0,o=4,g=.5): return fbm(s.P,q,seed,o,g)
def col(px,c): return np.tile(hx(c)[None],(px.n,1)).astype(f32)
def mul(C,k): k=np.asarray(k,f32);return C*(k[:,None] if k.ndim else k)
def dash(t,step=.0046,on=.62): return ss(.0,.12,.5*on-np.abs((t/step)%1-.5)+.06)
def stitch(C,Hh,d,t,c=None,w=.00075,step=.0046,k=.85,al=None):
    """thread along the line d=0, t runs along it"""
    m=np.exp(-(d/w)**2)*dash(t,step);m=m*k if al is None else m*k*al;g=np.exp(-(d/(w*2.6))**2);g=g if al is None else g*al;C=mul(C,1-.30*g*(1-m));C=mix(C,hx(c) if c is not None else np.clip(C*1.5+.05,0,1),m);Hh+=.0004*m-.0005*g;return C
def groove(C,Hh,d,w=.0012,k=.45,h=.0008,al=None):
    g=np.exp(-(d/w)**2)*(1 if al is None else al);Hh-=h*g;return mul(C,1-k*g)
def fabric(px,c,seed=0,var=.10,grain=.05,wv=1.,wear=.35,fold=.35,hue=.02,gl=.18):
    """plain cloth: spots, threads, rubbed ridges, dark folds"""
    a=px.f(7,seed,4)-.5;b=px.f(38,seed+5,3)-.5;g=px.f(620,seed+9,2)-.5;s=px.f(150,seed+13,2)-.5;C=col(px,c);C=mul(C,1+var*a*2.2+var*.8*b+grain*g*2+grain*s);C+=np.stack([a,b*0,-a],1).astype(f32)*hue
    r=ss(25,150,px.cv+b*60)*wear;C=mix(C,np.clip(C*1.32+.035,0,1),r);C=mul(C,1-fold*ss(-15,-160,px.cv+b*40));Hh=(g*.00022+s*.00012)*wv;return np.clip(C,0,1),np.full(px.n,gl,f32)+b*.05,Hh.astype(f32)
def nylon(px,c,seed=0,u=None,step=.0016,gl=.26,**k):
    C,G,Hh=fabric(px,c,seed,var=.06,grain=.05,fold=.25,hue=.006,**k)
    if u is not None: w=np.cos(u/step*2*np.pi);C=mul(C,1+.07*w);Hh+=.00012*w
    G[:]=gl;return C,G,Hh
def dirt(px,C,c,k,y0,y1,seed=70):
    """dust that climbs from the ground"""
    n=px.f(11,seed,4);m=ss(y1,y0,px.y+(n-.5)*(y1-y0)*.9)*k*(.55+.9*(n-.3));return mix(C,hx(c),np.clip(m,0,1))
def splash(px,C,c,k,f=14,t=.60,seed=80): n=px.f(f,seed,5,.55);return mix(C,hx(c),ss(t,t+.13,n)*k)
def skin(px,c=(.70,.485,.38),seed=0,hair=.0):
    a=px.f(16,seed,4)-.5;b=px.f(90,seed+3,3)-.5;g=px.f(800,seed+4,2)-.5;C=col(px,c);C=mul(C,1+.12*a+.10*b+.07*g);C[:,0]*=1+.05*a;C[:,2]*=1-.10*a;C=mix(C,hx((.62,.33,.26)),np.clip(.18*ss(.5,.75,px.f(30,seed+8,3)),0,1));C=mul(C,1-.22*ss(-20,-180,px.cv));
    if hair: h=rid(px.P*np.array([1,.35,.6],f32),420,seed+11,2,.5);C=mix(C,hx((.22,.15,.11)),ss(.80,.97,h)*hair)
    return np.clip(C,0,1),np.full(px.n,.36,f32)+b*.12,(b*.00025+g*.0001).astype(f32)
def leather(px,c,seed=0,gl=.42,wear=.6,worn=None):
    a=px.f(12,seed,4)-.5;v=vor(px.P,330,seed+2);cr=ss(.10,.0,v[:,1]-v[:,0]);C=col(px,c);C=mul(C,1+.22*a-.16*cr);r=ss(40,190,px.cv+a*120)*wear;C=mix(C,hx(worn) if worn is not None else np.clip(C*1.6+.06,0,1),r);C=mul(C,1-.3*ss(-20,-170,px.cv));return np.clip(C,0,1),np.clip(gl+a*.2-r*.12,0,1).astype(f32),(-.00018*cr+.0002*a).astype(f32)
def rubber(px,c,seed=0,gl=.22):
    a=px.f(20,seed,4)-.5;g=px.f(500,seed+1,2)-.5;C=mul(col(px,c),1+.18*a+.08*g);C=mix(C,np.clip(C*1.5+.05,0,1),ss(50,200,px.cv+a*80)*.5);return np.clip(C,0,1),np.full(px.n,gl,f32)+a*.1,(g*.00015).astype(f32)
def hard(px,c,seed=0,gl=.45,chip=(.55,.54,.5),wear=.55):
    a=px.f(14,seed,4)-.5;s=px.f(210,seed+2,3);C=mul(col(px,c),1+.12*a+.05*(s-.5));r=ss(70,220,px.cv+a*140)*ss(.42,.6,s)*wear;C=mix(C,hx(chip),r);sc=rid(px.P*np.array([1,.25,1],f32),260,seed+5,2);C=mix(C,np.clip(C*1.5+.05,0,1),ss(.93,.985,sc)*ss(.5,.62,px.f(24,seed+7,3))*.5);return np.clip(C,0,1),np.clip(gl+a*.18-.1*r,0,1).astype(f32),(-.0002*r).astype(f32)
def eye(px,c=(.30,.18,.09)):
    ex=np.abs(px.x)-.0315;ey=px.y-1.7085;r=np.hypot(ex,ey);C=col(px,(.80,.77,.73));C=mix(C,hx((.72,.42,.36)),ss(.006,.013,np.abs(ex))*.45);i=ss(.0062,.0056,r);a=np.arctan2(ey,ex);C=mix(C,mul(col(px,c),.75+.6*(r/.006)+.25*np.sin(a*23)),i);C=mix(C,hx((.04,.025,.02)),ss(.0062,.0050,r)*(1-ss(.0050,.0042,r))*.8);C=mix(C,hx((.01,.01,.01)),ss(.0030,.0025,r));C=mix(C,hx((1,1,1)),ss(.0016,.0009,np.hypot(ex-.0016*px.s,ey-.0018))*.9);C=mul(C,1-.55*ss(.0005,.0060,ey));return C,np.full(px.n,.85,f32),np.zeros(px.n,f32)
def face(px,c=(.71,.50,.40),brow=(.13,.09,.06),stub=.25,seed=3,beard=None):
    C,G,Hh=skin(px,c,seed);x=np.abs(px.x);y=px.y;f=ss(-.02,-.05,px.z)
    C=mix(C,hx((.60,.30,.27)),f*np.exp(-((x-.040)/.018)**2-((y-1.690)/.016)**2)*.35);C=mix(C,hx((.66,.33,.29)),f*np.exp(-(x/.012)**2-((y-1.682)/.012)**2)*.4)
    lp=ss(1.15,.75,np.sqrt((x/.0245)**2+((y-1.6430)/.0095)**2))*f;C=mix(C,hx((.54,.32,.27)),lp*.6);C=groove(C,Hh,np.where(x<.024,y-1.6430,9),.0009,.6*1.,.0004);G+=lp*.15
    e=np.hypot((x-.0315)/1.55,y-1.7090);C=mul(C,1-.38*np.exp(-((e-.0085)/.0045)**2)*f);C=mix(C,hx((.07,.05,.04)),f*np.exp(-((y-1.7090-.0052*np.sqrt(np.clip(1-((x-.0315)/.0145)**2,0,1)))/.0011)**2)*(np.abs(x-.0315)<.0145)*.85)
    b=box2(x-.0325,y-1.7315-.12*(x-.0325)*(x<.036)+.35*np.maximum(x-.040,0),.0195,.0036,.003);h=rid(px.P*np.array([.7,1.5,.7],f32),330,5,2);C=mix(C,hx(brow),ss(.0012,-.0012,b+(h-.75)*.004)*f*.88)
    if stub: s=ss(1.668,1.655,y+.18*np.maximum(x-.03,0)*-1)*ss(1.585,1.61,y)*ss(.03,-.01,px.z);C=mix(C,hx((.17,.14,.12)),s*stub*(.55+.9*px.f(700,31,2)))
    return np.clip(C,0,1),G,Hh
def knit(px,c,seed=0,ribs=104,rows=.0046,dp=.85):
    """ribbed knitted mask"""
    a=np.arctan2(px.x,-(px.z-.010));n=px.f(26,seed,4)-.5;w=a*ribs+n*.8;r=np.cos(w);v=np.cos((px.y/rows+np.abs(((w/np.pi)%2)-1)*.55)*2*np.pi);top=ss(1.822,1.800,px.y);C,G,Hh=fabric(px,c,seed,var=.13,grain=.06,fold=.25,wear=.25,gl=.08);C=mul(C,1+(.26*r+.07*v)*dp*top);Hh+=(.00055*r+.00012*v)*top;return np.clip(C,0,1),G,Hh
def plaid(u,v,base=(.735,.605,.500),band=(.500,.330,.270),line=(.33,.20,.17),light=(.86,.77,.66),p=.046):
    """checked cloth: bands both ways, thin lines, twill"""
    def st(t): q=(t/p)%1;b=ss(.03,.05,q)*ss(.45,.43,q);l=ss(.012,.006,np.abs(q-.66));l2=ss(.012,.006,np.abs(q-.80));w=ss(.014,.008,np.abs(q-.24));return b,l,l2,w
    tw=.5+.5*np.sign(np.sin((u+v)/.0019*2*np.pi)+.0);C=np.tile(hx(base)[None],(len(u),1)).astype(f32)
    for k,t in enumerate((u,v)): b,l,l2,w=st(t);m=.50+.16*(tw if k else 1-tw);C=mix(C,hx(band),b*m);C=mix(C,hx(line),l*(m+.1));C=mix(C,hx(line),l2*(m-.12));C=mix(C,hx(light),w*m)
    return C
def webbing(px,c,u,v,seed=0,gl=.24,ed=None):
    """strap: u across, v along; ribs along the strap"""
    C,G,Hh=nylon(px,c,seed);r=np.cos(u/.0021*2*np.pi);C=mul(C,1+.10*r);Hh+=.00022*r
    if ed: d=np.abs(np.abs(u)-ed);C=stitch(C,Hh,d,v)
    G[:]=gl;return np.clip(C,0,1),G,Hh
def bagpaint(px,q,w,h,d,c,seed=0,flap=.4,snap=(.36,.34,.28),gl=.24,thr=None,mat=None):
    """bag of cloth seen in its own frame"""
    x,y,z=q[:,0],q[:,1],q[:,2];C,G,Hh=(mat or nylon)(px,c,seed,wear=.8);e=np.minimum(w/2-np.abs(x),h/2-np.abs(y));fr=z>d*.55;C=stitch(C,Hh,np.where(fr,e-.0045,9),x+y,thr)
    if flap: fy=h/2-h*flap;C=stitch(C,Hh,np.where(fr&(y>fy-.001),y-fy-.0045,9),x,thr);C=mul(C,1-.35*np.exp(-((y-fy+.0025)/.0022)**2)*fr);s=np.hypot(x,y-fy-.012);C=mix(C,mul(np.tile(hx(snap)[None],(px.n,1)),.7+.5*ss(-.006,.006,y-fy-.012)),ss(.0066,.0058,s)*fr);C=mul(C,1-.4*np.exp(-((s-.0072)/.0012)**2)*fr)
    return np.clip(C,0,1),G,Hh
# ---------------------------------------------------------------- common pieces
def P_glove(px,g,roll,c=(.085,.082,.080),seed=5,strap=(.13,.125,.12)):
    s=float(px.s[np.argmax(np.bincount((px.s>0).astype(int)))]);s=1. if (px.x>0).mean()>.5 else -1.;q=Q.local(px.P,s,roll);C,G,Hh=leather(px,c,seed,gl=.36,wear=.55);z=q[:,2];x=q[:,0];b=q[:,1]
    m=ss(.0140,.0125,np.abs(z+.006));Cs,_,hs=webbing(px,strap,z,x,seed+1);C=mix(C,Cs,m);C=mul(C,1-.45*np.exp(-((np.abs(z+.006)-.0135)/.0012)**2))
    for k in (-.0215,-.0010,.0205): C=stitch(C,Hh,np.where((b>.004)&(z>.018)&(z<.080),x-k,9),z,w=.0006)
    C=stitch(C,Hh,np.where(b>.003,z-.0165,9),x);return np.clip(C,0,1),G,Hh
def P_boot(px,c=(.46,.365,.245),seed=9,h=.17,thr=(.62,.52,.38),lea=None,gl=.16):
    s=1. if (px.x>0).mean()>.5 else -1.;q=B.loc(px.P,s);x,y,z=q.T
    if lea: C,G,Hh=leather(px,c,seed,gl=lea,wear=.5)
    else:
        C,G,Hh=fabric(px,c,seed,var=.18,grain=.07,fold=.45,wear=.55,gl=gl);C=splash(px,C,np.clip(hx(c)*.55,0,1),.55,16,.55,seed+3)
    ax=np.abs(x);t=np.where(ax>.012,1,0);C=stitch(C,Hh,z+.128-.35*x*x*6-.004,x*1.2+y,thr);C=stitch(C,Hh,z+.128-.35*x*x*6-.0075,x*1.2+y,thr);C=stitch(C,Hh,np.where(z>.0,np.maximum(.052-z,y-.088)+.004,9),y+z,thr);C=stitch(C,Hh,np.where(z<.02,ax-.034-.10*np.maximum(y-.10,0)+.0035,9),y-z,thr)
    # eyelets
    for yy in B.lacez(h): r=np.hypot(ax-.0215,(y-yy)*1.1);e=(z<.02);C=mix(C,hx((.42,.38,.30)),ss(.0042,.0035,r)*e);C=mix(C,hx((.03,.03,.03)),ss(.0021,.0016,r)*e)
    C=dirt(px,C,np.clip(hx((.42,.36,.28)),0,1),.55,.02,.075,seed+7);return np.clip(C,0,1),G,Hh
def P_sole(px,c=(.17,.135,.10),seed=11): C,G,Hh=rubber(px,c,seed);C=dirt(px,C,(.45,.39,.31),.65,-.01,.040,seed+2);return C,G,Hh
def P_lace(px,c=(.30,.25,.185),seed=12): C,G,Hh=fabric(px,c,seed,grain=.10,gl=.15);b=np.sin((px.x*1.4+px.y+px.z)/.0021*2*np.pi);return mul(C,1+.14*b),G,Hh
def P_arm(px,seed=21,c=(.70,.485,.375)): C,G,Hh=skin(px,c,seed,.16);v=rid(px.P*np.array([1,1,.45],f32),24,seed+4,2);C=mix(C,hx((.50,.36,.32)),ss(.93,.99,v)*.25);Hh+=(.0006*ss(.90,1,v)).astype(f32);return C,G,Hh
def P_belt(px,c=(.115,.105,.095),y0=1.003,hh=.0215,seed=15): a=np.arctan2(px.x,-px.z)*.165;C,G,Hh=webbing(px,c,px.y-y0,a,seed,.28,hh-.0035);return C,G,Hh
def legseams(px,C,Hh,thr,a,y,knee=True,al=1.):
    """sewing of trousers: sides, inside, fly, slanted pockets, double knees. a - angle from the front outwards, y - height in the cloth"""
    r=.098-.022*ss(.75,.45,y);u=a*r
    for c,k in ((np.pi/2,1),(-np.pi/2,1)): d=(np.arctan2(np.sin(a-c),np.cos(a-c)))*r;C=groove(C,Hh,d,.0011,.5);C=stitch(C,Hh,d-.0042,y,thr);C=stitch(C,Hh,d-.0082,y,thr) if c<0 else C
    if knee:
        for yy in (.415,.555): f=np.abs(a)<1.5;C=groove(C,Hh,np.where(f,y-yy,9),.001,.4);C=stitch(C,Hh,np.where(f,y-yy-.004,9),u,thr);C=stitch(C,Hh,np.where(f,y-yy+.004,9),u,thr)
    # slanted hand pockets
    t=(y-.80)/.165;pk=np.where((t>0)&(t<1),u-(.135-.070*t),9);C=groove(C,Hh,pk,.0012,.6,.0012);C=stitch(C,Hh,pk+.0055,y,thr);C=stitch(C,Hh,pk+.0095,y,thr)
    return C
def fly(px,C,Hh,thr,y):
    x=px.x;f=(px.z<0)&(y>.845);C=groove(C,Hh,np.where(f,x+.002,9),.0012,.55);k=np.where(f&(y>.872),x-.030,np.where(f&(y>.845),np.hypot(x-.002,y-.872)-.028,9));C=stitch(C,Hh,k,y+x,thr);C=stitch(C,Hh,k-.004,y+x,thr)
    b=px.z>0;C=groove(C,Hh,np.where(b&(y>.80),x,9),.0011,.5);C=stitch(C,Hh,np.where(b&(y>.80),x-.0042,9),y,thr);C=groove(C,Hh,np.where(b,y-.945+.10*np.abs(x),9),.0011,.5);C=stitch(C,Hh,np.where(b,y-.941+.10*np.abs(x),9),x,thr);return C
def pockseam(C,Hh,u,y,w,h,flap,thr):
    e=-box2(u,y,w/2,h/2,.006);C=stitch(C,Hh,np.where(y<h/2-h*flap,e-.0045,9),u+y,thr);C=stitch(C,Hh,np.where(y<h/2-h*flap,e-.0085,9),u+y,thr);f=-box2(u,y-h/2+h*flap/2,w/2+.002,h*flap/2+.002,.004);C=stitch(C,Hh,np.where(f>-.001,f-.0045,9),u+y,thr);C=mul(C,1-.35*np.exp(-((y-h/2+h*flap+.004)/.003)**2)*(np.abs(u)<w/2));return C
# ================================================================ raider
def t1():
    v=Vest1();v.parts();thr=(.40,.36,.26);O=(.250,.222,.156);D={}
    def pants(px):
        C,G,Hh=fabric(px,O,1,var=.13,grain=.05,wear=.55,fold=.45);a,y=px.a,px.A[:,2];C=legseams(px,C,Hh,thr,a,y);C=fly(px,C,Hh,thr,y);w=a-1.72;C=pockseam(C,Hh,w*.108,y-.690,.150,.185,.27,thr);k=y>.75;C=np.where(k[:,None],pockseam(C.copy(),Hh,(a-2.50)*.125,y-.862,.125,.120,.33,thr),C)
        C=mix(C,np.clip(hx(O)*1.45+.03,0,1),.35*np.exp(-((a)/.8)**2-((y-.49)/.09)**2)*ss(.4,.65,px.f(24,41,4)));C=splash(px,C,(.15,.13,.09),.35,9,.58,43);C=dirt(px,C,(.43,.37,.28),.6,.05,.42);return C,G,Hh
    D['pants']=pants
    def shirt(px):
        wa,t,ca,y=px.A[:,3],px.A[:,4],np.arctan2(px.A[:,6],px.A[:,5]),px.A[:,2];sl=wa>.5;u=np.where(sl,ca*.070,px.a*.155);w=np.where(sl,t,y);C=plaid(u,w);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.10,grain=.05,wear=.35,fold=.45,hue=.0);C=C*(F_/.5);C=groove(C,Hh,(wa-.5)*.10,.0014,.5);C=stitch(C,Hh,(wa-.5)*.10-.005,y+t,(.62,.5,.42));C=splash(px,C,(.36,.26,.20),.30,8,.58,45);return np.clip(C,0,1),G,Hh
    D['shirt']=shirt
    def collar(px):
        c=Collar();a,y,r=c.loc(px.P);u=c.y1-y;C=plaid(a*.075+.01,u+.02);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.08,wear=.4,fold=.4,hue=0);C=C*(F_/.5);return np.clip(C*1.02,0,1),G,Hh
    D['collar']=collar
    def cuff(px):
        s=1. if (px.x>0).mean()>.5 else -1.;d,a,t=Cuff(s,UA*.80,.052).loc(px.P);C=plaid(a*.072,t+.017);F_,G,Hh=fabric(px,(.5,.5,.5),2,var=.08,wear=.4,fold=.45,hue=0);C=C*(F_/.5)*.97;C=stitch(C,Hh,np.abs(t)-.0195,a*.07,(.62,.5,.42));return np.clip(C,0,1),G,Hh
    D['cuff']=cuff;K=(.610,.550,.425);E=(.430,.405,.320);DK=(.335,.310,.250)
    def canvas(px,c=K,seed=6): C,G,Hh=fabric(px,c,seed,var=.13,grain=.06,wear=.45,fold=.45,hue=.02);u=px.a_*.16;w=np.cos(u/.0021*6.283)*np.cos(px.y/.0021*6.283);C=mul(C,1+.05*w);n=px.f(6,61,6,.62);C=mix(C,np.clip(hx(c)*.68,0,1),.55*ss(.44,.72,n));C=splash(px,C,np.clip(hx(c)*.55,0,1),.25,34,.60,64);return C,G,Hh
    def prep(fn):
        def g(px): px.a_=np.arctan2(px.x,-px.z);return fn(px)
        return g
    def vest(px):
        C,G,Hh=canvas(px);d=-v.reg(px.P);t=px.y+px.x;C=stitch(C,Hh,d-.0195,t,(.70,.64,.5));x=np.abs(px.x);C=stitch(C,Hh,np.where(px.y>1.19,np.abs(x-.074)-.0040,9),px.y,(.70,.64,.5));C=stitch(C,Hh,np.abs(px.y-1.189)-.0042,px.a_*.16,(.70,.64,.5));C=mul(C,1-.25*np.exp(-((d-.014)/.006)**2));return C,G,Hh
    D['v_vest']=prep(vest)
    def edge(px): C,G,Hh=nylon(px,E,7,wear=.7);d=v.reg(px.P);C=stitch(C,Hh,d+.0125,px.x+px.y,(.58,.55,.44));C=mul(C,1+.08*np.cos((px.x+px.y+px.z)/.0019*6.283));return C,G,Hh
    D['v_edge']=edge
    def band(px):
        C,G,Hh=canvas(px,(.565,.510,.395),8);x=np.abs(px.x);y=px.y;f=px.z<-.02;e=box2(x-.0880,y-1.120,.0560,.0455,.007)
        m=f&(x<.031)&(np.abs(y-1.118)<.046);g=np.maximum(np.cos(px.x/.0034*6.283),np.cos(y/.0034*6.283));Cm=mul(col(px,(.30,.285,.235)),.75+.35*g);C=np.where(m[:,None],Cm,C);C=mul(C,1-.45*np.exp(-((np.where(f,x-.031,9))/.0022)**2))
        C=stitch(C,Hh,np.where(f&(e<.001),-e-.0045,9),x+y,(.70,.64,.5));C=stitch(C,Hh,np.where(~(f&(e<.003)),np.abs(np.abs(y-1.118)-.0445),9),px.a_*.16,(.70,.64,.5));Hh+=np.where(m,g*.0004,0).astype(f32);return C,G,Hh
    D['v_band']=prep(band)
    def pads(px):
        C,G,Hh=nylon(px,DK,9,wear=.8);n=px.f(420,33,2);C=mul(C,.86+.28*n);s=v.reg(px.P);z=px.z;C=stitch(C,Hh,-s-.0105,px.y+px.z,(.52,.49,.39));k=px.y-1.468;C=groove(C,Hh,np.where(z<0,k,9),.0022,.55,.0016);C=stitch(C,Hh,np.where(z<0,k-.0050,9),px.x,(.52,.49,.39));C=stitch(C,Hh,np.where(z<0,k+.0050,9),px.x,(.52,.49,.39));return C,G,Hh
    D['v_pads']=pads;D['v_trim']=prep(lambda px:(lambda r:(stitch(r[0],r[2],np.abs(px.y-1.0545)-.0055,px.a_*.16,(.58,.55,.44)),r[1],r[2]))(nylon(px,E,10)))
    D['v_bag']=lambda px:bagpaint(px,v.fr['c'](px.P),.070,.052,.017,(.300,.285,.225),11,.42)
    def back(px): s=px.x>0;q=np.where(s[:,None],v.fr['b1'](px.P),v.fr['b2'](px.P));return bagpaint(px,q,.062,.112,.024,(.535,.480,.370),12,.36,thr=(.70,.64,.5),mat=lambda p,c,sd,**k:fabric(p,c,sd,var=.13,wear=.6))
    D['v_back']=back;D['v_handle']=lambda px:webbing(px,DK,v.fr['h'](px.P)[:,1],px.x,13,ed=.008)
    D['under']=lambda px:fabric(px,(.18,.16,.115),4);D['mask']=lambda px:(lambda r:(mul(r[0],1-.5*np.exp(-((H.cut_t1(px.P)-.0018)/.0016)**2)),r[1],r[2]))(knit(px,(.205,.184,.128),14))
    D['face']=lambda px:face(px,stub=.35);D['eyes']=eye;D['arm']=P_arm;D['hand']=lambda px:P_arm(px,24)
    D['glove']=lambda px:P_glove(px,'trig' if (px.x>0).mean()>.5 else 'fore',0. if (px.x>0).mean()>.5 else 1.15)
    D['boot']=P_boot;D['sole']=P_sole;D['lace']=P_lace;D['belt']=P_belt;D['buckle']=lambda px:hard(px,(.36,.335,.235),16,.35);D['loops']=lambda px:fabric(px,O,1,wear=.7)
    def hip(px): s=1 if (px.x>0).mean()>.5 else -1;k=On(HP,97*s,.998,.019,tilt=.2);return bagpaint(px,k(px.P),.078,.090,.034,(.185,.172,.140),17,.45,thr=(.36,.34,.28))
    D['hip']=hip;return D
# ---------------------------------------------------------------- pieces shared by the others
def nearest(px,fr,w,h,d):
    """own frame of the bag every dot belongs to"""
    Qs=[k(px.P) for k in fr];m=np.stack([np.max([np.abs(q[:,0])/(w/2),np.abs(q[:,1])/(h/2),np.abs(q[:,2]-d/2)/(d/2)],0) for q in Qs],1).argmin(1);q=np.stack(Qs,1)[np.arange(px.n),m];return q,m
def bags(px,fr,w,h,d,c,seed,**k): q,m=nearest(px,fr,w,h,d);r=bagpaint(px,q,w,h,d,c,seed,**k);t=np.array([.94,1.05,.98,1.03,1.,.96])[m%6];return np.clip(mul(r[0],t),0,1),r[1],r[2]
_im={}
def emblem(name):
    """patches of own design"""
    if name in _im: return _im[name]
    from PIL import ImageDraw
    W=384;im=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(im)
    if name=='flag': d.rounded_rectangle((8,72,376,312),18,fill=(38,40,44,255));d.rectangle((24,88,360,192),fill=(52,98,168,255));d.rectangle((24,192,360,296),fill=(214,176,66,255));d.polygon([(192,108),(224,134),(224,206),(192,268),(160,206),(160,134)],fill=(28,34,48,255));d.polygon([(192,122),(202,150),(202,214),(192,240),(182,214),(182,150)],fill=(222,204,150,255));d.rectangle((172,196,212,204),fill=(222,204,150,255))
    if name=='night':
        d.ellipse((10,10,374,374),fill=(24,24,26,255));d.ellipse((26,26,358,358),outline=(196,194,186,255),width=11);d.ellipse((92,76,268,252),fill=(200,198,190,255));d.ellipse((132,60,304,232),fill=(24,24,26,255));d.polygon([(214,96),(242,176),(214,316),(186,176)],fill=(206,204,196,255));d.rectangle((160,176,268,190),fill=(206,204,196,255))
        for k in (-1,1): d.line([(192+k*34+20,244),(192+k*74+20,262),(192+k*108+10,250)],fill=(196,194,186,255),width=9)
    if name=='wolf': d.polygon([(192,14),(362,70),(342,250),(192,372),(42,250),(22,70)],fill=(30,30,30,255));d.polygon([(192,40),(338,86),(320,238),(192,344),(64,238),(46,86)],outline=(176,40,34,255),width=10);d.polygon([(96,100),(150,150),(234,150),(288,100),(282,214),(192,310),(102,214)],fill=(180,176,166,255));d.polygon([(140,196),(174,208),(170,222),(138,212)],fill=(170,30,24,255));d.polygon([(244,196),(210,208),(214,222),(246,212)],fill=(170,30,24,255));d.polygon([(178,268),(206,268),(192,290)],fill=(30,30,30,255))
    if name=='bear': d.ellipse((14,14,370,370),fill=(44,56,70,255));d.ellipse((30,30,354,354),outline=(220,228,234,255),width=9);d.ellipse((104,118,280,300),fill=(226,232,236,255));d.ellipse((92,92,150,150),fill=(226,232,236,255));d.ellipse((234,92,292,150),fill=(226,232,236,255));d.ellipse((150,214,234,280),fill=(180,196,206,255));d.ellipse((174,216,210,242),fill=(30,36,44,255));d.ellipse((138,176,156,194),fill=(30,36,44,255));d.ellipse((228,176,246,194),fill=(30,36,44,255))
    if name=='star': d.rounded_rectangle((20,60,364,324),30,fill=(38,46,34,255));d.rounded_rectangle((36,76,348,308),22,outline=(196,166,84,255),width=9);import math;d.polygon([(192+(96 if i%2==0 else 40)*math.sin(i*math.pi/5),192-(96 if i%2==0 else 40)*math.cos(i*math.pi/5)) for i in range(10)],fill=(206,174,84,255))
    if name=='falcon': d.rounded_rectangle((14,40,370,344),40,fill=(30,42,64,255));d.rounded_rectangle((30,56,354,328),30,outline=(206,212,220,255),width=8);d.polygon([(192,110),(230,150),(336,120),(286,196),(232,206),(216,286),(192,256),(168,286),(152,206),(98,196),(48,120),(154,150)],fill=(214,218,224,255))
    _im[name]=np.asarray(im).astype(f32)/255;return _im[name]
def patch(px,C,Hh,u,v,name,w=.068,edge=True):
    """sewn emblem; u to the right, v up, metres from its middle"""
    I=emblem(name);W=I.shape[0];x=(u/w+.5)*W-.5;y=(.5-v/w)*W-.5;ok=(x>=0)&(y>=0)&(x<W-1.01)&(y<W-1.01);c=np.zeros((px.n,4),f32);X_,Y_=x[ok],y[ok];i=X_.astype(int);j=Y_.astype(int);a=(X_-i)[:,None];b=(Y_-j)[:,None];c[ok]=(I[j,i]*(1-a)+I[j,i+1]*a)*(1-b)+(I[j+1,i]*(1-a)+I[j+1,i+1]*a)*b;al=c[:,3];th=.86+.28*px.f(700,91,2);C=mix(C,np.clip(c[:,:3]*.82*th[:,None],0,1),al*.95);Hh+=(al*.0010).astype(f32);return C
def armuv(px): return np.arctan2(px.A[:,6],px.A[:,5]),px.A[:,4],px.A[:,3]
def P_uniform(px,c,seed=1,emb=None,thr=None,grid=True,k=.0,dust=(.40,.36,.30)):
    """jacket of the police: yoke, sleeve pockets, elbows, cuffs"""
    an,t,wa=armuv(px);sl=wa>.5;y=px.A[:,2];thr=thr or tuple(np.clip(hx(c)*1.55+.06,0,1));C,G,Hh=fabric(px,c,seed,var=.13,grain=.05,wear=.55,fold=.45,hue=.012)
    u=np.where(sl,an*.068,px.a*.155);w=np.where(sl,t,y)
    if grid: g=np.maximum(ss(.93,1,np.cos(u/.0062*6.283)),ss(.93,1,np.cos(w/.0062*6.283)));C=mul(C,1+.05*g)
    C=groove(C,Hh,(wa-.5)*.10,.0014,.5);C=stitch(C,Hh,(wa-.5)*.10-.005,y+t,thr);C=stitch(C,Hh,(wa-.5)*.10-.009,y+t,thr);uo=(an-.95)*.07;s=np.where(sl,1,9);C=pockseam(C,Hh,np.where(sl,uo,9),t-.135,.086,.105,.30,thr)
    for q in (UA-.055,UA+.060): C=groove(C,Hh,np.where(sl&(np.abs(an)<2.6),t-q,9),.0011,.4);C=stitch(C,Hh,np.where(sl,t-q-.004,9),u,thr)
    C=groove(C,Hh,np.where(sl,t-UA-FA*.86,9),.0012,.5);C=mix(C,np.clip(hx(c)*1.4+.03,0,1),np.where(sl,.30*np.exp(-((t-UA-.004)/.05)**2),0)*ss(.4,.65,px.f(30,seed+31,4)));C=splash(px,C,np.clip(hx(c)*.55,0,1),.35,10,.58,seed+41);C=dirt(px,C,dust,.18,1.0,1.5,seed+9)
    if emb:
        for sg,nm in emb.items(): m=sl&(np.sign(px.x)==sg);o=an*(1 if sg>0 else -1);C=np.where(m[:,None],patch(px,C.copy(),Hh,np.where(m,-(an-.95)*.07*sg,9),np.where(m,.140-t,9),nm),C)
    return np.clip(C,0,1),G,Hh
def P_trouser(px,c,seed=1,thr=None,back=True,bag=True,grid=True,dust=(.40,.36,.30),hd=.42,knee=True):
    thr=thr or tuple(np.clip(hx(c)*1.55+.06,0,1));C,G,Hh=fabric(px,c,seed,var=.13,grain=.05,wear=.55,fold=.45,hue=.012);a,y=px.a,px.A[:,2]
    if grid: u=a*.09;g=np.maximum(ss(.93,1,np.cos(u/.0062*6.283)),ss(.93,1,np.cos(y/.0062*6.283)));C=mul(C,1+.05*g)
    C=legseams(px,C,Hh,thr,a,y,knee);C=fly(px,C,Hh,thr,y);w=a-1.62
    if bag: C=np.where((px.A[:,3]<0)[:,None],pockseam(C.copy(),Hh,w*.108,y-.665,.140,.165,.30,thr),C)
    if back: C=np.where((y>.75)[:,None],pockseam(C.copy(),Hh,(a-2.50)*.125,y-.875,.110,.105,.36,thr),C)
    C=mix(C,np.clip(hx(c)*1.45+.03,0,1),.35*np.exp(-(a/.8)**2-((y-.49)/.09)**2)*ss(.4,.65,px.f(24,41,4)));C=splash(px,C,np.clip(hx(c)*.5,0,1),.35,9,.58,43);C=dirt(px,C,dust,.55,.05,hd);return C,G,Hh
def P_holster(px,h,c=(.105,.10,.098),seed=51):
    q=h.at(px.P);d=np.stack([h.plate(q),h.case(q),h.gun(q),h.strap(q)],1);k=d.argmin(1);C,G,Hh=nylon(px,c,seed,wear=.8,gl=.3);g=k==2
    if g.any(): p=X.__new__(X);[setattr(p,n,getattr(px,n)[g]) for n in ('P','N','Nl','A','ao','a2','cv','x','y','z','s')];p.n=int(g.sum());a=hard(p,(.115,.115,.12),seed+1,.55,wear=.8);C[g]=a[0];G[g]=a[1]
    e=np.minimum(.030-np.abs(q[:,0]-.004),q[:,1]+.095);C=stitch(C,Hh,np.where(k==1,e-.0045,9),q[:,0]+q[:,1],(.32,.31,.28));C=stitch(C,Hh,np.where(k==0,-box2(q[:,0],q[:,1]+.005,.052,.088,.020)-.005,9),q[:,0]+q[:,1],(.32,.31,.28));return np.clip(C,0,1),G,Hh
def P_band(px,c,sd,yy,sl=.06,seed=53,w=.026): v=px.y-yy-sl*(px.x*sd-.11);return webbing(px,c,v,np.arctan2(px.x-.11*sd,-px.z)*.1,seed,.26,w/2-.003)
def P_vest(px,v,c,seed=61,thr=None,lines=()):
    thr=thr or tuple(np.clip(hx(c)*1.6+.07,0,1));C,G,Hh=nylon(px,c,seed,wear=.8,gl=.2);C=splash(px,C,np.clip(hx(c)*.62,0,1),.5,8,.56,seed+1);d=-v.reg(px.P);t=px.y+px.x;C=stitch(C,Hh,d-.0165,t,thr);C=mul(C,1-.25*np.exp(-((d-.012)/.005)**2));f=px.z<0
    C=stitch(C,Hh,np.where(f,np.abs(np.abs(px.x)-.0135),9),px.y,thr)
    for y in lines: C=stitch(C,Hh,np.where(np.abs(px.x)>.014,px.y-y,9),np.arctan2(px.x,-px.z)*.16,thr)
    zp=f&(np.abs(px.x)<.0052)&(d>.01);C=np.where(zp[:,None],mul(np.tile(hx((.24,.235,.22))[None],(px.n,1)),.6+.6*(np.cos(px.y/.0030*6.283+np.pi*(px.x>0))>0)),C);G=np.where(zp,.5,G);return np.clip(C,0,1),G.astype(f32),Hh
def P_web(px,c,rows,seed=63):
    C,G,Hh=nylon(px,c,seed,wear=.9,gl=.24);k=np.min([np.abs(px.y-y) for y in rows],0);C=mul(C,1+.10*np.cos(px.y/.0022*6.283));q=((px.x/.036+.5)%1-.5)*.036;C=mul(C,1-.35*np.exp(-(q/.0011)**2));C=mix(C,np.clip(hx(c)*1.7+.06,0,1),np.exp(-((np.abs(q)-.0016)/.0006)**2)*.35);return np.clip(C,0,1),G,Hh
def P_pads(px,v,c,seed=65): thr=tuple(np.clip(hx(c)*1.6+.07,0,1));C,G,Hh=nylon(px,c,seed,wear=.9);n=px.f(420,33,2);C=mul(C,.88+.24*n);x=np.abs(px.x)-.119;C=stitch(C,Hh,np.abs(np.abs(x)-.0225),px.y+px.z,thr);C=stitch(C,Hh,np.abs(np.abs(x)-.0120),px.y+px.z,thr);return np.clip(C,0,1),G,Hh
def P_knee(px,c=(.215,.215,.215),seed=67):
    s=1 if (px.x>0).mean()>.5 else -1;k=Pad(s,o=.0175);x,y,z=k.loc(px.P);C,G,Hh=hard(px,c,seed,.42,chip=(.46,.45,.43),wear=.9);n=rid(px.P*np.array([1,2.2,1],f32),130,seed+3,3);C=mix(C,np.clip(hx(c)*1.75+.07,0,1),ss(.80,.95,n)*ss(.05,.012,np.hypot(x,y+.01))*.6);C=dirt(px,C,(.42,.38,.32),.4,.36,.52);r=np.hypot(np.abs(x)-.036,np.abs(y)-.052);C=mix(C,hx((.36,.35,.33)),ss(.0046,.0038,r));C=mul(C,1-.5*ss(.0012,.0006,np.abs(x+y)*.7)*(r<.004));return np.clip(C,0,1),G,Hh
def P_helmet(px,h,c,seed=71,rim=(.08,.08,.082),camo=None):
    C,G,Hh=hard(px,c,seed,.38,chip=(.40,.40,.39),wear=.6)
    if camo: C=camo(px,C)
    C=mul(C,.93+.14*px.f(480,seed+3,2));e=h.low(px.P)-px.y;C=mix(C,hx(rim),ss(-.0060,-.0045,e));x=np.abs(px.x)
    for yx,yy in ((.088,1.765),(.060,1.80)): r=np.hypot(np.abs(px.z-.012)-.052,px.y-1.762);C=mix(C,hx((.16,.16,.165)),ss(.0060,.0050,r)*(x>.06));C=mul(C,1-.45*np.exp(-((r-.0062)/.0012)**2)*(x>.06))
    C=dirt(px,C,(.42,.38,.32),.12,1.70,1.86,seed+5);return np.clip(C,0,1),G,Hh
def P_lens(px,c1=(.10,.12,.14),c2=(.62,.68,.72),y0=1.792): t=np.clip((px.y-y0)/.06+.5,0,1);C=ramp(t*.8+px.x*1.5+.1,[(0,c1),(.45,tuple(np.array(c1)*1.6)),(.62,tuple(np.array(c2)*.72)),(.70,tuple(np.array(c1)*1.9)),(1,tuple(np.array(c1)*1.3))]);C=mix(C,hx(c2),ss(.010,.004,np.abs(px.x*.8+(px.y-y0)*.5+.022))*.55);return C,np.full(px.n,.95,f32),np.zeros(px.n,f32)
def P_scarf(px,c=(.385,.178,.148),w=(.60,.485,.42),seed=81,p=.0125,chest=True):
    """checked scarf: net of light threads with small teeth"""
    x,y,z=px.x,px.y,px.z;fr=ss(0,-.05,z);cc=y-5.4*x*x*fr;a=np.arctan2(x,-z);hd=y>1.60;u=np.where(hd,a*.098,np.where((y<1.50)|(np.abs(a)<.7),x,a*.098));v=np.where(hd,y+.10*np.sin(a*2),cc);C,G,Hh=fabric(px,c,seed,var=.13,grain=.07,wear=.45,fold=.5,hue=.02,gl=.1);A=(u+v)/p;B_=(u-v)/p;fa=np.abs((A%1)-.5);fb=np.abs((B_%1)-.5);n=.62+.6*(px.f(60,seed+2,3)-.2)
    net=ss(.40,.45,np.maximum(fa,fb));dot=ss(.20,.13,np.hypot(fa,fb));tooth=((np.floor(A*4)+np.floor(B_*4))%2)*ss(.30,.36,np.maximum(fa,fb));m=np.clip(np.maximum(net*.72,np.maximum(tooth*.45,dot*.5)),0,1)*np.clip(n,0,1);C=mix(C,mul(np.tile(hx(w)[None],(px.n,1)),.9+.2*px.f(300,seed+4,2)),m)
    if chest: e=-H.ktip(px.P);b=(z<0)&(y<1.47);C=mix(C,mul(col(px,c),.70),ss(.0035,.0025,np.abs(e-.012))*b*.8);C=mix(C,hx(w),ss(.0022,.0014,np.abs(e-.0055))*b*.5)
    return np.clip(C,0,1),G,Hh
def denim(px,c=(.212,.236,.265),seed=91,thr=(.44,.35,.24),fade=(.395,.422,.445),dust=(.42,.38,.31)):
    a,y=px.a,px.A[:,2];s=px.A[:,3];q=np.stack([a*.09+s*3,y,s],1).astype(f32);C,G,Hh=fabric(px,c,seed,var=.10,grain=.04,wear=.0,fold=.45,hue=.004,gl=.12);w=fbm(q*np.array([1,.05,1],f32),900,seed+2,2)-.5;w2=fbm(q*np.array([1,.12,1],f32),260,seed+3,3)-.5;C=mul(C,1+.42*w+.24*w2);tw=np.cos((a*.09-y)/.0034*6.283);C=mul(C,1+.03*tw)
    f=.75*np.exp(-(a/.62)**2)*ss(.40,.50,y)*ss(.92,.80,y)+.55*np.exp(-(a/.75)**2-((y-.485)/.075)**2)+.55*np.exp(-((np.abs(a)-2.35)/.55)**2-((y-.83)/.10)**2)+.25*np.exp(-(a/.5)**2)*(y<.45);f*=.55+.9*(px.f(14,seed+5,4)-.15);C=mix(C,hx(fade),np.clip(f,0,.85));r=ss(18,110,px.cv+w2*90);C=mix(C,np.clip(hx(fade)*1.12,0,1),r*.55)
    wh=np.cos((y-.83+.35*np.abs(a-.2)*.09+.006*px.f(20,seed+6,2))/.021*6.283);C=mix(C,hx(fade),ss(.45,.95,wh)*np.exp(-((a-.35)/.42)**2-((y-.845)/.045)**2)*.35);r_=.098-.022*ss(.75,.45,y)
    for k in (np.pi/2,-np.pi/2): d=np.arctan2(np.sin(a-k),np.cos(a-k))*r_;C=groove(C,Hh,d,.0012,.5);C=mix(C,hx(fade),np.exp(-((d-.0025)/.0016)**2)*ss(.4,.7,px.f(160,seed+8,2))*.6);C=stitch(C,Hh,d-.0045,y,thr);C=stitch(C,Hh,d-.0085,y,thr) if k<0 else C
    C=fly(px,C,Hh,thr,y);u=a*r_;pk=np.where((y>.865)&(y<.99)&(u>.03),np.hypot((u-.150)*1.0,(y-1.005)*.88)-.092,9);C=groove(C,Hh,pk,.0013,.6,.0012);C=stitch(C,Hh,pk+.0050,y+u,thr);C=stitch(C,Hh,pk+.0090,y+u,thr)
    b=(y>.75)&(np.abs(a)>1.6);pu,pv=(a-2.42)*.125,y-.868;C=np.where(b[:,None],pockseam(C.copy(),Hh,pu,pv,.135,.140,.0,thr),C);ar=np.where(b&(np.abs(pu)<.060),pv-.012-.018*np.cos(pu/.060*np.pi),9);C=stitch(C,Hh,ar,pu,thr);C=stitch(C,Hh,ar+.006,pu,thr)
    hem=np.where(y<.16,y-.112+.0*a,9);C=stitch(C,Hh,hem,u,thr);C=dirt(px,C,dust,.60,.05,.36,seed+7);C=splash(px,C,(.22,.22,.21),.28,9,.60,seed+9);return np.clip(C,0,1),G,Hh
def P_shirt2(px,c=(.255,.210,.172),worn=(.455,.345,.205),seed=95,thr=None):
    """work shirt with snaps, shoulders bleached by the sun"""
    thr=thr or (.42,.34,.25);an,t,wa=armuv(px);sl=wa>.5;y=px.A[:,2];C,G,Hh=fabric(px,c,seed,var=.14,grain=.06,wear=.5,fold=.5,hue=.015);n=px.f(13,seed+3,4);m=ss(1.36,1.50,px.y+(n-.5)*.10)*(~sl)+sl*ss(.20,.02,t+(n-.5)*.12)*ss(-.35,.35,px.N[:,1]+.2)*.9;C=mix(C,hx(worn),np.clip(m,0,1)*.72*(.6+.8*(px.f(45,seed+4,3)-.1)));u=np.where(sl,an*.068,px.a*.155)
    C=groove(C,Hh,(wa-.5)*.10,.0014,.5);C=stitch(C,Hh,(wa-.5)*.10-.005,y+t,thr);C=stitch(C,Hh,(wa-.5)*.10-.009,y+t,thr);f=(~sl)&(np.abs(px.a)<1.5);yk=np.where((~sl)&f,y-1.405-.10*np.abs(u),np.where(~sl,y-1.400,9));C=groove(C,Hh,yk,.0012,.5);C=stitch(C,Hh,yk-.004,u,thr);au=np.abs(u);C=np.where(f[:,None],pockseam(C.copy(),Hh,np.where(f,au-.080,9),y-1.300,.098,.112,.36,thr),C)
    C=stitch(C,Hh,np.where(f,np.abs(au-.0135),9),y,thr);C=groove(C,Hh,np.where(f,u-.0168,9),.0011,.5)
    def snap(C,G,x0,y0,r=.0056): d=np.where(f,np.hypot(u-x0,y-y0),9);C=mix(C,mul(col(px,(.60,.56,.47)),.7+60*np.clip(y-y0+.004,0,.01)),ss(r,r*.86,d));C=mul(C,1-.45*np.exp(-((d-r*1.12)/.0011)**2));G=np.where(d<r,.75,G);return C,G
    for yy in (1.43,1.355,1.28,1.205,1.13,1.06): C,G=snap(C,G,0,yy)
    for s in (-1,1): C,G=snap(C,G,s*.080,1.329)
    C=splash(px,C,np.clip(hx(c)*.5,0,1),.4,9,.57,seed+11);C=dirt(px,C,(.42,.36,.28),.16,.95,1.5,seed+12);return np.clip(C,0,1),G.astype(f32),Hh
def P_strapY(px,c=(.42,.325,.185),seed=97):
    from agent import hreg
    e=-hreg(px.P);C,G,Hh=webbing(px,c,e,px.y+px.z,seed);C=stitch(C,Hh,e-.0032,px.y+px.z,(.62,.52,.34));C=splash(px,C,np.clip(hx(c)*.5,0,1),.45,16,.55,seed+1);return np.clip(C,0,1),G,Hh
# ================================================================ mirage
def t2():
    from agent import HP as HP_
    D={};SC=(.385,.178,.148);h=Holster(1,y=.735,o=.022);D['wrap']=lambda px:P_scarf(px,SC,chest=False);D['scarf']=lambda px:P_scarf(px,SC);D['face']=lambda px:face(px,(.66,.46,.35),stub=0);D['shades']=lambda px:hard(px,(.055,.055,.058),1,.7,wear=.25);D['glass']=lambda px:P_lens(px,(.022,.023,.026),(.24,.265,.29),1.712)
    D['shirt']=P_shirt2;D['pants']=denim
    def cuff(px):
        s=1. if (px.x>0).mean()>.5 else -1.;d,a,t=Cuff(s,UA*.92,.062).loc(px.P);C,G,Hh=fabric(px,(.275,.215,.165),96,var=.14,wear=.6,fold=.45);C=stitch(C,Hh,np.abs(t)-.0245,a*.07,(.42,.34,.25));C=splash(px,C,(.14,.11,.09),.4,14,.56,99);return np.clip(C,0,1),G,Hh
    D['cuff']=cuff;D['arm']=lambda px:P_arm(px,c=(.66,.45,.34));D['hand']=lambda px:P_arm(px,24,c=(.66,.45,.34));D['glove']=lambda px:P_glove(px,'trig' if (px.x>0).mean()>.5 else 'fore',0. if (px.x>0).mean()>.5 else 1.15);D['boot']=lambda px:P_boot(px,(.305,.235,.165),thr=(.46,.37,.26));D['sole']=lambda px:P_sole(px,(.12,.10,.085));D['lace']=lambda px:P_lace(px,(.20,.16,.12))
    D['harness']=P_strapY;D['hbuckle']=lambda px:hard(px,(.17,.15,.115),2,.4);D['belt']=lambda px:P_belt(px,(.185,.155,.115));D['buckle']=lambda px:hard(px,(.42,.38,.29),3,.7,chip=(.75,.70,.58));D['loops']=lambda px:denim_loop(px)
    def denim_loop(px): C,G,Hh=fabric(px,(.222,.246,.275),4,wear=.8);return C,G,Hh
    LE=(.315,.195,.110);PO=((-88,.070,.098,.992,.034,.42),(-140,.086,.088,.995,.036,.45),(148,.062,.078,1.0,.030,.45))
    for i,(a,w,hh,y,dp,fl) in enumerate(PO): D[f'pou{i}']=lambda px,a=a,w=w,hh=hh,y=y,dp=dp,fl=fl:bagpaint(px,On(HP,a,y,.019,tilt=.2)(px.P),w,hh,dp,LE,20+a%7,fl,snap=(.62,.52,.32),thr=(.62,.47,.28),mat=lambda p,c,sd,**k:leather(p,c,sd,gl=.45,wear=.8))
    D['holster']=lambda px:P_holster(px,h);BR=(.235,.150,.095);D['hs_strap0']=lambda px:P_band(px,BR,1,.745);D['hs_strap1']=lambda px:P_band(px,BR,1,.660);D['hs_up']=lambda px:webbing(px,BR,h.at(px.P)[:,0]+.002,px.y,55,ed=.0105);return D
# ================================================================ guard, night
def police(U,Vc,emb,dk=(.105,.105,.108),kn=(.215,.215,.215),mask=(.095,.095,.10),bh=.275,sk=(.71,.50,.40),PO=(),trim=None,boot=(.105,.098,.092)):
    D={};h=Holster(1,y=.735,o=.022);D['shirt']=lambda px:P_uniform(px,U,1,emb);D['pants']=lambda px:P_trouser(px,U,2)
    def collar(px): c=Collar(y1=1.572,op=30.,drop=.045,tip=.066,r0=.0690,fl=.50,tilt=.26);a,y,r=c.loc(px.P);C,G,Hh=fabric(px,U,3,var=.10,wear=.6,fold=.4);u=c.y1-y;C=stitch(C,Hh,np.where(r>c.r0+.006,u-.0400,9),a*.08,tuple(np.clip(hx(U)*1.55+.06,0,1)));return np.clip(C,0,1),G,Hh
    D['collar']=collar;D['under']=lambda px:fabric(px,tuple(hx(mask)*1.1),4);D['face']=lambda px:face(px,sk,stub=0);D['eyes']=eye;D['mask']=lambda px:(lambda r:(mul(r[0],1-.45*np.exp(-((H.cut_ct(px.P)-.0018)/.0016)**2)),r[1],r[2]))(knit(px,mask,14,ribs=150,rows=.0034,dp=.55))
    gl=lambda px:P_glove(px,'trig' if (px.x>0).mean()>.5 else 'fore',0. if (px.x>0).mean()>.5 else 1.15,(.085,.083,.083),strap=(.12,.12,.12));D['glove']=gl;D['plate']=lambda px:hard(px,(.10,.10,.105),6,.45,chip=(.3,.3,.3));D['boot']=lambda px:P_boot(px,boot,h=bh,lea=.50,thr=(.20,.19,.18));D['sole']=lambda px:P_sole(px,(.075,.072,.070));D['lace']=lambda px:P_lace(px,(.085,.082,.080))
    D['pad']=lambda px:nylon(px,dk,7);D['cup']=lambda px:P_knee(px,kn)
    for s in (1,-1):
        for i,yy in enumerate((.533,.425)): D[f'kstrap{i}{s}']=lambda px,s=s,yy=yy:P_band(px,dk,s,yy,0.,w=.024)
    D['holster']=lambda px:P_holster(px,h);D['hs_strap0']=lambda px:P_band(px,dk,1,.745);D['hs_strap1']=lambda px:P_band(px,dk,1,.660);D['hs_up']=lambda px:webbing(px,dk,h.at(px.P)[:,0]+.002,px.y,55,ed=.0105);D['belt']=lambda px:P_belt(px,(.10,.098,.095),hh=.0245);D['buckle']=lambda px:hard(px,(.10,.10,.10),3,.5,chip=(.4,.4,.38))
    for i,(a,w,hh,y,dp) in enumerate(PO): D[f'pou{i}']=lambda px,a=a,w=w,hh=hh,y=y,dp=dp:bagpaint(px,On(HP,a,y,.022,tilt=.2)(px.P),w,hh,dp,dk,20+a%7,.42,snap=(.20,.20,.20),thr=(.30,.295,.28))
    return D
def headgear(D,h,c,lens=((.10,.12,.14),(.66,.72,.76)),dk=(.09,.09,.092),ears=(.215,.205,.165)):
    D['helmet']=lambda px:P_helmet(px,h,c);D['rails']=lambda px:hard(px,(.11,.11,.112),72,.4,chip=(.35,.35,.34));D['ears']=lambda px:hard(px,ears,73,.3);D['chin']=lambda px:webbing(px,dk,px.x+px.y,px.z,74);D['goggles']=lambda px:rubber(px,(.075,.075,.078),75,.35);D['lens']=lambda px:P_lens(px,*lens);D['gstrap']=lambda px:webbing(px,(.12,.12,.122),px.y-1.783+.16*(px.z+.10),np.arctan2(px.x,-px.z)*.12,76,ed=.0135);return D
def ct1():
    v=Vest2();v.parts();U=(.140,.162,.218);K=(.150,.148,.145);T=(.33,.325,.31);PO=((-75,.070,.090,.995,.034),(-118,.078,.080,1.0,.034),(118,.078,.080,1.0,.034),(-158,.060,.075,1.0,.030));D=police(U,K,{-1:'flag',1:'flag'},PO=PO);headgear(D,H.Helmet(),(.150,.176,.236))
    D['v_vest']=lambda px:P_vest(px,v,K,61,T,(1.225,));D['v_edge']=lambda px:nylon(px,(.185,.18,.175),62,wear=.9);D['v_pads']=lambda px:P_pads(px,v,(.165,.162,.158));D['v_web']=lambda px:P_web(px,(.165,.162,.156),(1.250,1.288,1.326));D['v_mag']=lambda px:bags(px,v.m,.068,.150,.036,(.140,.138,.136),64,flap=.46,snap=(.42,.41,.38),thr=T);D['v_um']=lambda px:bags(px,v.u,.044,.060,.018,(.145,.143,.14),66,flap=.45,snap=(.3,.3,.29),thr=T);D['v_side']=lambda px:bags(px,v.si,.088,.130,.040,(.145,.143,.14),67,flap=.38,snap=(.3,.3,.29),thr=T);D['v_back']=lambda px:bagpaint(px,v.bk(px.P),.140,.112,.036,(.145,.143,.14),68,.42,snap=(.3,.3,.29),thr=T);D['v_bl']=lambda px:bags(px,v.bl,.115,.120,.026,(.145,.143,.14),69,flap=.36,snap=(.3,.3,.29),thr=T);D['v_radio']=lambda px:P_radio(px,v.ra);return D
def P_radio(px,fr):
    q=fr(px.P);C,G,Hh=hard(px,(.095,.095,.10),77,.45,chip=(.3,.3,.3));x,y,z=q.T;f=(z>.020)&(y<.032);s=box2(x,y-.014,.015,.010,.002);C=mix(C,hx((.30,.36,.27)),ss(.0004,-.0004,s)*f)
    for i in range(3):
        for j in range(2): C=mix(C,hx((.24,.24,.24)),ss(.0004,-.0004,box2(x-(i-1)*.0125,y+.010+j*.0115,.0045,.0038,.001))*f)
    return C,G,Hh
def ct2():
    v=Vest3();v.parts();U=(.128,.129,.137);K=(.212,.198,.162);T=(.40,.375,.31);PO=((-82,.074,.092,.995,.034),(-128,.078,.080,1.0,.034),(125,.078,.080,1.0,.034));D=police(U,K,{-1:'night',1:'night'},PO=PO,mask=(.088,.088,.095),kn=(.165,.163,.16));D['buckle']=lambda px:hard(px,(.24,.23,.21),3,.6,chip=(.6,.58,.52));k2=tuple(hx(K)*.92)
    D['v_vest']=lambda px:P_vest(px,v,K,61,T,(1.225,1.348));D['v_edge']=lambda px:nylon(px,tuple(hx(K)*.80),62,wear=.9);D['v_pads']=lambda px:P_pads(px,v,tuple(hx(K)*.88));D['v_straps']=lambda px:P_pads(px,v,tuple(hx(K)*.75),70);D['v_web']=lambda px:P_web(px,tuple(hx(K)*.92),(1.250,1.288,1.326));D['v_chest']=lambda px:bags(px,v.ch,.092,.088,.014,k2,64,flap=.36,snap=(.40,.37,.28),thr=T);D['v_bag']=lambda px:bags(px,v.bg,.074,.118,.038,k2,66,flap=.38,snap=(.40,.37,.28),thr=T);D['v_bag2']=lambda px:bags(px,v.b2,.078,.108,.036,k2,67,flap=.38,snap=(.40,.37,.28),thr=T);D['v_low']=lambda px:bags(px,v.pt,.098,.090,.030,k2,69,flap=.4,snap=(.40,.37,.28),thr=T);D['v_belt']=lambda px:webbing(px,tuple(hx(K)*.72),px.y-1.105,np.arctan2(px.x,-px.z)*.16,71,ed=.0095);D['v_buckle']=lambda px:hard(px,(.13,.125,.11),72,.45);D['v_radio']=lambda px:P_radio(px,v.ra)
    def pack(px):
        q=v.pk(px.P);f=pouch(q-VV(0,-.040,.056),.132,.120,.026,r=.012,flap=.36,lift=.004,belly=.005)<.0035;A=bagpaint(px,q-VV(0,-.040,.056),.132,.120,.026,k2,73,.36,snap=(.40,.37,.28),thr=T);C,G,Hh=nylon(px,tuple(hx(K)*.95),74,wear=.9);w=np.min([np.abs(q[:,0]-k) for k in (-.066,.066)],0);C=mix(C,hx(tuple(hx(K)*.66)),ss(.0108,.0100,w));C=stitch(C,Hh,np.abs(w-.0085),q[:,1]+q[:,2],T);zz=np.abs(np.where(q[:,2]>.006,.128-np.abs(q[:,1]),9)-.010);C=mix(C,hx((.12,.115,.10)),ss(.0032,.0022,zz)*.8);k=f[:,None];return np.where(k,A[0],np.clip(C,0,1)),np.where(f,A[1],G),np.where(f,A[2],Hh)
    D['v_pack']=pack;return D
# ---------------------------------------------------------------- picture
SAT=.84;LIFT=dict(ct1=.80,ct2=.78) # dark clothes a little lighter: in the game's sun they would turn into shadows
def finish(name,D,gain=1.,S2=1024,verb=True,sh=.55):
    t0=time.time();d=dict(np.load(f'bk_{name}.npz'));S=int(d['S']);M=d['M'];n=len(M);C=np.zeros((n,3),f32);G=np.zeros(n,f32);Hh=np.zeros(n,f32);N=d['names']
    for i,nm in enumerate(N):
        k=np.flatnonzero(d['L']==i)
        if not len(k): continue
        b=nm.rstrip('-0123456789');f=D.get(nm) or D.get(b)
        if f is None: print('no paint for',nm);continue
        c,g,h=f(X(d,k));C[k]=c;G[k]=g;Hh[k]=h
    # relief -> normals
    im=np.zeros(S*S,f32);im[M]=Hh;im=im.reshape(S,S);ms=np.zeros(S*S,bool);ms[M]=True;ms=ms.reshape(S,S);PL=np.zeros((S*S,3),f32);PL[M]=d['PL'];PL=PL.reshape(S,S,3)
    def grd(ax):
        a=np.roll(im,-1,ax);b=np.roll(im,1,ax);oa=np.roll(ms,-1,ax)&ms&(np.abs(np.roll(PL,-1,ax)-PL).max(2)<.006);ob=np.roll(ms,1,ax)&ms&(np.abs(np.roll(PL,1,ax)-PL).max(2)<.006);r=np.where(oa&ob,(a-b)*.5,np.where(oa,a-im,np.where(ob,im-b,0)));return r.ravel()[M]
    gx,gy=grd(1),grd(0);Tu,Tv,Nl=d['Tu'][d['t']],d['Tv'][d['t']],d['Nl'];lu=np.maximum(np.linalg.norm(Tu,axis=1),1e-6);lv=np.maximum(np.linalg.norm(Tv,axis=1),1e-6);Nd=d['N']-Tu*(np.clip(gx*S/lu,-1.2,1.2)/lu)[:,None]-Tv*(np.clip(gy*S/lv,-1.2,1.2)/lv)[:,None];Nd/=np.linalg.norm(Nd,axis=1,keepdims=True)
    ao=np.clip(d['ao'],0,1);a2=np.clip(d['a2'],0,1);PL_=d['PL'];sh_=np.isin(d['L'],[i for i,n in enumerate(N) if str(n)=='shirt']);z_=sh_*np.clip((np.abs(PL_[:,0])-.125)/.02,0,1)*np.clip((.29-np.abs(PL_[:,0]))/.03,0,1)*np.clip((PL_[:,1]-1.10)/.05,0,1)*np.clip((1.45-PL_[:,1])/.04,0,1);ao=ao+(np.maximum(ao,.5+.35*ao)-ao)*z_;a2=a2+(np.maximum(a2,.72)-a2)*z_;k=(.30+.70*ao**.85)*(.55+.45*a2);tint=np.array([1.0,.965,.93],f32);K=np.stack([k**(1/t) for t in tint],1);up=np.array([0,.86,-.30],f32);dl=(Nd-Nl)@up;lit=1+sh*np.clip(dl,-.9,.7)+.10*Nd[:,1];lm=(C@np.array([.3,.59,.11],f32))[:,None];C=np.clip(lm+(C-lm)*SAT,0,1)**LIFT.get(name,1.);C=np.clip(C*K*lit[:,None]*gain,0,1)
    tn=np.cross(Nl,np.cross(Tu,Nl));tn/=np.maximum(np.linalg.norm(tn,axis=1,keepdims=True),1e-9);tb=np.cross(Nl,np.cross(Tv,Nl));tb/=np.maximum(np.linalg.norm(tb,axis=1,keepdims=True),1e-9);nx=(Nd*tn).sum(1);ny=(Nd*tb).sum(1);G=np.clip(G*(.45+.55*a2),0,1)
    from scipy.ndimage import distance_transform_edt as edt
    def img(A):
        c=A.shape[1];I=np.zeros((S*S,c+1),f32);I[M,:c]=A;I[M,c]=1;r=S//S2;I=I.reshape(S2,r,S2,r,c+1).mean((1,3));w=I[...,c:];O=I[...,:c]/np.maximum(w,1e-6);j=edt(w[...,0]<=.0,return_distances=False,return_indices=True);return O[j[0],j[1]]
    c1=img(C);n1=img(np.stack([nx*.5+.5,ny*.5+.5,G],1));Image.fromarray((c1*255+.5).astype(np.uint8)).save(f'tx_{name}.png');Image.fromarray((np.clip(n1,0,1)*255+.5).astype(np.uint8)).save(f'nm_{name}.png');verb and print(name,'painted %.1f s'%(time.time()-t0),'mean',np.round(C.mean(0),3))
if __name__=='__main__':
    for n in sys.argv[1:]: finish(n,globals()[n]())
