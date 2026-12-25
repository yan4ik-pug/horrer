"""things of the oasis palace: horseshoe arches, columns, domes, screens, gardens, tents, water"""
from kit2 import *
from kit3 import *
WHP=hx('f3eadb');MAR=hx('efe9dd');TUR=hx('2f8a8e');GLD2=hx('caa04a');WDD=np.array([.60,.47,.36]);RVO=hx('b8664a');CRM=hx('efe0c2')
# ------------------------------------------------------------- arches
def hspts(w,h,e=.13,n=18,lob=0,c=.10):
    """horseshoe: from the left foot over the top to the right foot; h = top; e = how far the feet stand in (share of the radius); lob = scallops"""
    R=w/2;ph=math.acos(1-e);yc=h-R;m=max(n,lob*6) if lob else n;s=np.unique(np.concatenate([np.linspace(0,1,m+1),[(math.pi*.25+ph)/(math.pi+2*ph),(math.pi*.75+ph)/(math.pi+2*ph)]]));a=math.pi+ph-s*(math.pi+2*ph);r=np.full(len(s),R)
    if lob: r=R*(1-c*(1-np.abs(np.sin(lob*np.pi*s))))
    return np.cos(a)*r,yc+np.sin(a)*r,a,yc
def hsface(g,w,h,z,l,t,sg=1,e=.13,lob=0,ytop=None,x0=None,x1=None,uo=0.):
    """wall round the arch up to ytop and out to x0..x1 (default: the clear opening); returns the height of the feet"""
    X,Y,a,yc=hspts(w,h,e,18,lob);R=w/2;x0=-R if x0 is None else x0;x1=R if x1 is None else x1;ytop=h if ytop is None else ytop;ys=Y[0];Q=[]
    for q in a:
        c,s=math.cos(q),math.sin(q);k=[]
        if c<-1e-6: k.append(x0/c)
        if c>1e-6: k.append(x1/c)
        if s>1e-6: k.append((ytop-yc)/s)
        if s<-1e-6: k.append((ys-yc)/s if abs(c)<1e-6 else 1e9)
        k=min(k);Q.append((k*c,max(yc+k*s,ys)))
    Q[0]=(x0,ys);Q[-1]=(x1,ys);cs=[(x0,ytop),(x1,ytop)]
    for i in range(len(a)-1):
        P=[(X[i],Y[i]),(X[i+1],Y[i+1]),Q[i+1],Q[i]]
        # corner of the rectangle between two rays
        for cx,cy in cs:
            if (abs(Q[i][0]-cx)<1e-6 and abs(Q[i+1][1]-cy)<1e-6 and Q[i][1]<cy-1e-6 and Q[i+1][0]!=cx) or (abs(Q[i+1][0]-cx)<1e-6 and abs(Q[i][1]-cy)<1e-6 and Q[i+1][1]<cy-1e-6 and Q[i][0]!=cx): P=[P[0],P[1],Q[i+1],(cx,cy),Q[i]]
        P=np.array(P);V=np.c_[P,np.full(len(P),z)];F=[(0,j,j+1) for j in range(1,len(P)-1)];g.add(V,np.tile((0,0,float(sg)),(len(P),1)),P*[sg,1]+[uo,0],F if sg>0 else [f[::-1] for f in F],l,t)
    return ys
def hsintr(g,w,h,z0,z1,l,t,e=.13,lob=0):
    X,Y,a,yc=hspts(w,h,e,18,lob);P=np.stack([np.stack([X,Y,np.full(len(X),z)],1) for z in (z1,z0)])
    if lob:
        for i in range(len(X)-1): n=np.array([-(Y[i+1]-Y[i]),X[i+1]-X[i]]);n=n/(np.linalg.norm(n)+1e-9);g.quad((X[i],Y[i],z1),(X[i+1],Y[i+1],z1),(X[i+1],Y[i+1],z0),(X[i],Y[i],z0),l,t,n=(-n[0]*-1*-1 if 0 else n[0]*-1,-n[1],0))
    else: g.sheet(P,l,t,flip=True)
def hsring(g,w,h,z,b,d,l,ts,e=.13,n=None,sg=1,lob=0):
    """ring of stones round the arch, colours in turn; d = how far it comes out"""
    R=w/2;ph=math.acos(1-e);yc=h-R;n=n or max(9,int(w*5)|1);a=np.linspace(math.pi+ph,-ph,n+1);r=R*(1.0 if not lob else .905)
    for i in range(n):
        q=np.linspace(a[i],a[i+1],3);p=[(math.cos(k)*r,yc+math.sin(k)*r) for k in q];o=[(math.cos(k)*(R+b),yc+math.sin(k)*(R+b)) for k in q];t=ts[i%len(ts)]
        for j in range(2): P=[(*p[j],z+sg*d),(*p[j+1],z+sg*d),(*o[j+1],z+sg*d),(*o[j],z+sg*d)];uv=np.array([(k[0]+i*.37,k[1]) for k in P]);g.quad(*(P if sg>0 else P[::-1]),l,t,uv=uv if sg>0 else uv[::-1],n=(0,0,sg));c=(math.cos((q[j]+q[j+1])/2),math.sin((q[j]+q[j+1])/2));g.quad((*o[j],z+sg*d),(*o[j+1],z+sg*d),(*o[j+1],z),(*o[j],z),l,np.asarray(t)*.95,n=(c[0],c[1],0))
def colm(h=2.6,R=.155,seed=0,t=None,base=1,cap=.46):
    """round marble column with a carved capital"""
    g=G();t=MAR if t is None else np.asarray(t);b=.0
    if base: g.box(-R*1.55,R*1.55,0,.12,-R*1.55,R*1.55,'ashlar',t*.98,.015,skip='b');g.lathe([(R*1.42,.12),(R*1.5,.17),(R*1.32,.21),(R*1.12,.24),(R*1.26,.28),(R*1.06,.33)],'plain',t,12);b=.33
    y=h-cap;g.lathe([(R,b),(R*.985,b+(y-b)*.5),(R*.93,y)],'plain',t*.97,12);g.lathe([(R*.93,y),(R*1.10,y+.03),(R*.96,y+.07)],'plain',t,12);g.lathe([(R*.96,y+.07),(R*1.18,y+cap*.52),(R*1.62,y+cap-.10)],'carv',t,12);g.box(-R*1.75,R*1.75,h-.11,h,-R*1.75,R*1.75,'ashlar',t,.018);return g
def arcm(w=2.6,h=3.3,top=4.2,th=.42,seed=0,lob=0,col='twin',wall='plaster',t=None,band=1,ring=1):
    """bay of an arcade: arch between two columns, wall on top; the left column belongs to it, x = 0..w"""
    g=G();t=WHP if t is None else np.asarray(t);pw=.44;ow=w-pw;L=G();z=th/2;ys=hsface(L,ow,h,z,'carv' if band else wall,t,1,ytop=top-.42 if band else top,x0=-w/2,x1=w/2,lob=lob);hsface(L,ow,h,-z,'carv' if band else wall,t,-1,ytop=top-.42 if band else top,x0=-w/2,x1=w/2,lob=lob);hsintr(L,ow,h,-z,z,wall,t*1.02,lob=lob)
    if band:
        for s in (1,-1): y=top-.42;P=[(-w/2,y,s*(z+.0)),(w/2,y,s*z),(w/2,top,s*z),(-w/2,top,s*z)];u=atl('band');k=w/4.;u2=np.array([(u[0,0]+(u[1,0]-u[0,0])*q[0],u[0,1]+(u[3,1]-u[0,1])*q[1]) for q in ((0,0),(min(k,1),0),(min(k,1),1),(0,1))]);L.quad(*(P if s>0 else P[::-1]),'atl',W,uv=u2 if s>0 else u2[::-1],n=(0,0,s));L.box(-w/2,w/2,y-.045,y+.02,*sorted((s*(z-.01),s*(z+.035))),'plain',MAR,skip='lr');L.box(-w/2,w/2,top-.05,top+.03,*sorted((s*(z-.01),s*(z+.05))),'plain',MAR,skip='lr')
    if ring:
        for s in (1,-1): hsring(L,ow,h,s*z,.21,.022,'plaster',(CRM,RVO),sg=s,lob=lob)
    R=ow/2;e=R*.13;xf=w/2-(w/2-(R-e)) # feet stand on the capitals
    g.join(L,mv(w/2,0,0));c=colm(ys,.125 if col=='twin' else .16,seed)
    if col=='twin': [g.join(c,mv(0,0,s*(z-.13))) for s in (1,-1)];g.box(-pw/2-.10,pw/2+.10,ys-.10,ys,-z-.03,z+.03,'ashlar',MAR,.015)
    else: g.join(c)
    return g
