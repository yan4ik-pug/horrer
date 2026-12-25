"""steel works 2: trains, turbines, switch rooms, machine tools, canteen, scrap, big things outside"""
from kitx import *
from kitc import scrn
INK=hx('2a2c30');SKY_=hx('6f8f9c')
def trainb(g,L,c=None): g.box(-1.30,1.30,.98,1.22,-L/2,L/2,'metal',DRK*1.3 if c is None else c)
def loco(seed=0,c='b5432c'):
    """small shunting locomotive, along z, front at +z"""
    g=G();c=hx(c);L=9.2;y0=1.22;trainb(g,L);bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L);w=1.02
    # bonnets
    for z0,z1,h in ((.75,4.05,2.75),(-4.05,-1.65,2.55)):
        g.box(-w,w,y0,h,z0,z1,'metal',c,.09,skip='b');n=int((z1-z0)/.62)
        for i in range(n):
            z=z0+.2+(z1-z0-.4)*(i+.5)/n;q=(z1-z0-.4)/n*.5-.03
            for s in (-1,1):
                g.box(*sorted((s*w,s*(w+.022))),y0+.28,h-.30,z-q,z+q,'metal',c*.90,.008)
                for j in range(4): y=y0+.42+j*.17;g.box(*sorted((s*(w+.02),s*(w+.040))),y,y+.06,z-q*.7,z+q*.7,'metal',INK)
                g.box(*sorted((s*(w+.022),s*(w+.05))),y0+.9,y0+1.02,z+q*.72,z+q*.82,'metal',STL*1.2)
    g.box(-w-.012,w+.012,y0+.02,y0+.20,.76,4.062,'plain',hx('e8d8a8'),skip='tb');g.box(-w-.012,w+.012,y0+.02,y0+.20,-4.062,-1.66,'plain',hx('e8d8a8'),skip='tb')
    # front: radiator, lamps
    g.box(-.72,.72,y0+.42,2.45,4.04,4.075,'metal',INK);[g.box(-.74,.74,y0+.48+i*.13,y0+.53+i*.13,4.07,4.10,'metal',STL) for i in range(7)]
    for s in (-1,1):
        for z,d in ((4.05,1),(-4.05,-1)): disc(g,s*.80,2.54 if d>0 else 2.36,z+d*.055,.12,(0,0,d),'plain',hx('fff0c8') if d>0 else hx('c03020'),0,12,'z',GRF)
    g.lathe([(.16,2.72),(.16,3.05),(.12,3.05),(.12,2.95)],'metal',INK,10,c=(.35,2.4));g.lathe([(.36,2.72),(.36,2.84),(.30,2.88),(0,2.88)],'metal',STL,14,c=(-.3,1.5));g.lathe([(.36,2.72),(.36,2.84),(.30,2.88),(0,2.88)],'metal',STL,14,c=(-.3,3.1))
    # cab
    X=1.40;zc0,zc1=-1.65,.75;g.box(-X,X,y0,2.35,zc0,zc1,'metal',c*1.02,.04,skip='tb');g.box(-X,X,3.42,3.72,zc0,zc1,'metal',c*1.02,.03,skip='b')
    for s in (-1,1):
        for z in (zc0,zc1): g.box(*sorted((s*X,s*(X-.16))),2.33,3.44,*sorted((z,z-math.copysign(.16,z))),'metal',c*1.02,.02,skip='tb')
        g.box(*sorted((s*X,s*(X-.10))),2.33,3.44,-.50,-.38,'metal',c,skip='tb');g.box(*sorted((s*(X-.04),s*(X-.06))),2.34,3.43,zc0+.15,zc1-.15,'plain',GLS,0,skip='tb',k=.9)
        g.box(*sorted((s*X,s*(X+.02))),y0+.1,2.30,-1.45,-.62,'metal',c*.92,.01);[pp(g,[(s*(X+.05),y0+.2,z),(s*(X+.05),2.9,z)],.018,'metal',GAL,5) for z in (-1.52,-.56)]
        for j in range(3): g.box(*sorted((s*1.0,s*1.42)),.42+j*.28,.45+j*.28,-1.4,-.7,'plate',W)
    for z,d in ((zc0,-1),(zc1,1)): g.box(-X+.15,X-.15,2.34,3.43,z-d*.06-.01,z-d*.06+.01,'plain',GLS,0,skip='tblr',k=.9);g.box(-.05,.05,2.34,3.43,*sorted((z,z-d*.10)),'metal',c,skip='tb')
    P=np.array([[(x,3.72+.22*(1-(x/1.52)**2),z) for x in np.linspace(-1.52,1.52,7)] for z in (zc0-.16,zc1+.16)]);g.sheet(P,'metal',hx('5a5e62'),flip=True);g.box(-1.52,1.52,3.66,3.73,zc0-.16,zc1+.16,'metal',hx('5a5e62'),skip='t');g.lathe([(.07,3.9),(.075,4.02),(.05,4.08),(0,4.10)],'plain',hx('ffb040'),10,c=(0,-.4),k=-1.)
    # platforms with rails
    for z,d in ((4.05,1),(-4.05,-1)):
        g.box(-1.38,1.38,1.20,1.24,*sorted((z,d*(L/2-.02))),'plate',W)
        for s in (-1,1): pp(g,[(s*1.34,1.22,d*(L/2-.06)),(s*1.34,2.2,d*(L/2-.06)),(s*.35,2.2,d*(L/2-.06)),(s*.35,1.22,d*(L/2-.06))],.024,'metal',YEL,5)
        dec(g,'haz',0,.80,2.5,.40,d*(L/2+.012),W,'z',d)
    for s in (-1,1): g.box(*sorted((s*1.02,s*1.38)),1.20,1.23,-4.05,4.05,'plate',W);pp(g,[(s*1.34,1.22,.9),(s*1.34,2.15,.9),(s*1.34,2.15,3.9),(s*1.34,1.22,3.9)],.022,'metal',YEL,5);dec(g,'num07',.2,1.62,.5,.42,s*(X+.024),W,'x',s)
    return g
