"""things that hang on walls: windows, shutters, doors, balconies, awnings, lamps, pipes. x right, y up, z out of the wall"""
from geo import *
import json
CELL=json.load(open('cell.json'))
def theme(L,T,files={},cells=None):
    """surfaces of another map: list of layers, sizes of tiles, own pictures, own sheet of small pictures"""
    setlay(L,T);FILE.clear();FILE.update(files)
    if cells: CELL.clear();CELL.update(json.load(open(cells)))
def atl(k,x=0,y=0,w=1,h=1,rot=0):
    """corner uvs of a picture (metres = share of the 1024 sheet); order: left low, right low, right high, left high"""
    a,b,c,d=CELL[k];a,b,c,d=a+1.5,b+1.5,c-3,d-3;u0,u1=(a+c*x)/1024,(a+c*(x+w))/1024;v0,v1=1-(b+d*(1-y))/1024,1-(b+d*(1-y-h))/1024;q=np.array([(u0,v0),(u1,v0),(u1,v1),(u0,v1)]);return np.roll(q,-rot,0) if rot else q
STO,STO2=np.array([.99,.96,.91]),np.array([.84,.80,.74]);PL=hx('e6d6b8');IRON=hx('3b3a3a');GLS=hx('26323a');WD=np.array([.95,.90,.84]);WDK=np.array([.70,.62,.54])
TEAL,BLUE,GREEN,BROWN,RED=hx('3f8f92'),hx('4a7fae'),hx('6d8f62'),hx('9a7350'),hx('a8543c')
def rnd(s): return np.random.default_rng(s)
def reveal(g,w,h,d,t=PL,l='plaster',top=True,bot=True):
    a,b=-w/2,w/2;q=lambda P,n:g.quad(*P,l,np.asarray(t),n=n,uv=np.array([(p[2]+p[0]*(abs(n[1])>.5),p[1]) for p in P]))
    q([(a,0,-d),(a,0,0),(a,h,0),(a,h,-d)],(1,0,0));q([(b,0,0),(b,0,-d),(b,h,-d),(b,h,0)],(-1,0,0))
    if top: q([(a,h,0),(a,h,-d),(b,h,-d),(b,h,0)][::-1],(0,-1,0))
    if bot: q([(a,0,-d),(b,0,-d),(b,0,0),(a,0,0)][::-1],(0,1,0))
def shutter(g,x0,x1,h,z,col,side,ang=0.):
    """leaf with slats; ang = how far it stands off the wall"""
    L=G();w=x1-x0;c=np.asarray(col);t=.034;s=.055
    L.box(0,s,0,h,0,t,'pwood',c,skip='k');L.box(w-s,w,0,h,0,t,'pwood',c,skip='k')
    for y in (0,h*.5-.03,h-.075): L.box(s,w-s,y,y+.075,0,t,'pwood',c*.96,skip='klr')
    for a,b in ((.075,h*.5-.03),(h*.5+.045,h-.075)):
        n=max(3,int((b-a)/.11));d=(b-a)/n
        for i in range(n): y=a+i*d;L.quad((s,y,t*.95),(w-s,y,t*.95),(w-s,y+d*.92,t*.15),(s,y+d*.92,t*.15),'pwood',c*(.93+.05*(i%2)),uv=[(0,.03),(w,.03),(w,.03+d),(0,.03+d)])
    L.quad((s,0,.003),(w-s,0,.003),(w-s,h,.003),(s,h,.003),'pwood',c*.45)
    if side<0: M=mv(x1,0,z,ry=0)@np.vstack([np.eye(4)[:3],[0,0,0,1]]) if 0 else None
    # hinge at the window side
    a=ang*(1 if side>0 else -1);R=mv(0,0,0,ry=-ang if side>0 else ang)
    if side>0: g.join(L,mv(x0,0,z,ry=-ang))
    else: q=mv(-w,0,0);A=mv(x1,0,z,ry=ang);M=np.concatenate([A[:,:3]@q[:,:3],(A[:,:3]@q[:,3]+A[:,3])[:,None]],1);g.join(L,M)