def arcend(h=3.3,w=2.6,th=.42,seed=0,col='twin'):
    """last column of an arcade"""
    g=G();ow=w-.44;ys=h-ow/2-math.sin(math.acos(1-.13))*ow/2;c=colm(ys,.125 if col=='twin' else .16,seed);z=th/2
    if col=='twin': [g.join(c,mv(0,0,s*(z-.13))) for s in (1,-1)];g.box(-.32,.32,ys-.10,ys,-z-.03,z+.03,'ashlar',MAR,.015)
    else: g.join(c)
    return g
def gatef(w=3.6,h=4.2,seed=0,H=5.6,lob=9,b=.9):
    """rich frame of a gate, lies on the wall (z=0): ring, frame of tiles, carved field, little roof"""
    g=G();x=w/2+b;hsring(g,w,h,0,.36,.07,'ashlar',(MAR,RVO*1.05),n=max(13,int(w*4)|1));R=w/2;ph=math.acos(1-.13);ys=h-R-math.sin(ph)*R
    # field of carving over the ring up to the frame
    L=G();hsface(L,w+.72,h+.36,.03,'carv',CRM,1,e=.11,ytop=H-.5,x0=-x+.26,x1=x-.26);g.join(L)
    for s in (-1,1): a,c=sorted((s*x,s*(x-.26)));g.box(a,c,0,H-.24,0,.06,'zel',W,skip='kb');g.box(s*x-.04,s*x+.04,0,H-.24,0,.09,'plain',MAR,skip='kb');g.box(s*(x-.28)-.03,s*(x-.28)+.03,0,H-.5,0,.085,'plain',MAR,skip='kb')
    g.box(-x,x,H-.50,H-.24,0,.06,'zel',W,skip='k');g.box(-x-.04,x+.04,H-.24,H-.16,0,.10,'plain',MAR,skip='k');g.box(-x+.28,x-.28,H-.54,H-.48,0,.085,'plain',MAR,skip='k')
    for s in (-1,1): c=colm(ys,.14,seed);g.join(c,mv(s*(w/2-R*.13-.0),0,.15)) if 0 else None
    n=int(x*2/.42)
    for i in range(n+1): q=-x+2*x*i/n;g.box(q-.05,q+.05,H-.14,H+.02,0,.62,'wood',WDD,skip='k')
    g.join(eave(2*x+.3,.85,seed),mv(0,H+.02,0));return g
def eave(L=3.,d=.85,seed=0,t=W,h=.46,ends=1):
    """row of green tiles on boards, comes out of the wall; y=0 at the outer lower edge"""
    g=G();n=max(2,int(L/.30));s=np.hypot(h,d)
    g.quad((-L/2,0,d),(L/2,0,d),(L/2,h,0),(-L/2,h,0),'roofg',t,uv=[(-L/2,0),(L/2,0),(L/2,s),(-L/2,s)]);g.quad((L/2,-.05,d),(-L/2,-.05,d),(-L/2,h-.10,0),(L/2,h-.10,0),'wood',WDD*1.1)
    # round ends of the tiles
    p=2.6/12;k0=math.ceil((-L/2)/p-.5);k=k0
    while (k+.5)*p<L/2-.02:
        x=(k+.5)*p;q=np.linspace(0,np.pi,5);r=.072;P=[(x-math.cos(v)*r,math.sin(v)*r-.01) for v in q]
        for i in range(4): g.quad((*P[i],d+.03),(*P[i+1],d+.03),(P[i+1][0],P[i+1][1]+.19*h/d,d-.16),(P[i][0],P[i][1]+.19*h/d,d-.16),'plain',TUR*np.array([.75,1.05,.82]))
        g.add([(*P[0],d+.03),(*P[1],d+.03),(*P[2],d+.03),(*P[3],d+.03),(*P[4],d+.03)],np.tile((0,0,1.),(5,1)),[(v[0],v[1]) for v in P],[(0,2,1),(0,3,2),(0,4,3)],'plain',TUR*.42);k+=1
    g.box(-L/2,L/2,-.07,.0,d-.05,d+.0,'wood',WDD,skip='');
    for s_ in (-1,1): g.quad(*([(s_*L/2,-.05,d),(s_*L/2,0,d),(s_*L/2,h,0),(s_*L/2,h-.10,0)]),'wood',WDD,n=(s_,0,0))
    g.lathe([(.07,0),(.07,.01)],'plain',TUR,4) if 0 else None;return g
def merl(L=3.,seed=0,t=None,d=.30):
    """stepped teeth on the edge of a roof, y=0 at the top of the wall, comes back from z=0"""
    g=G();t=WHP if t is None else np.asarray(t);n=max(1,round(L/.95));b=L/n;g.box(-L/2,L/2,-.02,.16,-d,.03,'plaster',t*1.02)
    for i in range(n):
        x=-L/2+b*(i+.5)
        for w,y0,y1 in ((.36,.16,.40),(.24,.40,.62),(.12,.62,.82)): g.box(x-b*w,x+b*w,y0,y1,-d+.03,0,'plaster',t*(1.02 if y0>.3 else 1.),skip='b')
    return g
