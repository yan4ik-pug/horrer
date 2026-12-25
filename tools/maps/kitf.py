"""castle in the mountains, part 1: towers, battlements, roofs, timber framing, trusses, windows, doors, trees in autumn"""
from kitu import *
from kitq import bar
from kitc import spruce
CST,CSD,CSL=hx('f3eee2'),hx('d6d0c2'),hx('fffaf0')
TIL=hx('ffffff');BEA=hx('76614e');BED=hx('5c4b3b');OAK=hx('f0e6d8');FER=hx('4a4a4c');GOL=hx('c9a24a')
PLC,PLO,PLR,PLG,PLB=hx('efe2c6'),hx('dfb37c'),hx('c98c6c'),hx('ccd0b2'),hx('b9c2c0')
def var(t,r,a=.08): return np.asarray(t)*(1+a*(2*r.random()-1))
def onr(g,L,R,a,y=0.,ry=0.):
    """puts a piece whose front is +z on a round wall"""
    g.join(L,mv(R*math.sin(a),y,R*math.cos(a),ry=a+ry))
def ringy(R,ys): return [(R,float(y)) for y in ys]
def loop_(h=1.25,cr=1,w=.52):
    """arrow loop: stone frame with a dark cross"""
    L=G();L.box(-w/2,w/2,-.12,h+.14,-.12,.045,'ashlar',CST*.98,.012,skip='k');q=hx('0e0d0b');L.quad((-.04,0,.058),(.04,0,.058),(.04,h,.058),(-.04,h,.058),'plain',q,n=(0,0,1))
    if cr: L.quad((-.15,h*.52,.058),(.15,h*.52,.058),(.15,h*.62,.058),(-.15,h*.62,.058),'plain',q,n=(0,0,1))
    return L
def cone_(R,h,y=0.,seed=0,l='rooft',t=TIL,n=22,over=.0,fin=1,flag=None):
    """pointed roof with a soft bend at the eaves, finial and pennant"""
    g=G();r=rnd(seed);P=[(R,y),(R*.80,y+h*.155),(R*.58,y+h*.37),(R*.36,y+h*.60),(R*.16,y+h*.82),(.05,y+h)];g.lathe([(a,b,var(t,r,.05)) for a,b in P],l,t,n);g.lathe([(max(R-.62,.1),y-.03),(R,y-.10)],'wood',BED*.8,n);g.lathe([(R,y-.10),(R+.02,y-.02),(R,y+.015)],'wood',BED,n)
    if fin:
        g.lathe([(.16,y+h*.93),(.13,y+h*.97),(.06,y+h),(.05,y+h+.16),(.12,y+h+.24),(.12,y+h+.32),(.03,y+h+.42),(.018,y+h+1.5),(0,y+h+1.52)],'metal',GOL*1.1,8,k=.5)
        if flag is not None: c,a=flag;c=hx(c);z=y+h+1.02;d=np.array([math.cos(a),0,math.sin(a)]);P=np.array([[np.array([0,z+.38*(v-.5)*(1-.80*u),0])+d*(.02+1.35*u)+np.array([-d[2],0,d[0]])*.10*math.sin(u*6.) for u in np.linspace(0,1,7)] for v in (0,.5,1)]);g.sheet(P,'cloth',c,two=True)
    return g
def rtow(R=3.2,H=10.,seed=0,roof=1,foot=.45,lo=-1.,flag='8c1f1c',n=22,hh=None,vis=(0,6.283),loops=((.2,4.),(2.2,4.4),(4.1,3.8),(1.2,7.),(3.3,7.2),(5.2,6.8))):
    """round tower: sloping foot, bands, corbels, parapet; roof 0 open top, 1 roof on a drum behind the battlements, 2 roof on the wall itself"""
    g=G();r=rnd(seed+400);t=var(CST,r,.03);yt=H-1.45 if roof!=2 else H;Y=[1.6]+list(np.linspace(1.6,yt,max(3,int((yt-1.6)/1.7)+1))[1:])
    g.lathe([(R+foot+.10,lo,t*.80),(R+foot,0,t*.86),(R+foot*.45,.85,t*.94),(R,1.62,t)],'castle',t,n);g.lathe([(R,1.6),(R+.07,1.62),(R+.09,1.72),(R+.05,1.80),(R,1.83)],'ashlar',CST,n);g.lathe([(R,y,t*(.96+.06*r.random())) for y in Y],'castle',t,n)
    for y in ((yt*.56,) if H>7 else ()): g.lathe([(R,y),(R+.09,y+.03),(R+.09,y+.17),(R,y+.22)],'ashlar',CST*.97,n)
    for a,y in loops:
        if y<yt-1.8: onr(g,loop_(1.2,1),R-.02,a,y)
    if roof==2:
        g.lathe([(R,H-.42),(R+.12,H-.34),(R+.12,H-.12),(R+.20,H-.06),(R+.20,H+.02),(R*.5,H+.02)],'ashlar',CST,n)
        m=int(6.283*R/.62)
        for i in range(m): L=G();L.box(-.055,.055,-.09,.07,-.35,.52,'wood',BED,skip='k');onr(g,L,R,6.283*i/m,H+.02)
        g.join(cone_(R+.62,hh or R*2.1,H+.10,seed,flag=(flag,1.1) if flag else None,n=n));return g
    # corbels and parapet
    m=max(10,int(6.283*R/.62));y1=H-.85
    for i in range(m): L=G();L.box(-.13,.13,y1-.58,y1-.30,-.05,.20,'ashlar',CST*(.9+.1*r.random()),.02,skip='kt');L.box(-.13,.13,y1-.30,y1,-.05,.42,'ashlar',CST*(.9+.1*r.random()),.02,skip='kt');onr(g,L,R,6.283*(i+.5)/m)
    Ro,Ri=R+.46,R+.04;g.lathe([(R,y1,t*.6),(Ro,y1,t*.7)],'castle',t,n);g.lathe([(Ro,y1,t*.95),(Ro,H,t)],'castle',t,n);g.lathe([(Ro,H),(Ri,H)],'ashlar',CST,n);g.lathe([(Ri,H,t*.9),(Ri,y1+.12,t*.7)][::1],'castle',t,n);g.lathe([(Ri,y1+.12),(0,y1+.12)],'cobble',W*.9,n)
    m=max(7,round(6.283*Ro/1.62));w=2*Ro*math.sin(6.283/m*.29)
    for i in range(m): L=G();L.box(-w/2,w/2,0,.80,-.40,.0,'castle',t*(.94+.08*r.random()),.02,skip='b');L.box(-w/2-.05,w/2+.05,.80,.92,-.46,.06,'ashlar',CST*1.02,.02);onr(g,L,Ro-.005,6.283*(i+.5)/m,H)
    if roof==1:
        Rd=R-.45;hd=2.3;g.lathe([(Rd,y1+.1),(Rd,H+hd-1.0)],'plaster',PLC*.96,n);k=max(6,int(6.283*Rd/1.5))
        for i in range(k): L=G();L.box(-.08,.08,0,hd-.15,-.02,.05,'wood',BEA*(.9+.2*r.random()),skip='ktb');onr(g,L,Rd,6.283*i/k,y1+.1)
        for y in (y1+.95,H+hd-1.16): g.lathe([(Rd,y),(Rd+.06,y),(Rd+.06,y+.15),(Rd,y+.15)],'wood',BEA,n)
        for i in range(0,k,2): L=G();L.box(-.36,.36,0,.62,-.02,.035,'wood',BEA*.9,skip='k');L.quad((-.28,.08,.037),(.28,.08,.037),(.28,.54,.037),(-.28,.54,.037),'plain',GLS*.8,n=(0,0,1),k=.7);L.box(-.02,.02,.08,.54,.03,.05,'wood',BEA,skip='ktb');onr(g,L,Rd,6.283*(i+.5)/k,y1+1.22)
        g.join(cone_(Rd+.72,hh or R*2.0,H+hd-1.0,seed,flag=(flag,1.1) if flag else None,n=n))
    else:
        g.tube([(0,y1,0),(0,H+4.6,0)],[.07,.04],'wood',BEA,6)
        if flag: c=hx(flag);P=np.array([[(.05+1.9*u,H+4.4-.95*v*(1-.35*u)-.12*u,.16*math.sin(u*5+v)) for u in np.linspace(0,1,8)] for v in (0,.5,1)]);g.sheet(P,'cloth',c,two=True)
    return g
