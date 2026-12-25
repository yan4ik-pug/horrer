"""steel works 5: reheating furnace, ladle car, rails in the floor, laboratory, kitchen, halls of the people"""
from kitz import *
from kitp import dec
from kitx import *
def rfurn(seed=0,H=12.4):
    """reheating furnace along x, bars leave at +x; the flue goes up to y=H at -z"""
    g=G();r=rnd(seed);b=hx('d8a890');c=GRE*.8;g.box(-3.1,3.1,0,.32,-1.7,1.7,'conc',CON*.8,skip='b');g.box(-3.0,3.0,.32,2.45,-1.55,1.55,'brick',b,skip='bt')
    a=np.linspace(-1,1,9);P=np.array([[(x,2.45+.42*(1-q*q),q*1.55) for x in (-3.0,3.0)] for q in a]);g.sheet(P,'brick',b*.9)
    for s in (-1,1):
        v=[(s*3.0,2.45+.42*(1-q*q),q*1.55) for q in a];n=len(v);g.add([(s*3.0,2.45,0)]+v,np.tile((float(s),0,0),(n+1,1)),[(p[2],p[1]) for p in [(0,2.45,0)]+v],[(0,i+1,i+2) if s<0 else (0,i+2,i+1) for i in range(n-1)],'brick',b*.95)
    for x in np.linspace(-2.8,2.8,6):
        for s in (-1,1): g.box(x-.09,x+.09,.1,3.0,*sorted((s*1.55,s*1.72)),'metal',c,.0,skip='b')
        g.tube([(x,2.92,-1.66),(x,2.92,1.66)],.028,'metal',STL,5)
    # ends: slot with fire, door on chains
    for s,q in ((1,.12),(-1,.55)):
        x=s*3.0;g.box(*sorted((x-.02*s,x+.10*s)),.45,1.75,-1.05,1.05,'metal',SOO*1.1,.02);g.quad(*([(x+.104*s,.70,.72),(x+.104*s,.70,-.72),(x+.104*s,1.12,-.72),(x+.104*s,1.12,.72)] if s>0 else [(x+.104*s,.70,-.72),(x+.104*s,.70,.72),(x+.104*s,1.12,.72),(x+.104*s,1.12,-.72)]),'plain',heat(q),n=(float(s),0,0),k=-1.)
        g.box(*sorted((x+.10*s,x+.24*s)),1.06,1.72,-.86,.86,'rivet',SOO*1.2,.03);g.box(*sorted((x+.02*s,x+.42*s)),.42,.62,-.9,.9,'metal',GRF,.02)
        for z in (-1.18,1.18): g.box(*sorted((x+.02*s,x+.18*s)),.2,3.55,z-.08,z+.08,'metal',c,skip='b')
        g.box(*sorted((x-.02*s,x+.22*s)),3.40,3.60,-1.3,1.3,'metal',c);[rcyl(g,(x+.26*s,3.5,z-.05),(x+.26*s,3.5,z+.05),.15,'metal',YEL,12) for z in (-.6,.6)];[g.tube([(x+.17*s,1.7,z),(x+.17*s,3.5,z)],.016,'metal',DRK,4) for z in (-.6,.6)]
    # burners with their pipes on both sides
    for s in (-1,1):
        g.tube([(-3.0,2.12,s*1.95),(3.0,2.12,s*1.95)],.10,'metal',YEL,8);g.tube([(-3.0,.62,s*1.92),(3.0,.62,s*1.92)],.13,'metal',BLU,8)
        for x in np.linspace(-2.24,2.24,5):
            rcyl(g,(x,1.30,s*1.52),(x,1.30,s*1.86),.17,'metal',STL,10);rcyl(g,(x,1.30,s*1.86),(x,1.30,s*1.93),.21,'metal',GRF*1.3,10);g.tube([(x,2.12,s*1.95),(x+.10,1.75,s*2.06),(x,1.42,s*1.92)],.032,'metal',DRK*1.5,5);g.tube([(x,.62,s*1.92),(x,1.14,s*1.90)],.045,'metal',BLU,5);g.quad(*[(x+.34+u*.07*s,1.62+v*.07,s*1.556) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],'plain',heat(.12),n=(0,0,float(s)),k=-1.)
    # flue
    g.box(-2.6,-1.7,2.4,3.5,-1.45,-.55,'metal',SOO*1.2,.03);g.lathe([(.40,3.45),(.34,3.62),(.34,H)],'rivet',hx('9a8c80'),14,c=(-2.15,-1.0));[ringf(g,.34,y,14,.10,SOO,.06) for y in (3.7,6.2,8.7,11.2)] if 0 else None
    for y in (4.6,7.,9.4): L=G();ringf(L,.335,0,14,.10,SOO,.06);g.join(L,mv(-2.15,y,-1.0))
    return g
