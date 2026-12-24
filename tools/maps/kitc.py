"""winter base, second part: trees, radars, towers, things of the barrack, of the command post and of the bunker"""
from kitb import *
GRY=hx('9aa2a4');GRD=hx('5c6468');PIN=hx('24352a')
def ibeam(g,a,b,h=.16,w=.12,t=STL,up=(0,1,0)):
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.linalg.norm(b-a);u=np.array(up,float);u=u if abs(u@d)<.95 else np.array((1.,0,0));s=np.cross(d,u);s/=np.linalg.norm(s);u=np.cross(s,d);bar(g,a,b,.018,h,'metal',t,up=u);[bar(g,a+u*q*h/2,b+u*q*h/2,w,.02,'metal',t*1.05,up=u) for q in (-1,1)]
# ---------------------------------------------------------------- spruce
def spruce(H=9.,seed=0,w=.27,low=.08):
    """branches are pictures, a dark cone fills the middle"""
    g=G();r=rnd(seed);bend=(r.random(2)-.5)*.03*H;ax=lambda y:np.array([bend[0]*(y/H)**2,y,bend[1]*(y/H)**2]);Rt=lambda t:(H*w)*(1-t)**.80+.10
    g.tube([ax(-.25),ax(H*.35),ax(H*.7),ax(H*.93)],[.026*H+.05,.019*H+.03,.010*H,.012],'wood',hx('4e4034'),7)
    u=atl('pine');x=u[:,0];v0,v1=u[:,1].min(),u[:,1].max();x0,x1=x.min(),x.max();xm=x0+(x1-x0)*.55
    def card(p0,p1,p2,S_,b,q,c):
        for A,B,xa,xb in ((p0,p1,x0,xm),(p1,p2,xm,x1)): P=np.array([A-S_*b,B-S_*b,B+S_*b,A+S_*b]);N_=np.array([(p-c)/np.linalg.norm(p-c)*.7+[0,.5,0] for p in P]);N_/=np.linalg.norm(N_,axis=1)[:,None];g.add(P,N_,[(xa,v0),(xb,v0),(xb,v1),(xa,v1)],[(0,1,2),(0,2,3)],'atl',q,k=2.)
    # needles in the middle: skirts of the same branches, one over another
    for j,t in enumerate(np.linspace(.02,.90,8)):
        r1=Rt(t)*.60;r0=Rt(min(t+.20,1.))*.16+.03;y1=H*(low+(1-low)*t)-.02*H;y0=y1+H*.215*(1-.35*t);m=7 if t<.5 else 5;q=2*np.pi*(np.arange(m+1)+.5*(j%2))/m;c0=ax(y0);c1=ax(max(y1,.05));sh=hx('ffffff')*(.62+.20*t)
        for i in range(m): A,B=q[i],q[i+1];P=np.array([c0+[r0*math.cos(A),0,r0*math.sin(A)],c1+[r1*math.cos(A),0,r1*math.sin(A)],c1+[r1*math.cos(B),0,r1*math.sin(B)],c0+[r0*math.cos(B),0,r0*math.sin(B)]]);N_=np.array([[math.cos(w)*.8,.5,math.sin(w)*.8] for w in (A,A,B,B)]);g.add(P,N_/np.linalg.norm(N_,axis=1)[:,None],[(x0,v0),(x1,v0),(x1,v1),(x0,v1)],[(0,1,2),(0,2,3)],'atl',sh,k=2.)
    y=H*low;i=0
    while y<H*.95:
        t=(y/H-low)/(1-low);R=Rt(t);m=max(4,int(round(4.2+5.*(1-t)**.8)))
        for j in range(m):
            a=2*np.pi*(j+.5*(i%2)+.34*(r.random()-.5))/m;L=R*(.86+.30*r.random());D=np.array([math.cos(a),0,math.sin(a)]);S_=np.array([-D[2],0,D[0]]);b=L*(.30+.12*t)*(1+.25*r.random());dr=.62-.30*t+.14*r.random();p0=ax(y+.16*L)+D*.02;p1=p0+D*L*.55+[0,-L*.55*dr*.75,0];p2=p0+D*L+[0,-L*dr,0];roll=(r.random()-.5)*.6;S_=S_*math.cos(roll)+np.array([0,1.,0])*math.sin(roll);card(p0,p1,p2,S_,b,hx('ffffff')*(.86+.20*r.random()),ax(y-.4*L))
        y+=max(.17,.30*R*(.92+.16*r.random()));i+=1
    for a in (0.,1.57): S_=np.array([math.cos(a),0,math.sin(a)]);T=ax(H*.86);card(T,T+[0,H*.09,0],T+[0,H*.17,0],S_,.040*H,W*.95,ax(H*.7))
    return g
def sprucefar(H=10.,seed=0,w=.24,n=7,lv=5):
    """tree of the far forest: snowy skirts"""
    g=G();r=rnd(seed);ph=r.random()*6
    for i in range(lv):
        t=i/lv;y0=H*(.08+.80*t);y1=H*(.08+.80*t+.86/lv*1.55);y1=min(y1,H);R=H*w*(1-t)**.9+.12;a=ph+i*.7+np.linspace(0,2*np.pi,2*n,endpoint=False);P=[(math.cos(q)*R*(1.12 if k%2 else .74),y0-(.05*H/lv if k%2 else -.25*H/lv),math.sin(q)*R*(1.12 if k%2 else .74)) for k,q in enumerate(a)]
        for k in range(2*n):
            A,B=np.array(P[k]),np.array(P[(k+1)%(2*n)]);C=np.array((0,y1,0));m=np.cross(B-A,C-A);m=m if m[1]>0 else -m;m/=np.linalg.norm(m);sn=(k//2+i)%3!=0;V=[A,B,C];c0=PIN*1.25;c1=hx('dfe8f0') if sn else PIN*1.5;g.add(V,np.tile(m,(3,1)),np.array(V)[:,[0,1]],[(0,1,2)],'plain',np.array([c0*(1.+.3*r.random()),c0*(1.+.3*r.random()),c1]))
    return g
# ---------------------------------------------------------------- radars
def geodesic(R,sub=2,cut=-.35,seed=0,c='e9edef'):
    import trimesh
    s=trimesh.creation.icosphere(subdivisions=sub,radius=R);V=np.array(s.vertices);F=np.array(s.faces);k=V[F].mean(1)[:,1]>R*cut;F=F[k];V[:,1]=np.maximum(V[:,1],R*cut);g=G();r=rnd(seed);c=hx(c)
    P=V[F];m=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);m/=np.linalg.norm(m,axis=1)[:,None]+1e-9;m=np.where((m*P.mean(1)).sum(1)[:,None]<0,-m,m);t=np.repeat(c[None]*(.93+.12*r.random((len(F),1))),3,0);X=P.reshape(-1,3);g.add(X,np.repeat(m,3,0),np.stack([X[:,0]+X[:,2],X[:,1]],1),np.arange(len(X)).reshape(-1,3),'plain',t,k=.12);return g