# ------------------------------------------------------------- battlements on walls: front face z=0, the wall lies at z<0, y=0 its top
def cren(L=3.4,seed=0,d=.46,low=.98,hi=.86,band=1,lp=1):
    """parapet with merlons; people stand behind it at z<-d"""
    g=G();r=rnd(seed+11);n=max(1,round(L/1.70));p=L/n;t=var(CST,r,.04);g.box(-L/2,L/2,-.02,low,-d,0,'castle',t,skip='b')
    for i in range(n):
        x=-L/2+p*(i+.5);w=.98/2*p/1.70
        g.box(x-w,x+w,low,low+hi,-d,0,'castle',var(CST,r,.07),.0,skip='b');g.box(x-w-.05,x+w+.05,low+hi,low+hi+.12,-d-.06,.07,'ashlar',var(CST,r,.05)*1.02,.02)
        if lp: g.quad(*[(x+a,low+b,.014) for a,b in ((-.035,-.42),(.035,-.42),(.035,.46),(-.035,.46))],'plain',hx('0e0d0b'),n=(0,0,1));g.quad(*[(x+a,low+b,.014) for a,b in ((-.12,.02),(.12,.02),(.12,.10),(-.12,.10))],'plain',hx('0e0d0b'),n=(0,0,1))
    for i in range(n+1):
        x0,x1=max(-L/2,-L/2+p*(i-.5)+.98/2*p/1.7),min(L/2,-L/2+p*(i+.5)-.98/2*p/1.7)
        if x1-x0>.05: g.box(x0,x1,low,low+.06,-d-.04,.05,'ashlar',var(CST,r,.05),.012,skip='b')
    if band: g.box(-L/2,L/2,-.24,-.06,-.02,.085,'ashlar',CST*.96,.015,skip='k'+('' if band==2 else 'lr'))
    return g
def crenc(L,d=.46,low=.98,hi=.86):
    """bodies of the parapet: (x,z,hx,hz,y0,y1)"""
    n=max(1,round(L/1.70));p=L/n;w=.98/2*p/1.70;return [(0,-d/2,L/2,d/2,0,low)]+[(-L/2+p*(i+.5),-d/2,w,d/2,low,low+hi+.12) for i in range(n)]
def corbt(L=3.,seed=0,h=.5,d=.34):
    """row of corbels with small arches under a parapet; hangs down from y=0"""
    g=G();r=rnd(seed);n=max(2,round(L/.66));p=L/n;g.box(-L/2,L/2,-.16,0,-.02,d,'ashlar',CST,.012,skip='klr')
    for i in range(n+1):
        x=-L/2+p*i;a,b=max(-L/2,x-.11),min(L/2,x+.11);g.box(a,b,-h,-h*.55,-.02,d*.5,'ashlar',var(CST,r)*.95,.0,skip='kt');g.box(a,b,-h*.55,-.16,-.02,d*.92,'ashlar',var(CST,r)*.95,.0,skip='kt')
    return g
def hoard(L=4.,seed=0,h=2.35,d=1.5):
    """covered wooden gallery that hangs on top of a wall; y=0 the floor of the gallery, z=0 the face of the wall, it sticks out to +d"""
    g=G();r=rnd(seed+21);n=max(2,round(L/1.3))
    for i in range(n+1):
        x=-L/2+.09+(L-.18)*i/n;bar(g,(x,-.12,-.3),(x,-.12,d+.12),.16,.20,'wood',BED);bar(g,(x,-1.15,.02),(x,-.20,d-.25),.12,.12,'wood',BED);bar(g,(x,0,d-.06),(x,h,d-.06),.12,.12,'wood',BEA);bar(g,(x,h+.62,-.5),(x,h-.06,d+.40),.10,.13,'wood',BED)
    for i in range(int(d/.20)): z=i*.20+.02;g.plank(-L/2,L/2,-.03,.0,z,z+.185,r,BEA*(.8+.3*r.random()))
    m=int(L/.19)
    for i in range(m):
        x=-L/2+L*i/m;y=1.0+.10*(r.random()-.5)*0;g.plank(x+.004,x+L/m-.004,-.25-.12*r.random(),1.02,d,d+.03,r,BEA*(.72+.4*r.random()))
        if i%6 not in (2,3): g.plank(x+.004,x+L/m-.004,1.50,h-.02,d,d+.03,r,BEA*(.72+.4*r.random()))
    for y in (1.0,1.46): g.box(-L/2,L/2,y,y+.09,d-.10,d+.045,'wood',BED,skip='')
    a,b=np.array([0,h+.80,-.62]),np.array([0,h-.02,d+.55]);k=max(2,int(L/1.4));X=np.linspace(-L/2-.08,L/2+.08,k+1);P=np.array([[(x,*(a*(1-v)+b*v)[1:]) for x in X] for v in (0,.5,1)]);uv=np.array([[(x,3-2.35*v) for x in X] for v in (0,.5,1)]);g.sheet(P,'rooft',TIL,uv=uv,flip=False,two=False);g.sheet(P-[0,.05,0],'wood',BED*.9,flip=True);g.box(-L/2-.08,L/2+.08,b[1]-.10,b[1]+.01,b[2]-.03,b[2]+.02,'wood',BED,skip='')
    return g
