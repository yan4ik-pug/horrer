"""harbour and factory: containers, cranes, wagons, trucks, yard things. x right, y up, z to the front"""
from kit3 import *
CC=dict(red='8e3028',blue='2b4b7a',green='2f6650',orange='c0662a',grey='8b9096',white='d4d4cc',yellow='c79e36',teal='2b757c',wine='5c2a30',brown='6e4a34')
STL=hx('6b7074');DRK=hx('2b2d30');YEL=hx('d8a62a');CON=hx('c9c6bd');GAL=hx('a9afb2')
def dec(g,k,x,y,w,h,z,t=W,ax='z',sg=1,n=.006,rot=0,**kw):
    """picture on a flat side: ax z: x right; ax x: along z; ax y: lies on the ground (x right, up = -z)"""
    uv=atl(k,rot=rot,**kw);a,b,c,d=x-w/2,x+w/2,y,y+h
    if ax=='z': P=[(a*sg,c,z+n*sg),(b*sg,c,z+n*sg),(b*sg,d,z+n*sg),(a*sg,d,z+n*sg)];N_=(0,0,sg)
    elif ax=='x': P=[(z+n*sg,c,-a*sg),(z+n*sg,c,-b*sg),(z+n*sg,d,-b*sg),(z+n*sg,d,-a*sg)];N_=(sg,0,0)
    else: P=[(a,z+n,-c),(b,z+n,-c),(b,z+n,-d),(a,z+n,-d)];N_=(0,1,0)
    g.add(np.array(P,float),np.tile(np.array(N_,float),(4,1)),uv,[(0,1,2),(0,2,3)],'atl',t,k=2.)
def ribs(g,L,y0,y1,z,sg,t,pitch=.30,d=.036,seg=2,l='metal',x0=None):
    """pressed wall along x, looks to sg*z; geometry of the ribs"""
    n=max(1,round(L/pitch));p=L/n;x0=-L/2 if x0 is None else x0;pr=[(0,0),(.30,0),(.45,-1),(.80,-1),(.95,0),(1.,0)];X=[];D=[];Nn=[]
    ys=np.linspace(y0,y1,seg+1)
    for i in range(n):
        for (a,da),(b,db) in zip(pr[:-1],pr[1:]):
            xa,xb=x0+(i+a)*p,x0+(i+b)*p;za,zb=z+sg*d*da,z+sg*d*db;nn=np.array([-(zb-za)*sg*sg,0,(xb-xa)*sg]);nn=nn/np.linalg.norm(nn);nn=nn if nn[2]*sg>0 else -nn;sh=.90 if da<0 and db<0 else 1.
            for j in range(seg): P=[(xa,ys[j],za),(xb,ys[j],zb),(xb,ys[j+1],zb),(xa,ys[j+1],za)];P=P if sg>0 else P[::-1];g.quad(*P,l,t*sh,uv=[(q[0]*sg,q[1]) for q in P],n=nn)
