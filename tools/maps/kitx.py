"""steel works: furnace, ladles, casting, rolling, cranes, belts, big machines. people stand in front of things at +z"""
from kitc import *
from kitb import prism,loft,rcyl,disc,lump
from kitw import vnorm
def pp(g,P,r,l="metal",t=W,n=6,cap=True): g.tube(P,r,l,t,n,cap)
HOT=[hx('ffe6a0'),hx('ffb84a'),hx('ff8426'),hx('e84c14'),hx('9c2010')]
CRU=hx('3a2c26');SOO=hx('5a5048');RIV=hx('b8aaa0');GRE=hx('6f8a7c');GRL=hx('9fb3a6');BLU=hx('4a6f8c');CRM_=hx('ded6c0');GRF=hx('46484c');BRZ=hx('b08a4a');RED_=hx('a83a2a');REF=hx('c9b69c')
def heat(q): q=min(max(q,0.),1.)*4;i=min(int(q),3);return HOT[i]+(HOT[i+1]-HOT[i])*(q-i)
def ringf(g,R,y,n=20,w=.09,t=STL,d=.05,l='metal'): g.lathe([(R-.004,y),(R+d,y),(R+d,y+w),(R-.004,y+w)],l,t,n)
def crust(g,R,y,seed=0,n=9,hot=.35,rough=.05):
    """surface of melted metal: bright cracks between dark skin"""
    r=rnd(seed+50);g.lathe([(R,y),(0,y+.01)],'plain',heat(hot),18,k=-1.)
    for i in range(n):
        a=r.random()*6.283;d=R*math.sqrt(r.random())*.80;q=R*(.14+.17*r.random());m=int(r.integers(5,8));b=r.random()*6;P=[(d*math.cos(a)+q*math.cos(b+j*6.283/m)*(.7+.5*r.random()),y+.022+.015*r.random(),d*math.sin(a)+q*math.sin(b+j*6.283/m)*(.7+.5*r.random())) for j in range(m)]
        P=[p if math.hypot(p[0],p[2])<R*.97 else (p[0]*R*.96/math.hypot(p[0],p[2]),p[1],p[2]*R*.96/math.hypot(p[0],p[2])) for p in P];P=P[::-1];g.add([(d*math.cos(a),y+.05,d*math.sin(a))]+P,np.tile((0,1.,0),(m+1,1)),[(p[0],p[2]) for p in [(0,0,0)]+P],[(0,j+1,(j+1)%m+1) for j in range(m)],'plain',CRU*(.8+.5*r.random()))
def valw(R=.18,c=RED_,n=10):
    """hand wheel, axis y"""
    g=G();a=np.linspace(0,6.283,n+1);g.tube([(R*math.cos(q),0,R*math.sin(q)) for q in a],R*.10,'metal',c,5,cap=False);[g.tube([(0,0,0),(R*math.cos(q),0,R*math.sin(q))],R*.07,'metal',c,4,cap=False) for q in (0,1.571,3.142,4.712)];g.lathe([(R*.2,-.05),(R*.2,.04),(0,.05)],'metal',c*.8,7);return g
def ladle(seed=0,full=1,R=1.42,H=2.6):
    """pouring ladle standing on y=0; trunnions along x at y=1.65"""
    g=G();r=rnd(seed);rb=R*.80;f=lambda y:rb+(R-rb)*y/H;g.lathe([(0,.10),(rb*.9,.0),(rb,.10),(f(H*.5),H*.5),(R,H)],'rivet',RIV,22);g.lathe([(R,H),(R-.22,H),(R-.24,H-.28)],'plain',hx('6a584a'),22)
    for y in (.32,1.25,2.06): ringf(g,f(y),y,22,.13,SOO,.07,'rivet')
    for s in (-1,1):
        g.box(*sorted((s*(f(1.65)-.10),s*(f(1.65)+.26))),1.18,2.12,-.44,.44,'metal',SOO,.05);rcyl(g,(s*(f(1.65)+.20),1.65,0),(s*(f(1.65)+.72),1.65,0),.19,'metal',STL*1.1,12);rcyl(g,(s*(f(1.65)+.70),1.65,0),(s*(f(1.65)+.78),1.65,0),.27,'metal',STL,12)
        for q in (-.30,.30): g.box(*sorted((s*(f(1.0)-.05),s*(f(1.0)+.10))),.45,1.2,q-.05,q+.05,'metal',SOO)
    for i in range(4): a=.785+i*1.571;g.box(-.10,.10,-.0,.12,-.1,.1,'metal',SOO) if 0 else pp(g,[(rb*.75*math.cos(a),0,rb*.75*math.sin(a)),(rb*.75*math.cos(a),.12,rb*.75*math.sin(a))],.12,'metal',SOO,6)
    g.box(-.24,.24,-.16,.03,-.24,.24,'metal',GRF,.03);rcyl(g,(0,-.30,0),(0,-.12,0),.09,'plain',REF*.6,8)
    # frozen drops down the lip
    for i in range(5): a=r.random()*6.28;y0=H;q=R+.03;h=.5+.9*r.random();w=.10+.10*r.random();P=np.array([[(q*math.cos(a-w),H+.01,q*math.sin(a-w)),(q*math.cos(a+w),H+.01,q*math.sin(a+w))],[(f(H-h)*1.03*math.cos(a-w*.3),H-h,f(H-h)*1.03*math.sin(a-w*.3)),(f(H-h)*1.03*math.cos(a+w*.3),H-h,f(H-h)*1.03*math.sin(a+w*.3))]]);g.sheet(P,'plain',CRU*1.2,two=True)
    if full: crust(g,R-.235,H-.24,seed,9,.16)
    else: g.lathe([(R-.24,H-.28),(rb-.24,.4),(0,.36)],'plain',hx('4a3a30'),18)
    return g
