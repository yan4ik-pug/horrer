"""more things of the oasis: kiosk, star dome, gates, wall fountain, camel, pier, lamps, throne"""
from kito import *
from kitb import loft,rcyl
from kitw import ss,VN,fbm
OCH=hx('e0b27c')
# ---------------------------------------------------------------- gates of passages: horseshoe arch in a rectangular hole
def hsys(w,h,e=.13): R=w/2;return h-R-math.sin(math.acos(1-e))*R
def hspn(w,h,l,t,lob=0):
    """corners of the hole, flush with the wall"""
    g=G();hsface(g,w,h,0,l,t,1,ytop=h,lob=lob);return g
def hsfrm(w,h,rich=0,lob=0,seed=0):
    """ring and frame on one face"""
    g=G();b=.17 if w<2.6 else .26 if w<3.6 else .34;hsring(g,w,h,0,b,.045 if w<2.6 else .07,'plaster' if w<2.6 else 'ashlar',(CRM,RVO) if seed%2==0 else (CRM,TUR),n=max(9,int(w*4.4)|1),lob=lob)
    if rich:
        x=w/2+b+.10;H=h+b+.36;L=G();hsface(L,w+2*b,h+b,.02,'carv',CRM,1,e=.13*(w/2)/(w/2+b),ytop=h+b+.12,x0=-x+.0,x1=x-.0);g.join(L)
        for s in (-1,1): a,c=sorted((s*x,s*(x+.24)));g.box(a,c,0,H,0,.05,'zel',W,skip='kb');[g.box(s*q-.03,s*q+.03,0,H+.03,0,.075,'plain',MAR,skip='kb') for q in (x,x+.24)]
        g.box(-x,x,H-.24,H,0,.05,'zel',W,skip='k');[g.box(-x-.27,x+.27,q-.03,q+.03,0,.08,'plain',MAR,skip='k') for q in (H-.24,H)]
    return g
def hsjmb(w,h,th,l,t,lob=0,col=1):
    """inner side of the arch and its columns; along x, middle at z=0"""
    g=G();ys=hsys(w,h);R=w/2;hsintr(g,w,h,-th/2,th/2,l,t,lob=lob);f=R*.13
    if col:
        d=max(f+.02,.24)
        for s in (-1,1):
            a,b=sorted((s*R,s*(R-d-.06)));g.box(a,b,ys-.13,ys,-th/2-.03,th/2+.03,'ashlar',MAR,.012)
            for z in ((-th/2+.15,th/2-.15) if th>.6 else (0,)): g.join(colm(ys-.13,.095,0,None,1,.30),mv(s*(R-.165),0,z))
    else:
        for s in (-1,1): a,b=sorted((s*R,s*(R-f-.03)));g.box(a,b,ys-.09,ys,-th/2-.02,th/2+.02,'ashlar',MAR,.01)
    return g
# ---------------------------------------------------------------- kiosk, domes
def kiosk(seed=0,n=3,w=2.6,h=3.1,top=3.95):
    """open pavilion of arches with a green roof and a small dome; middle of the floor at y=0"""
    g=G();s=n*w
    for k in range(4):
        L=G()
        for i in range(n): L.join(arcm(w,h,top,.34,seed,lob=7,col=0),mv(-s/2+i*w,0,0))
        g.join(L,mv(math.sin(k*math.pi/2)*s/2,0,math.cos(k*math.pi/2)*s/2,ry=k*math.pi/2))
    ys=hsys(w-.44,h)
    for sx in (-1,1):
        for sz in (-1,1): g.box(sx*s/2-.172,sx*s/2+.172,ys-.02,top,sz*s/2-.172,sz*s/2+.172,'carv',WHP,skip='tb')
    a=s/2+.17;g.box(-a,a,top,top+.16,-a,a,'plain',MAR,skip='tb');g.quad((-a,top+.01,-a),(a,top+.01,-a),(a,top+.01,a),(-a,top+.01,a),'carv',WDD*2.1,n=(0,-1.,0));g.join(pyrroof(s+.3,s+.3,1.55,seed,.55),mv(0,top+.20,0));g.join(domeR(1.75,seed,'tile',.8,20),mv(0,top+1.15,0));return g
