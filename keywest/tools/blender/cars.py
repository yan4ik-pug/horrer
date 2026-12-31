# Машини, скутер і катер: власні форми без реальних марок
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0]);from bl import *
DK=C(0x111315,4);BL=C(0x1e2124,4);CR=C(0xdfe3e6,3);W=C(0xf2f3f0);ST=C(0x8d9296,3);LTH=C(0x2a211c,5)
def sm(p):p=np.array(p,float);f=PchipInterpolator(p[:,0],p[:,1]);a,b=p[0,0],p[-1,0];return lambda z:float(f(min(max(z,a),b)))
def body(L,hw,yb,belt,yt,wt,wind,rear,sides,pill,r,wb,crown=.05,flare=0):
    hw,yb,belt,yt,wt=map(sm,(hw,yb,belt,yt,wt));e=L/2
    Z=sorted(set(np.round(np.concatenate([np.linspace(-e,e,58),[-e+.02,-e+.06,-e+.12,e-.02,e-.06,e-.12],*[list(w) for w in[wind,rear] if w],*sides,*pill]),4)));Z=[z for i,z in enumerate(Z) if i==0 or z-Z[i-1]>.012 or any(abs(z-q)<1e-6 for w in[wind,rear,*sides,*pill] if w for q in w)]
    S=[]
    for z in Z:
        H,b,B,T,Wt=hw(z)+flare*sum(math.exp(-((z-q)/(r*1.25))**4) for q in(wb,-wb)),yb(z),belt(z),max(yt(z),belt(z)+.02),min(wt(z),hw(z)*.9);cr=min(crown,(T-B)*.7);s=[(0,b),(H*.7,b),(H*.93,b+.02),(H*.985,b+.09),(H,b+(B-b)*.42),(H,b+(B-b)*.62),(H*.975,b+(B-b)*.86),(H*.945,B)]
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
def scooter():
    m=Mdl()
    m.tube([(0,.42,-.86,.05,.03),(0,.52,-.8,.14,.1),(0,.55,-.6,.17,.15),(0,.52,-.35,.165,.17),(0,.42,-.14,.13,.13),(0,.3,-.04,.1,.05)],A,14);m.tube([(0,.27,-.3,.15,.05),(0,.27,.1,.17,.04),(0,.28,.36,.16,.05)],A,12)
    m.tube([(0,.28,.36,.17,.05),(0,.42,.45,.2,.045),(0,.62,.47,.2,.05),(0,.8,.44,.15,.06),(0,.92,.42,.09,.05)],A,14);m.box(0,.305,.08,.25,.012,.42,DK,.004)
    m.tube([(0,.69,-.78,.08,.03),(0,.73,-.62,.14,.05),(0,.72,-.35,.15,.055),(0,.70,-.16,.09,.04)],C(0x5b3a28),12)
    m.tube([(0,.3,.74,.07,.05),(0,.46,.8,.11,.05),(0,.56,.7,.12,.06),(0,.5,.54,.09,.05)],A,12);m.tube([(0,.24,.72,.035),(0,.88,.44,.03)],CR,8)
    m.pillow(0,.9,.45,.3,.16,.2,A);m.lathe(0,.99,.55,[(.085,0),(.09,.02),(.07,.035)],LF,14,Matrix.Rotation(PI/2,4,'X'));[(m.tube([(s*.08,.99,.42,.014),(s*.3,1.02,.34,.014)],CR,6),m.tube([(s*.29,1.02,.345,.022),(s*.4,1.02,.31,.022)],DK,8),m.tube([(s*.22,1.02,.38,.007),(s*.3,1.2,.36,.006)],CR,5),m.ball(s*.32,1.24,.36,.07,.05,.014,CR,10)) for s in(-1,1)]
    m.box(0,.6,-.89,.16,.07,.04,LR,.015);m.box(0,.38,-.92,.2,.13,.012,W,.003);m.tube([(.17,.3,-.2,.03),(.18,.27,-.55,.045),(.18,.3,-.85,.04)],CR,8);m.box(0,.16,-.35,.16,.16,.4,BL,.03);m.tube([(0,.66,-.78,.008),(0,.8,-.86,.01),(0,.8,-.98,.01)],CR,5);m.box(0,.8,-.93,.26,.02,.22,CR,.006);export('scooter',m,ang=40,ao=.7);WH('scooter',1.8,.7,[(0,.72,.24,.1),(0,-.62,.24,.1)],'M')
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
    m.box(.12,1.12,2.7,.1,.07,.1,LIT(0x30e070),.015);m.box(-.12,1.12,2.7,.1,.07,.1,LIT(0xf03030),.015);export('boat',m,ang=35,ao=.6,ground=False);WH('boat',6,2.2,[],'M')

def ring(m,T,c,n=30):
    v=[];f=[];k=len(T)
    for r,x in T:
        for i in range(n):a=2*PI*i/n;v.append((x,math.sin(a)*r,math.cos(a)*r))
    for j in range(k):
        for i in range(n):f.append((j*n+i,j*n+(i+1)%n,((j+1)%k)*n+(i+1)%n,((j+1)%k)*n+i))
    bm=bmesh.new();q=[bm.verts.new(p) for p in v];[bm.faces.new([q[i] for i in a]) for a in f];m.bm(bm,c)
def wheel(nm,rim,sp,rc,hub=.15,lug=0,tw=.3,split=.1):
    m=Mdl();R=Matrix.Rotation(PI/2,4,'Z');t=tw;TY=C(0x141516,4)
    ring(m,[(rim-.02,-t),(rim+.06,-t*1.03),((rim+1)/2,-t*1.08),(.955,-t*.98),(.99,-t*.82),(1,-t*.6),(1,-t*.36),(.972,-t*.33),(.972,-t*.27),(1,-t*.24),(1,t*.24),(.972,t*.27),(.972,t*.33),(1,t*.36),(1,t*.6),(.99,t*.82),(.955,t*.98),((rim+1)/2,t*1.08),(rim+.06,t*1.03),(rim-.02,t)],TY)
    if lug:
        for i in range(lug):
            a=2*PI*i/lug
            for s in(-1,1):b=a+(PI/lug if s>0 else 0);m.box(s*t*.62,math.sin(b)*1.0-.02,math.cos(b)*1.0,t*.62,.06,.13,TY,0,rx=-b+PI/2)
    RM=C(rc,3)
    for s in(-1,1):
        ring(m,[(rim,s*t*.98),(rim-.05,s*t*.99),(rim-.07,s*t*.86),(rim-.04,s*t*.5),(rim,s*t*.5)],RM)
        m.cyl(s*t*.5 if s<0 else s*t*.3,0,0,rim-.12,t*.2,C(0x6f7478,3),24,R) # гальмівний диск
        for i in range(sp):
            a=i*2*PI/sp
            for d in((-split,split) if split else (0,)):m.tube([(s*t*.72,math.sin(a+d*.5)*hub*.8,math.cos(a+d*.5)*hub*.8,.06,.035),(s*t*.84,math.sin(a+d)*rim*.55,math.cos(a+d)*rim*.55,.045,.03),(s*t*.9,math.sin(a+d*1.2)*(rim-.04),math.cos(a+d*1.2)*(rim-.04),.055,.028)],RM,6)
        m.cyl(s*t*.62 if s>0 else -t*.92,0,0,hub,t*.3,RM,14,R);[m.cyl(s*t*.93 if s>0 else -t*.97,math.sin(q)*hub*.62,math.cos(q)*hub*.62,.02,t*.04,C(0x55595c,3),6,R) for q in np.linspace(0,2*PI,6)[:-1]]
        m.box(s*t*.55,rim*.3,-rim*.55,t*.22,rim*.5,rim*.2,C(0xa3231c),.03,rx=.6)
    export(nm,m,ang=35,ground=False,ao=.8)