def container(L=6.06,col='red',seed=0,brand=None,lod=0,open_=0,H=2.59,Wd=2.44,back=1,code=1,shell=1):
    """along x, doors at +x; open_: angle of the doors in degrees (0 closed); back=0: open from both ends"""
    g=G();r=rnd(seed);t=hx(CC.get(col,col))*(1+.10*(r.random()-.5)) if isinstance(col,str) else np.asarray(col,float);code=code and isinstance(col,str);h=Wd/2;l=L/2;fr=t*.86;GL=dict(k=.10);ins=.045
    # frame
    for x in (-l+.06,l-.06):
        for z in (-h+.06,h-.06): g.box(x-.06,x+.06,.0,H,z-.06,z+.06,'metal',fr,.012 if not lod else 0,skip='tb')
    for z in (-h+.03,h-.03): g.box(-l,l,H-.075,H,z-.03,z+.03,'metal',fr);g.box(-l,l,.02,.17,z-.03,z+.03,'metal',fr*.9)
    for x in (-l+.03,l-.03): g.box(x-.03,x+.03,H-.10,H,-h,h,'metal',fr);g.box(x-.03,x+.03,.02,.17,-h,h,'metal',fr*.9)
    for x in (-l+.09,l-.09):
        for z in (-h+.08,h-.08):
            for y in (0.,H-.118):
                g.box(x-.092,x+.092,y,y+.124,z-.084,z+.084,'metal',STL*1.05,.012 if not lod else 0);s=1 if z>0 else -1;e=1 if x>0 else -1
                if not lod: g.box(x-.034,x+.034,y+.034,y+.09,z+s*.06,z+s*.0855,'plain',DRK*.5,skip='tblr'+('k' if s>0 else 'f'));g.box(x+e*.06,x+e*.0935,y+.034,y+.09,z-.034,z+.034,'plain',DRK*.5,skip='tbkf'+('l' if e>0 else 'r'))
    # walls
    for s in (-1,1):
        if not shell: break
        if lod:
            for i in range(3): a,b=-l+.12+(L-.24)*i/3,-l+.12+(L-.24)*(i+1)/3;P=[(a,.17,s*(h-ins)),(b,.17,s*(h-ins)),(b,H-.075,s*(h-ins)),(a,H-.075,s*(h-ins))][::s];g.quad(*P,'cont',t,uv=[(q[0]*s,q[1]) for q in P])
        else: ribs(g,L-.24,.17,H-.075,s*(h-.02),s,t)
        if open_ or not back: P=[(-l+.1,.17,s*(h-.075)),(l-.1,.17,s*(h-.075)),(l-.1,H-.05,s*(h-.075)),(-l+.1,H-.05,s*(h-.075))][::-s];g.quad(*P,'cont',t*.80,uv=[(q[0],q[1]) for q in P])
    # roof: light waves across
    P=[(-l,H-.02,h-.05),(l,H-.02,h-.05),(l,H-.02,-h+.05),(-l,H-.02,-h+.05)];shell and g.quad(*P,'cont',t*.95,uv=[(q[0],q[2]) for q in P])
    if shell and (open_ or not back):
        g.quad(*[(-l,H-.05,-h+.05),(l,H-.05,-h+.05),(l,H-.05,h-.05),(-l,H-.05,h-.05)],'cont',t*.7,uv=[(q[0],q[1]) for q in ((-l,-h),(l,-h),(l,h),(-l,h))]);g.quad(*[(-l,.16,h-.07),(l,.16,h-.07),(l,.16,-h+.07),(-l,.16,-h+.07)],'wood',WD*.62,uv=[(-l,h),(l,h),(l,-h),(-l,-h)])
    shell and g.quad(*[(-l,.02,-h),(l,.02,-h),(l,.02,h),(-l,.02,h)],'metal',DRK)
    if back and shell:
        M_=mv(-l+.02,0,0,ry=-math.pi/2);b=G()
        if lod: b.quad((-h+.12,.17,0),(h-.12,.17,0),(h-.12,H-.1,0),(-h+.12,H-.1,0),'cont',t)
        else: ribs(b,Wd-.24,.17,H-.10,0,1,t)
        if open_: b.quad((h-.12,.17,-.05),(-h+.12,.17,-.05),(-h+.12,H-.1,-.05),(h-.12,H-.1,-.05),'cont',t*.75)
        g.join(b,M_)
    # doors
    def leaf_(s):
        d=G();w=h-.10;dt=t*.97;d.box(0,w,.18,H-.11,-.028,.0,'metal',dt,.008 if not lod else 0,**GL)
        for y in (.18,.76,1.36,1.96): d.box(.05,w-.05,y+.06,y+.50,.0,.014,'metal',dt*.92,.012 if not lod else 0,skip='k')
        for x in (.30,w-.28):
            if lod: d.box(x-.018,x+.018,.10,H-.05,.03,.062,'metal',GAL,skip='tbk')
            else: d.tube([(x,.09,.050),(x,H-.045,.050)],.019,'metal',GAL,6)
            for y in (.14,.62,1.16,1.9,H-.12): d.box(x-.045,x+.045,y-.035,y+.035,.0,.072,'metal',GAL*.85,skip='k')
            if not lod: yy=1.02 if x<.5 else 1.14;d.box(min(x,x+.36*(1 if x<.5 else -1)),max(x,x+.36*(1 if x<.5 else -1)),yy-.014,yy+.014,.066,.082,'metal',GAL*.95);d.box(x+.12-.03,x+.12+.03,yy-.05,yy+.05,.0,.075,'metal',GAL*.7,skip='k') if x<.5 else None
        if not lod:
            for y in (.34,.92,1.62,2.24): d.box(-.03,.10,y-.05,y+.05,-.01,.022,'metal',fr*.8)
            d.box(w-.012,w+.012,.18,H-.11,-.03,.010,'plain',DRK*.7)
        return d
    if back is not None and open_ is not None:
        for s in (-1,1):
            d=leaf_(s);an=math.radians(open_ if open_ else 0)
            A=mv(l+.005,0,-s*(h-.10),ry=math.pi/2) # local x runs to -z
            if s<0: B=np.concatenate([np.diag([1.,1,1]),np.zeros((3,1))],1)
            # leaf hinged at the post, swings out
            R=mv(0,0,0,ry=(-an));Mx=np.vstack([A,[0,0,0,1]])@(np.vstack([np.concatenate([np.diag([1. if s<0 else -1.,1,1]),np.zeros((3,1))],1),[0,0,0,1]]))@np.vstack([R,[0,0,0,1]])
            # s<0: hinge at +z, leaf goes to -z
            A2=mv(l+.005,0,(h-.10) if s<0 else -(h-.10),ry=math.pi/2);Mx=np.vstack([A2,[0,0,0,1]])@np.vstack([np.concatenate([np.diag([1. if s<0 else -1.,1,1]),np.zeros((3,1))],1),[0,0,0,1]])@np.vstack([R,[0,0,0,1]]);g.join(d,Mx[:3])
    if brand:
        ty=.9 if L>7 else .78;lt=W*(.92 if col not in('white','yellow') else .22)
        for s in (-1,1): dec(g,brand,0,H*.38,min(L*.62,ty*4),ty,h-.02 if s>0 else -(h-.02),lt,'z',s)
    if code:
        lt=W*(.9 if col not in('white','yellow') else .2)
        if not lod:
            for s in (-1,1): dec(g,'code',l-.75 if s>0 else -(l-.75)*-1 if 0 else l-.75,H-.55,.9,.40,h-.02 if s>0 else -(h-.02),lt,'z',s,h=.5,y0=0) if 0 else None
    return g
def conc_block(seed=0,w=1.6,h=.8,d=.8):
    g=G();g.box(-w/2,w/2,0,h,-d/2,d/2,'conc',CON*(1+.08*(rnd(seed).random()-.5)),.045)
    for x in (-w*.28,w*.28): a=np.linspace(0,math.pi,6);g.tube([(x+.09*math.cos(q),h-.01+.10*math.sin(q),0) for q in a],.012,'metal',hx('7a5236'),4)
    return g
