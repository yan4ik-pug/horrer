"""castle in the mountains, part 2: siege gear, smithy, tavern, great hall, chapel, market"""
from kitf import *
from kitb import rcyl
from kitp import dec
from kitc import logs
from kitv import bask,pots,canoe
from kitoa import chest,pier
from kito import books
BRZ=hx('a8803c');STLM=hx('9a9ea2');STLD=hx('5a5e62');BRS2=hx('d0a040');RDC,BLC,GRC,CRC=hx('8c2420'),hx('27556a'),hx('3c5a34'),hx('e4d6b4');ROPC=hx('b39a6a')
_tube=G.tube
def _tb(self,pts,rad,*a,**k):
    if np.ndim(rad) and len(rad)!=len(pts): rad=list(np.interp(np.linspace(0,1,len(pts)),np.linspace(0,1,len(rad)),rad))
    return _tube(self,pts,rad,*a,**k)
G.tube=_tb
def B_(g,a,b,w=.12,h=None,t=None,r=None,l='wood',n=1,up=(0,1,0)): bar(g,a,b,w,h or w,l,var(BEA if t is None else t,r,.10) if r is not None else (BEA if t is None else t),n=n,up=up)
def swheel(R=.6,w=.07,n=10,t=BEA):
    """spoked wheel, lies in the plane y=0"""
    L=G();L.lathe([(R,w/2),(R-.09,w/2),(R-.09,-w/2),(R,-w/2)],'wood',t*.95,18);L.lathe([(R+.010,-w/2),(R+.010,w/2)],'metal',FER,18);L.lathe([(0,-w*1.5),(R*.17,-w*1.5),(R*.17,w*1.5),(0,w*1.5)],'wood',t*.8,8)
    for i in range(n): a=i*2*math.pi/n;L.tube([(math.cos(a)*R*.14,0,math.sin(a)*R*.14),(math.cos(a)*(R-.06),0,math.sin(a)*(R-.06))],[.034,.024],'wood',t*.95,4,cap=False)
    return L
def ballo(R,l,t,p):
    """small ball: 6 x 4"""
    g=G();g.lathe([(R*math.cos(a),R*math.sin(a)) for a in np.linspace(-1.35,1.5708,5)],l,t,7);g.fin();g.V[:]=g.V+np.array(p);return g
def ball_(R,l,t,p=(0,0,0),s=1,sub=1): m=trimesh.creation.icosphere(subdivisions=sub,radius=R);g=G();g.add(m.vertices*[1,s,1]+p,m.vertices/R,m.vertices[:,[0,2]]*1.3+m.vertices[:,1:2]*.7,m.faces,l,t);return g
def bandr(g,R,y,h=.05,c=(0,0),t=FER,n=14): g.lathe([(R+.012,y),(R+.012,y+h),(R-.004,y+h)],'metal',t,n,c=c)
# --------------------------------------------------------- siege gear
def treb(seed=0):
    """trebuchet, loaded: long arm pulled down to -x"""
    g=G();r=rnd(seed+1);z1=1.05
    for z in (-z1,z1):
        g.box(-3.1,2.6,.02,.34,z-.15,z+.15,'wood',var(BEA,r),.02)
        for a,b,w in (((-2.0,.3,z),(-.06,4.25,z*.86),.22),((2.0,.3,z),(.06,4.25,z*.86),.22),((0,.3,z),(0,4.3,z*.86),.20),((-1.45,1.45,z*.95),(1.45,1.45,z*.95),.16),((-1.0,2.42,z*.92),(1.0,2.42,z*.92),.14)): B_(g,a,b,w,None,None,r,n=2)
        B_(g,(-.9,.3,z+.9*(1 if z>0 else -1)),(-.0,2.5,z*.95),.13,None,None,r);B_(g,(-1.0,.13,z+1.0*(1 if z>0 else -1)),(-.8,.13,z),.13,None,None,r)
    for x in (-2.9,-1.5,0,1.5,2.4): g.box(x-.13,x+.13,.06,.30,-z1,z1,'wood',var(BEA,r),.0,skip='kf')
    rcyl(g,(0,4.25,-1.15),(0,4.25,1.15),.09,'metal',FER,10)
    d=np.array([-5.06,-3.64,0]);d/=np.linalg.norm(d);o=np.array([0,4.25,0]);A,B=o+d*6.1,o-d*1.75;bar(g,A,B,.24,.30,'wood',BEA*1.05,n=4);bar(g,o+d*2.4,B,.32,.40,'wood',BEA*.92,n=2)
    for k in (.6,1.4,2.2,3.4,4.6,-.8,-1.4): p=o+d*k;w=.18 if k>2.3 else .22;g.tube([p+q for q in (np.array([d[1],-d[0],0])*w+[0,0,w],np.array([d[1],-d[0],0])*w-[0,0,w],-np.array([d[1],-d[0],0])*w-[0,0,w],-np.array([d[1],-d[0],0])*w+[0,0,w],np.array([d[1],-d[0],0])*w+[0,0,w])],.026,'cloth' if k>0 else 'metal',ROPC if k>0 else FER,5)
    # counterweight
    c=B+[0,-1.35,0];w=.72
    for z in (-.36,.36): bar(g,B+[0,.1,z*.9],c+[0,.78,z*1.4],.09,.09,'metal',FER)
    L=G()
    for i in range(6):
        for sg in (1,-1): L.plank(-w,w,-.72+i*.24,-.49+i*.24,sg*(w-.03),sg*(w-.03)+.05*sg if sg>0 else sg*(w-.03),r,var(BEA,r,.16)) if sg>0 else L.plank(-w,w,-.72+i*.24,-.49+i*.24,-w-.02,-w+.03,r,var(BEA,r,.16));L.plank(*((w-.03,w+.02) if sg>0 else (-w-.02,-w+.03)),-.72+i*.24,-.49+i*.24,-w,w,r,var(BEA,r,.16))
    L.box(-w,w,-.76,-.70,-w,w,'wood',BED)
    for x in (-w-.04,w-.02):
        for z in (-w-.04,w-.02): L.box(x,x+.06,-.78,.74,z,z+.06,'metal',FER,skip='')
    for y in (-.5,.42):
        for sg in (1,-1): L.box(-w-.04,w+.04,y,y+.07,*sorted((sg*(w+.02),sg*(w+.045))),'metal',FER,skip='');L.box(*sorted((sg*(w+.02),sg*(w+.045))),y,y+.07,-w-.04,w+.04,'metal',FER,skip='')
    for i in range(9): a=i*2.4;q=.50*math.sqrt(i/9);L.join(rockm(.22+.08*r.random(),seed+i,(1,.8,1),'ashlar',CSD*.9,60),mv(q*math.cos(a),.62+.06*(i%2),q*math.sin(a)))
    g.join(L,mv(*c))
    # sling, stone, winch
    e=A;g.tube([e,e+[.5,-.42,.05],(-3.3,.16,.12),(-1.7,.08,.05)],.022,'cloth',ROPC,5);g.tube([e,e+[.55,-.44,-.05],(-3.3,.16,-.16),(-1.7,.08,-.12)],.022,'cloth',ROPC,5);g.join(ball_(.27,'ashlar',CSD,(-1.45,.60,0)));g.box(-1.75,-1.15,.30,.36,-.26,.26,'cloth',hx('6a4c34'),0)
    rcyl(g,(-2.55,.85,-1.0),(-2.55,.85,1.0),.13,'wood',BEA*.9,10)
    for z in (-.95,.95): B_(g,(-2.55,.3,z),(-2.55,1.0,z),.16,.22,None,r)
    for z in (-1.25,1.25):
        for k in range(4): a=k*math.pi/4+.3;g.tube([(-2.55-.62*math.cos(a),.85-.62*math.sin(a),z),(-2.55+.62*math.cos(a),.85+.62*math.sin(a),z)],.025,'wood',BEA,5)
    rcyl(g,(-2.55,.85,-1.25),(-2.55,.85,1.25),.05,'wood',BED,6);g.tube([(-2.55,.98,.0),A+d*-.4],.028,'cloth',ROPC,5)
    for k in range(5): z=-.34+k*.17;g.lathe([(.13,0),(.165,.02),(.165,.10),(.13,.12)],'cloth',ROPC,10) if 0 else rcyl(g,(-2.55,.85,z-.06),(-2.55,.85,z+.06),.16,'cloth',ROPC*(.9+.1*(k%2)),10)
    return g
def cann(seed=0,kind=0):
    """old cannon, muzzle to -z: 0 bronze on big wheels, 1 iron on a low garrison carriage"""
    g=G();r=rnd(seed);t,l=((BRZ,'metal'),(hx('46484a'),'metal'))[kind];R=.155;p=[(0,-.16),(.05,-.15),(.06,-.10),(.03,-.06),(.10,-.02),(R*1.28,.0),(R*1.34,.06),(R*1.18,.09),(R*1.16,.50),(R*1.24,.52),(R*1.24,.58),(R*1.08,.60),(R*1.02,1.02),(R*1.10,1.04),(R*1.10,1.09),(R*.98,1.11),(R*.86,1.86),(R*.94,1.89),(R*1.14,1.98),(R*1.08,2.05),(R*.62,2.06)];L=G();L.lathe(p,l,t*1.05,18,k=.45);L.lathe([(R*.62,2.06),(R*.60,1.6)],'plain',hx('0c0a08'),14);L.lathe([(R*.6,1.62),(0,1.62)][::-1],'plain',hx('0c0a08'),14)
    rcyl(L,(-.30,.86,0),(.30,.86,0),.052,l,t,10)
    for z in (.68,): L.tube([(-.06,z,-R*1.05),(-.06,z+.0,-R*1.05-.10),(.06,z,-R*1.05-.10),(.06,z,-R*1.05)],.022,l,t*.9,5) if 0 else None
    if kind==0:
        H=.98;g.join(L,mv(0,H,.86,rx=-math.pi/2+.07))
        for sg in (1,-1):
            q=.24;g.join(swheel(.74,.085,12),mv(sg*.52,.75,.03,rz=math.pi/2));P=[(sg*q,H+.10,-.42),(sg*q,H-.02,.55),(sg*q*.9,.62,1.25),(sg*q*.7,.16,2.15)]
            for a,b in zip(P[:-1],P[1:]): bar(g,a,b,.08,.26,'wood',var(BEA,r,.06),n=1)
            for a in P[:3]: g.box(a[0]-.05,a[0]+.05,a[1]-.14,a[1]+.02,a[2]-.03,a[2]+.03,'metal',FER,skip='')
        rcyl(g,(-.62,.75,.03),(.62,.75,.03),.05,'wood',BED,8);B_(g,(-.24,.55,1.2),(.24,.55,1.2),.09,.12,None,r);B_(g,(-.18,.24,2.0),(.18,.24,2.0),.12,.16,None,r);g.tube([(-.10,.22,2.18),(-.10,.14,2.36),(.10,.14,2.36),(.10,.22,2.18)],.02,'metal',FER,6)
    else:
        H=.72;g.join(L,mv(0,H,.78,rx=-math.pi/2+.05))
        for sg in (1,-1):
            for i,(z0,z1,y1) in enumerate(((-.62,-.02,.74),(-.02,.36,.62),(.36,.74,.48),(.74,1.10,.36))): g.box(*sorted((sg*.20,sg*.32)),.16,y1,z0,z1,'wood',var(BEA,r,.08),.015)
            for z in (-.42,.86):
                L2=G();L2.lathe([(0,-.05),(.18,-.05),(.18,.05),(0,.05)],'wood',BEA*.85,14);g.join(L2,mv(sg*.42,.185,z,rz=math.pi/2))
        for z in (-.42,.86): g.box(-.34,.34,.13,.24,z-.07,z+.07,'wood',BED,.01)
        g.box(-.20,.20,.30,.38,-.5,1.0,'wood',BEA*.8,.01)
    return g
def balls(n=4,R=.075,seed=0):
    """pyramid of cannon balls in a frame"""
    g=G();s=R*2.02;w=n*s/2+.03;[g.box(*q,'wood',BEA*.8,0,skip='b') for q in ((-w-.04,w+.04,0,.06,-w-.04,-w),(-w-.04,w+.04,0,.06,w,w+.04),(-w-.04,-w,0,.06,-w,w),(w,w+.04,0,.06,-w,w))]
    for k in range(n):
        m=n-k
        for i in range(m):
            for j in range(m):
                if k==0 and 0<i<m-1 and 0<j<m-1 and m>2: continue
                g.join(ballo(R,'metal',hx('3a3c3e'),((i-(m-1)/2)*s,R+k*s*.71,(j-(m-1)/2)*s)))
    return g