def ladhook(wd=3.7,drop=6.,seed=0):
    """beam with two plate hooks under a crane; y=0 = middle of the trunnions, ropes go up to y=drop"""
    g=G();c=YEL;g.box(-wd/2-.30,wd/2+.30,2.55,3.25,-.24,.24,'metal',c,.04);g.box(-wd/2-.32,wd/2+.32,2.45,2.56,-.32,.32,'metal',c*.85);g.box(-wd/2-.32,wd/2+.32,3.24,3.34,-.32,.32,'metal',c*.85);dec(g,'haz',0,2.66,1.6,.40,.245);dec(g,'haz',0,2.66,1.6,.40,-.245,W,'z',-1)
    P=[(-.17,3.0),(-.17,.55),(-.36,.20),(-.42,-.12),(-.28,-.42),(.02,-.52),(.32,-.40),(.44,-.10),(.40,.22),(.27,.20),(.24,-.04),(.12,-.21),(-.04,-.22),(-.19,-.08),(-.17,.10),(.02,.42),(.17,.62),(.17,3.0)]
    for s in (-1,1): prism(g,P,.11,'metal',GRF*1.15,x=s*wd/2);rcyl(g,(s*wd/2-.16,2.9,0),(s*wd/2+.16,2.9,0),.12,'metal',STL,10)
    for x in (-wd*.30,wd*.30):
        g.box(x-.42,x+.42,3.34,3.62,-.20,.20,'metal',c*.9,.03);[rcyl(g,(x+q,3.86,-.12),(x+q,3.86,.12),.30,'metal',DRK*1.5,14) for q in (-.32,.32)]
        for q in (-.60,-.05,.05,.60): g.tube([(x+q,3.86,0),(x+q*.8,drop,0)],.022,'metal',DRK,4,cap=False)
    return g
def pour(h=2.,r0=.075,seed=0,sp=1):
    """stream of steel falling from y=0 to y=-h with sparks"""
    g=G();n=7;y=np.linspace(0,-h,n);r=rnd(seed);g.lathe([(r0*(1-.25*i/(n-1))*(1+.16*math.sin(i*2.3)),float(y[i]),heat(.0+.10*i/n)) for i in range(n)][::-1],'plain',W,8,k=-1.)
    if sp:
        for i in range(26): a=r.random()*6.283;v=.25+1.1*r.random();t=.25+.6*r.random();x=v*t;yy=-h+.05+2.0*t*(.5+r.random()*.7)-2.6*t*t;yy=max(yy,-h+.03);q=.010+.012*r.random();p=np.array([math.cos(a)*x,yy,math.sin(a)*x]);d=np.array([math.cos(a),.8-2*t,math.sin(a)])*.05;g.tube([p-d,p+d],q,'plain',heat(.12+.3*r.random()),3,cap=False,k=-1.)
    return g
def arcf(seed=0):
    """electric furnace: vessel on rockers, roof with three electrodes, mast behind; working door at +z, spout at -x"""
    g=G();r=rnd(seed);R=2.75;c=RIV*.95
    for z in (-1.45,1.45):
        P=[(1.95*math.sin(q)*1.25,1.30-1.22*math.cos(q)) for q in np.linspace(-1.05,1.05,9)]+[(1.7,1.15),(-1.7,1.15)];L=G();prism(L,P,.16,'rivet',SOO*1.3);g.join(L,mv(0,.10,z,ry=math.pi/2));g.box(-2.5,2.5,0,.16,z-.3,z+.3,'metal',GRF)
    g.lathe([(0,.62),(1.5,.72),(R*.86,1.10),(R,1.75),(R,2.05)],'rivet',c*.92,26);g.lathe([(R,2.05),(R+.03,2.05),(R+.03,3.62),(R,3.66)],'metal',hx('6f757a'),26)
    for y in (1.72,2.02,3.55): ringf(g,R+.02,y,26,.12,SOO,.08)
    for i in range(20):
        a=.16+i*6.283/20;ca,sa=math.cos(a),math.sin(a)
        if abs(ca)<.30 and sa>0 or abs(sa)<.28 and ca<0: continue
        pp(g,[((R+.07)*ca,2.16,(R+.07)*sa),((R+.07)*ca,3.52,(R+.07)*sa)],.045,'metal',hx('4f6f86'),5)
    # roof
    g.lathe([(R+.10,3.66),(R+.10,3.86),(R*.92,3.98),(R*.62,4.26),(R*.36,4.40),(R*.34,4.34)],'rivet',c*.8,26);g.lathe([(R*.36,4.40),(0,4.42)],'plain',hx('4a4440'),20);g.lathe([(R*.40,4.32),(R*.40,4.50),(R*.33,4.52)],'metal',STL,20)
    for i in range(3):
        a=1.571+i*2.094;x,z=.44*math.cos(a),.44*math.sin(a);g.lathe([(.27,4.40),(.27,4.56),(.20,4.58)],'metal',STL*1.1,12,c=(x,z));g.lathe([(.165,4.50),(.165,4.82)],'plain',heat(.62),12,c=(x,z),k=-1.);g.lathe([(.165,4.80),(.165,7.6),(.06,7.62),(.06,7.72),(0,7.72)],'plain',GRF*.9,12,c=(x,z))
        y=6.15+.34*(i==0);g.box(x-.30,x+.30,y-.20,y+.20,z-.27,z+.27,'metal',BRZ*.9,.04);x2=(0,-1.05,1.05)[i]
        bar(g,(x,y,z-.2),(x2,y,-4.05),.30,.34,'metal',STL*1.15);g.box(x2-.24,x2+.24,y-.45,y+.55,-4.35,-3.90,'metal',YEL*.9,.03)
        for q in (-.16,.16): pp(g,[(x2+q,y+.25,-4.3),(x2+q,y-.6,-5.0),(x2+q,y-1.5,-5.5),(x2+q,y-1.2,-6.1)],.07,'plain',DRK,6)
    for x in (0,-1.05,1.05): g.box(x-.20,x+.20,0,7.4,-4.62,-4.34,'metal',GRE*.9,.02)
    g.box(-1.6,1.6,0,1.3,-4.95,-4.25,'metal',GRE*.75,.05);g.box(-1.5,1.5,7.3,7.6,-4.75,-4.2,'metal',GRE*.8,.03);dec(g,'haz',0,.5,1.9,.5,-4.245)
    # working door, glowing slit
    g.box(-.78,.78,1.78,3.30,R-.30,R+.22,'metal',GRF*1.2,.05,skip='k');g.box(-.50,.50,2.0,2.86,R+.20,R+.235,'plain',heat(.42),k=-1.);g.box(-.56,.56,2.34,3.10,R+.23,R+.36,'rivet',SOO,.03);g.box(-.62,.62,1.80,1.98,R+.1,R+.75,'metal',GRF,.02);[pp(g,[(s*.42,3.1,R+.3),(s*.42,4.05,R+.25)],.03,'metal',STL,5) for s in (-1,1)]
    # spout
    L=G();L.sheet(np.array([[(-R+.1-1.5*u,2.02-.22*u+.30*(abs(v)**2.4),v*.42*(1-.2*u)) for v in np.linspace(-1,1,7)] for u in (0,.5,1)]),'rivet',SOO*1.1,two=True);L.quad((-R+.1,2.10,.26),(-R-1.38,1.90,.20),(-R-1.38,1.90,-.20),(-R+.1,2.10,-.26),'plain',heat(.22),n=(0,1,0),k=-1.);g.join(L)
    # crusted slag on the sill
    for i in range(6): g.join(rock(.10+.09*r.random(),seed+i,'plain',CRU*1.3),mv(-.5+i*.2,1.98,R+.42+.12*r.random()))
    return g
