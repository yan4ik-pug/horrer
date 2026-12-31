# Машини, скутер і катер: власні форми без реальних марок
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0]);from bl import *
DK=C(0x17191c);BL=C(0x26292d);CR=C(0xc6ccd0);W=C(0xf2f3f0)
def sm(p):p=np.array(p,float);f=PchipInterpolator(p[:,0],p[:,1]);a,b=p[0,0],p[-1,0];return lambda z:float(f(min(max(z,a),b)))
def body(L,hw,yb,belt,yt,wt,wind,rear,sides,pill,r,wb,crown=.05):
    hw,yb,belt,yt,wt=map(sm,(hw,yb,belt,yt,wt));e=L/2
    Z=sorted(set(np.round(np.concatenate([np.linspace(-e,e,58),[-e+.02,-e+.06,-e+.12,e-.02,e-.06,e-.12],*[list(w) for w in[wind,rear] if w],*sides,*pill]),4)));Z=[z for i,z in enumerate(Z) if i==0 or z-Z[i-1]>.012 or any(abs(z-q)<1e-6 for w in[wind,rear,*sides,*pill] if w for q in w)]
    S=[]
    for z in Z:
        H,b,B,T,Wt=hw(z),yb(z),belt(z),max(yt(z),belt(z)+.02),min(wt(z),hw(z)*.9);cr=min(crown,(T-B)*.7);s=[(0,b),(H*.7,b),(H*.93,b+.02),(H*.985,b+.09),(H,b+(B-b)*.42),(H,b+(B-b)*.62),(H*.975,b+(B-b)*.86),(H*.945,B)]
        a=(H*.915,B+.012);c=(Wt,T-cr)
        for t,o in((0,0),(.33,.012),(.66,.012),(.93,0)):s.append((a[0]+(c[0]-a[0])*t+o,a[1]+(c[1]-a[1])*t))
        s+=[(Wt*.95,T-cr*.42),(Wt*.62,T-cr*.1),(0,T)];S.append(s)
    n=len(S[0]);v=[];m=Mdl();ring=2*n-2
    for z,s in zip(Z,S):v+=[(x,y,z) for x,y in s]+[(-x,y,z) for x,y in s[-2:0:-1]]
    m.v=v
    for i in range(len(Z)-1):
        zc=(Z[i]+Z[i+1])/2;gh=yt(zc)-belt(zc)
        for k in range(ring):
            q=(k+1)%ring;h=k if k<n-1 else ring-1-k;c=A # h: номер смуги
            if 8<=h<=10 and gh>.13 and any(a<zc<b for a,b in sides):c=GLASS if not any(a<zc<b for a,b in pill) else DK
            if h>=12 and any(w and w[0]<zc<w[1] for w in(wind,rear)):c=GLASS
            if h<=1:c=DK
            m.raw([],[],c);m.f.append((i*ring+k,i*ring+q,(i+1)*ring+q,(i+1)*ring+k));m.m.append(m.pid(c))
    for i,o in((0,1),(len(Z)-1,0)):
        t=tuple(i*ring+k for k in range(ring));m.f.append(t if o else t[::-1]);m.m.append(m.pid(A))
    for c in(DK,GLASS):m.pid(c)
    if r:
        cut=Mdl();cut.pal=list(m.pal)
        for s in(-1,1):
            for z in(wb,-wb):cut.cyl(s*(hw(z)-.27) if s>0 else -(hw(z)+.3),r*1.02,z,r*1.17,.57,DK,28,Matrix.Rotation(-PI/2,4,'Z'))
        o=m.obj(mats=m.pal);k=cut.obj(mats=m.pal);b=o.modifiers.new('b','BOOLEAN');b.operation='DIFFERENCE';b.solver='EXACT';b.object=k;m=modded(o,m.pal);bpy.data.objects.remove(k)
    m.bv=BVHTree.FromPolygons(m.v,m.f);m.hw=hw;m.belt=belt;m.yt=yt;return m