def palis(L=3.,h=2.6,seed=0):
    """fence of pointed logs"""
    g=G();r=rnd(seed+2);n=round(L/.235)
    for i in range(n):
        x=-L/2+L*(i+.5)/n;q=.108+.016*r.random();H=h*(.94+.10*r.random());t=var(hx('a08a6c'),r,.16);z=.03*(r.random()-.5);g.lathe([(q*1.04,-.1),(q,H*.5),(q*.94,H-.26),(.015,H)],'oak' if 0 else 'wood',t,7,c=(x,z))
    for y in (h*.28,h*.72): g.tube([(-L/2,y,-.12),(-L/4,y+.01,-.135),(0,y-.01,-.12),(L/4,y,-.135),(L/2,y,-.12)],.05,'wood',hx('8a7458'),6)
    return g
def chev(L=2.6,seed=0):
    """spiked barrier"""
    g=G();r=rnd(seed+3);g.tube([(-L/2,.62,0),(L/2,.62,0)],.095,'wood',hx('8a7458'),8);n=int(L/.36)
    for i in range(n):
        x=-L/2+.18+(L-.36)*i/(n-1);s=1 if i%2 else -1;a=np.array([x,.02,s*.62]);b=np.array([x,1.28,-s*.66]);t=var(hx('a08a6c'),r,.12);d=b-a;g.tube([a,b-d*.16,b],[.048,.044,.006],'wood',t,6)
    return g
def mantl(seed=0):
    """shield of thick boards on two wheels; the front is -z"""
    g=G();r=rnd(seed+4);n=8;W2=1.05
    for i in range(n): x=-W2+2*W2*i/n;g.plank(x+.005,x+2*W2/n-.005,.12,2.05+.06*r.random(),-.05,.03,r,var(BEA,r,.2)*1.1)
    for y in (.45,1.62): g.box(-W2,W2,y,y+.16,.03,.10,'wood',BED,.01,skip='')
    for x in (-.75,.75): B_(g,(x,1.75,.08),(x,.10,1.15),.10,.12,None,r);B_(g,(x,.28,.05),(x,.16,1.12),.09,.11,None,r)
    B_(g,(-.8,.12,1.12),(.8,.12,1.12),.10,.10,None,r);rcyl(g,(-1.18,.34,.14),(1.18,.34,.14),.04,'wood',BED,6)
    for sg in (1,-1): L=G();L.lathe([(0,-.045),(.33,-.045),(.33,.045),(0,.045)],'wood',BEA*.85,14);bandr(L,.33,-.03,.06);g.join(L,mv(sg*1.12,.34,.14,rz=math.pi/2))
    g.box(-.32,.32,1.28,1.44,-.06,-.051,'plain',hx('0c0a08'),skip='klrtb');return g
def tentR(R=2.4,h=2.1,H=4.4,seed=0,c1='8c2420',c2='e4d6b4',cell='ban0'):
    """round pavilion with stripes; the entrance is at +z"""
    g=G();r=rnd(seed+5);n=24;A,B=hx(c1),hx(c2);a0=.28
    P=lambda q,rr,y:(rr*math.sin(q),y,rr*math.cos(q))
    for i in range(n):
        q0,q1=2*math.pi*i/n,2*math.pi*(i+1)/n;t=(A,B)[i%2]
        # roof with a soft bend
        Z=[(R*1.06,h),(R*.72,h+(H-h)*.28),(R*.36,h+(H-h)*.62),(.05,H)];M=np.array([[P(q,a,b) for q in (q0,(q0+q1)/2,q1)] for a,b in Z]);M[:3,1,1]-=.03;g.sheet(M,'cloth',t*1.02,flip=False,two=False);g.sheet(M-[0,.02,0],'cloth',t*.62,flip=True)
        # hanging edge
        E=np.array([[P(q,R*1.065,h+.02),P(q,R*1.075,h-(.14 if k!=1 else .32))] for k,q in enumerate((q0,(q0+q1)/2,q1))]).transpose(1,0,2)[::-1];g.sheet(E,'cloth',(B,A)[i%2]*1.02,flip=False,two=True)
        m=(q0+q1)/2;m=m if m<math.pi else m-2*math.pi
        if abs(m)<a0+.02: continue
        S=np.array([[P(q0,R*1.0,y),P((q0+q1)/2,R*1.0*(1-.035*(1-y/h)*0-.02),y),P(q1,R*1.0,y)] for y in (0,h*.5,h)]);S[0]*=[1.03,1,1.03];g.sheet(S,'cloth',t,flip=False,two=True)
    for sg in (1,-1): # flaps tied back
        q=sg*(a0+.0);p=np.array(P(q,R*1.0,0));o=np.array(P(q+sg*.16,R*1.10,0));M=np.array([[p+[0,h,0],p+[0,h,0]+(o-p)*.3],[p*[1,0,1]+[0,h*.52,0]+(o-p)*.25,p+[0,h*.52,0]+(o-p)*.62],[p+[0,.02,0],p+(o-p)*1.35+[0,.02,0]]]);g.sheet(M,'cloth',B*.96,two=True,flip=sg>0)
    g.tube([(0,0,0),(0,H+1.3,0)],.05,'wood',BEA,7);g.lathe([(.05,H+1.3),(.10,H+1.36),(.05,H+1.44),(0,H+1.5)],'metal',GOL,8);c=A;M=np.array([[(.05+1.15*u,H+1.22-.46*v*(1-.75*u)-.05*u,.12*math.sin(u*5)) for u in np.linspace(0,1,6)] for v in (0,.5,1)]);g.sheet(M,'cloth',c,two=True)
    for i in range(0,n,3):
        q=2*math.pi*i/n;m=q if q<math.pi else q-2*math.pi
        if abs(m)<.5: continue
        a,b=np.array(P(q,R*1.06,h)),np.array(P(q,R*1.06+1.05,.03));g.tube([a,b],.011,'cloth',ROPC,4);g.tube([b+[0,.18,0]+(b-a)*[-.02,0,-.02],b-[0,.1,0]],.022,'wood',BED,5)
    return g
def wagonc(seed=0):
    """covered wagon"""
    g=G();r=rnd(seed+6);y=.78
    for i in range(7): z=-.60+i*.2;g.plank(-1.5,1.5,y,y+.03,z-.095,z+.095,r,var(BEA,r,.2)*1.1)
    for sg in (1,-1):
        for k in range(2): g.plank(-1.52,1.52,y+.06+k*.22,y+.26+k*.22,sg*.70-.015,sg*.70+.015,r,var(BEA,r,.16)*1.08)
        for x in (-1.3,0,1.3): g.box(x-.035,x+.035,y-.05,y+.55,sg*.70+(.015 if sg>0 else -.055),sg*.70+(.055 if sg>0 else -.015),'wood',BED,skip='')
    for x in (-1.51,1.51): g.plank(x-.015,x+.015,y+.05,y+.30,-.70,.70,r,BEA)
    B_(g,(-1.4,y-.10,0),(3.1,y-.22,0),.12,.12,None,r)
    for x,R in ((-1.0,.62),(1.0,.52)):
        rcyl(g,(x,R,-.95),(x,R,.95),.05,'wood',BED,6);g.box(x-.09,x+.09,R,y,-.5,.5,'wood',BEA*.85)
        for sg in (1,-1): g.join(swheel(R,.08,10),mv(x,R,sg*.90,rx=math.pi/2))
    a=np.linspace(-.12,math.pi+.12,11);X=(-1.62,-1.3,-.65,0,.65,1.3,1.62);f=lambda x:1.045 if abs(x)<1.5 else 1.09
    M=np.array([[(x,y+.52+1.12*math.sin(q)*(1 if q>0 and q<math.pi else .9)*(f(x)-(.045 if x in (-.65,.65) else 0)),.76*math.cos(q)*f(x)) for q in a] for x in X]);C=np.array([[CRC*(.92+.10*r.random()) for _ in a] for _ in X]);g.sheet(M,'cloth',C,flip=False,two=True);g.T[-2]=g.T[-2]*.46
    for x in (-1.3,0,1.3): g.tube([(x,y+.50+1.09*math.sin(q),.745*math.cos(q)) for q in np.linspace(0,math.pi,9)],.022,'wood',BEA,4)
    g.join(sack(seed),mv(-.8,y+.03,-.2));g.join(sack(seed+1),mv(-.2,y+.03,.25,ry=1));g.join(crate(.5,.45,seed),mv(.7,y+.03,0,ry=.2));return g
def flagp(h=7.,cell='ban0',seed=0,w=1.15,H=2.6):
    """pole with a long banner"""
    g=G();g.lathe([(.17,0),(.17,.25),(.10,.32),(0,.32)],'ashlar',CSD,8);g.tube([(0,0,0),(0,h,0)],[.065,.045],'wood',BEA,7);g.lathe([(.045,h),(.09,h+.05),(.05,h+.14),(.02,h+.34),(0,h+.36)],'metal',GOL,8);g.tube([(-.08,h-.28,0),(w+.14,h-.28,0)],.028,'wood',BEA,5);g.join(banw(w,H,cell,seed,0),mv(w/2+.03,h-.30,0));return g
def banw(w=1.1,H=2.8,cell='ban0',seed=0,rod=1,two=1):
    """banner that hangs down from y=0"""
    g=G();u=atl(cell);x0,x1=u[:,0].min(),u[:,0].max();y0,y1=u[:,1].min(),u[:,1].max();nx,ny=5,6;M=np.array([[(-w/2+w*i/(nx-1),-H*j/ny,.05*math.sin(i*1.9+seed)*(j/ny)**.8+.05*math.sin(j*1.3+seed)*(j/ny)) for i in range(nx)] for j in range(ny+1)][::-1]);U=np.array([[(x0+(x1-x0)*i/(nx-1),y0+(y1-y0)*(1-j/ny)) for i in range(nx)] for j in range(ny+1)][::-1]);g.sheet(M,'atl',W,uv=U,flip=False,two=bool(two),k=1.) 
    if rod: g.tube([(-w/2-.12,.01,0),(w/2+.12,.01,0)],.026,'wood',BEA,6);[g.lathe([(0,-.05),(.05,0),(0,.05)],'metal',GOL,6,c=(0,0)) if 0 else g.join(ball_(.045,'metal',GOL,(sg*(w/2+.14),.01,0))) for sg in (1,-1)]
    return g
# --------------------------------------------------------- market and yards
def wellr(seed=0):
    """well with a tiled roof, winch and bucket"""
    g=G();r=rnd(seed+7);R=.95;n=20;g.lathe([(R+.24,0),(R+.24,.16),(R+.14,.18)],'ashlar',CSD,n);g.lathe([(R+.10,.18),(R+.08,.86)],'rubble',W,n);g.lathe([(R+.08,.86),(R+.18,.88),(R+.18,1.02),(R-.22,1.02),(R-.22,.86)],'ashlar',CST,n);g.lathe([(R-.20,.9),(R-.24,-.9)],'rubble',W*.55,n);g.lathe([(0,-.85),(R-.22,-.85)][::-1],'plain',hx('101412'),n)
    for sg in (1,-1): B_(g,(sg*(R+.02),.9,0),(sg*(R+.02),2.55,0),.17,.17,None,r);B_(g,(sg*(R+.02),2.0,0),(sg*(R-.45),2.55,0),.10,.12,None,r)
    B_(g,(-R-.25,2.60,0),(R+.25,2.60,0),.16,.18,None,r);L=roofg(2.5,2.1,1.0,.18,.06,seed,raf=0);g.join(L,mv(0,2.72,0))
    for sg in (1,-1): L=G();V=[(-1.05,0,0),(1.05,0,0),(0,1.0,0)];L.add(V,np.tile([0,0,1.],(3,1)),[(v[1],v[0]) for v in V],[(0,1,2)],'wood',BEA);g.join(L,mv(sg*1.24,2.72,0,ry=sg*math.pi/2))
    rcyl(g,(-R,1.72,0),(R,1.72,0),.10,'wood',BEA*.95,10);g.tube([(R+.08,1.72,0),(R+.30,1.72,0),(R+.30,1.42,0),(R+.52,1.42,0)],.024,'metal',FER,6)
    for k in range(4): rcyl(g,(-.20+k*.1,1.72,0),(-.12+k*.1,1.72,0),.125,'cloth',ROPC,10)
    g.tube([(0,1.62,.11),(0,1.24,.11)],.016,'cloth',ROPC,5);L=G();L.lathe([(.11,0),(.145,.27),(.125,.275),(.10,.05),(0,.05)],'wood',BEA*1.1,10);bandr(L,.118,.05,.03);bandr(L,.135,.19,.03);L.tube([(-.13,.26,0),(-.09,.40,0),(0,.45,0),(.09,.40,0),(.13,.26,0)],.01,'metal',FER,4);g.join(L,mv(0,.80,.11));return g