def torp(seed=0):
    """long ladle on wheels for iron, along z"""
    g=G();L=10.4;c=RIV*.95;y=2.35
    for z in (-3.9,3.9): bogie(g,z-0.0);g.box(-1.12,1.12,.98,1.36,z-1.25,z+1.25,'metal',GRF*1.3,.03);prism(g,[(z-.9,1.34),(z+.9,1.34),(z+.55,2.0),(z-.55,2.0)],.85,'metal',GRF*1.2)
    B=G();B.lathe([(0,-3.75),(.62,-3.75),(.62,-3.05),(.82,-2.95),(1.36,-1.35),(1.42,-1.2),(1.42,1.2),(1.36,1.35),(.82,2.95),(.62,3.05),(.62,3.75),(0,3.75)],'rivet',c,24);g.join(B,mv(0,y,0,rx=math.pi/2))
    for z in (-1.28,0,1.28): K=G();K.lathe([(1.40,-.07),(1.49,-.07),(1.49,.07),(1.40,.07)],'rivet',SOO*1.2,24);g.join(K,mv(0,y,z,rx=math.pi/2))
    for s in (-1,1): K=G();K.lathe([(.60,-.16),(.86,-.16),(.86,.16),(.60,.16)],'metal',STL,20);g.join(K,mv(0,y,s*3.35,rx=math.pi/2));g.box(-.55,.55,1.9,2.9,*sorted((s*3.75,s*4.6)),'metal',GRE,.05)
    g.lathe([(.62,y+1.32),(.70,y+1.62),(.56,y+1.62),(.50,y+1.30)],'rivet',SOO*1.3,16);g.lathe([(.55,y+1.40),(0,y+1.41)],'plain',heat(.35),14,k=-1.)
    for i in range(7): a=i*.9;P=np.array([[(.70*math.cos(a-.16),y+1.62,.70*math.sin(a-.16)),(.70*math.cos(a+.16),y+1.62,.70*math.sin(a+.16))],[(.95*math.cos(a-.04),y+1.15,.95*math.sin(a-.04)),(.95*math.cos(a+.04),y+1.15,.95*math.sin(a+.04))]]);g.sheet(P,'plain',CRU*1.5,two=True)
    for e in (-1,1): g.box(-.10,.10,.95,1.15,*sorted((e*5.1,e*5.5)),'metal',DRK);dec(g,'haz',0,1.0,2.1,.34,e*(5.152),W,'z',e) if 0 else None
    return g
def hopw(seed=0,c='6f5a4a',load=1):
    """open hopper wagon with ore, along z"""
    g=G();c=hx(c);L=8.8;trainb(g,L);bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L);a,b=L/2-.35,L/2-1.5;w,v=1.42,.72;H=3.25;y=1.22
    A=[(-w,H,a),(w,H,a),(w,H,-a),(-w,H,-a)];M_=[(-w,2.15,a-.25),(w,2.15,a-.25),(w,2.15,-a+.25),(-w,2.15,-a+.25)];B=[(-v,y,b),(v,y,b),(v,y,-b),(-v,y,-b)]
    for i in range(4):
        j=(i+1)%4
        for P,Q in ((M_,A),(B,M_)): I=lambda p:(p[0]-math.copysign(.05,p[0]),p[1]+.03*(p[1]<1.5),p[2]-math.copysign(.05,p[2]));g.quad(P[i],P[j],Q[j],Q[i],'rivet',c*1.5);g.quad(I(P[j]),I(P[i]),I(Q[i]),I(Q[j]),'rivet',c*.8)
    for s in (-1,1):
        g.box(*sorted((s*w,s*(w+.10))),H-.10,H+.04,-a-.05,a+.05,'metal',c*1.1);g.box(-w-.1,w+.1,H-.10,H+.04,*sorted((s*a,s*(a+.10))),'metal',c*1.1)
        for z in np.linspace(-a+.35,a-.35,8): g.box(*sorted((s*w,s*(w+.09))),2.1,H-.08,z-.05,z+.05,'metal',c)
        for z in (-a+.05,a-.05): bar(g,(s*1.15,1.2,z*1.02),(s*(w-.02),H-.1,z*1.02),.10,.10,'metal',c)
        dec(g,'num12',-.4,2.45,.62,.45,s*(w+.012),W,'x',s)
    if load:
        r=rnd(seed);n=7;m=5;P=np.array([[(-w+.05+(2*w-.1)*i/(m-1),H-.12+(.42*math.sin(math.pi*i/(m-1))*(.7+.5*r.random()) if 0<j<n-1 else 0.),-a+.06+(2*a-.12)*j/(n-1)) for i in range(m)] for j in range(n)]);g.sheet(P,'gravel',(hx('8a5a44'),hx('4a4644'),hx('8a8478'))[seed%3],flip=True)
    return g
def ingw(seed=0,hot=1):
    """flat wagon with moulds, along z (rails of the yard)"""
    g=G();L=8.4;g.box(-1.35,1.35,.96,1.24,-L/2,L/2,'metal',hx('4d4a48'),.03);bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L)
    for i in range(5): g.join(mould(seed+i,hot),mv(0,1.24,-L/2+.95+i*(L-1.9)/4,ry=(i%2)*.05))
    return g