def truckwheel():
    m=Mdl();R=Matrix.Rotation(PI/2,4,'Z');t=.27;ring(m,[(.6,-t),(.7,-t*1.08),(.93,-t),(1,-t*.8),(1,-t*.1),(.97,-t*.06),(.97,t*.06),(1,t*.1),(1,t*.8),(.93,t),(.7,t*1.08),(.6,t)],C(0x141516,4));RM=C(0xc9ced1,3)
    for s in(-1,1):
        ring(m,[(.61,s*t),(.55,s*t),(.5,s*t*.55),(.3,s*t*.35),(.29,s*t*.3),(.6,s*t*.3)],RM);m.cyl(s*t*.3 if s>0 else -t*1.1,0,0,.17,t*.8,RM,16,R);[m.cyl(s*t*.36 if s>0 else -t*.55,math.sin(q)*.24,math.cos(q)*.24,.025,t*.19,ST,6,R) for q in np.linspace(0,2*PI,11)[:-1]];[m.cyl(s*t*.52 if s>0 else -t*.55,math.sin(q)*.42,math.cos(q)*.42,.045,t*.03,DK,8,R) for q in np.linspace(0,2*PI,9)[:-1]]
    export('wheelT',m,ang=35,ground=False,ao=.8)
def motowheel():
    m=Mdl();R=Matrix.Rotation(PI/2,4,'Z');t=.26;ring(m,[(.76,-t*.7),(.86,-t),(.95,-t*.75),(1,-t*.25),(1,t*.25),(.95,t*.75),(.86,t),(.76,t*.7)],C(0x141516,4));RM=C(0xaeb4b8,3);ring(m,[(.78,-t*.7),(.70,-t*.5),(.70,t*.5),(.78,t*.7)],RM);m.cyl(-t*.9,0,0,.13,t*1.8,RM,14,R)
    for i in range(10):
        a=i*PI/5;m.tube([(0,math.sin(a)*.1,math.cos(a)*.1,.05,.03),(0,math.sin(a+.12)*.72,math.cos(a+.12)*.72,.035,.025)],RM,5)
    for s in(-1,1):ring(m,[(.5,s*t*.75),(.32,s*t*.75),(.32,s*t*.85),(.5,s*t*.85)],C(0x7b8084,3))
    export('wheelM',m,ang=35,ground=False,ao=.7)
def fin(n,m):export(n,m,ang=32,ao=.7)
def WH(n,l,w,wh,t,**k):OUT[n].update(wh=wh,wt=t,len=l,wid=w,**k)
LF,LR,LA=LIT(0xfff6e0),LIT(0xd01410),LIT(0xff8a1a);HS=C(0x15181b);LN=C(0xbfc7cc,3)
def lamp(m,x,y,r,z0=.0): # кругла фара з відбивачем
    for s in(-1,1):
        h=m.bv.ray_cast(Vector((s*x,y,6)),Vector((0,0,-1)));z=(h[0].z if h[0] is not None else 2)-r*.52;q=Matrix.Rotation(PI/2,4,'X');m.lathe(s*x,y,z-.05+z0,[(r*1.12,0),(r*1.12,.06),(r,.07),(r*.85,.045),(r*.45,.02)],CR,20,q);m.lathe(s*x,y,z-.035+z0,[(r*.5,0),(r*.46,.03),(r*.2,.045)],LF,14,q)
def lights(m,st,x0,x1,y0,y1,dy=.03):
    Q=lambda a,b,c,d:[(a,c),(b,c+dy),(b*1.0,d+dy),(a+.02,d)]
    if st=='round':return lamp(m,(x0+x1)/2,(y0+y1)/2,(y1-y0)/2)
    decal(m,'f',Q(x0,x1,y0,y1),HS,10,3,.006);w=(x1-x0);h=y1-y0
    if st=='led':decal(m,'f',Q(x0+.02,x1-.015,y1-h*.26,y1-h*.06),LF,10,1,.012);n=3
    else:n=2;decal(m,'f',Q(x0+.015,x1-.015,y0+h*.05,y1-h*.05),LN,9,3,.009);decal(m,'f',Q(x1-w*.2,x1-.01,y0+h*.1,y1-h*.1),LA,2,2,.012)
    for i in range(n):
        x=x0+w*(.18+i*(.3 if n==3 else .38));y=y0+h*.42+dy*(x-x0)/w
        for s in(-1,1):
            H=m.bv.ray_cast(Vector((s*x,y,6)),Vector((0,0,-1)))
            if H[0] is not None:m.ball(s*x,y,H[0].z-.004,h*.24,h*.24,.018,LF,12)
def grille(m,st,w,y0,y1,c=CR):
    decal(m,'f',[(-w,y0),(w,y0),(w*.96,y1),(-w*.96,y1)],C(0x08090a,4),14,4,.004,False)
    if st=='bars':
        for y in np.linspace(y0,y1,6)[1:-1]:decal(m,'f',rect(-w*.97,y-.006,w*.97,y+.006),c,14,1,.018,False)
    if st=='mesh':
        for i in range(1,int(w*2/.06)):x=-w+i*.06;decal(m,'f',rect(x-.004,y0+.01,x+.004,y1-.01),BL,1,4,.014,False)
        for y in np.linspace(y0,y1,5)[1:-1]:decal(m,'f',rect(-w*.97,y-.004,w*.97,y+.004),BL,12,1,.014,False)
    if st=='slots':
        for i in range(8):x=-w+(i+.5)*w/4;decal(m,'f',rect(x-w*.05,y0,x+w*.05,y1),A,1,4,.02,False)
    P=[(-w,y0),(w,y0),(w*.96,y1),(-w*.96,y1),(-w,y0)]
    for (a,b),(d,e) in zip(P,P[1:]):
        pts=[]
        for t in np.linspace(0,1,9):
            x,y=a+(d-a)*t,b+(e-b)*t;h=m.bv.ray_cast(Vector((x,y,6)),Vector((0,0,-1)))
            if h[0] is not None:pts.append((x,y,h[0].z+.006,.011))
        if len(pts)>1:m.tube(pts,c,5)
def tail(m,st,x0,x1,y0,y1):
    if st=='bar':decal(m,'b',rect(-x1,y0,x1,y1),HS,22,2,.005,False);decal(m,'b',rect(-x1+.01,(y0+y1)/2-.012,x1-.01,(y0+y1)/2+.012),LR,22,1,.013,False);decal(m,'b',rect(x0,y0+.008,x1-.01,y1-.008),LR,6,1,.011)
    elif st=='quad':
        for x in(x0+.08,x1-.09):
            for s in(-1,1):
                h=m.bv.ray_cast(Vector((s*x,(y0+y1)/2,-6)),Vector((0,0,1)))
                if h[0] is not None:q=Matrix.Rotation(-PI/2,4,'X');r=(y1-y0)/2;m.lathe(s*x,(y0+y1)/2,h[0].z+.03,[(r*1.1,0),(r*1.1,.045),(r*.95,.05)],HS,18,q);m.lathe(s*x,(y0+y1)/2,h[0].z+.03,[(r*.9,0),(r*.9,.052),(r*.5,.06)],LR,16,q)
    else:decal(m,'b',rect(x0,y0,x1,y1),C(0x5a0d0c),6,4,.005);decal(m,'b',rect(x0+.012,y0+(y1-y0)*.45,x1-.012,y1-.012),LR,5,2,.011);decal(m,'b',rect(x0+.012,y0+.012,x1-.012,y0+(y1-y0)*.2),LA,4,1,.011);decal(m,'b',rect(x0+.012,y0+(y1-y0)*.23,x1-.012,y0+(y1-y0)*.42),LN,4,1,.011)