def win(w=1.,h=1.4,d=.17,col=TEAL,shut=1,grille=0,sill=1,lint='wood',open_=1.,seed=0,frame=None,half=0):
    """window with frame, panes, sill; shut: 0 none, 1 open leaves, 2 closed leaves; grille: 0/1 bars, 2 belly"""
    g=G();c=np.asarray(col);fc=np.asarray(frame) if frame is not None else c;r=rnd(seed);reveal(g,w,h,d)
    if shut==2:
        shutter(g,-w/2+.01,-.004,h-.02,-.06,c,1);shutter(g,.004,w/2-.01,h-.02,-.06,c,-1)
    else:
        z=-d+.012;f=.055;b=.045
        for x0,x1,y0,y1 in ((-w/2,-w/2+f,0,h),(w/2-f,w/2,0,h),(-w/2+f,w/2-f,0,f),(-w/2+f,w/2-f,h-f,h),(-.024,.024,f,h-f)): g.box(x0,x1,y0,y1,z,z+b,'pwood',fc,skip='k')
        for y in (h*.36,h*.68): g.box(-w/2+f,-.024,y-.014,y+.014,z,z+b*.7,'pwood',fc,skip='klr');g.box(.024,w/2-f,y-.014,y+.014,z,z+b*.7,'pwood',fc,skip='klr')
        T=np.array([GLS*.75,GLS*.75,GLS*1.7,GLS*1.7]);g.quad((-w/2,0,z+.012),(w/2,0,z+.012),(w/2,h,z+.012),(-w/2,h,z+.012),'plain',T,k=.85)
        if r.random()<.6:
            for s in (-1,1):
                if r.random()<.75: x=s*w*.5;x2=s*w*(.5-.16-.1*r.random());g.quad((min(x,x2),0,z+.014),(max(x,x2),0,z+.014),(max(x,x2),h,z+.014),(min(x,x2),h,z+.014),'cloth',hx('b5a88c')*.62)
        if shut==1:
            q=w/2+.005;g_=.012;shutter(g,-w/2-q-.01,-w/2-.01,h,g_,c,-1,0.05+.35*r.random()*open_);shutter(g,w/2+.01,w/2+q+.01,h,g_,c,1,0.05+.35*r.random()*open_)
    if grille:
        n=max(3,int(w/.15));z=.02
        for i in range(n+1):
            x=-w/2+.02+(w-.04)*i/n
            if grille==2: P=[(x,.0,z-.02),(x,h*.18,z+.15),(x,h*.5,z+.11),(x,h,z-.02)];g.tube(P,.012,'metal',IRON,3)
            else: g.box(x-.010,x+.010,-.03,h+.03,z,z+.02,'metal',IRON,skip='ktb')
        for y in ((h*.12,h*.55,h*.85) if grille==1 else (h*.02,h*.80,h*.98)): g.box(-w/2-.02,w/2+.02,y-.012,y+.012,z+(.012 if grille==1 else 0),z+.032,'metal',IRON,skip='k')
    if sill: g.box(-w/2-.09,w/2+.09,-.10,0,-.02,.10,'ashlar',STO,.012,skip='k')
    if lint=='wood': g.box(-w/2-.16,w/2+.16,h,h+.15,-.05,.035,'wood',WDK*1.25,.01,skip='k')
    elif lint=='stone':
        g.box(-w/2-.14,w/2+.14,h,h+.17,-.05,.05,'ashlar',STO*1.02,.012,skip='k');g.box(-w/2-.20,w/2+.20,h+.17,h+.23,-.05,.10,'ashlar',STO*1.06,.012,skip='k')
        for s in (-1,1): x=s*(w/2+.05);g.box(x-.05,x+.05,0,h,-.03,.03,'ashlar',STO,.008,skip='ktb')
    return g