def bollard(seed=0):
    g=G();c=hx(('26282b','c8a02c')[seed%2]);g.lathe([(0,0),(.36,0),(.36,.05),(.22,.09),(.18,.18),(.17,.42),(.27,.50),(.30,.58),(.27,.66),(.14,.70),(0,.705)],'metal',c,14,k=.15)
    for i in range(6): a=i*math.pi/3+.3;g.box(.29*math.cos(a)-.025,.29*math.cos(a)+.025,.05,.08,.29*math.sin(a)-.025,.29*math.sin(a)+.025,'metal',STL,skip='b')
    return g
def post(seed=0,h=1.0):
    """yellow post that guards corners"""
    g=G();g.lathe([(.085,0),(.085,h-.05),(.06,h-.01),(0,h)],'metal',YEL,10,k=.12)
    for y in (.38,.70): g.lathe([(.0875,y),(.0875,y+.13)],'metal',DRK,10)
    return g
def cone(seed=0):
    g=G();o=hx('d2561f');g.box(-.19,.19,0,.035,-.19,.19,'plain',hx('1f2022'),.008);g.lathe([(.135,.035),(.105,.20)],'plain',o,10);g.lathe([(.105,.20),(.075,.36)],'plain',hx('e6e4dc'),10);g.lathe([(.075,.36),(.03,.60),(0,.61)],'plain',o,10);return g
def drumS(c,r=.255,h=.86):
    g=G();g.lathe([(0,0),(r,0),(r,h*.32),(r*1.05,h*.34),(r,h*.36),(r,h*.64),(r*1.05,h*.66),(r,h*.68),(r,h-.02),(r*1.03,h-.01),(r*1.03,h),(r*.95,h),(r*.95,h-.02),(0,h-.02)],'metal',hx(c),10,k=.12);return g
def pallet_wrap(seed=0,h=1.25):
    """goods in film on a pallet"""
    g=G();r=rnd(seed);g.join(pallet(seed%2));k=seed%4
    if k==0: # boxes
        n=int(h/.36)
        for j in range(n):
            for a in range(3):
                for b in range(2):
                    if j==n-1 and r.random()<.35: continue
                    x0,z0=-.57+a*.38,-.47+b*.47;g.box(x0+.004,x0+.376,.115+j*.36,.115+j*.36+.355,z0+.004,z0+.466,'plain',hx('b28a5c')*(.85+.25*r.random()),.006,skip='b');
                    if b==1: g.quad((x0+.16,.12+j*.36,z0+.4675),(x0+.22,.12+j*.36,z0+.4675),(x0+.22,.47+j*.36,z0+.4675),(x0+.16,.47+j*.36,z0+.4675),'plain',hx('cdb48c'))
    elif k==1: # sacks
        for j in range(int(h/.205)):
            for a in range(2):
                for b in range(3):
                    e=j%2;w,d=(.56,.32) if e==0 else (.38,.48);n1,n2=(2,3) if e==0 else (3,2)
                    if a>=n1 or b>=n2: continue
                    x,z=-.57+w/2+a*(1.14/n1),-.47+d/2+b*(.95/n2);y=.115+j*.20;q=r.uniform(-.012,.012,2);g.box(x-w/2+q[0],x+w/2+q[0],y,y+.195,z-d/2+q[1],z+d/2+q[1],'cloth',hx('d6cfbe')*(.86+.2*r.random()),.05)
            if j%2: 
                for b in range(2): w,d=.38,.46;z=-.24+b*.475;x=.38;g.box(x-w/2,x+w/2,.115+j*.20,.31+j*.20,z-d/2,z+d/2,'cloth',hx('d6cfbe')*(.86+.2*r.random()),.05)
    elif k==2: # film round everything
        g.box(-.58,.58,.115,h+.1,-.48,.48,'plain',hx('b9c3c6'),.05,k=.5);
        for y in np.arange(.25,h,.21): g.box(-.587,.587,y,y+.05,-.487,.487,'plain',hx('d2dadc'),.04,skip='tb',k=.6)
        for x in (-.2,.25): g.box(x-.03,x+.03,.1,h+.108,-.49,.49,'plain',hx('2f3438'),skip='b')
    else: # drums
        for x in (-.29,.29):
            for z in (-.24,.24): g.join(drumS(('3a6a8a','8a3a2a','3a6a8a','c79a2c')[int(r.integers(4))]),mv(x,.115,z))
        g.box(-.56,.56,.55,.59,-.5,.5,'plain',DRK,skip='tb')
    return g
def drum(seed=0,R=.62,w=.75):
    """wooden drum with cable, lies on its rim along x"""
    g=G();r=rnd(seed);L=G()
    for y0,y1,rr,c,l in ((0,.06,R,WD*.78,'wood'),(w-.06,w,R,WD*.78,'wood')): L.lathe([(0,y0),(rr,y0),(rr,y1),(0,y1)],l,c,18)
    c=hx(('1d1f22','8a2f22','2a4a6a')[seed%3]);n=9;pr=[(R*.72 if i%2 else R*.76,.06+(w-.12)*i/(n*2)) for i in range(n*2+1)];L.lathe(pr,'plain',c,18,k=.2);L.lathe([(0,w+.002),(.07,w+.002),(.07,w+.015),(0,w+.015)],'metal',STL,8)
    for i in range(6): a=i*math.pi/3;L.box(R*.86*math.cos(a)-.02,R*.86*math.cos(a)+.02,w,w+.012,R*.86*math.sin(a)-.02,R*.86*math.sin(a)+.02,'metal',STL)
    g.join(L,np.concatenate([np.array([[0,1,0],[1,0,0],[0,0,-1.]]).T.astype(float)@np.eye(3),[[-w/2],[R],[0]]],1) if 0 else mv(w/2,R,0,rz=math.pi/2));return g