def starcell(g,f,u0,u1,v0,v1,hole,l,t,flip,m=16):
    """piece of a shell with a star cut out; f(u,v) -> place"""
    uc,vc=(u0+u1)/2,(v0+v1)/2;a=np.linspace(0,2*np.pi,m+1);du,dv=(u1-u0)/2,(v1-v0)/2;r=np.where(np.arange(m+1)%2==0,1.,.60)*hole;I=np.stack([uc+np.cos(a)*r*du,vc+np.sin(a)*r*dv],1);k=1/np.maximum(np.abs(np.cos(a)),np.abs(np.sin(a)));O=np.stack([uc+np.cos(a)*k*du,vc+np.sin(a)*k*dv],1)
    P=np.stack([f(I[:,0],I[:,1]),f(O[:,0],O[:,1])]);g.sheet(P,l,t,uv=np.stack([I*3.2,O*3.2]),flip=flip)
def stardome(R=4.,H=3.6,rows=3,n=12,seed=0,li='plaster',ti=None,lo='plain',to=None,hole=.52):
    """shell with star windows; foot at y=0, seen from inside and outside; real holes: the sun comes through"""
    g=G();ti=WHP if ti is None else np.asarray(ti);to=TUR if to is None else np.asarray(to);v=np.linspace(.10,.80,rows+1);sh=lambda k:(lambda u,q:np.stack([np.cos(q*math.pi/2)*np.cos(u)*R*k,np.sin(q*math.pi/2)*H*k,np.cos(q*math.pi/2)*np.sin(u)*R*k],-1))
    for k,l,t,fl in ((1.,li,ti,True),(1.045,lo,to,False)):
        f=sh(k)
        for j in range(rows):
            for i in range(n): o=.5*(j%2);starcell(g,f,2*math.pi*(i+o)/n,2*math.pi*(i+1+o)/n,v[j],v[j+1],hole*(1-.12*j),l,t,fl)
        for a,b,m in ((0.,.10,2),(.80,1.,4)): u=np.linspace(0,2*np.pi,n*2+1);q=np.linspace(a,b,m);U,Q=np.meshgrid(u,q);g.sheet(f(U,Q),l,t,flip=not fl)
    return g
def squinch(R=4.,S=4.2,seed=0,h=.5,l='plaster'):
    """square lid with a round hole and a low drum, seen from below: y=0 at the ceiling"""
    g=G();n=32;a=np.linspace(0,2*np.pi,n+1);c,s=np.cos(a),np.sin(a);k=S/np.maximum(np.abs(c),np.abs(s));P=np.stack([np.stack([c*R,np.zeros(n+1),s*R],1),np.stack([c*k,np.zeros(n+1),s*k],1)]);g.sheet(P,l,WHP,uv=np.stack([P[0][:,[0,2]],P[1][:,[0,2]]]),flip=False)
    if g.N[0][:,1].mean()>0: g=G();g.sheet(P,l,WHP,uv=np.stack([P[0][:,[0,2]],P[1][:,[0,2]]]),flip=True)
    Q=np.stack([np.stack([c*R,np.full(n+1,y),s*R],1) for y in (0,h)]);b=G();b.sheet(Q,'carv',CRM);inw=(b.N[0]*(Q.reshape(-1,3)*[-1,0,-1])).sum()>0
    if not inw: b=G();b.sheet(Q,'carv',CRM,flip=True)
    g.join(b);o=G();o.lathe([(R*1.05,-.0),(R*1.05,h+.02)],l,WHP,n);g.join(o);r=G();r.lathe([(R*.985,-.03),(R*1.02,-.05),(R*1.05,-.0)],'plain',GLD2,n);g.join(r);return g