def noticeb(seed=0):
    """notice board with its own small roof"""
    g=G();r=rnd(seed+8)
    for sg in (1,-1): B_(g,(sg*.78,0,0),(sg*.78,2.15,0),.13,.13,None,r)
    for i in range(5): g.plank(-.74,.74,.95+i*.2,1.14+i*.2,-.03,.0,r,var(BEA,r,.2)*1.1)
    for y in (.90,1.94): g.box(-.80,.80,y,y+.07,-.05,.05,'wood',BED,.0)
    for sg in (1,-1): P=np.array([[(-1.0,2.16,sg*.42),(1.0,2.16,sg*.42)],[(-1.0,2.52,0),(1.0,2.52,0)]]);g.sheet(P,'rooft',TIL,uv=np.array([[(-1,0),(1,0)],[(-1,.6),(1,.6)]]),flip=sg<0,two=True)
    bar(g,(-1.02,2.54,0),(1.02,2.54,0),.08,.08,'rooft',TIL*.9)
    for x,y,w,h,c,a in ((-.42,1.16,.46,.60,'post1',.04),(.12,1.22,.42,.56,'post2',-.05),(.54,1.10,.30,.40,'post1',.07)): L=G();dec(L,c,0,0,w,h,.004);g.join(L,mv(x,y+h*.0,.0,rz=a))
    return g
def stocks(seed=0):
    """old wooden stocks on a platform"""
    g=G();r=rnd(seed+9)
    for i in range(7): z=-.7+i*.2;g.plank(-1.05,1.05,.22,.27,z,z+.19,r,var(BEA,r,.2)*1.1)
    g.box(-1.0,1.0,0,.22,-.66,.66,'wood',BED,skip='bt')
    for sg in (1,-1): B_(g,(sg*.78,.25,0),(sg*.78,1.75,0),.14,.14,None,r)
    for y0,y1 in ((1.12,1.32),(1.33,1.53)): g.box(-.72,.72,y0,y1,-.045,.045,'wood',var(BEA,r)*1.05,.012)
    for x,q in ((0,.10),(-.40,.055),(.40,.055)):
        for sg in (1,-1): L=G();L.lathe([(q,0),(0,0)],'plain',hx('14100c'),12);g.join(L,mv(x,1.325,sg*.060,rx=sg*math.pi/2))
    return g
def pumpk(n=5,seed=0):
    """pumpkins"""
    g=G();r=rnd(seed+10)
    for i in range(n):
        a=i*2.4;d=.20*math.sqrt(i)*1.25;R=.17+.10*r.random();t=(hx('d87a24'),hx('e09a34'),hx('b8602a'),hx('8a8a4a'))[int(r.integers(4))]*1.1;L=G();m=14;Z=[(-.0,.0),(.62,.02),(.98,.30),(1.0,.52),(.74,.80),(.22,.84),(.06,.76)];P=np.array([[(R*k*(1-.10*(j%2))*math.cos(2*math.pi*j/m),R*y*1.05,-R*k*(1-.10*(j%2))*math.sin(2*math.pi*j/m)) for j in range(m+1)] for k,y in Z]);L.sheet(P,'plaster',t,flip=False);L.tube([(0,R*.78,0),(.02,R*1.0,.02),(.06,R*1.10,.03)],[.022,.012],'wood',hx('6a7040'),5);g.join(L,mv(d*math.cos(a),0,d*math.sin(a),ry=r.random()*6))
    return g
def applb(seed=0,kind=0):
    """basket full of apples, pears or cabbages"""
    g=G();r=rnd(seed+11);R=.27;H=.30;t=hx('c8a468');g.lathe([(R*.78,0),(R,H*.55),(R*1.04,H),(R*.95,H+.015),(R*.9,H*.7),(0,H*.68)],'cloth',t*1.05,12);[g.lathe([(R*k,y-.014),(R*k+.022,y),(R*k,y+.014)],'wood',t*.8,12) for k,y in ((.88,.10),(1.02,H-.01))]
    C=(('c03a24','d8662c','a82a20'),('c8b83a','a8b048','d0a838'),('7a9a54','90aa60','6a8a48'))[kind%3];q=(.058,.060,.105)[kind%3]
    for i in range((17,17,6)[kind%3]): a=i*2.4;d=(R-.06)*math.sqrt((i+.3)/(17,17,6)[kind%3]);g.join(ball_(q,'plain' if kind<2 else 'cloth',hx(C[int(r.integers(3))])*(.9+.2*r.random()),(d*math.cos(a),H*.80+q*.5+.05*(1-d/R),d*math.sin(a))))
    return g
def sheaf(n=3,seed=0):
    """sheaves of straw leaning on each other"""
    g=G();r=rnd(seed+12)
    for i in range(n):
        a=6.283*i/n+.4*r.random();L=G();t=var(hx('d8b868'),r,.1);L.lathe([(.27,0),(.20,.30),(.115,.62),(.17,.92),(.24,1.18),(.10,1.26),(0,1.22)],'cloth',t,11);L.U[-1]=L.U[-1]*[3.,1.];L.lathe([(.125,.58),(.145,.62),(.125,.66)],'wood',hx('a08040'),10);u=atl('straw')
        for k in range(6): q=k*1.05;c,s=math.cos(q),math.sin(q);o=np.array([c*.10,.72,s*.10]);h=np.array([-s,0,c])*.24;b=np.array([c*.26,.62,s*.26]);L.quad(o-h*.6,o+h*.6,o+h+b,o-h+b,'atl',W,uv=u,n=(c*.6,.7,s*.6),k=2.);L.quad(o+h*.6,o-h*.6,o-h+b,o+h+b,'atl',W*.92,uv=u,n=(c*.6,.7,s*.6),k=2.)
        g.join(L,mv(.30*math.cos(a),0,.30*math.sin(a),ry=0,rx=-.20*math.sin(a),rz=.20*math.cos(a)))
    return g
def hayrk(seed=0,R=1.35,h=2.7):
    """round hay rick"""
    g=G();r=rnd(seed+13);t=hx('cfae62');L=G();L.lathe([(R*.94,0),(R*1.04,.42),(R*.99,.46),(R*1.08,.92),(R*1.01,.97),(R*1.02,1.24),(R*.90,1.30),(R*.80,1.62),(R*.70,1.66),(R*.52,2.04),(R*.42,2.08),(R*.20,2.46),(0,h)],'cloth',t,18);L.fin();r2=rnd(seed);V=L.V;V+=r2.normal(size=V.shape)*.035*(V[:,1:2]>.1) if 0 else 0;L.U[:]=L.U*[2.4,1.4];g.join(L);u=atl('straw')
    for i in range(46):
        a=r.random()*6.283;y=.05+1.95*r.random()**.8;q=np.interp(y,[0,.5,1.,1.35,h*.76],[R*.92,R*1.02,R*1.06,R*.92,R*.55]);c,s=math.cos(a),math.sin(a);o=np.array([c*q*.98,y,s*q*.98]);w=.30+.2*r.random();hh=np.array([-s,0,c])*w;b=np.array([c*.14,-w*.9,s*.14]);tt=W*(.8+.35*r.random());g.quad(o+b-hh,o+b+hh,o+hh,o-hh,'atl',tt,uv=u[[2,3,0,1]],n=(c*.8,.5,s*.8),k=2.);g.quad(o+b+hh,o+b-hh,o-hh,o+hh,'atl',tt*.9,uv=u[[3,2,1,0]],n=(c*.8,.5,s*.8),k=2.) if i%2 else None
    g.tube([(0,h-.2,0),(0,h+.5,0)],.04,'wood',BEA,5);return g
def scarec(seed=0):
    """scarecrow"""
    g=G();g.tube([(0,0,0),(0,1.95,0)],.035,'wood',BEA,6);g.tube([(-.78,1.42,0),(.78,1.46,0)],.028,'wood',BEA,5);L=G();c=hx(('6a4a34','4a5a6a')[seed%2]);L.lathe([(.27,.62),(.25,.95),(.22,1.35),(.16,1.52),(.07,1.56)],'cloth',c,10);L.V[-1]=L.V[-1]*[1.15,1,.62];g.join(L)
    for sg in (1,-1):
        P=np.array([(sg*.16,1.46,0),(sg*.72,1.44,0)]);g.tube(P,[.10,.075],'cloth',c*.95,7);u=atl('straw');o=np.array([sg*.72,1.44,0])
        for s2 in (1,-1): g.quad(*[o+q for q in ((0,-.10*s2,0),(0,.10*s2,0),(sg*.26,.12*s2,.03),(sg*.26,-.12*s2,.03))],'atl',W,uv=u,k=2.)
    g.join(ball_(.15,'cloth',hx('d8bc84'),(0,1.76,0),1.1));L=G();L.lathe([(.30,0),(.16,.03),(.13,.20),(.02,.30),(0,.30)],'cloth',hx('8a6a3a'),12);g.join(L,mv(0,1.84,0,rz=.12));return g
def beeh(seed=0):
    """straw beehive on a stand"""
    g=G()
    for x in (-.24,.24):
        for z in (-.20,.20): g.tube([(x,0,z),(x*.9,.45,z*.9)],.028,'wood',BEA,5)
    g.box(-.36,.36,.44,.49,-.32,.32,'wood',BEA,.01);P=[(.27,.49)]
    for i in range(9): y=.49+.056*i;R=.29*math.sqrt(max(.03,1-(i/9.4)**2.3));P+=[(R,y+.012),(R*1.04,y+.028),(R*.985,y+.052)]
    P+=[(.05,1.0),(0,1.01)];g.lathe(P,'cloth',hx('cfa860'),12);g.quad((-.07,.50,.285),(.07,.50,.285),(.05,.57,.29),(-.05,.57,.29),'plain',hx('120c06'),n=(0,0,1));return g
def millw(R=2.3,w=.95,seed=0):
    """water wheel, axle along x"""
    g=G();r=rnd(seed+14);n=16
    for x in (-w/2,w/2):
        L=G();L.lathe([(R-.34,-.045),(R,-.045),(R,.045),(R-.34,.045),(R-.34,-.045)],'wood',hx('6a5c4c'),24);g.join(L,mv(x,0,0,rz=math.pi/2))
        for i in range(8): a=i*math.pi/4;bar(g,(x,.1*math.cos(a),.1*math.sin(a)),(x,(R-.2)*math.cos(a),(R-.2)*math.sin(a)),.09,.12,'wood',var(hx('6a5c4c'),r,.1),up=(1,0,0))
    for i in range(n): a=i*2*math.pi/n;c,s=math.cos(a),math.sin(a);bar(g,(-w/2,(R-.06)*c,(R-.06)*s),(w/2,(R-.06)*c,(R-.06)*s),.05,.44,'wood',var(hx('6e6858'),r,.18),up=(0,c,s))
    rcyl(g,(-w/2-.9,0,0),(w/2+.5,0,0),.15,'wood',BED,10);[bandr(g,.15,0,.05) for _ in ()];return g
def lantn(s=1.):
    """iron lantern; hangs from y=0"""
    g=G();t=FER;g.tube([(0,0,0),(0,-.07*s,0)],.012*s,'metal',t,4);g.lathe([(.125*s,-.20*s),(.09*s,-.12*s),(.03*s,-.07*s),(0,-.07*s)],'metal',t,8);g.lathe([(0,-.52*s),(.10*s,-.52*s),(.115*s,-.48*s),(.10*s,-.46*s)],'metal',t,8);g.lathe([(.085*s,-.47*s),(.095*s,-.20*s)],'plain',hx('ffcf82')*1.2,8,k=-1.)
    for i in range(4): a=.785+i*1.571;g.tube([(.10*s*math.cos(a),-.47*s,.10*s*math.sin(a)),(.11*s*math.cos(a),-.20*s,.11*s*math.sin(a))],.010*s,'metal',t,4)
    return g