def arcpts(w,y0,rise,n=12,pointed=0.):
    """points of an arch over the width w that starts at y0; pointed 0..1"""
    t=np.linspace(0,np.pi,n+1);x=-np.cos(t)*w/2;y=np.sin(t)
    if pointed: y=y*(1-pointed)+pointed*(1-np.abs(x/(w/2))**1.35)
    return x,y0+rise*y
def spandrel(g,w,y0,rise,ytop,z,l,t,n=12,pointed=0.,**k):
    """wall between a round top and the straight top of a hole"""
    x,y=arcpts(w,y0,rise,n,pointed)
    for i in range(n): g.quad((x[i],y[i],z),(x[i+1],y[i+1],z),(x[i+1],ytop,z),(x[i],ytop,z),l,t,n=(0,0,1),uv=[(x[i],y[i]),(x[i+1],y[i+1]),(x[i+1],ytop),(x[i],ytop)],**k)
def intrados(g,w,y0,rise,z0,z1,l,t,n=12,pointed=0.):
    x,y=arcpts(w,y0,rise,n,pointed);P=np.stack([np.stack([x,y,np.full(n+1,z)],1) for z in (z1,z0)]);g.sheet(P,l,t,flip=True)
def voussoir(g,w,y0,rise,z,d=.05,b=.26,n=11,pointed=0.,l='ashlar',t=STO,legs=0.,seed=0):
    """ring of wedge stones round an arch, stones of the jambs below"""
    x,y=arcpts(w,y0,rise,n,pointed);X,Y=arcpts(w+2*b,y0,rise+b,n,pointed);r=rnd(seed)
    for i in range(n):
        q=np.asarray(t)*(1+.10*(r.random()-.5));e=.006;dd=d*(.85+.3*r.random());key=1 if i==n//2 else 0;dd+=key*.025
        A,B,C,D=[np.array(p) for p in ((x[i],y[i]),(x[i+1],y[i+1]),(X[i+1],Y[i+1]+key*.05),(X[i],Y[i]+key*.05))];c=(A+B+C+D)/4;A,B,C,D=[c+(p-c)*(1-e/np.linalg.norm(p-c)) for p in (A,B,C,D)];u=r.random(2)*3
        g.quad((*A,z+dd),(*B,z+dd),(*C,z+dd),(*D,z+dd),l,q,uv=np.array([A,B,C,D])+u,n=(0,0,1))
        for a,b_ in ((B,A),(D,C)): g.quad((*b_,z+dd),(*a,z+dd),(*a,z-.02),(*b_,z-.02),l,q*.92)
    if legs>0:
        n2=max(1,round(legs/.34));h=legs/n2
        for s in (-1,1):
            for i in range(n2): q=np.asarray(t)*(1+.10*(r.random()-.5));ww=b*(1.25 if i%2 else .95);x0,x1=sorted((s*w/2,s*(w/2+ww)));g.box(x0+.003,x1-.003,y0-legs+i*h+.004,y0-legs+(i+1)*h-.004,z-.02,z+d*(.85+.3*r.random()),l,q,0,skip='ktb',uo=r.random(2)*3)
def leaf(g,w,h,z,col,r,side=1,studs=1,arch=None,l='pwood'):
    """door leaf from boards with battens and nails, hinge on the left for side=1"""
    c=np.asarray(col);n=max(3,round(w/.17));b=w/n
    for i in range(n): g.plank(i*b,(i+1)*b,.01,h,z,z+.035+.008*r.random(),r,c*(.90+.18*r.random()),l,0,skip='kbt'+('' if 0<i else ''))
    for y in (h*.14,h*.5,h*.84):
        g.plank(.02,w-.02,y-.065,y+.065,z+.035,z+.062,r,c*.86,l,0,skip='k')
        if studs:
            m=max(3,round(w/.24))
            for i in range(m): x=.07+(w-.14)*i/(m-1);p=.028;C=(x,y,z+.086);Q=[(x-p,y-p,z+.062),(x+p,y-p,z+.062),(x+p,y+p,z+.062),(x-p,y+p,z+.062)];[g.add([Q[j],Q[(j+1)%4],C],np.tile(np.cross(np.subtract(Q[(j+1)%4],Q[j]),np.subtract(C,Q[j]))/1e-3,(3,1)),[(0,0),(.04,0),(.02,.03)],[(0,1,2)],'metal',IRON*1.15) for j in range(4)]
    x=w-.13 if side>0 else .13;a=np.linspace(0,2*np.pi,9);g.tube([(x+.055*math.sin(q),h*.46-.055*math.cos(q),z+.085) for q in a[::2]],.011,'metal',IRON*1.3,3);g.box(x-.03,x+.03,h*.46+.03,h*.46+.09,z+.06,z+.08,'metal',IRON,skip='k')