def exh(m,xs,y,z,r=.038):
    for x in xs:
        for s in(-1,1):m.lathe(s*x,y,z,[(r,0),(r*1.12,.13),(r*.9,.135),(r*.8,.05)],CR,14,Matrix.Rotation(-PI/2,4,'X'))
def wipers(m,zc,W):
    for x in(-.42*W,.28*W):
        p=[]
        for t in np.linspace(0,1,7):
            X,Z=x+t*.5*W,zc-.0-.06-t*.05;h=m.bv.ray_cast(Vector((X,6,Z)),Vector((0,-1,0)));p.append((X,h[0].y+.012,h[0].z,.007))
        m.tube(p,DK,4)
def car(n,L,W,H,B,hood,nose,deck,zc,zf,zr,zb,g,r,wb,sides,pill,doors,bx=0,Wr=None,crown=.05,flare=.02,front=('led',.45,.84,.6,.7),gr=('mesh',.4,.42,.56),rear=('bar',.4,.82,.74,.84),ex=(.5,.3),wt='S',low=.0,x=None,fr=1,hatch=False,rough=0,gd=.14,mirror=True,**meta):
    e=L/2;Wr=Wr or W*.62;b=bx;tw=.26*r/.34 if wt!='O' else .3
    yt=[(-e,deck-.16+.08*b),(-e+.1,deck-.04+.02*b),(zb-.02 if hatch else max(zb-.14,-e+.2),deck),(zb+.02,deck+.03),(zr,H-.045+.02*b),((zr+zf)/2,H),(zf,H-.025),(zc,hood+.05),(zc+.18,hood+.005),(e-.55,hood-.085+.06*b),(e-.14,nose+.11-.03*b),(e,nose)]
    yt=sorted({round(p[0],3):p for p in yt}.values())
    m=body(L,[(-e,W*(.84+.09*b)),(-e+.14,W*(.945+.03*b)),(-wb,W*.985),(0,W),(wb,W*.985),(e-.28,W*(.92+.05*b)),(e,W*(.74+.17*b))],[(-e,g+.2),(-e+.16,g+.07),(-e+.5,g),(e-.4,g),(e-.12,g+.03),(e,g+.12)],[(-e,min(B,deck)-.12),(-e+.2,min(B,deck)-.05),(min(zb+.2,-.3),B),(zc-.3,B-.03),(min(zc+.25,e-.62),min(B-.07,hood-.1)),(e-.5,hood-.2+.07*b),(e,nose-.08)],yt,[(-e,W*(.7+.1*b)),(zb,W*.8),(zr,Wr),(zf,Wr+.03),(zc,W*.8),(e-.5,W*(.74+.07*b)),(e,W*(.54+.24*b))],(zf+.05,zc-.02),(zb+.03,zr-.05),sides,pill,r,wb,crown,flare)
    common(m,L,doors,0,gd+g+.28,0,fr,mirror=(sides[0][1]-.2,B+.05) if mirror else None);lights(m,*front)
    if gr:grille(m,*gr)
    tail(m,*rear);decal(m,'b',rect(-W*.72,g+.12,W*.72,g+.24),DK,14,2,both=False);decal(m,'f',rect(-W*.62,g+.09,W*.62,g+.2),DK,14,2,both=False);decal(m,'s',rect(-wb+r*1.2,g+.03,wb-r*1.2,g+.09),DK,14,1,.012);wipers(m,zc,W)
    if ex:exh(m,ex if isinstance(ex,tuple) else (ex,),g+.15,-e+.06)
    if rough: # пластикові розширювачі арок
        for s in(-1,1):
            for z in(wb,-wb):q=side(m,z,r+.5);m.tube([(s*(q+.01),r+math.sin(a)*r*1.24,z+math.cos(a)*r*1.24,.05,.035) for a in np.linspace(-.1,PI+.1,17)],BL,7)
            m.tube([(s*(W+.03),g+.03,-wb+r*1.35,.045),(s*(W+.03),g+.03,wb-r*1.35,.045)],BL,7)
    if x:x(m)
    fin(n,m);t=W-tw*.45-.02;WH(n,L,W*2,[(t,wb,r,tw),(-t,wb,r,tw),(t,-wb,r,tw),(-t,-wb,r,tw)],wt,**meta)
def polbar(z,y,w=.56):
    def f(m):
        m.box(0,y,z,w*2,.045,.26,DK,.012);m.box(0,y+.045,z,.1,.09,.22,HS,.02)
        for s,c in((-1,0xff1826),(1,0x1f50ff)):m.box(s*w*.52,y+.045,z,w*.88,.1,.24,LIT(c),.03)
        m.tube([(-.6,y-.4,z-1.1,.006),(-.6,y+.5,z-1.25,.004)],DK,4)
    return f
def livery(L,y,c=0x1f4f78):
    def f(m):
        e=L/2;decal(m,'s',[(-e+.35,y),(e-.6,y),(e-.85,y+.17),(-e+.35,y+.1)],C(c),24,2,.004);decal(m,'s',[(-e+.35,y-.04),(e-.57,y-.04),(e-.59,y-.02),(-e+.35,y-.02)],C(0xe5ae35),24,1,.004)
    return f
def bull(z,y0,y1,w=.36):
    def f(m):
        for x in(-w,w):m.box(x,y0,z,.06,y1-y0,.06,DK,.015)
        for y in np.linspace(y0+.06,y1-.06,3):m.tube([(-w*1.75,y,z-.1,.02),(-w*1.25,y,z+.02,.022),(w*1.25,y,z+.02,.022),(w*1.75,y,z-.1,.02)],DK,6)
    return f
def seq(*F):
    def f(m):[q(m) for q in F]
    return f
def wing(z,y,w,h,c=A):
    def f(m):[m.box(s*w*.7,y,z,.035,h,.14,DK,.008) for s in(-1,1)];m.box(0,y+h,z-.03,w*2,.028,.3,c,.01,rx=.08);[m.box(s*w,y+h-.07,z-.03,.022,.13,.32,c,.006) for s in(-1,1)]
    return f
def lip(z,y,w):return lambda m:m.box(0,y,z,w*2,.03,.14,A,.012,rx=.25)
def vents(z,y):return lambda m:(decal(m,'s',[(z,y),(z+.34,y+.03),(z+.42,y+.24),(z+.05,y+.26)],DK,6,3,.005),decal(m,'t',[(.22,1.3),(.44,1.28),(.42,1.56),(.27,1.58)],DK,4,3))
def stripe(c,a=.1,b=.26,Z=((1.2,1.95),)):return lambda m:[decal(m,'t',rect(a,p,b,q),C(c),2,12,.003) for p,q in Z]
def rack(y,z0,z1,w,load=0):
    def f(m):
        for s in(-1,1):m.tube([(s*w,y,z0,.02),(s*w,y+.08,z0+.1,.02),(s*w,y+.08,z1-.1,.02),(s*w,y,z1,.02)],DK,6)
        for z in np.linspace(z0+.15,z1-.15,5):m.box(0,y+.06,z,w*2,.025,.05,DK,.006)
        if load:m.box(-.2,y+.09,z0+.7,.8,.24,.9,C(0x23272b),.06,seg=2);m.pillow(.42,y+.09,z0+.6,.3,.22,.8,C(0x8b7a4e,5));m.tube([(-w*.9,y+.12,z1-.05,.05),(w*.9,y+.12,z1-.05,.05)],DK,6);[m.ball(x,y+.13,z1+.0,.075,.075,.04,LF,12) for x in(-.5,-.17,.17,.5)]
    return f