def slagpot(seed=0,hot=1):
    """slag bowl on a stand"""
    g=G();g.lathe([(0,.36),(.34,.36),(.62,.62),(.92,1.12),(1.06,1.62)],'rivet',SOO*1.2,18);g.lathe([(1.06,1.62),(1.14,1.62),(1.14,1.74),(.94,1.74),(.90,1.56)],'metal',GRF*1.3,18)
    for s in (-1,1): rcyl(g,(s*.92,1.32,0),(s*1.34,1.32,0),.10,'metal',STL,10)
    for a in (0.785,2.356,3.927,5.498): bar(g,(.62*math.cos(a),0,.62*math.sin(a)),(.74*math.cos(a),.95,.74*math.sin(a)),.11,.11,'metal',GRF*1.2)
    g.lathe([(.66,.0),(.78,.0),(.78,.10),(.66,.10)],'metal',GRF,18)
    if hot: crust(g,.93,1.56,seed,8,.45)
    else:
        g.lathe([(.93,1.50),(.5,1.62),(0,1.66)],'plain',CRU*1.4,14)
    return g
def mould(seed=0,hot=1,h=1.9):
    """ingot mould, iron box with ribs"""
    g=G();r=rnd(seed);t=hx('5a4a42')*(.9+.2*r.random());a=.42;g.box(-a,a,.12,h,-a,a,'rivet',t*1.4,.09,skip='t');g.box(-a-.10,a+.10,0,.14,-a-.10,a+.10,'metal',GRF*1.2,.02);g.box(-a-.05,a+.05,h-.16,h,-a-.05,a+.05,'rivet',t*1.2,.05,skip='t')
    for s in (-1,1):
        for z in (-.2,.2): g.box(*sorted((s*a,s*(a+.06))),.2,h-.2,z-.04,z+.04,'metal',t)
        g.box(*sorted((s*a,s*(a+.20))),h*.66,h*.66+.16,-.12,.12,'metal',t*1.2,.02)
    q=a-.13;g.quad((-a-.05,h,a+.05),(a+.05,h,a+.05),(a+.05,h,-a-.05),(-a-.05,h,-a-.05),'metal',t);g.box(-q,q,h-.02,h+.035,-q,q,'plain',heat((.30,.55,.75)[seed%3]) if hot else CRU*1.3,.03,k=-1. if hot else 0);return g
def castcar(n=3,seed=0,hot=1,L=None):
    """flat car on rails with moulds, along x"""
    g=G();L=L or n*1.32+.5;g.box(-L/2,L/2,.72,1.0,-1.15,1.15,'metal',GRF*1.4,.03);[g.box(-L/2,L/2,.60,.74,s*1.0-.08,s*1.0+.08,'metal',GRF) for s in (-1,1)]
    for x in (-L/2+.75,L/2-.75):
        for s in (-1,1): rcyl(g,(x,.42,s*.70),(x,.42,s*.82),.42,'metal',STL*.9,16);rcyl(g,(x,.42,s*.66),(x,.42,s*.71),.47,'metal',STL,16);g.box(x-.24,x+.24,.30,.66,s*.88-.06,s*.88+.06,'metal',GRF)
        rcyl(g,(x,.42,-.7),(x,.42,.7),.08,'metal',STL,8)
    for s in (-1,1): g.box(*sorted((s*L/2,s*(L/2+.34))),.62,.86,-.14,.14,'metal',GRF)
    for i in range(n): g.join(mould(seed+i,hot),mv(-L/2+.25+(i+.5)*(L-.5)/n,1.0,0,ry=(i%2)*.04))
    return g
def ingotst(seed=0,hot=0,n=3):
    """pile of ingots"""
    g=G();r=rnd(seed)
    for k in range(2):
        for i in range(n-k):
            h=.45+.35*r.random() if hot else 1.;x=(i-(n-k-1)/2)*.80+.04*r.random();L=G();L.box(-.32,.32,0,.56,-.95,.95,'rivet' if not hot else 'plain',RIV*(.7+.2*r.random()) if not hot else heat(h),.06,k=-1. if hot else 0);g.join(L,mv(x,.10+k*.62,.06*r.random(),ry=(r.random()-.5)*.07) if k==0 else mv(x,.10+k*.62,0,ry=.06))
        for z in (-.6,.6): g.box(-n*.42,n*.42,0 if k==0 else .60+.06,.10 if k==0 else .72,z-.07,z+.07,'metal',GRF)
    return g
def flaskst(seed=0,n=3,w=1.5,d=1.1):
    """moulding boxes on top of each other: iron frames with sand in them"""
    g=G();r=rnd(seed);y=0
    for i in range(n):
        h=.34+.10*r.random();a=(r.random()-.5)*.08;L=G();t=(hx('6b4a3a'),hx('5b5550'),hx('74604c'))[int(r.integers(3))];[L.box(*q,'rivet',t*1.5,.015) for q in ((-w/2,w/2,0,h,d/2-.06,d/2),(-w/2,w/2,0,h,-d/2,-d/2+.06),(-w/2,-w/2+.06,0,h,-d/2+.06,d/2-.06),(w/2-.06,w/2,0,h,-d/2+.06,d/2-.06))]
        for y0 in (0,h-.05): L.box(-w/2-.05,w/2+.05,y0,y0+.05,d/2-.02,d/2+.05,'metal',t*1.1);L.box(-w/2-.05,w/2+.05,y0,y0+.05,-d/2-.05,-d/2+.02,'metal',t*1.1)
        for x in (-w*.25,w*.25): L.box(x-.03,x+.03,.05,h-.05,d/2,d/2+.045,'metal',t);L.box(x-.03,x+.03,.05,h-.05,-d/2-.045,-d/2,'metal',t)
        for s in (-1,1): rcyl(L,(s*w/2,h/2,0),(s*(w/2+.16),h/2,0),.05,'metal',STL,8)
        L.quad((-w/2+.05,h-.04,d/2-.05),(w/2-.05,h-.04,d/2-.05),(w/2-.05,h-.04,-d/2+.05),(-w/2+.05,h-.04,-d/2+.05),'gravel',hx('9a8468')*.8)
        g.join(L,mv(.05*(r.random()-.5),y,.05*(r.random()-.5),ry=a));y+=h
    if n and seed%2==0: g.join(gearw(.36,.16,14,seed),mv(.1,y,0))
    return g