def lantp(h=2.7,seed=0):
    """wooden post with a lantern on an iron arm; the arm points to +z"""
    g=G();r=rnd(seed);g.box(-.17,.17,0,.24,-.17,.17,'ashlar',CSD,.03,skip='b');g.box(-.075,.075,.2,h,-.075,.075,'wood',var(BEA,r),.015,skip='b');g.box(-.10,.10,h,h+.05,-.10,.10,'wood',BED,.01);g.tube([(0,h-.18,.07),(0,h-.10,.32),(0,h-.12,.60)],.018,'metal',FER,5);g.tube([(0,h-.62,.07),(0,h-.40,.24),(0,h-.12,.38)],.014,'metal',FER,5);g.join(lantn(1.1),mv(0,h-.12,.56));return g
def lantw(seed=0):
    """lantern on the wall: z=0 the wall, y=0 the middle of the plate"""
    g=G();g.box(-.05,.05,-.18,.16,-.01,.022,'metal',FER,.004,skip='k');g.tube([(0,.08,.02),(0,.22,.16),(0,.18,.34)],.016,'metal',FER,5);g.tube([(0,-.12,.02),(0,.04,.12),(0,.18,.20)],.012,'metal',FER,4);g.join(lantn(1.),mv(0,.18,.34));return g
def torchi(seed=0):
    """torch in an iron ring on the wall"""
    g=G();g.box(-.055,.055,-.22,.16,-.01,.02,'metal',FER,.004,skip='k')
    for y,z in ((-.14,.10),(.08,.145)): g.tube([(0,y,.01),(0,y,z)],.014,'metal',FER,5);L=G();L.lathe([(.036,-.014),(.052,-.014),(.052,.014),(.036,.014)],'metal',FER,8);g.join(L,mv(0,y,z+.02))
    g.tube([(0,-.36,.09),(0,.30,.205)],[.024,.032],'wood',BEA,6);q=G();q.lathe([(.034,0),(.060,.04),(.068,.13),(.055,.19),(0,.21)],'cloth',hx('4a3a28'),8);g.join(q,mv(0,.26,.20,rx=.17));g.join(flames(.07,.38,seed,4,1),mv(0,.40,.23));return alive(g)
def basf(seed=0,h=1.25):
    """iron fire basket on three legs"""
    g=G();r=rnd(seed+15);R=.27
    for i in range(3): a=i*2.094+.3;c,s=math.cos(a),math.sin(a);g.tube([(c*.42,0,s*.42),(c*.12,h*.55,s*.12),(c*.24,h-.2,s*.24)],.022,'metal',FER,5)
    for y,q in ((h-.38,.17),(h-.18,.245),(h,.29)): g.lathe([(q+.02,y-.018),(q+.02,y+.018),(q,y+.018),(q,y-.018)],'metal',FER,10)
    for i in range(9): a=i*.698;c,s=math.cos(a),math.sin(a);g.tube([(c*.14,h-.44,s*.14),(c*.25,h-.18,s*.25),(c*.31,h+.05,s*.31)],.013,'metal',FER,4)
    g.lathe([(0,h-.42),(.17,h-.40)][::-1],'metal',FER,10);q=G()
    for i in range(7): a=i*2.4;d=.17*math.sqrt(i/7);q.join(rockm(.09+.03*r.random(),seed+i,(1,.7,1),'plain',(hx('241c18'),hx('5a2a14'))[i%2],36),mv(d*math.cos(a),h-.18+.03*(i%3),d*math.sin(a)))
    g.join(q);g.join(flames(.22,.75,seed,6),mv(0,h-.14,0));return alive(g)
def candl(n=5,seed=0,s=1.,fl=1):
    """group of candles"""
    g=G();r=rnd(seed+16)
    for i in range(n):
        a=i*2.4;d=.085*s*math.sqrt(i);h=(.10+.16*r.random())*s;q=(.020+.010*r.random())*s;x,z=d*math.cos(a),d*math.sin(a);g.lathe([(q*1.6,0),(q*1.1,.012),(q,h*.5),(q*.95,h),(0,h-.004)],'plain',hx('efe4c8'),7,c=(x,z),k=.3)
        if fl: g.join(flames(.012*s,.055*s,seed+i,1,1),mv(x,h,z))
    return alive(g) if fl else g
def candst(seed=0,h=1.5,n=5):
    """tall iron candle stand"""
    g=G();t=FER
    for i in range(3): a=i*2.094;g.tube([(0,.30,0),(.16*math.cos(a),.16,.16*math.sin(a)),(.25*math.cos(a),.0,.25*math.sin(a))],.016,'metal',t,5)
    g.tube([(0,.28,0),(0,h,0)],.018,'metal',t,6);g.join(ball_(.04,'metal',t,(0,h*.55,0)));P=[(0,0)]+[(.24*math.cos(i*6.283/(n-1)),.24*math.sin(i*6.283/(n-1))) for i in range(n-1)]
    for i,(x,z) in enumerate(P):
        y=h+(.10 if i==0 else 0)
        if i: g.tube([(0,h-.14,0),(x*.7,h-.12,z*.7),(x,y,z)],.011,'metal',t,4)
        else: g.tube([(0,h-.05,0),(0,y,0)],.014,'metal',t,4)
        g.lathe([(.01,y-.01),(.045,y+.006),(.045,y+.014),(0,y+.01)],'metal',t,8,c=(x,z));g.lathe([(.017,y+.01),(.016,y+.15),(0,y+.148)],'plain',hx('efe4c8'),6,c=(x,z));g.join(flames(.013,.062,seed+i,1,1),mv(x,y+.148,z))
    return alive(g)
# --------------------------------------------------------- smithy
def forge(seed=0):
    """smith's hearth with a hood; back wall at z=0, front +z"""
    g=G();r=rnd(seed+17);w=1.0;g.box(-w,w,0,.80,.02,1.35,'rubble',W,.03,skip='kb');g.box(-w-.06,w+.06,.80,.92,.0,1.42,'ashlar',CSD,.02,skip='k');L=G()
    for i in range(16): a=i*2.4;d=.40*math.sqrt(i/16);L.join(rockm(.085+.03*r.random(),seed+i,(1,.6,1),'plain',(hx('1c1816'),hx('2c2420'),hx('7a2c10'))[i%3],36),mv(d*math.cos(a)*1.3,.95,.72+d*math.sin(a)))
    g.join(L);g.join(flames(.22,.34,seed,5),mv(0,.95,.72));Z=G()
    for sg in (1,-1): B_(g,(sg*(w-.08),.9,1.28),(sg*(w-.08),1.95,1.28),.12,.12,None,r)
    y0,y1=1.92,3.25;a=[(-w-.05,1.45),(w+.05,1.45)];b=[(-.34,.62),(.34,.62)];F=[(-w-.05,y0,1.45),(w+.05,y0,1.45),(.34,y1,.62),(-.34,y1,.62)];g.quad(*F,'plaster',PLC*.86);g.quad((w+.05,y0,1.45),(w+.05,y0,0),(.34,y1,0),(.34,y1,.62),'plaster',PLC*.82);g.quad((-w-.05,y0,0),(-w-.05,y0,1.45),(-.34,y1,.62),(-.34,y1,0),'plaster',PLC*.82);g.quad((-w-.05,y0,0),(w+.05,y0,0),(w+.05,y0,1.45),(-w-.05,y0,1.45),'plain',hx('1a1512'),n=(0,-1,0));g.box(-w-.10,w+.10,y0-.10,y0+.06,1.36,1.50,'wood',BED,.01)
    for sg in (1,-1): g.box(*sorted((sg*(w+.10),sg*(w-.02))),y0-.10,y0+.06,.0,1.36,'wood',BED,skip='k')
    return alive(g)
def bellow(seed=0):
    """big bellows on a frame, nozzle to -x"""
    g=G();r=rnd(seed+18);y=.86
    for sg in (1,-1): B_(g,(.9,0,sg*.36),(.9,1.5,sg*.36),.09,.09,None,r);B_(g,(-.15,0,sg*.22),(-.15,y,sg*.22),.08,.08,None,r)
    B_(g,(.9,1.46,-.4),(.9,1.46,.4),.09,.09,None,r);P=[(-.45,.05),(-.1,.20),(.35,.36),(.75,.40),(1.0,.26)];n=len(P)
    for k,yy in ((0,y),(1,y+.42)):
        T=[(x,yy+(.0 if k==0 else -.30+.34*(x+.45)/1.45*1.),z) for x,z in P]+[(x,yy+(.0 if k==0 else -.30+.34*(x+.45)/1.45*1.),-z) for x,z in P[::-1]];c=np.mean(T,0)
        for s_ in (0,.035): g.add([np.array(t)+[0,s_,0] for t in T],np.tile([0,1. if s_ else -1.,0],(10,1)),[(t[0],t[2]) for t in T],[((0,i+1,i) if not s_ else (0,i,i+1)) for i in range(1,9)] if 0 else [((0,i,i+1) if s_ else (0,i+1,i)) for i in range(1,9)],'wood',BEA*1.1);
        g.F[-1]=g.F[-1];g.F[-2]=g.F[-2]
    R=[(x,z) for x,z in P]+[(x,-z) for x,z in P[::-1]]
    top=lambda x:.12+.34*(x+.45)/1.45
    M=[]
    for v in np.linspace(0,1,7): M.append([(x*(1 if 1 else 0),y+.03+top(x)*v,z*(1.0+(.10 if int(round(v*6))%2 else -.10))) for x,z in R+R[:1]])
    g.sheet(np.array(M),'cloth',hx('5a3c28'),two=True);g.tube([(-.42,y+.08,0),(-.85,y+.04,0)],[.055,.028],'metal',FER,8);g.tube([(1.0,y+.45,0),(1.55,y+.62,0)],.022,'wood',BEA,5);return g
def anvil(seed=0):
    """anvil on a block with hammer and a glowing blade"""
    g=G();r=rnd(seed+19);g.lathe([(.27,0),(.25,.10),(.245,.50),(.24,.54),(0,.54)],'wood',BEA*1.15,12);bandr(g,.246,.10,.05);bandr(g,.243,.42,.05);t=hx('4c5054');z=.54;g.box(-.17,.17,z,z+.05,-.12,.12,'metal',t,.012);g.box(-.085,.085,z+.05,z+.16,-.055,.055,'metal',t*.95,.0);P=[(-.20,-.07),(.16,-.07),(.16,.07),(-.20,.07)];g.box(-.20,.17,z+.16,z+.26,-.075,.075,'metal',t*1.15,.012);L=G();L.lathe([(.068,0),(.055,.10),(.028,.20),(.006,.27)],'metal',t*1.15,10,k=.3);g.join(L,mv(.17,z+.205,0,rz=-math.pi/2));B_(g,(-.06,z+.285,.02),(.12,z+.285,-.38),.028,.028,BEA*1.2,r);g.box(-.11,-.01,z+.262,z+.315,-.02,.06,'metal',t*.9,.006);g.box(-.02,.05,z+.262,z+.275,-.03,.42,'metal',STLM,.0);g.box(-.02,.05,z+.2625,z+.2755,-.03,.10,'plain',hx('ff7a28')*1.1,k=-1.);return g
def grinds(seed=0):
    """grindstone with a crank and a trough"""
    g=G();r=rnd(seed+20);L=G();L.lathe([(0,-.06),(.36,-.06),(.36,.06),(0,.06)],'ashlar',CSD*.95,18);g.join(L,mv(0,.72,0,rz=math.pi/2));rcyl(g,(-.36,.72,0),(.42,.72,0),.022,'metal',FER,6);g.tube([(.42,.72,0),(.42,.94,0),(.56,.94,0)],.016,'metal',FER,5)
    for x in (-.24,.24): B_(g,(x,0,-.46),(x,.76,-.04),.07,.09,None,r);B_(g,(x,0,.46),(x,.76,.04),.07,.09,None,r);g.box(x-.045,x+.045,.66,.78,-.10,.10,'wood',BED,.01)
    g.box(-.20,.20,.26,.42,-.34,.34,'wood',BEA*.9,.01);g.quad((-.17,.425,.31),(.17,.425,.31),(.17,.425,-.31),(-.17,.425,-.31),'plain',hx('26343a'),n=(0,1,0),k=.8);return g
