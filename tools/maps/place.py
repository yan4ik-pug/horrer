"""puts props on the ground with their collision boxes"""
from fac import *
R_=math.radians
def groundy(M,x,z,top=99.,roof=False):
    r=rampy(M,x,z)
    if r is not None and r<=top: return r
    i=int(np.searchsorted(M.X,x)-1);k=int(np.searchsorted(M.Z,z)-1);c=M.sol[i,:,k];b=M.base
    if not roof:
        for j in range(M.ny-1):
            if c[j] and not c[j+1] and M.air_[i,j+1,k]>=0 and M.Y[j+1]<=top+1e-6: return float(M.Y[j+1])
    for j in range(M.ny):
        if M.Y[j+1]<=top+1e-6 and c[j] and (j+1>=M.ny or not c[j+1]): b=M.Y[j+1]
    return float(b)
# kind -> (builder, colliders, material 0 stone 1 wood 2 metal 3 sand); a collider: (x,z,half x,half z,y0,y1) or 'box' (from the mesh)
def _k(): 
    K={}
    def d(n,f,c='box',m=1): K[n]=(f,c,m)
    d('crate',lambda q,s:crate(1.25,None,s%3));d('crate2',lambda q,s:crate(1.6,None,s%3,t=WD*.92));d('crateS',lambda q,s:crate(.85,None,s%3,t=WD*1.02));d('crateL',lambda q,s:crate(1.5,1.1,s%3,t=WD*.86))
    d('army',lambda q,s:crateM(1.45,.64,.78,s%2,q or '5d6446'),m=1);d('armyS',lambda q,s:crateM(.95,.45,.55,s%2,q or '6a6446'),m=1)
    d('barrel',lambda q,s:barrel(q or '7a4a34',s%2),m=2);d('barrelO',lambda q,s:barrel(q or '8a5a3a',s%2,open_=1),m=2);d('wbarrel',lambda q,s:wbarrel(s%2))
    d('rock',lambda q,s:rock(.5,s%4),m=0);d('rockB',lambda q,s:rock(.95,s%3,n=2),m=0);d('rubble',lambda q,s:rubble(2.,s%3),[],0);d('amph',lambda q,s:amph(s%3,s%4,1.25),m=0);d('amphS',lambda q,s:amph(s%3,s%4,.8,lo=1),[],0)
    d('sack',lambda q,s:sack(s%3),m=3);d('sackO',lambda q,s:sack(s%3,q or 'c8641e'),m=3);d('pallet',lambda q,s:pallet(s%2),[(0,0,.6,.5,0,.115)]);d('fruit',lambda q,s:fruitbox(s%2,(('c8542a','e08a2e'),('6a8a34','9ab84a'),('8a2a20','c03a2a'))[s%3]),[])
    d('stall',lambda q,s:stall(2.8,1.7,('b5452f','2f6f7a','c08a2e','5a7a4a')[s%4],'efe3c6',s%4,s%4),[(0,.40,1.45,.50,0,.95),(-1.4,-.8,.05,.05,0,2.5),(1.4,-.8,.05,.05,0,2.5)])
    d('bench',lambda q,s:bench(1.6,s%2),[(0,0,.8,.18,0,.46)]);d('table',lambda q,s:table(1.4,.85,.76,s%2),[(0,0,.7,.42,0,.76)]);d('shelf',lambda q,s:shelf(1.6,2.,.42,s%2));d('tires',lambda q,s:tires(3+s%2,s%2),m=3);d('tire',lambda q,s:tire(s%2),[],3)
    d('ladder',lambda q,s:ladder(3.2,s%2),[]);d('planks',lambda q,s:planks(s%2));d('bricks',lambda q,s:bricks(s%2),m=0);d('gen',lambda q,s:generator(),[(0,0,.78,.44,0,.98)],2);d('gas',lambda q,s:gas(0,q or 'b8402e'),m=2);d('jerry',lambda q,s:jerry(0,q or '4a5a3a'),[],2);d('hay',lambda q,s:hay(),m=3)
    d('pickup',lambda q,s:car('pickup',q or 'c9c2b2',s%3),[(0,0,.86,2.35,.25,.98),(0,-.35,.72,.75,.98,1.62)],2);d('sedan',lambda q,s:car('sedan',q or '8a3a2a',s%3),[(0,0,.84,2.1,.22,.90),(0,.15,.68,1.05,.90,1.42)],2)
    d('fountain',lambda q,s:fountain(2.3),[(0,0,2.42,1.0,0,.62),(0,0,1.0,2.42,0,.62),(0,0,1.75,1.75,0,.62),(0,0,.40,.40,.62,1.5),(0,0,.75,.75,1.35,1.6)],0);d('well',lambda q,s:well(),[(0,0,.9,.9,0,.86)],0)
    d("palm",lambda q,s:palm(6.4+(s%3)*.8,s%3,13),[(0,0,.17,.17,0,5.)],1);d('palmS',lambda q,s:palm(4.6,s%2,13,.5,.15),[(0,0,.15,.15,0,4.)],1);d('bush',lambda q,s:bush(s%3,.9),[]);d('agave',lambda q,s:agave(s%2,.75),[]);d('tuft',lambda q,s:tuft(s%3,1.),[])
    d('cart',lambda q,s:cart(s%2),[(0,0,1.0,.62,.6,1.05),(0,-.72,.56,.06,0,1.12),(0,.72,.56,.06,0,1.12)]);d('bags',lambda q,s:old('sandbags'),m=3);d('mast',lambda q,s:old('mast'),[(0,0,.3,.3,0,.5),(0,0,.09,.09,0,5.6)],2)
    d('scaf',lambda q,s:scaffold(5.,4.2,1.3,s%2),[(x,z,.05,.05,0,4.) for x in (-2.5,-.0,2.5) for z in (-.65,.65)],2);d('carpfl',lambda q,s:carpfl('carp%d'%(1+s%2)),[]);d('tank',lambda q,s:tank(),[]);d('dish',lambda q,s:dish(),[]);d('antenna',lambda q,s:antenna(s%2),[]);d('laundry',lambda q,s:laundry(3.4,s%3),[])
    d('potL',lambda q,s:potL(s%3),m=0);d('planter',lambda q,s:planter(s%2),[(0,0,.95,.36,0,.62)],0);d('bed',lambda q,s:bed(s%2),[(0,0,.5,1.,0,.55)],1);d('counter',lambda q,s:counter(s%2),[(0,0,1.6,.38,0,1.08)],1);d('lampH',lambda q,s:hanglamp(),[],2);d('barrier',lambda q,s:barrier(),[(0,0,1.0,.28,0,.92)],0)
    d('leafD',lambda q,s:doorleaf(s%2,q),[(0,0,1.15,.06,0,2.7)],1);d('basket',lambda q,s:basket(s%3),[],1);d('chair',lambda q,s:chair(s%2),[(0,0,.22,.22,0,.46)],1)
    return K