def spare(z,y,r):
    def f(m):m.lathe(0,y,z,[(r,0),(r*1.02,.06),(r*1.02,.16),(r*.92,.2),(r*.6,.2)],C(0x141516,4),24,Matrix.Rotation(-PI/2,4,'X'));m.lathe(0,y,z-.1,[(r*.58,0),(r*.5,.11),(r*.2,.12)],LN,16,Matrix.Rotation(-PI/2,4,'X'))
    return f
def taxi(m):
    m.box(0,1.45,-.25,.66,.04,.24,DK,.01);m.box(0,1.485,-.25,.58,.17,.16,LIT(0xf7ffb0),.03)
    for i in range(12):
        for j in range(2):
            if (i+j)%2:decal(m,'s',rect(-1+i*.16,.62+j*.07,-.84+i*.16,.69+j*.07),DK,1,1,.005)
def rib(m,x,y0,y1,z0,z1,c,n):[m.box(s*x,y0,z0+(z1-z0)*(i+.5)/n,.02,y1-y0,.05,c,.006) for i in range(n) for s in(-1,1)]
SED=dict(L=4.75,W=.92,H=1.46,B=.96,hood=.97,nose=.62,deck=1.06,zc=1.12,zf=.28,zr=-.72,zb=-1.5,g=.2,r=.34,wb=1.42,sides=[(-1.33,1.02)],pill=[(-.2,-.12),(-1.02,-.96)],doors=[(-.16,1.05,.32),(-1.08,-.16,.32)],lip=0)
SED.pop('lip');SUV=dict(L=4.85,W=.98,H=1.80,B=1.16,hood=1.17,nose=.84,deck=1.2,zc=1.2,zf=.42,zr=-1.75,zb=-2.24,g=.3,r=.39,wb=1.45,sides=[(-2.0,1.1)],pill=[(-.1,-.01),(-1.08,-.98)],doors=[(-.05,1.12,.45),(-1.1,-.05,.45)],bx=.6,Wr=.68,hatch=True,crown=.07)
def cars1():
    car('sedan',**SED,front=('led',.44,.82,.62,.73),gr=('bars',.42,.44,.66),rear=('bar',.42,.8,.8,.9),ex=.52)
    car('taxi',**SED,front=('rect',.46,.82,.60,.73),gr=('bars',.4,.46,.66),rear=('tall',.55,.82,.7,.92),ex=.5,x=taxi)
    car('wagon',**{**SED,'zr':-1.65,'zb':-2.2,'deck':1.0,'sides':[(-2.0,1.02)],'pill':[(-.2,-.12),(-1.12,-1.03)],'H':1.5},hatch=True,front=('rect',.46,.83,.6,.72),gr=('mesh',.42,.44,.64),rear=('tall',.66,.86,.72,1.0),ex=.5,x=rack(1.45,-1.6,.2,.52))
    car('hatch',**{**SED,'L':4.05,'wb':1.26,'H':1.48,'zc':1.1,'zf':.35,'zr':-1.2,'zb':-1.86,'deck':1.02,'W':.88,'sides':[(-1.6,1.0)],'pill':[(-.12,-.04),(-1.0,-.92)],'doors':[(-.08,1.02,.32),(-.96,-.08,.32)]},hatch=True,front=('led',.46,.80,.62,.74),gr=('mesh',.36,.36,.52),rear=('tall',.6,.8,.72,.98),ex=.45)
    car('pol1',**SED,front=('rect',.46,.82,.60,.73),gr=('bars',.4,.46,.66),rear=('tall',.55,.82,.7,.92),ex=.5,x=seq(polbar(-.25,1.45),livery(4.75,.56),bull(2.42,.34,.8)))
def cars2():
    car('suv1',**{**SUV,'bx':.9,'H':1.92,'B':1.22,'hood':1.24,'nose':.98,'zf':.72,'zc':1.12,'zr':-1.95,'zb':-2.2,'L':4.7,'g':.4,'r':.43,'Wr':.8,'crown':.05,'sides':[(-1.95,1.05)]},front=('round',.58,.86,.92,1.15),gr=('slots',.5,.84,1.1),rear=('tall',.76,.9,.86,1.16),ex=.6,wt='O',rough=1,x=seq(spare(-2.33,1.12,.39),rack(1.9,-1.8,.5,.72,1),bull(2.42,.5,.95)))
    car('suv2',**SUV,front=('led',.5,.88,.86,.96),gr=('bars',.48,.62,.92),rear=('bar',.42,.88,1.0,1.1),ex=.6,x=rack(1.78,-1.6,.3,.62))
    car('suv3',**{**SUV,'L':5.35,'wb':1.62,'zr':-2.0,'zb':-2.5,'zc':1.4,'zf':.62,'H':1.88,'sides':[(-2.25,1.3)],'pill':[(.05,.14),(-1.02,-.92),(-1.95,-1.85)],'doors':[(.1,1.3,.45),(-1.0,.1,.45)],'bx':.8},front=('rect',.52,.9,.84,1.02),gr=('bars',.5,.7,1.04,CR),rear=('tall',.76,.93,.86,1.3),ex=.62,x=rack(1.86,-1.9,.5,.64))
    car('pol2',**SUV,front=('led',.5,.88,.86,.96),gr=('mesh',.48,.62,.92),rear=('tall',.7,.9,.86,1.14),ex=.6,x=seq(polbar(.0,1.79,.6),livery(4.85,.68),bull(2.5,.45,1.0)))