def decal(m,ax,q,c,nx=8,ny=3,off=.006,both=True,thick=0): # q: 4 кути на проєкції
    V=[];F=[];ok=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,w=i/nx,j/ny;a=[(1-w)*((1-u)*q[0][k]+u*q[1][k])+w*((1-u)*q[3][k]+u*q[2][k]) for k in(0,1)]
            o,d={'f':((a[0],a[1],6),(0,0,-1)),'b':((a[0],a[1],-6),(0,0,1)),'s':((6,a[1],a[0]),(-1,0,0)),'t':((a[0],6,a[1]),(0,-1,0))}[ax];h=m.bv.ray_cast(Vector(o),Vector(d));ok.append(h[0] is not None)
            if h[0] is not None:
                nn=h[1] if h[1].dot(Vector(d))<0 else -h[1];p=h[0]-Vector(d)*off*.6+nn*off
            else:p=Vector(o)
            V.append(p[:])
    for j in range(ny):
        for i in range(nx):
            t=[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i]
            if all(ok[k] for k in t):F.append(tuple(t))
    d={'f':(0,0,1),'b':(0,0,-1),'s':(1,0,0),'t':(0,1,0)}[ax]
    G=[]
    for f in F:
        a,b,e=(Vector(V[f[k]]) for k in(0,1,2));G.append(f if (b-a).cross(e-a).dot(Vector(d))>0 else f[::-1])
    m.raw(V,G,c)
    if both:m.raw([(-x,y,z) for x,y,z in V],[f[::-1] for f in G],c)
def rect(x0,y0,x1,y1,sk=0):return[(x0,y0),(x1,y0),(x1+sk,y1),(x0+sk,y1)]
def side(m,z,y):h=m.bv.ray_cast(Vector((6,y,z)),Vector((-1,0,0)));return h[0].x if h[0] is not None else m.hw(z)
def common(m,L,doors,hy,ty,wm,fr,plate=True,mirror=None,sill=True):
    for a,b,y0 in doors: # шви й ручки
        for z in(a,b):decal(m,'s',rect(z-.005,y0,z+.005,m.belt(z)-.01),DK,1,9,.002)
        decal(m,'s',rect(a,y0-.005,b,y0+.005),DK,9,1,.002);z=a+.16;y=m.belt(z)-.13;x=side(m,z,y)
        for s in(-1,1):m.box(s*(x+.014),y,z,.026,.028,.17,CR if fr else A,.009)
    if mirror:
        z,y=mirror;x=side(m,z,y-.06)
        for s in(-1,1):m.box(s*(x+.05),y-.02,z,.14,.03,.04,DK,.008);m.pillow(s*(x+.15),y-.03,z+.02,.19,.14,.11,A);m.box(s*(x+.15),y-.01,z-.042,.15,.1,.008,C(0x8fa9b5),0)
    if plate:e=L/2;m.box(0,ty,-e-.012,.5,.14,.02,W,.004);m.box(0,ty+.045,-e-.024,.36,.05,.004,C(0x2c6f7a),0)
def wheel():
    m=Mdl();R=Matrix.Rotation(PI/2,4,'Z');T=[(.62,-.3),(.86,-.31),(.95,-.27),(1,-.2),(1,-.07),(.975,-.06),(.975,-.04),(1,-.03),(1,.03),(.975,.04),(.975,.06),(1,.07),(1,.2),(.95,.27),(.86,.31),(.62,.3)]
    v=[];f=[];n=26
    for r,x in T:
        for i in range(n):a=2*PI*i/n;v.append((x,math.sin(a)*r,math.cos(a)*r))
    k=len(T)
    for j in range(k):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,((j+1)%k)*n+(i+1)%n,((j+1)%k)*n+i))
    bm=bmesh.new();q=[bm.verts.new(p) for p in v];[bm.faces.new([q[i] for i in a]) for a in f];m.bm(bm,C(0x1a1b1d))
    m.cyl(.17,0,0,.63,.34,C(0x2a2d31),20,R);RM=C(0xd3d8dc)
    for s in(-1,1):
        m.tube([(s*.275,math.sin(a)*.64,math.cos(a)*.64,.035,.03) for a in np.linspace(0,2*PI,25)],RM,5,False)
        for i in range(5):
            a=i*2*PI/5
            for d in(-.13,.13):m.tube([(s*.23,math.sin(a+d*.4)*.12,math.cos(a+d*.4)*.12,.05,.035),(s*.255,math.sin(a+d)*.62,math.cos(a+d)*.62,.045,.03)],RM,5)
        m.cyl(s*.27 if s>0 else -.2,0,0,.15,.07,RM,12,R)
    export('wheel',m,ground=False,ao=.8)