# --------------------------------------------------------------- power
def turb(seed=0):
    """steam turbine with generator along x on a foundation, about 9.4 m"""
    g=G();c=hx('5f8a86');cr=hx('d8d2bc');y=1.72;g.box(-4.7,4.7,0,.85,-1.55,1.55,'conc',CON*.95,.05);g.box(-4.75,4.75,.85,.95,-1.6,1.6,'metal',GRF*1.3,.01);[g.box(x-.35,x+.35,.0,.86,-1.58,1.58,'conc',CON*.85) for x in (-3.4,0,3.4)]
    T=G();T.lathe([(0,-4.4),(.42,-4.4),(.42,-4.05),(.62,-4.0),(.70,-3.2),(.95,-2.9),(1.05,-2.0),(1.30,-1.55),(1.30,-.30),(1.05,-.15),(.50,-.05),(.50,.20),(0,.20)],'metal',c,22,k=.2);g.join(T,mv(0,y,0,rz=-math.pi/2))
    for x,q in ((-3.75,.80),(-2.9,1.12),(-1.55,1.42),(-.28,1.42)): K=G();K.lathe([(q-.16,-.055),(q,-.055),(q,.055),(q-.16,.055)],'metal',c*.85,22);g.join(K,mv(x,y,0,rz=-math.pi/2));[rcyl(g,(x-.09,y+(q-.06)*math.sin(a),(q-.06)*math.cos(a)),(x+.09,y+(q-.06)*math.sin(a),(q-.06)*math.cos(a)),.035,'metal',STL*1.2,6) for a in np.arange(.2,3.0,.45)]
    g.box(-4.4,.1,y-.06,y+.06,-1.36,1.36,'metal',c*.8,.02);g.box(-1.6,-.25,.95,y-.5,-1.22,1.22,'metal',c*.8,.04);g.box(-3.3,-2.7,.95,y-.55,-.75,.75,'metal',c*.8,.04)
    g.tube([(-2.2,y+.85,0),(-2.2,y+1.7,0),(-2.2,y+2.05,-.35),(-2.2,y+2.05,-1.6),(-2.2,y+1.7,-1.95),(-2.2,.0,-1.95)],.26,'plain',hx('d6d4cc'),12);[ringf(g,.26,h,12,.10,STL,.05) if 0 else None for h in (1,)]
    g.tube([(-.95,y+1.2,0),(-.95,y+1.55,0),(-.95,y+1.78,.25),(-.95,y+1.78,1.5),(-.95,y+1.5,1.8),(-.95,.0,1.8)],.20,'plain',hx('d6d4cc'),12)
    g.join(valw(.26),mv(-2.2,y+1.45,.42,rx=math.pi/2));rcyl(g,(-2.2,y+1.45,.2),(-2.2,y+1.45,.42),.05,'metal',STL,6)
    # coupling, generator
    rcyl(g,(.15,y,0),(.75,y,0),.30,'metal',YEL,14);G_=G();G_.lathe([(0,.72),(.62,.72),(1.02,.90),(1.12,1.0),(1.12,3.5),(1.02,3.6),(.62,3.78),(0,3.78)],'metal',cr,24,k=.2);g.join(G_,mv(0,y,0,rz=-math.pi/2))
    for x in np.linspace(1.15,3.35,8): K=G();K.lathe([(1.10,-.035),(1.17,-.035),(1.17,.035),(1.10,.035)],'metal',cr*.9,24);g.join(K,mv(x,y,0,rz=-math.pi/2))
    g.box(1.0,3.5,.95,y-.55,-1.0,1.0,'metal',cr*.85,.04);g.box(1.7,2.8,y+1.05,y+1.45,-.45,.45,'metal',cr*.9,.04);g.box(3.78,4.5,y-.5,y+.5,-.5,.5,'metal',RED_*1.1,.08);rcyl(g,(4.5,y,0),(4.56,y,0),.30,'metal',STL,14)
    dec(g,'num07',2.25,y-.25,.62,.55,1.18) if 0 else None;g.box(1.95,2.55,y-.22,y+.16,1.135,1.18,'metal',INK,.01);dec(g,'num07',2.25,y-.19,.42,.32,1.185);return g
def turbp(seed=0):
    """gauges of a turbine on a post"""
    g=G();g.box(-.32,.32,0,1.02,-.16,.16,'metal',GRE,.03);prism(g,[(-.17,1.0),(.19,1.0),(.10,1.62),(-.17,1.62)],.52,'metal',GRE*1.05);K=G();K.join(scrn_('gaug',.92,.50),mv(0,1.06,.182,rx=-.145));g.join(K);return g
def scrn_(k,w,h):
    g=G();u=atl(k);g.quad((-w/2,0,0),(w/2,0,0),(w/2,h,0),(-w/2,h,0),'atl',W,uv=u,n=(0,0,1.));return g
def pumpm(seed=0,c=None):
    """pump with motor on a frame, along x"""
    g=G();c=BLU*1.05 if c is None else hx(c);g.box(-1.15,1.15,0,.16,-.42,.42,'conc',CON);g.box(-1.05,1.05,.16,.26,-.32,.32,'metal',GRF*1.4);g.join(motorb(.27,.8,c),mv(-.55,.24,0));rcyl(g,(.05,.68,0),(.30,.68,0),.11,'metal',YEL,10);K=G();K.lathe([(0,-.16),(.30,-.16),(.40,-.08),(.40,.08),(.30,.16),(0,.16)],'metal',c*.9,18);g.join(K,mv(.60,.68,0,rz=-math.pi/2));rcyl(g,(.74,.68,0),(1.12,.68,0),.15,'metal',c*.9,12);rcyl(g,(1.06,.68,0),(1.12,.68,0),.24,'metal',STL,12)
    g.tube([(.60,.86,-.24),(.60,1.35,-.24)],.12,'metal',c*.9,12);g.lathe([(.12,1.30),(.21,1.30),(.21,1.37),(.12,1.37)],'metal',STL,12,c=(.60,-.24));g.box(.45,.75,.26,.40,-.2,.2,'metal',c*.8);return g
def pvalve(L=4.,seed=0,R=.20,h=1.0,c='7d8f94',nv=1,up=1):
    """big water pipe on supports along x with valves"""
    g=G();r=rnd(seed);c=hx(c);rcyl(g,(-L/2,h,0),(L/2,h,0),R,'metal',c,14)
    for x in np.linspace(-L/2+.05,L/2-.05,max(2,round(L/2.)+1)): rcyl(g,(x-.045,h,0),(x+.045,h,0),R*1.42,'metal',c*.85,14)
    for x in (-L*.32,L*.32): g.box(x-.09,x+.09,0,h-R*.7,-.14,.14,'metal',GRF*1.5);g.box(x-.18,x+.18,0,.05,-.24,.24,'metal',GRF*1.4)
    for i in range(nv):
        x=(i-(nv-1)/2)*L/(nv+.0) if nv>1 else 0.;x*=.62;K=G();K.lathe([(R*1.0,-R*1.15),(R*1.35,-R*.5),(R*1.35,R*.5),(R*1.0,R*1.15)],'metal',RED_*.95,14);g.join(K,mv(x,h,0,rz=-math.pi/2))
        for s in (-1,1): rcyl(g,(x+s*R*1.35-.04,h,0),(x+s*R*1.35+.04,h,0),R*1.5,'metal',STL,14)
        if up: g.lathe([(R*.75,h+R*.8),(R*.75,h+R*1.5),(R*1.0,h+R*1.5),(R*1.0,h+R*1.75),(R*.35,h+R*1.9),(R*.30,h+R*3.0),(0,h+R*3.05)],'metal',RED_*.9,12,c=(x,0));g.join(valw(R*1.25,YEL),mv(x,h+R*3.35,0));pp(g,[(x,h+R*2.9,0),(x,h+R*3.9,0)],.022,'metal',STL,5)
    return g