def sword(L=.95,seed=0,t=STLM):
    """sword with the point up, y=0 the guard"""
    g=G();w=.027
    for sg in (1,-1): g.sheet(np.array([[(-w,.02,0),(0,.02,sg*.006),(w,.02,0)],[(-w*.86,L*.86,0),(0,L*.86,sg*.005),(w*.86,L*.86,0)],[(0,L,0),(0,L,0),(0,L,0)]]),'metal',t,flip=sg<0,k=.8)
    g.box(-.105,.105,-.012,.018,-.014,.014,'metal',(BRS2,FER,STLD)[seed%3],.004);g.tube([(0,-.16,0),(0,0,0)],.016,'cloth',(hx('4a2c1c'),hx('2a2a30'),hx('6a3028'))[seed%3],6);g.join(ball_(.028,'metal',(BRS2,FER,STLD)[seed%3],(0,-.185,0)));return g
def polea(h=2.15,kind=0,seed=0):
    """pole weapon standing up: 0 spear, 1 halberd, 2 axe"""
    g=G();r=rnd(seed);g.tube([(0,0,0),(0,h*.88,0)],.018,'wood',BEA*1.1,6);y=h*.88;t=STLM
    def pl(P,th=.012):
        n=len(P);c=np.mean(P,0)
        for sg in (1,-1): g.add([(x,yy,sg*th*(0 if i%n and 0 else 1)) for i,(x,yy) in enumerate(P)],np.tile([0,0,float(sg)],(n,1)),P,[((0,i,i+1) if sg>0 else (0,i+1,i)) for i in range(1,n-1)],'metal',t,k=.7)
    if kind==0: pl([(-.012,y),(.012,y),(.042,y+.08),(0,y+.27),(-.042,y+.08)]);g.lathe([(.025,y-.07),(.02,y+.02)],'metal',FER,6)
    elif kind==1: pl([(-.012,y),(.012,y),(.022,y+.10),(0,y+.36),(-.022,y+.10)]);pl([(.012,y-.12),(.12,y-.20),(.215,y-.16),(.235,y-.02),(.215,y+.10),(.12,y+.06),(.012,y+.02)]);pl([(-.012,y+.0),(-.10,y-.015),(-.20,y-.07),(-.10,y-.055),(-.012,y-.07)]);g.lathe([(.026,y-.14),(.026,y+.04)],'metal',FER,6)
    else: pl([(.012,y-.14),(.10,y-.20),(.19,y-.24),(.225,y-.07),(.19,y+.08),(.10,y+.02),(.012,y+.0)]);g.lathe([(.028,y-.16),(.028,y+.03),(0,y+.035)],'metal',FER,6)
    return g
def wrack(L=2.,seed=0,n=8):
    """rack with weapons against a wall (z=0), front +z"""
    g=G();r=rnd(seed+21)
    for sg in (1,-1): g.box(sg*L/2-.05,sg*L/2+.05,0,1.42,.05,.17,'wood',var(BEA,r),.01)
    for y in (.16,1.22): g.box(-L/2,L/2,y,y+.08,.06,.16,'wood',BEA*.95,.01)
    g.box(-L/2,L/2,0,.08,.03,.42,'wood',BED,.01,skip='b')
    for i in range(n):
        x=-L/2+.16+(L-.32)*i/(n-1);k=int(r.integers(5))
        if k<3: g.join(polea(2.0+.25*r.random(),k,seed+i),mv(x,.08,.30,rx=-.105,ry=(r.random()-.5)*.8))
        else: g.join(sword(.95,seed+i),mv(x,.08+.98,.235,rx=math.pi-.13))
    return g
def trophy(seed=0,k=0):
    """shield with two crossed weapons; z=0 the wall"""
    g=G()
    for sg in (1,-1): L=polea(1.9,1,seed) if k==0 else sword(1.15,seed);g.join(L,mv(-sg*(.62 if k==0 else .40),-.86 if k==0 else -.34,.03,rz=-sg*.66,s=(sg,1,1)) if sg>0 else mv(-sg*(.62 if k==0 else .40),-.86 if k==0 else -.34,.045,rz=-sg*.66))
    g.join(shieldw(.62,seed),mv(0,-.02,.07));return g
def shieldw(w=.62,seed=0):
    """painted shield: middle at y=0"""
    g=G();u=atl('shi%d'%(seed%3));x0,x1=u[:,0].min(),u[:,0].max();y0,y1=u[:,1].min(),u[:,1].max();h=w*1.18;S=[(-.5,.5),(.5,.5),(.5,.02),(.40,-.22),(.20,-.42),(0,-.52),(-.20,-.42),(-.40,-.22),(-.5,.02)];P=[(a*w,b*h,.0) for a,b in S];C=(0,.06*h,.055);V=[C]+P;N=[(0,0,1)]+[(a*.5,b*.4,.85) for a,b in S];n=len(P);g.add(V,np.array(N)/np.linalg.norm(N,axis=1)[:,None],[(x0+(x1-x0)*(p[0]/w+.5)*1.,y0+(y1-y0)*((p[1]/h+.52)/1.02)) for p in V],[(0,(i+1)%n+1,i+1) for i in range(n)],'atl',W,k=.4);g.tube(P+P[:1],.014,'metal',BRS2 if seed%2 else FER,4);return g
# --------------------------------------------------------- halls and rooms
def heartf(w=2.4,h=1.75,seed=0,fire=1,top=3.4,cell=None):
    """great stone fireplace against a wall (z=0), front +z"""
    g=G();r=rnd(seed+22);d=.62;q=w/2
    for sg in (1,-1):
        a,b=sorted((sg*q,sg*(q+.36)));g.box(a,b,0,h,.0,d,'ashlar',CST,.025,skip='kb');g.box(a-.05,b+.05,0,.22,.0,d+.07,'ashlar',CSD,.025,skip='kb');g.box(a-.03,b+.03,h-.42,h-.20,.0,d+.10,'ashlar',CST,.03,skip='k');g.box(a-.04,b+.04,h-.20,h,.0,d+.20,'ashlar',CST,.03,skip='k')
    g.box(-q-.44,q+.44,h,h+.34,0,d+.24,'ashlar',CST*1.02,.03,skip='k');g.box(-q-.54,q+.54,h+.34,h+.46,0,d+.34,'ashlar',CST,.03,skip='k');g.quad((-q,0,.03),(q,0,.03),(q,h,.03),(-q,h,.03),'rubble',hx('4a4038'),n=(0,0,1));g.quad((-q,.01,d),(q,.01,d),(q,.01,.03),(-q,.01,.03),'cobble',W*.6,n=(0,1,0))
    for sg in (1,-1): Q=[(sg*q,0,.03),(sg*q,0,d),(sg*q,h,d),(sg*q,h,.03)];g.quad(*(Q if sg<0 else Q[::-1]),'rubble',hx('6a5a4c'),n=(-sg,0,0))
    g.quad((-q,h,.03),(q,h,.03),(q,h,d),(-q,h,d),'plain',hx('0e0b09'),n=(0,-1,0));y0=h+.46;w1,w2=q+.36,q*.55;d1,d2=d+.16,.30;F=[(-w1,y0,d1),(w1,y0,d1),(w2,top,d2),(-w2,top,d2)];g.quad(*F,'plaster',PLC*.94);g.quad((w1,y0,d1),(w1,y0,0),(w2,top,0),(w2,top,d2),'plaster',PLC*.9);g.quad((-w1,y0,0),(-w1,y0,d1),(-w2,top,d2),(-w2,top,0),'plaster',PLC*.9)
    f=np.subtract(F[3],F[0]);f=(np.add(F[3],F[2])/2-np.add(F[0],F[1])/2);m=np.add(F[0],F[1])/2+f*.42;an=math.atan2(f[2],f[1]);g.join(shieldw(min(.95,top-y0-.35),seed),mv(m[0],m[1],m[2]+.03,rx=an))
    for x in (-q*.55,q*.55): g.box(x-.03,x+.03,0,.30,.12,.50,'metal',FER,.0);g.tube([(x,.0,.52),(x,.42,.54)],.022,'metal',FER,5);g.join(ball_(.04,'metal',BRS2,(x,.45,.54)))
    for i,(z,y) in enumerate(((.20,.34),(.36,.34),(.28,.46))): g.tube([(-q*.80,y,z),(q*.78,y+.02,z+.02*(i-1))],.075,'wood',hx('3a2a20'),7)
    if fire: L=G();[L.join(flames(.17,.62+.2*r.random(),seed+i,4,1),mv(x,.40,.27)) for i,x in enumerate(np.linspace(-q*.5,q*.5,3))];g.join(L);return alive(g)
    return g
def wheelc(R=.95,seed=0,n=8,ch=1.6):
    """chandelier from a wheel; hangs from y=0"""
    g=G();y=-ch;L=G();L.lathe([(R-.07,-.05),(R+.02,-.05),(R+.02,.05),(R-.07,.05),(R-.07,-.05)],'wood',BEA*.95,20);bandr(L,R+.02,-.02,.04,n=20)
    for i in range(3): a=i*math.pi/3;bar(L,(math.cos(a)*(R-.05),0,math.sin(a)*(R-.05)),(-math.cos(a)*(R-.05),0,-math.sin(a)*(R-.05)),.07,.07,'wood',BEA*.9)
    g.join(L,mv(0,y,0))
    for i in range(4): a=i*math.pi/2+.4;g.tube([(math.cos(a)*(R-.02),y+.05,math.sin(a)*(R-.02)),(0,-ch*.34,0)],.011,'metal',FER,4)
    g.tube([(0,-ch*.34,0),(0,0,0)],.014,'metal',FER,4)
    for i in range(n): a=i*6.283/n;x,z=R*math.cos(a)*.985,R*math.sin(a)*.985;g.lathe([(.012,y+.05),(.05,y+.066),(.05,y+.075),(0,y+.07)],'metal',FER,7,c=(x,z));g.lathe([(.019,y+.07),(.018,y+.20),(0,y+.198)],'plain',hx('efe4c8'),6,c=(x,z));g.join(flames(.014,.070,seed+i,1,1),mv(x,y+.198,z))
    return alive(g)
def mug(g,x,y,z,r,t=None): t=hx(('b8875a','9aa0a4','a86a3a')[int(r.integers(3))]) if t is None else t;g.lathe([(.042,0),(.044,.11),(.036,.112),(.034,.085),(0,.085)],'wood' if t[0]>t[2]*1.3 else 'metal',t,8,c=(0,0)) if 0 else g.join(_mug(t),mv(x,y,z,ry=r.random()*6))
def _mug(t): L=G();L.lathe([(.040,0),(.044,.02),(.042,.105),(.034,.107),(.032,.085),(0,.084)],'wood' if t[0]>t[2]*1.25 else 'metal',t,8);L.tube([(.042,.09,0),(.075,.08,0),(.075,.035,0),(.043,.025,0)],.008,'metal',t*.8,4);return L
def feast(g,L,w,y,r,k=1.):
    """mugs, plates, bread, meat, candles on a table top"""
    n=max(2,int(L/.62*k))
    for i in range(n):
        x=-L/2+.3+(L-.6)*(i+.5*r.random())/max(1,n-1)*.96
        for sg in (1,-1):
            z=sg*(w/2-.17)
            if r.random()<.72: g.lathe([(.05,y),(.11,y+.012),(.105,y+.016),(0,y+.008)],'metal' if r.random()<.5 else 'wood',STLM if r.random()<.4 else hx('b08a5a'),10,c=(x,z));r.random()<.6 and g.join(ball_(.045+.02*r.random(),'cloth',hx(('b07a3c','8a4a2a','c8a050')[int(r.integers(3))]),(x,y+.03,z),.6))
            if r.random()<.7: g.join(_mug(hx(('b8875a','9aa0a4','a86a3a')[int(r.integers(3))])),mv(x+.16,y,z-.05*sg,ry=r.random()*6))
        q=r.random();x+=.12
        if q<.25: g.join(ball_(.10,'cloth',hx('b8803c'),(x,y+.05,0),.55))
        elif q<.45: g.join(candl(3,int(r.integers(9)),.8),mv(x,y,0))
        elif q<.62: g.lathe([(.05,y),(.085,y+.08),(.07,y+.18),(.035,y+.23),(.05,y+.27),(.03,y+.27)],'plain',hx('8a4a2c'),9,c=(x,0))
        elif q<.8: g.lathe([(.06,y),(.17,y+.05),(.165,y+.06),(0,y+.03)],'metal',BRS2,12,c=(x,0));L_=G();L_.lathe([(.0,-.12),(.05,-.09),(.075,0),(.05,.07),(.018,.10),(.016,.17),(.03,.19),(0,.20)],'cloth',hx('9a5a2c'),9);g.join(L_,mv(x,y+.10,0,rz=1.35,ry=r.random()*3))