def mouth7(seed=0,w=1.5):
    """slot in the side of a bridge where the red bar goes in; wall at x=0, looks to +x"""
    g=G();g.box(0,.09,.52,1.22,-w/2-.10,-w/2,'metal',YEL*.95);g.box(0,.09,.52,1.22,w/2,w/2+.10,'metal',YEL*.95);g.box(0,.09,1.12,1.22,-w/2,w/2,'metal',YEL*.95);g.quad((.012,.46,w/2),(.012,.46,-w/2),(.012,1.12,-w/2),(.012,1.12,w/2),'plain',hx('0c0a0a'),n=(1.,0,0));g.box(.0,.16,.80,.98,-.42,.42,'plain',heat(.36),0,skip='l',k=-1.);return g
def ftrack(L=6.,g_=.78):
    """rails let into a floor, along z"""
    g=G()
    for s in (-1,1):
        x=s*g_;g.box(x-.035,x+.035,-.05,.020,-L/2,L/2,'metal',GAL*1.1,skip='bkf',k=.4)
        for a,b in ((-.13,-.06),(.06,.13)): g.box(x+a,x+b,-.05,.012,-L/2,L/2,'metal',STL*.75,skip='bkf')
        g.quad((x-.062,.004,L/2),(x+.062,.004,L/2),(x+.062,.004,-L/2),(x-.062,.004,-L/2),'plain',DRK*.6)
    return g
def lcar7(seed=0):
    """low car under a ladle, runs along x; the ladle stands at y=.52"""
    g=G();c=YEL*.9
    for z in (-1.0,1.0): g.box(-1.75,1.75,.24,.50,z-.16,z+.16,'metal',c,.02)
    for x in (-1.35,1.35): g.box(x-.18,x+.18,.24,.48,-1.0,1.0,'metal',c*.9)
    g.box(-1.0,1.0,.40,.52,-1.0,1.0,'rivet',SOO*1.2)
    for x in (-1.15,1.15):
        for z in (-.78,.78): rcyl(g,(x,.24,z-.06),(x,.24,z+.06),.23,'metal',STL,14)
    for s in (-1,1): g.box(*sorted((s*1.75,s*1.95)),.22,.52,-.9,.9,'metal',DRK*1.4,.02);dec(g,'haz',0,.25,1.8,.24,s*1.952,W,'x',s)
    g.join(motorb(.22,.6,ORN),mv(1.3,.50,-.55,ry=math.pi/2));return g
def glas(g,x,y,z,k,c):
    """flask of glass: 0 cone, 1 ball, 2 bottle"""
    P={0:[(0,0),(.075,0),(.080,.012),(.022,.135),(.020,.18),(.026,.186)],1:[(0,0),(.03,.003),(.066,.05),(.060,.10),(.020,.14),(.018,.215),(.024,.22)],2:[(0,0),(.045,0),(.047,.13),(.020,.17),(.020,.205),(.026,.208),(.0,.21)]}[k];g.lathe(P,'plain',c,7,c=(x,z),k=.9) if y==0 else None
    if y: L=G();L.lathe(P,'plain',c,7,k=.9);g.join(L,mv(x,y,z))