# ---------------------------------------------------------------- water things
def wfount(seed=0,w=1.9,h=2.9):
    """fountain on a wall: arch of tiles, spout, marble basin"""
    g=G();g.box(-w/2-.22,w/2+.22,0,h,0,.07,'zel',W,skip='kb');hsface(g,w*.80,h-.42,.075,'zel',W,1,ytop=h,x0=-w/2,x1=w/2)
    g.quad((-w*.40,.5,.085),(w*.40,.5,.085),(w*.40,h-.42,.085),(-w*.40,h-.42,.085),'carv',CRM*1.02) if 0 else None;hsring(g,w*.74,h-.50,.07,.16,.05,'ashlar',(MAR,TUR*1.1),n=15)
    for s in (-1,1): g.box(s*(w/2+.17)-.06,s*(w/2+.17)+.06,0,h+.02,.0,.13,'plain',MAR,skip='kb');g.join(colm(hsys(w*.74,h-.5),.07,0,None,1,.24),mv(s*(w*.37-.0),0,.17))
    g.box(-w/2-.30,w/2+.30,h,h+.10,0,.20,'plain',MAR,.012,skip='k');g.join(eave(w+.6,.55,seed),mv(0,h+.10,0))
    # basin
    g.box(-w/2,w/2,0,.62,.07,.84,'zel',W,skip='kbt');[g.box(*q,'ashlar',MAR,.02) for q in ((-w/2-.05,w/2+.05,.58,.70,.70,.89),(-w/2-.05,-w/2+.14,.58,.70,.07,.70),(w/2-.14,w/2+.05,.58,.70,.07,.70))];g.quad((-w/2+.1,.62,.74),(w/2-.1,.62,.74),(w/2-.1,.62,.07),(-w/2+.1,.62,.07),'plain',hx('2f6468'),k=.95)
    g.lathe([(.0,-.02),(.10,-.02),(.12,.0),(.06,.03),(0,.03)],'metal',GLD2,10) if 0 else None;q=G();q.lathe([(.13,0),(.13,.03),(.05,.05),(.04,.16),(0,.17)],'metal',GLD2,10,k=.6);g.join(q,mv(0,1.32,.08,rx=math.pi/2));t=np.linspace(0,1,5);g.tube([(0,1.31-.68*v*v,.22+.20*v) for v in t],[.018,.017,.016,.016,.022],'plain',hx('dcebee'),4,k=.8);return g
def kurna(seed=0):
    """marble basin of the bath with two taps"""
    g=G();g.box(-.75,.75,0,1.55,-.05,.03,'zel',W,skip='kb');g.box(-.80,.80,1.55,1.63,-.05,.08,'plain',MAR,.01,skip='k');b=G();b.lathe([(.16,0),(.18,.06),(.12,.12),(.14,.30),(.34,.46),(.40,.58),(.41,.62),(.36,.62),(.30,.50),(0,.48)],'plain',MAR,14,k=.2);g.join(b,mv(0,0,.42));q=G();q.lathe([(.35,.585),(0,.59)],'plain',hx('3c7a7e'),14,k=.95);g.join(q,mv(0,0,.42))
    for s in (-1,1): g.tube([(s*.14,.92,.02),(s*.14,.95,.10),(s*.14,.93,.18),(s*.14,.88,.20)],.018,'metal',GLD2,5,k=.6);g.box(s*.14-.05,s*.14+.05,.99,1.01,.08,.12,'metal',GLD2)
    for s in (-1,1): g.box(s*.62-.02 if s>0 else -.98,s*.98 if s>0 else -.60,0,.42,.05,.45,'ashlar',MAR,.02,skip='k')
    g.lathe([(.10,.42),(.13,.50),(.12,.54),(.10,.50),(0,.47)],'metal',hx('b8752e'),10,c=(.80,.25),k=.5);return g
def slabh(w=5.,d=5.,h=.5,seed=0):
    """warm stone of the bath: plate of marble with tiled sides"""
    g=G();g.box(-w/2+.10,w/2-.10,0,h-.12,-d/2+.10,d/2-.10,'zel',W,skip='tb');g.box(-w/2,w/2,h-.13,h,-d/2,d/2,'ashlar',MAR*1.04,.03,skip='b');g.box(-w/2+.02,w/2-.02,0,.10,-d/2+.02,d/2-.02,'ashlar',MAR*.95,.01,skip='tb');return g