def radome(R=5.,seed=0,h=3.2):
    """white ball on a round building"""
    g=G();g.join(geodesic(R,2,-.62,seed),mv(0,h+R*.62,0));g.lathe([(R*.80,0),(R*.80,h),(R*.92,h),(R*.92,h+.28),(R*.70,h+.30)],'conc',hx('c8ccca'),20);n=20
    for i in range(n): a=2*math.pi*i/n;x,z=R*.90*math.cos(a),R*.90*math.sin(a);g.tube([(x,h+.28,z),(x,h+1.3,z)],.018,'metal',YEL,4)
    A=[(R*.90*math.cos(q),0,R*.90*math.sin(q)) for q in np.linspace(0,2*math.pi,n+1)]
    for y in (h+1.3,h+.8): g.tube([(x,y,z) for x,_,z in A],.02,'metal',YEL,4)
    for i in range(8):
        a=2*math.pi*(i+.5)/8;K=G();K.quad((-.5,1.5,R*.80),(.5,1.5,R*.80),(.5,2.3,R*.80),(-.5,2.3,R*.80),'plain',GLD,n=(0,0,1.),k=.9);K.box(-.6,.6,1.38,1.48,R*.77,R*.83,'conc',CON);g.join(K,mv(0,0,0,ry=a))
    K=G();K.box(-.55,.55,0,2.15,R*.76,R*.815,'metal',hx('5a6a5c'),.02);g.join(K,mv(0,0,0,ry=.2));g.lathe([(.0,h+R*1.62-.02),(.05,h+R*1.62),(.05,h+R*1.62+.5),(0,h+R*1.62+.5)],'metal',RDD,5);return g
def bigdish(R=5.,el=.9,seed=0,h=5.):
    """round antenna on a yoke, looks to -z and up"""
    g=G();c=hx('e4e8e8');D=G();n=24;q=np.linspace(0,1,7);f=R*.62;P=np.array([[(R*t*math.cos(a),(R*t)**2/(4*f),R*t*math.sin(a)) for a in np.linspace(0,2*np.pi,n+1)] for t in q]);D.sheet(P,'plain',c,flip=True);D.sheet(P-np.array([0,.06,0]),'metal',c*.78)
    D.fin();up=D.N[:,1].copy();m=len(D.V)//2;s0=D.N[:m,1].mean();D.N[:m]*=np.sign(s0) or 1;s1=D.N[m:,1].mean();D.N[m:]*=-np.sign(s1) or 1
    q_=np.einsum('ij,ij->i',np.cross(D.V[D.F[:,1]]-D.V[D.F[:,0]],D.V[D.F[:,2]]-D.V[D.F[:,0]]),D.N[D.F].sum(1));D.F[q_<0]=D.F[q_<0][:,::-1];E=G();E.join(D)
    top=R*R/(4*f);E.tube([(R*math.cos(a),top,R*math.sin(a)) for a in np.linspace(0,2*np.pi,n+1)],.07,'metal',c*.7,5)
    for i in range(12):
        a=2*np.pi*i/12;Q=[(R*t,(R*t)**2/(4*f)-.07,(-.80+.62*t if t<.95 else -.20)+(R*t)**2/(4*f)*1.) for t in (.12,.32,.52,.72,.95)]
        for (r0,t0,b0),(r1,t1,b1) in zip(Q[:-1],Q[1:]):
            V=np.array([(r0*math.cos(a),b0,r0*math.sin(a)),(r1*math.cos(a),b1,r1*math.sin(a)),(r1*math.cos(a),t1,r1*math.sin(a)),(r0*math.cos(a),t0,r0*math.sin(a))])
            for sg in (1,-1): E.add(V+np.array([-math.sin(a),0,math.cos(a)])*.02*sg,np.tile((-math.sin(a)*sg,0,math.cos(a)*sg),(4,1)),V[:,[0,1]],[(0,1,2),(0,2,3)],'metal',c*.6)
    for i in range(3): a=2*np.pi*i/3+.5;E.tube([(R*.62*math.cos(a),(R*.62)**2/(4*f),R*.62*math.sin(a)),(.16*math.cos(a),f,.16*math.sin(a))],.04,'metal',STL,4)
    E.lathe([(0,f-.35),(.26,f-.30),(.20,f+.05),(.12,f+.45),(0,f+.45)],'metal',hx('b8362a'),10);E.lathe([(R*.14,-.95),(R*.18,-.2),(R*.10,.1)],'metal',GRD,12)
    g.join(E,mv(0,h+1.1,-.5,rx=-(math.pi/2-el)));[g.box(*sorted((s*.62,s*.95)),h-1.2,h+1.3,-.6,.9,'metal',GRY,.05) for s in (-1,1)];g.box(-.95,.95,h-1.6,h-1.1,-.8,1.2,'metal',GRY,.05);g.box(-.5,.5,h-1.1,h+.7,.5,1.9,'metal',GRD,.06);g.lathe([(1.5,0),(1.5,.5),(1.05,.6),(.95,h-1.9),(1.25,h-1.85),(1.25,h-1.6)],'metal',hx('d4d8d6'),16)
    g.box(-.4,.4,.5,2.5,.95,1.08,'metal',GRD,.02);return g
def grille(w=6.,h=2.4,seed=0):
    """turning antenna: bent net on a frame, looks to +z, middle of the foot at 0"""
    g=G();c=hx('c8542f');W_=w/2;n=12;m=6;f=lambda x,y:-.9*(1-(x/W_)**2)*1.-.35*(1-((y-h/2)/(h/2))**2);P=np.array([[(x,y,f(x,y)) for x in np.linspace(-W_,W_,n+1)] for y in np.linspace(0,h,m+1)]);u=atl('mesh');x0,x1,v0,v1=u[:,0].min(),u[:,0].max(),u[:,1].min(),u[:,1].max()
    for j in range(0,m,2):
        for i in range(0,n,2): A,B,C,D=P[j,i],P[j,i+2],P[j+2,i+2],P[j+2,i];g.add([A,B,C,D],np.tile((0,0,1.),(4,1)),[(x0,v0),(x1,v0),(x1,v1),(x0,v1)],[(0,1,2),(0,2,3)],'atl',W,k=2.)
    for i in range(0,n+1,2): g.tube([P[j,i]*[1-.10*(j in(0,m))*(i in(0,n)),1,1] for j in range(m+1)],.030,'metal',c,4)
    for j in (0,2,4,6): g.tube([P[j,i] for i in range(n+1)],.030,'metal',c,4)
    for s in (-1,1): bar(g,(s*W_*.72,h*.5,f(W_*.72,h*.5)-.02),(s*.3,h*.42,-1.9),.07,.07,'metal',hx('e6e6e0'));bar(g,(s*W_*.35,h*.95,f(W_*.35,h*.95)),(s*.25,h*.42,-1.9),.06,.06,'metal',hx('e6e6e0'))
    bar(g,(0,.2,-1.3),(0,.5,2.0),.10,.12,'metal',c);g.box(-.26,.26,.36,.80,1.75,2.15,'metal',hx('e6e6e0'),.04);g.box(-.42,.42,-.15,.55,-2.0,-1.1,'metal',GRY,.05);g.box(-.5,.5,.3,1.0,-2.6,-2.0,'metal',GRD,.05);g.lathe([(.34,-.95),(.34,-.12),(.45,-.1),(.45,0),(0,0)],'metal',GRY,12,c=(0,-1.5));return g