def potL(seed=0):
    g=G();r=rnd(seed);t=ramp_([(0,'9a5a3a'),(1,'c08a5e')],r.random());g.lathe([(0,0),(.22,0),(.27,.03),(.36,.30),(.34,.46),(.40,.50),(.40,.56),(.33,.56),(.31,.48),(0,.47,hx('4a3a28'))],'plain',t,14);g.join(bush(seed,.62) if seed%2 else agave(seed,.62),mv(0,.48,0));return g
def planter(seed=0):
    g=G()
    g.box(-1.,1.,0,.5,-.4,.4,'ashlar',STO,.03,skip='b');g.box(-1.05,1.05,.5,.6,-.45,.45,'ashlar',STO*1.05,.02);g.quad((-.86,.602,.27),(.86,.602,.27),(.86,.602,-.27),(-.86,.602,-.27),'dirt',hx('8a7458'))
    for x in (-.55,.05,.6): g.join(bush(seed+int(x*10)%3,.62) if x<.5 else agave(seed,.6),mv(x,.6,0))
    return g
def bed(seed=0):
    g=G();r=rnd(seed)
    for x in (-.46,.46):
        for z in (-.95,.95): g.plank(x-.035,x+.035,0,.85 if z<0 else .5,z-.035,z+.035,r,WD*.7,'wood',0)
    g.plank(-.46,.46,.26,.36,-.96,-.92,r,WD*.75);g.plank(-.46,.46,.55,.78,-.96,-.93,r,WD*.75);g.plank(-.46,.46,.26,.36,.92,.96,r,WD*.75)
    for x in (-.47,.44): g.plank(x,x+.03,.24,.36,-.93,.93,r,WD*.75)
    x=np.linspace(-.47,.47,9);z=np.linspace(.93,-.93,9);P=np.array([[(a,.50+.03*math.cos(a*2.6)-.02*(abs(a)>.44)+.008*math.sin(a*17+b*5),b) for a in x] for b in z]);g.sheet(P,'cloth',hx(('6a4a5a','4a6a7a')[seed%2]),uv=np.array([[(a,b) for a in x] for b in z]))
    for s in (-1,1): g.quad(*[(s*.475,.34,.93),(s*.475,.34,-.93),(s*.475,.51,-.93),(s*.475,.51,.93)][::s],'cloth',hx(('6a4a5a','4a6a7a')[seed%2])*.9)
    g.quad((-.47,.34,.935),(.47,.34,.935),(.47,.51,.935),(-.47,.51,.935),'cloth',hx('d8cfba'));g.box(-.34,.34,.52,.64,-.88,-.56,'cloth',hx('e8e0d0'),.05);return g