def door(w=1.5,h=2.3,d=.22,col=TEAL,two=1,arch=0.,stone=1,step=1,studs=1,seed=0,pointed=0.,l='pwood',wt=PL,wl='plaster'):
    """closed door in a niche; arch = rise of the round top (part of h)"""
    g=G();r=rnd(seed);reveal(g,w,h,d,top=arch==0);hd=h-arch;c=np.asarray(col)
    if two:
        for s in (0,1): L=G();leaf(L,w/2-.045,hd-.05,0,c,r,1 if s==0 else -1,studs,l=l);g.join(L,mv(-w/2+.04 if s==0 else .005,0,-d+.01))
    else: L=G();leaf(L,w-.08,hd-.05,0,c,r,1,studs,l=l);g.join(L,mv(-w/2+.04,0,-d+.01))
    for x0,x1 in ((-w/2,-w/2+.05),(w/2-.05,w/2)): g.box(x0,x1,0,hd,-d,-d+.09,l,c*.8,skip='kb')
    g.box(-w/2,w/2,hd-.06,hd+.04,-d,-d+.10,l,c*.8,skip='k')
    if arch:
        x,y=arcpts(w,hd,arch,12,pointed)
        for i in range(12): g.quad((x[i],hd,-d+.02),(x[i+1],hd,-d+.02),(x[i+1],y[i+1],-d+.02),(x[i],y[i],-d+.02),'plain',GLS,n=(0,0,1),k=.6)
        for a in np.linspace(.25,np.pi-.25,6): p=(-math.cos(a)*w*.47,hd+math.sin(a)*arch*.92,-d+.04);g.tube([(0,hd,-d+.04),p],.016,l,c*.85,4)
        spandrel(g,w,hd,arch,h,0,wl,wt,12,pointed);intrados(g,w,hd,arch,-d,0,wl,np.asarray(wt)*.96,12,pointed)
    if stone==1:
        if arch: voussoir(g,w,hd,arch,0,.05,.22,11,pointed,legs=hd,seed=seed)
        else:
            voussoir(g,w,hd,0,0,.05,.2,1,0,legs=hd,seed=seed);g.box(-w/2-.26,w/2+.26,h,h+.24,-.02,.07,'ashlar',STO,.014,skip='k');g.box(-w/2-.34,w/2+.34,h+.24,h+.32,-.02,.14,'ashlar',STO*1.05,.014,skip='k')
    elif stone==2: g.box(-w/2-.18,w/2+.18,h,h+.2,-.04,.04,'wood',WDK*1.2,.01,skip='k')
    if step: g.box(-w/2-.12,w/2+.12,-.02,.09,-.06,.26,'ashlar',STO*.95,.015,skip='kb')
    return g
def niche(w=2.2,h=3.0,arch=1.,d=.3,back='tiles',tb=W,pointed=.35,seed=0,frame=1,bl=STO,wt=PL,wl='plaster'):
    """blind arch"""
    g=G();hd=h-arch;reveal(g,w,h,d,top=False);x,y=arcpts(w,hd,arch,12,pointed);g.quad((-w/2,0,-d),(w/2,0,-d),(w/2,hd,-d),(-w/2,hd,-d),back,tb,uv=[(-w/2,0),(w/2,0),(w/2,hd),(-w/2,hd)])
    for i in range(12): g.quad((x[i],hd,-d),(x[i+1],hd,-d),(x[i+1],y[i+1],-d),(x[i],y[i],-d),back,tb,n=(0,0,1),uv=[(x[i],hd),(x[i+1],hd),(x[i+1],y[i+1]),(x[i],y[i])])
    spandrel(g,w,hd,arch,h,0,wl,wt,12,pointed);intrados(g,w,hd,arch,-d,0,wl,np.asarray(wt)*.96,12,pointed)
    if frame: voussoir(g,w,hd,arch,0,.045,.2,13,pointed,t=bl,legs=hd,seed=seed)
    return g