def rtower(H=11.,seed=0,w=3.2):
    """lattice tower with two platforms and a turning radar; legs in a square w"""
    g=G();c=hx('8a9496');T=1.7;n=5;P=lambda f,sx,sz:np.array([sx*(w+(T-w)*f)/2,H*f,sz*(w+(T-w)*f)/2]);Q=[(-1,-1),(1,-1),(1,1),(-1,1)]
    for a,b in Q: bar(g,P(0,a,b),P(1,a,b),.14,.14,'metal',c);x,_,z=P(0,a,b);g.box(x-.32,x+.32,0,.34,z-.32,z+.32,'conc',CON,.03)
    for i in range(n):
        f0,f1=i/n,(i+1)/n
        for j in range(4):
            A,B=Q[j],Q[(j+1)%4];bar(g,P(f1,*A),P(f1,*B),.07,.07,'metal',c*.95)
            if i==0 : bar(g,P(f0+.10,*A),P(f1,*B),.05,.05,'metal',c*.9);bar(g,P(f0+.10,*B),P(f1,*A),.05,.05,'metal',c*.9)
            else: g.tube([P(f0,*A),P(f1,*B)],.028,'metal',c*.9,4);g.tube([P(f0,*B),P(f1,*A)],.028,'metal',c*.9,4)
    for y,e in ((H*.55,2.9),(H,3.6)):
        g.box(-e/2,e/2,y-.10,y,-e/2,e/2,'plate',GAL*.95);[g.box(*sorted((s*e/2,s*(e/2-.08))),y-.22,y-.02,-e/2,e/2,'metal',c*.9) for s in (-1,1)];[g.box(-e/2,e/2,y-.22,y-.02,*sorted((s*e/2,s*(e/2-.08))),'metal',c*.9) for s in (-1,1)]
        for sx,sz in Q: g.tube([(sx*e/2,y,sz*e/2),(sx*e/2,y+1.05,sz*e/2)],.024,'metal',YEL,4)
        for q in (1.05,.55): g.tube([(-e/2,y+q,-e/2),(e/2,y+q,-e/2),(e/2,y+q,e/2),(-e/2,y+q,e/2),(-e/2,y+q,-e/2)],.021,'metal',YEL,4)
    for z in (-.2,.2): g.tube([(w/2-.15,.2,z),(T/2-.02,H+1.,z)],.02,'metal',GAL,4)
    for i in range(int(H/.38)): f=(i+.8)*.38/H;x=w/2-.15+(T/2-.02-w/2+.15)*f;g.tube([(x,H*f,-.2),(x,H*f,.2)],.013,'metal',GAL,3)
    g.join(grille(5.2,2.2,seed),mv(.55,H+1.25,.55,ry=.75));g.box(-.5,.5,H,H+.55,-.5,.5,'metal',GRD,.05)
    for sx,sz,a in ((-1,-1,.3),(1,-1,1.4)): K=G();K.lathe([(0,.0),(.24,.05),(.42,.16),(.44,.18),(.40,.18),(.0,.02)],'plain',hx('e6eaea'),12);g.join(K,mv(sx*1.35,H*.55+.8,sz*1.35,ry=a,rx=-1.4));g.tube([(sx*1.4,H*.55,sz*1.4),(sx*1.4,H*.55+1.5,sz*1.4)],.03,'metal',STL,4)
    g.box(-1.0,-.2,H*.55,H*.55+.95,.4,1.1,'metal',hx('6a7a68'),.03);[g.tube([(sx*1.7,H+1.0,sz*1.7),(sx*1.7,H+3.4+.6*sx,sz*1.7)],.014,'metal',DRK,3) for sx,sz in ((-1,1),(1,-1))];K=G();K.lathe([(.07,0),(.08,.08),(.06,.20),(0,.24)],'plain',hx('ff3a28'),8,k=-1.);g.join(K,mv(-1.75,H+1.05,-1.75));return g
def watchtower(h=5.6,seed=0):
    """guard tower: four posts, cabin of boards, light"""
    g=G();r=rnd(seed);t=hx('8a7a64');e=1.35;b=1.75
    for sx in (-1,1):
        for sz in (-1,1): bar(g,(sx*b,0,sz*b),(sx*e,h+2.4,sz*e),.20,.20,'wood',t*.9)
    for y0,y1 in ((.4,h*.5),(h*.5,h-.1)):
        for j,(a,c) in enumerate((((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1)))):
            p=lambda q,y:np.array([q[0]*(b+(e-b)*y/(h+2.4)),y,q[1]*(b+(e-b)*y/(h+2.4))]);bar(g,p(a,y0),p(c,y1),.05,.14,'wood',t*.85);bar(g,p(c,y0),p(a,y1),.05,.14,'wood',t*.8);bar(g,p(a,y1),p(c,y1),.09,.16,'wood',t*.9)
    f=1.75;g.box(-f,f,h-.12,h,-f,f,'wood',t*.8);n=9
    for s in (-1,1):
        for i in range(n): x=-f+2*f*i/n;q=t*(.85+.3*r.random());g.plank(x,x+2*f/n-.012,h,h+1.05,*sorted((s*f,s*(f-.05))),r,q);g.plank(*sorted((s*f,s*(f-.05))),h,h+1.05,x,x+2*f/n-.012,r,q) if s<0 or not 3<=i<=5 else None
        g.box(-f-.04,f+.04,h+1.02,h+1.10,*sorted((s*(f+.05),s*(f-.09))),'wood',t*.75);s<0 and g.box(*sorted((s*(f+.05),s*(f-.09))),h+1.02,h+1.10,-f,f,'wood',t*.75);g.quad((-f+.2,h+1.10,s*(f-.02)),(f-.2,h+1.10,s*(f-.02)),(f-.2,h+2.2,s*(f-.02)),(-f+.2,h+2.2,s*(f-.02)),'plain',GLD,n=(0,0,float(s)),k=.9) if s<0 else None
        for x in (-f+.06,f-.06): g.box(x-.06,x+.06,h,h+2.35,*sorted((s*f,s*(f-.12))),'wood',t*.85)
    R=2.25;Y=h+2.3;g.box(-R,R,Y,Y+.10,-R,R,'wood',t*.7);A=[(-R,Y+.1,-R),(R,Y+.1,-R),(R,Y+.1,R),(-R,Y+.1,R)]
    for i in range(4): p,q=A[(i+1)%4],A[i];V=np.array([p,q,(0,Y+1.15,0)]);m=np.cross(V[1]-V[0],V[2]-V[0]);m/=np.linalg.norm(m);m=m if m[1]>0 else -m;g.add(V,np.tile(m,(3,1)),[(0,0),(2*R,0),(R,R*1.12)],[(0,1,2)],'metal',hx('6a746c'))
    for x in (-.26,.26): g.tube([(f+.75,0,x),(f+.02,h+1.05,x)],.028,'metal',STL,5)
    for i in range(int(h/.34)): y=.3+i*.34;x=f+.75-.73*y/(h+1.05);g.tube([(x,y,-.26),(x,y,.26)],.016,'metal',GAL,4)
    g.join(slight(),mv(-1.5,h+1.1,-1.75,ry=.5));return g
def slight(seed=0,on=1):
    """searchlight, looks to -z"""
    g=G();g.box(-.05,.05,0,.18,-.05,.05,'metal',DRK);[g.box(*sorted((s*.30,s*.33)),.16,.56,-.05,.05,'metal',GRD) for s in (-1,1)];g.box(-.33,.33,.14,.18,-.05,.05,'metal',GRD);K=G();K.lathe([(0,-.22),(.18,-.20),(.25,-.05),(.27,.20),(.29,.22),(.29,.26),(.26,.26)],'metal',GRD*1.2,14);K.lathe([(.26,.24),(0,.27)],'plain',hx('fff2d2'),14,k=-1. if on else .9);g.join(K,mv(0,.52,0,rx=-math.pi/2+.18));return g