def pier(L=6.,w=2.6,seed=0,d=1.6):
    """planks on posts, along z from 0 to L; y=0 at the top"""
    g=G();r=rnd(seed);n=int(L/.22)
    for i in range(n): z=(i+.5)*L/n;g.plank(-w/2-.04*r.random(),w/2+.04*r.random(),-.06,.0,z-.10,z+.10,r,WD*(.72+.22*r.random()),'wood',0,skip='b')
    for x in (-w/2+.25,w/2-.25): g.box(x-.07,x+.07,-.22,-.06,0,L,'wood',WDD*1.2,skip='t')
    m=max(1,round(L/3.))
    for j in range(m+1):
        z=min(max(L*j/m,.12),L-.12)
        for s in (-1,1): g.lathe([(.10,-d),(.10,.55),(.085,.62),(0,.64)],'wood',WDD*(1.1+.2*r.random()),8,c=(s*(w/2-.02),z));s*0 or (j<m and g.tube([(s*(w/2-.02),.48,z),(s*(w/2-.02),.30,z+L/m/2),(s*(w/2-.02),.48,min(z+L/m,L-.12))],.022,'cloth',hx('c9b084'),4))
    return g
# ---------------------------------------------------------------- lamps, furniture
def lpost(seed=0,h=3.3):
    """iron post with a pierced lantern"""
    g=G();c=hx('2c3a3a');g.box(-.22,.22,0,.34,-.22,.22,'ashlar',MAR,.03,skip='b');g.lathe([(.13,.34),(.15,.40),(.09,.48),(.065,.62),(.075,.68),(.045,.74),(.040,h-.5),(.07,h-.46),(.04,h-.40),(.035,h-.2)],'metal',c,8,k=.4);q=np.linspace(0,1,7);P=[(math.sin(v*math.pi*.95)*.42*(1-.25*v)+.0,h-.24+.42*v+.12*math.sin(v*math.pi),0) for v in q];g.tube(P+[(P[-1][0]+.24,P[-1][1]-.06,0)],.022,'metal',c,5);e=(P[-1][0]+.24,P[-1][1]-.06,0);g.join(lampO(seed,.10,1.1),mv(*e));return g
def lpost2(seed=0,h=3.1):
    """post with a big lantern on its top"""
    g=G();c=hx('2c3a3a');g.box(-.24,.24,0,.40,-.24,.24,'zel',W,.02,skip='tb');g.box(-.27,.27,.38,.46,-.27,.27,'ashlar',MAR,.02,skip='b');g.lathe([(.12,.46),(.14,.52),(.07,.62),(.06,.8),(.05,h-.1),(.10,h-.06),(.16,h),(.05,h+.02)],'metal',c,8,k=.4);g.join(lampO(seed,0,1.35),mv(0,h+.80,0));g.lathe([(.03,h+.78),(.05,h+.84),(.02,h+.92),(0,h+1.02)],'metal',GLD2,6);return g
def chand(R=.9,seed=0,h=1.6,n=8):
    """brass ring with lamps on chains, origin at the hook"""
    g=G();c=GLD2*.85;a=np.linspace(0,2*np.pi,2*n+1);g.tube([(math.sin(q)*R,-h,math.cos(q)*R) for q in a],.035,'metal',c,5);g.tube([(math.sin(q)*R*.45,-h+.32,math.cos(q)*R*.45) for q in a],.025,'metal',c,4);g.lathe([(0,-.32),(.10,-.30),(.13,-.22),(.05,-.12),(.02,0)],'metal',c,8)
    for i in range(n):
        q=2*math.pi*i/n;s_,k=math.sin(q),math.cos(q);i%2==0 and g.tube([(s_*.06,-.24,k*.06),(s_*R*.45,-h+.32,k*R*.45),(s_*R,-h,k*R)],.008,'metal',c,3);L=G();L.lathe([(.05,0),(.085,.05),(.09,.14),(.06,.20)],'plain',hx(('ffc56a','ff9f5a','8fe0d8')[(i+seed)%3]),8,k=-1.);L.lathe([(0,-.07),(.05,-.04),(.055,.01)],'metal',c,8);g.join(L,mv(s_*R,-h+.03,k*R))
    g.join(lampO(seed+1,h-.25,1.5));return g