def rail(g,x0,x1,z,h=.95,t=IRON,step=.15,y=0.,ax='x'):
    n=max(2,round(abs(x1-x0)/step));f=lambda a,b,c,d,e,q,**k:g.box(a,b,c,d,e,q,'metal',t,**k) if ax=='x' else g.box(e,q,c,d,a,b,'metal',t,**k)
    f(x0,x1,y+h-.035,y+h,z-.022,z+.022);f(x0,x1,y+.08,y+.105,z-.012,z+.012)
    for i in range(n+1): x=x0+(x1-x0)*i/n;f(x-.009,x+.009,y+(.0 if i%n==0 else .10),y+h-.03,z-.009,z+.009,skip='tblr' if ax=='x' else 'tbfk')
def balcony(w=2.6,d=1.0,col=TEAL,seed=0,wood=0):
    """slab with corbels and railing, tall door-window behind it; origin at the slab top"""
    g=G();r=rnd(seed);g.box(-w/2,w/2,-.14,0,-.02,d,'ashlar',STO,.02,skip='k');n=3 if w>2.2 else 2
    for i in range(n): x=-w/2+.22+(w-.44)*i/(n-1);g.box(x-.075,x+.075,-.36,-.14,-.02,d*.55,'ashlar',STO*.94,.02,skip='kt');g.box(x-.06,x+.06,-.56,-.36,-.02,d*.28,'ashlar',STO*.9,.02,skip='kt')
    if wood:
        c=np.asarray(col)
        for x in (-w/2+.04,w/2-.04): g.box(x-.04,x+.04,0,1.0,d-.09,d-.01,'pwood',c,skip='b')
        for a,b,e,f in ((-w/2,w/2,d-.08,d-.02),): g.box(a,b,.94,1.02,e,f,'pwood',c);g.box(a,b,.06,.12,e,f,'pwood',c)
        for i in range(int(w/.16)): x=-w/2+.08+i*.16;g.box(x,x+.055,.12,.94,d-.065,d-.035,'pwood',c*.95,skip='tb')
        for s in (-1,1):
            x=s*(w/2-.035);g.box(x-.03,x+.03,.94,1.02,0,d-.08,'pwood',c);g.box(x-.03,x+.03,.06,.12,0,d-.08,'pwood',c)
            for i in range(int(d/.16)): z=.05+i*.16;g.box(x-.015,x+.015,.12,.94,z,z+.055,'pwood',c*.95,skip='tb')
    else:
        rail(g,-w/2+.03,w/2-.03,d-.04)
        for s in (-1,1): rail(g,.0,d-.04,s*(w/2-.03),ax='z')
    # pots
    for i in range(r.integers(1,4)): x=(r.random()-.5)*(w-.6);pot(g,x,0,d-.22,.15+.05*r.random(),r)
    return g