def counter(seed=0):
    g=G();r=rnd(seed);n=11
    for i in range(n): x=-1.55+3.1*i/n;g.plank(x,x+3.1/n-.004,.08,1.0,.30,.34,r,WD*(.62+.12*r.random()),'wood',0,skip='k')
    for x in (-1.57,1.53): g.plank(x,x+.04,0,1.0,-.34,.34,r,WD*.6)
    for i in range(4): z=-.40+i*.2;g.plank(-1.64,1.64,1.0,1.05,z,z+.197,r,WD*(.80+.12*r.random()),'wood',0)
    g.plank(-1.6,1.6,0,.08,.27,.32,r,WD*.5);g.join(amph(2,seed,.42),mv(-1.2,1.05,.1));g.join(amph(1,seed+1,.5),mv(1.1,1.05,-.05))
    for i in range(4): g.lathe([(0,1.05),(.04,1.05),(.045,1.14),(.035,1.14),(.03,1.07)],'plain',hx(('c8b48a','4a7f8a','b5653a','8a9a5a')[i]),8,c=(-.5+i*.18,.12*(i%2)))
    return g
def hanglamp(seed=0):
    """brass lamp on a chain, origin at the hook"""
    g=G();b=hx('b98a3a');g.tube([(0,0,0),(0,-.55,0)],.008,'metal',IRON,3);L=G();L.lathe([(.16,-.72),(.15,-.70),(.06,-.62),(.05,-.57),(0,-.55)],'metal',b,8);L.lathe([(.09,-.98),(.17,-.86),(.145,-.72)],'plain',hx('ffca80'),8,k=-1.);L.lathe([(0,-1.10),(.05,-1.04),(.095,-.975)],'metal',b,8)
    for i in range(8): a=i*math.pi/4;L.tube([(.15*math.sin(a),-.72,.15*math.cos(a)),(.174*math.sin(a),-.86,.174*math.cos(a)),(.09*math.sin(a),-.99,.09*math.cos(a))],.006,'metal',b*.8,3)
    g.join(L);return g