def throne(seed=0):
    """seat on two steps under a canopy, front at +z"""
    g=G();g.box(-1.9,1.9,0,.18,-1.0,1.5,'zel',W,skip='tb');g.box(-1.93,1.93,.14,.20,-1.0,1.53,'ashlar',MAR,.015,skip='b');g.box(-1.4,1.4,.20,.38,-1.0,.95,'ashlar',MAR,.02,skip='b');c=GLD2;red=hx('8a2230')
    for x in (-.62,.62): g.box(x-.07,x+.07,.38,1.12,-.55,.45,'wood',c*1.1,.02,skip='b');g.lathe([(0,1.10),(.09,1.13),(.11,1.20),(.07,1.27),(0,1.29)],'metal',c,10,c=(x,.42),k=.6)
    g.box(-.55,.55,.38,.80,-.55,.40,'carv',c*1.15,.01,skip='b');g.join(cush(0,1.08,.18,.92),mv(0,.80,-.06));Y=[(-.62,.8),(-.62,1.9),(-.40,2.25),(0,2.45),(.40,2.25),(.62,1.9),(.62,.8)]
    g.add([(x,y,-.55) for x,y in Y],np.tile((0,0,1.),(7,1)),Y,[(0,6,1),(1,6,5),(1,5,2),(2,5,4),(2,4,3)],'cloth',red);g.tube([(x,y,-.53) for x,y in Y],.05,'metal',c,6,k=.5);g.add([(x,y,-.60) for x,y in Y],np.tile((0,0,-1.),(7,1)),Y,[(0,1,6),(1,5,6),(1,2,5),(2,4,5),(2,3,4)],'wood',WDD)
    for x in (-1.35,1.35):
        for z in (-.85,.8): g.join(colm(2.9,.07,0,None,1,.26),mv(x,.38 if z<.9 else .2,z))
    g.join(pyrroof(3.,1.95,.85,seed,.22),mv(0,3.42,-.02));g.box(-1.5,1.5,3.22,3.40,-1.0,.95,'carv',CRM);
    for s in (-1,1): g.join(jarp(1 if s<0 else 5,1.),mv(s*1.62,.20,1.15))
    return g
def carpet(k='carp1',w=2.2,h=4.4): 
    g=G();q=1.4*w/2.2;a,b=w/2,h/2;P=[(-a,.014,b),(a,.014,b),(a,.014,-b),(-a,.014,-b)];g.quad(*P,'atl',W*.98,uv=atl(k),n=(0,1.,0));[g.quad(*[(-a,0,s*b),(a,0,s*b),(a,.014,s*b),(-a,.014,s*b)][::s],'cloth',hx('6a2f26'),n=(0,0,s)) for s in (1,-1)];return g
def chest(seed=0,w=1.15):
    g=G();c=WDD*(1.3 if seed%2 else 1.05);g.box(-w/2,w/2,.08,.62,-.30,.30,'wood',c,.012);g.box(-w/2+.07,w/2-.07,.14,.56,.30,.315,'carv',c*1.6,skip='k');q=np.linspace(0,np.pi,7);P=np.array([[(x,.62+.17*math.sin(v),.31*math.cos(v)) for v in q] for x in (-w/2-.01,w/2+.01)]);g.sheet(P,'wood',c*1.1,flip=False);g.N[-1][:]=g.N[-1]*(1 if (g.N[-1][:,1]).mean()>0 else -1)
    for s in (-1,1): Q=[(s*(w/2+.01),.62+.17*math.sin(v),.31*math.cos(v)) for v in q];g.add(Q,np.tile((float(s),0,0),(7,1)),[(p[2],p[1]) for p in Q],[(0,j,j+1) if s<0 else (0,j+1,j) for j in range(1,6)],'wood',c)
    for x in (-w*.3,w*.3): g.box(x-.03,x+.03,.10,.64,.31,.325,'metal',GLD2*.8,skip='k')
    g.box(-.06,.06,.50,.66,.315,.345,'metal',GLD2,.008,skip='k');return g
def rugroll(seed=0):
    g=G();r=rnd(seed)
    for i in range(5):
        x,y=((-.34,.13),(0,.13),(.34,.13),(-.17,.36),(.17,.36))[i];c=hx(('a83a2a','2f5a7a','c8963a','6a3a5a','4a7a5a')[(i+seed)%5]);L=G();L.lathe([(0,-.75),(.05,-.75),(.05,-.752),(.128,-.75),(.13,-.72),(.13,.72),(.128,.75),(0,.75)],'cloth',c,10);g.join(L,mv(x,y,0,rx=math.pi/2))
    return g