def frieze(L=3.,h=.55,seed=0,k='carv'): g=G();g.box(-L/2,L/2,0,h,0,.03,k,CRM if k=='carv' else W,skip='kb');[g.box(-L/2,L/2,y-.035,y+.035,0,.065,'plain',MAR,skip='k') for y in (0,h)];return g
def winR(w=1.05,h=1.75,d=.2,seed=0,kind=0,lob=0):
    """round-topped window: 0 coloured glass with a grille, 1 wooden screen, 2 twin arches on a small column"""
    g=G();r=rnd(seed);reveal(g,w,h,d,WHP*.98,'plaster')
    if kind==2:
        for s in (-1,1):
            L=G();hsface(L,w/2-.05,h-.10,-.02,'plaster',WHP,1,ytop=h,x0=-w/4,x1=w/4);hsintr(L,w/2-.05,h-.10,-.14,-.02,'plaster',WHP);g.join(L,mv(s*w/4,0,0))
        g.join(colm(h-.10-(w/4-.025)*1.5,.055,seed,cap=.22),mv(0,0,-.08));u=atl('glassc')
        for s in (-1,1): x0,x1=sorted((s*.02,s*(w/2)));g.quad((x0,0,-d+.02),(x1,0,-d+.02),(x1,h,-d+.02),(x0,h,-d+.02),'atl',W*.92,uv=u,k=.35)
    else:
        hsface(g,w,h,-.0,'plaster',WHP,1,ytop=h,e=.02);hsintr(g,w,h,-d,0,'plaster',WHP,e=.02);k='glassc' if kind==0 else 'mash';u=atl(k);z=-d+.02 if kind==0 else -.07
        if kind==1: g.quad((-w/2,0,-d+.01),(w/2,0,-d+.01),(w/2,h,-d+.01),(-w/2,h,-d+.01),'plain',hx('1c2226'));u=atl(k,0,0,1,1);g.quad((-w/2,0,z),(w/2,0,z),(w/2,h*.55,z),(-w/2,h*.55,z),'atl',W,uv=u,k=2.);g.quad((-w/2,h*.55,z),(w/2,h*.55,z),(w/2,h,z),(-w/2,h,z),'atl',W,uv=atl(k,0,0,1,.8),k=2.)
        else:
            g.quad((-w/2,0,z),(w/2,0,z),(w/2,h,z),(-w/2,h,z),'atl',W,uv=u,k=.35)
            if seed%2:
                for i in range(4): x=-w/2+w*(i+.5)/4;g.tube([(x,.0,-.05),(x,h-.12-abs(x)*.5,-.05)],.012,'metal',IRON,4)
                for y in (.35,.95): g.box(-w/2,w/2,y-.012,y+.012,-.062,-.038,'metal',IRON,skip='lr')
    hsring(g,w,h,0,.15,.03,'plaster',(CRM,RVO) if seed%3 else (TUR*1.1,CRM),e=.02,n=13);g.box(-w/2-.16,w/2+.16,-.09,0,-.02,.10,'ashlar',MAR,.012,skip='k');return g
def mashr(w=1.9,h=2.3,d=.72,seed=0):
    """wooden bay with screens on brackets, y=0 at its floor"""
    g=G();c=WDD*1.15;g.box(-w/2-.05,w/2+.05,-.08,.02,0,d+.05,'wood',c,.012,skip='k');u=atl('mash')
    for x in (-w/2+.12,0,w/2-.12): g.tube([(x,-.08,d*.86),(x,-.34,d*.55),(x,-.62,.03)],.045,'wood',c*.9,5)
    y0,y1=.02,h*.34
    for a in range(int(w/.42)+1): x=-w/2+.06+(w-.12)*a/int(w/.42);g.box(x-.045,x+.045,.02,h-.25,d-.09,d,'wood',c,skip='tb')
    g.box(-w/2+.02,w/2-.02,.02,y1,d-.05,d-.03,'carv',WDD*1.5,skip='kb')
    for s in (-1,1): g.box(*sorted((s*(w/2-.03),s*(w/2-.05))),.02,y1,.0,d-.05,'carv',WDD*1.5,skip='kb');z0=0;P=[(s*(w/2-.03),y1,d-.03),(s*(w/2-.03),y1,0),(s*(w/2-.03),h-.25,0),(s*(w/2-.03),h-.25,d-.03)];g.quad(*(P if s>0 else P[::-1]),'atl',W*1.05,uv=atl('mash',0,0,.42,.95),n=(s,0,0),k=2.);g.box(*sorted((s*(w/2-.09),s*w/2)),.02,h-.25,0,.09,'wood',c,skip='tbk')
    g.quad((-w/2+.03,y1,d-.03),(w/2-.03,y1,d-.03),(w/2-.03,h-.25,d-.03),(-w/2+.03,h-.25,d-.03),'atl',W*1.05,uv=u,n=(0,0,1),k=2.);g.quad((-w/2+.06,y1,.12),(w/2-.06,y1,.12),(w/2-.06,h-.25,.12),(-w/2+.06,h-.25,.12),'plain',hx('1a1c1e'))
    for y,o in ((y1,.03),(h-.29,.05),(h*.67,.02)): g.box(-w/2-o,w/2+o,y-.04,y+.04,.0,d+o,'wood',c*1.05,.008,skip='k')
    L=eave(w+.24,d+.22,seed);g.join(L,mv(0,h-.20,0));return g
def doorR(w=2.2,h=3.1,d=.28,seed=0,col='6a4a30',open_=0):
    """big round-topped door: two leaves with carved panels and studs, frame of tiles"""
    g=G();c=hx(col);reveal(g,w,h,d,WHP*.96,'plaster');hsface(g,w,h,0,'plaster',WHP,1,ytop=h,e=.06);hsintr(g,w,h,-d,0,'plaster',WHP,e=.06);z=-d+.02;r=rnd(seed)
    g.quad((-w/2,0,z),(w/2,0,z),(w/2,h,z),(-w/2,h,z),'wood',c*1.1)
    for s in (-1,1):
        x0,x1=sorted((s*.02,s*(w/2-.02)));g.box(x0,x1,0,h,z,z+.05,'wood',c*1.25,skip='kb',grain='y');n=4
        for j in range(n):
            y0,y1=.12+j*(h-.5)/n,.12+(j+1)*(h-.5)/n-.08;g.box(x0+.10,x1-.10,y0,y1,z+.05,z+.075,'carv' if j%2 else 'wood',c*1.65 if j%2 else c*1.05,skip='k')
            for q in (x0+.055,x1-.055): g.box(q-.025,q+.025,(y0+y1)/2-.025,(y0+y1)/2+.025,z+.05,z+.09,'metal',GLD2*.75,skip='k')
        g.tube([(s*.16+.06*math.sin(q),h*.40-.07*math.cos(q),z+.10) for q in np.linspace(0,6.28,8)],.012,'metal',GLD2*.8,4)
    g.box(-.03,.03,0,h,z+.05,z+.085,'wood',c*.95,skip='kb');hsring(g,w,h,0,.20,.04,'plaster',(CRM,RVO),e=.06);g.box(-w/2-.1,w/2+.1,-.02,.06,-.02,.22,'ashlar',MAR,.012,skip='kb');return g
# ------------------------------------------------------------- roofs, towers
def domeR(R=3.,seed=0,kind='tur',drum=1.1,n=24,fin=1):
    """dome on a drum with coloured windows; kind: tur glazed ribs, white plaster, tile zellige"""
    g=G();g.lathe([(R*1.10,0),(R*1.10,.18),(R*1.03,.22),(R*1.03,drum-.18),(R*1.09,drum-.14),(R*1.09,drum),(R*1.0,drum+.03)],'plaster',WHP,n);m=8;u=atl('glassc')
    if drum>.9:
        for i in range(m): a=2*math.pi*(i+.5)/m;L=G();w,h=min(.62,R*.34),drum-.42;L.quad((-w/2,.24,.02),(w/2,.24,.02),(w/2,.24+h,.02),(-w/2,.24+h,.02),'atl',W,uv=u);g.join(L,mv(math.sin(a)*R*1.04,0,math.cos(a)*R*1.04,ry=a))
    q=np.linspace(0,1,11);P=[(R*math.cos(v*math.pi/2)**.86*(1+.05*math.sin(v*math.pi)),drum+R*1.04*math.sin(v*math.pi/2)**.94) for v in q];P[-1]=(0,P[-1][1]);l,t={'tur':('plain',TUR),'white':('plaster',WHP),'tile':('zel',W*.95)}[kind];g.lathe(P,l,t,n,k=.45 if kind!='white' else 0.)
    if kind=='tur':
        for i in range(12):
            a=2*math.pi*i/12;g.tube([(math.sin(a)*(p[0]+.01),p[1],math.cos(a)*(p[0]+.01)) for p in P[:-1]],R*.028,'plain',TUR*1.18,4,k=.4)
    g.lathe([(R*1.06,drum-.02),(R*1.075,drum+.05),(R*1.02,drum+.12)],'metal' if kind!='white' else 'plaster',GLD2*.95 if kind!='white' else MAR,n,k=.35 if kind!='white' else 0.)
    if fin: y=P[-1][1];[g.lathe([(0,y+a),(b*.7,y+a+b*.3),(b,y+a+b),(b*.7,y+a+b*1.7),(0,y+a+2*b)],'metal',GLD2,8,k=.6) for a,b in ((-.05,.17*R/3+.05),(.38*R/3+.05,.12*R/3+.04),(.70*R/3+.08,.08*R/3+.03))];g.tube([(0,y,0),(0,y+1.05*R/3+.3,0)],.02,'metal',GLD2,4)
    return g