def barrier(seed=0):
    """concrete road block"""
    g=G();P=[(-.28,0),(-.28,.12),(-.12,.34),(-.09,.90),(.09,.90),(.12,.34),(.28,.12),(.28,0)];c=hx('cfc8ba')
    for i in range(len(P)-1): (z0,y0),(z1,y1)=P[i],P[i+1];g.quad((-1.,y0,z0),(-1.,y1,z1),(1.,y1,z1),(1.,y0,z0),'conc',c,uv=[(0,i*.3),(0,i*.3+math.hypot(z1-z0,y1-y0)),(2,i*.3+math.hypot(z1-z0,y1-y0)),(2,i*.3)])
    for s in (-1,1): A=[(s*1.,y,z) for z,y in P];g.add(A,np.tile((float(s),0,0),(8,1)),[(z,y) for z,y in P],[(0,1,2),(0,2,5),(2,3,4),(2,4,5),(0,5,7),(5,6,7)],'conc',c*.95)
    return g
def doorleaf(seed=0,col=None):
    """heavy leaf of a yard gate, standing in its opening"""
    g=G();r=rnd(seed);c=hx(col or '6f8a80');w,h=2.3,2.7;n=9
    for i in range(n):
        x=-w/2+w*i/n
        if seed==1 and i in (5,6): g.plank(x,x+w/n-.004,1.25,h,-.03,.03,r,c*(.85+.25*r.random()),'pwood',0);continue
        g.plank(x,x+w/n-.004,0,h,-.03,.03,r,c*(.85+.25*r.random()),'pwood',0)
    for y in (.35,1.35,2.3):
        for z in (-.05,.05): g.box(-w/2,w/2,y-.08,y+.08,min(z,z*.6),max(z,z*.6),'metal',IRON*1.5)
        for i in range(8): x=-w/2+.14+i*(w-.28)/7;g.box(x-.018,x+.018,y-.018,y+.018,-.066,.066,'metal',IRON*2.,0,skip='')
    return g
def basket(seed=0):
    g=G();r=rnd(seed);t=hx('b8935a')*(.8+.3*r.random());g.lathe([(0,0),(.20,0),(.28,.16),(.30,.30),(.32,.32),(.28,.32),(.25,.2)],'cloth',t,12);c=('c8542a','6a8a34','d8a838')[seed%3];import trimesh;b=trimesh.creation.icosphere(subdivisions=0,radius=1.)
    for i in range(11): a=i*2.4;d=.055*math.sqrt(i);g.add(b.vertices*.07+[math.cos(a)*d*1.05,.29+.05*(1-d*4),math.sin(a)*d*1.05],b.vertices,b.vertices[:,:2],b.faces,'plain',hx(c)*(.8+.4*r.random()))
    return g
def chair(seed=0):
    g=G();r=rnd(seed)
    for x in (-.18,.18):
        for z in (-.18,.18): g.plank(x-.02,x+.02,0,.92 if z<0 else .44,z-.02,z+.02,r,WD*.7)
    for i in range(4): x=-.2+i*.1;g.plank(x,x+.097,.44,.465,-.2,.2,r,WD*.8)
    for y in (.60,.78): g.plank(-.18,.18,y,y+.08,-.195,-.17,r,WD*.75)
    for z in (-.18,.18): g.plank(-.18,.18,.2,.235,z-.012,z+.012,r,WD*.65)
    return g