def oven(seed=0):
    """clay oven with a fire, front at +z"""
    g=G();t=hx('d9a878');g.box(-1.1,1.1,0,.85,-.95,.95,'brick',W,.02,skip='b');g.box(-1.16,1.16,.85,.95,-1.0,1.05,'ashlar',CRM,.02,skip='b');L=G();L.lathe([(1.02,0),(1.0,.35),(.80,.80),(.42,1.08),(.30,1.12)],'plaster',t,16);g.join(L,mv(0,.95,-.05));g.lathe([(.22,1.98),(.22,3.05),(.27,3.05),(.27,3.12),(.18,3.12),(.18,2.9)],'plaster',t*.95,10,c=(0,-.05));q=G();hsface(q,.80,.68,0,'brick',W,1,ytop=.80,x0=-.62,x1=.62,e=.02);q.box(-.62,-.40,0,.30,-.3,0,'brick',W,skip='k');q.box(.40,.62,0,.30,-.3,0,'brick',W,skip='k');q.quad((-.42,0,-.22),(.42,0,-.22),(.42,.7,-.22),(-.42,.7,-.22),'plain',hx('1a0f0a'));q.box(-.62,.62,.80,.86,-.4,.02,'brick',W);g.join(q,mv(0,.95,1.02))
    for i in range(3): g.lathe([(0,.97),(.07,.98),(.05,1.05),(0,1.14)],'plain',hx(('ff7a1e','ffb03a','ff5a14')[i]),6,c=((i-1)*.16,.84),k=-1.)
    for i in range(6): r=rnd(seed+i);g.tube([(-.8+.32*i,.10+.09*(i%2),1.0),(-.75+.32*i,.12+.09*(i%2),1.5)],.05,'wood',WDD*1.5,6,cap=True)
    return g
def bread(seed=0):
    """shelf with flat loaves"""
    g=G();r=rnd(seed);[g.box(x-.03,x+.03,0,1.7,-.22,.22,'wood',WDD*1.2,skip='b') for x in (-.8,.8)]
    for y in (.45,.95,1.45):
        g.box(-.83,.83,y-.03,y,-.24,.24,'wood',WDD*1.3)
        for i in range(6): g.lathe([(0,y),(.11,y),(.13,y+.03),(.09,y+.06),(0,y+.07)],'plain',hx('d9a050')*(.8+.35*r.random()),8,c=(-.66+.26*i,(r.random()-.5)*.14))
    return g