# ------------------------------------------------------------- tiled roofs: y=0 the top of the walls, w along x (ridge), d along z
def tslope(g,w,z0,y0,z1,y1,sg,t=TIL,r=None,hip0=0.,hip1=0.,l='rooft'):
    """one side of a roof from the eaves (z0,y0) to the ridge (z1,y1); sg = side of z"""
    L=math.hypot(z1-z0,y1-y0);a,b=max(2,round(w/1.6)),max(2,round(L/1.5));P=[];U=[];C=[]
    for j in range(b+1):
        v=j/b;e=.10*math.sin(math.pi*v)*(L/6.);x0,x1=-w/2+hip0*v,w/2-hip1*v;P.append([(x0+(x1-x0)*i/a,y0+(y1-y0)*v-e,sg*(z0+(z1-z0)*v)) for i in range(a+1)]);U.append([((x0+(x1-x0)*i/a)*sg,L*v) for i in range(a+1)]);C.append([np.asarray(t)*(.90+.14*(r.random() if r is not None else .5)) for i in range(a+1)])
    g.sheet(np.array(P),l,np.array(C),uv=np.array(U),flip=sg<0)
def ridge_(g,w,y,z=0.,t=TIL,x0=None,rot=0):
    """round tiles on the ridge"""
    n=max(1,round(w/.38));a=np.linspace(-1.75,1.75,6);L=G()
    for i in range(n):
        x=-w/2+w*i/n;P=np.array([[(xx,.15*math.cos(q)*k-.05,.17*math.sin(q)*k) for q in a] for xx,k in ((x,1.10),(x+w/n+.015,.94))]);L.sheet(P,'rooft',np.asarray(t)*(.86+.10*((i*7)%3)),uv=np.array([[(q*.17,v) for q in a] for v in (.02,.20)]),flip=False)
    g.join(L,mv(0,y,z))
def roofg(w=8.,d=6.,h=4.2,ov=.55,oe=.45,seed=0,t=TIL,hip=0.,raf=1,y0=None):
    """gable roof of red tiles with boards at the ends, rafters and ridge; ov = over the long walls, oe = over the ends, hip = cut ends"""
    g=G();r=rnd(seed+31);s=h/(d/2);yb=-ov*s;zb=d/2+ov;W_=w+2*oe;N=np.array([s,1.]);N=N/np.linalg.norm(N);e=.14
    for sg in (1,-1):
        tslope(g,W_,zb,yb+e,0,h+e,sg,t,r,hip,hip)
        k=max(2,int(W_/1.6));X=np.linspace(-W_/2,W_/2,k+1);x2=np.linspace(-W_/2+hip,W_/2-hip,k+1);P=np.array([[(x,yb-.02,sg*(zb-.02)) for x in X],[(x,h-.02,0) for x in x2]]);g.sheet(P,'wood',BED*.72,flip=sg>0)
        g.quad(*([(-W_/2,yb-.02,sg*(zb-.02)),(W_/2,yb-.02,sg*(zb-.02)),(W_/2,yb+e,sg*zb),(-W_/2,yb+e,sg*zb)] if sg>0 else [(W_/2,yb-.02,sg*(zb-.02)),(-W_/2,yb-.02,sg*(zb-.02)),(-W_/2,yb+e,sg*zb),(W_/2,yb+e,sg*zb)]),'wood',BED)
        if raf:
            m=max(2,round(W_/.95))
            for i in range(m+1): x=-W_/2+.12+(W_-.24)*i/m;bar(g,(x,yb-.07+.06*s,sg*(zb-.08)),(x,yb-.10+(ov+.05)*s,sg*(zb-ov-.05)),.10,.12,'wood',BEA*.9)
        for x in (-1,1): # board along the end
            if hip<=0: a,b=np.array([x*(W_/2-.02),yb+.02,sg*zb]),np.array([x*(W_/2-.02),h+.02,0]);bar(g,a,b,.05,.24,'wood',BEA*1.05,n=2)
    ridge_(g,W_-2*hip,h+e+.03,t=t)
    if hip>0:
        for x in (-1,1):
            P=[(x*W_/2,yb+e,x*zb),(x*W_/2,yb+e,-x*zb),(x*(W_/2-hip),h+e,0)];n_=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0]));n_=n_/np.linalg.norm(n_);g.add(P,np.tile(n_,(3,1)),[(p[2]*-x,math.hypot(p[1]-yb,W_/2-abs(p[0]))) for p in P],[(0,1,2)],'rooft',t)
            for sg in (1,-1): a,b=np.array([x*W_/2,yb+e+.03,sg*zb]),np.array([x*(W_/2-hip),h+e+.05,0]);g.tube([a,b],.11,'rooft',np.asarray(t)*.9,5)
    return g
def gabt(d=6.,h=4.2,seed=0,kind=0,t=PLC,wn=1,th=.24):
    """gable wall with timber framing: triangle over a wall of the width d, its outer side is +z, y=0 the top of the wall"""
    g=G();r=rnd(seed+41);V=[(-d/2,0,0),(d/2,0,0),(0,h,0)];g.add(V,np.tile([0,0,1.],(3,1)),[(v[0],v[1]) for v in V],[(0,1,2)],'plaster',np.asarray(t));g.add([(x,y,-th) for x,y,_ in V],np.tile([0,0,-1.],(3,1)),[(v[0],v[1]) for v in V],[(0,2,1)],'plaster',np.asarray(t)*.8)
    B=lambda a,b,w=.17,c=None:bar(g,(*a,.02),(*b,.02),.08,w,'wood',var(BEA,r,.10) if c is None else c,up=(0,0,1) if 0 else (-(b[1]-a[1]),b[0]-a[0],0) if abs(b[1]-a[1])>1e-6 or 1 else (0,1,0))
    f=lambda y:d/2*(1-y/h);B((-d/2,.09),(d/2,.09),.20);n=1+(h>3.)+(h>5.2);Y=[h*(i+1)/(n+1.35) for i in range(n)]
    for y in Y: B((-f(y),y),(f(y),y))
    for sg in (1,-1): B((sg*(d/2-.10),0),(0,h-.12),.18)
    Y=[.09]+Y
    for i,(a,b) in enumerate(zip(Y,Y[1:]+[h-.35])):
        w=f(b)-.12;k=max(1,round(2*w/1.25));X=[-w+2*w*j/k for j in range(k+1)] if w>.4 else [0]
        for x in X:
            if not(wn and i==0 and abs(x)<.1): B((x,a),(x,b),.14)
        if i==0:
            for sg in (1,-1): x0=sg*(f(b)-.16);B((x0,a+.05),(sg*min(d/2-.35,abs(x0)+.62*(b-a)),a+.05+.02),.12) if 0 else B((sg*(w*.52),a),(sg*w*.98,b),.13)
    if wn:
        y=Y[0]+.38;L=G();L.box(-.52,.52,-.08,1.12,-.05,.06,'wood',BED,skip='k');L.quad((-.42,.02,.063),(.42,.02,.063),(.42,1.02,.063),(-.42,1.02,.063),'atl',W*.95,uv=atl('lead',0,.02,1,.60),n=(0,0,1),k=.6);L.box(-.025,.025,0,1.04,.055,.085,'wood',BEA,skip='ktb');L.box(-.60,.60,-.16,-.08,-.02,.13,'wood',BEA,skip='k');g.join(L,mv(0,y,.02))
    return g