def fin(n,m):export(n,m,ang=32,ao=.7);
LF,LR,LA=LIT(0xfff6e0),LIT(0xf0201c),LIT(0xff9a2a)
def sedan(kind):
    L=4.5;m=body(L,[(-2.25,.74),(-2.1,.86),(-1.6,.915),(0,.925),(1.5,.905),(2.0,.86),(2.25,.68)],[(-2.25,.44),(-2.1,.3),(-1.7,.23),(1.7,.2),(2.1,.24),(2.25,.36)],[(-2.25,.84),(-2,.93),(-.9,.95),(.9,.90),(1.6,.80),(2.05,.69),(2.25,.55)],[(-2.25,.87),(-2.08,.99),(-1.6,1.03),(-1.42,1.07),(-.72,1.39),(-.25,1.455),(.2,1.43),(1.02,1.01),(1.2,.965),(1.9,.81),(2.12,.72),(2.25,.57)],[(-2.25,.6),(-1.55,.72),(-.72,.57),(.2,.6),(1.02,.73),(1.9,.68),(2.25,.5)],(.3,1.0),(-1.45,-.78),[(-1.25,.93)],[(-.2,-.11),(-.98,-.93)],.33,1.395)
    common(m,L,[(-.16,.98,.34),(-1.02,-.16,.34)],0,.6,0,1,mirror=(.72,1.0))
    decal(m,'f',[(.42,.6),(.80,.60),(.83,.70),(.46,.665)],LF,10,3);decal(m,'f',[(.40,.585),(.84,.585),(.84,.6),(.40,.6)],DK,10,1);decal(m,'f',rect(-.36,.50,.36,.655),DK,12,3,both=False);[decal(m,'f',rect(-.35,y,.35,y+.012),CR,12,1,.016,False) for y in(.535,.575,.615)];decal(m,'f',rect(-.6,.36,.6,.44),DK,14,2,both=False);decal(m,'f',rect(.62,.37,.76,.43),LF,3,2)
    decal(m,'b',[(.36,.74),(.82,.74),(.80,.86),(.40,.84)],LR,9,3);decal(m,'b',rect(.36,.715,.8,.735),LA,8,1);decal(m,'b',rect(-.68,.32,.68,.44),DK,12,2,both=False);[m.cyl(s*.5,.29,-2.3,.035,.12,CR,8,Matrix.Rotation(PI/2,4,'X')) for s in(-1,1)]
    decal(m,'t',rect(-.72,1.18,.72,1.19),DK,14,1,.002,False);decal(m,'s',rect(-1.0,.24,1.0,.3),DK,14,1,.004);decal(m,'t',rect(-.68,-1.62,.68,-1.61),DK,12,1,.002,False)
    if kind=='taxi':
        m.box(0,1.44,-.25,.7,.05,.26,DK,.01);m.box(0,1.485,-.25,.62,.19,.17,LIT(0xf7ffb0),.03)
        for i in range(12):
            for j in range(2):
                if (i+j)%2:decal(m,'s',rect(-1+i*.16,.66+j*.07,-.84+i*.16,.73+j*.07),DK,1,1,.005)
    if kind=='police':
        m.box(0,1.44,-.25,1.12,.05,.27,DK,.012);m.box(-.33,1.485,-.25,.5,.11,.24,LIT(0xff2030),.03);m.box(.33,1.485,-.25,.5,.11,.24,LIT(0x2a5cff),.03);decal(m,'s',[(-1.9,.6),(1.75,.6),(1.55,.76),(-1.9,.70)],C(0x1f5f78),20,2,.004);decal(m,'s',[(-1.9,.56),(1.78,.56),(1.76,.58),(-1.9,.58)],C(0xf0b23a),20,1,.004)
        for x in(-.36,.36):m.box(x,.3,2.33,.06,.46,.06,DK,.015)
        for y in(.36,.52,.68):m.tube([(-.62,y,2.24,.02),(-.45,y,2.35,.022),(.45,y,2.35,.022),(.62,y,2.24,.02)],DK,6)
        m.tube([(-.8,.98,-1.95,.006),(-.8,1.75,-2.05,.004)],DK,4)
    fin(kind,m)