# ---------------------------------------------------------------- yard
def hedgehog(seed=0,s=1.):
    g=G();c=hx('6e5646') if seed%2 else hx('6b6f70')
    for a,b in (((-.86,.02,-.50),(.62,1.26,.36)),((.86,.02,-.50),(-.62,1.26,.36)),((0,.02,1.0),(0,1.30,-.66))): ibeam(g,np.array(a)*s,np.array(b)*s,.19*s,.17*s,c)
    g.box(-.2*s,.2*s,.62*s,.84*s,-.16*s,.12*s,'metal',c*.85);return g
def sbag(L=.62,w=.32,h=.17,seed=0,t='a89c7e'):
    """one bag of sand: flat pillow with sewn ends"""
    r=rnd(seed);n,m=6,7;P=np.zeros((n+1,m+1,3));ph=r.random(4)*6.3;sag=r.uniform(-.02,.02)
    for i in range(n+1):
        u=-1+2*i/n;e=(1-abs(u)**3.2)**.55 if abs(u)<1 else 0.;wd=w/2*(.80+.20*e);hh=h/2*(.10+.90*e)
        for j in range(m+1): a=2*np.pi*j/m;c,s=math.cos(a),math.sin(a);z=np.sign(c)*abs(c)**.72*wd;y=np.sign(s)*abs(s)**.80*hh;P[i,j]=(u*L/2*(1+.02*math.sin(ph[0]+j)),h/2+y+.010*math.sin(3*u+ph[1]+j*.8)*e+sag*u*u,z+.012*math.sin(2.4*u+ph[2]))
    g=G();q=hx(t)*(.86+.24*r.random());g.sheet(P,'cloth',q,uv=np.stack([P[...,0]*1.4+r.random(),np.tile(np.linspace(0,.9,m+1),(n+1,1))],-1));g.fin();c=np.array([0,h/2,0]);k=((g.V-c)*g.N).sum(1).mean()
    if k<0: g.N=-g.N;g.F=g.F[:,::-1]
    o=G();o.join(g)
    for s in (-1,1):
        x0,x1=s*L/2*.95,s*(L/2+.045);g_=[(x0,h*.5,w*.34),(x1,h*.42,w*.36),(x1,h*.42,-w*.36),(x0,h*.5,-w*.34)];o.quad(*(g_ if s>0 else g_[::-1]),'cloth',q*.92,n=(0,1.,0));o.quad(*[(a,b-.02,c) for a,b,c in (g_[::-1] if s>0 else g_)],'cloth',q*.7,n=(0,-1.,0))
    return o
def bagwall(L=2.4,rows=5,seed=0,two=1,t='a89c7e'):
    """wall of sand bags, along x"""
    g=G();r=rnd(seed);b=.60;h=.155;B=[sbag(.64,.36,.18,seed*7+i,t) for i in range(5)]
    for k in range(rows):
        n=int(round(L/b))-(k%2);x0=-n*b/2;
        for z in ((-.17,.17) if two and k<rows-1 else (0.,)):
            for i in range(n):
                if k==rows-1 and r.random()<.12: continue
                g.join(B[r.integers(5)],mv(x0+b*(i+.5)+r.uniform(-.02,.02),k*h,z+r.uniform(-.015,.015),ry=r.uniform(-.06,.06)+(math.pi if r.random()<.5 else 0),rx=r.uniform(-.05,.05)),t=np.ones(3)*(.88+.2*r.random()))
        if k%2 and two and k<rows-1: [g.join(B[r.integers(5)],mv(s*(L/2-.17),k*h,0,ry=math.pi/2+r.uniform(-.05,.05)),t=np.ones(3)*(.88+.2*r.random())) for s in (-1,1)]
    return g
def bagarc(R=1.7,a0=-1.9,a1=1.9,rows=6,seed=0,t='a89c7e'):
    """nest of sand bags, open to +z"""
    g=G();r=rnd(seed);B=[sbag(.64,.36,.18,seed*5+i,t) for i in range(5)];h=.155
    for k in range(rows):
        for q in (0,):
            Rk=R+q*.33-(k*.012);n=int(round((a1-a0)*Rk/.60))
            for i in range(n+(0 if k%2 else 1)): a=a0+(a1-a0)*(i+(.5 if k%2 else 0))/n;g.join(B[r.integers(5)],mv(math.sin(a)*Rk,k*h,-math.cos(a)*Rk,ry=-a+r.uniform(-.06,.06)),t=np.ones(3)*(.88+.2*r.random()))
    return g
def wirecoil(L=3.,seed=0,R=.42):
    """coil of sharp wire, along x: three pictures and a few real rings"""
    g=G();u=atl('wire')
    for a in (.0,1.05,2.09): d=np.array([0,math.sin(a),math.cos(a)])*R;P=[(-L/2,R-d[1],-d[2]),(L/2,R-d[1],-d[2]),(L/2,R+d[1],d[2]),(-L/2,R+d[1],d[2])];g.quad(*P,'atl',W,uv=u,n=(0,.6,.8),k=2.)
    for i in range(int(L/.75)+1): x=-L/2+.75*i;g.tube([(x+.06*math.sin(q),R+R*math.sin(q),R*math.cos(q)) for q in np.linspace(0,2*np.pi,15)],.008,'metal',GAL,3)
    return g
def tentA(w=5.2,L=7.6,seed=0,c=None):
    """army tent, door at +z"""
    g=G();r=rnd(seed);c=hx(c or '757a5a');H,h=3.0,1.55;W_=w/2;n=9;X=[(-W_-.10,0),(-W_,h),(-W_*.5,(h+H)/2-.10),(0,H),(W_*.5,(h+H)/2-.10),(W_,h),(W_+.10,0)];Z=np.linspace(-L/2,L/2,n);P=np.array([[(x*(1+.012*math.sin(i*2.2+j)),y-(.10*math.sin(math.pi*((i%2)))+.07*(i%2))*(0<y<H)-.05*(i%2)*(y==H),z) for j,(x,y) in enumerate(X)] for i,z in enumerate(Z)])
    for j in range(len(X)-1): g.sheet(P[:,j:j+2],'cloth',c*(1. if 1<=j<=4 else .92),flip=True)
    for z,s in ((-L/2,-1),(L/2,1)):
        V=[(x,y,z) for x,y in X];V=np.array(V+[(0,0,z)]);k=len(X);F=[(k,i,i+1) for i in range(k-1)];g.add(V,np.tile((0,0,float(s)),(k+1,1)),V[:,:2],F if s<0 else [f[::-1] for f in F],'cloth',c*.88)
    g.quad((-.7,0,L/2+.012),(.7,0,L/2+.012),(.45,2.1,L/2+.012),(-.45,2.1,L/2+.012),'cloth',hx('1c1e18'),n=(0,0,1.))
    for s in (-1,1): Q=np.array([[(s*(.72-.24*t+(.34+.05*math.sin(9*t))*q),2.15*t,L/2+.03+.09*math.sin(q*3.1+2*t)) for q in (0,.33,.66,1)] for t in np.linspace(0,1,6)]);g.sheet(Q,'cloth',c*1.02,two=True)
    for s in (-1,1):
        for z in np.linspace(-L/2,L/2,5): g.tube([(s*W_,h,z),(s*(W_+1.05),.03,z*1.04)],.012,'cloth',hx('c8c2a8'),3);g.box(s*(W_+1.05)-.02,s*(W_+1.05)+.02,-.05,.14,z*1.04-.02,z*1.04+.02,'wood',WD)
    g.tube([(-W_*.55,1.9,-L*.2),(-W_*.55,3.35,-L*.2)],.07,'metal',DRK*1.3,8);g.lathe([(.12,3.35),(.0,3.52)],'metal',DRK*1.3,8,c=(-W_*.55,-L*.2));return g
