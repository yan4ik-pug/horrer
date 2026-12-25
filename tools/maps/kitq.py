"""harbour, big things: cranes, ship, silos, tanks; industrial windows and doors; furniture of halls and offices"""
from kitp import *
WHT=hx('dcded9');GRN=hx('4c6a5c');SBL=hx('2f5d86');RST=hx('8a4a34');ORN=hx('c8662a');NAV=hx('22324a')
def bar(g,a,b,w=.1,h=None,l='metal',t=W,n=1,up=(0,1,0),cap=True,**k):
    """square beam between two places"""
    a,b=np.array(a,float),np.array(b,float);h=h or w;d=b-a;L=np.linalg.norm(d);d/=L;u=np.array(up,float)
    if abs(d@u)>.97: u=np.array((1.,0,0)) if abs(d[0])<.9 else np.array((0,0,1.))
    s=np.cross(d,u);s/=np.linalg.norm(s);u=np.cross(s,d);t=hx(t);C=[(s*w/2+u*h/2),(-s*w/2+u*h/2),(-s*w/2-u*h/2),(s*w/2-u*h/2)];nn=[u,-s,-u,s]
    for i in range(n):
        p,q=a+d*L*i/n,a+d*L*(i+1)/n
        for j in range(4):
            c0,c1=C[j],C[(j+1)%4];wd=w if j%2==0 else h;g.quad(p+c0,q+c0,q+c1,p+c1,l,t*(1. if j!=2 else .92),n=nn[j],uv=[(L*i/n,0),(L*(i+1)/n,0),(L*(i+1)/n,wd),(L*i/n,wd)],**k)
    if cap: g.quad(*[a+c for c in C],l,t*.95,n=-d,**k);g.quad(*[b+c for c in C],l,t*.95,n=d,**k)