def house(w=8.,d=6.,h=4.2,seed=0,t=PLC,ov=.55,oe=.45,chim=1,dorm=0,gab=3,ends=0):
    """roof with both gables, chimney and dormers; gab: 1 = gable at +x, 2 = at -x; ends: stone gables"""
    g=G();r=rnd(seed+51);g.join(roofg(w,d,h,ov,oe,seed))
    for k,x,a in ((1,w/2,math.pi/2),(2,-w/2,-math.pi/2)):
        if gab&k: g.join(gabt(d,h,seed+k,0,t),mv(x,0,0,ry=a))
    if chim: x=(r.random()-.5)*w*.5;z=d*.17*(1 if r.random()<.5 else -1);g.join(chimn(h*.62+1.5,seed),mv(x,h*.38,z))
    for i in range(dorm): x=-w/2+w*(i+.5)/dorm+(.2*(r.random()-.5));[g.join(dormer(seed+i,t,s_=h/(d/2)),mv(x,h*.22,sg*(d/2*(1-.22)),ry=0 if sg>0 else math.pi)) for sg in (1,-1)]
    return g
def chimn(h=2.6,seed=0,w=.62,d=.50):
    """brick chimney with a cap"""
    g=G();r=rnd(seed+5);g.box(-w/2,w/2,-.6,h,-d/2,d/2,'rubble',hx('e8b49c'),.02,skip='b');g.box(-w/2-.07,w/2+.07,h-.36,h-.24,-d/2-.07,d/2+.07,'rubble',hx('d8a48c'),.015);g.box(-w/2-.10,w/2+.10,h,h+.12,-d/2-.10,d/2+.10,'ashlar',CSD,.02)
    for x in (-w*.24,w*.24): g.lathe([(.12,h+.12),(.10,h+.52),(.12,h+.54),(.08,h+.545)],'rooft',W*.85,8,c=(x,0));g.lathe([(.08,h+.50),(0,h+.50)],'plain',hx('0c0a09'),8,c=(x,0))
    return g
def dormer(seed=0,t=PLC,w=1.15,s_=1.4):
    """small window with its own roof on a slope of the slope s_; the front is +z"""
    g=G();h=1.25;L=h/s_+.55;g.box(-w/2,w/2,-.35,h-.18,-.02-L*1.0,0,'plaster',np.asarray(t)*.97,skip='kb');z=.0
    for x in (-w/2+.06,w/2-.06): g.box(x-.07,x+.07,-.35,h-.18,-.05,.05,'wood',BEA,skip='kb')
    g.box(-w/2,w/2,-.12,.02,-.05,.07,'wood',BEA,skip='k');g.box(-w/2,w/2,h-.30,h-.16,-.05,.06,'wood',BEA,skip='k');g.quad((-w/2+.13,.02,.02),(w/2-.13,.02,.02),(w/2-.13,h-.30,.02),(-w/2+.13,h-.30,.02),'atl',W*.95,uv=atl('lead',0,.02,1,.50),n=(0,0,1),k=.6);g.box(-.022,.022,.02,h-.3,.01,.045,'wood',BEA,skip='ktb')
    H=.62;yy=h-.18
    for sg in (1,-1):
        P=np.array([[(sg*(w/2+.22),yy-.22,.26),(0,yy+H,.26)],[(sg*(w/2+.22),yy-.22,-L-.1),(0,yy+H,-L-.55)]]);g.sheet(P,'rooft',TIL*.96,uv=np.array([[(0,0),(0,1.1)],[(L+.4,0),(L+.8,1.1)]]),flip=sg<0,two=True)
        bar(g,(sg*(w/2+.20),yy-.22,.25),(0,yy+H-.02,.25),.05,.12,'wood',BEA)
    V=[(-w/2,yy,.0),(w/2,yy,.0),(0,yy+H*.95,.0)];g.add(V,np.tile([0,0,1.],(3,1)),[(v[0],v[1]) for v in V],[(0,1,2)],'plaster',np.asarray(t)*.95);return g
# ------------------------------------------------------------- timber parts of facades (wall face z=0)
def brace(w=1.2,h=2.4,kind=0,seed=0):
    """slanting beams in a field of a timber wall"""
    g=G();r=rnd(seed+61);B=lambda a,b,q=.13:bar(g,(*a,.012),(*b,.012),.075,q,'wood',var(BEA,r,.12),up=(-(b[1]-a[1]),b[0]-a[0],0));x=w/2
    if kind==0: B((-x,0),(x,h))
    elif kind==1: B((x,0),(-x,h))
    elif kind==2: B((-x,0),(x,h));B((x,0),(-x,h))
    elif kind==3: B((-x,h*.5),(0,0));B((x,h*.5),(0,0));B((-x,h*.5),(0,h));B((x,h*.5),(0,h))
    else: B((-x,h*.02),(-x*.05,h*.52));B((x,h*.02),(x*.05,h*.52));B((-x,h*.50),(x,h*.50),.12)
    return g
def flbox(w=1.1,seed=0):
    """box with flowers under a window"""
    g=G();r=rnd(seed);g.box(-w/2,w/2,-.20,0,0,.22,'wood',BEA*1.1,.01,skip='k');u=atl('gera')
    for i in range(max(2,round(w/.34))):
        x=-w/2+.10+(w-.2)*(i+.5)/max(2,round(w/.34));a=(r.random()-.5)*.8;h=.27+.08*r.random();d=np.array([math.cos(a),0,math.sin(a)])*.27;p=np.array([x,-.03,.11]);t=W*(.85+.3*r.random());g.quad(p-d,p+d,p+d+[0,h,.05],p-d+[0,h,.05],'atl',t,uv=u,n=(0,.6,.8),k=2.);g.quad(p+d,p-d,p-d+[0,h,.05],p+d+[0,h,.05],'atl',t*.9,uv=u,n=(0,.6,.8),k=2.)
    return g