KIND=_k()
def prop(M,k,x,z,ry=0.,y=None,s=1.,seed=0,col=None,cols=None,rx=0.,top=99.,t=None):
    f,c,m=KIND[k];y=groundy(M,x,z,top,k in('tank','dish','antenna')) if y is None else y;key=(k,col,seed%{'crate':3,'crate2':3,'crateS':3,'crateL':3,'stall':4,'fruit':6,'amph':12,'amphS':12}.get(k.rstrip('*'),12));A=mv(x,y,z,ry=R_(ry),s=s,rx=R_(rx));M.put(key,lambda:f(col,seed),A,t=t)
    c=c if cols is None else cols;i0=len(M.col)
    if c=='box':
        V=M.lib[key].V;V=V[V[:,1]<1.9];lo,hi=np.percentile(V,.5,0),np.percentile(V,99.5,0);c=[((lo[0]+hi[0])/2,(lo[2]+hi[2])/2,(hi[0]-lo[0])/2,(hi[2]-lo[2])/2,0.,float(M.lib[key].V[:,1].max()))]
    ca,sa=math.cos(R_(ry)),math.sin(R_(ry))
    for a,b,p,q,y0,y1 in c: M.col.append(dict(x=x+(a*ca+b*sa)*s,z=z+(-a*sa+b*ca)*s,hx=p*s,hz=q*s,a=R_(ry),y0=y+y0*s,y1=y+y1*s,m=m,f=3))
    if getattr(M,'dor',None):
        import dor;d=dor.shift(M,M.col[i0:],(x,z,y))
        if d:
            q=M.inst[-1];q['M']=np.array(q['M'],float);q['M'][0,3]+=d[0];q['M'][2,3]+=d[1]
            for b in M.col[i0:]: b['x']+=d[0];b['z']+=d[1]
    return y
def world(M,key,fn): M.put(key,fn,mv())
LK={};GRP={} # more kinds of lamps: (model, off the wall, height, colour); more groups of furniture
def lamp(M,x,y,z,side=None,kind='bulb',c=None,p=2.2,ry=0):
    """lamp on a wall (side = where the wall looks) or on a chain, with its light"""
    a={'s':0,'e':90,'n':180,'w':270}.get(side,0);d={'s':(0,1),'e':(1,0),'n':(0,-1),'w':(-1,0)}.get(side,(0,0));q=LK.get(kind);M.put(('L'+kind,),q[0] if q else dict(bulb=bulb,lantern=lantern,hang=hanglamp)[kind],mv(x,y,z,ry=R_(a if side else ry)))
    o,dy=q[1:3] if q else (dict(bulb=.22,lantern=.42,hang=0)[kind],-.85 if kind=='hang' else -.05);M.lamps.append(((x+d[0]*o,y+dy,z+d[1]*o),q[3] if q and c is None else (1.,.72,.42) if c is None else c,p))
Map.prop=prop;Map.world=world;Map.lamp=lamp
_i0=Map.__init__
def _in(s,*a,**k): _i0(s,*a,**k);s.lamps=[]
Map.__init__=_in
def hills(R0=150.,R1=236.,H=34.,seed=3,n=96,col=('d9b98a','b98f64'),gap=None):
    """mountains all round"""
    g=G();r=rnd(seed);a=np.linspace(0,2*np.pi,n+1);k=7;q=np.linspace(0,1,k);ph=r.random(12)*6.28;P=np.zeros((k,n+1,3));h=sum((1/(1+i*.7))*np.sin(a*(2+i*2)+ph[i]) for i in range(6));h=(h-h.min())/(h.max()-h.min());h=.30+.70*h
    for j,t in enumerate(q):
        for i in range(n+1):
            i_=i%n;R=R0+(R1-R0)*t;e=H*h[i_]*(math.sin(t*math.pi/2)**1.3)*(1+.16*math.sin(i_*1.9+j*2.1)*(t>.1))*(1+.10*math.sin(i_*4.1+j*1.3));P[j,i]=(math.sin(a[i])*R*(1+.02*math.sin(i_*2.7+j)),e-6,math.cos(a[i])*R*(1+.02*math.sin(i_*2.7+j)))
    c0,c1=hx(col[0]),hx(col[1])
    for j in range(k-1):
        for i in range(n): A,B,C,D=P[j,i],P[j,i+1],P[j+1,i+1],P[j+1,i];t=c0*(1-j/(k-1))+c1*(j/(k-1));g.quad(B,A,D,C,'sand',t*(.94+.12*r.random()),uv=[(p[0]*.1,p[1]*.2+p[2]*.1) for p in (B,A,D,C)])
    return g