def lattice(g,a,b,w0,w1,n,t,r=.05,up=(0,1,0),l='metal',main=1.5):
    """boom made of four tubes with diagonals"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;u=np.array(up,float);s=np.cross(d,u);s/=np.linalg.norm(s);u=np.cross(s,d);P=lambda f,j:a+d*L*f+(s*(1,-1,-1,1)[j]+u*(1,1,-1,-1)[j])*(w0+(w1-w0)*f)/2
    for j in range(4): g.tube([P(0,j),P(1,j)],r*main,l,t,4)
    for i in range(n):
        f0,f1=i/n,(i+1)/n
        for j in range(4): k=(j+1)%4;g.tube([P(f0,j),P(f1,k)] if (i+j)%2 else [P(f0,k),P(f1,j)],r*.8,l,t*.95,3)
# ---------------------------------------------------------------- walls
def winI(w=2.4,h=2.4,d=.22,c=None,wt=W,wl='brick',seed=0,lint=1):
    """steel window of a factory: many small panes"""
    g=G();r=rnd(seed);c=GRN if c is None else np.asarray(c);reveal(g,w,h,d,wt,wl,True,False);g.box(-w/2-.08,w/2+.08,-.13,0,-d,.08,'conc',CON,skip='k');nx,ny=max(1,round(w/1.3)),max(1,round(h/1.3));z=-d+.03
    if lint: g.box(-w/2-.2,w/2+.2,h,h+.24,-.04,.03,'conc',CON*.96,skip='k')
    for i in range(nx):
        for j in range(ny):
            x0,x1,y0,y1=-w/2+w*i/nx,-w/2+w*(i+1)/nx,h*j/ny,h*(j+1)/ny
            if seed%5==3 and i==nx//2 and j==ny-1:
                q=.42;dy=(y1-y0)*(1-math.cos(q));dz=(y1-y0)*math.sin(q);g.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),'plain',hx('14181a'));g.quad((x0+.04,y0+dy,z+dz),(x1-.04,y0+dy,z+dz),(x1-.04,y1-.03,z+.03),(x0+.04,y1-.03,z+.03),'atl',W,uv=atl('glass',rot=0),k=.5);continue
            g.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),'atl',W*(.92+.12*r.random()),uv=atl('glass',rot=int(r.integers(4))),k=.55)
    for i in range(nx+1): x=-w/2+w*i/nx;x=min(max(x,-w/2+.03),w/2-.03);g.box(x-.03,x+.03,0,h,z,z+.055,'metal',c,skip='ktb')
    for j in range(ny+1): y=h*j/ny;y=min(max(y,.03),h-.03);g.box(-w/2,w/2,y-.028,y+.028,z,z+.045,'metal',c,skip='klr')
    return g
def winO(w=1.7,h=1.5,d=.16,c=None,wt=W,wl='plaster',seed=0):
    """window of an office"""
    g=G();c=WHT if c is None else np.asarray(c);reveal(g,w,h,d,wt,wl,True,False);z=-d+.02;g.quad((-w/2,0,z),(w/2,0,z),(w/2,h,z),(-w/2,h,z),'atl',W,uv=atl('glassO',x=(0,.333,0,0)[seed%4],w=(1,.667,.667,1)[seed%4]),k=.8);f=.05
    for x0,x1,y0,y1 in ((-w/2,-w/2+f,0,h),(w/2-f,w/2,0,h),(-w/2+f,w/2-f,0,f),(-w/2+f,w/2-f,h-f,h),(-.03,.03,f,h-f)): g.box(x0,x1,y0,y1,z,z+.05,'plain',c,skip='k')
    g.box(-w/2-.07,w/2+.07,-.05,0,-d,.09,'metal',GAL,skip='k');return g
def doorS(w=1.,h=2.15,c=None,wt=W,wl='brick',seed=0,d=.16,two=0,glass=1):
    """steel door in its frame"""
    g=G();c=SBL if c is None else np.asarray(c);reveal(g,w,h,d,wt,wl,True,False);z=-d+.03;g.box(-w/2,w/2,0,.03,-d,.04,'metal',GAL*.8,skip='k');f=.055
    for x0,x1,y0,y1 in ((-w/2,-w/2+f,0,h),(w/2-f,w/2,0,h),(-w/2,w/2,h-f,h)): g.box(x0,x1,y0,y1,z,z+.09,'metal',c*.72,skip='k')
    L=[(-w/2+f,w/2-f,1)] if not two else [(-w/2+f,-.004,1),(.004,w/2-f,-1)]
    for x0,x1,s in L:
        g.quad((x0,.03,z+.05),(x1,.03,z+.05),(x1,h-f,z+.05),(x0,h-f,z+.05),'metal',c,k=.12);m=(x0+x1)/2;q=(x1-x0)*.34;g.box(m-q,m+q,.24,.86,z+.05,z+.058,'metal',c*.93,skip='k')
        if glass: g.box(m-q*.7,m+q*.7,1.28,1.84,z+.05,z+.062,'metal',c*.7,skip='k');g.quad((m-q*.58,1.32,z+.0635),(m+q*.58,1.32,z+.0635),(m+q*.58,1.80,z+.0635),(m-q*.58,1.80,z+.0635),'plain',np.array([GLS*.8,GLS*.8,GLS*1.6,GLS*1.6]),k=.9)
        x=x1-.09 if s>0 else x0+.09;g.box(x-.022,x+.022,.93,1.13,z+.05,z+.064,'metal',GAL,skip='k');g.box(min(x,x-s*.13),max(x,x-s*.13),1.03,1.055,z+.075,z+.095,'metal',GAL*1.1);xh=x0+.02 if s>0 else x1-.02
        for y in (.3,1.05,1.8): g.box(xh-.02,xh+.02,y,y+.12,z+.05,z+.075,'metal',GAL*.8,skip='k')
    return g
def rollB(w=3.6,h=3.6,d=.25,c=None,wt=W,wl='brick',seed=0,num=None,up=0.):
    """big roller door of a store with guards"""
    g=G();c=hx('6f7f86') if c is None else np.asarray(c);reveal(g,w,h,d,wt,wl,True,False);y0=up;n=max(2,int((h-y0)/.17))
    for i in range(n):
        a,b=y0+(h-y0)*i/n,y0+(h-y0)*(i+1)/n;m=(a+b)/2;g.quad((-w/2,a,-d),(w/2,a,-d),(w/2,m,-d+.035),(-w/2,m,-d+.035),'metal',c*.90,uv=[(0,a),(w,a),(w,m),(0,m)]);g.quad((-w/2,m,-d+.035),(w/2,m,-d+.035),(w/2,b,-d),(-w/2,b,-d),'metal',c*1.05,uv=[(0,m),(w,m),(w,b),(0,b)])
    for s in (-1,1): x=s*w/2;g.box(min(x,x-s*.09),max(x,x-s*.09),0,h,-d,-.02,'metal',STL,skip='k');g.box(min(x+s*.02,x+s*.16),max(x+s*.02,x+s*.16),0,1.1,-.02,.10,'metal',YEL,skip='k');[g.box(min(x+s*.015,x+s*.165),max(x+s*.015,x+s*.165),y,y+.14,-.02,.105,'metal',DRK,skip='k') for y in (.25,.68)]
    g.box(-w/2,w/2,y0,y0+.10,-d,-d+.07,'plain',DRK,skip='k');g.box(-w/2-.16,w/2+.16,h,h+.34,-.02,.20,'metal',c*.85,.02,skip='k')
    if num: uv=atl(num);g.quad((-.4,h*.52,-d+.045),(.4,h*.52,-d+.045),(.4,h*.52+1.1,-d+.045),(-.4,h*.52+1.1,-d+.045),'atl',W*.95,uv=uv,k=2.)
    return g
def canopy(w=3.6,d=1.5,seed=0,c=None):
    g=G();c=hx('5a6a6a') if c is None else np.asarray(c);g.quad((-w/2,.18,0),(w/2,.18,0),(w/2,0,d),(-w/2,0,d),'corr',c,n=(0,-1.,0.));g.quad((-w/2,.22,0),(-w/2,.04,d),(w/2,.04,d),(w/2,.22,0),'corr',c);g.box(-w/2,w/2,-.095,.022,d-.03,d+.03,'metal',STL)
    for s in (-1,1): x=s*(w/2-.1);bar(g,(x,.125,0),(x,-.055,d),.06,.09,'metal',STL);g.tube([(x,1.1,.02),(x,.06,d-.12)],.018,'metal',STL,5);g.box(x-.06,x+.06,1.02,1.18,0,.03,'metal',STL,skip='k')
    return g
def downpipe(h=6.,seed=0):
    g=G();c=hx('8a9092');g.box(-.17,.17,h-.02,h+.26,.02,.24,'metal',c,.02);g.tube([(0,h,.12),(0,.35,.12),(0,.14,.17),(0,.05,.34)],.055,'metal',c,8)
    for y in np.arange(.9,h-.2,1.9): g.box(-.085,.085,y,y+.05,0,.14,'metal',c*.8)
    return g
def vent(seed=0,s=.9):
    """fan box with slats"""
    g=G();g.box(-s/2,s/2,0,s,0,.22,'metal',GAL,.02,skip='k')
    for i in range(5): y=s*.12+i*s*.16;g.quad((-s*.40,y,.222),(s*.40,y,.222),(s*.40,y+s*.13,.30),(-s*.40,y+s*.13,.30),'metal',GAL*.9);g.quad((-s*.40,y+s*.13,.30),(s*.40,y+s*.13,.30),(s*.40,y+s*.13,.222),(-s*.40,y+s*.13,.222),'metal',GAL*.6)
    return g
def hbox(seed=0):
    """red box with a hose"""
    g=G();c=hx('b3261c');g.box(-.35,.35,0,.8,0,.22,'metal',c,.015,skip='k');g.quad((-.27,.10,.2215),(.27,.10,.2215),(.27,.70,.2215),(-.27,.70,.2215),'plain',np.array([GLS*.9,GLS*.9,GLS*1.8,GLS*1.8]),k=.9);g.box(-.02,.02,.10,.70,.22,.23,'metal',c);return g
def sgnP(k,w=1.5,h=.5,seed=0):
    g=G();g.box(-w/2,w/2,0,h,0,.03,'metal',GAL,skip='kf');g.quad((-w/2,0,.031),(w/2,0,.031),(w/2,h,.031),(-w/2,h,.031),'atl',W,uv=atl(k));return g
def pilaster(h=6.,w=.5,d=.14): g=G();g.box(-w/2,w/2,0,h,0,d,'brick',W,skip='kb');g.box(-w/2-.05,w/2+.05,h-.2,h,0,d+.05,'conc',CON,skip='k');return g
# ---------------------------------------------------------------- steel of halls
def truss(L=20.,h=1.4,c=None,seed=0,pitch=0.):
    """roof truss along x, top at y=0"""
    g=G();c=hx('5a6b66') if c is None else hx(c);n=max(4,round(L/2.2));T=lambda x:-pitch*abs(x);X=np.linspace(-L/2,L/2,n+1)
    for i in range(n):
        a,b=X[i],X[i+1];bar(g,(a,T(a)-.06,0),(b,T(b)-.06,0),.14,.12,'metal',c,cap=False);bar(g,(a,-h,0),(b,-h,0),.12,.10,'metal',c,cap=False)
        if (i<n/2): bar(g,(a,T(a)-.1,0),(b,-h+.04,0),.06,.07,'metal',c,cap=False)
        else: bar(g,(a,-h+.04,0),(b,T(b)-.1,0),.06,.07,'metal',c,cap=False)
        if i: bar(g,(a,T(a)-.1,0),(a,-h,0),.06,.06,'metal',c,cap=False)
    return g
def hcol(h=8.,c=None,seed=0,base=1):
    """steel post, H section, web along x"""
    g=G();c=hx('5a6b66') if c is None else hx(c);g.box(-.17,.17,0,h,-.012,.012,'metal',c*.9,skip='tblr')
    for s in (-1,1): g.box(s*.17-.014,s*.17+.014,0,h,-.15,.15,'metal',c,skip='tb')
    if base: g.box(-.28,.28,0,.05,-.26,.26,'metal',c*.8,skip='b');[g.box(x-.03,x+.03,.05,.09,z-.03,z+.03,'metal',STL) for x in (-.23,.23) for z in (-.21,.21)];g.box(-.19,.19,.0,1.2,-.165,.165,'atl',W,skip='tb') if 0 else None
    return g
def hoist(L=20.,seed=0,x=2.,drop=4.):
    """travelling crane of a hall, bridge along x, top at y=0"""
    g=G();c=YEL
    for z in (-.7,.7): bar(g,(-L/2,-.45,z),(L/2,-.45,z),.32,.75,'metal',c,6);g.box(-L/2,L/2,-.075,-.02,z-.03,z+.03,'metal',STL)
    for s in (-1,1): g.box(s*L/2-.18,s*L/2+.18,-.72,-.32,-1.5,1.5,'metal',c*.9,.03)
    g.box(x-.8,x+.8,-.02,.10,-.95,.95,'metal',STL);T=G();T.lathe([(0,-.62),(.24,-.62),(.24,.62),(0,.62)],'metal',hx('6a7478'),12);g.join(T,mv(x,.36,0,rx=math.pi/2));g.box(x-.35,x+.35,.02,.2,-.8,.8,'metal',DRK*1.4)
    for a in (-.09,.09): g.tube([(x+a,.2,0),(x+a,-drop+.45,0)],.012,'metal',DRK,4)
    g.box(x-.17,x+.17,-drop+.15,-drop+.5,-.12,.12,'metal',c,.03);dec(g,'kg',x,-drop+.22,.32,.16,.122,hx('20201c'));a=np.linspace(-1.2,3.4,9);g.tube([(x+.13*math.cos(q),-drop-.12+.13*math.sin(q),0) for q in a],.032,'metal',STL,6);return g
def rack(seed=0,w=2.7,h=4.2,d=1.05,lv=3):
    """pallet rack with goods"""
    g=G();r=rnd(seed);u,b=hx('2f5f8a'),hx('c8662a')
    for x in (-w/2,w/2):
        for z in (-d/2,d/2): g.box(x-.045,x+.045,0,h,z-.035,z+.035,'metal',u,skip='b')
        for i in range(int(h/.9)): y=.3+i*.9;bar(g,(x,y,-d/2),(x,y+.8,d/2) if i%2 else (x,y,d/2),.03,.03,'metal',u,cap=False)
    for j in range(1,lv+1):
        y=h*j/(lv+.18)
        if j<lv+1:
            for z in (-d/2,d/2): g.box(-w/2+.045,w/2-.045,y-.12,y,z-.025,z+.025,'metal',b)
            g.box(-w/2+.05,w/2-.05,y,y+.02,-d/2,d/2,'wood',WD*.7)
    H=h/(lv+.18)
    for j in range(0,lv+1):
        for x in (-w/4,w/4):
            q=r.random();y=H*j+(.02 if j else 0);hh=min(H-.25,1.05) if j<lv else .9
            if q<.18: continue
            if q<.55: g.join(pallet_wrap(int(r.choice([0,2])),hh-.1),mv(x,y,0,s=(.98,(hh-.1)/1.35 if hh<1.2 else 1,.98)))
            elif q<.8:
                g.join(pallet(0),mv(x,y,0));c_=hx(('b28a5c','8a9aa2','6a7a58','a86a4a')[int(r.integers(4))]);g.box(x-.52,x+.52,y+.115,y+.115+hh*.72,-.44,.44,'plain',c_,.02,skip='b');g.box(x-.05,x+.05,y+.115,y+.12+hh*.72,-.445,.445,'plain',c_*.8,skip='b')
            else: [g.join(drumS(('3a6a8a','8a3a2a','5a6a5a')[int(r.integers(3))],h=min(.86,hh-.05)),mv(x+a,y,b_)) for a,b_ in ((-.27,-.2),(.27,-.18),(0.,.24))]
    return g
def locker(seed=0,n=4):
    g=G();c=hx(('6a8296','7a8a7a')[seed%2]);w=.40*n;g.box(-w/2,w/2,.08,1.85,-.25,.25,'metal',c*.8,skip='b');g.box(-w/2+.02,w/2-.02,0,.08,-.22,.22,'metal',DRK)
    for i in range(n):
        x0=-w/2+i*.40;o=(seed*3+i)%7==4;D=G();D.box(0,.385,.10,1.83,0,.022,'metal',c,.006,skip='k')
        for q in range(4): D.box(.09,.30,1.55+q*.05,1.572+q*.05,.021,.027,'metal',c*.6,skip='k')
        D.box(.32,.345,.95,1.07,.02,.045,'metal',GAL,skip='k');g.join(D,mv(x0+.0075,0,.25,ry=-1.1 if o else 0))
    return g
def desk(seed=0):
    """desk with a computer and papers"""
    g=G();r=rnd(seed);c=hx('b59a74');g.box(-.75,.75,.70,.74,-.38,.38,'pwood',c,.005);[g.box(x-.02,x+.02,0,.70,-.34,.34,'pwood',c*.85,skip='t') for x in (-.72,.72)];g.box(-.70,.70,.25,.70,-.34,-.32,'pwood',c*.8);g.box(.30,.70,.12,.68,-.30,.34,'pwood',c*.9)
    for i in range(3): g.box(.32,.68,.15+i*.18,.31+i*.18,.34,.352,'pwood',c*.97,skip='k');g.box(.46,.54,.235+i*.18,.25+i*.18,.352,.37,'metal',GAL)
    m=G();m.box(-.27,.27,.12,.47,-.03,.03,'plain',DRK,.01);m.quad((-.25,.145,.0315),(.25,.145,.0315),(.25,.45,.0315),(-.25,.45,.0315),'plain',np.array([hx('1d3a4a')]*2+[hx('35586a')]*2),k=.8);m.box(-.03,.03,0,.14,-.05,-.02,'plain',DRK);m.box(-.12,.12,0,.015,-.10,.08,'plain',DRK);g.join(m,mv(-.22,.74,-.12,ry=.12));g.box(-.44,-.02,.74,.758,.10,.25,'plain',hx('c9c9c2'));g.box(.36,.58,.74,.80,-.24,.06,'plain',WHT*.95);g.box(.05,.26,.74,.745,.02,.30,'plain',WHT);g.lathe([(0,.74),(.035,.74),(.04,.83),(.034,.83),(.03,.76)],'plain',hx(('b8402a','3f6f8a')[seed%2]),8,c=(.18,-.2));return g
def ochair(seed=0):
    g=G();c=hx(('2b3038','4a2f2c')[seed%2])
    for i in range(5): a=i*2*np.pi/5;bar(g,(0,.10,0),(.28*math.sin(a),.06,.28*math.cos(a)),.04,.03,'plain',DRK);g.box(.28*math.sin(a)-.025,.28*math.sin(a)+.025,0,.05,.28*math.cos(a)-.025,.28*math.cos(a)+.025,'plain',DRK)
    g.tube([(0,.1,0),(0,.44,0)],.025,'metal',STL,6);g.box(-.24,.24,.44,.52,-.23,.24,'cloth',c,.03);g.box(-.22,.22,.62,1.08,-.29,-.22,'cloth',c,.03);g.box(-.03,.03,.42,.7,-.31,-.28,'plain',DRK);return g
def cabinet(seed=0):
    g=G();c=hx(('8a9298','a89a7a')[seed%2]);g.box(-.42,.42,0,1.9,-.22,.22,'metal',c,.008,skip='b')
    if seed%3==0: [g.box(-.40,.40,.04+i*.465,.48+i*.465,.22,.234,'metal',c*1.06,skip='k') or g.box(-.08,.08,.27+i*.465,.30+i*.465,.234,.255,'metal',GAL) for i in range(4)]
    else: [g.box(a,a+.39,.05,1.86,.22,.234,'metal',c*1.06,skip='k') for a in (-.40,.01)];g.box(-.035,-.02,.9,1.1,.234,.26,'metal',GAL);g.box(.03,.045,.9,1.1,.234,.26,'metal',GAL)
    g.box(-.30,.05,1.9,2.12,-.16,.14,'plain',hx('b28a5c'));return g
def bench2(seed=0,w=2.2):
    """work bench with a vice, tools on a board"""
    g=G();r=rnd(seed);c=hx('4a5a62');g.plank(-w/2,w/2,.84,.90,-.36,.36,r,WD*.6);[g.box(x-.03,x+.03,0,.84,z-.03,z+.03,'metal',c) for x in (-w/2+.06,w/2-.06) for z in (-.3,.3)];g.box(-w/2+.06,w/2-.06,.22,.25,-.3,.3,'metal',c);g.box(-w/2+.1,-w/2+.65,.25,.5,-.25,.2,'metal',hx('a83a2a'),.015);g.box(-.1,.5,.25,.42,-.2,.2,'plain',hx('b28a5c'));g.box(-w/2,w/2,1.0,1.75,-.36,-.335,'pwood',hx('6a7a72'));g.box(w/2-.45,w/2-.25,.90,1.02,.05,.30,'metal',hx('2f5d86'),.015);g.box(w/2-.42,w/2-.28,1.02,1.10,.02,.12,'metal',STL);g.box(w/2-.42,w/2-.28,1.02,1.10,.2,.34,'metal',STL);g.tube([(w/2-.35,.98,.34),(w/2-.35,.98,.5)],.014,'metal',STL,5)
    for i in range(9): x=-w/2+.15+i*(w-.3)/8;h=.16+.24*r.random();g.box(x-.012,x+.012,1.66-h,1.66,-.33,-.315,'metal',STL*(.8+.4*r.random()));g.box(x-.025,x+.025,1.66-h-.05,1.66-h+.02,-.333,-.31,'metal',hx(('b8402a','c8a02c','2b2d30')[int(r.integers(3))]))
    return g
def cooler(seed=0): g=G();g.box(-.16,.16,0,.95,-.17,.17,'plain',WHT,.02);g.box(-.10,.10,.62,.80,.17,.18,'plain',DRK);g.lathe([(.05,.95),(.13,1.05),(.14,1.32),(.10,1.36),(0,1.37)],'plain',hx('7fb0cf'),12,k=.8);return g
def dumpster(seed=0,c='3f6a4a'):
    g=G();c=hx(('3f6a4a','4a5a72')[seed%2]);P=[(-.62,.18),(-.75,1.05),(.70,1.25),(.60,.18)]
    for s in (-1,1): q=[(s*.95,P[0][1],P[0][0]),(s*.95,P[1][1],P[1][0]),(s*.95,P[2][1],P[2][0]),(s*.95,P[3][1],P[3][0])];g.quad(*q[::s],'metal',c,n=(float(s),0,0))
    for (z0,y0),(z1,y1),t in ((P[0],P[1],c),(P[3],P[2],c*.9)): sg=-1 if z0<0 else 1;q=[(-.95,y0,z0),(.95,y0,z0),(.95,y1,z1),(-.95,y1,z1)];g.quad(*(q if sg>0 else q[::-1]),'metal',t)
    g.quad((-.98,1.07,-.78),(-.98,1.30,.74),(.98,1.30,.74),(.98,1.07,-.78),'plain',DRK*1.3);g.box(-.98,.98,1.0,1.08,-.79,-.73,'metal',c*1.1);[g.box(x-.03,x+.03,.2,1.0,-.80,-.70,'metal',c*.85) for x in (-.6,0,.6)];[g.box(min(s*.95,s*1.10),max(s*.95,s*1.10),.70,.80,-.3,.3,'metal',c*.8) for s in (-1,1)];[g.box(x-.05,x+.05,0,.18,z-.07,z+.07,'plain',DRK) for x in (-.8,.8) for z in (-.5,.5)];return g
def booth(seed=0):
    """guard house 2.4 x 2.0"""
    g=G();c=hx('d6d2c2');b=hx('2f5d86');g.box(-1.2,1.2,0,.12,-1.,1.,'conc',CON);
    for z,s in ((1.,1),(-1.,-1)): g.box(-1.2,1.2,.12,1.05,min(z,z-s*.08),max(z,z-s*.08),'metal',c);g.box(-1.2,1.2,2.1,2.5,min(z,z-s*.08),max(z,z-s*.08),'metal',c);g.box(-1.2,1.2,1.05,1.15,min(z+s*.02,z-s*.08),max(z+s*.02,z-s*.08),'metal',b)
    for x,s in ((1.2,1),(-1.2,-1)):
        g.box(min(x,x-s*.08),max(x,x-s*.08),2.1,2.5,-1,1,'metal',c)
        if s>0: g.box(x-.08,x,.12,1.05,-1,1,'metal',c)
        else: g.box(x,x+.08,.12,2.1,-1,-.1,'metal',c);D=G();doorS_=doorS(.85,1.95,b,c,'metal',0,.04);D.join(doorS_,mv(0,0,0));g.join(D,mv(x+.0,.12,.42,ry=-math.pi/2))
    for x in (-1.16,1.16):
        for z in (-.96,.96): g.box(x-.05,x+.05,.12,2.5,z-.05,z+.05,'metal',c*.9)
    for z,s in ((1.,1),(-1.,-1)): q=[(-1.1,1.15,z-s*.04),(1.1,1.15,z-s*.04),(1.1,2.1,z-s*.04),(-1.1,2.1,z-s*.04)];g.quad(*q[::s],'plain',np.array([GLS*.9,GLS*.9,GLS*1.9,GLS*1.9])[::s],k=.95);g.box(-.03,.03,1.15,2.1,z-.05,z+.05,'metal',c)
    g.quad((1.16,1.15,1),(1.16,1.15,-1),(1.16,2.1,-1),(1.16,2.1,1),'plain',np.array([GLS*.9,GLS*.9,GLS*1.9,GLS*1.9]),k=.95);g.box(-1.45,1.45,2.5,2.66,-1.25,1.25,'metal',b,.03);return g
def bargate(L=5.,seed=0,up=0.):
    """barrier: post at the origin, arm to +x"""
    g=G();g.box(-.18,.18,0,1.05,-.16,.16,'metal',ORN,.02);A=G();n=int(L/.6)
    for i in range(n): A.box(i*L/n,(i+1)*L/n,-.05,.05,-.03,.03,'plain',hx('c23a26') if i%2 else WHT,skip='lr' if 0<i<n-1 else '')
    A.box(-.55,0,-.09,.09,-.06,.06,'metal',DRK);g.join(A,mv(0,.95,.20,rz=up));g.tube([(L-.05,0,.2),(L-.05,.92,.2)],.03,'metal',STL,6) if not up else None;return g
def drumbig(): return None
def anchor(seed=0,s=1.):
    g=G();c=hx('3a3d40');g.box(-.09,.09,0,1.9,-.07,.07,'metal',c,.02);g.box(-.7,.7,1.62,1.74,-.05,.05,'metal',c,.02);a=np.linspace(0,2*np.pi,11);g.tube([(.16*math.cos(q),2.04+.16*math.sin(q),0) for q in a],.035,'metal',c,5);b=np.linspace(-1.15,1.15,9);g.tube([(.95*math.sin(q),1.05-.95*math.cos(q),0) for q in b],.085,'metal',c,6)
    for s_ in (-1,1): x,y=s_*.95*math.sin(1.15),1.05-.95*math.cos(1.15);g.quad((x,y+.22,.0),(x-s_*.05,y-.18,.20),(x+s_*.12,y-.1,0),(x-s_*.05,y-.18,-.20),'metal',c,n=(s_*1.,.1,0));g.quad((x,y+.22,0),(x-s_*.05,y-.18,-.20),(x-s_*.2,y-.1,0),(x-s_*.05,y-.18,.20),'metal',c*.9,n=(-s_*1.,.1,0))
    return g
def buoy(seed=0):
    g=G();c=hx(('b8301f','2f6a4a','c8961f')[seed%3]);g.lathe([(0,0),(.55,.05),(.85,.32),(.90,.62),(.80,.92),(.40,1.05),(0,1.08)],'metal',c,14,k=.15);[g.tube([(.42*math.cos(a),1.0,.42*math.sin(a)),(.16*math.cos(a),2.3,.16*math.sin(a))],.03,'metal',c*.9,5) for a in (0.4,1.97,3.54,5.11)];g.lathe([(.24,1.6),(.24,1.64)],'metal',c,10);g.lathe([(0,2.26),(.2,2.26),(.2,2.32),(.10,2.36),(.12,2.60),(0,2.68)],'plain',hx('e8d8a0'),10);return g
def prop4(R=1.1,seed=0):
    """ship propeller, stands on its hub"""
    g=G();c=hx('b08a3c');g.lathe([(0,0),(.22,0),(.26,.1),(.24,.5),(.12,.62),(0,.64)],'metal',c,12,k=.5)
    for i in range(4):
        a=np.linspace(0,1,5);P=np.zeros((5,4,3))
        for j,q in enumerate(a):
            rr=.18+(R-.18)*q;w=(.22+.55*math.sin(q*2.6))*(1 if q<.99 else .4);tw=1.0-.62*q
            for k,u in enumerate(np.linspace(-.5,.5,4)): x=rr;t=u*w;P[j,k]=(x*math.cos(t*math.cos(tw)/max(rr,.3)),.28+t*math.sin(tw),x*math.sin(t*math.cos(tw)/max(rr,.3)))
        L=G();L.sheet(P,'metal',c,two=True,k=.5);g.join(L,mv(0,0,0,ry=i*math.pi/2))
    return g
def ibc(seed=0):
    """white tank in a cage"""
    g=G();g.join(pallet(seed%2));g.box(-.55,.55,.14,1.12,-.45,.45,'plain',hx(('d6d8d0','c9cfd2')[seed%2]),.07,k=.3);c=GAL
    for y in (.16,.40,.64,.88,1.13): [g.tube([(-.59,y,z),(.59,y,z)],.011,'metal',c,3) for z in (-.49,.49)];[g.tube([(x,y,-.49),(x,y,.49)],.011,'metal',c,3) for x in (-.59,.59)]
    for x in np.linspace(-.59,.59,7): [g.tube([(x,.13,z),(x,1.14,z)],.011,'metal',c,3) for z in (-.49,.49)]
    for z in np.linspace(-.3,.3,4): [g.tube([(x,.13,z),(x,1.14,z)],.011,'metal',c,3) for x in (-.59,.59)]
    g.lathe([(0,1.12),(.14,1.12),(.14,1.18),(0,1.19)],'plain',hx('2f5d86') if seed%2 else DRK,10);return g
def cylrack(seed=0):
    """gas bottles in a frame"""
    g=G();c=STL
    for x in (-.6,.6): [g.tube([(x,0,z),(x,1.6,z)],.02,'metal',c,4) for z in (-.3,.3)]
    for y in (.5,1.2): [g.tube([(-.6,y,z),(.6,y,z)],.016,'metal',c,4) for z in (-.3,.3)]
    g.box(-.62,.62,0,.05,-.32,.32,'metal',c*.8)
    for i in range(5): t=hx(('4a7fae','b8b8b0','3f6a4a','8a3a2a','4a7fae')[(i+seed)%5]);x=-.46+i*.23;z=.12*(-1)**i;g.lathe([(0,.05),(.105,.05),(.11,.08),(.11,1.30),(.08,1.42),(.035,1.47),(.035,1.55),(.05,1.55),(.05,1.62),(0,1.63)],'metal',t,9,c=(x,z),k=.25)
    return g