def winT(w=.95,h=1.25,d=.16,seed=0,shut=1,fb=1,col=None,wt=PLC,wl='plaster',lit=0):
    """window of a town house: small panes in lead, wooden frame, shutters with hearts, flower box"""
    g=G();r=rnd(seed+71);c=np.asarray(col) if col is not None else BEA;reveal(g,w,h,d,wt,wl);z=-d+.02
    for x0,x1,y0,y1 in ((-w/2,-w/2+.07,0,h),(w/2-.07,w/2,0,h),(-w/2,w/2,0,.07),(-w/2,w/2,h-.07,h),(-.03,.03,.07,h-.07),(-w/2+.07,w/2-.07,h*.62,h*.62+.05)): g.box(x0,x1,y0,y1,z,z+.055,'wood',BEA*.95,skip='k')
    g.quad((-w/2,0,z+.02),(w/2,0,z+.02),(w/2,h,z+.02),(-w/2,h,z+.02),'atl',(W*(1.25 if lit else .85)),uv=atl('lead',0,.02,1,.64),n=(0,0,1),k=-1. if lit else .7)
    for x0,x1,y0,y1 in ((-w/2-.13,-w/2,-.02,h+.02),(w/2,w/2+.13,-.02,h+.02)): g.box(x0,x1,y0,y1,-.02,.05,'wood',BEA,skip='ktb')
    g.box(-w/2-.20,w/2+.20,h,h+.15,-.02,.07,'wood',BEA*1.05,.01,skip='k');g.box(-w/2-.20,w/2+.20,-.13,0,-.02,.11,'wood',BEA,.01,skip='k')
    if shut:
        for sg in (-1,1):
            a=(.10+.35*r.random())*(1 if r.random()<.75 else 3.2);L=G();m=3;q=w/2*.98
            for i in range(m): L.plank(q*i/m+.004,q*(i+1)/m-.004,.02,h-.02,.0,.028,r,c*(.9+.18*r.random()))
            for y in (h*.18,h*.80): L.box(.02,q-.02,y-.045,y+.045,.028,.046,'wood',c*.82,skip='k')
            L.box(q*.44,q*.56,h*.52,h*.60,.0285,.0295,'plain',hx('120e0a'),skip='kltrb');g.join(L,np.concatenate([np.array([[sg*math.cos(a),0,-sg*math.sin(a)*0],[0,1,0],[math.sin(a),0,1]]) if 0 else mv(0,0,0)[:,:3],[[0],[0],[0]]],1) if 0 else (mv(w/2+.13,0,.055,ry=-a) if sg>0 else mv(-w/2-.13,0,.055,ry=a,s=(-1,1,1))))
    if fb: g.join(flbox(w+.12,seed),mv(0,-.10,.10))
    return g
def winL(w=1.3,h=3.4,d=.36,seed=0,k='lead',lit=0,wt=CST,wl='castle',tr=1):
    """tall stone window with a round top"""
    g=G();ar=w/2*.98;hd=h-ar;xs,ys=arcpts(w,hd,ar,12,.0);z=-d+.02;W2=w/2
    for x,n in ((-W2,1),(W2,-1)): g.quad(*([(x,0,0),(x,0,-d),(x,hd,-d),(x,hd,0)] if n<0 else [(x,0,-d),(x,0,0),(x,hd,0),(x,hd,-d)]),wl,np.asarray(wt)*.92,n=(n,0,0))
    g.quad((-W2,0,0),(W2,0,0),(W2,0,-d),(-W2,0,-d),'ashlar',CST,n=(0,1,0));intrados(g,w,hd,ar,-d,0,wl,np.asarray(wt)*.90,12,.0);spandrel(g,w,hd,ar,h,0,wl,wt,12,.0)
    u=atl(k);x0,x1=u[:,0].min(),u[:,0].max();y0,y1=u[:,1].min(),u[:,1].max();fy=lambda y:y0+(y1-y0)*(.731*y/hd if y<=hd else .731+.269*(y-hd)/ar);fx=lambda x:x0+(x1-x0)*(x/w+.5);m=4
    P=np.array([[(-W2+w*i/m,hd*j/3,z) for i in range(m+1)] for j in range(4)]);tt=W*(1.5 if lit else .95);kk=-1. if lit else .6;g.sheet(P,'atl',tt,uv=np.array([[(fx(p[0]),fy(p[1])) for p in q] for q in P]),flip=False,k=kk)
    for i in range(len(xs)-1): Q=[(xs[i],hd,z),(xs[i+1],hd,z),(xs[i+1],ys[i+1],z),(xs[i],ys[i],z)];g.quad(*Q,'atl',tt,uv=[(fx(p[0]),fy(p[1])) for p in Q],n=(0,0,1),k=kk)
    if tr: # stone bars
        for x in ((0,) if w<1.5 else (-w/6,w/6)): g.box(x-.05,x+.05,0,hd+ar*.55,z,z+.13,'ashlar',CST,.012,skip='kb')
        g.lathe([(ar*.32,-.05),(ar*.44,-.05),(ar*.44,.05),(ar*.32,.05),(ar*.32,-.05)],'ashlar',CST,12) if 0 else None
        P=[(ar*.36*math.cos(a),hd+ar*.40+ar*.36*math.sin(a),z+.07) for a in np.linspace(0,6.283,13)];g.tube(P,.05,'ashlar',CST,4)
        for y in (hd*.36,hd*.72): g.box(-W2,W2,y-.02,y+.02,z,z+.05,'metal',FER,skip='klr')
    voussoir(g,w,hd,ar,0,.07,.24,11,.0,'ashlar',CST,legs=hd,seed=seed);g.box(-W2-.30,W2+.30,-.20,0,-.04,.16,'ashlar',CST*.98,.02,skip='k');return g
def rosew(R=1.5,d=.4,seed=0,lit=0):
    """round window of coloured glass; y=0 is its middle"""
    g=G();n=24;a=np.linspace(0,6.283,n+1);u=atl('rose');cx,cy=u[:,0].mean(),u[:,1].mean();ru,rv=(u[:,0].max()-u[:,0].min())/2*.985,(u[:,1].max()-u[:,1].min())/2*.985;z=-d+.02;V=[(0,0,z)]+[(R*math.cos(q),R*math.sin(q),z) for q in a[:-1]];g.add(V,np.tile([0,0,1.],(n+1,1)),[(cx,cy)]+[(cx+ru*math.cos(q),cy+rv*math.sin(q)) for q in a[:-1]],[(0,i+1,(i+1)%n+1) for i in range(n)],'atl',W*(1.6 if lit else 1.),k=-1. if lit else .5)
    L=G();L.lathe([(R,-d),(R,.0),(R+.10,.09),(R+.30,.09),(R+.34,.0)][::-1] if 0 else [(R+.36,-.02),(R+.32,.09),(R+.10,.09),(R,.0),(R,-d)],'ashlar',CST,n);g.join(L,mv(0,0,0,rx=math.pi/2) if 1 else None);return g