def near_xz(M,x,z):
    """metres to the nearest open place of the game"""
    B=np.array([q['b'] for q in M.ops if q['a']]);return float(np.hypot(np.maximum(np.maximum(B[:,0]-x,x-B[:,2]),0),np.maximum(np.maximum(B[:,1]-z,z-B[:,3]),0)).min())
Map.near_xz=near_xz
# ---- rooms: furniture along the walls, light under the ceiling; nothing in front of doors
# kind -> half width, half depth, how far the model reaches back; several: things of one group with their offsets
FURN_D=[('shelf',.82,.24),('shelf',.82,.24),('crate2',.84,.84),('crate+',.66,.66),('crateL',.78,.78),('barrel2',.62,.36),('sacks',.62,.36),('amph2',.66,.38),('table+',.75,.50),('bench',.82,.22),('basket2',.62,.34),('wbarrel2',.64,.36),('potL',.40,.40),('hay2',.52,.36),('planksW',1.3,.45)]
def group(M,k,x,z,a,y,r,cols=None):
    if k in GRP: return GRP[k](M,x,z,a,y,r)
    c,s=math.cos(R_(a)),math.sin(R_(a));A=lambda dx,dz:(x+dx*c+dz*s,z-dx*s+dz*c);P=M.prop;j=lambda v=6:float(r.uniform(-v,v));n=int(r.integers(6))
    if k=='crate+': P('crate',x,z,a+j(5),y=y,seed=n);r.random()<.6 and P('crateS',x,z,a+j(25),y=y+1.25,seed=n+1)
    elif k=='barrel2': [P('barrel',*A(d,j(.02)),j(180),y=y,col=(None,'4a6a72','b89a3a')[(n+i)%3]) for i,d in enumerate((-.32,.32))]
    elif k=='wbarrel2': [P('wbarrel',*A(d,j(.02)),j(180),y=y,seed=i) for i,d in enumerate((-.33,.33))]
    elif k=='sacks': P('sack',*A(-.33,0),j(40),y=y,seed=n);P('sack',*A(.33,.02),j(40),y=y,seed=n+1)
    elif k=='amph2': P('amph',*A(-.34,0),j(180),y=y,seed=n);P('amph',*A(.34,.02),j(180),y=y,seed=n+5)
    elif k=='basket2': P('basket',*A(-.33,0),j(180),y=y,seed=n);P('basket',*A(.33,0),j(180),y=y,seed=n+1)
    elif k=='table+': P('table',x,z,a,y=y,seed=n);P('amphS',*A(-.35,-.05),j(90),y=y+.76,seed=n);P('chair',*A(.2,.62),a+180+j(20),y=y,seed=n)
    elif k=='hay2': P('hay',x,z,a+j(4),y=y);P('hay',x,z,a+j(8),y=y+.45)
    elif k=='planksW': P('planks',x,z,a,y=y,seed=n)
    else: P(k,x,z,a,y=y,seed=n)
def _hit(M,x,z,hw,hd,a,y):
    c,s=math.cos(a),math.sin(a);G_=np.array([(u*hw,v*hd) for u in np.linspace(-1,1,7) for v in np.linspace(-1,1,5)]);W_=np.stack([x+G_[:,0]*c+G_[:,1]*s,z-G_[:,0]*s+G_[:,1]*c],1)
    for q in M.col:
        if q['y0']>y+1.7 or q['y1']<y+.05: continue
        d=W_-[q['x'],q['z']];cc,ss=math.cos(q['a']),math.sin(q['a']);u=d[:,0]*cc-d[:,1]*ss;v=d[:,0]*ss+d[:,1]*cc
        if ((np.abs(u)<q['hx']+.06)&(np.abs(v)<q['hz']+.06)).any(): return True
    return False