def labt(seed=0):
    """laboratory table 2.3 m with tiles, glass, balance and a stand"""
    g=G();r=rnd(seed);c=hx('b8c4bc');g.box(-1.15,1.15,0,.08,-.30,.30,'plain',INK);g.box(-1.15,1.15,.08,.84,-.34,.34,'metal',c);g.box(-1.2,1.2,.84,.90,-.38,.40,'glz',hx('eef0ea'),.008)
    for i in range(4): x=-.86+i*.575;g.box(x-.26,x+.26,.12,.60,.34,.356,'metal',c*1.06,.006);g.box(x-.26,x+.26,.64,.80,.34,.356,'metal',c*1.06,.006);g.box(x-.05,x+.05,.70,.72,.356,.378,'metal',GAL);g.box(x+.18,x+.20,.36,.46,.356,.378,'metal',GAL)
    C=[hx(q) for q in ('c8e0e0','d8a030','a8423a','6a9ac0','86b070','e6ecec')]
    for i in range(9): glas(g,-1.02+i*.12+r.uniform(-.02,.02),.90,-.20+.16*(i%2)+r.uniform(-.03,.03),(i*2+seed)%3,C[(i*5+seed)%6]*.9)
    g.box(.10,.62,.90,.92,-.26,-.10,'wood',WD);g.box(.10,.62,1.02,1.035,-.25,-.11,'wood',WD)
    for i in range(7): g.lathe([(.011,0),(.013,.15)],'plain',C[(i+seed)%5],6,c=(0,0),k=.8) if 0 else rcyl(g,(.15+i*.07,.92,-.18),(.15+i*.07,1.09,-.18),.012,'plain',C[(i+seed)%5]*.9,6)
    # microscope
    x=.80;g.box(x-.07,x+.07,.90,.92,-.05,.12,'metal',DRK);g.box(x-.02,x+.02,.92,1.16,-.05,0,'metal',DRK*1.2);rcyl(g,(x,1.02,.05),(x,1.20,.035),.020,'metal',STL*1.2,8);rcyl(g,(x,1.18,.03),(x,1.27,-.01),.026,'metal',DRK,8);g.box(x-.05,x+.05,.99,1.0,0,.10,'metal',GRF)
    # rack behind
    for s in (-1,1): g.box(s*1.1-.02,s*1.1+.02,.90,1.75,-.38,-.34,'metal',GAL)
    for y in (1.32,1.70):
        g.box(-1.12,1.12,y,y+.025,-.40,-.20,'metal',GAL*1.1)
        for i in range(7): glas(g,-.95+i*.32+r.uniform(-.04,.04),y+.025,-.30,int(r.integers(1,3)),C[int(r.integers(6))]*.85)
    return g
def gazv(seed=0):
    """machine for soda water"""
    g=G();c=hx(('b8402c','5f8f9a')[seed%2]);g.box(-.44,.44,.10,1.85,-.36,.34,'metal',c,.03,skip='b');g.box(-.40,.40,0,.10,-.32,.30,'metal',INK);g.box(-.38,.38,1.32,1.74,.34,.352,'plain',hx('ffe6b0'),k=-1.) if seed%2 else g.box(-.38,.38,1.32,1.74,.34,.352,'metal',hx('ece2cc'));g.box(-.38,.38,1.50,1.56,.352,.358,'metal',c)
    g.box(-.30,.10,.66,1.12,.335,.346,'plain',hx('1a2224'));g.box(-.32,.12,.62,.67,.33,.47,'metal',GAL*1.1,.008);g.lathe([(.032,0),(.040,.13)],'plain',hx('cfe4e6'),8,c=(0,0),k=.9) if 0 else rcyl(g,(-.10,.67,.40),(-.10,.80,.40),.036,'plain',hx('cfe4e6'),8);[g.box(x-.035,x+.035,.98,1.05,.335,.375,'metal',GAL) for x in (-.18,-.02)]
    for i,q in enumerate(('d8c030','d85a2a')): rcyl(g,(.24,1.10-.15*i,.33),(.24,1.10-.15*i,.375),.042,'plain',hx(q),10)
    g.box(.18,.30,.70,.78,.335,.352,'metal',DRK);g.box(.21,.27,.73,.735,.352,.358,'plain',INK) if 0 else None;return g