def pyrroof(w=4.,d=4.,h=1.5,seed=0,ov=.45):
    """four sides of green tiles, y=0 at the wall top"""
    g=G();a,b=w/2+ov,d/2+ov;top=np.array([0,h,0]);s=min(w,d)/2;rx,rz=max(w/2-s,0),max(d/2-s,0);T=[(-rx,h,-rz),(rx,h,-rz),(rx,h,rz),(-rx,h,rz)];B=[(-a,-.18,-b),(a,-.18,-b),(a,-.18,b),(-a,-.18,b)]
    for i,j in ((3,2),(1,0),(2,1),(0,3)):
        P=[np.array(B[i]),np.array(B[j]),np.array(T[j]),np.array(T[i])];e=(P[1]-P[0]);L=np.linalg.norm(e);e/=L;m=(P[2]+P[3])/2-(P[0]+P[1])/2;H=np.linalg.norm(m-e*(m@e));uv=[(p-P[0])@e-L/2 for p in P];v=[0,0,H,H];n=np.cross(P[1]-P[0],m);n/=np.linalg.norm(n);uu=np.c_[uv,v]
        if np.linalg.norm(P[2]-P[3])<1e-6: g.add(P[:3],np.tile(n,(3,1)),uu[:3],[(0,1,2)],'roofg',W)
        else: g.quad(*P,'roofg',W,uv=uu,n=n)
    g.quad((-a,-.20,b),(a,-.20,b),(a,-.20,-b),(-a,-.20,-b),'wood',WDD,n=(0,-1.,0));g.box(-a,a,-.28,-.17,-b,-b+.06,'wood',WDD);g.box(-a,a,-.28,-.17,b-.06,b,'wood',WDD);g.box(-a,-a+.06,-.28,-.17,-b,b,'wood',WDD);g.box(a-.06,a,-.28,-.17,-b,b,'wood',WDD)
    for i in range(4): p,q=np.array(B[i]),np.array(T[i]);g.tube([p+[0,.04,0],(p+q)/2+[0,.06,0],q+[0,.04,0]],.075,'plain',TUR*.72,6)
    if rx+rz>0: g.tube([(-rx,h+.04,-rz),(rx,h+.04,rz)],.09,'plain',TUR*.72,6)
    for p in ({(-rx,-rz),(rx,rz)}): g.lathe([(.13,h+.02),(.08,h+.12),(.14,h+.24),(.05,h+.36),(.08,h+.44),(0,h+.62)],'metal',GLD2,8,c=p,k=.6)
    return g
def towerM(h=20.,w=4.2,seed=0):
    """square tower with panels of net pattern, lantern and green roof"""
    g=G();t=WHP;g.box(-w/2,w/2,-1.,h,-w/2,w/2,'plaster',t,.06,skip='b');g.box(-w/2-.08,w/2+.08,-1.,1.6,-w/2-.08,w/2+.08,'ashlar',CRM,.05,skip='b')
    for s in range(4):
        L=G()
        for y0,y1,k in ((h*.16,h*.36,0),(h*.42,h*.72,1)):
            if k: L.box(-w*.33,w*.33,y0,y1,0,.05,'carv',CRM*1.02,skip='k')
            else: q=winR(1.1,1.9,.2,seed,2);L.join(q,mv(0,y0+.3,.01));L.box(-w*.33,w*.33,y0-.05,y0+.05,0,.08,'plain',MAR,skip='k')
            for x in (-w*.33,w*.33): L.box(x-.05,x+.05,y0,y1,0,.08,'plain',MAR,skip='k')
            for y in (y0,y1): L.box(-w*.33-.05,w*.33+.05,y-.05,y+.05,0,.09,'plain',MAR,skip='k')
        L.box(-w/2,w/2,h*.78,h*.87,0,.04,'zel',W,skip='k');[L.box(-w/2-.04,w/2+.04,y-.05,y+.05,0,.10,'plain',MAR,skip='k') for y in (h*.78,h*.87)];g.join(L,mv(math.sin(s*math.pi/2)*w/2,0,math.cos(s*math.pi/2)*w/2,ry=s*math.pi/2))
        g.join(merl(w,seed),mv(math.sin(s*math.pi/2)*w/2,h,math.cos(s*math.pi/2)*w/2,ry=s*math.pi/2))
    k=w*.52;g.box(-k/2,k/2,h-.1,h+3.4,-k/2,k/2,'plaster',t,.04,skip='b')
    for s in range(4): L=winR(.8,1.7,.16,seed,1);g.join(L,mv(math.sin(s*math.pi/2)*k/2,h+.9,math.cos(s*math.pi/2)*k/2,ry=s*math.pi/2))
    g.join(pyrroof(k,k,1.7,seed,.35),mv(0,h+3.4,0));return g
# ------------------------------------------------------------- water and garden things
def bowl(seed=0,R=.95,h=1.05):
    """marble bowl on a foot, full of water"""
    g=G();t=MAR;g.box(-.42,.42,0,.10,-.42,.42,'ashlar',t,.02,skip='b');g.lathe([(.34,.10),(.36,.18),(.22,.28),(.15,.42),(.19,h*.55),(.15,h*.66),(.24,h*.74)],'plain',t,14,k=.12);g.lathe([(.24,h*.74),(R*.72,h*.84),(R*.98,h*.97),(R,h),(R*.94,h+.015),(R*.86,h-.05)],'plain',t,20,k=.15);g.lathe([(R*.87,h-.045),(0,h-.04)],'plain',hx('2f6468'),20,k=.95)
    g.lathe([(.12,h-.045),(.075,h+.03),(.05,h+.10),(.03,h+.17),(0,h+.19)],'plain',hx('dcebec'),8,k=.7);g.lathe([(.30,h-.043),(.20,h-.02),(.10,h+.01)],'plain',hx('cfe2e4'),10,k=.7)
    return g
def lilyp(seed=0,s=1.5): g=G();u=atl('lily',rot=seed%4);g.quad((-s/2,0,s/2),(s/2,0,s/2),(s/2,0,-s/2),(-s/2,0,-s/2),'atl',W,uv=u,n=(0,1.,0),k=2.);return g
def reedp(seed=0,s=1.): return cards('reed',1.7*s,2.0*s,3,seed,lean=.10)
def _arc(top,az,el,L,m,dr,r):
    """bending leaf: places of its rib"""
    D=np.array([math.cos(az),0,math.sin(az)]);s=np.linspace(0,1,m);an=el-s*dr;dx=np.concatenate([[0],np.cumsum(np.cos(an[:-1]))])*L/(m-1);dy=np.concatenate([[0],np.cumsum(np.sin(an[:-1]))])*L/(m-1);return top+D*dx[:,None]+np.array([0,1,0])*dy[:,None],np.array([-D[2],0,D[0]]),s