def heatpipe(L=4.,seed=0,h=.7,two=1):
    """pipes of the heating in silver cloth on low feet, along x"""
    g=G();r=rnd(seed);c=hx('c4cacb')
    for z in ((-.24,.24) if two else (0.,)):
        n=int(L/.8);P=[(-L/2+L*i/n,h,z) for i in range(n+1)];g.tube(P,[.185+.012*(i%2) for i in range(n+1)],'cloth',c,10);[g.tube([(x,h,z),(x+.03,h,z)],.205,'metal',GAL*.8,10) for x in np.linspace(-L/2+.4,L/2-.4,n)[::2]]
    for x in (-L*.3,L*.3): g.box(x-.09,x+.09,0,h-.17,-.36,.36,'conc',CON,.02);g.box(x-.05,x+.05,h-.19,h-.13,-.5,.5,'metal',STL)
    return g
def heatgate(w=5.,h=4.4,seed=0):
    """the same pipes as a gate over a way, along x"""
    g=G();c=hx('c4cacb')
    for z in (-.24,.24): P=[(-w/2-.4,.7,z),(-w/2-.05,.72,z),(-w/2,1.0,z),(-w/2,h-.3,z),(-w/2+.1,h-.05,z),(-w/2+.4,h,z),(0,h,z),(w/2-.4,h,z),(w/2-.1,h-.05,z),(w/2,h-.3,z),(w/2,1.0,z),(w/2+.05,.72,z),(w/2+.4,.7,z)];g.tube(P,.19,'cloth',c,9)
    for s in (-1,1): g.box(*sorted((s*(w/2-.36),s*(w/2-.24))),0,h-.2,-.40,-.32,'metal',STL);g.box(*sorted((s*(w/2-.36),s*(w/2-.24))),0,h-.2,.32,.40,'metal',STL);g.box(*sorted((s*(w/2-.38),s*(w/2-.22))),h-.26,h-.18,-.5,.5,'metal',STL)
    dec(g,'haz',0,h-.13,1.6,.3,.45,W);dec(g,'haz',0,h-.13,1.6,.3,-.45,W,'z',-1);return g
def htank(L=7.,R=1.25,seed=0,c='c8cdc9',lab=1):
    """lying tank for fuel, along x"""
    g=G();c=hx(c);K=G();K.lathe([(0,-L/2-.28),(R*.55,-L/2-.22),(R*.88,-L/2-.08),(R,-L/2+.04),(R,L/2-.04),(R*.88,L/2+.08),(R*.55,L/2+.22),(0,L/2+.28)],'metal',c,20,k=.15);g.join(K,mv(0,R+.55,0,rz=math.pi/2))
    for x in (-L*.32,L*.32): g.box(x-.18,x+.18,0,R*.62+.2,-R*.92,R*.92,'conc',CON,.04);g.box(x-.12,x+.12,R*.6,R*.78,-R*.85,R*.85,'metal',GRD)
    for x in (-L*.36,0,L*.36): L_=G();L_.lathe([(R+.012,-.05),(R+.012,.05)],'metal',c*.8,20);g.join(L_,mv(x,R+.55,0,rz=math.pi/2))
    y=2*R+.55;g.lathe([(.34,y-.06),(.34,y+.20),(.40,y+.20),(.40,y+.26),(0,y+.28)],'metal',c*.85,14,c=(0,0));g.tube([(1.2,y,0),(1.2,y+.5,0),(1.2,y+.62,.12),(1.2,y+.50,.24)],.05,'metal',GRD,6)
    for z in (-.24,.24): g.tube([(-1.5+z,0,R+.35),(-1.5+z,y+.1,R*.55),(-1.5+z,y+.9,R*.35)],.02,'metal',YEL,4)
    for i in range(8): g.tube([(-1.74,.3+i*.34,R+.33-.05*i),(-1.26,.3+i*.34,R+.33-.05*i)],.015,'metal',YEL,4)
    g.tube([(L*.45,.75,R*.2),(L*.45,.45,R*.2),(L*.45,.35,R*.6),(L*.45,.35,R+.7)],.06,'metal',hx('b8362a'),6)
    if lab:
        for s in (-1,1): dec(g,'s_fuel',s*.0+(1.7 if s>0 else -1.7),R+.30,1.8,.60,s*(R+.012),W,'z',s)
        for i in range(4): pass
    return g
def fireboard(seed=0):
    """red board with tools, on a wall"""
    g=G();r=rnd(seed);c=hx('b52c20');g.box(-.8,.8,.75,1.95,0,.05,'metal',c);g.box(-.84,.84,1.93,1.99,0,.09,'wood',c*.8);g.box(-.84,.84,.71,.77,0,.09,'wood',c*.8)
    for x,k in ((-.55,'s'),(.50,'s')): g.tube([(x,.86,.08),(x,1.72,.08)],.016,'wood',WD,5);g.box(x-.10,x+.10,.80,1.06,.06,.075,'metal',GRY,.01)
    g.tube([(-.25,.9,.08),(-.25,1.8,.08)],.016,'metal',RDD,5);g.tube([(-.25,1.8,.08),(-.25,1.88,.08),(-.16,1.86,.08),(-.12,1.76,.08)],.014,'metal',DRK,4);K=G();K.lathe([(0,0),(.075,.01),(.08,.05),(.08,.38),(.05,.46),(.025,.50),(.025,.56),(0,.56)],'metal',hx('c83020'),12,k=.4);g.join(K,mv(.02,1.02,.14));g.tube([(.03,1.55,.14),(.12,1.50,.15),(.13,1.2,.16)],.012,'plain',DRK,4);K=G();K.lathe([(0,0),(.05,.02),(.13,.24),(.135,.25),(.12,.24)],'metal',c*1.1,10);g.join(K,mv(.24,1.1,.16));g.box(-.7,.7,0,.55,.02,.42,'metal',c*.92,.02);g.box(-.74,.74,.55,.60,0,.46,'metal',c*.85);return g
def windsock(h=6.,seed=0):
    g=G();g.tube([(0,0,0),(0,h,0)],.05,'metal',hx('d8d8d0'),7);g.box(-.25,.25,0,.12,-.25,.25,'conc',CON);n=7;Q=[]
    for i in range(n): t=i/(n-1);R=.34-.18*t;c=np.array([.15+2.0*t,h-.10-.42*t*t,0.]);Q.append([c+np.array([0.,R*math.sin(a),R*math.cos(a)]) for a in np.linspace(0,2*np.pi,11)])
    Q=np.array(Q)
    for i in range(n-1): g.sheet(Q[i:i+2],'cloth',hx('d8562a') if i%2==0 else hx('ece8dc'),two=True)
    g.tube([(0,h-.1+.34*math.sin(a),.34*math.cos(a)) for a in np.linspace(0,2*np.pi,12)],.02,'metal',STL,4);return g
def lbox(seed=0):
    """light at the edge of a helipad"""
    g=G();g.lathe([(.14,0),(.14,.05),(.09,.10)],'metal',YEL,10);g.lathe([(.075,.10),(.08,.18),(.05,.24),(0,.26)],'plain',hx('ffd060') if seed==0 else hx('60ff90'),10,k=-1.);return g