def doorT(w=1.2,h=2.3,d=.24,seed=0,col=None,wt=PLC,wl='plaster',arch=0.,two=0):
    """oak door with long iron hinges in a frame of beams or stones"""
    g=G();r=rnd(seed+81);c=OAK if col is None else np.asarray(col);reveal(g,w,h,d,wt,wl,top=arch==0);hd=h-arch;l='oak' if col is None else 'wood';z=-d+.02;g.quad((-w/2,0,z),(w/2,0,z),(w/2,hd,z),(-w/2,hd,z),l,c,uv=[(0,-w/2),(0,w/2),(hd,w/2),(hd,-w/2)],n=(0,0,1))
    if arch: xs,ys=arcpts(w,hd,arch,10,.0);[g.quad((xs[i],hd,z),(xs[i+1],hd,z),(xs[i+1],ys[i+1],z),(xs[i],ys[i],z),l,c,uv=[(hd,xs[i]),(hd,xs[i+1]),(ys[i+1],xs[i+1]),(ys[i],xs[i])],n=(0,0,1)) for i in range(10)];spandrel(g,w,hd,arch,h,0,wl,wt,10,.0);intrados(g,w,hd,arch,-d,0,wl,np.asarray(wt)*.92,10,.0);voussoir(g,w,hd,arch,0,.07,.24,9,.0,'ashlar',CST,legs=hd,seed=seed)
    else:
        for sg in (-1,1): g.box(*sorted((sg*w/2,sg*(w/2+.17))),0,h+.02,-.03,.07,'wood',BEA,.012,skip='kb')
        g.box(-w/2-.26,w/2+.26,h,h+.20,-.03,.09,'wood',BEA*1.05,.012,skip='k')
    for y in (.38,hd*.80):
        for sg in ((1,) if not two else (1,-1)): g.box(*sorted((-sg*w/2,-sg*w/2+sg*w*(.72 if not two else .38))),y-.03,y+.03,z,z+.018,'metal',FER,skip='kb')
    L=G();L.lathe([(.052,-.014),(.075,-.014),(.075,.014),(.052,.014),(.052,-.014)],'metal',FER*1.3,10,k=.3);g.join(L,mv(w*.30 if not two else .10,1.02,z+.035,rx=math.pi/2));g.box((w*.30 if not two else .10)-.03,(w*.30 if not two else .10)+.03,1.05,1.12,z,z+.04,'metal',FER,skip='k');g.box(-w/2-.15,w/2+.15,-.02,.10,-.05,.34,'ashlar',CSD,.02,skip='kb');return g
# ------------------------------------------------------------- inside: trusses, posts, arches
def truss(L=20.,h=7.,seed=0,dn=2.6,cor=1,w=.40):
    """timber truss of a great hall: tie beam, rafters, king post, curved braces on stone corbels; y=0 the top of the walls"""
    g=G();r=rnd(seed+91);X=L/2;B=lambda a,b,ww=w,hh=w*1.15,c=None:bar(g,(*a,0),(*b,0),ww,hh,'wood',var(BEA,r,.08) if c is None else c,n=max(1,int(math.dist(a,b)/2.2)),up=(0,1,0) if abs(b[0]-a[0])>.05 else (1,0,0))
    B((-X,.10),(X,.10),w,.36);f=lambda y:X*(1-y/h)
    for sg in (1,-1): B((sg*(X-.05),.10),(0,h-.25));B((sg*(X-.16),-dn),(sg*(X-.16),0),w*.9,w*.9)
    B((0,.2),(0,h-.4),w*.9,w*.9);y=h*.52;B((-f(y)+.15,y),(f(y)-.15,y),w*.8,w*.9)
    for sg in (1,-1):
        B((0,h*.17),(sg*f(h*.5)*.92,h*.50),w*.62,w*.7);B((sg*X*.52,.25),(sg*X*.52,h*.48-.12),w*.7,w*.7)
        P=[(sg*(X-.20-2.5*(1-math.cos(q))),-dn*.92+(dn*.92-.06)*math.sin(q)) for q in np.linspace(0,1.5708,7)]
        for a,b in zip(P[:-1],P[1:]): B(a,b,w*.66,w*.9)
        if cor: L_=G();L_.box(-.24,.24,-.30,0,-.24,.24,'ashlar',CST,.02);L_.box(-.17,.17,-.52,-.30,-.18,.18,'ashlar',CST*.96,.02,skip='t');g.join(L_,mv(sg*(X-.20),-dn,0))
    return g
def ceilw(w=20.,d=30.,h=7.,seed=0,n=5):
    """inner side of a big timber roof: boards and purlins; ridge along z"""
    g=G();r=rnd(seed+95)
    for sg in (1,-1):
        a,b=max(4,round(d/2.)),5;P=np.array([[(sg*w/2*(1-j/b),h*j/b,-d/2+d*i/a) for i in range(a+1)] for j in range(b+1)]);L=math.hypot(w/2,h);C=np.array([[BED*(.80+.24*r.random()) for i in range(a+1)] for j in range(b+1)]);g.sheet(P,'wood',C,uv=np.array([[(-d/2+d*i/a,L*j/b) for i in range(a+1)] for j in range(b+1)]),flip=sg<0)
        for t in (.02,.36,.70): p=np.array([sg*w/2*(1-t),h*t-.12]);bar(g,(p[0],p[1],-d/2),(p[0],p[1],d/2),.22,.22,'wood',BEA,n=max(1,int(d/3)))
    return g
def postw(h=3.,w=.26,seed=0,br=.7,base=1):
    """oak post with two braces, carries a beam along x"""
    g=G();r=rnd(seed);g.box(-w/2,w/2,.18 if base else 0,h,-w/2,w/2,'wood',var(BEA,r),.02,skip='tb');base and g.box(-w/2-.09,w/2+.09,0,.20,-w/2-.09,w/2+.09,'ashlar',CSD,.025,skip='b')
    for sg in (1,-1):
        if br: bar(g,(sg*w*.4,h-br-.1,0),(sg*(br+w*.4),h-.03,0),.13,.14,'wood',var(BEA,r))
    return g
def garch(w=2.4,h=2.9,top=3.6,th=.55,seed=0,pt=.35,col=1):
    """one bay of a stone arcade, open; half a column at each end; the arch stands along x"""
    g=G();r=rnd(seed);ar=min(w*.56,top-h*.62);hs=top-.42-ar;xs,ys=arcpts(w-.36,hs,ar,12,pt);X=w/2
    for sg in (1,-1):
        z=sg*th/2
        for i in range(12): Q=[(xs[i],ys[i],z),(xs[i+1],ys[i+1],z),(xs[i+1],top,z),(xs[i],top,z)];g.quad(*(Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]]),'castle',CST,n=(0,0,sg))
        for x0,x1 in ((-X,-X+.18),(X-.18,X)): Q=[(x0,hs,z),(x1,hs,z),(x1,top,z),(x0,top,z)];g.quad(*(Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]]),'castle',CST,n=(0,0,sg))
        voussoir(g,w-.36,hs,ar,z,.05*sg,.22,11,pt,'ashlar',CST,seed=seed) if sg>0 else None
        if sg<0: L=G();voussoir(L,w-.36,hs,ar,0,.05,.22,11,pt,'ashlar',CST,seed=seed);g.join(L,mv(0,0,z,ry=math.pi))
    intrados(g,w-.36,hs,ar,-th/2,th/2,'ashlar',CST*.94,12,pt);g.box(-X,X,top,top+.14,-th/2-.07,th/2+.07,'ashlar',CST,.02,skip='lrb');return g
