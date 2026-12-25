"""«Оаза»: where everything stands"""
from map3p import *
from map3p import _p
# ---------------------------------------------------------------- own models
def domebase(R=4.,S=4.2,h=.42):
    """collar of a dome on a flat roof: square plate with a round hole, low drum; y=0 on the roof"""
    g=G();n=32;a=np.linspace(0,2*np.pi,n+1);c,s=np.cos(a),np.sin(a);k=(S+.35)/np.maximum(np.abs(c),np.abs(s));r0=R*1.10
    for fl in (False,True):
        q=G();q.sheet(np.stack([np.stack([c*r0,np.full(n+1,.06),s*r0],1),np.stack([c*k,np.full(n+1,.06),s*k],1)]),'plaster',hx('e9d3b6'),flip=fl)
        if q.N[0][:,1].mean()>0: g.join(q);break
    g.box(-S-.35,S+.35,-.02,.06,S+.35,S+.36,'plaster',CRM,skip='tb') if 0 else None;g.lathe([(r0,.0),(r0,h-.12),(r0+.10,h-.08),(r0+.10,h),(R*1.02,h+.06)],'plaster',WHP,n);return g
def longlamp(seed=1,h=3.2,s=1.5): return lampO(seed,h,s)
def noriast(R=3.6,w=.9,y0=-2.2,xr=1.9):
    """two frames that carry the wheel, y=0 at the axle; channel for the water on the left side"""
    g=G();c=WDD*1.05
    for s in (-1,1):
        x=s*(w/2+.45)
        for z in (-1.25,1.25): g.tube([(x,0,0),(x+.02,y0,z)],.10,'wood',c,7)
        g.box(x-.07,x+.07,y0*.55-.08,y0*.55+.08,-.95,.95,'wood',c);g.box(x-.13,x+.13,-.16,.18,-.16,.16,'wood',c*1.1,.02)
    return g
def pitring(r=.8,h=.16,w=.18):
    """square stone border of a tree pit with earth inside"""
    g=G()
    for x0,x1,z0,z1 in ((-r,r,r-w,r),(-r,r,-r,-r+w),(-r,-r+w,-r+w,r-w),(r-w,r,-r+w,r-w)): g.box(x0,x1,-.03,h,z0,z1,'ashlar',MAR,.02,skip='b')
    g.quad((-r+w,.05,r-w),(r-w,.05,r-w),(r-w,.05,-r+w),(-r+w,.05,-r+w),'grass',W*.92);return g
def arck(h0=1.56,h1=4.,a=.215): g=G();g.box(-a,a,h0,h1,-a,a,'plaster',WHP,skip='tb');g.box(-a-.02,a+.02,h1-.05,h1+.03,-a-.02,a+.02,'plain',MAR,skip='tb');return g
def bark(a=.314): g=G();y=bigys();g.box(-a,a,y,9.2,-a,a,'plaster',WHP,skip='tb');return g
def flames(R=.2,h=.6,seed=0,n=6):
    """tongues of fire, the inner ones higher; the page moves them (k=-2, M = share of the height)"""
    g=G();r=np.random.default_rng(seed+3);C=[(0,'ffd070'),(.22,'ffb048'),(.5,'ff7a1e'),(.8,'e8480e'),(1.,'c0300a')]
    for i in range(n+3):
        q=i>=n;a=6.283*i/n+r.random()*.5;d=R*(.66 if not q else .20);H=h*(.42+.24*r.random() if not q else .80+.20*r.random());w=R*(.30 if not q else .40);L=G();s=np.array([0,.10,.24,.42,.62,.82,1.]);f=np.array([.50,.86,1.,.80,.50,.22,0])
        L.lathe([(w*b,H*y,sum((hx(C[k][1])*max(0,1-abs(y-C[k][0])/.3) for k in range(5)))/sum(max(0,1-abs(y-C[k][0])/.3) for k in range(5))) for y,b in zip(s,f)],'plain',W,7,k=-2.);L.fin();y=L.V[:,1]/H;b=-.8*d if not q else .3*R*(r.random()-.5);t=i*2.4;o=.09*np.sin(y*4.2+i)*h*y
        L.V[:,0]+=math.cos(a)*(d+b*y**1.4)+math.cos(t)*o;L.V[:,2]+=math.sin(a)*(d+b*y**1.4)+math.sin(t)*o;L.M=y*H/h;g.join(L)
    return g
def alive(g):
    """tells the page how high a corner stands in the flame"""
    g.fin();g.Sn=np.where(g.K<-1.5,np.clip(g.M,0,1),0.);return g
def postO(h=4.04,seed=0):
    """carved wooden post of a room: stone foot, eight sides, stepped arms along z that carry the girder"""
    g=G();c=WDD*1.12;g.box(-.19,.19,0,.10,-.19,.19,'ashlar',MAR,.012,skip='b');g.box(-.15,.15,.10,.20,-.15,.15,'ashlar',MAR,.02,skip='b');y1=h-.62
    g.box(-.125,.125,.20,.95,-.125,.125,'carv',WDD*1.5,.02,skip='tb');g.lathe([(.125,.95),(.15,1.0),(.115,1.05),(.105,y1-.28),(.14,y1-.22),(.115,y1-.14),(.15,y1)],'wood',c,8);g.box(-.15,.15,y1,y1+.12,-.15,.15,'wood',c*1.05,.01)
    for k,(l,a,b) in enumerate(((.34,.12,.24),(.58,.24,.36))): g.box(-.11,.11,y1+a,y1+b,-l,l,'wood',c*(1.+.04*k),.03)
    return g
def girdO(L=9.,h=.26):
    """girder under the beams of a ceiling, along z, y=0 at its top"""
    g=G();n=max(1,round(L/3.2))
    for i in range(n): z0,z1=-L/2+L*i/n,-L/2+L*(i+1)/n;g.box(-.12,.12,-h,0,z0,z1,'wood',WDD*(1.05+.08*(i%2)),.012,skip='t' if 0<i<n-1 else 't',grain='z')
    return g
def scrO(seed=0,h=1.95):
    """folding screen of four carved boards"""
    g=G();r=rnd(seed);c=hx(('7a4c2c','6a3a24','85603a')[seed%3]);w=.66;x,z=-1.18,0.;P=[]
    for i in range(4):
        a=(.52 if i%2 else -.52);L=G();L.box(0,w,.10,h-.06,-.016,.016,'carv',c*1.7,skip='tblr');
        for x0 in (0,w-.05): L.box(x0,x0+.05,0,h,-.026,.026,'wood',c*.9,.006,skip='b')
        for y in (.06,h*.42,h-.10): L.box(.05,w-.05,y,y+.06,-.024,.024,'wood',c*.95)
        L.lathe([(.03,h),(.035,h+.03),(.012,h+.06),(0,h+.075)],'wood',c,6,c=(.025,0));g.join(L,mv(x,0,z,ry=-a));P.append((x,z,a));x+=w*math.cos(a);z+=w*math.sin(a)
    g.pan=P;return g
def standT(seed=0):
    """low stand of a palace gate: iron basket with fire on a stone foot"""
    g=G();g.box(-.26,.26,0,.30,-.26,.26,'ashlar',MAR,.03,skip='b');g.lathe([(.10,.30),(.12,.36),(.05,.44),(.05,.92),(.12,.98)],'metal',hx('3a3430'),8,k=.3);g.lathe([(.10,.98),(.28,1.18),(.32,1.32),(.29,1.32),(.24,1.20),(0,1.10)],'metal',hx('6a4a2c'),10,k=.4);g.join(flames(.21,.62,seed),mv(0,1.20,0));return alive(g)
def rowbt(seed=0,L=4.3):
    """small rowing boat with seats and oars, bow at -z, y=0 at the water"""
    g=G();n=9;s=np.linspace(0,1,n);b=(np.sin(np.pi*np.clip(s*.86+.14,0,1))**.60)*.78;b[0]=.03;zz=-L/2+L*s;y1=.40+.34*np.abs(s-.55)**2*2.6;c=hx(('2f6a8a','3f7a5a','b8432e')[seed%3]);k=5;q=np.linspace(0,1,k);P=np.zeros((n,k*2-1,3))
    for i in range(n):
        for j in range(k): w=math.sin(q[j]*math.pi/2)**.7;y=-.24+(y1[i]+.24)*(1-math.cos(q[j]*math.pi/2))**.85;P[i,k-1+j]=(b[i]*w,y,zz[i]);P[i,k-1-j]=(-b[i]*w,y,zz[i])
    T=np.tile(c,(n,2*k-1,1));T[:,:1]=hx('efe4c8');T[:,-1:]=hx('efe4c8');a=G();a.sheet(P,'plain',T);a.fin()
    m=(a.N*(a.V*[1,0,1]+[0,-.5,0])).sum(1).mean()>0;g.sheet(P,'plain',T,flip=not m);g.sheet(P*[.94,1,.97]+[0,.03,0],'wood',WDD*1.5,flip=bool(m))
    for sg in (-1,1): g.tube([(sg*b[i]*.985,y1[i]+.01,zz[i]) for i in range(n)],.03,'wood',WDD*1.2,5)
    for t in (.32,.56,.80): z=-L/2+L*t;w=float(np.interp(t,s,b))*.93;g.box(-w,w,.16,.20,z-.12,z+.12,'wood',WD*.9)
    i=n-1;A=[(p[0],p[1],p[2]) for p in P[i]];g.add(A,np.tile((0,0,1.),(len(A),1)),[(p[0],p[1]) for p in A],[(0,j,j+1) for j in range(1,len(A)-1)]+[(0,j+1,j) for j in range(1,len(A)-1)],'plain',c)
    for sg in (-1,1): g.tube([(sg*.30,.27,-1.3),(sg*.34,.30,1.4)],.022,'wood',WD*1.1,5);g.box(sg*.34-.06,sg*.34+.06,.285,.31,1.3,1.85,'wood',WD*1.1)
    return g