def snowmob(seed=0,c='b8362a'):
    """sledge with a motor, front at -z"""
    g=G();c=hx(c);D=DRK
    for s in (-1,1): g.tube([(s*.46,.05,-.2),(s*.46,.05,-1.15),(s*.46,.14,-1.42),(s*.46,.30,-1.52)],.035,'plain',D*1.3,5);g.box(*sorted((s*.40,s*.52)),.03,.06,-1.2,-.2,'plain',D);bar(g,(s*.46,.08,-.75),(s*.20,.46,-.62),.05,.05,'metal',STL)
    prism(g,[(-.05,.10),(.10,.02),(1.15,.02),(1.38,.22),(1.32,.34),(-.05,.34)],.20,'plain',D);prism(g,[(-1.22,.34),(-1.10,.56),(-.62,.80),(-.42,.84),(-.30,.62),(-.25,.34)],.40,'metal',c,k=.5);prism(g,[(-1.24,.36),(-1.0,.36),(-1.0,.52),(-1.12,.52)],.30,'plain',hx('f0ece0'),k=.9) if 0 else [disc(g,s*.18,.50,-1.165,.07,(0,.2,-1.),t=hx('f4f0e4'),ax='z',m=8) for s in (-1,1)]
    prism(g,[(-.62,.80),(-.36,1.16),(-.33,1.14),(-.42,.82)],.26,'plain',hx('56707c'),k=.9);prism(g,[(-.25,.34),(-.20,.58),(.25,.70),(1.10,.66),(1.22,.50),(1.18,.34)],.19,'cloth',D*1.3);prism(g,[(-.25,.32),(1.3,.32),(1.3,.38),(-.25,.38)],.36,'metal',c*.9);g.tube([(-.36,.95,-.30),(-.10,1.0,-.40),(.10,1.0,-.40),(.36,.95,-.30)],.018,'metal',D,5);[g.box(*sorted((s*.28,s*.42)),.92,.98,-.32,-.26,'plain',D) for s in (-1,1)];g.box(-.30,.30,.44,.60,1.22,1.50,'metal',D*1.4,.03);return g
def logs(seed=0,L=2.4,n=5):
    """fire wood in a pile"""
    g=G();r=rnd(seed)
    for k in range(n):
        m=int(L/.24)-(k%2)
        for i in range(m): x=-L/2+.24*(i+.5+.5*(k%2))+r.uniform(-.01,.01);R=.115*r.uniform(.86,1.06);K=G();K.lathe([(0,-.45),(R,-.45),(R,.45),(0,.45)],'wood',hx('8a7256')*r.uniform(.8,1.1),7);g.join(K,mv(x,.12+k*.205,r.uniform(-.03,.03),rx=math.pi/2,rz=0))
    for s in (-1,1): g.box(*sorted((s*(L/2+.02),s*(L/2+.09))),0,n*.21+.12,-.05,.05,'wood',WD*.7)
    return g
def speaker(seed=0,h=5.4):
    g=G();g.tube([(0,0,0),(0,h,0)],.06,'metal',GRY,7)
    for a in (.5,2.6): K=G();K.lathe([(.05,0),(.07,.12),(.14,.28),(.27,.42),(.28,.43),(.20,.34),(0,.2)],'metal',hx('aeb6b4'),12);g.join(K,mv(0,h-.35,0,ry=a,rx=math.pi/2-.1))
    return g

# ---------------------------------------------------------------- rooms
def scrn(g,k,x,y,w,h,z,rx=0.):
    """glowing screen in a frame, looks to +z"""
    K=G();K.box(-w/2-.03,w/2+.03,-h/2-.03,h/2+.03,-.05,.0,'plain',DRK,.012);u=atl(k);K.quad((-w/2,-h/2,.004),(w/2,-h/2,.004),(w/2,h/2,.004),(-w/2,h/2,.004),'atl',hx('ffffff'),uv=u,n=(0,0,1.),k=-1.);g.join(K,mv(x,y,z,rx=rx))
def console(seed=0,w=1.8):
    """desk of an operator: slanted keys, screens; the operator sits at +z"""
    g=G();r=rnd(seed);c=hx('8d9a92');D=hx('4a5450');prism(g,[(-.42,0),(-.42,1.28),(-.30,1.30),(-.12,.86),(.42,.72),(.42,.66),(.20,.60),(.16,0)],w/2,'metal',c,tt={0:D,5:c*.8,6:c*.7})
    for s in (-1,1): prism(g,[(-.46,0),(-.46,1.33),(-.28,1.35),(-.09,.90),(.46,.755),(.46,.62),(.24,.56),(.20,0)],s*(w/2+.045),'metal',D,w0=s*(w/2)) if s>0 else prism(g,[(-.46,0),(-.46,1.33),(-.28,1.35),(-.09,.90),(.46,.755),(.46,.62),(.24,.56),(.20,0)],-w/2,'metal',D,w0=-(w/2+.045))
    n=2 if w<2.2 else 3
    # keys on the slope from (z -.12,y .86) to (.42,.72)
    a=math.atan2(.14,.54);K=G()
    for i in range(n): x=-w/2+w*(i+.5)/n;ww=w/n*.90;uv=atl('keys');K.quad((x-ww/2,.004,.27),(x+ww/2,.004,.27),(x+ww/2,.004,-.14),(x-ww/2,.004,-.14),'atl',W,uv=uv,n=(0,1.,0))
    g.join(K,mv(0,.79,.15,rx=a));rx=-math.atan2(.18,.44)
    for i in range(n): x=-w/2+w*(i+.5)/n;scrn(g,('scr','scr2')[(i+seed)%2],x,1.085,min(.34,w/n*.5) if (i+seed)%2==0 else w/n*.62,.33,-.20,rx)
    for i in range(int(w/.12)):
        x=-w/2+.06+i*.12
        if r.random()<.6: g.box(x-.014,x+.014,1.292,1.312,-.375,-.345,'plain',hx(('ff4030','ffc040','50ff70')[r.integers(3)]),k=-1.)
    return g
def srack(seed=0,n=1):
    """racks with blinking things, front at +z"""
    g=G();r=rnd(seed);c=hx('30363a')
    for k in range(n):
        x=(k-(n-1)/2)*.66;g.box(x-.32,x+.32,0,2.05,-.42,.40,'metal',c,.015);y=.12
        while y<1.86:
            h=(.09,.13,.18,.27)[r.integers(4)];h=min(h,1.96-y);t=hx(('4a5258','5c666a','3c4448','6a7472')[r.integers(4)]);g.box(x-.27,x+.27,y,y+h-.012,.395,.415+.01*r.random(),'metal',t,.004)
            m=r.integers(2,6)
            for i in range(m): g.box(x+.23-.045*i-.010,x+.23-.045*i+.010,y+h*.5-.010,y+h*.5+.010,.42,.428,'plain',hx(('50ff70','50ff70','ffc040','ff4030','60b0ff')[r.integers(5)]),k=-1.,skip='kb')
            if h>.2: dec(g,'scr2',x-.10,y+.035,.24,h-.08,.426,hx('ffffff'))
            y+=h
    return g
def mapboard(seed=0,w=3.2,h=2.):
    """big map on a wall with its lamp"""
    g=G();g.box(-w/2-.07,w/2+.07,1.-.07,1.+h+.07,0,.05,'wood',hx('6a5238'));dec(g,'map',0,1.,w,h,.052);g.tube([(-w*.3,1+h+.07,.02),(-w*.3,1+h+.22,.12),(-w*.3,1+h+.22,.30)],.012,'metal',DRK,4);g.tube([(w*.3,1+h+.07,.02),(w*.3,1+h+.22,.12),(w*.3,1+h+.22,.30)],.012,'metal',DRK,4);g.box(-w*.42,w*.42,1+h+.18,1+h+.25,.26,.36,'metal',hx('3a4a3a'),.01);g.box(-w*.40,w*.40,1+h+.165,1+h+.182,.28,.34,'plain',hx('fff0d0'),k=-1.,skip='t');return g