def tabf(L=3.2,seed=0,w=.86,food=1.,bn=1):
    """long oak table with benches, laid"""
    g=G();r=rnd(seed+23);y=.76;m=4
    for i in range(m): z=-w/2+w*i/m;g.plank(-L/2,L/2,y-.055,y,z+.003,z+w/m-.003,r,var(BEA,r,.14)*1.25)
    for x in (-L/2+.42,L/2-.42): g.box(x-.05,x+.05,.10,y-.055,-.09,.09,'wood',BEA*.95);g.box(x-.055,x+.055,0,.10,-w/2+.06,w/2-.06,'wood',BED,.01);g.box(x-.05,x+.05,y-.14,y-.055,-w/2+.04,w/2-.04,'wood',BED);[B_(g,(x,.30,sg*.06),(x,y-.10,sg*(w/2-.12)),.06,.07,None,r) for sg in (1,-1)]
    g.box(-L/2+.42,L/2-.42,.24,.33,-.035,.035,'wood',BEA*.9)
    if bn:
        for sg in (1,-1):
            z=sg*(w/2+.33);g.plank(-L/2+.1,L/2-.1,.40,.45,z-.14,z+.14,r,var(BEA,r)*1.2)
            for x in (-L/2+.45,L/2-.45): B_(g,(x,0,z-.13),(x,.41,z-.05),.06,.06,None,r);B_(g,(x,0,z+.13),(x,.41,z+.05),.06,.06,None,r)
    if food: feast(g,L,w,y,r,food);return alive(g)
    return g
def tabr(seed=0,R=.52,food=1):
    """round tavern table with stools"""
    g=G();r=rnd(seed+24);y=.74;g.lathe([(0,y-.05),(R,y-.05),(R,y),(0,y)],'wood',BEA*1.25,16);g.lathe([(.09,.05),(.055,.2),(.075,.45),(.05,.60),(.12,y-.05)],'wood',BEA,9)
    for a in (0,1.571): L=G();L.box(-.36,.36,0,.07,-.045,.045,'wood',BED,.01);g.join(L,mv(0,0,0,ry=a))
    for i in range(3):
        a=i*2.094+.5+.4*r.random();L=G();L.lathe([(0,.40),(.17,.40),(.17,.45),(0,.45)],'wood',BEA*1.2,12)
        for j in range(3): b=j*2.094;L.tube([(.10*math.cos(b),.41,.10*math.sin(b)),(.16*math.cos(b),0,.16*math.sin(b))],.018,'wood',BED,5)
        g.join(L,mv((R+.24)*math.cos(a),0,(R+.24)*math.sin(a)))
    if food:
        for i in range(3): a=i*2.094+.5;g.join(_mug(hx(('b8875a','9aa0a4','a86a3a')[i])),mv(.33*math.cos(a),y,.33*math.sin(a),ry=a))
        g.join(candl(3,seed,.8),mv(0,y,0));return alive(g)
    return g
def barc(L=3.6,seed=0):
    """bar of the tavern: guests stand at -z"""
    g=G();r=rnd(seed+25);h=1.06;n=round(L/.21)
    for i in range(n): x=-L/2+L*i/n;g.plank(x+.003,x+L/n-.003,.10,h-.06,-.03,.0,r,var(BEA,r,.2)*1.15)
    g.box(-L/2,L/2,0,.12,-.05,.02,'wood',BED,.01,skip='kb') if 0 else g.box(-L/2,L/2,0,.12,-.06,.02,'wood',BED,.01,skip='b');g.box(-L/2-.05,L/2+.05,h-.06,h,-.16,.52,'wood',BEA*1.25,.012);[g.box(sg*L/2-.03,sg*L/2+.03,0,h-.06,-.03,.46,'wood',BEA,.0,skip='tb') for sg in (1,-1)];g.box(-L/2,L/2,.52,.56,.0,.44,'wood',BEA)
    for i in range(int(L/.55)):
        x=-L/2+.3+i*.55+.1*r.random();q=r.random()
        if q<.5: g.join(_mug(hx(('b8875a','9aa0a4','a86a3a')[int(r.integers(3))])),mv(x,h,.12+.2*r.random(),ry=r.random()*6))
        elif q<.7: g.lathe([(.05,h),(.09,h+.09),(.07,h+.19),(.035,h+.24),(.05,h+.28),(.03,h+.28)],'plain',hx('8a4a2c'),9,c=(x,.26))
        elif q<.85: g.join(candl(3,i,.9),mv(x,h,.24))
    for i in range(5): x=-L/2+.4+(L-.8)*i/4;g.lathe([(.05,.56),(.055,.80),(.02,.86),(.02,.92),(0,.92)],'plain',hx(('3a5a3a','6a3a20','2a3a4a')[i%3]),8,c=(x,.24),k=.6)
    g.join(cask(.26,.62),mv(L/2-.42,h+.26,.24,rx=math.pi/2)) if 0 else None;return alive(g)
def cask(R=.34,L=.9,seed=0):
    """barrel lying along z on two chocks with a tap at +z; y=0 its lower edge"""
    g=G();r=rnd(seed);Q=G();P=[(0,0),(R*.80,0),(R*.84,0),(R*.96,L*.25),(R,L*.5),(R*.96,L*.75),(R*.84,L),(R*.78,L),(R*.76,L-.04),(0,L-.04)];Q.lathe(P,'wood',BEA*1.12,14)
    for y,k in ((.03,.86),(L*.24,.965),(L*.70,.965),(L-.08,.86)): bandr(Q,R*k,y,.045,n=14)
    g.join(Q,mv(0,R+.05,-L/2,rx=math.pi/2));[g.box(-R*.9,R*.9,0,.10,z-.05,z+.05,'wood',BED,.01) for z in (-L*.28,L*.28)];g.tube([(0,R*.55,L/2-.03),(0,R*.55,L/2+.13)],.018,'metal',BRS2,6);g.box(-.012,.012,R*.55-.06,R*.55+.06,L/2+.07,L/2+.10,'metal',BRS2);return g
def caskr(n=3,seed=0):
    """barrels on a rack in two rows, taps at +z"""
    g=G();r=rnd(seed+26);s=.76
    for i in range(n): g.join(cask(.34,.92,seed+i),mv((i-(n-1)/2)*s,.18,.0))
    for i in range(n-1): g.join(cask(.33,.9,seed+i+5),mv((i-(n-2)/2)*s,.82,.0))
    for z in (-.30,.30): g.box(-n*s/2-.1,n*s/2+.1,.08,.20,z-.06,z+.06,'wood',BED,.01)
    for sg in (1,-1): g.box(sg*(n*s/2+.04)-.05,sg*(n*s/2+.04)+.05,0,.55,-.40,.40,'wood',BEA,.01,skip='b')
    return g
def caul(seed=0,fire=1):
    """cauldron on a chain over a fire"""
    g=G();r=rnd(seed+27);ap=np.array([0,1.95,0])
    for i in range(3): a=i*2.094+.4;g.tube([(.72*math.cos(a),0,.72*math.sin(a)),ap+[-.05*math.cos(a),.12,-.05*math.sin(a)]],.028,'wood',BEA,6)
    g.tube([ap,(0,1.12,0)],.012,'metal',FER,4);g.tube([(-.26,.86,0),(-.20,1.02,0),(0,1.12,0),(.20,1.02,0),(.26,.86,0)],.013,'metal',FER,4);g.lathe([(0,.42),(.16,.44),(.27,.58),(.29,.72),(.25,.86),(.29,.90),(.27,.91),(.22,.84),(0,.82)],'metal',hx('2c2c2e'),14);g.lathe([(0,.845),(.235,.845)][::-1],'plain',hx('8a5a2c'),12)
    for i in range(5): a=i*1.257;g.tube([(.34*math.cos(a),.05,.34*math.sin(a)),(.05*math.cos(a),.17,.05*math.sin(a))],.042,'wood',hx('4a3626'),6)
    for i in range(9): a=i*.698;g.join(rockm(.09,seed+i,(1,.8,1),'rubble',W*.9,30),mv(.50*math.cos(a),.05,.50*math.sin(a)))
    if fire: g.join(flames(.18,.40,seed,5),mv(0,.12,0));return alive(g)
    return g
def hams(L=2.,seed=0):
    """beam with hams, sausages and onions; y=0 the beam's underside"""
    g=G();r=rnd(seed+28);g.box(-L/2,L/2,0,.10,-.05,.05,'wood',BEA,.01);n=int(L/.27)
    for i in range(n):
        x=-L/2+.16+(L-.32)*i/(n-1);k=int(r.integers(4));y=-.08-.08*r.random();g.tube([(x,.02,0),(x,y,0)],.006,'cloth',ROPC,3)
        if k==0: g.lathe([(0,y-.46),(.07,y-.44),(.12,y-.34),(.10,y-.20),(.045,y-.08),(.03,y),(0,y+.01)],'cloth',hx('9a4a34'),9,c=(x,0))
        elif k==1: [g.tube([(x+dx,y,0),(x+dx*1.8,y-.14,.02),(x+dx,y-.30,0)],[.018,.026,.018],'plain',hx('7a3024'),6) for dx in (-.045,.045)]
        elif k==2: [g.join(ball_(.042,'plain',hx('c88a3c')*(.9+.2*r.random()),(x+.035*math.cos(j*2.4),y-.05-.05*j,.035*math.sin(j*2.4)))) for j in range(6)]
        else: L_=creepw(.3,.4,i,'fern');L_=G();u=atl('flow');[L_.quad(*[np.array(q) for q in ((x-.13,y,.0),(x+.13,y,.0),(x+.13,y-.42,.02),(x-.13,y-.42,.02))][::s],'atl',W*.8,uv=u[::s],n=(0,.2,float(s)),k=2.) for s in (1,-1)];g.join(L_)
    return g
def thronef(seed=0):
    """high oak throne with a red seat, front +z"""
    g=G();r=rnd(seed+29);t=BEA*1.05
    for sg in (1,-1):
        g.box(sg*.36-.055,sg*.36+.055,0,.98,-.02,.62,'wood',t,.012,skip='b');g.box(sg*.36-.065,sg*.36+.065,.92,1.0,-.03,.68,'wood',t*1.1,.015);g.box(sg*.36-.06,sg*.36+.06,0,2.15,-.14,-.02,'wood',t,.012,skip='b');g.lathe([(.05,2.15),(.085,2.20),(.05,2.28),(.075,2.34),(.02,2.46),(0,2.46)],'metal',GOL,8,c=(sg*.36,-.08));g.join(ball_(.075,'metal',GOL,(sg*.36,.99,.66)))
    g.box(-.31,.31,.40,.50,-.04,.60,'wood',t*.95,.01);g.box(-.29,.29,.50,.60,.0,.59,'cloth',RDC*1.1,.03);g.box(-.31,.31,.40,2.0,-.13,-.05,'wood',t*.92);g.box(-.24,.24,.72,1.72,-.05,-.015,'cloth',RDC*1.1,.02,skip='k');V=[(-.36,2.0,-.05),(.36,2.0,-.05),(0,2.50,-.05)];g.add(V,np.tile([0,0,1.],(3,1)),[(v[1],v[0]) for v in V],[(0,1,2)],'wood',t);g.add([(x,y,-.13) for x,y,_ in V],np.tile([0,0,-1.],(3,1)),[(v[1],v[0]) for v in V],[(0,2,1)],'wood',t)
    for sg in (1,-1): bar(g,(sg*.38,1.98,-.09),(0,2.52,-.09),.12,.07,'wood',t*1.1)
    g.join(shieldw(.30,seed),mv(0,2.14,-.04));g.join(ball_(.06,'metal',GOL,(0,2.60,-.09)));return g