def coil(seed=0,R=.42):
    """rope in a ring"""
    g=G();r=rnd(seed);c=hx(('b59a6a','3f6f8a','c9c2b0')[seed%3])
    for j in range(4):
        rr=R-.02*j+r.uniform(-.02,.02);a=np.linspace(0,2*np.pi,15);g.tube([(rr*math.cos(q),.05+j*.075,rr*math.sin(q)) for q in a],.042,'cloth',c*(.85+.25*r.random()),5)
        if j<3: g.tube([((rr-.10)*math.cos(q),.05+j*.075,(rr-.10)*math.sin(q)) for q in a],.042,'cloth',c*(.75+.25*r.random()),5)
    g.tube([(R,.30,0),(R+.2,.12,.1),(R+.45,.045,.32),(R+.8,.042,.30)],.040,'cloth',c,5);return g
def pipes(seed=0,n=4,L=3.6,R=.17):
    g=G();r=rnd(seed);c=hx(('8a5a3e','7f8a90')[seed%2]);k=0
    for j in range(n):
        for i in range(n-j):
            z=(i-(n-j-1)/2)*R*2.02;y=R+j*R*1.76+.08;q=G();x0=r.uniform(-.12,.12);t=c*(.85+.3*r.random());q.lathe([(R*.86,0),(R,0),(R,L),(R*.86,L)],'metal',t,10);q.lathe([(R*.86,L),(R*.86,0)],'plain',DRK*.5,10);g.join(q,mv(L/2+x0,y,z,rz=math.pi/2))
    for x in (-L*.32,L*.32): g.box(x-.06,x+.06,0,.08,-n*R-.15,n*R+.15,'wood',WD*.6);[g.box(x-.05,x+.05,.08,.42,s*(n*R+.04)-.04,s*(n*R+.04)+.04,'wood',WD*.6) for s in (-1,1)]
    return g
def lampmast(h=12.,seed=0,n=4):
    """high mast with floodlights"""
    g=G();c=GAL*.9;g.box(-.32,.32,0,.28,-.32,.32,'conc',CON,.03);g.lathe([(.15,.28),(.15,.34),(.13,.36),(.075,h)],'metal',c,10);g.box(-.9,.9,h-.02,h+.08,-.06,.06,'metal',c);g.box(-.06,.06,h-.12,h-.04,-.7,.7,'metal',c)
    for i in range(n): x=-.75+i*1.5/(n-1);g.box(x-.16,x+.16,h+.02,h+.26,.06,.17,'metal',DRK*1.3,.015,skip='f');g.quad((x-.145,h+.035,.172),(x+.145,h+.035,.172),(x+.145,h+.245,.172),(x-.145,h+.245,.172),'plain',hx('dfe6e6'),k=.8)
    g.box(-.12,.12,1.2,1.65,.12,.22,'metal',c*.9);return g
def lampwall(seed=0):
    """goose-neck lamp over a gate; origin on the wall"""
    g=G();c=hx('2f4a46') if seed%2 else hx('3a3d40');g.box(-.05,.05,-.09,.09,0,.03,'metal',c);a=np.linspace(0,1,7);g.tube([(0,.04+.26*math.sin(q*math.pi*.9),.03+.62*q) for q in a],.016,'metal',c,6);L=G();L.lathe([(.215,-.08),(.20,-.05),(.07,.05),(.05,.10),(0,.10)],'metal',c,12);L.lathe([(0,.045),(.05,.035),(.207,-.078)],'plain',hx('e9e4d2'),12);L.lathe([(.055,-.02),(.055,-.07),(0,-.10)],'plain',hx('ffd9a0'),8,k=-1.);g.join(L,mv(0,.03,.65));return g
def lamphall(seed=0,dn=.7):
    """bell lamp of a hall on a rod; origin at the ceiling"""
    g=G();g.tube([(0,0,0),(0,-dn,0)],.012,'metal',DRK*1.4,4);L=G();L.lathe([(.27,-dn-.34),(.25,-dn-.30),(.08,-dn-.14),(.06,-dn),(0,-dn+.02)],'metal',hx('4a5a56'),12);L.lathe([(0,-dn-.135),(.07,-dn-.155),(.262,-dn-.338)],'plain',hx('eae6d8'),12);L.lathe([(.07,-dn-.18),(.08,-dn-.28),(0,-dn-.33)],'plain',hx('fff0cf'),8,k=-1.);g.join(L);return g
def tubelamp(seed=0,L=1.3):
    """white tubes under a ceiling; origin at the ceiling"""
    g=G();g.box(-L/2,L/2,-.07,0,-.09,.09,'metal',hx('d2d5d2'),skip='t')
    for z in (-.045,.045): g.box(-L/2+.05,L/2-.05,-.105,-.07,z-.017,z+.017,'plain',hx('f4f8ff'),0,skip='t',k=-1.)
    return g