def ptable(seed=0):
    """table of the staff with a map on it"""
    g=G();r=rnd(seed);t=hx('5c4632');g.box(-1.3,1.3,.74,.82,-.75,.75,'wood',t,.012);[g.box(x-.05,x+.05,0,.74,z-.05,z+.05,'wood',t*.8) for x in (-1.15,1.15) for z in (-.6,.6)];[g.box(-1.1,1.1,.62,.74,z-.02,z+.02,'wood',t*.85) for z in (-.6,.6)];dec(g,'map',.05,-.62,2.1,1.24,.823,W,'y')
    for i in range(3): x,z=r.uniform(-.8,.8),r.uniform(-.4,.4);g.lathe([(.05,.826),(.05,.86),(.02,.87),(.015,.93),(0,.94)],'plain',hx(('b8301f','2f4a8a')[i%2]),7,c=(x,z))
    g.lathe([(0,.825),(.04,.825),(.042,.92),(.034,.92),(.03,.84)],'plain',hx('e4e0d4'),9,c=(-1.05,.55));g.lathe([(.08,.824),(.08,.84),(.012,.85),(.012,1.16),(0,1.16)],'metal',DRK,9,c=(1.05,-.5));K=G();K.lathe([(.03,.10),(.13,-.04),(.12,-.04),(.02,.09)],'metal',hx('2f5a4a'),10);K.lathe([(.05,-.02),(0,-.05)],'plain',hx('ffe8b0'),8,k=-1.);g.join(K,mv(.98,1.18,-.44,rx=.3));return g
def bunk(seed=0):
    """two beds, one above the other; length along z"""
    g=G();r=rnd(seed);c=hx('66706a')
    for x in (-.44,.44):
        for z in (-.98,.98): g.tube([(x,0,z),(x,1.95,z)],.024,'metal',c,6)
    for z in (-.98,.98):
        for y in (.30,.62,1.35,1.62,1.92): g.tube([(-.44,y,z),(.44,y,z)],.016,'metal',c,4)
    for k,y in enumerate((.36,1.40)):
        for x in (-.44,.44): g.box(x-.02,x+.02,y-.04,y+.02,-.98,.98,'metal',c*.9)
        b=hx(('4a5a4a','5a5048','3e4e62')[(seed+k)%3]);x_=np.linspace(-.46,.46,7);z_=np.linspace(.96,-.96,9);P=np.array([[(x,y+.17-.03*(abs(x)>.40)+.010*math.sin(z*5+x*3+seed)-.10*(abs(x)>.45),z) for x in x_] for z in z_]);g.sheet(P,'cloth',b,uv=np.array([[(x,z) for x in x_] for z in z_]));g.box(-.43,.43,y+.01,y+.14,-.96,.96,'cloth',hx('d4d0c4'),skip='tb');g.box(-.46,.46,y+.165,y+.185,-.58,-.40,'cloth',hx('e4e4de'),skip='b');Q=np.array([[(.36*u,y+.17+.10*(1-u**4)*(1-v**4)**.6,-.77+.17*v) for u in np.linspace(-1,1,6)] for v in np.linspace(1,-1,5)]);g.sheet(Q,'cloth',hx('e8e8e2'))
    [g.tube([(.47,.36+i*.26,.45),(.47,.36+i*.26,.78)],.013,'metal',c,4) for i in range(1,5)];[g.tube([(.47,.30,z),(.47,1.72,z)],.016,'metal',c,4) for z in (.45,.78)];return g
def nstand(seed=0):
    """small chest by the bed"""
    g=G();t=hx('8a7050')*1.25;[g.box(x-.02,x+.02,0,.06,z-.02,z+.02,'wood',t*.7,skip='tb') for x in (-.21,.21) for z in (-.17,.17)];g.box(-.24,.24,.06,.62,-.20,.20,'wood',t,.01);g.box(-.26,.26,.62,.65,-.22,.22,'wood',t*1.1);g.box(-.20,.20,.40,.58,.20,.212,'wood',t*1.1);g.box(-.20,.20,.10,.37,.20,.212,'wood',t*1.1);[g.box(-.03,.03,y,y+.015,.212,.232,'metal',GAL) for y in (.48,.30)];g.lathe([(0,.65),(.035,.65),(.036,.73),(.03,.73),(.026,.66)],'plain',hx('c8d0d4'),8,c=(.12,.02));g.box(-.16,.0,.65,.69,-.10,.10,'plain',hx('6a2f28'));return g
def stove(seed=0,h=3.6):
    """iron stove with its pipe"""
    g=G();c=hx('34363a');[g.box(x-.03,x+.03,0,.16,z-.03,z+.03,'metal',c) for x in (-.20,.20) for z in (-.20,.20)];g.lathe([(.0,.14),(.27,.14),(.31,.20),(.33,.42),(.31,.70),(.26,.92),(.29,.95),(.29,.99),(0,1.0)],'metal',c,14);g.box(-.13,.13,.30,.56,.27,.345,'metal',c*1.3,.01);g.box(-.09,.09,.34,.40,.345,.352,'plain',hx('ff8a30'),k=-1.);g.tube([(0,.98,-.12),(0,h-.4,-.12),(0,h,-.12)],.075,'metal',c*1.2,9);[g.lathe([(.075,y),(.088,y),(.088,y+.05),(.075,y+.05)],'metal',c*1.4,9,c=(0,-.12)) for y in (1.6,2.4)];g.box(-.55,.55,0,.03,-.5,.62,'metal',c*1.1);return g
def engst(seed=0):
    """engine of a plane on a carriage, along z"""
    g=G();c=hx('9aa0a0');K=G();K.lathe([(.10,-1.55),(.42,-1.55),(.50,-1.45),(.50,-.95),(.42,-.85),(.44,-.2),(.40,-.1),(.46,.0),(.48,.7),(.40,.95),(.36,1.35),(.30,1.45),(.26,1.40),(.2,1.0)],'metal',c,18,k=.25);K.lathe([(.0,-1.75),(.12,-1.60),(.14,-1.50)],'metal',GRD,12);g.join(K,mv(0,1.12,0,rx=math.pi/2))
    for i in range(14): a=2*math.pi*i/14;d=np.array([math.cos(a),math.sin(a),0]);e=np.array([-d[1],d[0],0]);g.quad(*[np.array([0,1.12,-1.50])+q for q in (d*.12-e*.03,d*.47-e*.05+[0,0,.05],d*.47+e*.05,d*.12+e*.03)],'metal',GRD*1.3,n=(0,0,-1.))
    r=rnd(seed)
    for i in range(12): a=r.uniform(-.6,3.7);z=r.uniform(-.8,.5);L_=r.uniform(.3,.8);R=.47;g.tube([(R*math.cos(a),1.12+R*math.sin(a),z),(R*1.06*math.cos(a+.1),1.12+R*1.06*math.sin(a+.1),z+L_/2),(R*math.cos(a+.25),1.12+R*math.sin(a+.25),z+L_)],.022,'metal',hx(('b8862a','6a6a66','8a4a34')[i%3]),4)
    for i in range(5): a=r.uniform(-.4,3.5);g.join((lambda B:(B.box(-.10,.10,.42,.58,-.13,.13,'metal',hx('5a6a5c'),.02),B)[1])(G()),mv(0,1.12,-.55+.3*i,rz=a-math.pi/2))
    Y=hx('d8a62a')
    for z in (-1.1,.95): [bar(g,(s*.62,.30,z),(s*.30,.80,z),.07,.07,'metal',Y) for s in (-1,1)];bar(g,(-.70,.30,z),(.70,.30,z),.08,.10,'metal',Y)
    for s in (-1,1): bar(g,(s*.62,.30,-1.35),(s*.62,.30,1.25),.08,.10,'metal',Y);[g.join(rwheel(.15,.08),mv(s*.70,.15,z,ry=0 if s>0 else math.pi)) for z in (-1.15,1.05)]
    return g