def pot(g,x,y,z,s,r,plant=True):
    t=ramp_([(0,'9a5a3a'),(.5,'b0704a'),(1,'c58a62')],r.random());L=G();L.lathe([(0,0),(s*.55,0),(s*.8,s*1.1),(s*.92,s*1.12),(s*.92,s*1.3),(s*.78,s*1.3),(s*.72,s*1.1),(0,s*1.1,hx('4a3a2a'))],'plain',t,9)
    if plant:
        for i in range(6):
            a=r.random()*6.28;l=s*(1.4+1.6*r.random());b=(math.cos(a),math.sin(a));p0=np.array([0,s*1.1,0]);p1=np.array([b[0]*l*.35,s*1.1+l*.75,b[1]*l*.35]);p2=np.array([b[0]*l*.9,s*1.1+l*(.55+.3*r.random()),b[1]*l*.9]);w=np.array([-b[1],0,b[0]])*s*.16;c=ramp_([(0,'4a6a34'),(1,'86a054')],r.random())
            for q in (1,-1): L.quad(p0-w*.4,p0+w*.4,p1+w,p1-w,'plain',c) if q>0 else L.quad(p0+w*.4,p0-w*.4,p1-w,p1+w,'plain',c*.85);L.add([p1-w*q,p1+w*q,p2],np.tile(np.cross(2*w*q,p2-p1)+1e-9,(3,1)),np.zeros((3,2)),[(0,1,2)],'plain',c*1.1)
    g.join(L,mv(x,y,z))
def ramp_(st,t): x=[q[0] for q in st];c=np.array([hx(q[1]) for q in st]);return np.array([np.interp(t,x,c[:,i]) for i in range(3)])
def oriel(w=2.0,h=2.2,d=.8,col=BROWN,seed=0):
    """closed wooden bay with lattices"""
    g=G();c=np.asarray(col);r=rnd(seed);g.box(-w/2,w/2,-.10,0,-.02,d+.03,'wood',c*.9,.015,skip='k')
    for x in (-w/2+.2,w/2-.2): g.box(x-.05,x+.05,-.5,-.1,-.02,.09,'wood',c*.85,skip='k');g.tube([(x,-.45,.05),(x,-.12,d-.12)],.045,'wood',c*.85,4)
    def face(a,b,y0,y1,fn):
        """panel of a side: boards below, lattice above"""
        L=G();W_=b-a;L.box(0,W_,0,.62,-.03,0,'wood',c,skip='k');n=max(2,round(W_/.5))
        for i in range(n): x0=W_*i/n+.05;x1=W_*(i+1)/n-.05;L.box(x0,x1,.08,.54,0,.022,'wood',c*1.1,.012,skip='k')
        L.quad((0,.62,-.05),(W_,.62,-.05),(W_,h-.12,-.05),(0,h-.12,-.05),'atl',W,uv=atl('latt',0,0,min(1,W_/1.3),1))
        for i in range(n+1): x=W_*i/n;L.box(max(0,x-.035),min(W_,x+.035),.62,h-.12,-.05,.012,'wood',c*.95,skip='k')
        L.box(0,W_,.60,.67,-.03,.03,'wood',c*.95,skip='k');L.box(0,W_,h-.19,h-.1,-.03,.03,'wood',c*.95,skip='k');L.box(0,W_,(h+.5)/2-.03,(h+.5)/2+.03,-.04,.014,'wood',c*.95,skip='k');g.join(L,fn)
    face(-w/2,w/2,0,h,mv(-w/2,0,d));face(0,d,0,h,mv(-w/2,0,0,ry=-math.pi/2));face(0,d,0,h,mv(w/2,0,d,ry=math.pi/2))
    # roof
    e=.14;P=[(-w/2-e,h-.1,d+e),(w/2+e,h-.1,d+e),(w/2+e*.3,h+.28,-.01),(-w/2-e*.3,h+.28,-.01)];g.quad(*P,'wood',c*1.02,uv=[(0,0),(w,0),(w,1),(0,1)]);g.quad(P[1],P[0],(-w/2-e,h-.1,0),(w/2+e,h-.1,0),'wood',c*.6)
    for s in (-1,1): A=[(s*(w/2+e),h-.1,d+e),(s*(w/2+e),h-.1,-.01),(s*(w/2+e*.3),h+.28,-.01)];n=np.array([s,.35,0]);g.add(A,np.tile(n/np.linalg.norm(n),(3,1)),[(0,0),(.9,0),(.9,.4)],[(0,1,2)],'wood',c*.9)
    return g