def sport():
    L=4.4;m=body(L,[(-2.2,.80),(-2.05,.91),(-1.4,.955),(-.3,.90),(.7,.905),(1.4,.94),(1.9,.88),(2.2,.62)],[(-2.2,.42),(-2,.26),(-1.6,.17),(1.7,.15),(2.05,.18),(2.2,.28)],[(-2.2,.76),(-1.9,.87),(-1.35,.90),(-.4,.80),(.8,.76),(1.4,.75),(1.95,.58),(2.2,.42)],[(-2.2,.80),(-2.0,.93),(-1.6,.96),(-.85,1.10),(-.35,1.195),(.1,1.17),(.95,.84),(1.15,.80),(1.8,.66),(2.05,.55),(2.2,.44)],[(-2.2,.66),(-1.5,.62),(-.6,.53),(.1,.55),(.95,.70),(1.8,.66),(2.2,.46)],(.18,.93),(-1.4,-.62),[(-.95,.86)],[(-.52,-.44)],.34,1.364,.045)
    common(m,L,[(-.55,.92,.3)],0,.52,0,0,mirror=(.62,.86))
    decal(m,'f',[(.46,.52),(.80,.57),(.83,.62),(.50,.565)],LF,10,2);decal(m,'f',[(-.5,.24),(.5,.24),(.42,.40),(-.42,.40)],DK,14,3,both=False);decal(m,'f',[(.56,.25),(.78,.27),(.76,.40),(.60,.39)],DK,4,3)
    decal(m,'b',[(.16,.75),(.86,.75),(.84,.795),(.16,.795)],LR,14,1);decal(m,'b',rect(-.78,.28,.78,.44),DK,14,2,both=False);[m.cyl(s*x,.33,-2.27,.042,.14,CR,10,Matrix.Rotation(PI/2,4,'X')) for s in(-1,1) for x in(.2,.32)]
    decal(m,'s',[(-1.0,.42),(-.68,.46),(-.62,.66),(-.98,.68)],DK,5,3);decal(m,'t',[(.2,1.35),(.42,1.35),(.46,1.62),(.26,1.62)],DK,4,3)
    [m.box(s*.62,.92,-1.93,.05,.2,.16,DK,.01) for s in(-1,1)];m.box(0,1.10,-1.98,1.72,.035,.34,A,.012,rx=.1);[m.box(s*.86,1.04,-1.98,.03,.15,.36,A,.008) for s in(-1,1)];decal(m,'t',rect(.10,1.2,.26,2.1),C(0xf7f3e8),2,10,.003);decal(m,'t',rect(.10,-.55,.26,.12),C(0xf7f3e8),2,8,.003);fin('sport',m)