def fence(w=3.,h=2.3,seed=0,barb=1):
    """net on posts, along x"""
    g=G();c=GAL*.95
    for x in (-w/2,w/2): g.tube([(x,0,0),(x,h,0)],.03,'metal',c,6);barb and g.tube([(x,h,0),(x,h+.32,.22)],.02,'metal',c,4)
    for y in (.08,h-.03): g.tube([(-w/2,y,0),(w/2,y,0)],.018,'metal',c,4)
    nx,ny=max(1,round(w/1.1)),2
    for i in range(nx):
        for j in range(ny): a,b=-w/2+w*i/nx,-w/2+w*(i+1)/nx;y0,y1=.08+(h-.11)*j/ny,.08+(h-.11)*(j+1)/ny;g.add(np.array([(a,y0,0),(b,y0,0),(b,y1,0),(a,y1,0)],float),np.tile((0,0,1.),(4,1)),atl('mesh'),[(0,1,2),(0,2,3)],'atl',W,k=2.)
    if barb:
        for q in (.3,.65,1.): g.tube([(-w/2,h+.32*q,.22*q),(w/2,h+.32*q,.22*q)],.006,'metal',c*.8,3)
    return g
def railing(L=3.,h=1.05,seed=0,c=None,posts=1.5,kick=1):
    """guard rail along x"""
    g=G();c=YEL if c is None else hx(c);n=max(1,round(L/posts))
    for i in range(n+1): x=-L/2+L*i/n;g.tube([(x,0,0),(x,h,0)],.021,'metal',c,6)
    for y in (h,h*.55): g.tube([(-L/2,y,0),(L/2,y,0)],.021 if y==h else .015,'metal',c,6)
    if kick: g.box(-L/2,L/2,.0,.10,-.006,.006,'metal',c*.9)
    return g

# ---------------------------------------------------------------- vehicles
def twheel(R=.50,w=.28,seed=0,dual=0,rim='c2c4c2'):
    g=wheel(R,w,rim,seed)
    if dual: g.join(wheel(R,w,'8a8c8a' if rim=='c2c4c2' else rim,seed),mv(-w-.04,0,0))
    return g
def tractor(c='b03a2a',seed=0):
    """lorry head, front at -z, wheels on the ground, 5.6 m"""
    g=G();c=hx(c);D=DRK;gl=hx('1c262c');w=1.2
    g.box(-.42,.42,.62,.92,-2.3,2.9,'metal',D*1.1,skip='f')
    # cab: side outline
    P=[(-2.62,.55),(-2.70,.75),(-2.70,1.55),(-2.60,1.72),(-2.38,2.72),(-2.18,2.92),(-.60,2.98),(-.52,2.90),(-.52,.70)]
    for i in range(len(P)-1):
        (z0,y0),(z1,y1)=P[i],P[i+1];k=i==3;g.quad((w,y0,z0),(-w,y0,z0),(-w,y1,z1),(w,y1,z1),'plain' if k else 'metal',gl if k else c*(1. if i<6 else .9),k=.95 if k else .3)
        if k: g.quad((.92*w,y0+.05,z0-.012+.02),(.92*w-.03,y0+.05,z0-.012+.02),(.92*w-.03,y1-.05,z1-.012),(.92*w,y1-.05,z1-.012),'plain',D)
    for s in (-1,1):
        q=[(s*w,y,z) for z,y in P]+[(s*w,.70,-1.05),(s*w,1.12,-1.18),(s*w,1.30,-1.55),(s*w,1.30,-1.85),(s*w,1.12,-2.18),(s*w,.70,-2.32)] ;C=[(-1.2,1.9),(0,0)]
        # fan of quads: upper part, door, front, rear
        for a,b,y0,y1,l,t,k in ((-2.70,-2.32,.6,1.60,'metal',c,.3),(-1.05,-.52,.70,1.60,'metal',c,.3),(-2.32,-1.05,1.30,1.60,'metal',c,.3)): p=[(s*w,y0,b),(s*w,y0,a),(s*w,y1,a),(s*w,y1,b)][::s];g.quad(*p,l,t,k=k)
        for a,b,ya0,ya1,yb0,yb1,l,t,k in ((-2.62,-2.40,1.60,1.66,1.60,2.62,'metal',c,.3),(-2.40,-1.30,1.60,2.62,1.60,2.62,'g','',0),(-1.30,-.52,1.60,2.62,1.60,2.62,'metal',c,.3),(-2.42,-2.18,2.62,2.66,2.62,2.92,'metal',c,.3),(-2.18,-.52,2.62,2.92,2.62,2.94,'metal',c,.3)):
            if l=='g':
                p=[(s*w,1.60,b),(s*w,1.60,a),(s*w,2.62,a+.16),(s*w,2.62,b)][::s];g.quad(*p,'metal',c*.9);p=[(s*(w+.006),1.66,b-.06),(s*(w+.006),1.66,a+.12),(s*(w+.006),2.54,a+.25),(s*(w+.006),2.54,b-.06)][::s];g.quad(*p,'plain',gl,k=.95)
            else: p=[(s*w,ya0,b),(s*w,ya0,a),(s*w,ya1,a),(s*w,yb1,b)][::s];g.quad(*p,l,t,k=k)
        # arch, step, mirror, handle, tank
        a=np.linspace(-.1,math.pi+.1,7);A=[(-1.68-.68*math.cos(q),.55+.72*math.sin(q)) for q in a]
        for i in range(6): (z0,y0),(z1,y1)=A[i],A[i+1];x0,x1=s*(w-.45),s*(w+.03);p=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)];g.quad(*p[::-s],'plain',D*.7)
        g.box(min(s*(w-.34),s*(w+.01)),max(s*(w-.34),s*(w+.01)),.42,.50,-1.04,-.55,'metal',GAL*.8);g.box(min(s*(w+.02),s*(w+.26)),max(s*(w+.02),s*(w+.26)),1.75,2.35,-2.46,-2.38,'plain',D,.02);g.box(min(s*w,s*(w+.03)),max(s*w,s*(w+.03)),1.38,1.42,-.95,-.75,'plain',D)
        T=G();T.lathe([(0,0),(.30,0),(.33,.03),(.33,1.05),(.30,1.08),(0,1.08)],'metal',GAL*1.05,12,k=.35);g.join(T,mv(s*.86,.68,-.38,rx=math.pi/2)) if s>0 else g.box(-1.14,-.55,.40,.98,-.36,.62,'plain',D*1.2,.02)
        for z in (-1.68,1.35,2.25): g.join(twheel(.50,.28,0,z>0),mv(s*.92,.50,z,ry=0 if s>0 else math.pi))
        g.box(min(s*.42,s*1.16),max(s*.42,s*1.16),1.06,1.10,.80,2.80,'metal',D*1.3)
        g.box(min(s*.55,s*1.06),max(s*.55,s*1.06),.70,.94,-2.74,-2.68,'plain',hx('e4e2d6'),.01,k=.7);g.box(min(s*.72,s*1.1),max(s*.72,s*1.1),2.96,3.05,-2.1,-1.8,'plain',hx('e08a2a'),.01)
    g.box(-1.22,1.22,.40,.66,-2.80,-2.60,'plain',D*1.2,.03)
    for i in range(5): y=1.02+i*.115;g.box(-.62,.62,y,y+.07,-2.725,-2.695,'plain',D)
    g.box(-1.02,1.02,2.70,2.78,-2.62,-2.40,'plain',D*1.1);g.tube([(1.02,.9,-.36),(1.02,3.1,-.36)],.065,'metal',GAL,8);g.lathe([(0,1.10),(.5,1.10),(.5,1.18),(0,1.20)],'metal',D*1.2,14,c=(0,1.75))
    return g