def cardb(seed=0):
    """time clock and pockets with cards, on a wall (wall at z=0)"""
    g=G();r=rnd(seed);g.box(-1.35,1.35,.9,2.1,0,.05,'wood',WD*.8,.01)
    for j in range(5):
        y=1.0+j*.205;g.box(-1.28,.62,y,y+.02,.05,.13,'wood',WD*.95);g.box(-1.28,.62,y,y+.09,.12,.135,'wood',WD*1.05)
        for i in range(11): r.random()<.82 and g.box(-1.22+i*.168,-1.09+i*.168,y+.02,y+.155+.03*r.random(),.075,.085,'plain',hx(('ece4cc','d8cdb0','cfd8d4')[r.integers(3)]))
    g.box(.74,1.26,1.05,1.75,.05,.27,'metal',GRE,.03);g.quad((.80,1.32,.272),(1.20,1.32,.272),(1.20,1.72,.272),(.80,1.72,.272),'atl',W,uv=atl('clock'),k=.4);g.box(.90,1.10,1.10,1.16,.27,.31,'metal',DRK);return g
def fridg7(seed=0):
    """white cupboard for cold food, two doors"""
    g=G();c=hx('e4e6e0');g.box(-.62,.62,.12,2.0,-.36,.34,'metal',c,.03);[g.box(x-.03,x+.03,0,.12,z-.03,z+.03,'metal',DRK) for x in (-.55,.55) for z in (-.28,.28)]
    for x in (-.31,.31): g.box(x-.29,x+.29,.42,1.96,.34,.39,'metal',c*1.03,.015);g.box(x-.24*(1 if x>0 else -1)-.018,x-.24*(1 if x>0 else -1)+.018,1.05,1.38,.39,.43,'metal',GAL,.008)
    g.box(-.58,.58,.16,.38,.34,.36,'metal',GAL*.7);[g.box(-.54,.54,.19+i*.05,.21+i*.05,.36,.365,'plain',INK) for i in range(4)];return g
def pot7(g,x,y,z,R=.2,h=.3,c=None,lid=1):
    c=hx('c8cccc') if c is None else c;L=G();L.lathe([(R*.94,0),(R,.02),(R,h),(R+.012,h+.012)],'metal',c,14,k=.5);lid and L.lathe([(R+.01,h),(R*.6,h+.045),(.03,h+.06),(.03,h+.09),(0,h+.095)],'metal',c*1.04,14,k=.5);[L.box(*sorted((s*R,s*(R+.05))),h*.72,h*.80,-.05,.05,'metal',DRK*1.3) for s in (-1,1)];g.join(L,mv(x,y,z))
def ktab7(seed=0):
    """steel kitchen table 2 m with pots and boards"""
    g=G();r=rnd(seed);g.box(-1.,1.,.84,.88,-.40,.40,'metal',hx('d4d8d8'),.008,k=.35);g.box(-.96,.96,.26,.29,-.36,.36,'metal',hx('b8bebe'));[g.box(x-.025,x+.025,0,.84,z-.025,z+.025,'metal',GAL) for x in (-.94,.94) for z in (-.34,.34)]
    if seed%2==0: pot7(g,-.62,.88,-.05,.20,.30);pot7(g,-.16,.88,.08,.15,.18,hx('5a7f98'));g.box(.25,.80,.88,.91,-.20,.18,'wood',WD*1.3);[g.box(.32+i*.13,.40+i*.13,.91,.97,-.12,.10,'plain',hx('b8743a'),.02) for i in range(3)];pot7(g,.45,.29,0,.24,.34,hx('9aa0a0'))
    else: g.box(-.85,-.25,.88,.91,-.22,.20,'wood',WD*1.2);[g.join(rock(.055,seed+i,'plain',hx(('b83a24','d8a030','6a8a3a')[i%3])),mv(-.75+.12*i,.95,-.05+.06*(i%2))) for i in range(5)];pot7(g,.22,.88,0,.22,.20,hx('a8423a'));pot7(g,.70,.88,.02,.16,.32);pot7(g,-.4,.29,0,.26,.30,hx('9aa0a0'))
    return g