SP=dict(L=4.45,W=.96,H=1.2,B=.83,hood=.82,nose=.46,deck=.93,zc=1.05,zf=.18,zr=-.5,zb=-1.4,g=.14,r=.35,wb=1.34,sides=[(-1.0,.92)],pill=[(-.5,-.42)],doors=[(-.5,.95,.28)],Wr=.56,crown=.045,flare=.035,fr=0,gd=.1)
def cars3():
    car('sport1',**SP,front=('led',.48,.86,.5,.57),gr=('mesh',.44,.24,.38),rear=('bar',.3,.86,.72,.8),ex=(.2,.32),x=seq(vents(-1.06,.4),lip(-2.02,.93,.7)),wt='R')
    car('sport2',**{**SP,'H':1.13,'zc':1.35,'zf':.35,'zr':-.3,'zb':-1.75,'hood':.72,'deck':.95,'B':.8,'W':1.0,'nose':.38,'sides':[(-.85,1.1)],'pill':[(-.6,-.52)],'doors':[(-.5,1.1,.26)]},front=('led',.52,.92,.48,.54),gr=('mesh',.5,.2,.32),rear=('bar',.3,.9,.76,.82),ex=(.12,),x=seq(vents(-1.02,.42),wing(-1.98,.94,.82,.24)),wt='R')
    car('sport3',**{**SP,'L':4.7,'wb':1.4,'H':1.36,'B':.95,'hood':.99,'nose':.66,'deck':1.03,'zc':.85,'zf':.05,'zr':-.75,'zb':-1.65,'bx':.45,'g':.17,'r':.37,'sides':[(-1.15,.72)],'pill':[(-.72,-.62)],'doors':[(-.72,.72,.32)],'Wr':.6},front=('led',.55,.86,.70,.80),gr=('mesh',.52,.55,.8),rear=('bar',.4,.88,.78,.92),ex=(.5,.62),x=seq(stripe(0xf4f1e8,.08,.26,((.9,2.0),(-.7,.0),(-2.2,-1.75))),lip(-2.2,1.02,.76),lambda m:m.pillow(0,.98,1.45,.5,.09,.6,A)),wt='R')
    car('sport4',**{**SP,'L':4.5,'H':1.3,'zf':.3,'zr':-.55,'zb':-1.95,'deck':.82,'B':.9,'hood':.86,'nose':.52,'zc':1.1,'sides':[(-1.3,.95)],'pill':[(-.45,-.38)],'wb':1.25},front=('led',.50,.86,.56,.65),gr=('mesh',.5,.24,.36),rear=('bar',.3,.86,.66,.74),ex=(.34,.46),x=lip(-1.98,.86,.66),wt='S')
    car('sport5',**{**SP,'L':4.6,'H':1.27,'hood':.93,'nose':.5,'zc':.55,'zf':-.2,'zr':-.85,'zb':-1.55,'deck':.94,'B':.9,'sides':[(-1.2,.42)],'pill':[(-.95,-.88)],'doors':[(-.85,.45,.3)],'wb':1.36},front=('led',.5,.86,.58,.66),gr=('bars',.42,.3,.52),rear=('quad',.36,.84,.68,.84),ex=(.42,.54),x=seq(vents(.5,.42),lip(-2.1,.94,.7)),wt='R')
    car('pol3',**{**SP,'L':4.7,'wb':1.4,'H':1.36,'B':.95,'hood':.99,'nose':.66,'deck':1.03,'zc':.85,'zf':.05,'zr':-.75,'zb':-1.65,'bx':.45,'g':.17,'r':.37,'sides':[(-1.15,.72)],'pill':[(-.72,-.62)],'doors':[(-.72,.72,.32)],'Wr':.6},front=('led',.54,.86,.68,.78),gr=('mesh',.52,.42,.74),rear=('bar',.4,.88,.78,.92),ex=(.5,.62),x=seq(polbar(-.3,1.35,.5),livery(4.7,.6),bull(2.4,.36,.76)),wt='R')
def pick_(n,x=None,**k):
    L=5.5;D=dict(L=L,W=1.0,H=1.86,B=1.16,hood=1.18,nose=.86,deck=1.18,zc=1.55,zf=.82,zr=-.52,zb=-.76,g=.36,r=.41,wb=1.74,sides=[(-.62,1.42)],pill=[(.42,.5)],doors=[(.46,1.42,.5),(-.55,.46,.5)],bx=.75,Wr=.7,crown=.06);D.update(k)
    def bed(m): # кузов вирізаємо
        o=m.obj(mats=m.pal);c=Mdl();c.pal=list(m.pal);c.box(0,.78,-1.72,1.64,1.0,1.8,BL,0)
        if BL not in m.pal:o.data.materials.append(bpy.data.materials.get(repr(BL)) or bpy.data.materials.new(repr(BL)));m.pal.append(BL);c.pal=list(m.pal)
        c.m=[m.pal.index(BL)]*len(c.f);k=c.obj(mats=m.pal);b=o.modifiers.new('b','BOOLEAN');b.operation='DIFFERENCE';b.solver='EXACT';b.object=k;q=modded(o,m.pal);bpy.data.objects.remove(k);m.v,m.f,m.m=q.v,q.f,q.m
        for i in range(9):m.box(-.72+i*.18,.78,-1.72,.05,.012,1.76,DK,0)
        m.box(0,.46,2.72,1.9,.2,.12,CR,.04,seg=2);m.box(0,.5,-2.8,1.86,.16,.12,CR,.03,seg=2)
        if x:x(m)
    car(n,**D,front=('rect',.54,.92,.88,1.06),gr=('bars',.5,.74,1.06),rear=('tall',.82,.95,.82,1.12),ex=.62,wt='O',rough=1,x=bed)
def cars4():
    pick_('pickup',lambda m:(m.box(-.3,.8,-1.4,.7,.42,.6,C(0x8a6238,5),.01),m.box(.42,.8,-1.95,.5,.3,.5,C(0x2f6470),.03),m.tube([(-.72,1.18,-.88,.03),(-.7,1.82,-.82,.03),(.7,1.82,-.82,.03),(.72,1.18,-.88,.03)],BL,7)))
    pick_('pol4',seq(polbar(.2,1.85,.58),livery(5.5,.7),bull(2.85,.5,1.05)))
    V=dict(L=5.6,W=1.02,H=2.35,B=1.2,hood=1.2,nose=.82,deck=1.3,zc=2.05,zf=1.3,zr=-2.42,zb=-2.58,g=.26,r=.37,wb=1.78,bx=.7,Wr=.86,crown=.08,hatch=True,flare=.01)
    dr=lambda m:(decal(m,'b',rect(-.005,.45,.005,2.2),DK,1,10,.003,False),decal(m,'s',rect(-1.3,1.12,.7,1.135),DK,14,1,.004),decal(m,'b',rect(.1,1.35,.72,1.95),GLASS,5,5),m.box(.12,1.1,-2.83,.04,.22,.04,CR,.01))
    car('van1',**V,sides=[(.85,1.95)],pill=[],doors=[(.85,1.95,.4),(-.5,.75,.4)],front=('rect',.54,.94,.82,1.04),gr=('bars',.48,.62,.9),rear=('tall',.84,.98,.8,1.4),ex=None,x=dr)
    car('van2',**V,sides=[(-2.45,1.95)],pill=[(.72,.82),(-.38,-.28),(-1.48,-1.38)],doors=[(.8,1.95,.4),(-.35,.72,.4)],front=('led',.52,.92,.84,.96),gr=('bars',.48,.6,.88),rear=('tall',.84,.98,.8,1.4),ex=None,x=lambda m:(m.box(0,2.33,-.8,1.1,.18,1.3,W,.06,seg=2),decal(m,'b',rect(-.72,1.35,.72,1.95),GLASS,10,5,.008,False)))
    def amb(m):dr(m);decal(m,'s',rect(-2.6,.86,2.3,1.02),C(0xd3222a),26,2,.005);[decal(m,'s',q,C(0xd3222a),3,3,.005) for q in(rect(-1.7,1.4,-1.5,2.0),rect(-1.9,1.6,-1.3,1.8))];[m.box(s*.62,2.31,1.15,.4,.12,.2,LIT(0xff1826),.03) for s in(-1,1)];[m.box(s*.7,2.3,-2.4,.3,.12,.2,LIT(0xff1826),.03) for s in(-1,1)]
    car('ambul',**V,sides=[(.85,1.95)],pill=[],doors=[(.85,1.95,.4),(-.5,.75,.4)],front=('rect',.54,.94,.82,1.04),gr=('bars',.48,.62,.9),rear=('tall',.84,.98,.8,1.4),ex=None,x=amb)