def trailer(L=12.4,seed=0,c='3a4048'):
    """chassis for containers, along z, coupling at -z; the bed is at 1.35"""
    g=G();c=hx(c)
    for s in (-1,1):
        g.box(s*.48-.07,s*.48+.07,.92,1.35,-L/2,L/2,'metal',c)
        for z in (L/2-1.1,L/2-2.4,L/2-3.7): g.join(twheel(.50,.28,0,1),mv(s*1.02,.50,z,ry=0 if s>0 else math.pi))
        for z in (-L/2+2.3,): g.box(s*.62-.06,s*.62+.06,.10,.95,z-.06,z+.06,'metal',c*.8);g.box(s*.62-.16,s*.62+.16,.0,.10,z-.16,z+.16,'metal',c*.8)
        g.box(s*1.16-.03,s*1.16+.03,.62,1.0,-L/2+3.4,L/2-4.6,'metal',GAL*.8)
        g.quad(*[(s*1.24,.35,L/2-.1),(s*.7,.35,L/2-.1),(s*.7,.95,L/2-.1),(s*1.24,.95,L/2-.1)][::-s],'plain',DRK*.8)
    for z in np.linspace(-L/2+.1,L/2-.1,7): g.box(-1.22,1.22,1.15,1.33,z-.07,z+.07,'metal',c*.95)
    g.box(-1.22,1.22,.80,1.0,L/2-.08,L/2,'metal',hx('b33a26'));[g.box(x-.12,x+.12,.84,.96,L/2,L/2+.02,'plain',hx(q),k=.4) for x,q in ((-.95,'c8301f'),(-.68,'d8801f'),(.68,'d8801f'),(.95,'c8301f'))];return g
def forklift(c='d8961f',seed=0,lift=.12):
    """front (forks) at -z"""
    g=G();c=hx(c);D=DRK
    g.box(-.55,.55,.28,.72,-.75,.95,'metal',c,.04,k=.2);g.box(-.53,.53,.72,1.18,.18,1.02,'metal',c,.06,k=.2);g.box(-.50,.50,.32,1.02,.98,1.20,'metal',D*1.4,.07);g.box(-.34,.34,.72,.98,-.32,.20,'plain',D,.05);g.box(-.30,.30,.95,1.45,.10,.22,'plain',D,.05)
    for s in (-1,1):
        g.join(wheel(.33,.24,'c9b48a'),mv(s*.44,.33,-.58,ry=0 if s>0 else math.pi));g.join(wheel(.26,.20,'c9b48a'),mv(s*.40,.26,.72,ry=0 if s>0 else math.pi))
        g.tube([(s*.47,.74,-.52),(s*.45,2.05,-.30),(s*.45,2.08,.85),(s*.47,1.16,.98)],.03,'metal',D,5)
        g.box(s*.34-.045,s*.34+.045,.10,2.35,-.98,-.86,'metal',D*1.3);g.box(s*.24-.05,s*.24+.05,lift,lift+.045,-2.05,-1.02,'metal',GAL*.75);g.box(s*.24-.05,s*.24+.05,lift,lift+.55,-1.06,-1.01,'metal',GAL*.75)
    for z in np.linspace(-.24,.78,6): g.box(-.45,.45,2.055,2.095,z-.025,z+.025,'metal',D)
    for y in (.30,1.2,2.28): g.box(-.34,.34,y,y+.09,-.96,-.88,'metal',D*1.3)
    for y in (lift+.10,lift+.44): g.box(-.46,.46,y,y+.08,-1.02,-.97,'metal',D*1.2)
    g.tube([(0,.72,-.60),(0,1.12,-.42)],.022,'metal',D,5);L=G();L.tube([(.17*math.cos(a),0,.17*math.sin(a)) for a in np.linspace(0,2*np.pi,13)],.016,'plain',D,5);g.join(L,mv(0,1.13,-.41,rx=.5));L=G();L.lathe([(0,0),(.26,0),(.28,.05),(.28,.70),(.24,.80),(0,.80)],'metal',hx('8f969a'),10);g.join(L,mv(-.40,1.32,.72,rz=-math.pi/2,s=(1,1,1)))
    g.box(-.05,.05,2.10,2.22,.2,.3,'plain',hx('e07a1a'),k=-1.);return g