def counterB(seed=0):
    """counter that may be seen from behind: boards on the inside, two shelves with jars"""
    from place import counter
    g=G();g.join(counter(seed%2),mv());r=rnd(seed);n=9
    for i in range(n): x=-1.53+3.06*i/n;g.plank(x,x+3.06/n-.004,.02,1.0,.27,.295,r,WD*(.46+.10*r.random()),'wood',0,skip='f')
    for y in (.10,.52): g.plank(-1.53,1.53,y,y+.035,-.26,.27,r,WD*.62,'wood',0)
    for i in range(7): x=-1.35+i*.42+r.random()*.08;h=.20+.10*r.random();c=hx(('c8b48a','4a7f8a','b5653a','8a9a5a','d8cbb0')[int(r.integers(5))]);g.lathe([(0,.555),(.07,.555),(.10,.555+h*.4),(.05,.555+h*.85),(.065,.555+h),(.04,.555+h),(.03,.555+h*.8)],'plain',c,10,c=(x,.02*(i%3)),k=.2)
    for i in range(4): x=-1.2+i*.78;g.box(x-.22,x+.22,.135,.42,-.2,.16,'wood',WD*(.7+.2*r.random()),.01,skip='b')
    return g
KIND['counter']=(lambda q,s:counterB(s),KIND['counter'][1],1)
add('rowb',lambda q,s:rowbt(s%3),[(0,0,.66,2.05,-.3,.42)],1)
add('scrO',lambda q,s:scrO(s%3),[(x,-.16,.29,.17,0,1.95) for x in (-.89,-.32,.25,.83)],1);add('postO',lambda q,s:postO(4.04),b_(0,0,.15,.15,0,4.04),1);add('postL',lambda q,s:postO(3.84),b_(0,0,.15,.15,0,3.84),1)
add('fire',lambda q,s:standT(s),[(0,0,.28,.28,0,1.3)],0)
add('fountS',lambda q,s:bowl(),[(0,0,.42,.42,0,.8),(0,0,.80,.80,.78,1.05)],0)
place.LK.update(lampL=(lambda:longlamp(1,3.0,1.7),0,-3.6,(1.,.78,.48)),lampM=(lambda:longlamp(0,1.6,1.25),0,-2.,(1.,.76,.46)),chandB=(lambda:chand(1.65,1,3.0,12),0,-2.9,(1.,.80,.54)))
# ---------------------------------------------------------------- helpers
def fr(M,L,pts,seed=5,**k):
    """furnish the rooms that hold these places (x,z,y)"""
    ok=[]
    for i,q in enumerate(M.ops):
        b=q['b']
        if q['a'] and q['tag'] not in ('door','can','shaft') and q['y1']<SKY-1 and any(b[0]<p[0]<b[2] and b[1]<p[1]<b[3] and abs(q['y0']-(p[2] if len(p)>2 else 0))<.2 for p in pts): ok.append(i)
    assert len(ok)==len(pts),(pts,[M.ops[i]['b'] for i in ok])
    old={i:M.ops[i]['k'] for i in ok}
    for i in ok: M.ops[i]['k']=dict(old[i],bare=0,fill=1)
    n=M.furnish(L,seed=seed,skip=tuple(i for i in range(len(M.ops)) if i not in ok),**k)
    for i in ok: M.ops[i]['k']=old[i]
    return n
def pits(M,x,z,r=.8,y=0.): M.put(('pit',r),lambda:pitring(r),mv(x,y,z))
def border(M,x0,z0,x1,z1,y=0.,w=.14):
    """stone kerb round a lawn"""
    for a,b,c,d in ((x0,z0,x1,z0),(x0,z1,x1,z1),(x0,z0,x0,z1),(x1,z0,x1,z1)):
        L=math.hypot(c-a,d-b);n=max(1,round(L/3.2));l=round(L/n,3)
        for i in range(n): t=(i+.5)/n;M.put(('curb',l),lambda:curb(l,w),mv(a+(c-a)*t,y,b+(d-b)*t,ry=0 if abs(d-b)<.01 else math.pi/2))
def pm(M,L,y=None):
    for q in L: M.prop(q[0],q[1],q[2],q[3] if len(q)>3 else 0,y=(q[5] if len(q)>5 else y),seed=q[4] if len(q)>4 else 0)