def cab(H=2.65,L=2.2,y=.55,B=1.55): # кабіна над двигуном
    e=L/2;m=body(L,[(-e,1.16),(e-.3,1.18),(e,1.1)],[(-e,y),(e,y+.05)],[(-e,B),(e,B-.05)],[(-e,H-.06),(-e+.2,H),(e-.62,H),(e-.42,H-.1),(e-.1,B+.05),(e-.02,B),(e,B-.03)],[(-e,1.0),(e-.5,.99),(e-.1,1.06),(e,1.04)],(e-.44,e-.1),None,[(-.3,e-.2)],[],0,0,.1)
    common(m,L,[(-.36,e-.22,y+.12)],0,0,0,1,plate=False);lights(m,'rect',.72,1.06,y+.18,y+.42,0);grille(m,'bars',.62,y+.5,B-.2);decal(m,'f',rect(-1.0,y+.02,1.0,y+.14),BL,16,1,.01,False)
    for s in(-1,1):m.tube([(s*1.1,B+.75,e-.3,.016),(s*1.36,B+.72,e-.2,.016),(s*1.36,B+.05,e-.2,.016),(s*1.12,B+.02,e-.25,.016)],BL,6);m.box(s*1.38,B+.1,e-.18,.24,.6,.07,BL,.03);m.box(s*1.2,y-.02,e-.7,.14,.05,.5,ST,.01)
    wipers(m,e-.1,1.1);[m.box(x,H-.02,e-.75,.12,.06,.06,LA,.02) for x in(-.6,-.3,0,.3,.6)];return m
def chassis(m,z0,z1,y=.62):
    for s in(-1,1):m.box(s*.42,y,(z0+z1)/2,.1,.24,z1-z0,BL,.01)
    for z in np.linspace(z0+.2,z1-.2,7):m.box(0,y+.04,z,.84,.14,.08,BL,0)
def tailL(m,z,y):[m.box(s*1.0,y,z,.3,.12,.05,LR,.015) for s in(-1,1)];m.box(0,y-.14,z+.02,2.2,.12,.1,ST,.02);m.box(0,y-.02,z-.03,.5,.13,.02,W,.004)
def trucks():
    T=Matrix.Translation;R=.5;d=.27
    m=Mdl();m.join(cab(),T((0,0,2.75)));chassis(m,-3.8,2.6);BX=C(0xeef0ef);m.box(0,.98,-1.35,2.46,2.55,4.9,BX,.03) # фургон-рефрижератор
    for s in(-1,1):
        for y in(.98,3.45):m.box(s*1.235,y,-1.35,.04,.1,4.92,ST,.01)
        for z in(-3.8,1.08):m.box(s*1.235,.98,z,.05,2.55,.08,ST,.01)
        m.box(s*1.237,1.7,-1.35,.012,.9,3.9,Bt,.0);m.box(s*1.12,.55,-.3,.04,.3,2.2,ST,.01)
    for x in(-.6,.6):[m.tube([(x+q,1.05,-3.84,.015),(x+q,3.4,-3.84,.015)],ST,6) for q in(-.12,.12)]
    m.box(0,.99,-3.815,.02,2.5,.01,DK,0);m.box(0,2.7,1.3,1.7,.8,.4,C(0xdfe2e2),.08,seg=2);[m.lathe(x,3.1,1.5,[(.26,0),(.26,.02)],DK,18,Matrix.Rotation(PI/2,4,'X')) for x in(-.4,.4)];m.box(.95,.5,.9,.5,.45,.8,ST,.08,seg=2);tailL(m,-3.85,.72);fin('truck1',m);WH('truck1',7.7,2.4,[(1.0,2.6,R,d*1.8/3),(-1.0,2.6,R,d*1.8/3)]+[(s*x,-2.2,R,d*1.8/3) for s in(-1,1) for x in(.72,1.05)],'T')
    m=Mdl();m.join(cab(2.75),T((0,0,2.7)));chassis(m,-3.5,2.6);z0,z1=-3.45,1.45 # самоскид
    vv=[];F=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    def slab(p,c=A):m.raw(p,F,c)
    for s in(-1,1):
        a=[(s*1.0,1.0,z0),(s*1.0,1.0,z1),(s*1.22,2.15,z1),(s*1.22,2.15,z0)];b=[(x-s*.06,y,z) for x,y,z in a];slab(a+b if s<0 else b+a);[m.box(s*1.15,1.0,z,.12,1.15,.09,A,.01,rz=-s*.19) for z in np.linspace(z0+.1,z1-.1,7)];m.box(s*1.22,2.12,(z0+z1)/2,.12,.1,z1-z0,A,.02)
    m.box(0,.96,(z0+z1)/2,2.05,.08,z1-z0,A,.01);m.box(0,1.0,z1,2.3,1.35,.07,A,.02);m.box(0,2.3,z1+.45,2.2,.06,1.0,A,.02);m.box(0,1.02,z0,2.15,1.0,.07,A,.02)
    r=np.random.default_rng(4);q=Mdl();q.ball(0,1.65,-1,1.0,.72,2.1,C(0x9c8a68,4),26);q.v=[(x+r.normal()*.02,max(y+r.normal()*.03,1.3),z+r.normal()*.03) for x,y,z in q.v];m.join(q);m.tube([(0,.9,.9,.09),(0,1.1,1.2,.09)],ST,10);[m.box(s*1.02,.3,-3.35,.5,.55,.02,DK,0) for s in(-1,1)];tailL(m,-3.5,.72);fin('truck2',m);WH('truck2',7.4,2.4,[(1.0,2.6,R,d*.6),(-1.0,2.6,R,d*.6)]+[(s*x,z,R,d*.6) for z in(-1.55,-2.65) for s in(-1,1) for x in(.72,1.05)],'T')
    # сідловий тягач із капотом
    m=Mdl();c=body(2.0,[(-1,1.12),(1,1.1)],[(-1,.75),(1,.78)],[(-1,1.75),(1,1.72)],[(-1,2.75),(-.8,2.86),(.35,2.8),(.55,2.68),(.92,1.9),(1,1.8)],[(-1,.95),(.5,.94),(1,.98)],(.56,.9),None,[(-.35,.72)],[],0,0,.1);common(c,2,[(-.45,.72,.85)],0,0,0,1,plate=False);wipers(c,.93,1.0);m.join(c,T((0,0,.6)))
    c=body(2.0,[(-1,.92),(.6,.82),(1,.68)],[(-1,.8),(1,.75)],[(-1,1.5),(1,1.3)],[(-1,1.85),(.6,1.66),(.92,1.58),(1,1.5)],[(-1,.7),(.7,.6),(1,.52)],None,None,[],[],0,0,.12);grille(c,'bars',.46,.86,1.46);m.join(c,T((0,0,2.5)))
    for s in(-1,1):
        m.tube([(s*1.0,R+math.sin(a)*.66,2.65+math.cos(a)*.7,.2,.04) for a in np.linspace(.25,PI-.1,15)],A,8);m.lathe(s*.88,1.2,3.28,[(.15,0),(.16,.12),(.13,.14),(.06,.1)],CR,18,Matrix.Rotation(PI/2,4,'X'));m.lathe(s*.88,1.2,3.33,[(.09,0),(.08,.09)],LF,14,Matrix.Rotation(PI/2,4,'X'))
        m.lathe(s*1.06,.9,-.55,[(.075,0),(.075,.4),(.11,.42),(.11,1.5),(.075,1.52),(.075,2.35),(.06,2.4)],CR,16);m.cyl(s*1.0,.68,-.1,.29,1.3,CR,22,Matrix.Rotation(PI/2,4,'X'));m.tube([(s*1.12,2.5,1.2,.016),(s*1.4,2.45,1.35,.016),(s*1.4,1.85,1.35,.016),(s*1.12,1.8,1.3,.016)],CR,6);m.box(s*1.42,1.85,1.36,.22,.6,.06,CR,.03);m.box(s*1.05,.45,.5,.3,.05,.6,ST,.01);m.box(s*.95,1.12,-2.6,.55,.04,2.3,BL,.02)
    m.box(0,.45,3.5,2.2,.3,.12,CR,.05,seg=2);m.box(0,1.0,-.65,2.1,1.75,.6,A,.08,seg=2);chassis(m,-3.7,1.0,.72);m.cyl(0,1.02,-2.3,.5,.09,BL,22);[m.box(x,2.86,1.0,.12,.07,.07,LA,.02) for x in(-.7,-.35,0,.35,.7)];tailL(m,-3.72,.8);[m.box(s*1.0,.35,-3.6,.5,.55,.02,DK,0) for s in(-1,1)]
    fin('truck3',m);WH('truck3',7.4,2.4,[(1.0,2.65,R,d*.6),(-1.0,2.65,R,d*.6)]+[(s*x,z,R,d*.6) for z in(-1.85,-2.95) for s in(-1,1) for x in(.72,1.05)],'T')
    # міський автобус
    L=9;e=4.5;m=body(L,[(-e,1.18),(-e+.2,1.25),(e-.3,1.25),(e,1.14)],[(-e,.45),(-e+.3,.34),(e-.3,.34),(e,.42)],[(-e,1.25),(e,1.2)],[(-e,2.9),(-e+.12,3.0),(e-.5,3.0),(e-.3,2.86),(e-.08,1.35),(e,1.24)],[(-e,1.1),(e-.4,1.1),(e,1.06)],(e-.28,e-.06),None,[(-e+.6,e-.55)],[(z,z+.09) for z in(-2.9,-1.75,-.6,.55,1.7,2.85)],.48,2.7,.1)
    common(m,L,[(2.95,4.0,.42)],0,.75,0,0);decal(m,'s',rect(-e+.2,.95,e-.3,1.12),Bt,36,1,.005);lights(m,'rect',.72,1.08,.66,.86,0);tail(m,'tall',.98,1.14,.8,1.5);decal(m,'b',rect(-.85,1.6,.85,2.5),GLASS,8,5,.008,False);m.box(0,2.72,e-.31,1.6,.24,.08,LIT(0xffb030),.01);m.box(0,2.98,-1.2,1.6,.24,2.2,W,.08,seg=2);wipers(m,e-.05,1.1);decal(m,'f',rect(-.9,.45,.9,.6),BL,14,1,.01,False);fin('bus',m);WH('bus',9,2.5,[(s*1.08,z,.48,.17) for s in(-1,1) for z in(2.7,-2.7)],'T')