LOWR={'rack':'rackS'} # things for low rooms
def furnish(M,L=None,seed=7,dens=.75,skip=(),lampd=6.5,lp=2.6,lamp='hang',gap=(.15,1.3),wall=None):
    r=np.random.default_rng(seed);L=L or FURN_D;D_=[q for q in M.ops if q['a'] and q['tag']=='door'];n=0
    for i,q in enumerate(M.ops):
        x0,z0,x1,z1=q['b']
        if not q['a'] or q['y1']>=SKY-1 or q['tag']=='door' or (x1-x0)*(z1-z0)<9 or i in skip or q['k'].get('bare') or q['k'].get('fill',1)==0 and q['y1']-q['y0']<1.5: continue
        y=q['y0'];on=lambda x,z:solid_at(M,(x,y-.04,z)) and not solid_at(M,(x,y+.3,z))
        for nx,nz,ln,ax in ((0,1,x1-x0,0),(0,-1,x1-x0,0),(1,0,z1-z0,1),(-1,0,z1-z0,1)):
            a=math.atan2(nx,nz);t=.12+r.random()*.6
            while t<ln-.5:
                k,hw,hd=L[r.integers(len(L))];t0=t;k=LOWR.get(k,k) if q['y1']-y<4.9 else k
                if r.random()>dens: t+=r.uniform(.6,1.8);continue
                if t+2*hw>ln-.08: t+=.4;continue
                m=t+hw;e=hd+.03
                if ax==0: x,z=x0+m,(z0+e if nz>0 else z1-e)
                else: z,x=z0+m,(x0+e if nx>0 else x1-e)
                c,s=math.cos(a),math.sin(a);ok=True
                for u in (-1,-.5,0,.5,1):
                    px,pz=x+u*hw*c,z-u*hw*s
                    if not on(px,pz) or not on(px+nx*hd*.9,pz+nz*hd*.9) or not on(px+nx*(hd+.75),pz+nz*(hd+.75)): ok=False;break
                    if not all(solid_at(M,(px-nx*(hd+.12),y+h,pz-nz*(hd+.12))) for h in (.3,1.2,1.9)): ok=False;break
                if ok:
                    for d in D_:
                        b=d['b'];far=max(b[0]-x,x-b[2],0),max(b[1]-z,z-b[3],0);w=1.05+max(hw,hd)
                        if math.hypot(*far)<w and abs(d['y0']-y)<2.2 and not d['k'].get('win'): ok=False;break
                if ok:
                    for d in M.ramps:
                        b=d['b'];far=max(b[0]-x,x-b[2],0),max(b[1]-z,z-b[3],0)
                        if math.hypot(*far)<1.0+max(hw,hd) and min(d['y0'],d['y1'])-.5<y<max(d['y0'],d['y1'])+.5: ok=False;break
                if ok and _hit(M,x,z,hw,hd,a,y): ok=False
                if ok and k.startswith('desk') and _hit(M,x+nx*(hd+.55),z+nz*(hd+.55),.42,.36,a,y): ok=False
                if not ok: t+=.3;continue
                group(M,k,x,z,math.degrees(a),y,r);n+=1;t+=2*hw+r.uniform(*gap)
        # light
        H=q['y1'];nx_,nz_=max(1,round((x1-x0)/lampd)),max(1,round((z1-z0)/lampd))
        for u in range(nx_):
            for v in range(nz_):
                x,z=x0+(x1-x0)*(u+.5)/nx_,z0+(z1-z0)*(v+.5)/nz_
                if any(math.hypot(l[0][0]-x,l[0][2]-z)<4.2 and y<l[0][1]<H+.1 for l in M.lamps) or not solid_at(M,(x,H+.05,z)) or solid_at(M,(x,H-.3,z)): continue
                M.lamp(x,H,z,kind=lamp,p=lp)
    return n
Map.furnish=furnish