def tpipe7(L=6.,seed=0):
    """pipes along the wall of a tunnel, along x, wall at z=0"""
    g=G()
    for y,z,R,c in ((1.92,.20,.11,'c9b89a'),(1.62,.16,.075,'8a5a3a'),(1.42,.14,.055,'5f8a9a')): g.tube([(-L/2,y,z),(0,y,z),(L/2,y,z)],R,'metal',hx(c),8 if R>.08 else 6,cap=False)
    for x in (-L/3,L/6,L/2-.05): g.box(x-.03,x+.03,1.28,2.10,0,.05,'metal',GRF*1.3);[g.box(x-.03,x+.03,y-.03,y,0,.30,'metal',GRF*1.3) for y in (1.80,1.54,1.36)]
    if seed: L_=G();L_.join(valw(.13));g.join(L_,mv(.7,1.62,.36,rx=math.pi/2));rcyl(g,(.7,1.62,.16),(.7,1.62,.36),.03,'metal',STL,6)
    return g
def srl7(L=7.,H=4.4,c=None):
    """rail of stairs along z: high end at -z"""
    g=G();c=YEL if c is None else hx(c);n=max(2,round(L/1.25));y=lambda t:H*(1-t)
    for i in range(n+1): t=i/n;z=-L/2+L*t;g.tube([(0,y(t),z),(0,y(t)+1.05,z)],.021,'metal',c,5,cap=False)
    for h in (1.05,.55): g.tube([(0,H+h,-L/2),(0,h,L/2)],.021 if h>1 else .015,'metal',c,5)
    return g
def chairs7(n=5,seed=0):
    """row of folding seats of plywood, people look to +z"""
    g=G();r=rnd(seed);w=.52;c=hx('a87848')
    for i in range(n+1): x=(i-n/2)*w;g.box(x-.02,x+.02,0,.62,-.02,.03,'metal',DRK*1.4);g.box(x-.025,x+.025,0,.03,-.20,.22,'metal',DRK*1.4);g.box(x-.028,x+.028,.62,.65,-.18,.24,'wood',c*.8)
    for i in range(n):
        x=(i-n/2+.5)*w;t=c*(.92+.16*r.random());L=G();L.box(-w/2+.04,w/2-.04,0,.40,-.014,.014,'pwood',t);g.join(L,mv(x,.48,-.12,rx=-.16));L=G();L.box(-w/2+.05,w/2-.05,-.014,.014,0,.40,'pwood',t);up=r.random()<.55;g.join(L,mv(x,.43,-.06,rx=-1.25 if up else -.05))
    return g
def dboard7(seed=0):
    """drawing board on a stand, front +z"""
    g=G();g.box(-.45,.45,0,.05,-.28,.28,'metal',GRE,.01);[g.box(s*.40-.025,s*.40+.025,.05,1.0,-.03,.03,'metal',GRE) for s in (-1,1)];g.box(-.42,.42,.93,.98,-.03,.03,'metal',GRE);L=G();L.box(-.72,.72,-.46,.46,-.02,.0,'pwood',hx('d8c8a4'));L.quad((-.62,-.38,.004),(.62,-.38,.004),(.62,.38,.004),(-.62,.38,.004),'atl',W,uv=atl('plan'));L.box(-.70,.70,-.05,-.02,.01,.025,'metal',GAL);L.box(.22,.25,-.40,.42,.01,.03,'metal',GAL);g.join(L,mv(0,1.22,.10,rx=-.38))
    g.tube([(-.70,1.6,-.05),(-.72,2.0,.05),(-.40,2.12,.32)],.014,'metal',DRK,5);L=G();L.lathe([(.10,-.10),(.05,0),(.02,.03)],'metal',hx('3f6a5a'),10);g.join(L,mv(-.40,2.12,.34));return g