def banan(seed=0,h=1.9,n=8,s=1.):
    """banana plant"""
    g=G();r=rnd(seed)
    for q in range(1+seed%2+1):
        x,z=(0,0) if q==0 else ((r.random()-.5)*1.1,(r.random()-.5)*1.1);H=h*(1. if q==0 else .55+.3*r.random());g.lathe([(.14,0),(.12,H*.5),(.08,H)],'wood',hx('9aa060'),7,c=(x,z));u=atl('banana');k=n if q==0 else 5
        for i in range(k):
            az=i*2.39996+r.random()*.5+q;C,S,s_=_arc(np.array([x,H-.05,z]),az,1.30-.75*i/k+.1*r.random(),(2.15+.6*r.random())*(1 if q==0 else .75)*s,6,1.55+.5*r.random(),r);w=.40*np.array([.3,.85,1,.95,.75,.25])*s;up=np.array([0,1.,0])*.30;tt=W*(.85+.3*r.random())*np.array([1.03,1.,.9])
            for sg in (1,-1): Q=np.stack([C,C+(S*sg+up)*w[:,None]]);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*v,(u[0,1]+u[3,1])/2) for v in s_],[(u[0,0]+(u[1,0]-u[0,0])*v,(u[3,1] if sg>0 else u[0,1])) for v in s_]]);g.sheet(Q,'atl',tt,uv=uv,two=True,k=2.)
    return g
def monstp(seed=0,s=1.,n=9):
    """low plant with cut leaves"""
    g=G();r=rnd(seed);u=atl('monst')
    for i in range(n):
        a=i*2.4+r.random()*.6;l=(.30+.34*r.random())*s;h=(.22+.42*r.random())*s;w=(.40+.18*r.random())*s;D=np.array([math.cos(a),0,math.sin(a)]);S=np.array([-D[2],0,D[0]]);b=D*l*.55+[0,h,0];o=D*w*.92+np.array([0,-.10-.25*r.random(),0])*w+[0,.12*s,0];g.tube([(0,0,0),b*.6+[0,h*.2,0],b],.010*s,'plain',hx('6a8a4a'),3);P=[b-S*w/2,b+S*w/2,b+S*w/2+o,b-S*w/2+o];t=W*(.8+.4*r.random());n_=np.cross(P[1]-P[0],P[3]-P[0]);n_/=np.linalg.norm(n_);n_=n_ if n_[1]>0 else -n_;g.quad(*P,'atl',t,uv=u,n=n_,k=2.)
    return g
def bunch(cell,seed=0,R=.7,n=16,t=W,flat=1.,sz=1.0,dark=.55):
    """ball of leaves: a dark core and many pictures that look outwards"""
    g=G();r=rnd(seed);u=atl(cell);ga=math.pi*(3-math.sqrt(5))
    q=trimesh.creation.icosphere(subdivisions=1,radius=1.);k=np.array([1,flat,1.])
    if dark: f=.62+.10*r.random(len(q.vertices))[:,None];g.add(q.vertices*R*f*k,q.vertices,(q.vertices[:,:2]*.4+.5)*(u[2]-u[0])*.5+u[0]+(u[2]-u[0])*.25 if 0 else q.vertices[:,:2]*.5,q.faces,'grass',np.asarray(t)*dark)
    for i in range(n):
        y=1-(i+.5)/n*1.62;ro=math.sqrt(max(0,1-y*y));d=np.array([math.cos(i*ga)*ro,y,math.sin(i*ga)*ro])+r.normal(size=3)*.10;d/=np.linalg.norm(d);c=d*R*(.62+.16*r.random())*k;a=np.cross(d,[.05,1,.02]);a/=np.linalg.norm(a)+1e-9;b=np.cross(d,a);q_=r.random()*6.28;a,b=a*math.cos(q_)+b*math.sin(q_),b*math.cos(q_)-a*math.sin(q_);w=R*sz*(.85+.35*r.random());P=[c-a*w/2-b*w/2,c+a*w/2-b*w/2,c+a*w/2+b*w/2,c-a*w/2+b*w/2];n_=d*.9+np.array([0,.45,0]);n_/=np.linalg.norm(n_);N=np.cross(P[1]-P[0],P[2]-P[0]);F=[(0,1,2),(0,2,3)] if N@d>0 else [(0,2,1),(0,3,2)]
        g.add(P,np.tile(n_,(4,1)),u,F,'atl',np.asarray(t)*(.72+.30*(y*.5+.5)+.18*r.random()),k=2.)
    return g
def citrus(seed=0,h=2.5,pot=1):
    """orange tree, in a box of tiles or in the ground"""
    g=G();r=rnd(seed);y=0
    if pot: g.box(-.48,.48,.06,.62,-.48,.48,'zel',W,.02,skip='tb');g.box(-.53,.53,.60,.70,-.53,.53,'ashlar',MAR,.02,skip='b');g.box(-.52,.52,0,.08,-.52,.52,'ashlar',MAR,.02,skip='b');g.quad((-.45,.705,.45),(.45,.705,.45),(.45,.705,-.45),(-.45,.705,-.45),'sand',hx('8a6a4a'));y=.68
    H=y+(h-y)*.50;g.tube([(0,y,0),(.03,(y+H)/2,.02),(-.02,H,0)],[.075,.06,.05],'wood',hx('8a7a62'),6)
    for i in range(3): a=i*2.1+r.random();g.tube([(0,H-.1,0),(math.cos(a)*.35,H+.35,math.sin(a)*.35)],[.04,.018],'wood',hx('8a7a62'),4)
    g.join(bunch('citr',seed,.74,17,W*1.08,.90,1.02),mv(0,H+.52,0));return g
def citrbig(seed=0,h=3.7): 
    g=G();r=rnd(seed);H=h*.46;g.tube([(0,-.1,0),(.05,H*.5,.03),(-.02,H,0)],[.13,.10,.085],'wood',hx('7a6c56'),7)
    for i in range(4): a=i*1.6+r.random();g.tube([(0,H-.15,0),(math.cos(a)*.75,H+.75,math.sin(a)*.75)],[.06,.02],'wood',hx('7a6c56'),4)
    g.join(bunch('citr',seed+3,1.40,26,W*1.08,.84,.86),mv(0,H+.95,0));return g
def cypress(h=6.5,seed=0,R=.62):
    g=G();r=rnd(seed);u=atl('cypr');g.lathe([(.10,0),(.09,h*.16)],'wood',hx('7a6248'),6);n=7;L=6;f=lambda v:R*(min(1,(v/.30))**.55 if v<.30 else (max(0,1-((v-.30)/.72)**1.7))**.62);g.lathe([(f(v)*.70,h*(.07+.93*v)) for v in np.linspace(.0,.96,8)]+[(0,h*.985)],'grass',W*.40,7)
    for j in range(L):
        v0=j/(L+.35);v1=min(1.,v0+1.55/(L+.35));y0,y1=h*(.055+.945*v0),h*(.055+.945*v1)+.06
        for i in range(n): o=.5*(j%2);a,b=2*math.pi*(i+o)/n,2*math.pi*(i+1.10+o)/n;ra,rb=f(max(v0,.10))*1.02,f(v1)*.86+.02;P=[(math.cos(b)*ra,y0,math.sin(b)*ra),(math.cos(a)*ra,y0,math.sin(a)*ra),(math.cos(a)*rb,y1,math.sin(a)*rb),(math.cos(b)*rb,y1,math.sin(b)*rb)];t=np.array([1.16,1.0,.80])*(.90+.28*r.random());N=[(math.cos(q),.35,math.sin(q)) for q in (b,a,a,b)];g.add(P,np.array(N)/1.06,u,[(0,1,2),(0,2,3)],'atl',t,k=2.)
    return g