# ---------------------------------------------------------------- railway: along z, gauge 1.52
def track(L=12.,seed=0,rails=1):
    g=G();r=rnd(seed)
    for i in range(int(L/.72)): z=-L/2+.36+i*.72;g.plank(-1.32,1.32,.0,.13,z-.12,z+.12,r,hx('6a5a4a')*(.75+.4*r.random()),'wood',0,skip='b')
    if rails:
        for s in (-1,1): x=s*.78;g.box(x-.075,x+.075,.13,.15,-L/2,L/2,'metal',hx('7a5a42'),skip='bkf');g.box(x-.018,x+.018,.15,.26,-L/2,L/2,'metal',hx('7a5a42'),skip='bktf');g.box(x-.037,x+.037,.26,.30,-L/2,L/2,'metal',GAL*1.1,skip='bkf',k=.35)
    return g
def bogie(g,z,c=DRK):
    for s in (-1,1):
        for q in (-.92,.92): L=G();L.lathe([(0,0),(.12,0),(.12,.05),(.38,.03),(.40,.06),(.47,.07),(.47,.11),(.42,.12),(0,.12)],'metal',hx('6a5648'),14);g.join(L,mv(s*.70,.77,z+q,rz=-math.pi/2*s))
        g.box(s*.98-.06,s*.98+.06,.62,.98,z-1.35,z+1.35,'metal',c*1.2,.03);g.box(s*.98-.09,s*.98+.09,.45,.80,z-.30,z+.30,'metal',c*1.4,.02)
        for q in (-.92,.92): g.box(s*.98-.08,s*.98+.10,.62,.92,z+q-.14,z+q+.14,'metal',c*1.6,.02)
def buffers(g,L):
    for e in (-1,1):
        for s in (-1,1): B=G();B.lathe([(.09,0),(.09,.30),(.20,.32),(.20,.36),(0,.375)],'metal',DRK*1.4,10);g.join(B,mv(s*.88,1.12,e*L/2,rx=math.pi/2 if e>0 else -math.pi/2))
        g.box(-.10,.10,.95,1.15,min(e*L/2,e*(L/2+.45)),max(e*L/2,e*(L/2+.45)),'metal',DRK)
def boxcar(L=9.6,c='7a3f2c',seed=0,open_=0):
    """closed wagon; open_=1: the doors in the middle are open on both sides"""
    g=G();r=rnd(seed);c=hx(c);w=1.42;H0,H1=1.22,3.75;g.box(-1.30,1.30,.98,1.22,-L/2,L/2,'metal',DRK*1.2);bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L);d=1.25
    def side(s,z0,z1):
        n=max(1,round((z1-z0)/.19))
        for i in range(n):
            a,b=z0+(z1-z0)*i/n,z0+(z1-z0)*(i+1)/n;g.plank(min(s*w,s*(w-.05)),max(s*w,s*(w-.05)),H0,H1,a+.003,b-.003,r,c*(.86+.24*r.random()),'pwood',0,skip='tb')
    for s in (-1,1):
        side(s,-L/2,-d);side(s,d,L/2)
        for z in (-L/2+.05,-L/4-.4,-d,d,L/4+.4,L/2-.05): g.box(min(s*w,s*(w+.06)),max(s*w,s*(w+.06)),H0-.1,H1,z-.05,z+.05,'metal',c*.8)
        for y in (H0,H1-.08): g.box(min(s*w,s*(w+.05)),max(s*w,s*(w+.05)),y,y+.08,-L/2,L/2,'metal',c*.8)
        g.box(min(s*(w+.06),s*(w+.12)),max(s*(w+.06),s*(w+.12)),H1-.16,H1-.08,-d-2.4,d+2.4,'metal',DRK*1.5)
        z0,z1=((-d,d) if not open_ else (d-.1,3*d-.1));n=11;[g.plank(min(s*(w+.07),s*(w+.11)),max(s*(w+.07),s*(w+.11)),H0,H1-.1,z0+(z1-z0)*i/n+.003,z0+(z1-z0)*(i+1)/n-.003,r,c*(.80+.24*r.random()),'pwood',0,skip='tb') for i in range(n)]
        for q in (H0+.3,H1-.5): g.box(min(s*(w+.11),s*(w+.135)),max(s*(w+.11),s*(w+.135)),q,q+.09,z0,z1,'metal',DRK*1.6)
        g.box(min(s*(w+.11),s*(w+.19)),max(s*(w+.11),s*(w+.19)),H0+.95,H0+1.25,z0+.12,z0+.17,'metal',GAL)
        dec(g,'code',-L*.30*1,2.1,1.3,.65,s*(w+.012),W*.9,'x',s)
    for e in (-1,1):
        n=15;[g.plank(-w+2*w*i/n+.003,-w+2*w*(i+1)/n-.003,H0,H1+.30*(1-abs((i+.5)/n*2-1)**2),min(e*L/2,e*(L/2-.05)),max(e*L/2,e*(L/2-.05)),r,c*(.86+.24*r.random()),'pwood',0,skip='tb') for i in range(n)]
        for x in (-w+.05,-.5,.5,w-.05): g.box(x-.05,x+.05,H0,H1+.15,min(e*L/2,e*(L/2+.05)),max(e*L/2,e*(L/2+.05)),'metal',c*.75)
        for i in range(6): g.box(w-.42,w-.08,1.4+i*.4,1.43+i*.4,min(e*(L/2+.05),e*(L/2+.10)),max(e*(L/2+.05),e*(L/2+.10)),'metal',GAL)
    a=np.linspace(-1,1,9);P=np.array([[(x*(w+.09),H1+.02+.36*(1-x*x),z) for x in a] for z in (L/2+.08,-L/2-.08)]);g.sheet(P,'metal',hx('565c60'));g.sheet(P-[0,.03,0],'metal',hx('3a3e40'),flip=True)
    if open_: g.box(-w+.05,w-.05,H0,H0+.03,-L/2+.05,L/2-.05,'wood',WD*.6,skip='b');[g.box(s*(w-.06)-.005,s*(w-.06)+.005,H0,H1,a,b,'wood',WD*.5) for s in (-1,1) for a,b in ((-L/2,-d),(d,L/2))]
    return g