def awning(w=3.,d=1.5,drop=.55,c1='b5452f',c2='efe3c6',seed=0,stripe=.25,fr=.22,post=None):
    """cloth over a frame with hanging edge; origin at the upper edge on the wall"""
    g=G();n=max(4,round(w/stripe));n+=n%2==0;c=[hx(c1),hx(c2)];x=np.linspace(-w/2,w/2,n+1);m=5;t=np.linspace(0,1,m)
    for i in range(n):
        P=np.zeros((m,2,3));sag=lambda s:-.10*math.sin(s*math.pi)
        for a in range(m): P[a,0]=(x[i],-drop*t[a]+sag(t[a]),d*t[a]);P[a,1]=(x[i+1],-drop*t[a]+sag(t[a]),d*t[a])
        g.sheet(P,'cloth',c[i%2],two=True,flip=True)
        y=-drop;xm=(x[i]+x[i+1])/2;b=fr*(.85+.15*(i%2))
        for q in (1,-1):
            A=[(x[i],y,d+.005*q),(x[i+1],y,d+.005*q),(x[i+1],y-b*.6,d+.005*q),(xm,y-b,d+.005*q),(x[i],y-b*.6,d+.005*q)];g.add(A,np.tile((0,0,float(q)),(5,1)),[(p[0],p[1]) for p in A],[(0,2,1),(0,3,2),(0,4,3)],'cloth',c[i%2]*.95)
    for s in (-1,1): X=s*(w/2+.022);g.tube([(X,-.02,0),(X,-drop-.02,d)],.018,'metal',IRON,5);g.tube([(X,-drop-.35,0) if post is None else (s*post[0],post[1],post[2]),(X,-drop*.62-.04,d*.62)],.014,'metal',IRON,4)
    g.tube([(-w/2,-drop,d),(w/2,-drop,d)],.018,'metal',IRON,5);return g
def lantern(seed=0,h=.55):
    """wall lantern on a bracket; light glass"""
    g=G();g.box(-.05,.05,-.16,.16,0,.02,'metal',IRON,skip='k');g.tube([(0,.05,.02),(0,.16,.12),(0,.20,.26),(0,.17,.36)],.013,'metal',IRON,5);L=G();a=np.linspace(0,2*np.pi,7)
    L.lathe([(0,.0),(.07,.0),(.075,.02),(.06,.03)],'metal',IRON,6);L.lathe([(.055,.03),(.085,.25)],'plain',hx('ffd9a0'),6,k=-1.);L.lathe([(.11,.25),(.115,.27),(.04,.35),(.02,.37),(.02,.41),(0,.42)],'metal',IRON*1.1,6);L.lathe([(0,.249),(.11,.25)],'metal',IRON*.7,6)
    for q in a[:-1]: L.tube([(.057*math.sin(q),.03,.057*math.cos(q)),(.088*math.sin(q),.25,.088*math.cos(q))],.007,'metal',IRON,3)
    g.join(L,mv(0,-.25,.36));return g
def bulb(seed=0):
    """caged lamp for tunnels (on the wall)"""
    g=G();g.lathe([(0,0),(.09,0),(.09,.03),(.07,.05)],'metal',IRON*1.3,8);g.lathe([(.055,.05),(.062,.09),(.055,.14),(.03,.17),(0,.18)],'plain',hx('ffe2b0'),8,k=-1.)
    for q in range(4): a=q*math.pi/4;g.tube([(.075*math.cos(a),.04,.075*math.sin(a)),(.08*math.cos(a),.12,.08*math.sin(a)),(.045*math.cos(a),.19,.045*math.sin(a)),(-.045*math.cos(a),.19,-.045*math.sin(a)),(-.08*math.cos(a),.12,-.08*math.sin(a)),(-.075*math.cos(a),.04,-.075*math.sin(a))],.006,'metal',IRON,3)
    o=G();o.join(g,mv(0,0,0,rx=math.pi/2));return o
def pipe(h=4.,seed=0,t=None):
    g=G();c=hx('8a8478') if t is None else hx(t);g.tube([(0,0,.09),(0,h,.09)],.045,'metal',c,7)
    y=.4
    while y<h: g.lathe([(.055,y),(.055,y+.05)],'metal',c*.8,7,c=(0,.09));g.box(-.07,.07,y+.01,y+.04,0,.05,'metal',c*.7,skip='k');y+=1.6
    g.tube([(0,.02,.09),(0,-.05,.13),(0,-.09,.24)],.045,'metal',c,7);return g