def hedge(L=2.,h=1.15,d=.62,seed=0):
    """cut hedge: thick body and a rough edge of leaves"""
    g=G();r=rnd(seed);a,b,c,e=CELL['hedge'];s=.62
    def face(P,w_,h_):
        # the picture of leaves is laid in squares
        P=[np.array(p,float) for p in P];nx,ny=max(1,round(w_/s)),max(1,round(h_/s));u=atl('hedge')
        for i in range(nx):
            for j in range(ny): f=lambda x,y:P[0]+(P[1]-P[0])*x/nx+(P[3]-P[0])*y/ny;g.quad(f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1),'atl',np.array([.80,.74,.62])*(.92+.14*r.random())*(.76+.26*(j+1)/ny),uv=np.roll(u,2*int(r.integers(2)),0))
    face([(-L/2,0,d/2),(L/2,0,d/2),(L/2,h,d/2),(-L/2,h,d/2)],L,h);face([(L/2,0,-d/2),(-L/2,0,-d/2),(-L/2,h,-d/2),(L/2,h,-d/2)],L,h);face([(L/2,0,d/2),(L/2,0,-d/2),(L/2,h,-d/2),(L/2,h,d/2)],d,h);face([(-L/2,0,-d/2),(-L/2,0,d/2),(-L/2,h,d/2),(-L/2,h,-d/2)],d,h);face([(-L/2,h,d/2),(L/2,h,d/2),(L/2,h,-d/2),(-L/2,h,-d/2)],L,d);u=atl('ivy',.05,.55,.9,.4)
    for z,sg in ((d/2,1),(-d/2,-1)):
        n=max(1,round(L/.9))
        for i in range(n): x0,x1=-L/2+L*i/n,-L/2+L*(i+1)/n;P=[(x0,h-.16,z+sg*.03),(x1,h-.16,z+sg*.03),(x1,h+.09,z-sg*.02),(x0,h+.09,z-sg*.02)];g.quad(*(P if sg>0 else P[::-1]),'atl',W*.94,uv=atl('crown',.1+.1*(i%3),.60,.7,.25)[::1 if sg>0 else -1],n=(0,.5,sg*.86),k=2.)
    return g
def bougw(w=2.6,h=2.4,seed=0):
    """flowers that climb on a wall: two stems from the ground, branches that spread, bunches along them, green leaves between"""
    g=G();r=rnd(seed);u=atl('boug');v=atl('crown');B=[];K=0
    def twig(P,a,b): g.tube(P,np.linspace(a,b,len(P)),'wood',hx('7a6248'),4)
    x0=(r.random()-.5)*.3;y1=h*(.34+.08*r.random());T=np.array([(x0,0,.05),(x0+.06,y1*.5,.06),(x0-.03,y1,.06)]);twig(T,.040,.026);twig(T+[.09,0,.02],.028,.018)
    n=6
    for i in range(n):
        e=(i+.5)/n*2-1;e+=(r.random()-.5)*.16;H=h*(.94-.20*abs(e)-.10*r.random());P=np.array([(x0,y1*(.72+.28*(1-abs(e))),.06),(x0+(e*w*.44-x0)*.55,y1+(H-y1)*.40,.07),(e*w*.44,H,.09)]);twig(P,.018,.007)
        for t in np.linspace(.42,1.,4): q=P[0]*(1-t)**2+2*P[1]*t*(1-t)+P[2]*t*t;B.append((q+[(r.random()-.5)*.18,(r.random()-.5)*.12,0],.60+.30*r.random(),t))
        B.append((P[2]+[(r.random()-.5)*.2,-.34-.2*r.random(),.10],.50+.22*r.random(),.8)) # hangs over
    for k,(P,s,t) in enumerate(B):
        gr=k%4==1;z=.05+(.04 if gr else .07+.20*r.random());a=(r.random()-.5)*.9;b=(r.random()-.5)*.5;c,q=math.cos(a),math.sin(a);X=np.array([c,0,-q]);Y=np.array([math.sin(b)*.45,.92,.24]);p=np.array([np.clip(P[0],-w/2+s*.42,w/2-s*.42),min(P[1],h-.1)-s*.45,z]);V=[p-X*s/2,p+X*s/2,p+X*s/2+Y*s,p-X*s/2+Y*s]
        g.add(V,np.tile((q*.4,.35,.85),(4,1)),np.roll(v if gr else u,int(r.integers(4)) if not gr else 0,0),[(0,1,2),(0,2,3)],'atl',W*((.70 if gr else .74)+.34*r.random()),k=2.)
    return g
def bougt(seed=0,s=1.): g=G();g.tube([(0,0,0),(.05,.5*s,0)],[.05,.035],'wood',hx('7a6248'),5);g.join(bunch('boug',seed,.62*s,16,W*1.1,.86,1.05,.35),mv(0,.80*s,0));return g
def jarp(seed=0,s=1.):
    """clay jar with a plant"""
    g=G();r=rnd(seed);c=hx(('b8714a','3f8288','d6c4a0')[seed%3]);g.lathe([(0,0),(.17*s,0),(.27*s,.16*s),(.31*s,.32*s),(.25*s,.48*s),(.22*s,.54*s),(.28*s,.60*s),(.24*s,.60*s),(.20*s,.52*s),(0,.52*s,hx('5a4632'))],'plain',c,14,k=.25 if seed%3==1 else .0);k=seed%4
    g.join(monstp(seed,.85*s) if k==0 else bougt(seed,.75*s) if k==1 else bunch('crown',seed,.40*s,13,W*1.05,1.,1.1,.45) if k==2 else reedp(seed,.55*s),mv(0,.52*s,0));return g
def bedp(w=3.,d=1.6,h=.5,seed=0,fill=1):
    """raised bed with tiles, marble rim and plants"""
    g=G();r=rnd(seed);g.box(-w/2,w/2,0,h-.08,-d/2,d/2,'zel',W,skip='tb')
    for x0,x1,z0,z1 in ((-w/2-.05,w/2+.05,d/2-.17,d/2+.05),(-w/2-.05,w/2+.05,-d/2-.05,-d/2+.17),(-w/2-.05,-w/2+.17,-d/2+.17,d/2-.17),(w/2-.17,w/2+.05,-d/2+.17,d/2-.17)): g.box(x0,x1,h-.09,h,z0,z1,'ashlar',MAR,.012,skip='')
    y=h-.05;g.quad((-w/2,y,d/2),(w/2,y,d/2),(w/2,y,-d/2),(-w/2,y,-d/2),'grass',W*.95)
    if fill:
        n=int(w*d*1.1)
        for i in range(n): x,z=(r.random()-.5)*(w-.7),(r.random()-.5)*(d-.6);k=r.integers(5);g.join(monstp(int(r.integers(4)),.8) if k==0 else tuft(int(r.integers(4)),1.) if k<3 else bunch('crown',int(r.integers(4)),.36,11,W,.9,1.1,.45) if k==3 else bougt(int(r.integers(4)),.55),mv(x,y,z,ry=r.random()*6))
    return g