def gearw(R=.5,w=.18,n=18,seed=0,c=None,l='metal'):
    """cast gear lying, axis y"""
    g=G();c=hx('7a7570') if c is None else hx(c);a=[];d=6.283/n
    for i in range(n):
        for q,f in ((-.25,.90),(-.16,1.),(.16,1.),(.25,.90)): a.append((i*d+q*d,R*f))
    P=[(q*math.cos(b),q*math.sin(b)) for b,q in a];m=len(P)
    for j in range(m):
        (x0,z0),(x1,z1)=P[j],P[(j+1)%m];g.quad((x1,0,z1),(x0,0,z0),(x0,w,z0),(x1,w,z1),l,c)
    V=[(x,w,z) for x,z in P]+[(R*.72*math.cos(b),w,R*.72*math.sin(b)) for b,_ in a];F=[]
    for j in range(m): k=(j+1)%m;F+=[(j,m+j,m+k),(j,m+k,k)]
    g.add(V,np.tile((0,1.,0),(2*m,1)),[(p[0],p[2]) for p in V],F,l,c*1.08);g.lathe([(R*.72,w),(R*.72,w*.30)][::-1],l,c*.8,16) if 0 else g.lathe([(R*.72,w),(R*.70,w*.35),(R*.26,w*.35)],l,c*.72,18);g.lathe([(R*.26,w*.3),(R*.25,w*1.25),(R*.12,w*1.25),(R*.12,w*.4)],l,c,12);g.lathe([(R*.12,w*.42),(0,w*.42)],'plain',hx('1a1816'),8)
    for i in range(5): b=i*6.283/5;bar(g,(R*.2*math.cos(b),w*.5,R*.2*math.sin(b)),(R*.74*math.cos(b),w*.5,R*.74*math.sin(b)),R*.14,w*.6,l,c*.95,cap=False)
    return g
def elbow(R=.32,seed=0,c=None):
    """cast pipe knee with flanges"""
    g=G();c=hx('6f6a66') if c is None else hx(c);a=np.linspace(0,math.pi/2,7);P=[(R*2.2*(1-math.cos(q)),R*2.2*math.sin(q)+.10,0) for q in a];g.tube(P,R,'rivet',c*1.3,14,cap=False);g.lathe([(R*.8,0),(R*1.5,0),(R*1.5,.10),(R,.10)],'metal',c,16);K=G();K.lathe([(R,0),(R*1.5,0),(R*1.5,.10),(R*.82,.10)],'metal',c,16);K.lathe([(R*.82,.10),(R*.78,-.3)],'plain',hx('1c1a18'),14);g.join(K,mv(P[-1][0],P[-1][1],0,rz=-math.pi/2));[g.lathe([(.03,.10),(.03,.14),(0,.145)],'metal',STL,6,c=(R*1.26*math.cos(b),R*1.26*math.sin(b))) for b in np.arange(8)*.785];return g