def armor(seed=0,pole=1):
    """standing suit of armour, front +z"""
    g=G();t=hx('7c838b');k=.95;g.lathe([(.34,0),(.34,.10),(.30,.12),(0,.12)],'wood',BED,8);y0=.12
    L=lambda P,x=0,z=0,sx=1,sz=1,tt=None,n=10:(lambda q:(q.lathe(P,'metal',t if tt is None else tt,n,k=k),g.join(q,mv(x,y0,z,s=(sx,1,sz)))))(G())
    for sg in (1,-1):
        L([(.055,0),(.065,.05),(.055,.10),(.070,.30),(.060,.44),(.080,.48),(.085,.54),(.070,.58),(.098,.74),(.105,.92)],sg*.125,0,1,1.05);q=G();q.box(-.055,.055,0,.07,-.06,.20,'metal',t*.95,.02);g.join(q,mv(sg*.125,y0,.02))
    L([(.205,.84),(.195,.94),(.165,1.04),(.20,1.22),(.225,1.38),(.17,1.50),(.075,1.54)],0,0,1,.74);L([(.235,.80),(.20,.92),(.17,1.0)],0,0,1,.78,t*.92);L([(.075,1.52),(.07,1.60)],0,0,1,1,FER)
    L([(.075,1.56),(.125,1.63),(.128,1.74),(.10,1.84),(.04,1.89),(0,1.895)],0,.01,.92,1.08,None,12);g.box(-.085,.085,y0+1.725,y0+1.742,.128,.146,'plain',hx('0a0a0a'));g.box(-.010,.010,y0+1.60,y0+1.86,.125,.155,'metal',BRS2);P=np.array([(0,1.90,-.02),(0,2.02,-.08),(0,2.0,-.20),(0,1.86,-.28)])+[0,y0,0];g.tube(P,[.022,.045,.045,.015],'cloth',(RDC,BLC,GRC)[seed%3],6)
    for sg in (1,-1):
        q=G();q.lathe([(.0,-.10),(.10,-.06),(.115,.02),(.07,.09),(0,.10)],'metal',t*1.03,9,k=k);g.join(q,mv(sg*.265,y0+1.40,0,rz=-sg*.4));a,b,c=np.array([sg*.275,y0+1.36,0]),np.array([sg*.315,y0+1.08,.03]),np.array([sg*.27,y0+.98,.24]) if sg>0 else np.array([sg*.22,y0+.92,.16])
        g.tube([a,b],[.062,.052],'metal',t,8,k=k);g.tube([b,c],[.055,.045],'metal',t,8,k=k);g.join(ball_(.062,'metal',t*.94,tuple(b)));g.join(ball_(.058,'metal',t*.9,tuple(c)))
    if pole: g.join(polea(2.35,1,seed),mv(.27,.10,.25,ry=1.2))
    else: g.join(sword(1.05,seed),mv(0,y0+.92,.24,rx=math.pi))
    return g
def pewf(L=2.4,seed=0):
    """oak pew, people look to -z"""
    g=G();r=rnd(seed+30);g.box(-L/2,L/2,.42,.47,-.20,.20,'wood',BEA*1.15,.01);g.box(-L/2,L/2,.47,.98,.17,.21,'wood',BEA*1.05,.0);g.box(-L/2,L/2,.94,1.01,.13,.24,'wood',BEA*1.2,.012)
    for sg in (1,-1): g.box(sg*L/2-.04,sg*L/2+.04,0,1.06,-.20,.25,'wood',BEA,.015,skip='b');g.lathe([(.04,1.06),(.06,1.10),(.03,1.16),(0,1.17)],'wood',BEA*1.1,8,c=(sg*L/2,.20))
    g.box(-L/2,L/2,.12,.16,-.42,-.28,'wood',BEA,.01) if 0 else None;return g
def altarf(seed=0,L=2.4):
    """stone altar with cloth and candles"""
    g=G();g.box(-L/2+.1,L/2-.1,0,.92,-.38,.38,'ashlar',CST,.03,skip='b');g.box(-L/2,L/2,.0,.14,-.46,.46,'ashlar',CSD,.03,skip='b');g.box(-L/2,L/2,.92,1.04,-.47,.47,'ashlar',CST,.025)
    for i in range(3): x=(i-1)*L*.27;g.box(x-.24,x+.24,.24,.82,.38,.40,'ashlar',CST*.88,.0,skip='k')
    P=[(-.42,1.045),(.42,1.045)];g.box(-.48,.48,1.041,1.05,-.475,.478,'cloth',CRC*1.05,0,skip='b');g.quad((-.48,.42,.482),(.48,.42,.482),(.48,1.05,.482),(-.48,1.05,.482),'cloth',CRC,n=(0,0,1));g.box(-.48,.48,.46,.54,.483,.486,'metal',GOL,skip='k')
    for x,n in ((-L*.36,5),(L*.36,5)): g.join(candl(n,int(9+x*3),1.3),mv(x,1.04,0))
    L_=G()
    for sg in (1,-1): L_.sheet(np.array([[(0,.03,-.17),(sg*.15,.06,-.17),(sg*.27,.03,-.17)],[(0,.03,.17),(sg*.15,.06,.17),(sg*.27,.03,.17)]]),'plain',hx('ece0c4'),flip=sg<0,two=True)
    L_.box(-.29,.29,0,.03,-.19,.19,'cloth',RDC,.0);g.join(L_,mv(0,1.05,.05,rx=.25));return alive(g)
def knightf(P,sw=1):
    """standing or lying knight, front +z, feet at y=0, 1.9 m high"""
    Q=mir(P);d=cap_(Q,(.115,.12,.0),(.125,.92,.0),.085,.115);d=U_(d,bx_(Q,(.12,.06,.07),(.075,.06,.15),.04),.04);d=U_(d,cyl_(P*[1,1,1.35],(0,1.18,0),.215,.24,1,.10),.05);d=U_(d,cyl_(P*[1,1,1.3],(0,.90,0),.235,.12,1,.05),.05);d=U_(d,cap_(Q,(.06,1.36,.03),(.18,1.36,.02),.13),.05);d=U_(d,ell(Q,(.285,1.45,0),(.135,.10,.13)),.03)
    d=U_(d,cap_(Q,(.29,1.40,0),(.335,1.14,.05),.075,.065),.03);d=U_(d,cap_(Q,(.335,1.14,.05),(.07,1.02,.27),.066,.056),.03);d=U_(d,sph(Q,(.055,1.02,.28),.072),.02);d=U_(d,cap_(P,(0,1.50,0),(0,1.60,0),.085),.03);d=U_(d,ell(P,(0,1.73,.015),(.125,.165,.145)),.02);d=S_(d,bx_(P,(0,1.755,.155),(.085,.010,.05),.005),.008);d=U_(d,bx_(P,(0,1.70,.15),(.012,.14,.012),.006),.012);d=U_(d,cap_(P*[1,1,1.25],(0,1.00,0),(0,.70,.0),.215,.275),.04);d=U_(d,bx_(P,(0,.86,-.175),(.25,.62,.022),.02),.05);d=U_(d,cyl_(P*[1,1,1.25],(0,1.03,0),.228,.030,1,.012),.01)
    if sw: d=U_(d,bx_(P,(0,.55,.29),(.032,.46,.012),.008),.01);d=U_(d,bx_(P,(0,1.02,.29),(.15,.022,.022),.012),.01);d=U_(d,cap_(P,(0,1.05,.29),(0,1.20,.285),.020),.01);d=U_(d,sph(P,(0,1.235,.285),.040),.01)
    return d
def knigh(seed=0,plinth=1,n=1500):
    """stone knight on a plinth"""
    f=lambda P:knightf(P)+wear(P,seed,.006,5.);L=sculpt(f,(-.5,0,-.35),(.5,1.95,.42),.022,n,'plaster',hx('d6d0c0'),sc=1.);g=G();y=0
    if plinth: g.box(-.52,.52,0,.20,-.44,.44,'ashlar',CSD,.03,skip='b');g.box(-.42,.42,.20,.92,-.34,.34,'ashlar',CST,.02,skip='b');g.box(-.48,.48,.92,1.04,-.40,.40,'ashlar',CST,.03);y=1.03;g.join(shieldw(.36,seed),mv(0,.57,.345))
    g.join(L,mv(0,y,-.02,s=(1,1,1)));return g
def tombf(seed=0):
    """tomb with a lying knight, head to -z"""
    g=G();g.box(-.62,.62,0,.16,-1.28,1.28,'ashlar',CSD,.03,skip='b');g.box(-.52,.52,.16,.70,-1.16,1.16,'ashlar',CST*.96,.015,skip='b');g.box(-.60,.60,.70,.84,-1.25,1.25,'ashlar',CST,.03)
    for sg in (1,-1):
        for i in range(4): z=-.82+i*.547;L=G();L.box(-.20,.20,0,.40,-.005,.02,'ashlar',CST*.86,skip='k');g.join(L,mv(sg*.52,.24,z,ry=sg*math.pi/2))
    f=lambda P:knightf(P)+wear(P,seed,.006,5.);L=sculpt(f,(-.5,0,-.35),(.5,1.95,.42),.026,900,'plaster',hx('d0cabb'),sc=1.);g.join(L,mv(0,.97,.96,rx=-math.pi/2));g.box(-.24,.24,.84,.97,-1.02,-.62,'ashlar',CST*.94,.05);return g
def coffer(seed=0,open_=0,w=1.1):
    """iron-bound chest; open with gold"""
    g=G();r=rnd(seed+31);d,h=.30,.42;g.box(-w/2,w/2,.03,h,-d,d,'wood',BEA*1.05,.012);n=6;P=np.array([[(x,h+.22*math.sin(a),-d*math.cos(a)) for x in (-w/2,w/2)] for a in np.linspace(0,math.pi,n+1)]);L=G();L.sheet(P,'wood',BEA*1.1,flip=True)
    for sg in (1,-1): V=[(sg*w/2,h+.22*math.sin(a),-d*math.cos(a)) for a in np.linspace(0,math.pi,n+1)];L.add(V,np.tile([sg,0,0],(n+1,1)),[(v[2],v[1]) for v in V],[((0,i,i+1) if sg>0 else (0,i+1,i)) for i in range(1,n)] if 0 else [((0,i+1,i) if sg<0 else (0,i,i+1)) for i in range(1,n)],'wood',BEA)
    for x in (-w*.36,0,w*.36): L.sheet(np.array([[(x+e,h+.232*math.sin(a),-(d+.012)*math.cos(a)) for e in (-.03,.03)] for a in np.linspace(0,math.pi,n+1)]),'metal',FER,flip=True)
    if open_: L.sheet(P*[.97,1,.96]-[0,.012,0],'wood',BED*.8,flip=False);Q=G();Q.join(L,mv(0,-h,d));M=mv(0,h,-d,rx=-1.95);g.join(Q,M);L=G();[L.join(ball_(.035,'metal',GOL*1.2,((r.random()-.5)*(w-.14),h-.03+.04*r.random(),(r.random()-.5)*(2*d-.10)),.5)) for _ in range(40)];g.join(L);g.quad((-w/2+.03,h-.03,d-.03),(w/2-.03,h-.03,d-.03),(w/2-.03,h-.03,-d+.03),(-w/2+.03,h-.03,-d+.03),'metal',GOL*.9,n=(0,1,0),k=.6)
    else: g.join(L)
    for x in (-w*.36,0,w*.36): g.box(x-.03,x+.03,.03,h,-d-.012,d+.012,'metal',FER,skip='tb')
    g.box(-w/2-.01,w/2+.01,h-.05,h+.005,-d-.014,d+.014,'metal',FER,skip='tb') if not open_ else None;g.box(-.07,.07,h-.12,h+.05,d+.012,d+.03,'metal',BRS2,.005);return g
def bedf(seed=0):
    """oak bed with posts and a canopy, head at -z"""
    g=G();r=rnd(seed+32);c=(RDC,BLC,GRC)[seed%3];w,l=.78,1.05
    for x in (-w,w):
        for z in (-l,l): g.lathe([(.055,0),(.065,.30),(.045,.36),(.055,.60),(.038,.70),(.038,2.05),(.05,2.10)],'wood',BEA,8,c=(x,z))
    g.box(-w,w,.24,.42,-l,l,'wood',BEA*.95,.01);g.box(-w+.04,w-.04,.42,.58,-l+.04,l-.04,'cloth',CRC,.05);g.box(-w+.02,w-.02,.50,.62,-l*.35,l-.0,'cloth',c*1.05,.05);[g.box(x-.27,x+.27,.58,.70,-l+.10,-l+.46,'cloth',CRC*1.08,.05) for x in (-.33,.33)];g.box(-w,w,.42,1.25,-l-.04,-l+.02,'wood',BEA*1.05,.01)
    g.box(-w-.05,w+.05,2.08,2.14,-l-.05,l+.05,'cloth',c*.9,.01)
    for (x0,z0,x1,z1) in ((-w,l,w,l),(w,-l,w,l),(-w,-l,-w,l)):
        n=10;a,b=np.array([x0,0,z0]),np.array([x1,0,z1]);M=np.array([[a+(b-a)*i/n+[0,2.10-(.22+.05*(i%2))*v,0] for i in range(n+1)] for v in (0,1)]);g.sheet(M,'cloth',c,two=True)
    for x in (-w,w): a=np.array([x,0,-l+.05]);M=np.array([[a+[0,y,.34*k*(1-.35*math.sin(math.pi*min(1,(2.1-y)/1.6)))]+[.05*math.sin(k*9),0,0] for k in np.linspace(0,1,6)] for y in (.35,1.2,2.08)]);g.sheet(M,'cloth',c*.95,two=True)
    return g