def ebox(seed=0):
    g=G();g.box(-.22,.22,0,.6,0,.16,'metal',hx('8f958c'),.012,skip='k');g.box(-.19,.19,.03,.57,.16,.172,'metal',hx('9ba197'),.006,skip='k');g.box(.13,.16,.26,.36,.172,.19,'metal',IRON,skip='k');g.quad((-.10,.36,.1735),(.04,.36,.1735),(-.03,.5,.1735),(-.03,.5,.1735),'plain',hx('d8b23a'));g.tube([(-.1,.6,.08),(-.1,1.6,.03)],.016,'plain',hx('2a2a2a'),5);g.tube([(.08,.6,.08),(.08,2.2,.03)],.02,'metal',hx('8a8478'),5);return g
def viga(seed=0,l=.42):
    g=G();r=rnd(seed);R=.075+.02*r.random();g.lathe([(R,0),(R*.96,l),(R*.80,l+.015),(0,l+.02)],'wood',WDK*(1.1+.3*r.random()),8);o=G();o.join(g,mv(0,0,-.04,rx=math.pi/2,rz=r.random()*6));return o
def roller(w=2.6,h=2.5,d=.14,col='7d8a86',seed=0):
    """metal shutter of a shop"""
    g=G();reveal(g,w,h,d);c=hx(col);n=int(h/.11);P=[];V=[]
    for i in range(n):
        y0,y1=h*i/n,h*(i+1)/n;g.quad((-w/2,y0,-d),(w/2,y0,-d),(w/2,(y0+y1)/2,-d+.028),(-w/2,(y0+y1)/2,-d+.028),'metal',c*.90,uv=[(0,y0),(w,y0),(w,y0+.05),(0,y0+.05)]);g.quad((-w/2,(y0+y1)/2,-d+.028),(w/2,(y0+y1)/2,-d+.028),(w/2,y1,-d),(-w/2,y1,-d),'metal',c*1.05,uv=[(0,y0+.05),(w,y0+.05),(w,y1),(0,y1)])
    g.box(-w/2,-w/2+.06,0,h,-d,-.02,'metal',c*.7,skip='k');g.box(w/2-.06,w/2,0,h,-d,-.02,'metal',c*.7,skip='k');g.box(-w/2,w/2,0,.08,-d,-d+.06,'metal',c*.75,skip='k');g.box(-w/2-.12,w/2+.12,h-.02,h+.3,-.02,.16,'metal',c*.95,.02,skip='k');return g
def sign(k,w=1.9,h=.72,seed=0):
    g=G();g.box(-w/2,w/2,0,h,.02,.07,'wood',WDK,skip='kf');g.quad((-w/2,0,.071),(w/2,0,.071),(w/2,h,.071),(-w/2,h,.071),'atl',W,uv=atl(k));return g
def carp(k='carp1',w=1.4,h=2.6,seed=0):
    """carpet on a rod"""
    g=G();n=7;x=np.linspace(-w/2,w/2,n);y=np.linspace(h,0,4);r=rnd(seed);z=.05+.03*np.sin(x*7+r.random()*6);P=np.array([[(a,b,.06+(c-.05)*(1-b/h*.7)) for a,c in zip(x,z)] for b in y]);u=atl(k);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*(a+w/2)/w,u[0,1]+(u[3,1]-u[0,1])*b/h) for a in x] for b in y]);g.sheet(P,'atl',W,uv=uv,flip=True);g.tube([(-w/2-.1,h+.01,.06),(w/2+.1,h+.01,.06)],.018,'wood',WDK,5,cap=True)
    for s in (-1,1): g.box(s*(w/2+.02)-.012,s*(w/2+.02)+.012,h-.01,h+.03,0,.08,'metal',IRON,skip='k')
    return g