def van():
    L=5.2;m=body(L,[(-2.6,.92),(-2.5,.99),(-1,1.02),(1.4,1.01),(2.1,.96),(2.45,.88),(2.6,.72)],[(-2.6,.44),(-2.45,.32),(-2,.27),(2,.25),(2.45,.3),(2.6,.42)],[(-2.6,1.14),(1.2,1.14),(1.7,1.08),(2.2,.97),(2.6,.78)],[(-2.6,2.06),(-2.45,2.17),(-1,2.22),(.75,2.19),(1.05,2.12),(1.85,1.22),(2.05,1.13),(2.45,.99),(2.6,.8)],[(-2.6,.80),(-2.4,.86),(.9,.84),(1.85,.84),(2.4,.74),(2.6,.6)],(1.1,1.82),None,[(.35,1.75)],[],.37,1.61,.07)
    common(m,L,[(.38,1.5,.4)],0,.62,0,1,mirror=(1.38,1.3));decal(m,'s',rect(-1.2,.4,-1.19,2.02),DK,1,10,.002);decal(m,'s',rect(-1.2,1.16,.36,1.175),DK,10,1,.004)
    decal(m,'b',rect(.12,1.3,.72,1.85),GLASS,5,5);decal(m,'b',rect(-.005,.45,.005,2.05),DK,1,10,.003,False);decal(m,'b',rect(.84,.72,.95,1.12),LR,2,4);decal(m,'f',[(.5,.78),(.84,.78),(.84,.93),(.56,.90)],LF,8,3);decal(m,'f',rect(-.46,.6,.46,.86),DK,12,3,both=False);[decal(m,'f',rect(-.44,y,.44,y+.014),CR,12,1,.014,False) for y in(.66,.72,.78)];decal(m,'f',rect(-.8,.4,.8,.54),BL,14,2,both=False);decal(m,'b',rect(-.86,.4,.86,.56),BL,12,2,both=False);decal(m,'s',rect(-1.2,.42,1.2,.52),BL,14,1,.008)
    [m.box(s*.6,2.2,-.7,.04,.09,3.0,CR,.01) for s in(-1,1)];[m.box(0,2.27,z,1.3,.03,.05,CR,.006) for z in(-2,-1,0,.6)];fin('van',m)
def pickup():
    L=5.3;m=body(L,[(-2.65,.93),(-2.55,.985),(0,1.0),(1.8,.99),(2.4,.93),(2.65,.8)],[(-2.65,.55),(-2.5,.42),(2.3,.38),(2.65,.5)],[(-2.65,1.1),(1.0,1.1),(1.8,1.05),(2.4,.98),(2.65,.84)],[(-2.65,1.14),(-.72,1.14),(-.6,1.2),(-.42,1.76),(-.1,1.82),(.45,1.8),(1.25,1.18),(1.45,1.14),(2.3,1.05),(2.52,.98),(2.65,.86)],[(-2.65,.86),(-.7,.86),(-.42,.68),(.45,.68),(1.25,.80),(2.3,.78),(2.65,.66)],(.55,1.22),(-.6,-.45),[(-.5,1.12)],[(.2,.29)],.41,1.643,.05)
    o=m.obj(mats=m.pal);c=Mdl();c.pal=list(m.pal);c.box(0,.72,-1.67,1.6,1.0,1.76,DK,0);k=c.obj(mats=m.pal);b=o.modifiers.new('b','BOOLEAN');b.operation='DIFFERENCE';b.solver='EXACT';b.object=k;q=modded(o,m.pal);bpy.data.objects.remove(k);q.bv=m.bv;q.hw=m.hw;q.belt=m.belt;q.yt=m.yt;m=q
    common(m,L,[(.24,1.18,.5),(-.55,.24,.5)],0,.68,0,1,mirror=(.92,1.22))
    decal(m,'f',[(.54,.80),(.88,.80),(.88,.95),(.58,.95)],LF,7,3);decal(m,'f',rect(-.52,.68,.52,.94),DK,12,3,both=False);decal(m,'f',rect(-.5,.80,.5,.825),CR,12,1,.016,False);m.box(0,.44,2.66,1.86,.2,.14,CR,.04,seg=2);m.box(0,.5,-2.7,1.86,.16,.14,CR,.03,seg=2);decal(m,'b',rect(.8,.78,.93,1.06),LR,2,4);decal(m,'b',rect(-.78,1.0,.78,1.012),DK,10,1,.003,False)
    for s in(-1,1):
        for z in(1.643,-1.643):x=side(m,z,.95);m.tube([(s*(x+.015),.42+math.sin(a)*.5,z+math.cos(a)*.5,.045,.03) for a in np.linspace(.12,PI-.12,13)],BL,6)
        m.tube([(s*(1.0),.42,-1.0,.035),(s*1.0,.42,1.0,.035)],BL,6)
    m.box(-.3,.73,-1.4,.7,.42,.6,C(0xa87848),.01);m.box(.4,.73,-1.9,.5,.3,.5,C(0x3b7f8c),.02);m.tube([(-.7,1.16,-.78,.03),(-.68,1.72,-.72,.03),(.68,1.72,-.72,.03),(.7,1.16,-.78,.03)],BL,7);[m.box(x,1.74,-.72,.18,.12,.08,LF,.02) for x in(-.3,.3)];fin('pickup',m)