def wardr(seed=0):
    """painted cupboard, front +z"""
    g=G();r=rnd(seed+33);w,h,d=.62,1.95,.27;t=BEA*1.05;g.box(-w,w,.08,h,-d,d,'wood',t,.012);g.box(-w-.05,w+.05,h,h+.09,-d-.0,d+.06,'wood',t*1.1,.015);g.box(-w-.03,w+.03,0,.10,-d,d+.03,'wood',BED,.01,skip='b')
    for sg in (1,-1):
        for y0,y1 in ((.20,.92),(1.0,1.82)): a,b=sorted((sg*.05,sg*(w-.08)));g.box(a,b,y0,y1,d,d+.018,'wood',t*.86,.0,skip='k');g.box(a+.05,b-.05,y0+.05,y1-.05,d+.018,d+.028,'wood',t*1.12,.008,skip='k')
        g.join(ball_(.022,'metal',BRS2,(sg*.025+sg*.0,1.0,d+.03)))
    return g
def drawb(sg=1,L=6.,H=5.2):
    """chain of a drawbridge: from the wall high up (z=0) down to the outer edge of the bridge (z=L)"""
    g=G();a,b=np.array([0,H,0.]),np.array([0,.12,L]);n=int(np.linalg.norm(b-a)/.17);d=(b-a)/np.linalg.norm(b-a);s=.16*0
    for i in range(n):
        p=a+(b-a)*(i+.5)/n-[0,.5*math.sin(math.pi*(i+.5)/n),0];u=np.cross(d,[1,0,0]) if i%2 else np.array([1.,0,0]);u=u/np.linalg.norm(u);q=[p-d*.115,p-d*.07+u*.045,p+d*.07+u*.045,p+d*.115,p+d*.07-u*.045,p-d*.07-u*.045,p-d*.115];g.tube(q,.017,'metal',FER*1.05,4)
    return g
def portc(w=4.4,h=4.4,seed=0):
    """portcullis: grid of iron-clad beams with points, lower edge y=0"""
    g=G();r=rnd(seed);n=round(w/.42);m=round(h/.62)
    for i in range(n+1): x=-w/2+w*i/n;g.box(x-.045,x+.045,.10,h,-.04,.04,'wood',BED,.0,skip='tb');g.lathe([(0,-.06),(.055,.10)] if 0 else [(.012,-.08),(.058,.10)],'metal',FER,4,c=(x,0))
    for j in range(1,m+1): y=h*j/m-.05;g.box(-w/2,w/2,y-.04,y+.04,-.055,.055,'metal',FER,.0)
    return g
def ropec(g,a,b,s=.2,n=6,rad=.018): P=[np.array(a)*(1-t)+np.array(b)*t-[0,s*4*t*(1-t),0] for t in np.linspace(0,1,n)];g.tube(P,rad,'cloth',ROPC,5)
def desf(seed=0):
    """writing desk with map, books, candle"""
    g=G();r=rnd(seed+34);y=.80;g.box(-.85,.85,y-.05,y,-.42,.42,'wood',BEA*1.2,.012);[g.box(sg*.62-.16,sg*.62+.16,.06,y-.05,-.36,.36,'wood',BEA,.01) for sg in (1,-1)];g.box(-.45,.45,.45,y-.05,-.36,-.32,'wood',BEA*.9);L=G();L.sheet(np.array([[(-.36,.004,-.24),(0,.006,-.25),(.36,.012,-.24)],[(-.36,.006,.24),(0,.004,.24),(.36,.004,.25)]]),'plain',hx('d8c494'),flip=True,two=True);dec(L,'post2',0,0,.62,.40,.009,ax='y');g.join(L,mv(-.05,y,.05,ry=.2))
    for i in range(4): c=hx(('7a2a22','2a4a5a','4a5a2a','8a6a3a')[(seed+i)%4]);g.box(.42,.42+.24,y+i*.055,y+.05+i*.055,-.28,.06,'cloth',c,.006);g.box(.43,.655,y+.006+i*.055,y+.044+i*.055,-.285,.04,'plain',hx('e4d8bc'),skip='f')
    g.join(candl(3,seed,1.),mv(-.62,y,-.22));g.lathe([(.035,y),(.045,y+.04),(.02,y+.07),(0,y+.07)],'plain',hx('26303a'),8,c=(.22,-.24));return alive(g)
def chairf(seed=0):
    """oak chair, sits facing +z"""
    g=G();r=rnd(seed);[g.box(x-.025,x+.025,0,(1.12 if z<0 else .46),z-.025,z+.025,'wood',BEA,.006,skip='b') for x in (-.21,.21) for z in (-.20,.20)];g.box(-.24,.24,.44,.485,-.22,.24,'wood',BEA*1.2,.01);[g.box(-.21,.21,y,y+.09,-.215,-.185,'wood',BEA*1.1) for y in (.66,.84,1.02)];g.box(-.20,.20,.20,.23,-.012,.012,'wood',BED);return g
def woodst(L=2.6,h=1.5,seed=0):
    """firewood between two posts, with a small roof"""
    g=G();r=rnd(seed+35);n=int(L/.17);m=int(h/.15);d=.42
    for j in range(m):
        for i in range(n):
            x=-L/2+.10+(L-.2)*(i+.5*(j%2))/n;y=.10+j*.148;q=.074+.012*r.random();t=var(hx('a88a68'),r,.2);c=np.array([x,y,0]);z=d*(.94+.1*r.random());Q=G();a=np.linspace(0,6.283,6)[:-1]+r.random();P=[(x+q*math.cos(b),y+q*math.sin(b)) for b in a]
            for sg in (1,-1): V=[(p[0],p[1],sg*z) for p in P];g.add(V,np.tile([0,0,float(sg)],(5,1)),[(p[0]*.5+r.random()*.0,p[1]*.5) for p in P],[((0,k,k+1) if sg>0 else (0,k+1,k)) for k in range(1,4)],'wood',t*1.35)
            if j==m-1 or i in (0,n-1): g.tube([(x,y,-z),(x,y,z)],q,'wood',t*.7,6)
    g.box(-L/2+.05,L/2-.05,.02,h-.06,-d*.8,d*.8,'plain',hx('1c1510'),skip='tb')
    for sg in (1,-1): B_(g,(sg*L/2,0,-.3),(sg*L/2,h+.55,-.3),.11,.11,None,r);B_(g,(sg*L/2,0,.3),(sg*L/2,h+.25,.3),.11,.11,None,r)
    P=np.array([[(-L/2-.25,h+.10,.72),(L/2+.25,h+.10,.72)],[(-L/2-.25,h+.70,-.62),(L/2+.25,h+.70,-.62)]]);g.sheet(P,'oak' if 0 else 'wood',BEA*.95,uv=np.array([[(-1.,0),(1.,0)],[(-1.,1.4),(1.,1.4)]]),flip=False,two=True);return g
def cabbr(L=3.,seed=0,kind=0):
    """row of a kitchen garden: cabbages or herbs"""
    g=G();r=rnd(seed+36);R=G();P=np.array([[(-L/2+L*i/6,(.02,.14,.02)[j]*(1 if 0<i<6 else .3),(-.30,0,.30)[j]) for i in range(7)] for j in range(3)]);g.sheet(P,'mud',W*.75,flip=True)
    n=int(L/.42)
    for i in range(n):
        x=-L/2+.25+(L-.5)*i/(n-1)
        if kind==0:
            t=var(hx('88a468'),r,.12);g.join(ball_(.10,'cloth',t*1.1,(x,.20,0),.85))
            for j in range(6): a=j*1.047+r.random()*.4;c,s=math.cos(a),math.sin(a);M=np.array([[(x+c*.05-s*w_*.05,.12,s*.05+c*w_*.05) for w_ in (-1,0,1)],[(x+c*.15-s*w_*.11,.20-.02*abs(w_),s*.15+c*w_*.11) for w_ in (-1,0,1)],[(x+c*.25-s*w_*.07,.27,s*.25+c*w_*.07) for w_ in (-1,0,1)]]);g.sheet(M,'cloth',t*(.8+.2*r.random()),two=True)
        else:
            u=atl(('flow','grass')[kind%2]);h=.34+.14*r.random()
            for j in range(2): a=r.random()*3+j*1.57;d=np.array([math.cos(a),0,math.sin(a)])*.22;p=np.array([x,.08,0]);[g.quad(p-d*s,p+d*s,p+d*s+[0,h,0],p-d*s+[0,h,0],'atl',W*(.85+.3*r.random()),uv=u,n=(0,1,0),k=2.) for s in (1,-1)]
    return g
def fenw(L=3.,h=1.05,seed=0,kind=0):
    """wattle fence (0) or rail fence (1)"""
    g=G();r=rnd(seed+37);n=max(1,round(L/1.0))
    for i in range(n+1): x=-L/2+L*i/n;g.lathe([(.05,-.1),(.045,h+.12),(.02,h+.18)],'wood',var(hx('8a7458'),r,.12),6,c=(x,0))
    if kind==0: u=atl('wattle');[g.quad(*[(a,b,s*.045) for a,b in ((-L/2,0),(L/2,0),(L/2,h),(-L/2,h))][::s],'atl',W,uv=[(u[:,0].min()+(u[:,0].max()-u[:,0].min())*(a+L/2)/L,u[:,1].min()+(u[:,1].max()-u[:,1].min())*b/h) for a,b in ((-L/2,0),(L/2,0),(L/2,h),(-L/2,h))][::s],n=(0,0,float(s))) for s in (1,-1)] if 0 else [g.tube([(-L/2+L*k/(4*n),y+.012*math.sin(k*3.1),.045*math.cos(k*math.pi/2+(j%2)*math.pi)) for k in range(4*n+1)],.026,'wood',var(hx('9a8260'),r,.16),4) for j,y in enumerate(np.arange(.08,h,.085))]
    else: [g.tube([(-L/2-.1,y+.03*(r.random()-.5),.05),(L/2+.1,y+.03*(r.random()-.5),.05)],.042,'wood',var(hx('9a8468'),r,.12),6) for y in (.40,.78,h+.02)]
    return g

def wbarL(seed=0,r0=.30,h=.9):
    """wooden barrel with iron hoops, light"""
    g=G();r=rnd(seed);n=14;ys=np.linspace(0,h,5);R=lambda y:r0*(1+.17*(1-((y-h/2)/(h/2))**2))
    for i in range(n):
        a0,a1=2*np.pi*i/n,2*np.pi*(i+1)/n;t=WD*(.72+.22*r.random());row=r.integers(8)*.2;off=r.random()*1.6;P=np.array([[(R(y)*math.sin(a),y,R(y)*math.cos(a)) for a in (a0,a1)] for y in ys]);uv=np.array([[(y+off,row+.03+.14*k) for k in (0,1)] for y in ys]);m=(a0+a1)/2;N=np.array([[(math.sin(a)*.6+math.sin(m)*.4,0,math.cos(a)*.6+math.cos(m)*.4) for a in (a0,a1)] for y in ys]).reshape(-1,3)
        g.add(P.reshape(-1,3),N,uv.reshape(-1,2),[f for q in range(4) for f in ((2*q,2*q+1,2*q+3),(2*q,2*q+3,2*q+2))],'wood',t)
    for y in (.07,.24,h-.24,h-.07): g.lathe([(R(y-.024)+.009,y-.024),(R(y+.024)+.009,y+.024)],'metal',IRON*1.35,n)
    g.lathe([(R(h),h),(R(h)-.03,h),(R(h)-.03,h-.04)],'wood',WD*.8,n);a=np.linspace(0,2*np.pi,n+1)[:-1];V=[((r0-.02)*math.sin(q),h-.041,(r0-.02)*math.cos(q)) for q in a];g.add(V,np.tile((0,1.,0),(n,1)),np.array(V)[:,[0,2]],[(0,i,i+1) for i in range(1,n-1)],'wood',WD*.72);return g