def eng(m,y,z,v=1,s=1):
    m.box(0,y-.14,z,.3*s,.24,.36,ST,.05,seg=2);[m.cyl(k*.15 if k>0 else -.19,y-.02,z-.06,.1,.04,CR,16,Matrix.Rotation(-PI/2,4,'Z')) for k in(-1,1)]
    for a in((-.42,.42) if v else (-.25,)):
        for i in range(7):q=.06+i*.032;m.box(0,y+math.cos(a)*q+.02,z+math.sin(a)*q,.2*s,.016,.18,ST if i%2 else C(0x54585b,3),.004,rx=a)
        m.box(0,y+math.cos(a)*.3,z+math.sin(a)*.3,.17,.07,.15,CR,.02,rx=a)
def fork(m,top,ax,x=.1):
    for s in(-1,1):m.tube([(s*x,*top,.022),(s*x,(top[0]+ax[0])/2,(top[1]+ax[1])/2,.022)],CR,8);m.tube([(s*x,(top[0]+ax[0])/2,(top[1]+ax[1])/2,.031),(s*x,*ax,.028)],BL,8)
def bars(m,p,w,up,back):
    y,z=p
    for s in(-1,1):m.tube([(0,y,z,.013),(s*w*.35,y+up,z,.013),(s*w*.62,y+up,z-back*.5,.013),(s*w,y+up-.02,z-back,.013)],CR,7);m.tube([(s*w*.7,y+up-.004,z-back*.62,.02),(s*w*1.02,y+up-.02,z-back,.02)],DK,8);m.tube([(s*w*.6,y+up,z-back*.4,.006),(s*w*.75,y+up+.2,z-back*.3,.005)],CR,5);m.ball(s*w*.78,y+up+.23,z-back*.28,.075,.045,.018,CR,12);m.tube([(s*w*.66,y+up,z-back*.45+.03,.006),(s*w*.98,y+up-.02,z-back+.06,.006)],CR,4)