def camel(seed=0):
    """camel that lies on the ground, head to -z"""
    g=G();c=hx(('c49a62','b8895a','d2ae7c')[seed%3]);p=lambda z,a:(c*(.90+.16*math.sin(math.radians(a))*.6),0.);loft(g,[(1.18,.50,.02,.02,.02,2.),(1.12,.50,.20,.20,.22,2.),(.92,.52,.36,.34,.36,2.2),(.55,.55,.46,.48,.44,2.2),(.15,.58,.49,.60,.46,2.2),(-.30,.58,.46,.52,.46,2.2),(-.66,.58,.36,.40,.42,2.1),(-.92,.60,.25,.28,.32,2.),(-1.05,.62,.14,.16,.18,2.)],p,14,'plaster')
    loft(g,[(.62,1.02,.03,.03,.10,2.),(.50,1.05,.16,.14,.2,2.),(.24,1.08,.24,.36,.2,2.),(-.02,1.08,.22,.32,.2,2.),(-.26,1.04,.13,.12,.2,2.),(-.36,1.02,.03,.03,.10,2.)],p,12,'plaster')
    N=[(0,.66,-.90),(0,.62,-1.20),(0,.78,-1.46),(0,1.10,-1.58),(0,1.44,-1.62),(0,1.60,-1.70)];g.tube(N,[.21,.17,.135,.115,.10,.10],'plaster',c,10)
    loft(g,[(-2.10,1.50,.02,.02,.02,2.),(-2.07,1.50,.06,.05,.06,2.2),(-1.96,1.53,.075,.07,.08,2.2),(-1.84,1.58,.085,.085,.085,2.),(-1.72,1.62,.105,.10,.10,2.),(-1.60,1.62,.085,.08,.08,2.),(-1.56,1.62,.02,.02,.02,2.)],p,10,'plaster')
    for s in (-1,1):
        g.add([(s*.08,1.70,-1.62),(s*.13,1.68,-1.60),(s*.13,1.80,-1.58)],np.tile((0,.3,-.95),(3,1)),[(0,0),(.05,0),(.05,.1)],[(0,1,2) if s<0 else (0,2,1)],'plaster',c*.8);g.lathe([(0,-.012),(.016,0),(0,.012)],'plain',hx('1a1410'),6,c=(0,0)) if 0 else g.box(s*.088-.012,s*.088+.012,1.635,1.662,-1.80,-1.77,'plain',hx('17120e'))
        g.tube([(s*.40,.34,-.62),(s*.46,.20,-.98),(s*.42,.10,-1.10),(s*.40,.07,-.70),(s*.38,.07,-.44)],[.12,.10,.085,.07,.075],'plaster',c*.92,8,cap=True);g.tube([(s*.42,.40,.62),(s*.52,.22,.28),(s*.50,.10,.20),(s*.46,.08,.62),(s*.44,.08,.92)],[.15,.12,.09,.07,.08],'plaster',c*.92,8,cap=True)
    g.tube([(0,.62,1.14),(0,.40,1.27),(0,.18,1.24)],[.03,.022,.035],'plaster',c*.8,5)
    # blanket, saddle, bridle
    col=hx(('b8432e','2f6f8a','8a2f4a')[seed%3]);q=np.linspace(-1.05,1.05,11);P=np.array([[(math.sin(a)*(.515+.02*(abs(z-.12)<.3)),.585+math.cos(a)*(.60+.0*z),z) for a in q] for z in (-.46,-.42,.62,.66)]);T=np.array([[np.array([.93,.80,.45]) if i in(0,3) else col for a in q] for i in range(4)]);g.sheet(P,'cloth',T,two=True)
    for s in (-1,1): g.box(*sorted((s*.50,s*.70)),.28,.72,-.30,.50,'cloth',col*1.15,.06);g.tube([(s*.09,1.62,-1.70),(s*.085,1.52,-1.98)],.010,'cloth',col,3)
    g.tube([(0,1.64,-1.99),(-.08,1.56,-1.97),(0,1.45,-1.98),(.08,1.56,-1.97),(0,1.64,-1.99)],.010,'cloth',col,3);return g
def trough(seed=0): g=G();g.box(-.95,.95,.0,.52,-.32,.32,'ashlar',CRM,.03,skip='bt');[g.box(*q,'ashlar',CRM,.012,skip='b') for q in ((-.95,.95,.44,.54,.20,.33),(-.95,.95,.44,.54,-.33,-.20),(-.95,-.82,.44,.54,-.2,.2),(.82,.95,.44,.54,-.2,.2))];g.quad((-.83,.46,.21),(.83,.46,.21),(.83,.46,-.21),(-.83,.46,-.21),'plain',hx('3a6a6c'),k=.95);return g
def jugs(seed=0):
    """brass and copper pots"""
    g=G();r=rnd(seed);P=(((0,0),(.12,0),(.19,.10),(.20,.20),(.10,.32),(.055,.40),(.08,.46),(.05,.46)),((0,0),(.16,0),(.22,.12),(.20,.24),(.21,.26),(.17,.26)),((0,0),(.09,0),(.10,.02),(.05,.06),(.12,.18),(.11,.30),(.04,.38),(.05,.46),(.03,.46)))
    for i in range(4): g.lathe(P[(i+seed)%3],'metal',(hx('c98a3a'),hx('b8642e'),hx('d2c8b0'))[(i+seed)%3]*(.9+.2*r.random()),12,c=(-.50+.34*i,(r.random()-.5)*.16),k=.55)
    return g