def toolcart(seed=0,c='a8302a'):
    g=G();c=hx(c);[g.join(rwheel(.07,.04),mv(s*.36,.07,z,ry=0 if s>0 else math.pi)) for s in (-1,1) for z in (-.2,.2)];g.box(-.40,.40,.14,.94,-.25,.25,'metal',c,.015);y=.18
    for h in (.20,.16,.12,.10,.10): g.box(-.36,.36,y,y+h-.02,.25,.262,'metal',c*1.12);g.box(-.22,.22,y+h-.055,y+h-.04,.262,.285,'metal',GAL);y+=h
    g.box(-.42,.42,.94,.97,-.27,.27,'plain',DRK);g.box(-.42,.42,.97,1.02,-.27,-.25,'plain',DRK);r=rnd(seed);[g.box(x,x+.05,.97,1.0,z,z+.22,'metal',GAL*r.uniform(.6,1.)) for x,z in ((-.3,-.1),(-.15,-.05),(.0,-.12),(.2,-.02))];g.tube([(.42,.80,-.2),(.52,.86,-.2),(.52,.86,.2),(.42,.80,.2)],.014,'metal',GAL,4);return g
def workb(seed=0,w=2.4):
    """bench with a vice and boxes"""
    g=G();r=rnd(seed);t=hx('6a5844');g.box(-w/2,w/2,.80,.88,-.38,.38,'wood',t,.01);[g.box(x-.04,x+.04,0,.80,z-.04,z+.04,'metal',GRD) for x in (-w/2+.1,w/2-.1) for z in (-.3,.3)];g.box(-w/2+.1,w/2-.1,.22,.26,-.34,.34,'metal',GRD);g.box(w*.1,w/2-.1,.36,.78,-.30,.34,'metal',hx('4a6070'),.01);g.box(w*.14,w/2-.14,.60,.74,.34,.35,'metal',hx('5a7284'));g.box(w*.14,w/2-.14,.40,.56,.34,.35,'metal',hx('5a7284'))
    x=-w*.36;g.box(x-.07,x+.07,.88,.98,.05,.35,'metal',hx('34566e'),.01);g.box(x-.09,x+.09,.98,1.08,.02,.10,'metal',hx('34566e'));g.box(x-.09,x+.09,.98,1.08,.24,.32,'metal',hx('34566e'));g.tube([(x-.12,1.0,.42),(x+.12,1.0,.42)],.010,'metal',GAL,4);g.tube([(x,1.0,.32),(x,1.0,.42)],.016,'metal',GAL,5)
    g.box(-w/2,w/2,1.0,1.9,-.40,-.375,'pwood',hx('9a8a70'))
    for i in range(9): x=-w/2+.2+i*(w-.4)/8+r.uniform(-.04,.04);h=r.uniform(.18,.42);g.box(x-.018,x+.018,1.80-h,1.80,-.375,-.355,'metal',hx(('8a9296','b8402a','c8a030','54626a')[r.integers(4)]));g.box(x-.035,x+.035,1.80-h-.05,1.80-h,-.375,-.35,'metal',GAL*.8)
    for i in range(3): x=.1+i*.32;g.box(x-.12,x+.12,.88,1.02,-.26,-.04,'plain',hx(('b8402a','3a6a9a','c8a030')[i]),.01)
    return g
def blast(w=4.4,h=4.6,seed=0,c='6a7468'):
    """steel leaf of a bunker, stands beside its opening; looks to +z"""
    g=G();c=hx(c);g.box(-w/2,w/2,.10,h,-.18,.18,'metal',c,.05);n=max(2,int(round(w/1.1)));m=3
    for i in range(n+1): x=-w/2+.12+(w-.24)*i/n;g.box(x-.09,x+.09,.18,h-.08,.18,.30,'metal',c*1.06,.02)
    for j in range(m+1): y=.22+(h-.42)*j/m;g.box(-w/2+.05,w/2-.05,y-.08,y+.08,.18,.27,'metal',c*1.04,.02)
    for s in (-1,1): dec(g,'haz',s*w*.25,.12,w*.48,.32,.309,W)
    g.lathe([(0,0)],'metal',c,3) if 0 else None
    for x in (-w*.3,w*.3): K=G();K.lathe([(0,-.09),(.20,-.09),(.20,.09),(0,.09)],'metal',GRD,12);g.join(K,mv(x,.20,.0,rx=0,rz=math.pi/2)) if 0 else None
    K=G();K.tube([(.30*math.cos(a),.30*math.sin(a),.44) for a in np.linspace(0,2*np.pi,17)],.028,'metal',hx('b8301f'),5);[K.tube([(0,0,.44),(.30*math.cos(a),.30*math.sin(a),.44)],.018,'metal',hx('b8301f'),4) for a in (0,2.09,4.19)];K.tube([(0,0,.2),(0,0,.46)],.05,'metal',GRD,7);g.join(K,mv(-w*.22 if w>2 else 0,h*.40,0));g.box(-w/2-.1,w/2+.1,h,h+.22,-.10,.10,'metal',GRD);return g
def duct(L=4.,seed=0,s=.62):
    """square pipe of the air, along x, hangs from y=0"""
    g=G();c=hx('aab2b4');n=max(1,int(round(L/1.25)));g.box(-L/2,L/2,-s-.18,-.18,-s/2,s/2,'metal',c,skip='lr');[g.box(x-.03,x+.03,-s-.21,-.15,-s/2-.03,s/2+.03,'metal',c*.9) for x in np.linspace(-L/2+.03,L/2-.03,n+1)]
    for x in np.linspace(-L/2+.6,L/2-.6,max(2,n//2+1)): [g.tube([(x,0,z),(x,-s-.2,z)],.012,'metal',GRD,3) for z in (-s/2-.06,s/2+.06)];g.box(x-.03,x+.03,-s-.235,-s-.205,-s/2-.1,s/2+.1,'metal',GRD)
    g.box(-.35,.35,-s-.20,-s-.16,-.22,.22,'metal',c*.6);[g.box(-.32,.32,-s-.215,-s-.20,-.2+i*.08,-.17+i*.08,'metal',c*1.1) for i in range(6)];return g
def ctray(L=4.,seed=0,y=.0):
    """cables on a shelf along a wall, along x, wall at z=0"""
    g=G();r=rnd(seed);g.box(-L/2,L/2,-.02,0,.04,.40,'plate',GAL*.8);[g.box(x-.02,x+.02,-.14,-.02,0,.42,'metal',GRD) for x in np.linspace(-L/2+.3,L/2-.3,max(2,int(L/1.3)))]
    for i in range(6): z=.08+i*.055;c=hx(('26282a','26282a','b8301f','2f5a8a','c8a030','8a9296')[i]);g.tube([(x,.035+.012*math.sin(x*3+i),z+.012*math.sin(x*2.1+i*2)) for x in np.linspace(-L/2,L/2,max(3,int(L/.8)))],.026,'plain',c,5)
    return g