def scooter():
    m=Mdl()
    m.tube([(0,.42,-.86,.05,.03),(0,.52,-.8,.14,.1),(0,.55,-.6,.17,.15),(0,.52,-.35,.165,.17),(0,.42,-.14,.13,.13),(0,.3,-.04,.1,.05)],A,14);m.tube([(0,.27,-.3,.15,.05),(0,.27,.1,.17,.04),(0,.28,.36,.16,.05)],A,12)
    m.tube([(0,.28,.36,.17,.05),(0,.42,.45,.2,.045),(0,.62,.47,.2,.05),(0,.8,.44,.15,.06),(0,.92,.42,.09,.05)],A,14);m.box(0,.305,.08,.25,.012,.42,DK,.004)
    m.tube([(0,.69,-.78,.08,.03),(0,.73,-.62,.14,.05),(0,.72,-.35,.15,.055),(0,.70,-.16,.09,.04)],C(0x5b3a28),12)
    m.tube([(0,.3,.74,.07,.05),(0,.46,.8,.11,.05),(0,.56,.7,.12,.06),(0,.5,.54,.09,.05)],A,12);m.tube([(0,.24,.72,.035),(0,.88,.44,.03)],CR,8)
    m.pillow(0,.9,.45,.3,.16,.2,A);m.lathe(0,.99,.55,[(.085,0),(.09,.02),(.07,.035)],LF,14,Matrix.Rotation(PI/2,4,'X'));[(m.tube([(s*.08,.99,.42,.014),(s*.3,1.02,.34,.014)],CR,6),m.tube([(s*.29,1.02,.345,.022),(s*.4,1.02,.31,.022)],DK,8),m.tube([(s*.22,1.02,.38,.007),(s*.3,1.2,.36,.006)],CR,5),m.ball(s*.32,1.24,.36,.07,.05,.014,CR,10)) for s in(-1,1)]
    m.box(0,.6,-.89,.16,.07,.04,LR,.015);m.box(0,.38,-.92,.2,.13,.012,W,.003);m.tube([(.17,.3,-.2,.03),(.18,.27,-.55,.045),(.18,.3,-.85,.04)],CR,8);m.box(0,.16,-.35,.16,.16,.4,BL,.03);m.tube([(0,.66,-.78,.008),(0,.8,-.86,.01),(0,.8,-.98,.01)],CR,5);m.box(0,.8,-.93,.26,.02,.22,CR,.006);export('scooter',m,ang=40,ao=.7)