def props(M):
    import map3;PIT=map3.PIT;P=M.prop;put=M.put;E=M.edge
    def big(k,f,x,z,a=0.,y=0.,s=1.,t=None): put(('big',k),f,mv(x,y,z,ry=R_(a),s=s),t=t)
    uq=lambda n,f:put(('uniq',n),f,mv())
    # ======== land, sky line
    land(M)
    big('domeN',lambda:domeR(6.2,0,'tur',1.9,36),0.,-67.5,0,14.6)
    for x,z,y,s in ((-20.,-71.,0,1.),(20.,-71.,0,1.)): big('towN',lambda:towerM(24.,4.4),x,z,0,y,s)
    for x,z,k,y in ((-33.,-65.,'white',8.8),(-26.,-66.,'tile',8.8),(-40.,-66.,'tile',8.8),(37.,-66.,'white',8.8),(29.,-67.,'tile',8.8),(45.5,-67.,'tile',8.8),(-11.,-64.,'white',14.6),(11.,-64.,'white',14.6)): big('dome'+k,lambda k=k:domeR(2.4,1,k,1.,24),x,z,15,y,1.25 if k=='white' and y<9 else .9)
    for x,z in ((-25.6,17.),(-29.6,-20.),(29.,8.6),(24.,35.),(-13.6,38.)): big('domeW',lambda:domeR(1.8,2,'white',.7,20,0),x,z,10,9.2,1.1)
    for x,z,a in ((-29.,40.,0),(-22.6,-6.,0),(35.,33.,0),(13.6,28.,0),(21.4,2.,0),(-29.,-38.,0)): big('badg',lambda:badgir(2.4,5.2,0,'ecd8b4'),x,z,a,9.2)
    for x,z in ((-9.6,-33.),(9.4,-33.)): big('domeH',lambda:domeR(1.8,2,'tile',.8,20),x,z,0,10.)
    big('domeP',lambda:domeR(3.2,0,'tur',1.4,28),0.,-30.,0,10.)
    for x,z,w,d,y in ((52.,-38.,3.6,3.6,5.4),(48.,12.,4.6,3.2,5.2),(-55.,38.4,3.2,3.4,5.8),(-18.,-49.,3.2,5.,6.6),(17.,-45.,1.6,3.,6.6)): big('pyr%g%g'%(w,d),lambda w=w,d=d:pyrroof(w,d,1.5),x,z,0,y+.02)
    big('aqua',lambda:aqua(10,8.,12.5,1.9),-18.,85.,-4,-1.)
    for x,z,a,s in ((69.,14.,30,1.),(78.,-30.,-50,1.1),(86.,38.,110,1.),(64.,56.,170,.9),(98.,2.,20,1.2)): big('felF%d'%(int(x)%3),lambda s_=int(x)%3:feluc(s_,7.5,('b8432e','2f6a8a','e8e0cc')[s_]),x,z,a,-.35,s)
    # ======== borders of the play
    for q in ((54.,-58.4,54.2,-25.),(54.,-20.5,54.2,56.4),(54.,-25.2,67.2,-25.),(54.,-20.5,67.2,-20.3),(67.,-25.,67.2,-20.5)): E(*q,-1.,14.)
    for q in ((-16.,60.,24.,60.2,2.4),(-35.,54.,-16.,54.2,3.),(24.,56.,54.,56.2,3.),(-61.,58.,-35.,58.2,2.8),(-57.2,41.,-57.,58.,3.8),(18.,-20.,18.2,-9.,4.6),(22.,-9.2,23.4,-9.,4.4),(-57.2,-61.,-57.,-44.,5.),(24.,56.,24.2,60.,2.8),(-16.2,54.,-16.,60.,2.8),(-35.2,54.,-35.,58.,2.8)): E(*q,14.)
    # ======== bath
    B_=[(-50.6,-15.6),(-41.4,-15.6),(-50.6,-6.4),(-41.4,-6.4)]
    for x,z in B_: P('bigcol',x,z,0,y=0);put(('barch','c'),lambda:bark(),mv(x,0,z))
    for x,z,a in ((-46.,-15.6,0),(-46.,-6.4,0),(-50.6,-11.,90),(-41.4,-11.,90)): put(('barch',),lambda:bigarch(),mv(x,0,z,ry=R_(a)));M.col.append(dict(x=x,z=z,hx=4.6 if a==0 else .31,hz=.31 if a==0 else 4.6,a=0.,y0=8.,y1=9.2,m=0,f=3))
    put(('squin',4.),lambda:squinch(4.,4.2,0,.5),mv(-46.,9.2,-11.));put(('sdome',4.),lambda:stardome(4.,3.7),mv(-46.,9.7,-11.));put(('sdome','b',4.),lambda:domebase(4.,4.2),mv(-46.,9.8,-11.))
    for x,z in ((-53.4,-4.4),(-50.8,-20.4),(-41.,-2.6),(-41.,-20.4)): put(('squin',2.),lambda:squinch(2.,2.1,0,.6),mv(x,9.2,z));put(('sdome',2.),lambda:stardome(2.,1.9,2,8),mv(x,9.8,z));put(('sdome','b',2.),lambda:domebase(2.,2.1,.3),mv(x,9.8,z))
    for x,z,k in ((-46.,-15.6,'lampM'),(-46.,-6.4,'lampM'),(-50.6,-11.,'lampM'),(-41.4,-11.,'lampM')): M.lamp(x,8.72,z,kind=k,p=5.)
    for x,z in ((-54.4,-13.),(-46.,-21.6),(-46.,1.6),(-54.2,2.)): M.lamp(x,9.2,z,kind='lampL',p=5.)
    for x,z in ((-36.3,-21.),(-36.3,-11.),(-36.3,-1.),(-53.,-25.7),(-44.5,-25.7)): M.lamp(x,4.2,z,kind='lampO2',p=3.);M.lamp(x,9.2,z,kind='lampM',p=3.6)
    stairrail(M,-55.07,-20.7,4.4,7.4,0);E(-55.1,-24.4,-55.0,-17.,0,5.4)
    rl(M,'b',-37.46,-24.4,-37.46,5.,4.4);rl(M,'b',-55.,-24.54,-37.6,-24.54,4.4)
    for q in (('stbench',-46.,-6.9,0),): 0
    fr(M,BATHL,[(-50.,-20.)],seed=21,dens=.82,lampd=1e3)
    pm(M,[('urn',-49.9,-17.6,0,0),('urn',-42.1,-17.6,0,1),('urn',-49.9,-4.4,0,2),('urn',-42.1,-4.4,0,3),('stbench',-46.,-17.9,0),('stbench',-52.6,-9.,90),('amph',-43.4,-8.0,20,2),('lampfl',-41.,4.2,0),('banan',-55.9,3.9,0,0),('banan',-38.3,-23.7,0,1)],y=0.)
    P('cush',-44.6,-9.2,20,y=.45,seed=1);P('cush',-47.4,-12.6,70,y=.45,seed=3);P('jugs',-48.2,-9.,40,y=.45,seed=1);P('basO',-43.9,-13.2,0,y=.45,seed=0)
    pm(M,[('divanC',0,0)] if 0 else [('chest',-36.,-24.,0,1),('divan',-35.5,-16.,-90,1),('urnS',-35.4,-8.,0,3),('divan',-35.5,-4.,-90,2),('divan',-50.,-26.5,0,0),('jarp',-41.4,-26.6,0,2),('jarp',-42.1,-26.65,0,5)],y=4.4)
    pm(M,[('bedp',-42.6,-36.4,0,1),('divan',-42.6,-35.0,0,2),('divan',-42.6,-37.8,180,0),('teat',-40.3,-36.4,30),('carpB',-47.6,-36.4,90,0),('carpB',-37.6,-36.6,90,1),('stbench',-49.2,-39.,90)],y=0.)
    fr(M,BATHL+[('divanC',.78,.46),('chest+',.62,.36),('shelf',.82,.24)],[(-42.,-36.)],seed=3,lamp='lampO2',lampd=5.6,lp=2.8)
    # ======== throne hall
    top=4.2
    arcade(M,7.41,-36.41,-7.41,-36.41,5,0,3.5,top,'twin');arcade(M,-7.41,-36.41,-7.41,-21.18,5,0,3.5,top,'twin',end=1,c1=.18);arcade(M,7.41,-21.18,7.41,-36.41,5,0,3.5,top,'twin',c0=.18)
    for x in (-7.41,7.41): put(('arck','t'),lambda:arck(1.58,4.2),mv(x,0,-36.41))
    rl(M,'w',-7.28,-36.2,-7.28,-21.,4.4);rl(M,'w',7.28,-36.2,7.28,-21.,4.4);rl(M,'w',-7.2,-36.28,7.2,-36.28,4.4);rl(M,'w',-10.94,-31.3,-10.94,-21.,4.4);stairrail(M,-11.07,-27.7,4.4,7.4,0);E(-11.1,-31.4,-11.0,-24.,0,5.4)
    P('throne',0.,-22.5,180,y=0)
    for i,z in enumerate((-36.0,-31.5,-27.0)): P('carpA',0.,z,0,y=.0)
    for z in (-33.4,-26.4): M.lamp(0.,9.4,z,kind='chandB',p=7.)
    for x in (-10.,10.2):
        for z in (-36.8,-30.4,-23.6): M.lamp(x,4.2,z,kind='lampO2',p=3.);M.lamp(x,9.4,z,kind='lampM',p=3.6)
    M.lamp(0.,4.2,-37.7,kind='lampO2',p=3.);M.lamp(0.,9.4,-37.7,kind='lampM',p=3.4)
    for x in (-3.,3.): P('fire',x,-23.,0,y=0);P('lampfl',x*1.0,-25.6,0,y=0) if 0 else None
    pm(M,[('divan',-5.5,-31.8,90,0),('divan',5.5,-31.8,-90,0),('teat',-4.4,-31.8,20),('teat',4.4,-31.8,50),('urn',-5.6,-35.2,0,1),('urn',5.6,-35.2,0,3),('crate2',-5.3,-27.4,4,1),('chest',5.4,-27.2,-84,1),('chest',5.5,-26.1,-96,0),('jarp',4.6,-26.,0,2)],y=0.)
    fr(M,TEA+[('urn1',.36,.36)],[(0.,-30.)],seed=9,dens=.6,lampd=1e3)
    pm(M,[('divan',12.5,-33.,-90,1),('teat',11.6,-33.,20),('books',12.75,-28.6,-90,1),('books',12.75,-26.7,-90,2),('divan',12.5,-23.6,-90,2),('chest',-9.1,-38.5,0,0),('rugr',-5.6,-38.2,90,1),('books',2.,-38.75,0,0),('books',3.9,-38.75,0,3),('crate',-8.9,-24.2,4,1),('urn',8.1,-37.9,0,2),('jarp',-12.4,-38.4,0,4),('jarp',-11.7,-38.5,0,7)],y=4.4)
    for x,z,a in ((9.9,-30.,0),(-9.2,-34.4,0),(0.,-37.6,90)): P('carpS',x,z,a,y=4.4,seed=int(abs(x))%2)
    # ======== hall of columns
    for z in (-19.8,-16.1): arcade(M,17.2,z,28.8,z,3,0,4.2,4.9,'one',end=1,c0=.2,c1=.2)
    for x in (20.2,25.8):
        for z in (-22.4,-13.): M.lamp(x,4.9,z,kind='lampM',p=4.)
        M.lamp(x,4.9,-17.95,kind='lampM',p=3.6)
    pm(M,[('crate2',24.8,-22.6,6,1),('crate',26.4,-23.,-8,2),('chest',18.2,-22.4,90,0),('rugr',19.2,-11.2,80,1),('rugr',20.4,-11.1,95,2),('crate2',24.,-12.6,4,0),('sack',22.8,-12.1,20,1),('sack',22.6,-13.,60,3),('amph',28.2,-10.8,0,1),('amph',27.6,-10.7,0,4),('jugs',24.8,-22.6,20,1,1.6)],y=0.)
    fr(M,TEA,[(23.,-14.)],seed=12,dens=.55,lampd=1e3);P('carpA',22.,-17.95,90,y=0)
    # ======== arcades of the garden
    kc=['one','twin'];kw=dict(y=0,h=3.3,top=4.)
    arcade(M,-14.21,-16.21,-14.21,20.21,13,col=kc,**kw);arcade(M,-14.21,20.21,14.21,20.21,11,col=kc,**kw);arcade(M,14.21,20.21,14.21,-16.21,13,col=kc,**kw);arcade(M,14.21,-16.21,-14.21,-16.21,11,col=kc,**kw)
    for x in (-14.21,14.21):
        for z in (-16.21,20.21): put(('arck','g'),lambda:arck(1.58,4.),mv(x,0,z))
    for q in ((-14.12,-16.2,-14.12,20.2),(14.12,-16.2,14.12,20.2),(-14.,-16.12,14.,-16.12),(-14.,20.12,14.,20.12)): rl(M,'b',*q,4.4)
    # verandas: lamps, things at the walls
    for z in (-13.,-7.,-1.,5.,11.,17.): M.lamp(-16.,4.,z,kind='lampO',p=2.6);M.lamp(16.,4.,z,kind='lampO',p=2.6)
    for x in (-15.6,-9.6,-3.4,3.4,9.6,15.6): M.lamp(x,4.,22.,kind='lampO',p=2.6)
    for x in (-11.6,-5.8,0.,5.8,11.6): M.lamp(x,4.,-18.,kind='lampO',p=2.6)
    fr(M,VERA,[(-16.,2.),(16.,2.),(-16.,22.),(0.,-18.)],seed=31,dens=.62,lampd=1e3)
    # ---- orange court: arcades with green tiles over them
    arcade(M,-53.81,7.2,-53.81,32.81,10,col=kc,c0=.2,**kw);arcade(M,-53.81,32.81,-33.2,32.81,8,col=kc,end=1,c1=.2,**kw);put(('arck','g'),lambda:arck(1.58,4.),mv(-53.81,0,32.81))
    for i in range(9): z=7.+(32.6-7.+.45)*(i+.5)/9;put(('eaveC',),lambda:eave(2.91,.95),mv(-53.62,4.12,z-.1 if i else z,ry=math.pi/2))
    for i in range(7): x=-53.6+20.6*(i+.5)/7;put(('eaveD',),lambda:eave(2.96,.95),mv(x,4.12,32.62,ry=math.pi))
    for z in (10.,16.,22.,28.,34.2): M.lamp(-55.3,4.,z,kind='lampO',p=2.6)
    for x in (-50.,-44.,-38.): M.lamp(x,4.,34.3,kind='lampO',p=2.6)
    fr(M,VERA,[(-55.3,20.),(-40.,34.)],seed=33,dens=.7,lampd=1e3)
    # ======== roof walks round the garden
    pm(M,[('parasol',-16.4,-12.6,0,1),('divan',-17.4,-12.4,90,0),('teat',-16.3,-11.4,20),('jarp',-17.6,-6.7,0,1),('urnS',-17.6,-5.9,0,3),('crate2',-16.9,-1.6,4,1),('crate',-16.8,3.4,-6,0),('rugr',-17.3,5.2,2,1),('chest',-17.6,12.,90,0),('parasol',-16.2,14.4,0,2),('cush',-16.8,13.6,30,1),('cush',-15.8,15.2,60,4),
        ('parasol',16.4,-6.4,0,0),('divan',17.4,-6.,-90,1),('teat',16.3,-5.2,40),('crate2',16.9,2.,-4,0),('jarp',17.6,6.6,0,2),('jarp',17.6,7.3,0,6),('chest',17.5,14.6,-90,1),('crate',16.9,17.,5,2),
        ('crate2',-10.4,22.9,3,1),('parasol',-5.,22.2,0,0),('divan',-5.,23.4,180,2),('teat',-4.8,21.4,10),('basO',3.4,23.4,0,1),('basD',4.2,23.5,0,0),('crate2',9.4,22.8,-5,2),('jarp',17.2,23.2,0,3),
        ('crate2',-4.6,-18.9,4,1),('divan',0.,-19.4,0,0),('teat',0.,-18.3,30),('urn',-12.9,-19.3,0,1),('urn',12.9,-19.3,0,4),('crate',5.2,-19.,-7,0),('carpS',0.,-18.2,90,1)],y=4.4)
    for z in (-9.6,9.): put(('uniq','laun',int(z)),lambda:laundry(3.4,1),mv(-17.,6.7,z,ry=math.pi/2));put(('uniq','laun2',int(z)),lambda:laundry(3.4,2),mv(17.,6.7,z+3.,ry=math.pi/2)) if z>0 else None
    # ======== garden
    P('kiosk',0.,2.,0,y=.3);P('carpS',0.,2.,0,y=.3) if 0 else None
    for q in ((0,0,'cush',-1.2,.6,20,0),(0,0,'cush',1.3,.9,60,2),(0,0,'cush',.9,3.4,10,3),(0,0,'cush',-1.1,3.2,40,5)): P(q[2],q[3],q[4],q[5],y=.3,seed=q[6])
    P('teat',0.,2.,20,y=.3);P('divanS',-2.7,2.,90,y=.3,seed=0);P('divanS',2.7,2.,-90,y=.3,seed=1);M.lamp(0.,4.24,2.,kind='lampM',p=3.4)
    for sx in (-1,1):
        for a,b,c,d in ((2.8,-14.2,12.2,-5.6),(7.4,-5.6,12.2,-1.),(2.8,9.6,12.2,18.2),(7.4,5.,12.2,9.6)):
            x0,x1=sorted((sx*a,sx*c));z0,z1=b,d # kerbs, not where the two lawns join
            for p,q,r_,s_ in ((x0,z0,x1,z0),(x0,z1,x1,z1),(x0,z0,x0,z1),(x1,z0,x1,z1)):
                if abs(q-s_)<.01 and (abs(q+5.6)<.01 or abs(q-9.6)<.01):
                    if a<5: p,r_=sorted((sx*2.8,sx*7.4))
                    else: continue
                L=math.hypot(r_-p,s_-q);n=max(1,round(L/3.2));l=round(L/n,3)
                for i in range(n): t=(i+.5)/n;put(('curb',l),lambda:curb(l),mv(p+(r_-p)*t,0,q+(s_-q)*t,ry=0 if abs(s_-q)<.01 else math.pi/2))
        i=0 if sx<0 else 1
        pm(M,[('palmO',sx*10.4,-12.4,20,i),('palmO',sx*9.9,-3.2,70,i+1),('palmO',sx*10.2,16.4,40,i+2),('palmO',sx*9.8,6.6,10,i),('palmL',sx*5.4,-11.8,0,i),('palmL',sx*6.,15.6,0,i+1),
            ('cypr',sx*3.5,-13.4,0,0),('cypr',sx*3.5,-10.3,30,1),('cypr',sx*3.5,-6.5,60,2),('cypr',sx*3.5,10.5,0,1),('cypr',sx*3.5,14.3,30,0),('cypr',sx*3.5,17.5,60,2),
            ('hedge3',sx*sx*5.6,-6.05,0,0),('hedge3',sx*5.6,10.05,0,1),('hedge3',sx*11.85,-9.6,90,1),('hedge3',sx*11.85,13.8,90,0),('hedge2',sx*7.8,-13.8,0,1),('hedge2',sx*8.2,17.8,0,0),
            ('citrus',sx*7.9,-8.8,0,i),('banan',sx*8.9,-13.,0,i),('banan',sx*11.5,17.4,0,i+1),('monst',sx*11.4,-13.6,0,i),('monst',sx*8.,8.4,0,i+1),('bougt',sx*11.3,-1.8,0,i),('bougt',sx*8.1,5.7,30,i+1),('bougt',sx*5.,17.4,60,2),('bush',sx*6.6,-13.,0,i),('bush',sx*5.1,12.4,0,i+1),('monst',sx*4.9,-8.2,0,3)],y=0.)
        pm(M,[('lpost2',sx*6.75,-4.7,0,i),('lpost2',sx*6.75,8.7,0,i+1),('stbench',sx*6.75,-2.2,90),('stbench',sx*6.75,6.2,90),('urn',sx*13.2,-.4,0,i),('urn',sx*13.2,4.4,0,i+1)],y=0.)
        for x,z,s in ((5.2,-3.,0),(5.1,6.9,1),(2.7,7.2,2),(9.6,2.4,1),(12.6,1.6,3),(.5,-6.,0),(-.4,-10.8,2),(.3,9.6,3),(-.3,15.,1)): P('lily',sx*x,z,sx*30*s,y=-.342,seed=s+i)
        for x,z in ((5.6,-3.6),(5.5,7.5)): P('reed',sx*x,z,sx*20,y=-.95,seed=i)
    pm(M,[('basD',-8.4,-14.9,0,0),('basO',-9.2,-15.,0,1),('basD',9.,19.,0,2)],y=0.)
    # ======== orange court
    border(M,-48.12,13.88,-41.88,28.12)
    for i,(x,z) in enumerate(PIT): border(M,x-.8,z-.8,x+.8,z+.8,w=.16);P('citrbig',x,z,i*50,y=0.,seed=i)
    pm(M,[('urn',-49.1,13.,0,0),('urn',-40.9,13.,0,1),('urn',-49.1,29.,0,2),('urn',-40.9,29.,0,3),('stbench',-49.3,19.,90),('stbench',-49.3,24.6,90),('stbench',-40.7,19.,90),('stbench',-40.7,24.6,90),('hedge3',-46.4,10.9,0,0),('hedge2',-43.6,11.,3,1),('hedge3',-44.8,30.5,0,1),('hedge3',-35.4,17.2,90,0),('hedge2',-35.4,26.,90,1),
        ('crate2',-34.2,12.,3,1),('crate',-34.1,25.3,-6,0),('sack',-34.4,27.6,20,1),('basD',-37.,30.9,0,0),('basO',-37.8,31.1,0,1),('basD',-36.2,31.,0,2),('lpost2',-49.4,31.2,0,0),('lpost2',-36.6,8.2,0,1),('bougt',-34.2,30.,0,0),('banan',-52.6,31.6,0,0),('monst',-52.7,8.,0,1),('banan',-34.1,7.9,0,1),('jarp',-52.4,14.7,0,1),('jarp',-52.6,24.7,0,4)],y=0.)
    for x,z,s in ((-46.4,17.8,0),(-43.6,19.4,1),(-45.6,22.6,2),(-43.4,24.6,3),(-47.2,20.8,1)): P('lily',x,z,s*40,y=-.342,seed=s)
    P('fountS',-45.,21.2,0,y=-.95) if 0 else None
    # ======== date garden
    border(M,-55.6,43.6,-50.2,56.2);border(M,-45.8,43.6,-40.4,56.2)
    pm(M,[('palmO',-54.2,45.6,0,0),('palmO',-51.6,48.8,40,1),('palmT',-54.4,51.8,80,0),('palmO',-51.7,54.9,10,2),('palmO',-44.4,45.2,60,1),('palmT',-41.9,48.6,20,1),('palmO',-44.6,52.2,30,0),('palmO',-41.8,55.2,70,2),('palmL',-54.4,55.2,0,0),('palmL',-41.9,44.7,0,1),
        ('hedge3',-50.6,51.9,90,0),('hedge2',-45.4,48.8,90,1),('hedge3',-40.8,51.8,90,1),('banan',-54.9,48.7,0,0),('banan',-43.2,50.4,0,1),('monst',-52.8,46.8,0,0),('monst',-44.9,54.9,0,2),('bougt',-51.,44.4,0,1),('bush',-41.2,46.8,0,1),('bush',-53.,53.2,0,2),
        ('well',-48.,49.4,10),('trough',-48.,52.4,4),('basD',-49.6,46.2,0,0),('basD',-46.5,45.6,0,1),('basO',-49.5,55.3,0,2),('basD',-46.3,55.4,0,0),('basD',-39.8,46.,0,1),('basO',-39.7,46.8,0,0),
        ('cart',-37.4,54.2,24,0),('crate2',-36.2,56.8,4,1),('crate',-37.9,56.9,-6,0),('parasol',-37.4,48.,0,1),('teat',-37.2,46.9,20),('cush',-38.4,47.4,30,1),('cush',-36.4,48.6,70,3),('cush',-37.6,49.,10,4),('jugs',-47.2,47.6,30,1),('crate2',-48.1,57.2,3,0),('hay',-56.2,57.2,3),('hay',-55.2,57.3,-5),('jarp',-49.9,41.6,0,2),('jarp',-49.05,41.55,0,8),('crate2',-43.6,42.1,4,2),('sack',-42.2,41.9,30,1),('sack',-42.,42.6,80,4)],y=0.)
    # ======== west road
    pm(M,[('palmO',-34.,52.8,0,1),('palmO',-16.9,52.9,50,0),('hay',-32.8,45.7,2),('hay',-31.8,45.75,-3),('cart',-28.4,51.8,-66,1),('camel',-22.6,51.2,96,1),('trough',-25.,53.3,0),('crate2',-19.,53.,3,1),('crate',-20.6,53.2,-7,0),('barrel',-17.4,45.9,0,0),('barrel',-18.1,45.7,0,1),('sack',-26.4,45.7,30,1),('sack',-25.7,45.8,70,2),('amph',-19.6,45.7,0,3),('camsad',-30.6,49.6,20,1),('stall',-31.2,52.8,180,3)],y=0.)
    # ======== T yard
    for x,z,s in ((-11.8,57.7,0),(17.8,57.6,1)): P('tentB',x,z,180,y=0,seed=s);P('carpS',x-.7,57.6,0,y=0,seed=0);P('carpS',x+.9,57.6,0,y=0,seed=1);P('cush',x-1.7,58.,20,y=0,seed=s);P('cush',x+.2,58.7,60,y=0,seed=s+2);P('teat',x+.4,57.4,10,y=0);P('chest',x+2.3,59.1,180,y=0,seed=s);P('sack',x-2.4,59.1,30,y=0,seed=s+1)
    pm(M,[('campf',3.,58.,0),('cush',1.6,57.6,20,0),('cush',4.4,57.5,70,1),('cush',3.9,59.2,10,3),('camel',8.8,58.2,102,0),('camel',-4.4,58.3,-84,2),('camsad',6.,59.3,8,0),('camsad',-1.8,59.2,-6,1),('hay',11.6,59.2,4),('hay',11.7,59.2,-3,0,.45),('palmO',-15.1,59.,0,2),('palmO',22.9,59.,40,0),('palmT',13.,59.3,20,0),('palmO',-7.8,59.4,20,1),
        ('cart',-13.2,47.2,28,0),('crate2',16.,46.2,3,1),('crate',14.4,46.,-5,0),('crate',16.1,46.2,12,2,1.6),('sack',13.,45.7,20,1),('sack',12.3,45.75,70,3),('barrel',11.3,45.6,0,1),('amph',-9.2,45.5,0,1),('amph',-9.9,45.6,0,4),('basO',-10.8,45.7,0,1),('stall',2.,46.5,0,1),('basD',-.5,45.7,0,1),('well',18.9,49.6,20),('trough',18.8,51.8,10),('jugs',17.8,48.3,40,0),
        ('crate2',-13.,51.9,8,2),('crate',-13.2,53.4,-10,1),('sackO',-11.9,51.4,40,2),('lpost',-8.4,45.55,90,0),('lpost',7.4,45.5,90,1)],y=None)
    # ======== east yard, promenade
    pm(M,[('pickup',28.,52.8,78,0),('crate2',31.8,46.2,3,1),('crate2',31.9,47.9,-4,0),('crate',31.8,46.3,10,2,1.6),('barrel',33.2,46.,0,0),('hay',26.,55.2,3),('hay',27.,55.3,-4),('palmO',24.8,54.9,0,1),('palmO',40.6,54.8,30,2),('crate2',37.6,54.6,6,2),('crateL',35.9,54.9,-4,0),('sack',34.6,55.,20,1),('jerry',30.,54.9,20),('tires',32.4,54.9,0,0),('cart',38.9,49.8,-60,1),('amph',40.9,46.,0,2),('amph',40.2,45.8,0,5),('basO',39.2,45.7,0,0),('wbarrel',26.,45.8,0,0),('wbarrel',26.8,45.75,0,1)],y=None)
    for i,z in enumerate((17.4,25.4,33.,41.4,49.8)): pits(M,52.5,z);P('palmT',52.5,z,i*70,y=0.,seed=i)
    for i,z in enumerate((21.4,29.4,37.2,45.6,53.8)): P('lpost',53.2,z,180 if i%2 else 180,y=0,seed=i)
    for z in (23.3,31.2,43.6,51.8): P('stbench',53.1,z,90,y=0)
    pm(M,[('stall',43.4,27.6,90,0),('stall',43.4,33.4,90,3),('stall',43.4,43.6,90,2),('crate2',43.2,30.4,2,1),('sack',42.7,35.6,20,1),('sack',42.7,36.2,60,3),('basO',42.7,38.,0,0),('basD',42.7,38.8,0,1),('crate2',48.,26.8,4,0),('crate',48.2,28.3,-8,1),('bedp',48.,35.6,90,0),('crate2',47.4,43.,-5,2),('crate',47.6,41.5,6,0),('sackO',48.6,44.,20,2),('hedge3',48.6,49.6,0,0),('cart',45.6,53.6,80,0),('crateL',49.2,17.6,4,1),('barrel',47.8,17.,0,1),('barrel',48.,17.75,0,0),('jarp',42.6,24.2,0,2),('jarp',42.6,24.9,0,5)],y=None)
    # quay edge: ropes, boats, water wheel
    for a,b in ((14.4,34.),(38.4,55.8),(-5.8,.6),(3.4,9.8),(-36.,-25.2),(-20.3,-9.4),(-57.8,-40.4)): rl(M,'r',53.84,a,53.84,b,0)
    put(('big','noria'),lambda:noria(3.6),mv(55.7,1.35,36.2));put(('big','noriast'),lambda:noriast(3.6,.9,-2.6),mv(55.7,1.35,36.2))
    P('rowb',56.,27.6,6,y=-.35,seed=0);P('rowb',55.8,48.6,-4,y=-.35,seed=1);P('feluc',57.6,43.2,4,y=-.35,seed=1);P('feluc',57.4,-49.,-6,y=-.35,seed=2);P('rowb',55.8,6.6,3,y=-.35,seed=1);P('feluc',57.4,-3.4,2,y=-.35,seed=0)
    for z in (15.6,19.6,24.,30.6,41.,46.8,52.6,-33.,-29.,-12.,-43.,-50.,-56.): P('reed',55.2+.5*math.sin(z*3.),z,z*7,y=-.85,seed=int(abs(z))%3)
    # ---- promenade in the north
    pm(M,[('palmO',52.4,-4.2,0,0),('palmO',52.4,7.6,60,2),('crate2',43.4,-4.4,4,1),('crate',43.2,-2.95,-8,0),('crate2',48.6,6.2,-4,2),('crate',48.4,7.7,7,1),('sack',50.,6.,20,1),('stbench',53.1,5.4,90),('stbench',53.1,-1.6,90),('lpost',49.4,9.6,0,0),('lpost',53.2,-.2,180,1),('bedp',47.6,-2.7,0,1),('jarp',42.6,6.,0,1),('jarp',42.6,6.65,0,3),('urn',42.7,4.4,0,2)],y=0.)
    for x,z in ((52.4,-4.2),(52.4,7.6)): pits(M,x,z)
    for x,z,s in ((46.,1.,0),): 0
    P('lily',43.2,2.,20,y=-.342,seed=0);P('lily',52.9,1.7,70,y=-.342,seed=2)
    # ======== terrace A
    yA=.9
    for q in ((35.08,-26.9,35.08,-23.4),(35.08,-19.,35.08,-15.5),(35.,-26.92,39.4,-26.92),(43.8,-26.92,48.,-26.92),(35.,-15.48,39.4,-15.48),(43.8,-15.48,48.,-15.48),(47.92,-26.9,47.92,-15.5)): rl(M,'b',*q,yA)
    P('perg',38.,-24.6,0,y=yA,seed=1);P('divan',37.2,-25.8,0,y=yA,seed=0);P('teat',37.2,-24.7,20,y=yA);P('carpS',38.,-24.6,90,y=yA,seed=0)
    pm(M,[('bowl',45.,-24.2,0),('crate2',45.6,-18.2,4,1),('crate2',45.4,-16.5,-3,0),('crate',45.5,-18.1,14,2,yA+1.6),('crate2',37.4,-17.4,2,2),('crate',38.9,-17.5,-8,0),('sack',37.3,-16.3,20,1),('rugr',46.9,-21.,4,1),('chest',46.9,-19.7,-90,0),('jugs',45.4,-16.5,30,1,yA+1.6),('urn',45.4,-26.2,0,2),('jarp',36.1,-22.6,0,4)],y=yA)
    for x,z in ((35.6,-26.4),(47.4,-26.4),(35.6,-16.),): P('lpost2',x,z,0,y=yA)
    pm(M,[('parasol',51.,-31.4,0,0),('divan',51.,-35.3,0,1),('divan',49.,-33.6,90,2),('teat',50.4,-33.4,20),('cush',51.8,-32.6,40,3),('palmO',44.6,-34.6,0,1),('hedge3',40.6,-32.6,4,0),('citrus',46.8,-35.2,0,1),('crate2',32.,-28.,4,1),('crate',31.8,-29.6,-6,0),('barrel',31.,-27.,0,1),('bedp',50.9,-26.8,90,2),('crate2',51.4,-17.4,-4,2),('crate',51.6,-15.9,6,0),('crate',51.5,-17.4,14,1,1.6),('sack',50.2,-18.4,20,2),('palmO',52.4,-13.4,40,0),('hedge3',37.2,-12.2,0,1),('jarp',30.6,-18.6,0,1),('jarp',30.6,-17.9,0,5),('urn',30.7,-24.6,0,1),('amph',39.9,-9.6,0,1),('amph',40.6,-9.55,0,4),('sack',41.6,-9.7,30,2),('stbench',53.1,-30.,90),('lpost',53.2,-26.,180,0),('lpost',53.2,-19.6,180,1),('lpost2',30.6,-31.,0,2),('stall',46.6,-30.6,180,3)],y=0.)
    pits(M,44.6,-34.6);pits(M,52.4,-13.4)
    # balcony
    rl(M,'w',29.08,-11.36,29.08,-9.,4.4);rl(M,'w',38.92,-11.36,38.92,-9.,4.4);rl(M,'w',29.,-11.34,39.,-11.34,4.4)
    for x in (30.4,34.,37.8): put(('colB',),lambda:colm(4.2,.17,0),mv(x,0,-11.15));M.col.append(dict(x=x,z=-11.15,hx=.19,hz=.19,a=0.,y0=0.,y1=4.2,m=0,f=3))
    M.lamp(32.2,4.2,-10.1,kind='lampO',p=2.4);M.lamp(36.,4.2,-10.1,kind='lampO',p=2.4);P('jarp',29.7,-10.1,0,y=4.4,seed=2);P('crateS',38.2,-9.6,8,y=4.4,seed=1)
    # pier
    rl(M,'r',54.4,-24.84,66.6,-24.84,0);rl(M,'r',54.4,-20.66,66.6,-20.66,0);rl(M,'r',66.84,-24.8,66.84,-20.7,0)
    pm(M,[('crate2',64.8,-23.8,4,1),('crate',63.2,-24.,-6,0),('barrel',65.9,-22.6,0,0),('crate2',58.6,-21.6,-3,2),('sack',57.2,-21.3,20,1),('basO',60.2,-21.3,0,0),('amph',62.6,-21.2,0,2),('amph',63.2,-21.2,0,5),('lpost',66.3,-21.2,180,0),('lpost',56.,-24.4,0,1),('crate',58.7,-21.6,14,1,1.6)],y=None)
    P('feluc',60.,-26.6,88,y=-.35,seed=0);P('feluc',61.4,-18.8,-90,y=-.35,seed=1);P('rowb',68.4,-22.8,4,y=-.35,seed=0)
    # ======== court in the north-east
    border(M,20.,-57.2,33.,-54.6);border(M,39.4,-57.2,52.4,-54.6)
    pm(M,[('cypr',x,-56.,x*20,int(x)%3) for x in (21.,24.4,27.8,31.6,40.6,44.,47.8,51.2)]+[('hedge3',22.7,-55.,0,0),('hedge3',30.2,-55.,0,1),('hedge3',42.4,-55.,0,1),('hedge3',49.4,-55.,0,0),('bougt',26.2,-55.6,0,0),('bougt',46.,-55.6,0,1),('monst',29.6,-56.4,0,1),
        ('fountain',29.4,-48.6,0),('palmO',36.2,-55.6,0,1),('crate2',44.6,-44.4,4,1),('crate2',46.2,-44.2,-3,2),('crate',44.8,-44.4,12,0,1.6),('perg',48.6,-49.4,0,0),('stbench',47.4,-49.4,0),('stbench',49.8,-49.6,0),('hedge3',38.6,-49.2,90,0),('hedge3',21.,-45.4,0,1),('cart',26.8,-42.,-20,0),('crate',31.,-41.2,4,1),('crate2',32.4,-41.4,-5,0),('sack',30.,-41.,20,1),('urn',19.,-47.8,0,1),('urn',19.,-54.,0,2),('jarp',19.,-41.2,0,2),('jarp',19.7,-41.,0,6),('stbench',53.1,-46.,90),('stbench',53.1,-52.4,90),('lpost',53.2,-41.4,180,1),('lpost',53.2,-49.2,180,0),('barrel',40.4,-41.,0,0),('barrel',41.1,-41.05,0,1),('crateL',49.4,-41.2,2,1)],y=None)
    pits(M,36.2,-55.6)
    # ======== court of the CT
    for sx in (-1,1):
        i=0 if sx<0 else 1;border(M,*sorted((sx*4.6,sx*14.2))[:1],-56.4,sorted((sx*4.6,sx*14.2))[1],-51.);border(M,sorted((sx*4.6,sx*14.2))[0],-47.4,sorted((sx*4.6,sx*14.2))[1],-42.)
        pm(M,[('cypr',sx*5.3,-55.7,0,0),('cypr',sx*13.5,-55.7,30,1),('cypr',sx*13.5,-42.7,60,2),('cypr',sx*5.3,-42.7,10,1),('palmO',sx*9.4,-54.4,0,i),('palmL',sx*11.6,-44.,0,i),('citrus',sx*7.2,-56.,0,i),('citrus',sx*11.8,-56.,0,i+1),('hedge3',sx*9.4,-42.4,0,i),('hedge2',sx*13.8,-52.6,90,0),('bougt',sx*6.4,-44.,0,i),('bougt',sx*12.9,-54.2,0,i+1),('monst',sx*10.2,-43.4,0,i),('bush',sx*7.,-54.4,0,i),
            ('stbench',sx*3.4,-57.4,0),('urn',sx*2.6,-41.,0,i),('fire',sx*4.,-41.,0),('stbench',sx*15.4,-44.6,90),('lpost2',sx*15.2,-48.3,0,i)],y=0.)
    P('bowl',0.,-49.4,0,y=0);P('crate2',-14.9,-41.2,4,y=0,seed=1);P('crate',14.9,-41.1,-5,y=0,seed=0);P('sack',-12.3,-40.8,20,y=0,seed=1)
    # ======== cypress alley, small court
    border(M,-45.2,-55.4,-22.,-53.2);border(M,-45.2,-46.8,-41.,-44.8)
    pm(M,[('cypr',-44.2+3.6*i,-54.4,i*40,i%3) for i in range(7)]+[('hedgeL',-43.4+4.4*i,-53.55,0,i%2) for i in range(5)]+[('palmO',-43.,-45.8,0,1),('bougt',-44.6,-46.2,0,0),('monst',-41.7,-45.4,0,2),('stbench',-42.4,-52.3,0),('urn',-35.2,-52.,0,1),
        ('cart',-33.8,-46.6,-24,0),('crate2',-24.8,-51.4,5,1),('crate',-26.4,-51.6,-8,0),('bedp',-37.4,-49.6,0,2),('sack',-31.4,-44.9,20,1),('sack',-30.7,-44.8,70,3),('barrel',-26.4,-44.7,0,0),('barrel',-25.7,-44.65,0,1),('jarp',-45.3,-49.,0,1),('jarp',-45.2,-49.7,0,5),('urn',-45.2,-52.,0,2),('crate2',-30.,-48.8,6,0),('lpost2',-40.6,-52.5,0,0),('lpost2',-28.4,-52.5,0,1)],y=0.)
    # ======== alley between the houses: cloth above, things at the walls
    for i,(z0,z1,h0,h1,c,c2) in enumerate(((-41.6,-37.6,5.6,5.2,'c9793a',None),(-35.6,-32.2,5.1,5.5,'2f6f7a','e8dcc0'),(-27.4,-23.4,5.5,5.1,'b8432e',None),(-20.6,-16.8,5.,5.4,'d8a23a','efe3c6'))): put(('uniq','sail',i),lambda z0=z0,z1=z1,h0=h0,h1=h1,c=c,c2=c2,i=i:sail([(-23.98,h0,z0),(-20.02,h1,z0+.3),(-20.02,h0+.2,z1),(-23.98,h1,z1-.2)],c,.45,c2,i),mv())
    pm(M,[('amph',-20.6,-39.4,0,1),('amph',-20.6,-38.7,0,4),('crate2',-21.,-33.2,2,1),('crate',-20.95,-31.7,-5,0),('basO',-23.5,-33.6,0,0),('basD',-23.5,-32.8,0,1),('sack',-23.5,-28.3,20,1),('barrel',-20.5,-28.4,0,0),('crate',-23.2,-21.6,4,1),('sack',-23.4,-20.4,30,2),('jarp',-20.5,-19.2,0,2),('jarp',-20.5,-18.5,0,7),('jugs',-23.6,-17.6,90,0),('crate2',-23.,-13.2,3,0),('hay',-21.1,-12.6,2)],y=0.)
    put(('uniq','laun','a'),lambda:laundry(3.6,0),mv(-22.,4.6,-14.6));put(('uniq','flA'),lambda:flags((-23.9,5.9,-43.6),(-20.1,6.1,-42.4),.5,1),mv())
    # ======== caravan yard
    pm(M,[('camel',-1.2,34.2,96,2),('trough',-8.4,34.4,90),('crate2',2.6,35.6,4,1),('crate',2.8,34.,-7,0),('crate',2.6,35.6,16,2,1.6),('sack',1.,35.9,20,1),('sack',1.2,36.6,60,2),('hay',-8.4,38.8,4),('hay',-8.4,38.8,-5,0,.45),('barrel',8.4,38.9,0,0),('amph',8.4,32.1,0,1),('camsad',-2.9,38.8,0,1),('basO',-1.8,30.5,0,0),('basD',-1.,30.5,0,2),('wbarrel',.4,30.6,0,0)],y=None)
    for z,y,s in ((33.4,6.8,1),(36.,7.1,2)): put(('garl',17.9),lambda:garl(17.9,13,1.35),mv(0.,y,z))
    for x,z in ((-6.,30.9),(0.,30.9),(6.,30.9),(8.1,35.6)): M.lamp(x,4.2,z,kind='lampO',p=2.4)
    for q in ((-9.,31.72,7.12,31.72),(7.28,31.8,7.28,37.6)): rl(M,'w',*q,4.4)
    stairrail(M,3.5,37.67,4.4,7.4,-90);E(-.2,37.6,7.2,37.7,0,5.4)
    for x in (-5.4,0.,5.): put(('colW',),lambda:colm(4.2,.15,0),mv(x,0,31.6));M.col.append(dict(x=x,z=31.6,hx=.17,hz=.17,a=0.,y0=0.,y1=4.2,m=0,f=3))
    put(('colW',),lambda:colm(4.2,.15,0),mv(7.4,0,31.6)) if 0 else None
    for x,y,z in ((-5.4,3.9,42.2),(5.4,3.9,27.)): M.lamp(x,y,z,kind='lampO',p=2.6)
    # ======== patio
    P('bedp',32.,20.2,0,y=0,seed=1);P('bedp',32.,21.9,180,y=0,seed=2);P('citrbig',32.,21.05,0,y=.45,seed=1)
    pm(M,[('citrus',28.7,17.7,0,0),('citrus',35.3,17.7,0,1),('citrus',28.7,24.3,0,2),('citrus',35.3,24.3,0,0),('divan',26.6,23.4,90,0),('teat',27.6,23.3,20),('urn',26.6,16.,0,1),('stbench',29.6,15.5,0),('jarp',37.4,15.6,0,1),('basD',36.7,26.5,0,0),('basO',37.5,18.4,0,1)],y=0.)
    for a,b in ((27.72,16.72),(36.28,16.72),(27.72,25.28),(36.28,25.28),(30.6,16.72),(30.6,25.28)): put(('colW',),lambda:colm(4.2,.15,0),mv(a,0,b));M.col.append(dict(x=a,z=b,hx=.17,hz=.17,a=0.,y0=0.,y1=4.2,m=0,f=3))
    for q in ((27.72,16.72,36.28,16.72),(27.72,25.28,36.28,25.28),(27.72,16.8,27.72,25.2),(36.28,16.8,36.28,25.2)): rl(M,'w',*q,4.4)
    for x,z in ((26.9,15.9),(37.1,15.9),(26.9,26.1),(37.1,26.1),(32.,26.1)): M.lamp(x,4.2,z,kind='lampO',p=2.2)
    pm(M,[('divan',26.6,17.8,90,2),('jarp',26.4,24.4,0,3),('crate',37.2,23.,4,1)],y=4.4)
    # ======== tall halls
    for x0,x1,xs,zs in ((-25.2,-19.,-23.27,34.1),(30.,41.,31.93,34.1)): stairrail(M,xs,zs,4.4,7.4,0);E(xs+.02,30.4,xs+.1,37.8,0,5.4);rl(M,'w',xs+.1,30.32,x1,30.32,4.4)
    pm(M,[('loom',-20.6,36.4,-90,0),('loom',-20.6,39.6,-90,1),('rugr',-24.4,42.6,2,0),('crate2',-20.1,42.9,3,1),('crate2',-20.6,33.,4,0),('crate',-20.4,31.4,-6,1),('chest',-19.5,35.,-90,1)],y=0.)
    for x,z in ((-22.,34.),(-22.,40.5)): M.lamp(x,8.6,z,kind='chand',p=5.)
    M.lamp(-21.,4.2,29.2,kind='lampO',p=2.4);M.lamp(33.4,4.2,29.2,kind='lampO',p=2.4);M.lamp(38.4,4.2,29.2,kind='lampO',p=2.4)
    for x in (34.2,38.4):
        for z in (33.6,40.): M.lamp(x,8.6,z,kind='chand',p=5.)
    pm(M,[('stall',36.8,35.4,90,2),('crate2',34.4,40.6,5,1),('crate2',34.6,42.3,-4,0),('crate',34.4,40.6,18,2,1.6),('rugr',38.6,43.,88,1),('rugr',39.8,41.4,2,2),('chest',40.4,36.,-90,1),('chest',40.4,34.6,-94,0),('sackO',33.4,33.,20,1),('sack',34.2,32.6,60,2),('loom',38.6,32.,180,0),('books',40.75,38.6,-90,2),('basO',31.,39.4,0,1),('basD',31.,40.3,0,0),('amph',30.7,43.4,0,2),('amph',31.4,43.5,0,6)],y=None)
    for x,z,a,s in ((36.6,38.8,90,0),(-22.2,38.,0,1)): P('carpB' if s else 'carpA',x,z,a,y=0)
    pm(M,[('crate',-20.,28.8,4,1),('chest',39.3,28.5,0,0),('jarp',40.55,28.45,0,3)],y=4.4)
    # ======== passages with water
    for x in (-32.,-26.5,-21.): M.lamp(x,4.,-.4,kind='lampO3',p=2.6)
    for x in (21.,26.4,31.8,37.6): M.lamp(x,4.,-.4,kind='lampO3',p=2.6)
    pm(M,[('urn',-33.8,-1.3,0,1),('jarp',-20.6,-1.4,0,3),('stbench',26.4,-1.4,0),('urn',33.6,-1.35,0,2),('jarp',19.4,-1.4,0,5)],y=0.)
    # ======== rooms
    kw=dict(lamp='lampO2',lp=2.8,lampd=5.4)
    fr(M,STORE,[(-13.,30.),(-13.,40.),(13.,40.),(24.,36.)],seed=41,dens=.8,**kw);fr(M,TEA,[(13.,30.),(3.,42.),(-25.,-6.),(24.,-5.),(22.,15.),(23.,-33.)],seed=42,dens=.72,**kw)
    P('oven',-31.,19.6,90,y=0);fr(M,KIT,[(-28.,-37.),(-25.,20.)],seed=43,dens=.8,**kw);fr(M,WEAVE,[(-28.,-20.)],seed=44,dens=.75,**kw);fr(M,SPICE,[(-25.,8.)],seed=45,dens=.8,**kw)
    fr(M,[('hay1',.50,.36),('hay1',.50,.36),('trou',.96,.34),('sackO2',.62,.36),('bas2',.72,.38),('barrel2',.62,.36)],[(-29.,36.)],seed=46,dens=.85,**kw)
    for x in (30.6,35.2): P('books',x,8.9,0,y=0,seed=int(x)%4);P('books',x,8.5,180,y=0,seed=int(x+1)%4)
    P('table',38.2,11.4,90,y=0);P('chair',37.2,11.4,90,y=0);P('teat',28.4,11.8,20,y=0);P('cush',27.4,11.8,0,y=0,seed=1);P('cush',28.6,12.8,60,y=0,seed=3)
    fr(M,BIB,[(33.,9.),(35.,-5.)],seed=47,dens=.85,**kw);fr(M,BIB,[(33.,9.,4.4)],seed=48,dens=.8,**kw);fr(M,WEAVE,[(-25.,8.,4.4)],seed=49,dens=.7,**kw)
    fr(M,SLEEP,[(-25.,-3.,4.4),(-25.,20.,4.4),(30.,-2.,4.4),(22.,15.,4.4),(24.,36.,4.4),(-11.,27.,4.4),(0.,27.,4.4),(11.,27.,4.4),(-13.,37.,4.4),(13.,37.,4.4)],seed=50,dens=.66,**kw)
    M.lamp(40.,8.6,18.,kind='lampO2',p=2.6);M.lamp(40.,8.6,24.,kind='lampO2',p=2.6);P('divan',40.6,22.4,-90,y=4.4,seed=1);P('jarp',40.6,25.8,0,y=4.4,seed=2)
    # posts and girders under the beams, folding screens
    def rows(y,z0,z1,X,Zp,low=0,k=None):
        h=3.84 if low else 4.04;h=k or h
        for x in X:
            put(('girdO',round(z1-z0,2)),lambda:girdO(z1-z0),mv(x,y+h,(z0+z1)/2));M.col.append(dict(x=x,z=(z0+z1)/2,hx=.12,hz=(z1-z0)/2,a=0.,y0=y+h-.26,y1=y+h,m=1,f=2))
            for z in Zp:
                if k: put(('postO',k),lambda:postO(k),mv(x,y,z));M.col.append(dict(x=x,z=z,hx=.15,hz=.15,a=0.,y0=y,y1=y+k,m=1,f=3))
                else: P('postL' if low else 'postO',x,z,0,y=y)
    rows(0.,13.4,27.6,(-25.5,),(15.7,20.5,25.4),1);rows(0.,4.2,13.,(-22.6,),(7.2,10.6),1);rows(0.,28.,44.,(24.3,),(32.,40.),1);rows(0.,-9.4,-2.6,(-28.4,-22.8),(-6.,),1);rows(0.,4.2,14.2,(33.3,),(7.2,11.4),1)
    rows(4.4,13.4,27.6,(-28.2,-23.2),(17.2,22.6));rows(4.4,3.6,13.,(-28.6,-22.6),(6.4,10.2));rows(4.4,-9.4,3.2,(-28.4,-22.6),(-6.,-.4));rows(4.4,-8.,3.2,(24.4,30.,35.6),(-4.8,.2));rows(4.4,4.2,14.2,(30.4,36.4),(7.2,11.4));rows(4.4,28.,44.,(24.3,),(32.,39.4))
    rows(0.,-39.,-27.,(20.6,25.8),(-35.8,-30.2),k=4.24);rows(0.,-42.,-31.,(-45.4,-40.4),(-39.6,-33.2),k=4.64)
    pm(M,[('scrO',-29.6,16.6,90,0),('scrO',-21.8,22.6,78,1),('scrO',27.2,-30.4,8,2),('scrO',21.6,36.4,90,0),('scrO',-47.6,-33.4,4,1)],y=0.);pm(M,[('scrO',-29.6,20.2,84,2),('scrO',-21.6,16.2,96,1),('scrO',-20.8,-3.6,90,0),('scrO',27.2,-2.4,92,1),('scrO',38.4,-4.2,20,0),('scrO',27.6,7.4,90,2),('scrO',21.4,34.,86,1),('scrO',-30.2,8.,90,0)],y=4.4)
    # carpets on the floors, things in the middle as cover
    for x,z,a,y,k in ((13.4,29.4,90,0,'carpA'),(3.,42.1,90,0,'carpB'),(-25.6,-6.,90,0,'carpA'),(24.4,-5.4,90,0,'carpB'),(22.1,14.,0,0,'carpA'),(22.1,22.,0,0,'carpB'),(23.,-33.,90,0,'carpA'),(35.6,-5.2,90,0,'carpB'),(-25.4,-3.2,90,4.4,'carpB'),(-25.4,20.4,0,4.4,'carpA'),(30.,-2.4,90,4.4,'carpA'),(22.1,12.,0,4.4,'carpB'),(33.4,11.4,90,4.4,'carpA'),(24.2,36.,0,4.4,'carpB'),(-11.6,27.3,90,4.4,'carpB'),(11.6,27.3,90,4.4,'carpA'),(0.,27.3,90,4.4,'carpA'),(-13.4,38.,0,4.4,'carpA'),(13.4,36.,0,4.4,'carpB')): P(k,x,z,a,y=y)
    pm(M,[('crate2',-13.4,29.2,4,1),('crate',-13.2,39.6,-6,0),('crate2',13.4,39.6,5,2),('crate2',24.4,36.4,4,1),('crate',24.4,34.9,-7,2),('table',-28.4,-37.,0,0),('crate2',-28.4,-20.,3,1),('crate',-28.3,-25.6,4,0),('sack',-28.2,-15.2,20,1),('table',-25.4,18.,90,1),('table',-25.4,23.,90,0),('counter',-25.4,8.4,90,0),('teat',23.,-33.,0),('cush',21.8,-33.4,0,1),('cush',24.1,-32.6,50,2),('hay',-28.6,35.4,3),('hay',-28.6,35.4,-4,0,.45),('hay',-28.6,36.5,8)],y=None)
    pm(M,[('table',-25.6,8.2,0,1),('crate2',-24.6,24.6,4,0),('table',33.4,8.4,0,1),('teat',22.1,18.,0),('crate2',24.2,41.,5,1),('crate',-13.6,33.6,4,0),('crate',13.6,40.6,-5,1)],y=4.4)