def gcol(h=2.,R=.17,seed=0,th=.55,twin=0):
    """column of the arcade with base and leafy capital"""
    g=G()
    for z in ((0,) if not twin else (-.15,.15)): g.lathe([(R*1.30,.18),(R*1.32,.24),(R*1.06,.30),(R,.36),(R*.96,h*.6),(R*.94,h-.40),(R*1.10,h-.38),(R*1.0,h-.34),(R*1.25,h-.18),(R*1.62,h-.08)],'ashlar',CST,12,c=(0,z))
    a=.20+(.0 if not twin else .02);b=.20 if not twin else .34;g.box(-a-.06,a+.06,0,.18,-b-.06,b+.06,'ashlar',CSD,.02,skip='b');g.box(-a-.08,a+.08,h-.10,h+.02,-max(b,th/2)-.03,max(b,th/2)+.03,'ashlar',CST,.02,skip='t' if 0 else '');return g
def butt(h=5.,w=.8,d=1.0,seed=0):
    """buttress with steps"""
    g=G();r=rnd(seed)
    for y0,y1,q in ((0,h*.42,1.),(h*.42,h*.78,.72),(h*.78,h,.42)):
        z=d*q;g.box(-w/2,w/2,y0,y1,-.02,z,'castle',var(CST,r,.05),.02,skip='kbt');z2=d*(.72 if q==1. else .42 if q>.5 else .04);e=.30 if q>.5 else .34;Q=[(-w/2-.03,y1-.02,z+.05),(w/2+.03,y1-.02,z+.05),(w/2+.03,y1+e,z2),(-w/2-.03,y1+e,z2)];g.quad(*Q,'ashlar',CST*1.02)
        for sg in (1,-1): V=[(sg*(w/2+.03),y1-.02,z+.05),(sg*(w/2+.03),y1-.02,z2-.02),(sg*(w/2+.03),y1+e,z2)];g.add(V,np.tile([sg,0,0],(3,1)),[(v[2],v[1]) for v in V],[(0,1,2)],'ashlar',CST)
    g.box(-w/2-.08,w/2+.08,-.05,.30,-.02,d+.10,'ashlar',CSD,.03,skip='kb');return g
# ------------------------------------------------------------- trees
LEA=(('maple',hx('d8863a'),hx('bfa48c')),('birch',hx('d9b444'),hx('dcd8cc')),('oakg',hx('8c8a48'),hx('ab927c')),('maple',hx('b8562c'),hx('b0967e')))
def crownf(E,seed=0,cell='maple',sz=1.5,ct=W,dens=3.3,t=W,free=.26,cf=.80):
    """crown out of lumps: a core of the colour of the leaves, pictures of leaves outside, some stand out"""
    g=G();r=rnd(seed);u=atl(cell);ga=math.pi*(3-math.sqrt(5));E=[(np.asarray(c,float),np.asarray(q,float)) for c,q in E]
    for i,(c,q) in enumerate(E):
        m=trimesh.creation.icosphere(subdivisions=1,radius=1.);v=m.vertices;f=cf*(.92+.16*r.random(len(v)))[:,None];V=v*q*f+c;g.add(V,v,V[:,[0,2]]*.5+V[:,1:2]*.3,m.faces,'grass',np.asarray(ct)*(.62+.34*(v[:,1:2]*.5+.5)))
        a=4*math.pi*((q[0]*q[1])**1.6/3+(q[0]*q[2])**1.6/3+(q[1]*q[2])**1.6/3)**(1/1.6);n=max(6,int(a*dens/(sz*sz)))
        for k in range(n):
            y=1-(k+.5)/n*1.90;ro=math.sqrt(max(0,1-y*y));d=np.array([math.cos(k*ga+i)*ro,y,math.sin(k*ga+i)*ro])+r.normal(size=3)*.12;d/=np.linalg.norm(d);p=c+d*q*(.80+.18*r.random())
            if any(j!=i and (((p-c2)/q2)**2).sum()<.48 for j,(c2,q2) in enumerate(E)): continue
            nn=d/q;nn/=np.linalg.norm(nn);fr=r.random()<free;w=sz*(.78+.45*r.random());h=np.cross(nn,[.05,1,.02]);h/=np.linalg.norm(h)+1e-9;b=np.cross(nn,h)
            if fr: A,B=(h,nn) if r.random()<.5 else (b,nn);o=p+nn*w*.16
            else: z=r.random()*6.28;A,B=h*math.cos(z)+b*math.sin(z),b*math.cos(z)-h*math.sin(z);jj=r.normal(size=3)*.24;A=A+jj-A*(A@jj);A/=np.linalg.norm(A);B=B-A*(A@B);B/=np.linalg.norm(B);o=p+nn*w*.03
            P=[o-A*w/2-B*w/2,o+A*w/2-B*w/2,o+A*w/2+B*w/2,o-A*w/2+B*w/2];n_=nn*.9+np.array([0,.45,0]);n_/=np.linalg.norm(n_);tt=np.asarray(t)*(.66+.34*(y*.5+.5)+.20*r.random());N=np.cross(P[1]-P[0],P[2]-P[0])
            for F in ([(0,1,2),(0,2,3)],[(0,2,1),(0,3,2)]) if fr else ([(0,1,2),(0,2,3)] if N@nn>0 else [(0,2,1),(0,3,2)],): g.add(P,np.tile(n_,(4,1)),u,F,'atl',tt,k=2.)
    return g
def barkf(g,P,a,b,n=8,t=W,flare=.5,seed=0,ku=5.,kv=1.05,m=None):
    """trunk or branch with bark: the picture of rock pressed together round the trunk; flare = wide foot with roots"""
    P=np.asarray(P,float);k=len(P);m=m or max(4,k*2+1);s=np.linspace(0,1,m);q=np.linspace(0,1,k);C=np.stack([np.interp(s,q,P[:,i]) for i in range(3)],1);R=a+(b-a)*s**.8;r=rnd(seed+7);ph=r.random()*6.28;ang=np.linspace(0,2*np.pi,n+1);X=[];U=[];L=0
    T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;u=np.cross(T[0],(0,0,1) if abs(T[0][2])<.9 else (1,0,0));u/=np.linalg.norm(u)
    for i in range(m):
        if i: L+=np.linalg.norm(C[i]-C[i-1])
        u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);f=1+flare*max(0,1-C[i][1]/.9)**2*(1+.5*np.cos(5*ang+ph)) if flare else 1.;rr=R[i]*f*(1+.05*np.cos(3*ang+ph+L*1.3))
        X.append(C[i]+(u[None]*np.cos(ang)[:,None]+w[None]*np.sin(ang)[:,None])*np.broadcast_to(rr,ang.shape)[:,None]);U.append(np.stack([np.full(n+1,L*kv+ph),ang*max(a,.05)*ku],1))
    g.sheet(np.array(X),'rock',t,uv=np.array(U),flip=False)