# ------------------------------------------------------------- furniture and camp
def lampO(seed=0,h=0.,s=1.):
    """pierced lamp on a chain, origin at the hook; h = length of the chain"""
    g=G();u=atl('lant');y=-h;h>.02 and g.tube([(0,0,0),(0,y,0)],.008,'metal',GLD2*.6,3);k=seed%3;R=(.17,.21,.15)[k]*s;P=[(.03*s,0),(.07*s,-.05*s),(R*.55,-.09*s),(R,-.20*s),(R*(1.02,1.0,.98)[k],-.34*s),(R*.6,-.47*s),(.05*s,-.53*s),(0,-.58*s)]
    n=8;a=np.linspace(0,2*np.pi,n+1)
    for i in range(len(P)-1):
        (r0,y0),(r1,y1)=P[i],P[i+1];glow=2<=i<=4
        for j in range(n):
            q=[(math.sin(a[j])*r1,y+y1,math.cos(a[j])*r1),(math.sin(a[j+1])*r1,y+y1,math.cos(a[j+1])*r1),(math.sin(a[j+1])*r0,y+y0,math.cos(a[j+1])*r0),(math.sin(a[j])*r0,y+y0,math.cos(a[j])*r0)];m=(a[j]+a[j+1])/2;N=(math.sin(m),.0,math.cos(m))
            if glow: g.quad(*q,'atl',W*(1.05,.95,1.0)[k]*np.array([(1.,.92,.80),(.75,1.,1.),(1.,.72,.66)][k]),uv=atl('lant',(j%2)*.5,(i%2)*.5,.5,.5),n=N,k=-1)
            else: g.quad(*q,'metal',GLD2*.85,n=N,k=.5)
    return g
def lampfl(seed=0):
    """big standing lantern"""
    g=G();b=G();b.join(lampO(seed,0,1.9));g.join(b,mv(0,1.16,0));g.box(-.16,.16,0,.05,-.16,.16,'metal',GLD2*.6,.01,skip='b');return g
def cush(seed=0,w=.5,h=.16,d=.5):
    g=G();c=hx(('b8432e','2f6f8a','d8a23a','6a2f4a','3f7a5a','e0d2b0')[seed%6]);n=5;q=np.linspace(-1,1,n);X,Z=np.meshgrid(q,q,indexing='ij');f=(1-np.abs(X)**3.2)*(1-np.abs(Z)**3.2);f=f**.45
    for s in (1,-1): P=np.stack([X*w/2,h/2+s*h/2*f,Z*d/2],-1);g.sheet(P,'cloth',c,flip=s<0)
    return g
def divan(L=2.2,seed=0):
    """low sofa with cushions, back at -z"""
    g=G();r=rnd(seed);c=hx(('8a2f26','274f6e','5a3f2a')[seed%3]);g.box(-L/2,L/2,0,.22,-.42,.42,'wood',WDD*1.1,.01,skip='b');g.box(-L/2+.02,L/2-.02,.22,.40,-.40,.42,'cloth',c,.05);g.box(-L/2+.02,L/2-.02,.40,.80,-.42,-.24,'cloth',c*1.12,.05);n=max(2,int(L/.55))
    for i in range(n):
        if r.random()<.8: g.join(cush(int(r.integers(6)),.46,.15,.44),mv(-L/2+.3+(L-.6)*i/(n-1),.56,-.14,rx=-1.15,ry=(r.random()-.5)*.4))
    return g
def teat(seed=0):
    """low round table with brass tray, pot and glasses"""
    g=G();g.lathe([(.30,0),(.34,.03),(.16,.12),(.14,.26),(.44,.34),(.46,.36),(.46,.39),(0,.39)],'wood',WDD*1.25,12);g.lathe([(.36,.392),(.38,.42),(.35,.41),(0,.405)],'metal',GLD2*.95,14,k=.55);g.lathe([(.03,.41),(.075,.43),(.085,.49),(.05,.55),(.03,.58),(.012,.61),(0,.62)],'metal',hx('c9c2b0'),10,c=(.05,.03),k=.6);g.tube([(.12,.47,.03),(.18,.50,.03),(.20,.56,.03)],[.016,.011,.008],'metal',hx('c9c2b0'),5)
    for i in range(4): a=i*1.4+2;g.lathe([(.018,.41),(.022,.48),(.018,.48),(0,.45)],'plain',hx('b8642a'),6,c=(math.cos(a)*.22,math.sin(a)*.22),k=.4)
    return g
def books(w=1.8,h=2.5,d=.36,seed=0):
    """book case, front at +z"""
    g=G();r=rnd(seed);c=WDD*1.05;g.box(-w/2,-w/2+.05,0,h,-d/2,d/2,'wood',c,skip='b');g.box(w/2-.05,w/2,0,h,-d/2,d/2,'wood',c,skip='b');g.box(-w/2+.05,w/2-.05,0,h,-d/2,-d/2+.02,'wood',c*.7,skip='lrtb');n=6;g.box(-w/2-.04,w/2+.04,h,h+.09,-d/2,d/2+.04,'wood',c*1.1,.01)
    for j in range(n):
        y=.06+j*(h-.10)/n;g.box(-w/2+.05,w/2-.05,y-.03,y,-d/2+.02,d/2-.01,'wood',c*1.05,skip='lr');x=-w/2+.07
        while x<w/2-.12:
            b=min(w/2-.07-x,.10+.22*r.random());hh=.20+.12*r.random();q=r.random()
            if q<.10: x+=b;continue
            if q<.18: [g.box(x,x+b,y+k*.045,y+(k+1)*.045-.004,-d/2+.06,d/2-.06,'cloth',hx(('6a2f26','2f4f5f','8a6a3a','3f5a3a','cbb98a')[int(r.integers(5))]),skip='bk') for k in range(3)];x+=b+.01;continue
            m=max(2,int(b/.05))
            for k in range(m): bw=b/m;hk=hh*(.88+.14*r.random());g.box(x+k*bw,x+(k+1)*bw-.003,y,y+hk,-d/2+.05,d/2-.05-.03*r.random(),'cloth',hx(('7a3226','2f4f6a','8a6f3a','3f5a3f','5a3a4f','cdbb8c','2f5a5a','9a4f2a')[int(r.integers(8))])*(.85+.3*r.random()),skip='bk')
            x+=b+.005
    return g
def tentB(w=6.,d=4.,h=2.5,seed=0,c='7a6450'):
    """long tent of nomads, open to +z: cloth on poles, ropes, back and side walls"""
    g=G();r=rnd(seed);c=hx(c);n=7;m=6;x=np.linspace(-w/2,w/2,n);z=np.linspace(-d/2,d/2,m);X,Z=np.meshgrid(x,z,indexing='ij');Y=np.zeros_like(X);px=np.linspace(-w/2,w/2,4)
    for i in range(n):
        for j in range(m): q=(z[j]+d/2)/d;ridge=np.interp(q,[0,.45,1],[1.35,h,h*.80]);sag=.16*np.abs(np.sin((x[i]+w/2)/w*np.pi*3))*(.6+.6*np.sin(q*np.pi));Y[i,j]=ridge-sag-.22*(np.abs(x[i])/(w/2))**4
    P=np.stack([X,Y,Z],-1);st=np.array([[np.array([1.,1.,1.])*(1.45 if j%2 else .92) for j in range(m)] for i in range(n)]);g.sheet(P,'cloth',c*1.3*st);g.sheet(P-[0,.02,0],'cloth',c*.85,flip=True)
    # walls
    k=5;B=np.stack([np.stack([x,Y[:,0],np.full(n,-d/2)],1),np.stack([x*1.02,np.zeros(n),np.full(n,-d/2-.35)],1)]);g.sheet(B,'cloth',hx('b59a6a')*.95,two=True)
    for i,s in ((0,-1),(n-1,1)): S=np.stack([np.stack([np.full(m,x[i]),Y[i],z],1),np.stack([np.full(m,x[i]+s*.25),np.zeros(m),z],1)])[:,:m-1];g.sheet(S,'cloth',hx('a8462f')*.95 if s>0 else hx('b59a6a'),two=True)
    for a in px:
        for q,hh in ((.45,h),(1.,h*.80)): g.tube([(a*.98,0,-d/2+d*q),(a*.98,hh-.16,-d/2+d*q)],.035,'wood',hx('8a6a48'),5)
    for a in np.linspace(-w/2,w/2,5): g.tube([(a,h*.78,d/2),(a*1.05,.05,d/2+1.5)],.010,'plain',hx('b09a70'),3);g.box(a*1.05-.03,a*1.05+.03,-.05,.16,d/2+1.47,d/2+1.53,'wood',WDD)
    return g