def swcab(n=4,seed=0,c='93a29a',h=2.15,w=.8,d=.6):
    """row of switch cabinets along x, front +z"""
    g=G();r=rnd(seed);c=hx(c);W_=n*w;g.box(-W_/2,W_/2,0,.10,-d/2+.03,d/2-.03,'metal',INK)
    for i in range(n):
        x=-W_/2+(i+.5)*w;t=c*(.94+.10*r.random());g.box(x-w/2+.004,x+w/2-.004,.10,h,-d/2,d/2-.03,'metal',t,.012);g.box(x-w/2+.025,x+w/2-.025,.14,h-.05,d/2-.03,d/2,'metal',t*1.04,.010);k=int(r.integers(5));f=d/2+.003
        if k==0: dec(g,'gaug',x,h-.75,w*.74,w*.40,d/2);[disc(g,x-.2+j*.13,h-.90,d/2+.022,.026,(0,0,1),'plain',hx(('ff5040','60ff70','ffc040','f0f0f0')[j]),0,8,'z',INK) for j in range(4)]
        elif k==1: [g.box(x-w*.34,x+w*.34,h-.42-j*.06,h-.395-j*.06,d/2-.004,d/2+.012,'metal',INK) for j in range(5)];g.box(x-.10,x+.10,1.05,1.35,d/2,d/2+.07,'metal',RED_,.015);g.box(x-.03,x+.03,1.14,1.42,d/2+.07,d/2+.11,'metal',STL)
        elif k==2: dec(g,'s_volt',x,h-.62,w*.62,.20,d/2);g.box(x-.22,x+.22,.95,1.25,d/2,d/2+.03,'plain',GLS,.006,k=.8)
        elif k==3: dec(g,'gaug',x,h-.62,w*.70,w*.38,d/2);dec(g,'gaug',x,h-1.08,w*.70,w*.38,d/2)
        else: [disc(g,x-.2+.2*(j%3),h-.35-.2*(j//3),d/2+.02,.045,(0,0,1),'plain',hx('ece6d2'),0,10,'z',INK) for j in range(6)]
        g.box(x+w/2-.10,x+w/2-.075,1.0,1.2,d/2,d/2+.035,'metal',STL*1.2);[g.box(x-w*.3,x+w*.3,.22+j*.05,.24+j*.05,d/2-.003,d/2+.010,'metal',INK) for j in range(3)]
    g.box(-W_/2,W_/2,h,h+.05,-d/2+.02,d/2-.05,'metal',c*.7);return g
def pultl(seed=0,w=3.2):
    """slanted control desk along x, worker stands at +z"""
    g=G();c=hx('8fa19c');P=[(.40,0),(.40,.78),(.30,.86),(-.22,1.06),(-.40,1.06),(-.40,0)];prism(g,P,w/2,'metal',c);n=max(2,round(w/.8))
    a=math.atan2(.20,.52);L=G();m=max(1,round(w/1.05))
    for i in range(m):
        x=-w/2+(i+.5)*w/m;K=G();K.quad((-.46,0,0),(.46,0,0),(.46,.46,0),(-.46,.46,0),'atl',W,uv=atl('keys'),n=(0,0,1.));L.join(K,mv(x,0,0))
    ca,sa=math.cos(a),math.sin(a);M=np.array([[1,0,0,0],[0,sa,ca,.875],[0,-ca,sa,.292]],float);g.join(L,M)
    for i in range(int(w/.35)):
        x=-w/2+.2+i*.35;y,z=1.075,-.30;g.lathe([(.028,0),(.028,.03),(.022,.045),(0,.05)],'plain',hx(('ff4a38','4cff66','ffc040')[i%3]),8,c=(x,z),k=-1.) if 0 else g.box(x-.03,x+.03,1.06,1.09,-.35,-.29,'plain',hx(('ff4a38','4cff66','ffc040','f4f0e0')[(i*7+seed)%4]),k=-1.)
    [g.box(x-.01,x+.01,.08,.76,.398,.408,'metal',c*.7) for x in np.linspace(-w/2+.8,w/2-.8,max(1,n-1))];return g
def mimic(w=4.,h=1.7,seed=0):
    """board with the scheme of the works, on a wall"""
    g=G();g.box(-w/2-.06,w/2+.06,-.06,h+.06,0,.07,'metal',GRE*.9,.015);n=max(1,round(w/(h*1.6)));dw=w/n
    for i in range(n): dec(g,'plan',-w/2+(i+.5)*dw,0,dw-.02,h,.072)
    return g
def trafo(seed=0):
    """transformer with ribs and bushings"""
    g=G();c=hx('7e8c8c');g.box(-1.7,1.7,0,.22,-1.2,1.2,'conc',CON);[g.box(-1.6,1.6,.22,.34,z-.08,z+.08,'metal',GRF) for z in (-.6,.6)];g.box(-1.15,1.15,.34,2.2,-.62,.62,'metal',c,.03);g.box(-1.22,1.22,2.18,2.28,-.70,.70,'metal',c*.9,.01)
    for s in (-1,1):
        for x in np.linspace(-1.0,1.0,11): g.box(x-.018,x+.018,.52,2.0,*sorted((s*.62,s*1.02)),'metal',c*.95)
        for y in (.60,1.92): pp(g,[(-1.02,y,s*.86),(1.02,y,s*.86)],.05,'metal',c*.85,6)
    T=G();T.lathe([(0,-.75),(.26,-.75),(.26,.75),(0,.75)],'metal',c*1.05,14);g.join(T,mv(.55,2.92,-.35,rz=math.pi/2));[pp(g,[(x,2.26,-.35),(x,2.72,-.35)],.05,'metal',c*.8,6) for x in (.2,.9)]
    for i,x in enumerate((-.85,-.40,.05)):
        P=[(.10,2.26)]
        for j in range(5): P+=[(.055,2.32+j*.11),(.105,2.35+j*.11),(.055,2.39+j*.11)]
        g.lathe(P+[(.03,2.92),(.03,3.02),(0,3.03)],'plain',hx('7a3c28'),10,c=(x,.28))
    dec(g,'s_volt',0,1.1,1.1,.36,.622) if 0 else dec(g,'s_volt',0,1.55,.95,.30,1.025) if 0 else None;return g
def lathem(seed=0):
    """turning lathe along x, worker at +z"""
    g=G();c=hx('5f8070');g.box(-1.45,-.75,0,.72,-.32,.32,'metal',c*.85,.04);g.box(.95,1.45,0,.72,-.32,.32,'metal',c*.85,.04);g.box(-1.5,1.5,.72,.92,-.30,.30,'metal',c,.03);[g.box(-.75,1.45,.92,.96,z-.05,z+.05,'metal',STL*1.2) for z in (-.17,.17)];g.box(-1.48,-.78,.90,1.42,-.30,.30,'metal',c*1.05,.05);rcyl(g,(-.80,1.16,0),(-.62,1.16,0),.20,'metal',STL*1.25,16);rcyl(g,(-.62,1.16,0),(.55,1.16,0),.055,'metal',hx('c0b8a8'),10);[g.box(-.64,-.55,1.16+.13*math.sin(a)-.03,1.16+.13*math.sin(a)+.03,.13*math.cos(a)-.03,.13*math.cos(a)+.03,'metal',STL) for a in (0,2.1,4.2)]
    g.box(-.10,.32,.95,1.03,-.28,.36,'metal',c*.9,.01);g.box(0,.22,1.03,1.16,-.10,.18,'metal',STL,.01);g.box(-.02,.10,1.13,1.19,-.18,-.05,'metal',STL*1.3);g.box(-.14,.36,.55,.95,.30,.40,'metal',c,.02);K=valw(.11,STL*1.1,8);g.join(K,mv(.08,.74,.46,rx=math.pi/2));g.box(.75,1.15,.94,1.26,-.13,.13,'metal',c*1.05,.04);rcyl(g,(.62,1.16,0),(.76,1.16,0),.045,'metal',STL*1.2,8);K=valw(.10,STL*1.1,8);g.join(K,mv(1.22,1.16,0,rz=math.pi/2))
    dec(g,'gaug',-1.13,1.10,.50,.26,.302);g.box(-.72,.92,.10,.30,-.30,.34,'metal',c*.6,.01);pp(g,[(-.9,1.4,-.28),(-.9,1.85,-.28),(-.6,1.95,.05)],.018,'metal',INK,5);K=G();K.lathe([(.03,.10),(.10,.0)][::-1],'metal',INK,8);K.lathe([(0,.012),(.085,.012)],'plain',hx('fff0c8'),8,k=-1.) if 0 else None;g.join(K,mv(-.58,1.86,.08));[g.box(-.5+.3*i,-.3+.3*i,.30,.305,-.2+.1*i,.1,'metal',STL) for i in range(3)];return g
def drillm(seed=0):
    """column drill, worker at +z"""
    g=G();c=hx('4f7486');g.box(-.42,.42,0,.18,-.5,.5,'metal',c*.85,.04);rcyl(g,(0,.18,-.25),(0,2.35,-.25),.13,'metal',STL*1.15,12);g.box(-.36,.36,.88,.98,-.32,.44,'metal',c,.03);g.box(-.10,.10,.80,1.02,-.40,-.10,'metal',c*.9);g.box(-.28,.28,1.65,2.25,-.55,.42,'metal',c,.07);rcyl(g,(0,1.42,.20),(0,1.66,.20),.075,'metal',STL,10);rcyl(g,(0,1.14,.20),(0,1.42,.20),.020,'metal',GAL,6);K=G();[K.tube([(0,0,0),(.26*math.cos(a),0,.26*math.sin(a))],.014,'metal',STL*1.2,5) for a in (.3,2.4,4.5)];g.join(K,mv(.34,1.72,.18,rz=math.pi/2));g.join(motorb(.17,.42,ORN),mv(0,2.20,-.28));g.box(-.20,.20,.98,1.08,.05,.34,'metal',hx('8a8d90'),.01);dec(g,'gaug',0,1.86,.36,.20,.422);return g
def pressm(seed=0,H=3.3):
    """hydraulic press, worker at +z"""
    g=G();c=hx('a9963c');[g.box(s*.86-.22,s*.86+.22,0,H,-.50,.50,'metal',c,.06) for s in (-1,1)];g.box(-1.08,1.08,H-.85,H,-.55,.55,'metal',c*1.03,.06);g.box(-1.15,1.15,0,.78,-.60,.62,'metal',c*.92,.05);rcyl(g,(0,H-1.35,0),(0,H-.80,0),.24,'metal',STL*1.3,16);g.box(-.55,.55,H-1.62,H-1.32,-.42,.42,'metal',STL,.03);g.box(-.62,.62,.78,.92,-.46,.46,'metal',STL*.9,.02);g.box(-.35,.35,.92,1.0,-.25,.25,'plain',heat(.55),.01,k=-1.) if seed%2 else g.box(-.35,.35,.92,1.0,-.25,.25,'metal',RIV)
    rcyl(g,(0,H,0),(0,H+.45,0),.34,'metal',BLU,16);g.tube([(.3,H+.25,0),(.9,H+.35,-.1),(1.2,H-.1,-.4),(1.2,.9,-.45)],.035,'plain',INK,5);dec(g,'haz',0,H-.62,1.5,.36,.552);g.box(1.10,1.34,.95,1.65,.1,.5,'metal',GRE,.02);dec(g,'keys',1.22,1.1,.2,.42,.502);return g
def weldset(seed=0):
    """welding set with two bottles on a cart"""
    g=G();g.box(-.36,.36,.14,.80,-.24,.30,'metal',hx('3f6f9a'),.03);dec(g,'gaug',0,.5,.44,.22,.302);g.box(-.42,.42,.08,.14,-.55,.36,'metal',GRF)
    for s,c in ((-1,'3a6fa8'),(1,'d8d4c8')): g.lathe([(0,.14),(.115,.14),(.12,.18),(.12,1.28),(.09,1.42),(.04,1.48),(.04,1.60),(0,1.60)],'metal',hx(c),12,c=(s*.17,-.42),k=.2)
    for s in (-1,1): rcyl(g,(s*.44,.16,-.38),(s*.52,.16,-.38),.16,'plain',INK,12);pp(g,[(s*.30,.8,-.25),(s*.30,1.05,-.62)],.018,'metal',STL,5)
    pp(g,[(-.30,1.05,-.62),(.30,1.05,-.62)],.02,'metal',STL,5);a=np.linspace(0,12.5,26);g.tube([(.36+.03*math.sin(q*2),.35+.18*math.sin(q),.05+.18*math.cos(q)) for q in a],.022,'plain',INK,4) ;return g
def castb(seed=0): return gearw(.55,.2,20,seed)
# --------------------------------------------------------------- washing room, canteen
def showerp(seed=0):
    """shower on a wall (wall at z=0)"""
    g=G();c=hx('c8ccce');pp(g,[(0,.95,.05),(0,2.12,.05),(0,2.20,.12),(0,2.18,.30)],.016,'metal',c,6);L=G();L.lathe([(.085,0),(.07,.02),(.02,.06)],'metal',c,10);g.join(L,mv(0,2.10,.32,rx=.25));[g.join(valw(.045,(RED_,BLU)[i],8),mv((i-.5)*.16,1.05,.09,rx=math.pi/2)) for i in range(2)];pp(g,[(-.12,1.05,.05),(.12,1.05,.05)],.018,'metal',c,6);return g
def showw(n=3,seed=0,w=.95,d=1.05,h=1.95):
    """tiled walls between showers, along x; wall at z=0"""
    g=G()
    for i in range(n+1): x=-n*w/2+i*w;g.box(x-.05,x+.05,0,h,0,d,'glz',hx('dcebe2'),skip='bk')
    for i in range(n): g.join(showerp(i),mv(-n*w/2+(i+.5)*w,0,0))
    g.box(-n*w/2,n*w/2,0,.10,d-.08,d+.04,'glz',hx('cfe0d6'),skip='b');return g
def sinkr(n=3,seed=0):
    """washbasins with mirrors on a wall (wall at z=0)"""
    g=G();c=hx('eceae2')
    for i in range(n):
        x=(i-(n-1)/2)*.72;P=[(.0,.62),(.10,.62),(.46,.74),(.48,.84),(.0,.84)];g.box(x-.27,x+.27,.70,.86,0,.46,'plain',c,.035,skip='k',k=.5);g.box(x-.20,x+.20,.862,.868,.08,.38,'plain',hx('a8aca8'));g.box(x-.05,x+.05,.45,.72,.02,.14,'plain',c,.02);pp(g,[(x,.86,.06),(x,1.05,.06),(x,1.08,.12),(x,1.02,.18)],.014,'metal',hx('d0d4d6'),6);pp(g,[(x,.5,.08),(x,.12,.08),(x,.12,.0)],.022,'metal',STL,6);g.box(x-.24,x+.24,1.25,1.85,0,.02,'plain',hx('9ab0b6'),.004,k=1.);[g.join(valw(.03,(RED_,BLU)[j],6),mv(x+(j-.5)*.18,.92,.06)) for j in range(2)]
    return g
def ctable(seed=0,L=1.8,cl=1):
    """canteen table with four stools fixed to it"""
    g=G();r=rnd(seed);t=(hx('e6dcc0'),hx('b8d0c4'),hx('e2c8a0'))[seed%3];g.box(-L/2,L/2,.72,.76,-.40,.40,'plain',t,.012,k=.4);g.box(-L/2-.006,L/2+.006,.715,.745,-.406,.406,'metal',GAL,skip='tb')
    for x in (-L*.32,L*.32): pp(g,[(x,.03,0),(x,.72,0)],.035,'metal',GRF*1.6,8);g.box(x-.24,x+.24,.0,.04,-.04,.04,'metal',GRF*1.6)
    for x in (-L*.28,L*.28):
        for s in (-1,1): pp(g,[(x,.20,0),(x,.20,s*.62),(x,.44,s*.62)],.022,'metal',GRF*1.6,6);g.lathe([(0,.43),(.17,.43),(.18,.455),(.17,.48),(0,.485)],'plain',(hx('b4482c'),hx('3f6f80'),hx('c09a3a'))[(seed+1)%3],12,c=(x,s*.62),k=.3)
    if cl:
        for i in range(3):
            x,z=-L*.32+i*L*.32,(.18,-.2,.15)[i]
            if r.random()<.75: g.box(x-.18,x+.18,.76,.775,z-.12,z+.12,'plain',hx('9a6a48'),.004);g.lathe([(.05,.775),(.10,.80),(.105,.80)],'plain',hx('f0ece0'),12,c=(x-.05,z));g.lathe([(.098,.797),(0,.797)],'plain',hx(('b8442c','d8b060','6a8a3a')[int(r.integers(3))]),10,c=(x-.05,z));g.lathe([(.032,.775),(.036,.86),(.030,.86),(.028,.80)],'plain',hx('d8ecec'),8,c=(x+.11,z-.03),k=.6);g.lathe([(.026,.84),(0,.84)],'plain',hx('a8502a'),7,c=(x+.11,z-.03))
        g.lathe([(.03,.76),(.032,.84),(.02,.86),(0,.87)],'plain',hx('f0f0e8'),7,c=(0,.0));g.lathe([(.04,.76),(.045,.86),(.04,.87),(0,.87)],'plain',hx('c8c0a8'),8,c=(.10,.03))
    return g
def serv(L=5.,seed=0):
    """serving counter along x: people come from +z, cooks at -z"""
    g=G();c=hx('c6cccc');g.box(-L/2,L/2,.10,.86,-.42,.36,'metal',c,.01);g.box(-L/2+.04,L/2-.04,0,.10,-.36,.30,'plain',INK);g.box(-L/2-.03,L/2+.03,.86,.90,-.45,.40,'metal',hx('dfe3e3'),.008,k=.3)
    for i in range(3): pp(g,[(-L/2,.80,.44+.09*i),(L/2,.80,.44+.09*i)],.013,'metal',hx('dfe3e3'),5)
    for x in np.linspace(-L/2+.2,L/2-.2,max(2,round(L/1.2))): g.box(x-.015,x+.015,.74,.79,.34,.64,'metal',c*.9);prism(g,[(.36,.55),(.62,.76),(.62,.79),(.36,.79)],.012,'metal',c*.9,x=x)
    n=max(2,round((L-1.0)/.62));r=rnd(seed);F=('b8542c','d8b46a','7c8f3a','c8a070','a8362a','e8dcb8')
    for i in range(n):
        x=-L/2+.5+(L-1.0)*(i+.5)/n;g.box(x-.27,x+.27,.90,.93,-.30,.14,'metal',hx('e4e8e8'),.004);g.box(x-.24,x+.24,.905,.934,-.27,.11,'plain',hx(F[int(r.integers(6))])*.9);[g.box(x-.24+.46*r.random(),x-.18+.46*r.random()+.05,.93,.955,-.25+.3*r.random(),-.20+.3*r.random()+.05,'plain',hx(F[int(r.integers(6))])) for _ in range(5)] if 0 else [g.join(rock(.045,seed*9+i*5+j,'plain',hx(F[(i+j)%6])),mv(x-.17+.11*j,.945,-.17+.18*(j%2))) for j in range(4)]
    for x in np.linspace(-L/2+.1,L/2-.1,max(2,round(L/1.6)+1)): pp(g,[(x,.90,-.02),(x,1.42,-.02),(x,1.42,.26)],.015,'metal',hx('dfe3e3'),5)
    g.quad((-L/2+.1,1.06,.30),(L/2-.1,1.06,.30),(L/2-.1,1.42,.12),(-L/2+.1,1.42,.12),'plain',hx('7f9a9a'),k=1.) if 0 else None;g.box(-L/2+.05,L/2-.05,1.42,1.45,-.12,.30,'metal',c,.004)
    # trays, glasses
    for j in range(7): g.box(-L/2+.08,-L/2+.44,1.45+j*.018,1.460+j*.018,-.10,.24,'plain',hx('b06a3a')*(.9+.04*(j%3)))
    for j in range(10): g.lathe([(.032,1.45),(.036,1.55),(.028,1.55)],'plain',hx('d8ecec'),7,c=(-L/2+.7+.085*(j%5),-.0+.12*(j//5)),k=.6)
    return g
def krange(seed=0):
    """big kitchen stove with pots, front +z"""
    g=G();c=hx('c2c8c8');g.box(-.95,.95,.12,.84,-.42,.42,'metal',c,.012);[g.box(x-.03,x+.03,0,.12,z-.03,z+.03,'metal',GRF) for x in (-.88,.88) for z in (-.35,.35)];g.box(-.98,.98,.84,.88,-.45,.45,'metal',INK*1.4,.008)
    for i in range(2): x=(i-.5)*.95;g.box(x-.38,x+.38,.22,.62,.42,.445,'metal',c*.92,.01);pp(g,[(x-.28,.68,.46),(x+.28,.68,.46)],.014,'metal',STL*1.2,5)
    [disc(g,-.7+.28*i,.755,.424,.03,(0,0,1),'plain',INK,0,8,'z') for i in range(6)]
    from_=[(-.55,-.12,.26,.42,'d0d4d6'),(.18,.02,.20,.26,'c86a3a'),(.68,-.14,.17,.36,'d0d4d6')]
    for x,z,q,h,t in from_: g.lathe([(0,.88),(q,.88),(q+.004,.88+h),(q-.02,.88+h),(q-.02,.88+h-.05)],'metal',hx(t),14,c=(x,z),k=.4);g.lathe([(q-.02,.88+h-.06),(0,.88+h-.06)],'plain',hx(('b8442c','d8b060','6a3a20')[int(q*50)%3]),12,c=(x,z));[pp(g,[(x+s*q,.88+h*.75,z-.06),(x+s*(q+.06),.88+h*.75,z-.05),(x+s*(q+.06),.88+h*.75,z+.05),(x+s*q,.88+h*.75,z+.06)],.012,'metal',INK,4) for s in (-1,1)]
    return g
def khood(w=2.4,seed=0,up=1.4):
    """hood over the stove, y=0 lower edge; wall at -z"""
    g=G();c=hx('cdd2d2');A=[(-w/2,0,.6),(w/2,0,.6),(w/2,0,-.5),(-w/2,0,-.5)];B=[(-.3,.55,.1),(.3,.55,.1),(.3,.55,-.4),(-.3,.55,-.4)]
    g.box(-w/2,w/2,-.10,.0,-.5,.6,'metal',c,skip='tb')
    I=lambda p:(p[0]*.965,p[1]-.035,p[2]*.95)
    for i in range(4): j=(i+1)%4;g.quad(A[i],A[j],B[j],B[i],'metal',c);g.quad(I(A[j]),I(A[i]),I(B[i]),I(B[j]),'metal',c*.5)
    g.box(-.3,.3,.55,.55+up,-.4,.1,'metal',c*.95,skip='tb');return g
def samovar(seed=0):
    g=G();g.lathe([(.10,0),(.10,.04),(.05,.08),(.06,.12),(.17,.20),(.19,.42),(.15,.52),(.16,.54),(.08,.58),(.07,.66),(0,.68)],'metal',hx('d8b060'),14,k=.6);[g.tube([(s*.17,.36,0),(s*.25,.40,0),(s*.25,.30,0),(s*.18,.28,0)],.012,'metal',hx('c8a050'),4) for s in (-1,1)];g.tube([(0,.20,.16),(0,.20,.25),(0,.16,.27)],.014,'metal',hx('c8a050'),5);return g
def turnst(seed=0):
    """turnstile with three arms: people go along z"""
    g=G();c=hx('8d9a9c');g.box(-.16,.16,0,1.0,-.45,.45,'metal',c,.03);g.box(-.18,.18,1.0,1.05,-.48,.48,'metal',hx('dfe3e3'),.012);[g.box(.12,.165,.62,.66,-.4,.4,'metal',INK) for _ in (0,)];g.lathe([(.02,0),(.02,.03),(0,.03)],'plain',hx('4cff66'),8,c=(0,.36),k=-1.) if 0 else g.box(-.05,.05,1.05,1.075,.30,.40,'plain',hx('4cff66'),k=-1.)
    rcyl(g,(.16,.88,0),(.26,.82,0),.075,'metal',STL,10)
    A=np.array([.7071,-.7071,0]);P0=np.array([.7071,.7071,0]);Z0=np.array([0,0,1.])
    for a in (0,2.094,4.189): d=A*.7071+(P0*math.cos(a)+Z0*math.sin(a))*.7071;n0=np.array([.24,.83,0]);pp(g,[tuple(n0),tuple(n0+d*.56)],.019,'metal',hx('e2e6e6'),6)
    return g
# --------------------------------------------------------------- scrap
def magn(seed=0,drop=5.,load=1):
    """round magnet on chains, y=0 its lower side"""
    g=G();r=rnd(seed);g.lathe([(0,.0),(.92,.0),(1.02,.06),(1.02,.34),(.88,.42),(.40,.52),(.40,.62),(0,.64)],'metal',GRF*1.3,22);g.lathe([(1.03,.14),(1.05,.14),(1.05,.26),(1.03,.26)],'metal',YEL,22)
    for a in (.5,2.6,4.7): pp(g,[(.72*math.cos(a),.44,.72*math.sin(a)),(0,1.75,0)],.030,'metal',STL,5)
    g.lathe([(.12,1.68),(.16,1.80),(.12,1.95),(.05,2.0)],'metal',YEL,10);[g.tube([(q,1.95,0),(q*1.3,drop,0)],.022,'metal',INK,4,cap=False) for q in (-.12,.12)];pp(g,[(.2,.62,.2),(.5,1.6,.3),(.32,drop,.1)],.02,'plain',INK,4)
    if load:
        for i in range(12): a=r.random()*6.28;d=.8*math.sqrt(r.random());L=.5+.8*r.random();c=np.array([d*math.cos(a),-.10-.25*r.random(),d*math.sin(a)]);v=np.array([r.random()-.5,-.4*r.random(),r.random()-.5]);v=v/np.linalg.norm(v)*L/2;bar(g,c-v,c+v,.05+.14*r.random(),.03+.05*r.random(),('rivet','metal','corr')[i%3],(hx('8a5038'),hx('6a7074'),hx('4f7a86'),hx('a08a3a'))[int(r.integers(4))]*1.15)
    return g
def scrapb(seed=0,full=1):
    """bucket for scrap: a trough open on top"""
    g=G();c=ORN*.85;L,w,h=3.4,1.1,1.25;P=[(-w,h),(-w*.72,.18),(w*.72,.18),(w,h)]
    for i in range(3): (z0,y0),(z1,y1)=P[i],P[i+1];q=[(-w+.05,h),(-w*.72+.03,.23),(w*.72-.03,.23),(w-.05,h)];(u0,v0),(u1,v1)=q[i],q[i+1];g.quad((-L/2,y0,z0),(L/2,y0,z0),(L/2,y1,z1),(-L/2,y1,z1),'rivet',c*1.35);g.quad((L/2,v0,u0),(-L/2,v0,u0),(-L/2,v1,u1),(L/2,v1,u1),'rivet',c*.8)
    for s in (-1,1):
        x=s*L/2;V=[(x,y,z) for z,y in P];F=[(0,1,2),(0,2,3)];N_=np.tile((float(s),0,0),(4,1));U=[(z,y) for z,y in P];F=F if s<0 else [f[::-1] for f in F];g.add(V,N_,U,F,'rivet',c*1.35);V2=[(x-s*.05,y,z) for x,y,z in V];g.add(V2,-N_,U,[f[::-1] for f in F],'rivet',c*.8);g.box(-L/2-.06,L/2+.06,h-.08,h+.04,*sorted((s*w,s*(w+.10))),'metal',c,.01)
        for q in (-1.1,0,1.1): bar(g,(q,.16,s*w*.74),(q,h-.05,s*(w+.03)),.10,.08,'metal',c)
        rcyl(g,(x,h-.35,0),(x+s*.30,h-.35,0),.12,'metal',STL,10)
    [g.box(x-.10,x+.10,0,.2,-w*.75,w*.75,'metal',GRF) for x in (-1.1,1.1)]
    if full: g.join(scraph(1.15,.62,seed,18,1.45),mv(0,.98,0))
    return g
def scraph(R=2.2,h=1.4,seed=0,n=46,sx=1.):
    """heap of scrap: beams, pipes, sheets, wheels on a dark core"""
    g=G();r=rnd(seed+3);K=sandh(R*.98,h*.92,seed,'gravel','5a463c');g.join(K,mv(0,0,0) if sx==1. else np.array([[sx,0,0,0],[0,1,0,0],[0,0,.82,0]],float))
    C=(hx('8a5038'),hx('6a4232'),hx('6a7074'),hx('4f7a86'),hx('a08a3a'),hx('8a3a2c'),hx('5c6a58'),hx('9a6a4a'))
    for i in range(n):
        a=r.random()*6.283;d=R*math.sqrt(r.random())*.92;y=h*max(0,1-d/R)**1.05+.05;c=np.array([d*math.cos(a)*sx,y,d*math.sin(a)*(1 if sx==1 else .82)]);t=C[int(r.integers(8))]*(.9+.3*r.random());k=int(r.integers(7));b=r.random()*6.283;v=np.array([math.cos(b),(r.random()-.35)*.6,math.sin(b)]);v/=np.linalg.norm(v)
        if k<2: L=.35+.75*r.random();bar(g,c-v*L,c+v*L,.07+.09*r.random(),.05+.10*r.random(),'rivet',t*1.4)
        elif k==2: L=.4+.6*r.random();rcyl(g,c-v*L,c+v*L,.05+.09*r.random(),'metal',t,8,cap=1)
        elif k==3:
            s=.35+.5*r.random();P=np.array([[(x*s,.10*math.sin(x*3+i)+.12*z*z,z*s*.8) for x in (-1,-.2,.6,1)] for z in (-1,.1,1)]);S=G();S.sheet(P,'corr' if i%2 else 'rivet',t*1.25,two=True);g.join(S,mv(*c+np.array([0,.10,0]),ry=b,rx=(r.random()-.5)*1.0,rz=(r.random()-.5)*1.0))
        elif k==4: g.join(gearw(.18+.16*r.random(),.08,10,i,t),mv(*c,ry=b,rx=(r.random()-.5)*1.6))
        elif k==5: S=G();S.lathe([(.30,-.09),(.34,-.05),(.34,.05),(.30,.09),(.19,.09),(.19,-.09)],'plain',INK*1.1,12);g.join(S,mv(*c,ry=b,rx=(r.random()-.5)*1.8)) if i%3==0 else None
        else: S=G();s=.16+.2*r.random();S.box(-s,s,-s*.6,s*.6,-s*.8,s*.8,'rivet',t*1.35,.02);g.join(S,mv(*c,ry=b,rx=(r.random()-.5)*1.2,rz=(r.random()-.5)*.8))
    return g
def balew(seed=0):
    """pressed bale of scrap"""
    g=G();r=rnd(seed);g.box(-.55,.55,.02,.80,-.45,.45,'corr',hx('6a6a66'),.05);C=(hx('8a5038'),hx('6a7074'),hx('4f7a86'),hx('b0a05a'),hx('9a3a2c'))
    for i in range(26):
        f=int(r.integers(5));u,v=(r.random()-.5)*.9,.12+.58*r.random();s=.09+.12*r.random();c=C[int(r.integers(5))];q=.012+.03*r.random()
        if f<2: z=(.45,-.45)[f];g.box(u-s,u+s,v-s*.6,v+s*.6,*sorted((z,z+math.copysign(q,z))),'rivet',c*1.3)
        elif f<4: x=(.55,-.55)[f-2];g.box(*sorted((x,x+math.copysign(q,x))),v-s*.6,v+s*.6,u*.8-s*.8,u*.8+s*.8,'rivet',c*1.3)
        else: g.box(u-s,u+s,.80,.80+q,(v-.4)*.9-s*.6,(v-.4)*.9+s*.6,'rivet',c*1.3)
    return g