def pipe(m,p,r=.035):m.tube([(*q,r) for q in p[:-1]],CR,10);a,b=p[-2],p[-1];m.tube([(*a,r*1.5),(*[(a[i]+b[i])/2 for i in(0,1,2)],r*1.75),(*b,r*1.6)],CR,12)
def moto():
    sm_=lambda m,vox=.012,n=3,t=1500,c=A:remesh(m,vox,n,t,c)
    # спортбайк
    m=Mdl();q=Mdl();q.tube([(0,.93,.62,.05,.05),(0,.9,.5,.17,.13),(0,.82,.3,.2,.2),(0,.62,.2,.2,.2),(0,.42,.12,.15,.13),(0,.34,-.05,.09,.07)],A,18);m.join(sm_(q));q=Mdl();q.tube([(0,.93,.3,.1,.05),(0,.98,.12,.16,.1),(0,.94,-.08,.14,.1),(0,.84,-.2,.09,.05)],A,16);m.join(sm_(q));q=Mdl();q.tube([(0,.84,-.28,.1,.04),(0,.93,-.5,.12,.07),(0,1.02,-.78,.09,.05),(0,1.06,-.95,.03,.02)],A,14);m.join(sm_(q));m.tube([(0,.89,-.12,.08,.03),(0,.88,-.28,.12,.04),(0,.98,-.5,.12,.03)],LTH,12);m.raw([(-.13,.98,.55),(.13,.98,.55),(.1,1.17,.36),(-.1,1.17,.36)],[(0,1,2,3),(3,2,1,0)],GLASS)
    [m.ball(s*.075,.9,.635,.055,.03,.03,LF,10) for s in(-1,1)];fork(m,(.86,.4),(.31,.70));m.tube([(0,.55,.0,.05,.09),(0,.45,-.25,.06,.06)],BL,8);[m.tube([(s*.12,.42,-.18,.04,.03),(s*.12,.32,-.66,.035,.02)],ST,8) for s in(-1,1)];eng(m,.42,.05,0,1.1);pipe(m,[(.12,.3,.2),(.14,.22,0),(.16,.28,-.3),(.19,.52,-.75)]);bars(m,(.88,.38),.3,.03,.1);q=Mdl();q.tube([(0,.45,.98,.03,.02),(0,.6,.86,.07,.03),(0,.64,.7,.075,.03),(0,.6,.55,.05,.02)],A,12);m.join(sm_(q,.01,2,300));m.box(0,1.03,-.96,.12,.03,.03,LR,.008);m.box(0,.72,-.93,.16,.1,.01,W,.002);fin('moto1',m);WH('moto1',2.05,.7,[(0,.7,.31,.13),(0,-.66,.32,.19)],'M')
    # чопер
    m=Mdl();q=Mdl();q.tube([(0,.88,.34,.07,.04),(0,.86,.18,.15,.1),(0,.8,-.02,.14,.1),(0,.72,-.18,.06,.05)],A,16);m.join(sm_(q));q=Mdl();q.tube([(0,.36,-1.08,.09,.02),(0,.58,-1.02,.11,.03),(0,.71,-.8,.11,.035),(0,.7,-.6,.1,.035),(0,.6,-.42,.08,.03)],A,14);m.join(sm_(q));m.tube([(0,.72,-.12,.1,.04),(0,.67,-.3,.18,.05),(0,.7,-.5,.16,.05),(0,.8,-.58,.1,.04)],LTH,14);m.tube([(0,.79,-.6,.1,.04),(0,.79,-.85,.09,.035)],LTH,12);fork(m,(.95,.48),(.33,.98),.11);eng(m,.42,-.02,1,1.15);m.tube([(0,.86,.44,.028),(0,.7,.1,.03),(0,.62,-.3,.03),(0,.36,-.68,.03)],BL,8);m.tube([(0,.84,.46,.03),(0,.4,.3,.03),(0,.26,.1,.03),(0,.26,-.4,.03),(0,.33,-.68,.03)],BL,8);pipe(m,[(.12,.6,.1),(.19,.42,.18),(.2,.3,-.1),(.21,.3,-1.0)]);pipe(m,[(.12,.55,-.15),(.2,.42,-.12),(.21,.4,-.3),(.22,.4,-1.0)]);bars(m,(.98,.46),.42,.17,.24);m.lathe(0,.86,.55,[(.09,0),(.1,.06),(.09,.12)],CR,18,Matrix.Rotation(PI/2,4,'X'));m.lathe(0,.86,.6,[(.08,0),(.07,.085)],LF,16,Matrix.Rotation(PI/2,4,'X'));q=Mdl();q.tube([(0,.45,1.3,.05,.015),(0,.62,1.15,.075,.02),(0,.69,.97,.075,.02),(0,.62,.77,.06,.015)],A,12);m.join(sm_(q,.01,2,300));m.box(0,.6,-1.07,.1,.05,.04,LR,.012);[m.box(s*.24,.45,-.72,.13,.3,.45,LTH,.05,seg=2) for s in(-1,1)];fin('moto2',m);WH('moto2',2.45,.85,[(0,.98,.33,.12),(0,-.7,.32,.22)],'M')
    # ендуро
    m=Mdl();q=Mdl();q.tube([(0,.98,.32,.06,.05),(0,.98,.15,.12,.1),(0,.95,-.03,.09,.06)],A,14);m.join(sm_(q));[m.box(s*.13,.72,.25,.02,.32,.34,A,.01,rx=.3) for s in(-1,1)];m.tube([(0,1.02,.1,.07,.03),(0,1.0,-.2,.1,.035),(0,1.03,-.62,.08,.03)],LTH,12);m.tube([(0,1.0,-.55,.08,.015),(0,1.06,-.85,.075,.012),(0,1.07,-1.02,.05,.008)],A,10);m.tube([(0,.98,.95,.05,.01),(0,.95,.72,.075,.014),(0,.93,.45,.06,.012)],A,10);fork(m,(1.0,.4),(.36,.72));m.box(0,.98,.5,.2,.2,.05,A,.03,rx=-.3);m.box(0,1.02,.53,.12,.09,.04,LF,.02);eng(m,.5,.02,0);m.tube([(0,.98,.4,.03),(0,.7,-.02,.03),(0,.5,-.2,.03)],BL,8);[m.tube([(s*.1,.5,-.18,.035,.025),(s*.1,.36,-.68,.03,.02)],ST,8) for s in(-1,1)];m.tube([(0,.9,-.2,.02),(0,.98,-.7,.018)],BL,6);pipe(m,[(.08,.72,.1),(.14,.55,.2),(.15,.6,-.1),(.16,.92,-.75)],.025);bars(m,(1.03,.38),.4,.09,.08);m.box(0,1.02,-1.0,.1,.04,.03,LR,.01);m.tube([(.08,.62,-.3,.05),(.1,.8,-.38,.045)],C(0xd0a020,3),8);fin('moto3',m);WH('moto3',2.15,.8,[(0,.74,.36,.09),(0,-.7,.34,.12)],'M')
    # турист із кофрами
    m=Mdl();q=Mdl();q.tube([(0,1.0,.66,.08,.07),(0,.98,.5,.24,.2),(0,.86,.36,.27,.22),(0,.62,.3,.25,.18),(0,.42,.2,.18,.1)],A,18);m.join(sm_(q,.014));q=Mdl();q.tube([(0,.93,.28,.1,.05),(0,.94,.1,.17,.11),(0,.86,-.12,.1,.06)],A,16);m.join(sm_(q));m.tube([(0,.84,-.02,.12,.05),(0,.8,-.25,.2,.06),(0,.86,-.45,.18,.05),(0,.92,-.65,.17,.06)],LTH,14);[m.box(s*.31,.48,-.72,.2,.36,.55,A,.07,seg=3) for s in(-1,1)];m.box(0,.98,-.95,.48,.32,.4,A,.08,seg=3);m.pillow(0,1.02,-.74,.42,.26,.07,LTH);m.raw([(-.22,1.1,.56),(.22,1.1,.56),(.17,1.48,.36),(-.17,1.48,.36)],[(0,1,2,3),(3,2,1,0)],GLASS);m.ball(0,.95,.72,.12,.08,.04,LF,14);[m.ball(s*.17,.74,.55,.04,.04,.03,LA,10) for s in(-1,1)];fork(m,(.9,.45),(.33,.80),.11);eng(m,.42,.02,1,1.3);pipe(m,[(.14,.4,.2),(.2,.26,0),(.22,.27,-.4),(.24,.29,-1.05)]);pipe(m,[(-.14,.4,.2),(-.2,.26,0),(-.22,.27,-.4),(-.24,.29,-1.05)]);bars(m,(1.0,.4),.42,.12,.22);q=Mdl();q.tube([(0,.45,1.12,.05,.015),(0,.64,.98,.085,.025),(0,.69,.8,.085,.025),(0,.62,.6,.06,.015)],A,12);m.join(sm_(q,.01,2,300));[m.box(s*.2,1.1,-1.16,.08,.1,.02,LR,.01) for s in(-1,1)];m.tube([(0,.6,.1,.04),(0,.5,-.3,.05),(0,.35,-.7,.04)],BL,8);fin('moto4',m);WH('moto4',2.4,.9,[(0,.8,.33,.13),(0,-.76,.33,.17)],'M')
def wheels():wheel('wheelS',.7,5,0xb9bfc3);wheel('wheelR',.76,10,0x55595d,.12,split=0);wheel('wheelO',.6,6,0x3c4043,.17,lug=22,tw=.36);truckwheel();motowheel()
JOB=dict(w=wheels,c1=cars1,c2=cars2,c3=cars3,c4=cars4,t=trucks,m=lambda:(moto(),scooter(),boat()))
for j in sys.argv[2].split(','):JOB[j]()
save(sys.argv[1],'CARM')