def pergola(L=4.,w=2.8,h=2.9,seed=0,fl=1):
    """beams on posts with flowers on the top; along x"""
    g=G();c=WDD*1.35;n=max(1,round(L/2.6))
    for i in range(n+1):
        x=-L/2+.12+(L-.24)*i/n
        for z in (-w/2,w/2): g.box(x-.08,x+.08,.0,h,z-.08,z+.08,'wood',c,.015,skip='bt');g.box(x-.15,x+.15,0,.30,z-.15,z+.15,'ashlar',CRM,.02,skip='b')
        g.box(x-.07,x+.07,h+.14,h+.28,-w/2-.4,w/2+.4,'wood',c*1.05)
    for z in (-w/2,w/2): g.box(-L/2-.3,L/2+.3,h,h+.15,z-.07,z+.07,'wood',c)
    for i in range(int(L/.55)+1): x=-L/2+i*.55;g.box(x-.035,x+.035,h+.28,h+.36,-w/2-.3,w/2+.3,'wood',c*.9,skip='lr' if 0 else '')
    if fl:
        r=rnd(seed)
        for i in range(int(L*1.5)): x,z=(r.random()-.5)*L,(r.random()-.5)*w*1.05;g.join(bunch('boug' if (i+seed)%3 else 'crown',int(r.integers(5)),.50+.18*r.random(),9,W*1.05,.55,1.25,0),mv(x,h+.42,z,ry=r.random()*6))
        for i in range(int(L*.9)): x,z=(r.random()-.5)*L,(w/2+.12)*(1 if r.random()<.5 else -1);s=.7+.4*r.random();u=atl('boug' if (i+seed)%3 else 'ivy');P=[(x-s/2,h+.30-s,z),(x+s/2,h+.30-s,z),(x+s/2,h+.35,z*.98),(x-s/2,h+.35,z*.98)];g.quad(*P,'atl',W*(.9+.3*r.random()),uv=u,n=(0,.45,.89 if z>0 else -.89),k=2.)
    return g
def wrail(L=3.,h=1.0,seed=0):
    """wooden rail with a carved screen; along x"""
    g=G();c=WDD*1.35;n=max(1,round(L/1.5));b=L/n;g.box(-L/2,L/2,h-.07,h,-.05,.05,'wood',c,.01);g.box(-L/2,L/2,.06,.12,-.035,.035,'wood',c)
    for i in range(n+1): x=min(max(-L/2+b*i,-L/2+.05),L/2-.05);g.box(x-.05,x+.05,0,h+.06,-.05,.05,'wood',c*1.05,.01,skip='b')
    for i in range(n): x0,x1=-L/2+b*i+.05,-L/2+b*(i+1)-.05;[g.quad(*[(x0,.12,s*.012),(x1,.12,s*.012),(x1,h-.07,s*.012),(x0,h-.07,s*.012)][::s],'atl',W*1.05,uv=atl('mash',0,.1,.8,.5)[::s] if s>0 else np.array(atl('mash',0,.1,.8,.5))[::-1],n=(0,0,s),k=2.) for s in (1,-1)]
    return g
def ststone(L=7.4,H=4.4,h=.95):
    """side rail of stairs that fall to +z: posts and a sloping bar with plates; y=0 at the foot"""
    g=G();n=5;s=H/L
    for i in range(n+1): z=-L/2+L*i/n;y=H-(z+L/2)*s;g.box(-.07,.07,y-.1,y+h+.06,z-.07,z+.07,'ashlar',MAR,.012,skip='b')
    for a,b,t in ((h-.10,h,MAR),(.02,.12,MAR*.96)):
        P=[(H+a,-L/2),(0+a,L/2),(0+b,L/2),(H+b,-L/2)]
        for x,sg in ((-.06,-1),(.06,1)): Q=[(x,y,z) for y,z in P];g.quad(*(Q if sg<0 else Q[::-1]),'plain',t,n=(sg,0,0))
        g.quad((-.06,H+b,-L/2),(-.06,b,L/2),(.06,b,L/2),(.06,H+b,-L/2),'plain',t*1.03,n=(0,.86,.5))
    P=[(H+.12,-L/2),(.12,L/2),(h-.10,L/2),(H+h-.10,-L/2)];[g.quad(*(Q if sg<0 else Q[::-1]),'carv',CRM,n=(sg,0,0)) for sg,Q in ((-1,[(-.02,y,z) for y,z in P]),(1,[(.02,y,z) for y,z in P]))];return g
def hammock(seed=0): g=G();return g
def sign3(k,w=2.4,h=.8,seed=0):
    """painted board with a frame, hangs on a wall"""
    g=G();g.box(-w/2,w/2,0,h,.0,.05,'wood',WDD*1.2,.012,skip='k');dec(g,k,0,.05,w-.12,h-.10,.056);return g