def sandh(R=1.8,h=1.0,seed=0,l='gravel',t='b09468'):
    """heap of sand or ore"""
    g=G();r=rnd(seed+7);n=18;m=6;ph=r.random(6)*6.28;V=[(0,h,0)];U=[(0,0)];f=lambda a:1+.13*math.sin(2*a+ph[0])+.07*math.sin(5*a+ph[1]);T=[hx(t)]
    for j in range(1,m+1):
        s=j/m
        for i in range(n): a=i*6.283/n;q=R*s*f(a);y=h*(1-s)**1.15*(1+.10*math.sin(3*a+ph[2]+s*4));V.append((q*math.cos(a),max(y,0) if j<m else -.02,q*math.sin(a)));U.append((q*math.cos(a),q*math.sin(a)));T.append(hx(t)*(.80+.30*r.random()*(1-s)+.12))
    F=[(0,1+(i+1)%n,1+i) for i in range(n)]
    for j in range(m-1):
        for i in range(n): a,b=1+j*n+i,1+j*n+(i+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    V=np.array(V);N=vnorm(V,np.array(F));N=N if N[0][1]>0 else -N;g.add(V,N,U,F,l,np.array(T));return g
# --------------------------------------------------------------- rolling
def rolltab(L=6.,seed=0,hot=0,w=1.3,h=.78):
    """table of rollers along x, motors at -z"""
    g=G();c=hx('5d6f74');[g.box(-L/2,L/2,h-.34,h+.06,s*(w/2+.10)-.09,s*(w/2+.10)+.09,'metal',c,.02) for s in (-1,1)];n=max(2,round(L/.56))
    for i in range(n):
        x=-L/2+L*(i+.5)/n;rcyl(g,(x,h-.12,-w/2),(x,h-.12,w/2),.14,'metal',hx('8a8580'),12,cap=0)
        if i%2==0: g.box(x-.16,x+.16,h-.34,h-.02,-w/2-.62,-w/2-.18,'metal',GRE,.04);rcyl(g,(x,h-.18,-w/2-.92),(x,h-.18,-w/2-.60),.13,'metal',GRE*.9,10)
    for x in np.linspace(-L/2+.3,L/2-.3,max(2,round(L/2.4)+1)):
        for s in (-1,1): g.box(x-.10,x+.10,0,h-.33,s*(w/2+.10)-.10,s*(w/2+.10)+.10,'metal',c*.8,skip='tb');g.box(x-.2,x+.2,0,.04,s*(w/2+.10)-.2,s*(w/2+.10)+.2,'metal',c*.7,skip='b')
    if hot:
        n=8;X=np.linspace(-L/2,L/2,n+1)
        for i in range(n): q=.24+.20*abs(math.sin(i*1.9+seed)) if hot==1 else .62+.25*abs(math.sin(i*1.3+seed));g.box(X[i],X[i+1],h+.02,h+.20,-.42,.42,'plain',heat(q),0.,skip='b'+('l' if i else '')+('r' if i<n-1 else ''),k=-1.)
    return g
def rstand(seed=0,hot=1):
    """rolling stand; the bar runs along x through it at y=.8, drive at -z"""
    g=G();c=GRE*.95;H=3.7
    for z in (-1.05,1.05):
        for x in (-.62,.62): g.box(x-.22,x+.22,0,H,z-.24,z+.24,'metal',c,.05)
        g.box(-.84,.84,H-.62,H+.10,z-.27,z+.27,'metal',c*1.03,.06);g.box(-.95,.95,0,.36,z-.30,z+.30,'metal',c*.9,.04)
        for y,q in ((.50,.24),(1.10,.24),(1.72,.34),(-.0,.0)):
            if q: g.box(-.40,.40,y-.26,y+.26,z-.20,z+.20,'metal',STL*1.1,.03);rcyl(g,(0,y,z+math.copysign(.18,z)),(0,y,z+math.copysign(.30,z)),.17,'metal',STL,12)
        rcyl(g,(0,H-.7,z),(0,2.0,z),.13,'metal',hx('9a958c'),10,cap=0);g.box(-.34,.34,H+.08,H+.52,z-.30,z+.30,'metal',YEL*.92,.05);rcyl(g,(.34,H+.30,z),(.86,H+.30,z),.17,'metal',BLU,12)
    g.box(-.30,.30,H-.42,H-.10,-.82,.82,'metal',c*.9,.03)
    for y,q in ((.50,.27),(1.10,.27),(1.78,.42)): rcyl(g,(0,y,-.86),(0,y,.86),q,'metal',hx('a49c94'),18)
    for s in (-1,1): g.box(*sorted((s*.44,s*.80)),1.30,1.44,-.8,.8,'metal',STL*.9);pp(g,[(s*.62,1.72,-.8),(s*.62,1.72,.8)],.05,'metal',BLU,6);[pp(g,[(s*.62,1.72,z),(s*.42,1.42,z)],.022,'metal',BLU,4) for z in (-.5,0,.5)]
    if hot: g.box(-1.0,1.0,.80,.80+.10,-.46,.46,'plain',heat(.34),0,skip='lrb',k=-1.)
    # spindles, gear box, motor
    for y in (.50,1.10): rcyl(g,(0,y,-1.35),(0,.6+(y-.8)*.7,-2.55),.10,'metal',hx('8d8a84'),10);rcyl(g,(0,y,-1.34),(0,y,-1.66),.17,'metal',STL,10)
    g.box(-.62,.62,0,1.42,-3.85,-2.5,'metal',GRE*.8,.10);g.box(-.70,.70,0,.22,-3.95,-2.4,'metal',GRE*.7,.02);g.lathe([(.12,1.40),(.12,1.52),(0,1.54)],'metal',YEL,8,c=(0,-3.2));rcyl(g,(0,.72,-4.35),(0,.72,-3.8),.12,'metal',STL,10)
    g.join(motorb(.52,1.5),mv(0,.0,-5.2,ry=math.pi/2));dec(g,'d%d'%(1+seed%9),0,H-.52,.42,.60,1.05+.275);return g
def motorb(R=.42,L=1.2,c=None,seed=0):
    """big motor along x on feet"""
    g=G();c=BLU if c is None else hx(c);y=R+.16;K=G();K.lathe([(0,-L/2-.10),(R*.55,-L/2-.10),(R*.95,-L/2),(R*.95,L/2),(R*.55,L/2+.10),(0,L/2+.10)],'metal',c,18);g.join(K,mv(0,y,0,rz=-math.pi/2))
    for i in range(10): a=.2+i*6.283/10;L_=G();L_.box(-L*.36,L*.36,R*.93,R*1.04,-.014,.014,'metal',c*.88,skip='b');g.join(L_,mv(0,y,0,rx=a))
    for x in (-L*.3,L*.3): g.box(x-.11,x+.11,0,y-R*.5,-R*.95,R*.95,'metal',c*.75,.02)
    g.box(-.20,.20,y+R*.86,y+R*1.32,-.16,.16,'metal',c*.9,.03);rcyl(g,(L/2+.05,y,0),(L/2+.38,y,0),.08,'metal',STL*1.2,8);return g
def coilb(seed=0,hot=0,R=.92,w=1.25,c=None):
    """steel coil on two chocks, axis z"""
    g=G();r=rnd(seed);c=(hx('a4adb4'),hx('8f979d'),hx('b0a89e'),hx('7f6a5c'))[seed%4] if c is None else hx(c);y=R+.05;K=G();ri=.36;kk=-1. if hot else .55;t=heat(.72) if hot else c
    K.lathe([(R,-w/2),(R,w/2)],'metal' if not hot else 'plain',t,26,k=kk);prof=[(ri+(R-ri)*i/6,w/2+.018*((i*5+seed)%3),t*(.72 if i%2 else 1.)) for i in range(7)][::-1];K.lathe(prof,'metal' if not hot else 'plain',t,26,k=kk)
    K.lathe([(p[0],-p[1],p[2]) for p in prof[::-1]],'metal' if not hot else 'plain',t,26,k=kk);K.lathe([(ri,w/2),(ri,-w/2)],'metal',c*.4,18);g.join(K,mv(0,y,0,rx=math.pi/2))
    if not hot:
        for z in (-w*.28,w*.28): L=G();L.lathe([(R+.006,-.022),(R+.006,.022)],'plain',hx('d8dcdc') if seed%2 else hx('2c2e30'),26,k=.5);g.join(L,mv(0,y,z,rx=math.pi/2))
        g.quad((-.2,y+.05,w/2+.045),(.02,y+.05,w/2+.045),(.02,y+.22,w/2+.045),(-.2,y+.22,w/2+.045),'plain',hx('e8e4d8'),n=(0,0,1)) if 0 else None
    for s in (-1,1): L=G();prism(L,[(0,0),(.34,0),(.30,.10),(.02,.30)] if 0 else [(-.17,0),(.17,0),(.17,.06),(-.17,.30)],w/2+.05,'wood',WD*.8);g.join(L,mv(s*.52,0,0,ry=-s*math.pi/2))
    return g
def coil3(seed=0): g=G();g.join(coilb(seed),mv(-.95,0,0));g.join(coilb(seed+1),mv(.95,0,.05));K=coilb(seed+2);g.join(K,mv(0,1.62,.0));return g
def slabst(n=5,hot=0,seed=0,L=3.4,w=1.25):
    """stack of slabs on bars"""
    g=G();r=rnd(seed);y=.12;[g.box(x-.09,x+.09,0,.12,-w/2,w/2,'metal',GRF) for x in (-L*.32,L*.32)]
    for i in range(n):
        h=.20;a=(r.random()-.5)*.03;K=G();q=hot and i>=n-2;K.box(-L/2,L/2,0,h,-w/2,w/2,'plain' if q else 'rivet',heat(.62+.2*(n-1-i)) if q else RIV*(.62+.2*r.random()),.02,k=-1. if q else 0);g.join(K,mv(.06*(r.random()-.5),y,.05*(r.random()-.5),ry=a));y+=h
        if i<n-1: [g.box(x-.06,x+.06,y,y+.07,-w/2+.04,w/2-.04,'metal',GRF) for x in (-L*.3,L*.3)];y+=.07
    return g
def billst(seed=0,L=5.4,n=7,m=4,hot=0):
    """square bars in a stack, along x"""
    g=G();r=rnd(seed);s=.15;y=.10;w=n*(s+.012);[g.box(x-.08,x+.08,0,.10,-w/2-.1,w/2+.1,'wood',WD*.6) for x in (-L*.33,0,L*.33)]
    for k in range(m):
        for i in range(n):
            q=.05*(r.random()-.5)*2;z=-w/2+(i+.5)*(s+.012);h=hot and k==m-1 and i%3!=1;ed=k in(0,m-1) or i in(0,n-1);t=heat(.6+.3*r.random()) if h else RIV*(.60+.35*r.random());g.box(-L/2+q,L/2+q,y,y+s,z-s/2,z+s/2,'plain' if h else 'rivet',t,0,skip='b' if ed else 'btkf',k=-1. if h else 0)
        y+=s+.004
        if k==1: [g.box(x-.03,x+.03,y,y+.05,-w/2,w/2,'metal',GRF) for x in (-L*.33,L*.33)];y+=.05
    for x in (-L*.38,L*.38):
        for z in (-w/2-.09,w/2+.09): g.box(x-.05,x+.05,0,y+.2,z-.05,z+.05,'metal',YEL*.85,.01)
    return g
def beamst(seed=0,L=5.6,n=3,m=3):
    """rolled beams in a stack"""
    g=G();r=rnd(seed);h=.30;w=.24;y=.10;[g.box(x-.08,x+.08,0,.10,-n*w*.6,n*w*.6,'wood',WD*.6) for x in (-L*.33,L*.33)]
    for k in range(m):
        for i in range(n-(k==m-1)):
            z=(i-(n-1-(k==m-1))/2)*(w+.05);q=.08*(r.random()-.5);t=hx('8a6a58')*(.8+.3*r.random());ibeam(g,(-L/2+q,y+h/2,z),(L/2+q,y+h/2,z),h,w,t)
        y+=h
        if k<m-1: [g.box(x-.05,x+.05,y,y+.06,-n*w*.6,n*w*.6,'wood',WD*.7) for x in (-L*.33,L*.33)];y+=.06
    return g
def rebar(seed=0,L=5.2,n=3):
    """bundles of round bars in a cradle"""
    g=G();r=rnd(seed)
    for x in (-L*.32,L*.32): g.box(x-.06,x+.06,0,.14,-n*.28,n*.28,'metal',ORN*.8);[g.box(x-.05,x+.05,0,.9,s*n*.28-.05,s*n*.28+.05,'metal',ORN*.85,.01) for s in (-1,1)]
    for k in range(2):
        for i in range(n-k):
            z=(i-(n-k-1)/2)*.50;yy=.14+.23+k*.42;q=.1*(r.random()-.5);t=hx('8a5a42')*(.8+.35*r.random());g.tube([(-L/2+q,yy,z),(L/2+q,yy,z)],.235,'corr',t*1.2,9);[rcyl(g,(x+q,yy,z),(x+q+.05,yy,z),.243,'metal',DRK*1.2,9) for x in (-L*.4,-L*.12,L*.16,L*.42)]
            for e in (-1,1):
                for j in range(7): a=j*.9+r.random();d=.17 if j else 0;K=(q+e*(L/2+.012),yy+d*math.sin(a),z+d*math.cos(a));disc(g,*K,.055,(e,0,0),'metal',t*1.5,0,6,'x')
    return g
def shearm(seed=0):
    """flying shears / hot saw across the table"""
    g=G();c=ORN*.95;[g.box(-.5,.5,0,2.5,z-.22,z+.22,'metal',c,.06) for z in (-1.1,1.1)];g.box(-.55,.55,2.1,2.75,-1.35,1.35,'metal',c*1.05,.06);g.box(-.12,.12,1.15,2.15,-.75,.75,'metal',STL*1.2,.02);g.box(-.2,.2,.30,.62,-.8,.8,'metal',STL);g.join(motorb(.30,.8),mv(0,2.75,0));dec(g,'haz',0,2.2,2.0,.42,1.36) if 0 else dec(g,'haz',0,2.24,.9,.36,1.355);[pp(g,[(s*.3,2.7,.9),(s*.3,3.05,.7),(s*.3,3.05,.2)],.04,'metal',DRK,5) for s in (-1,1)];return g
# --------------------------------------------------------------- cranes, belts
def crane2(L=20.,tx=0.,seed=0,cab=1):
    """crane of a tall hall, two box girders along x; y=0 top of its rails"""
    g=G();c=YEL;w=1.55
    for z in (-w,w):
        g.box(-L/2+.3,L/2-.3,.10,1.15,z-.24,z+.24,'metal',c,.03);g.box(-L/2+.3,L/2-.3,1.15,1.19,z-.36,z+.36,'metal',c*.82);g.box(-L/2+.3,L/2-.3,1.19,1.27,z-.035,z+.035,'metal',STL)
        for x in np.arange(-L/2+1.5,L/2-1,2.2): g.box(x-.02,x+.02,.12,1.13,z-.262,z+.262,'metal',c*.88)
    for s in (-1,1):
        x=s*(L/2-.25);g.box(x-.24,x+.24,.06,.86,-2.6,2.6,'metal',c*.9,.04);[rcyl(g,(x-.10,.22,z),(x+.10,.22,z),.24,'metal',STL,14) for z in (-2.2,2.2)];g.box(x-.27,x+.27,.2,.62,-2.78,-2.58,'metal',DRK*1.3);g.box(x-.27,x+.27,.2,.62,2.58,2.78,'metal',DRK*1.3)
    # name plate, walkway
    dec(g,'num12',L*.22,.22,.86,.62,w+.247);dec(g,'num12',L*.22,.22,.86,.62,-w-.247,W,'z',-1);g.box(-L/2+.4,L/2-.4,1.12,1.16,w+.24,w+.95,'plate',W)
    K=railing(L-1.0,1.0,seed,YEL*.95,2.0,0);g.join(K,mv(0,1.16,w+.92))
    # trolley
    g.box(tx-1.1,tx+1.1,1.32,1.56,-w-.2,w+.2,'metal',STL*.95,.03);[rcyl(g,(tx+x,1.30,z-.06),(tx+x,1.30,z+.06),.15,'metal',DRK*1.6,12) for x in (-.8,.8) for z in (-w,w)];rcyl(g,(tx-.35,2.0,-1.0),(tx-.35,2.0,1.0),.42,'metal',hx('7a8288'),16);g.box(tx+.25,tx+.95,1.56,2.2,-.9,-.2,'metal',GRE,.05);g.join(motorb(.24,.7,ORN),mv(tx+.62,1.56,.55,ry=math.pi/2));[g.box(tx-.6,tx-.1,1.56,2.2,z-.05,z+.05,'metal',STL) for z in (-1.06,1.06)]
    if cab:
        x0=-L/2+1.0;g.box(x0,x0+1.9,-2.25,-.05,w-.2,w+1.35,'metal',c*.95,.05);y0,y1=-1.45,-.35
        g.box(x0-.012,x0+1.912,y0,y1,w-.10,w+1.25,'plain',GLS*.9,0,skip='tb',k=.9);g.box(x0+.10,x0+1.80,y0,y1,w-.212,w+1.362,'plain',GLS*.9,0,skip='tblr',k=.9);[g.box(x0+q-.03,x0+q+.03,y0,y1,w+1.33,w+1.375,'metal',c*.9) for q in (.65,1.25)]
    for x in (-L*.3,0,L*.3): g.lathe([(.05,.06),(.12,-.04),(.30,-.26)][::-1],'metal',GRF*1.5,12,c=(x,-w));g.lathe([(0,-.255),(.27,-.25)],'plain',hx('ffd9a0'),12,c=(x,-w),k=-1.)
    return g
def crail(L=8.,seed=0):
    """beam with a rail for the crane along z, on brackets of the wall at -x; y=0 top"""
    g=G();c=hx('6a767a');g.box(-.16,.16,-.14,-.09,-L/2,L/2,'metal',c);g.box(-.012,.012,-.62,-.12,-L/2,L/2,'metal',c*.9);g.box(-.14,.14,-.66,-.61,-L/2,L/2,'metal',c);g.box(-.035,.035,-.09,0,-L/2,L/2,'metal',STL*.9)
    for z in np.arange(-L/2+.6,L/2-.3,1.6): g.box(-.14,.14,-.62,-.12,z-.008,z+.008,'metal',c*.85)
    return g
def cbrk(d=.8,seed=0):
    """bracket that carries the crane beam: wall at x=-d"""
    g=G();c=hx('5f6b6f');g.box(-d,.22,-.10,0,-.2,.2,'metal',c);prism(g,[(0,0)],.1) if 0 else None;g.add([(-d,-.1,.02),(.2,-.1,.02),(-d,-1.0,.02)],np.tile((0,0,1.),(3,1)),[(0,0),(1,0),(0,1)],[(0,2,1)],'metal',c);g.add([(-d,-.1,-.02),(.2,-.1,-.02),(-d,-1.0,-.02)],np.tile((0,0,-1.),(3,1)),[(0,0),(1,0),(0,1)],[(0,1,2)],'metal',c);bar(g,(-d,-1.0,0),(.2,-.12,0),.24,.05,'metal',c);g.box(-d-.02,-d+.03,-1.1,.05,-.24,.24,'metal',c*.9);return g
def conv(L=8.,y0=.8,y1=.8,seed=0,load=1,w=.9,legs=1):
    """belt with coal along x from y0 to y1"""
    g=G();r=rnd(seed);f=lambda x:y0+(y1-y0)*(x+L/2)/L;c=hx('b98a34');th=math.atan2(y1-y0,L);n=max(2,round(L/1.15))
    for s in (-1,1): bar(g,(-L/2,f(-L/2)-.18,s*(w/2+.10)),(L/2,f(L/2)-.18,s*(w/2+.10)),.07,.20,'metal',c)
    for i in range(n+1):
        x=-L/2+L*i/n;y=f(x);rcyl(g,(x,y-.16,-w*.22),(x,y-.16,w*.22),.055,'metal',STL,8,cap=0)
        for s in (-1,1): rcyl(g,(x,y-.15,s*w*.24),(x,y+.02,s*(w/2+.04)),.055,'metal',STL,8);g.box(x-.03,x+.03,y-.30,y+.02,s*(w/2+.10)-.05,s*(w/2+.10)+.05,'metal',c*.8)
        rcyl(g,(x,y-.52,-w/2-.05),(x,y-.52,w/2+.05),.05,'metal',STL,8,cap=0) if i%2 else None
    Z=np.array([-w/2-.02,-w*.24,w*.24,w/2+.02]);dy=np.array([.10,-.09,-.09,.10]);P=np.array([[(x,f(x)+d,z) for z,d in zip(Z,dy)] for x in np.linspace(-L/2,L/2,3)]);g.sheet(P,'plain',hx('26262a'),two=True);P=np.array([[(x,f(x)-.46,z) for z in (-w/2,w/2)] for x in (-L/2,L/2)]);g.sheet(P,'plain',hx('222226'),two=True)
    for e in (-1,1): rcyl(g,(e*L/2,f(e*L/2)-.27,-w/2-.04),(e*L/2,f(e*L/2)-.27,w/2+.04),.22,'metal',GRF*1.3,14)
    if load:
        m=max(4,round(L/.6));X=np.linspace(-L/2+.1,L/2-.1,m+1);P=[]
        for x in X: h=.16+.10*r.random();P.append([(x,f(x)+.04,-w*.34),(x+.05*r.random(),f(x)-.0+h*.9,-w*.14),(x,f(x)+h+.04,w*.02),(x+.05*r.random(),f(x)+h*.8,w*.17),(x,f(x)+.04,w*.34)])
        g.sheet(np.array(P),'gravel',hx('4a4644'),flip=False) if 0 else g.sheet(np.array(P),'gravel',(hx('52504e'),hx('8a5a44'))[seed%2])
        for i in range(int(L*1.6)): x=-L/2+.2+(L-.4)*r.random();g.join(rock(.05+.05*r.random(),seed+i,'plain',(hx('2c2a2a'),hx('6a4030'))[seed%2]),mv(x,f(x)+.20,(r.random()-.5)*w*.4))
    if legs:
        for x in np.arange(-L/2+.6,L/2-.2,2.4):
            y=f(x)-.28
            for s in (-1,1): bar(g,(x,0,s*(w/2+.22)),(x,y,s*(w/2+.10)),.08,.08,'metal',c*.85)
            y>1.4 and bar(g,(x,.3,-(w/2+.18)),(x,y-.2,w/2+.10),.05,.05,'metal',c*.8)
    return g
def convg(L=12.,w=2.6,h=2.5,y0=0.,y1=0.,seed=0,c='9aa6a4',n=None):
    """closed bridge of a belt along x, floor from y0 to y1: tin walls with windows, truss outside"""
    g=G();c=hx(c);n=n or max(2,round(L/3.));f=lambda x:y0+(y1-y0)*(x+L/2)/L;X=np.linspace(-L/2,L/2,n+1)
    for i in range(n):
        a,b=X[i],X[i+1];fa,fb=f(a),f(b)
        for s in (-1,1):
            z=s*w/2;Q=lambda x0,x1,p,q,l,t,o=0.,**k:g.quad(*([(x0,f(x0)+p,z+s*o),(x1,f(x1)+p,z+s*o),(x1,f(x1)+q,z+s*o),(x0,f(x0)+q,z+s*o)] if s>0 else [(x1,f(x1)+p,z+s*o),(x0,f(x0)+p,z+s*o),(x0,f(x0)+q,z+s*o),(x1,f(x1)+q,z+s*o)]),l,t,n=(0,0,float(s)),**k)
            Q(a,b,0,1.15,'corr',c);Q(a,b,1.85,h,'corr',c*.97);m=(b-a)*.16;Q(a,a+m,1.15,1.85,'corr',c);Q(b-m,b,1.15,1.85,'corr',c);Q(a+m,b-m,1.15,1.85,'plain',GLS*.9 if (i*7+seed)%3 else hx('ffcf88'),-.02,k=.85 if (i*7+seed)%3 else -1.)
            bar(g,(a,fa+.02,z+s*.10),(b,fb+.02,z+s*.10),.14,.16,'metal',STL*.8,cap=False);bar(g,(a,fa+h-.04,z+s*.10),(b,fb+h-.04,z+s*.10),.14,.14,'metal',STL*.8,cap=False);bar(g,(a,fa,z+s*.09),(b,fb+h,z+s*.09) if i%2 else (a,fa+h,z+s*.09),.08,.08,'metal',STL*.8,cap=False) if 0 else bar(g,((a,fa,z+s*.09) if i%2 else (a,fa+h,z+s*.09)),((b,fb+h,z+s*.09) if i%2 else (b,fb,z+s*.09)),.08,.08,'metal',STL*.8,cap=False)
        g.quad((a,fa,w/2),(a,fa,-w/2),(b,fb,-w/2),(b,fb,w/2),'metal',STL*.6,n=(0,-1,0));P=[(-w/2-.18,h-.02),(0,h+.38),(w/2+.18,h-.02)]
        for q in range(2): (z0,h0),(z1,h1)=P[q],P[q+1];v=[(a,fa+h0,z0),(a,fa+h1,z1),(b,fb+h1,z1),(b,fb+h0,z0)] if 1 else 0;nn=np.array([0,abs(z1-z0),-(h1-h0)*np.sign(z1-z0)]);nn=nn/np.linalg.norm(nn);v=v if np.cross(np.subtract(v[1],v[0]),np.subtract(v[2],v[0]))@nn>0 else v[::-1];g.quad(*v,'corr',c*.8,n=nn)
    for e in (-1,1): x=e*L/2;g.quad(*([(x,f(x),w/2),(x,f(x),-w/2),(x,f(x)+h,-w/2),(x,f(x)+h,w/2)] if e>0 else [(x,f(x),-w/2),(x,f(x),w/2),(x,f(x)+h,w/2),(x,f(x)+h,-w/2)]),'corr',c*.9,n=(float(e),0,0));g.add([(x,f(x)+h,-w/2*e),(x,f(x)+h,w/2*e),(x,f(x)+h+.38,0)] if e<0 else [(x,f(x)+h,w/2),(x,f(x)+h,-w/2),(x,f(x)+h+.38,0)],np.tile((float(e),0,0),(3,1)),[(0,0),(2,0),(1,.4)],[(0,1,2)],'corr',c*.9)
    return g
def trest(h=6.,w=2.2,seed=0):
    """legs under a belt bridge, y=0 ground"""
    g=G();c=STL*.85
    for s in (-1,1): bar(g,(0,0,s*(w/2+.35)),(0,h,s*w/2),.24,.24,'metal',c);g.box(-.35,.35,0,.35,s*(w/2+.35)-.35,s*(w/2+.35)+.35,'conc',CON,.03)
    n=max(1,int(h/2.4))
    for i in range(n): y0,y1=.5+(h-.6)*i/n,.5+(h-.6)*(i+1)/n;q=lambda y:w/2+.35*(1-y/h);bar(g,(0,y0,-q(y0)),(0,y1,q(y1)),.10,.10,'metal',c);bar(g,(0,y0,q(y0)),(0,y1,-q(y1)),.10,.10,'metal',c);bar(g,(0,y1,-q(y1)),(0,y1,q(y1)),.12,.12,'metal',c)
    return g