def cistern(L=10.,c='4a5458',seed=0):
    g=G();c=hx(c);R=1.36;y=2.55;g.box(-1.0,1.0,.98,1.18,-L/2,L/2,'metal',DRK*1.2);bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L);T=G();l=L/2-.35;T.lathe([(0,-l-.28),(R*.55,-l-.24),(R*.88,-l-.10),(R,-l+.08),(R,-l/3),(R*1.012,-l/3),(R*1.012,-l/3+.08),(R,-l/3+.08),(R,l/3),(R*1.012,l/3),(R*1.012,l/3+.08),(R,l/3+.08),(R,l-.08),(R*.88,l+.10),(R*.55,l+.24),(0,l+.28)],'metal',c,20,k=.22);g.join(T,mv(0,y,0,rx=math.pi/2))
    for z in (-l*.62,l*.62): g.box(-1.05,1.05,1.15,1.62,z-.22,z+.22,'metal',DRK*1.3);[g.tube([(R*1.02*math.cos(a),y+R*1.02*math.sin(a),z) for a in np.linspace(-.6,math.pi+.6,14)],.03,'metal',DRK*1.4,4)]
    g.lathe([(.42,y+R-.05),(.42,y+R+.26),(.46,y+R+.28),(.46,y+R+.34),(0,y+R+.38)],'metal',c*.9,14);g.box(-.30,.30,y+R+.02,y+R+.06,-l*.72,l*.72,'plate',W)
    for s in (-1,1):
        for x in (s*(R+.06),): [g.tube([(x-.0,1.2,z),(x,y+.2,z),(s*.45,y+R+.10,z)],.02,'metal',GAL,5) for z in (1.0,1.45)];[g.box(min(x-.02,x+.02),max(x-.02,x+.02),1.45+i*.34,1.47+i*.34,1.0,1.45,'metal',GAL) for i in range(4)]
        dec(g,'haz',0,1.92,3.0,.26,s*(R*.905),W,'x',s) if 0 else None
    return g
def flatcar(L=12.6,seed=0):
    g=G();r=rnd(seed);g.box(-1.40,1.40,.96,1.16,-L/2,L/2,'metal',hx('5a4636'));bogie(g,-L/2+1.9);bogie(g,L/2-1.9);buffers(g,L);n=int(L/.24)
    for i in range(n): z=-L/2+L*i/n;g.plank(-1.42,1.42,1.16,1.23,z+.004,z+L/n-.004,r,hx('8a7862')*(.7+.4*r.random()),'wood',0,skip='b')
    for s in (-1,1): [g.box(min(s*1.42,s*1.50),max(s*1.42,s*1.50),.98,1.34,z-.05,z+.05,'metal',DRK*1.5) for z in np.linspace(-L/2+.6,L/2-.6,7)]
    return g
def bufferstop(seed=0):
    g=G();c=hx('b8402c')
    for s in (-1,1): g.box(s*.72-.08,s*.72+.08,0,1.45,-.10,.10,'metal',c);g.quad(*[(s*.72+.08*1,0,1.5),(s*.72+.08,0,1.3),(s*.72+.08,1.3,.10),(s*.72+.08,1.45,.10)],'metal',c);g.tube([(s*.72,.05,1.5),(s*.72,1.3,.08)],.06,'metal',c,6)
    g.box(-1.25,1.25,.95,1.35,-.26,-.08,'wood',WD*.8);dec(g,'haz',0,.97,2.4,.36,-.262,W,'z',-1)
    for s in (-1,1): B=G();B.lathe([(.09,0),(.09,.20),(.20,.22),(.20,.26),(0,.27)],'metal',DRK*1.4,10);g.join(B,mv(s*.88,1.12,-.26,rx=-math.pi/2))
    return g