def autt(kind=0,seed=0,h=6.5,crown=2.2):
    """tree in autumn: 0 maple, 1 birch, 2 oak, 3 red maple; h = height of the middle of the crown"""
    g=G();r=rnd(seed+190);b=r.random()*6.28;k=.25+.35*r.random();ce,ct,tr=LEA[kind];bi=kind==1;hh=h*(1.08 if bi else .92);R=(.19,.13,.27,.19)[kind]*(h/6.5);tl='plaster' if bi else 'wood';cr=crown*(.74 if bi else 1.);cy=crown*(1.25 if bi else .86)
    P=[(0,-.25,0),(k*.10*math.cos(b),hh*.30,k*.10*math.sin(b)),(k*.5*math.cos(b),hh*.62,k*.5*math.sin(b)),(k*math.cos(b),hh,k*math.sin(b))];(limb(g,P,R*1.25,R*.36,7,tl,tr) if bi else barkf(g,P,R*1.15,R*.36,9,tr,.55,seed));o=np.array(P[-1])
    if bi:
        for i in range(9): y=hh*(.05+.075*i+.03*r.random());a=r.random()*6.28;L=G();q=R*1.15*(1-.6*y/hh);L.box(-.05,.05,-.012,.012,q*.75,q+.006,'plain',hx('2a2622'),skip='ktb');g.join(L,mv(np.interp(y,[p[1] for p in P],[p[0] for p in P]),y,np.interp(y,[p[1] for p in P],[p[2] for p in P]),ry=a))
    n=9 if not bi else 7;E=[(o+[0,.10*cy,0],(cr*.62,cy*.62,cr*.62))];ga=2.39996
    for i in range(n):
        y=.92-1.42*(i+.5)/n;ro=math.sqrt(max(0,1-y*y));a=b+ga*i+r.normal()*.2;f=.50+.12*r.random();e=o+np.array([math.cos(a)*ro*cr*f,y*cy*f+cy*.10,math.sin(a)*ro*cr*f]);w=cr*(.40+.13*r.random());E.append((e,(w,w*(1.05 if bi else .82),w)))
        if y<.35: q=np.array(P[2])*(.35+.3*r.random())+o*.4;q[1]=min(q[1],e[1]-.2);(limb(g,[q,(q+e)/2+[0,.10,0],e],R*.36,.02,5,tl,tr) if bi else barkf(g,[q,(q+e)/2+[0,.10,0],e],R*.36,.02,5,tr,0,seed+i,m=3))
    g.join(crownf(E,seed*17+kind,ce,1.30*(crown/2.2)**.6,ct));return g
def bushf(seed=0,s=1.,kind=0):
    """bush in autumn"""
    r=rnd(seed+8);ce,ct,_=LEA[kind] if kind<4 else ('ivy',hx('5a7a34'),0);a=seed*1.7;E=[((0,.40*s,0),(.56*s,.44*s,.54*s)),((.42*s*math.cos(a),.30*s,.40*s*math.sin(a)),(.40*s,.34*s,.40*s)),((-.38*s*math.cos(a+.6),.26*s,-.36*s*math.sin(a+.6)),(.36*s,.30*s,.36*s))];return crownf(E,seed*7+1,ce,.66*s,ct,3.6)
def framW(w=1.2,h=1.4,seed=0,col=None,shut=1):
    """oak frame with open shutters round an open window of a house, wall face z=0, front +z"""
    g=G();r=rnd(seed+171);c=np.asarray(col) if col is not None else BEA
    for sg in (-1,1): x0,x1=sorted((sg*w/2,sg*(w/2+.14)));g.box(x0,x1,-.02,h+.02,-.12,.055,'wood',var(BEA,r,.08),skip='tb')
    g.box(-w/2-.20,w/2+.20,h,h+.17,-.12,.075,'wood',BEA*1.05,.01,skip='');g.box(-w/2-.20,w/2+.20,-.14,0,-.14,.12,'wood',BEA,.01,skip='')
    if shut:
        for sg in (-1,1):
            a=(.10+.30*r.random())*(1 if r.random()<.8 else 2.6);L=G();m=3;q=w/2*.98
            for i in range(m): L.plank(q*i/m+.004,q*(i+1)/m-.004,.02,h-.02,.0,.028,r,c*(.9+.18*r.random()))
            for y in (h*.18,h*.80): L.box(.02,q-.02,y-.045,y+.045,.028,.046,'wood',c*.82,skip='k')
            L.quad((.004,.02,-.001),(.004,h-.02,-.001),(q-.004,h-.02,-.001),(q-.004,.02,-.001),'wood',c*.7,n=(0,0,-1));g.join(L,mv(w/2+.14,0,.06,ry=-a) if sg>0 else np.concatenate([mv(-w/2-.14,0,.06,ry=a)[:,:3]@np.diag([-1.,1,1]),[[-w/2-.14],[0],[.06]]],1))
    return g
def creepw(w=2.,h=2.2,seed=0,cell='creep',up=0):
    """red vine on a wall; hangs down from y=0, or climbs up to it (up=1): many turned bunches of leaves, no straight edge"""
    g=G();r=rnd(seed+3);u=atl(cell);n=max(2,round(w/.62));X=[]
    for i in range(n):
        x=(i+.5)/n*2-1;H=h*(1-.42*abs(x)**1.7)*(.80+.24*r.random());m=max(1,round(H/.95))
        for j in range(m): X.append((x*(w/2-.34)+r.normal()*.07,H*(j+.5)/m+r.normal()*.05,H/m,j,m))
    for k,(x,y,f,j,m) in enumerate(X):
        e=(1.08+.22*r.random());a=r.normal()*.20;b=.62*e;c=max(.62,f*.74)*e;t=W*(.80+.32*r.random());Y=-h+y if up else -y;z=.04+.05*r.random()+.012*(k%3);q=u if r.random()<.5 else u[[1,0,3,2]]
        if up: q=q[[3,2,1,0]]
        C,S_=math.cos(a),math.sin(a);P=[(x+p*C-v*S_,Y+p*S_+v*C,z+(.05 if (v<0)!=bool(up) else 0)) for p,v in ((-b,-c),(b,-c),(b,c),(-b,c))];P=[(p[0],min(p[1],.16) if not up else max(p[1],-h-.02),p[2]) for p in P]
        g.quad(*P,'atl',t,uv=q,n=(0,.25,.97),k=2.)
    return g