def hoseb7(seed=0):
    """red box with a fire hose, wall at z=0"""
    g=G();g.box(-.34,.34,0,.72,0,.20,'metal',RED_,.012);g.quad((-.26,.10,.203),(.26,.10,.203),(.26,.62,.203),(-.26,.62,.203),'plain',GLS*1.1,k=.8);a=np.linspace(0,18.8,40);g.tube([((.05+.0095*q)*math.cos(q),.36+(.05+.0095*q)*math.sin(q),.214) for q in a],.012,'plain',hx('e4dcc4'),4);g.box(-.05,.05,.01,.07,.20,.215,'metal',GAL);return g
def swing7(seed=0):
    """old press-wire sign of a shift: no letters, only colours""";return G()
def table7(seed=0):
    """long table with a cloth and a jug, for the hall of meetings"""
    g=G();g.box(-1.6,1.6,.02,.76,-.42,.42,'plain',hx('8a2f2a'),.02,skip='b');g.box(-1.62,1.62,.76,.79,-.44,.44,'plain',hx('96352e'),.01);g.lathe([(.07,0),(.085,.06),(.05,.20),(.06,.25)],'plain',hx('cfe0e0'),10,c=(0,0),k=.9) if 0 else None;L=G();L.lathe([(.0,0),(.07,.0),(.085,.07),(.045,.20),(.058,.25)],'plain',hx('cfe0e0'),10,k=.9);g.join(L,mv(.3,.79,0));[g.join(L_,mv(x,.79,.05)) for x in (.05,.55) for L_ in (_cup(),)];g.box(-.9,-.6,.79,.80,-.14,.10,'plain',hx('ece8dc'));return g
def _cup(): L=G();L.lathe([(0,0),(.028,0),(.034,.10)],'plain',hx('d8e6e6'),8,k=.9);return L
def scale7(seed=0):
    """platform balance"""
    g=G();g.box(-.45,.45,0,.16,-.35,.35,'metal',GRE,.02);g.box(-.05,.05,.16,1.15,-.42,-.34,'metal',GRE);g.box(-.38,.38,1.12,1.24,-.44,-.32,'metal',GRE,.02);g.box(-.30,.34,1.17,1.19,-.32,-.29,'metal',GAL);g.box(.02,.10,1.13,1.23,-.33,-.27,'metal',BRZ);return g
def hoist7(L=20.,seed=0,x=2.,drop=4.):
    """travelling crane of a small hall, bridge along x, top at y=0"""
    g=G();c=YEL
    for z in (-.7,.7): bar(g,(-L/2,-.45,z),(L/2,-.45,z),.32,.75,'metal',c,6);g.box(-L/2,L/2,-.075,-.02,z-.03,z+.03,'metal',STL)
    for s in (-1,1): g.box(s*L/2-.18,s*L/2+.18,-.72,-.32,-1.5,1.5,'metal',c*.9,.03)
    g.box(x-.8,x+.8,-.02,.10,-.95,.95,'metal',STL);rcyl(g,(x,.36,-.62),(x,.36,.62),.24,'metal',hx('6a7478'),12);g.box(x-.35,x+.35,.02,.2,-.8,.8,'metal',DRK*1.4)
    for a in (-.09,.09): g.tube([(x+a,.2,0),(x+a,-drop+.45,0)],.012,'metal',DRK,4)
    g.box(x-.17,x+.17,-drop+.15,-drop+.5,-.12,.12,'metal',c,.03);a=np.linspace(-1.2,3.4,9);g.tube([(x+.13*math.cos(q),-drop-.12+.13*math.sin(q),0) for q in a],.032,'metal',STL,6);return g