def boat():
    m=Mdl();S=[(-3,.98,-.3,.72),(-2,1.08,-.36,.74),(-.5,1.12,-.38,.78),(1,1.03,-.34,.86),(2,.74,-.18,.96),(2.7,.36,.15,1.05),(3.1,.05,.7,1.1)];g=lambda k:sm([(s[0],s[k]) for s in S]);w,kl,sh=g(1),g(2),g(3);v=[];Z=np.linspace(-3,3.1,34)
    for z in Z:
        H,K,T=w(z),kl(z),sh(z);c=K+(T-K)*.42;s=[(0,K),(H*.45,K+(c-K)*.52),(H*.84,c),(H*.9,c+.03),(H*.97,(c+T)/2+.05),(H,T-.07),(H*1.03,T-.03),(H*1.0,T)];v+=[(x,y,z) for x,y in s[::-1]]+[(-x,y,z) for x,y in s[1:]]
    R=15;m.v=v
    for i in range(33):
        for k in range(14):h=6-k if k<7 else k-7;c=C(0x1f3c4a) if h<2 else W if h==2 or h>=5 else A;m.f.append((i*R+k,i*R+k+1,(i+1)*R+k+1,(i+1)*R+k));m.m.append(m.pid(c))
    m.f.append(tuple(range(R)));m.m.append(m.pid(A))
    TK=C(0xb98852);z0=-2.9 # палуба
    D=[(z,w(z)*.93) for z in np.linspace(-2.95,1.35,14)];vv=[];F=[]
    for z,x in D:vv+=[(-x,.42,z),(x,.42,z),(-x,sh(z)-.005,z),(x,sh(z)-.005,z)]
    for i in range(13):a=i*4;b=a+4;F+=[(a,b,b+1,a+1)]
    m.raw(vv,F,TK);m.raw(vv,[(i*4+2,i*4+6,i*4+4,i*4) for i in range(13)]+[(i*4+1,i*4+5,i*4+7,i*4+3) for i in range(13)],W)
    for i in range(13): # борт зверху
        for s in(-1,1):
            a,b=D[i],D[i+1];q=[(s*a[1],sh(a[0]),a[0]),(s*b[1],sh(b[0]),b[0]),(s*w(b[0]),sh(b[0]),b[0]),(s*w(a[0]),sh(a[0]),a[0])];m.raw(q,[(0,1,2,3) if s>0 else(3,2,1,0)],W)
    vv=[];F=[];Q=np.linspace(1.35,3.08,12) # носова палуба
    for z in Q:vv+=[(-w(z)*.99,sh(z),z),(0,sh(z)+.06*(1-(z-1.35)/1.8),z),(w(z)*.99,sh(z),z)]
    for i in range(11):a=i*3;F+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
    m.raw(vv,F,W);z=1.35;x=w(z)*.99;m.raw([(-x,.42,z),(x,.42,z),(x,sh(z),z),(0,sh(z)+.06,z),(-x,sh(z),z)],[(4,3,2,1,0)],W)
    m.box(0,.42,.35,1.0,.72,.55,W,.06,seg=2);m.box(0,1.12,.22,.8,.05,.2,DK,.01,rx=-.4);m.tube([(math.cos(a)*.17,1.13+math.sin(a)*.15,.0+math.sin(a)*.08,.015) for a in np.linspace(0,2*PI,17)],DK,6,False);m.raw([(-.52,1.12,.55),(.52,1.12,.55),(.42,1.62,.3),(-.42,1.62,.3)],[(0,1,2,3),(3,2,1,0)],GLASS);m.tube([(-.52,1.12,.55,.014),(-.42,1.63,.3,.014),(.42,1.63,.3,.014),(.52,1.12,.55,.014)],CR,6)
    m.box(0,.42,-1.65,1.5,.36,.5,W,.04);m.pillow(0,.76,-1.65,1.46,.14,.52,A);m.pillow(0,.82,-1.93,1.46,.42,.13,A,rx=-.15)
    m.pillow(0,.72,-3.2,.44,.56,.56,BL);m.box(0,.95,-3.2,.45,.05,.5,A,.02);m.box(0,-.2,-3.2,.16,.95,.26,BL,.03);m.lathe(0,-.18,-3.42,[(.05,0),(.05,.12)],DK,8,Matrix.Rotation(PI/2,4,'X'));m.box(0,.5,-3.0,.36,.3,.18,DK,.02)
    for s in(-1,1):
        m.tube([(s*w(z)*.93,sh(z)+(.3 if 1.25<z<3 else .02),z,.016) for z in(1.2,1.5,2,2.5,2.9,3.02)],CR,6);[m.tube([(s*w(z)*.93,sh(z),z,.012),(s*w(z)*.93,sh(z)+.3,z,.012)],CR,5) for z in(1.5,2,2.5)]
    m.box(.12,1.12,2.7,.1,.07,.1,LIT(0x30e070),.015);m.box(-.12,1.12,2.7,.1,.07,.1,LIT(0xf03030),.015);export('boat',m,ang=35,ao=.6,ground=False)
wheel();[sedan(k) for k in('sedan','taxi','police')];sport();van();pickup();scooter();boat();save(sys.argv[1],'CARM')