def spices(seed=0):
    """sacks and baskets with coloured powder"""
    g=G();r=rnd(seed);C=('d8962a','b8361f','7a8a3a','e2c65a','8a4a2a','c86a3a')
    for i in range(6):
        x,z=-.75+.5*(i%4)+(0 if i<4 else .25),(.0 if i<4 else -.45);R=.22;h=.34+(.22 if i>=4 else 0);g.lathe([(0,0),(R*.86,0),(R*1.06,h*.4),(R,h),(R*1.12,h+.03),(R*1.04,h+.045),(R*.90,h-.02)],'cloth',hx('c9ae7c')*(.9+.2*r.random()),10,c=(x,z));g.lathe([(R*.94,h-.02),(R*.5,h+.12),(0,h+.21)],'plain',hx(C[(i+seed)%6]),10,c=(x,z))
    return g
def noria(R=3.6,seed=0,w=.9):
    """wooden water wheel, axle along x, y=0 at the axle"""
    g=G();r=rnd(seed);c=WDD*1.15;n=16;a=np.linspace(0,2*np.pi,n+1)
    for s in (-1,1):
        x=s*w/2
        for rr in (R*.93,R*.62): g.tube([(x,math.cos(q)*rr,math.sin(q)*rr) for q in a],.07 if rr>R*.8 else .05,'wood',c,4)
        for i in range(n): q=a[i];q2=a[(i+1)%n]+(2*np.pi if i==n-1 else 0);g.tube([(x,math.cos(q)*.25,math.sin(q)*.25),(x,math.cos(q)*R*.95,math.sin(q)*R*.95)],.035,'wood',c*(.9+.2*r.random()),4)
    for i in range(n):
        q=a[i]+.1;L=G();L.box(-w/2-.08,w/2+.08,-.30,.02,-.03,.03,'wood',c*1.05);L.box(w/2-.02,w/2+.26,-.28,.0,-.13,.13,'wood',c*.95,skip='t');g.join(L,np.array([[1,0,0,0],[0,math.cos(q),-math.sin(q),math.cos(q)*R],[0,math.sin(q),math.cos(q),math.sin(q)*R]]))
    L=G();L.lathe([(0,-w/2-.7),(.13,-w/2-.7),(.13,w/2+.7),(0,w/2+.7)],'wood',c*.85,10);g.join(L,mv(0,0,0,rz=math.pi/2));L=G();L.lathe([(.27,-w/2-.06),(.27,w/2+.06),(0,w/2+.06)],'wood',c,10);g.join(L,mv(0,0,0,rz=math.pi/2));return g
def feluc(seed=0,L=7.5,c='2f6a8a'):
    """sailing boat with a rolled sail, bow at -z, y=0 at the water"""
    g=G();n=11;s=np.linspace(0,1,n);b=(np.sin(np.pi*np.clip(s*.92+.08,0,1))**.62)*1.05*(1-.25*(s>.8)*(s-.8)/.2);zz=-L/2+L*s;y1=.62+.62*np.abs(s-.45)**2*2.6;c=hx(c);k=6;q=np.linspace(0,1,k);P=np.zeros((n,k*2-1,3))
    for i in range(n):
        for j in range(k): w=math.sin(q[j]*math.pi/2)**.7;y=-.42+(y1[i]+.42)*(1-math.cos(q[j]*math.pi/2))**.85;P[i,k-1+j]=(b[i]*w,y,zz[i]);P[i,k-1-j]=(-b[i]*w,y,zz[i])
    T=np.tile(c,(n,2*k-1,1));T[:,:2]=hx('e8e0cc');T[:,-2:]=hx('e8e0cc');g.sheet(P,'plain',T,flip=False);g.sheet(P*[.97,1,.985]+[0,.02,0],'wood',WDD*1.3,flip=True)
    if g.N[0][ (n//2)*(2*k-1)+k-1][1]>0: pass
    for i in (2,4,6,8): g.box(-b[i]*.92,b[i]*.92,.22,.28,zz[i]-.14,zz[i]+.14,'wood',WDD*1.6)
    F=[(-b[i]*.8,.02,zz[i]) for i in range(1,n-1)];g.sheet(np.array([[(-b[i]*.78,.02,zz[i]),(b[i]*.78,.02,zz[i])] for i in range(1,n-1)]),'wood',WDD*1.2,flip=True)
    m=np.array([0,0,-L*.14]);g.tube([m+[0,-.1,0],m+[0,5.2,0]],[.075,.045],'wood',WDD*1.4,6);A,B=m+[0,3.0,-2.4],m+[0,6.6,3.0];g.tube([A,(A+B)/2,B],[.05,.055,.03],'wood',WDD*1.3,5);t=np.linspace(.04,.92,9);g.tube([A+(B-A)*v+[0,-.10-.05*math.sin(v*20),0] for v in t],[.05,.11,.13,.12,.14,.12,.11,.09,.04],'cloth',hx('efe6d0'),7)
    for e in ((b[1],y1[1],zz[1]),(-b[1],y1[1],zz[1]),(b[8],y1[8],zz[8]),(-b[8],y1[8],zz[8])): g.tube([m+[0,5.0,0],e],.008,'plain',hx('a8946a'),3)
    return g
def balus(L=3.,h=.95,seed=0):
    """stone rail with cut-out stars: posts and carved plates"""
    g=G();n=max(1,round(L/1.5));b=L/n;g.box(-L/2,L/2,h-.12,h,-.13,.13,'ashlar',MAR,.02,skip='lr' if 0 else '');g.box(-L/2,L/2,0,.12,-.12,.12,'ashlar',MAR*.97,.01,skip='b')
    for i in range(n+1): x=-L/2+b*i;g.box(x-.11,x+.11,0,h+.05,-.12,.12,'ashlar',MAR,.015,skip='b')
    for i in range(n): x0,x1=-L/2+b*i+.11,-L/2+b*(i+1)-.11;[g.quad(*(q if s>0 else q[::-1]),'carv',CRM*1.02,n=(0,0,s)) for s,q in ((1,[(x0,.12,.045),(x1,.12,.045),(x1,h-.12,.045),(x0,h-.12,.045)]),(-1,[(x0,.12,-.045),(x1,.12,-.045),(x1,h-.12,-.045),(x0,h-.12,-.045)]))]
    return g
def urn(seed=0): g=G();g.box(-.30,.30,0,.5,-.30,.30,'zel' if seed%2 else 'ashlar',W if seed%2 else MAR,.02,skip='b');g.box(-.34,.34,.5,.58,-.34,.34,'ashlar',MAR,.015);g.join(jarp(seed,1.1),mv(0,.58,0));return g
def camelsad(seed=0):
    """saddle with bags on a wooden stand"""
    g=G();c=hx(('b8432e','2f6f8a')[seed%2]);[g.tube([(x,0,s*.42),(x,.85,0)],.03,'wood',WDD*1.3,5) for x in (-.45,.45) for s in (-1,1)];g.tube([(-.6,.85,0),(.6,.85,0)],.05,'wood',WDD*1.3,6);q=np.linspace(-1,1,9);P=np.array([[(x,.90-.55*abs(v)**1.6,v*.48) for v in q] for x in (-.5,-.2,.2,.5)]);g.sheet(P,'cloth',c,two=True)
    for s in (-1,1): g.box(-.36,.36,.18,.60,min(s*.46,s*.66),max(s*.46,s*.66),'cloth',c*1.2,.06)
    return g
