"""village on stilts, camp of the explorers, broken edges and niches of the ruined walls"""
from kitu import *
from kit2 import tri_uv
THT,BAM,LOG,ROP=hx('e2d2a4'),hx('c9b878'),hx('a98e6c'),hx('b39a6a')
def tb(g,a,b,r,l='wood',t=LOG,n=6,r1=None): g.tube([a,b],[r,r if r1 is None else r1],l,t,n)
# ---------------------------------------------------------------- walls
def capr(L=3.,seed=0,h=.62,d=.60,keep=.82,thin=0):
    """what is left of the upper rows of a wall; y=0 the top of the wall, z=0 its face; runs of one, two or no rows"""
    g=G();r=rnd(seed+400);n=max(2,round(L/.25));K=[];k=1+int(r.random()<.5)
    for i in range(n):
        if i%4==0 and r.random()<.62: k+=1 if r.random()<.5 else -1;k=min(2,max(0 if r.random()>keep else 1,k))
        K.append(k)
    if not any(K): K[0:n//2]=[1]*(n//2)
    a=d*(.96 if thin else .92)
    for j,H in enumerate((h*.56,h*.50)):
        y0=-.05 if j==0 else h*.555;i=0
        while i<n:
            if K[i]<=j: i+=1;continue
            m=i
            while m<n and K[m]>j: m+=1
            x,x1=-L/2+L*i/n,-L/2+L*m/n
            while x<x1-.02:
                b=min(.5+.55*r.random(),x1-x);b=x1-x if x1-x-b<.32 else b;t=MOS*(.82+.26*r.random());e=.04-.06*r.random();z=.10*r.random()*(j>0)
                g.box(x+.005,x+b-.005,y0,y0+H*(1.02+.10*r.random())+(.05 if j==0 else 0),-a+(e if thin else .10*r.random())+z,e-z,'relief' if j and r.random()<.25 else 'moss',t,.03 if K[min(n-1,int((x+b/2+L/2)/L*n))]==j+1 else 0.,skip='b',uo=r.random(2)*3);x+=b
            i=m
    return mossy(g,1.,.4,.9,seed,low=0)
def fmini(seed=0,n=420):
    """small seated figure for a niche, .95 m high, looks to +z"""
    def f(P):
        Q=mir(P);d=bx_(P,(0,.42,0),(.17,.20,.11),.08);d=U_(d,cap_(Q,(.10,.18,.06),(.24,.12,.16),.075),.04);d=U_(d,cap_(Q,(.24,.12,.16),(.05,.08,.22),.06),.03);d=U_(d,cap_(Q,(.18,.52,.02),(.22,.34,.10),.05),.03);d=U_(d,cap_(Q,(.22,.34,.10),(.05,.32,.17),.045),.02)
        d=U_(d,bx_(P,(0,.72,.02),(.115,.12,.11),.06),.03);d=U_(d,bx_(P,(0,.73,.14),(.022,.05,.03),.015),.01);d=U_(d,bx_(P,(0,.87,.01),(.19,.045,.13),.03),.02);d=U_(d,bx_(P,(0,.95,.0),(.12,.05,.09),.03),.02);d=U_(d,sph(Q,(.135,.70,.02),.045),.01);d=S_(d,sph(Q,(.048,.735,.135),.022),.01);return U_(d,bx_(P,(0,.03,.04),(.28,.04,.22),.02),.02)+wear(P,seed+9,.005,4.)
    return mossy(sculpt(f,(-.32,0,-.20),(.32,1.02,.30),.021,n,'moss',MOS),.6,.5,.92,seed,low=.2)
def nich(seed=0,w=1.,h=1.42,d=.42,fig=1):
    """recess with a frame and a figure; opening w×h from y=0, deep to −d"""
    g=G();a=w/2;c=MOS*.72;g.quad((-a,0,-d),(a,0,-d),(a,h,-d),(-a,h,-d),'moss',c*.86);g.quad((-a,0,0),(a,0,0),(a,0,-d),(-a,0,-d),'moss',c*1.1,n=(0,1,0));g.quad((-a,h,-d),(a,h,-d),(a,h,0),(-a,h,0),'moss',c*.7,n=(0,-1,0));g.quad((-a,0,0),(-a,0,-d),(-a,h,-d),(-a,h,0),'moss',c,n=(1,0,0));g.quad((a,0,-d),(a,0,0),(a,h,0),(a,h,-d),'moss',c,n=(-1,0,0))
    g.box(-a-.20,-a,-.02,h,-.03,.07,'moss',MOS,.022,skip='k');g.box(a,a+.20,-.02,h,-.03,.07,'moss',MOS*.96,.022,skip='k');g.box(-a-.28,a+.28,h,h+.22,-.03,.10,'relief',REL,.02,skip='k');g.box(-a-.28,a+.28,-.18,-.02,-.03,.12,'moss',MOS*1.03,.02,skip='k')
    if fig: g.join(fmini(seed),mv(0,.0,-d*.50,s=1.12))
    else:
        q=G();q.lathe([(0,0),(.13,.0),(.24,.16),(.25,.30),(.15,.46),(.12,.52),(.17,.58),(.13,.58),(.10,.50),(0,.40,hx('3a2c20'))],'plain',hx('a8603a')*(.8+.3*rnd(seed).random()),12);g.join(q,mv(.04,0,-d*.5))
    return mossy(g,.7,.5,.92,seed)
def slitw(seed=0,w=.42,h=1.15,d=.34):
    """narrow opening with a stone frame, dark behind"""
    g=G();a=w/2;c=MOS*.6
    g.quad((-a,0,-d),(a,0,-d),(a,h,-d),(-a,h,-d),'plain',hx('14150f'));g.quad((-a,0,0),(a,0,0),(a,0,-d),(-a,0,-d),'moss',c*1.2,n=(0,1,0));g.quad((-a,h,-d),(a,h,-d),(a,h,0),(-a,h,0),'moss',c*.6,n=(0,-1,0));g.quad((-a,0,0),(-a,0,-d),(-a,h,-d),(-a,h,0),'moss',c,n=(1,0,0));g.quad((a,0,-d),(a,0,0),(a,h,0),(a,h,-d),'moss',c,n=(-1,0,0))
    g.box(-a-.17,-a,-.02,h,-.03,.06,'moss',MOS,.02,skip='k');g.box(a,a+.17,-.02,h,-.03,.06,'moss',MOS*.95,.02,skip='k');g.box(-a-.24,a+.24,h,h+.20,-.03,.08,'moss',MOS*1.02,.02,skip='k');g.box(-a-.22,a+.22,-.15,-.02,-.03,.10,'moss',MOS,.02,skip='k');return mossy(g,.7,.5,.92,seed)
def shield(R=.62,seed=0):
    """round carved stone with a hole, on a wall, looks to +z"""
    g=G();q=G();q.lathe([(R,0),(R,.10),(R*.94,.15),(R*.80,.15),(R*.76,.10),(R*.50,.10),(R*.46,.15),(R*.36,.15),(R*.33,.06),(0,.06)],'moss',MOS*1.02,20);g.join(q,mv(0,0,-.01,rx=math.pi/2))
    for i in range(8): a=i*.785+.39;q=G();q.box(-.055,.055,-.055,.055,.08,.155,'moss',MOS*1.08,.015,skip='k');g.join(q,mv(math.cos(a)*R*.63,math.sin(a)*R*.63,0,rz=a))
    return mossy(g,.5,.5,.95,seed)
def ringst(seed=0,R=.52):
    """ring of the ball game that sticks out of the wall (z=0)"""
    g=G();q=G();n=18;L=[(R*.46,-.13),(R*.95,-.13),(R,-.08),(R,.08),(R*.95,.13),(R*.46,.13),(R*.42,.08),(R*.42,-.08),(R*.46,-.13)];q.lathe([(a,b) for a,b in L],'moss',MOS*1.04,n);g.join(q,mv(0,0,R+.10,rz=math.pi/2));g.box(-.14,.14,-.16,.16,-.05,.24,'moss',MOS*.95,.02,skip='k')
    for i in range(10): a=i*.628;q=G();q.box(-.045,.045,-.04,.04,.11,.155,'moss',MOS*1.1,.012,skip='k');[g.join(q,mv(sg*.0,R*.72*math.sin(a),R+.10+R*.72*math.cos(a),ry=sg*math.pi/2)) for sg in (1,-1)]
    return mossy(g,.6,.5,.95,seed)
# ---------------------------------------------------------------- village
def throof(w=5.,d=4.,h=2.,ov=.55,seed=0,hip=.0,l='thatch',t=THT):
    """roof of dry leaves, ridge along x; y=0 the top of the walls, w×d the house, ov = how far it hangs over"""
    g=G();r=rnd(seed+30);W2,D2=w/2+ov,d/2+ov;s=h/(d/2);y0=-ov*s;K=3;N=np.array([0,D2,h-y0]);N=N/np.linalg.norm(N);e=.17
    for sg in (1,-1):
        for k in range(K):
            a,b=k/K,(k+1)/K+.05*(k<K-1);z0,z1=D2*(1-a),D2*(1-b);ya,yb_=y0+(h-y0)*a,y0+(h-y0)*b;xa,xb=W2-hip*a*w*.5,W2-hip*b*w*.5;o=.05+.05*(k==0);tt=np.asarray(t)*(.90+.05*k+.06*r.random());P=[(-xa,ya+e*N[1]+o,sg*(z0+e*N[2])),(xa,ya+e*N[1]+o,sg*(z0+e*N[2])),(xb,yb_+e*N[1],sg*(z1+e*N[2])),(-xb,yb_+e*N[1],sg*(z1+e*N[2]))];L=math.hypot(z0-z1,yb_-ya)
            m=max(2,round(2*W2/1.3));X=np.linspace(0,1,m+1);j=(r.random(m+1)-.5)*.07;Q=np.array([[np.array(P[0])*(1-x)+np.array(P[1])*x+[0,j[i],0] for i,x in enumerate(X)],[np.array(P[3])*(1-x)+np.array(P[2])*x for x in X]]);uv=np.array([[(x*2*W2,0+k*.9) for x in X],[(x*2*W2,L+k*.9) for x in X]]);g.sheet(Q,l,tt,uv=uv,flip=sg<0)
            if k: # thick edge of the row
                Q2=np.stack([Q[0]-N*[1,1,sg]*(.09),Q[0]]);g.sheet(Q2,l,tt*.55,uv=np.stack([np.c_[X*2*W2,np.zeros(m+1)],np.c_[X*2*W2,np.full(m+1,.1)]]),flip=sg<0)
        # lower edge with a fringe, under side
        P0=np.array([(-W2,y0+e*N[1]+.10,sg*(D2+e*N[2])),(W2,y0+e*N[1]+.10,sg*(D2+e*N[2]))]);B0=np.array([(-W2,y0-.02,sg*(D2-.02)),(W2,y0-.02,sg*(D2-.02))]);g.quad(*(([B0[0],B0[1],P0[1],P0[0]]) if sg>0 else ([B0[1],B0[0],P0[0],P0[1]])),l,np.asarray(t)*.62,uv=[(0,0),(2*W2,0),(2*W2,.22),(0,.22)])
        n=max(1,round(2*W2/1.5));u=atl('fring')
        for i in range(n):
            x0,x1=-W2+2*W2*i/n-.02,-W2+2*W2*(i+1)/n+.02;z=sg*(D2+e*N[2]*.75);
            for q in (1,-1): V=[(x0,y0-.30,z+.03*sg),(x1,y0-.30,z+.03*sg),(x1,y0+.13,z),(x0,y0+.13,z)];V=V if q*sg>0 else [V[1],V[0],V[3],V[2]];g.quad(*V,'atl',W*(.92 if q>0 else .55),uv=u if q>0 else u[[1,0,3,2]],n=(0,.3,.95*sg*q),k=2.)
        V=[(-W2,y0,sg*D2),(W2,y0,sg*D2),(W2-hip*w*.5,h,0),(-W2+hip*w*.5,h,0)];V=V if sg<0 else [V[1],V[0],V[3],V[2]];g.quad(*V,l,np.asarray(t)*.42,uv=[(0,0),(2*W2,0),(2*W2,3),(0,3)])
    for sg in (1,-1):
        # ends of the roof
        x=sg*W2;xh=sg*(W2-hip*w*.5);A,B,C=(x,y0,D2),(x,y0,-D2),(xh,h,0);O=np.array([0,e*N[1],0]);q=e*N[2]
        if hip<.05:
            for s2 in (1,-1): V=[(x,y0-.02,s2*(D2-.02)),(x,y0+e*N[1]+.06,s2*(D2+q)),(x,h+e*N[1],s2*q*.2),(x,h,0)];V=V if s2*sg<0 else V[::-1];g.quad(*V,l,np.asarray(t)*.72,uv=[(0,0),(0,.2),(2.4,.2),(2.4,0)],n=(sg,0,0))
            V=[(sg*(w/2),0.,d/2),(sg*(w/2),0.,-d/2),(sg*(w/2),h-.02,0)];V=V if sg>0 else V[::-1];g.add(V,np.tile([sg,0,0],(3,1)),[(v[2],v[1]) for v in V],[(0,1,2)],l,np.asarray(t)*.80);V=[(v[0]-sg*.03,v[1],v[2]) for v in V[::-1]];g.add(V,np.tile([-sg,0,0],(3,1)),[(v[2],v[1]) for v in V],[(0,1,2)],l,np.asarray(t)*.50)
        else: V=[(x,y0+e*.8,D2+q*.6),(x,y0+e*.8,-D2-q*.6),(xh,h+e*N[1],0)];V=V if sg>0 else V[::-1];n=np.cross(np.array(V[1])-V[0],np.array(V[2])-V[0]);n/=np.linalg.norm(n);g.add(V,np.tile(n,(3,1)),[(v[2],v[1]*1.2) for v in V],[(0,1,2)],l,np.asarray(t)*.92)
    # ridge: a bundle with crossed sticks
    L=W2-hip*w*.5;g.tube([(-L-.10,h+.20,0),(0,h+.17,0),(L+.10,h+.20,0)],.17,l,np.asarray(t)*.86,7)
    for i in range(max(2,round(L*2/1.1))):
        x=-L+.3+(2*L-.6)*i/max(1,round(L*2/1.1)-1)
        for sg in (1,-1): tb(g,(x,h+.62,-sg*.26),(x+.04,h-.42,sg*.62),.028,'wood',LOG*.8,4)
    g.fin();return g
def pole(h=3.,R=.085,seed=0,t=LOG,tie=1):
    """round post, a bit crooked, tied with rope"""
    g=G();r=rnd(seed+7);a=(r.random(2)-.5)*.05;g.tube([(0,-.3,0),(a[0],h*.5,a[1]),(0,h,0)],[R*1.08,R,R*.92],'wood',np.asarray(t)*(.86+.22*r.random()),7)
    if tie: g.lathe([(R*1.16,h-.34),(R*1.22,h-.30),(R*1.22,h-.20),(R*1.16,h-.16)],'wood',ROP,7)
    return g
def balk(L=3.,R=.07,seed=0,t=LOG): g=G();g.tube([(-L/2,0,0),(0,-.01,0),(L/2,0,0)],R,'wood',np.asarray(t)*(.86+.2*rnd(seed).random()),6);return g
def railv(L=2.4,h=.95,seed=0):
    """railing of sticks tied with rope, along x"""
    g=G();r=rnd(seed+3);n=max(1,round(L/1.2))
    for i in range(n+1): x=-L/2+L*i/n;x=min(max(x,-L/2+.05),L/2-.05);g.tube([(x,-.12,0),(x+(r.random()-.5)*.04,h+.05,0)],[.042,.036],'wood',LOG*(.85+.2*r.random()),5)
    for y,R in ((h,.034),(h*.52,.026)): g.tube([(-L/2-.10,y+(r.random()-.5)*.05,.03),(0,y+(r.random()-.5)*.05,.03),(L/2+.10,y+(r.random()-.5)*.05,.03)],R,'wood',BAM*(.8+.2*r.random()),5)
    for i in range(n): x0,x1=-L/2+L*i/n,-L/2+L*(i+1)/n;tb(g,(x0+.05,.06 if i%2 else h*.95,.0),(x1-.05,h*.95 if i%2 else .06,.0),.02,'wood',BAM*.8,4)
    return g
def bridg(L=6.,w=1.3,h=1.,seed=0,sag=.0):
    """rope bridge along x: boards with gaps over y=0, ropes at the sides"""
    g=G();r=rnd(seed+11);x=-L/2;f=lambda x:-sag*(1-(2*x/L)**2)
    while x<L/2-.05:
        b=.17+.06*r.random();
        if r.random()<.95: q=G();q.box(-b/2,b/2,-.05,0,-w/2-.10*r.random(),w/2+.10*r.random(),'wood',LOG*(.80+.36*r.random()),.0,skip='',grain='z' if 0 else None);g.join(q,mv(x+b/2,f(x+b/2)+.004+.012*r.random(),0,ry=(r.random()-.5)*.07,rz=(r.random()-.5)*.03))
        x+=b+.022
    X=np.linspace(-L/2,L/2,7)
    for sg in (1,-1):
        z=sg*(w/2+.09);g.tube([(q,h+f(q)*1.+.10*(2*q/L)**2-.05,z) for q in X],.022,'wood',ROP,5);g.tube([(q,f(q)-.06,z*.93) for q in X],.024,'wood',ROP*.8,4)
        for q in np.linspace(-L/2+.25,L/2-.25,max(3,round(L/.62))): tb(g,(q,f(q)-.05,z*.95),(q+(r.random()-.5)*.1,h+f(q)+.10*(2*q/L)**2-.05,z),.010,'wood',ROP*.9,3)
    return g
def canoe(seed=0,L=4.6,c='c49a6c'):
    """boat cut from one trunk, along z"""
    g=G();r=rnd(seed+2);t=np.linspace(-1,1,9);o=[];i_=[]
    for q in t:
        w=.42*(1-abs(q)**3.2)+.015;b=.30*(1-abs(q)**4.)+.01;y1=.46+.20*abs(q)**3;y0=.0+.26*abs(q)**4;z=q*L/2;o.append([(-w,y1,z),(-w*.96,y1*.55+y0*.45,z),(-b*.7,y0+.03,z),(0,y0,z),(b*.7,y0+.03,z),(w*.96,y1*.55+y0*.45,z),(w,y1,z)]);k=.86 if abs(q)<.95 else .2;zz=z*.955;i_.append([(w*k,y1,zz),(w*k*.9,y1*.55+y0*.45+.03,zz),(b*.55,y0+.10,zz),(0,y0+.09,zz),(-b*.55,y0+.10,zz),(-w*k*.9,y1*.55+y0*.45+.03,zz),(-w*k,y1,zz)])
    c=hx(c);g.sheet(np.array(o),'wood',c,flip=False);g.sheet(np.array(i_),'wood',c*.66,flip=False);O,I=np.array(o),np.array(i_)
    for a,b in ((O[:,0],I[:,6]),(I[:,0],O[:,6])): g.sheet(np.stack([a,b],1),'wood',c*1.12,flip=True)
    for z in (-L*.22,L*.20): g.box(-.36,.36,.34,.38,z-.10,z+.10,'wood',c*1.05,.008)
    for k in range(1+seed%2): q=G();tb(q,(0,0,-.75),(0,0,.45),.02,'wood',BAM,5);q.box(-.07,.07,-.012,.012,.42,.85,'wood',BAM*.9,.008);g.join(q,mv(.12-.22*k,.42,.2,ry=.25+.3*k,rx=.06))
    return g
def totem(seed=0,h=3.3):
    """carved painted post: faces one above another, wings; looks to +z"""
    def f(P):
        Q=mir(P);d=cyl_(P,(0,h/2,0),.245,h/2,1,.04)
        for i,y in enumerate((.55,1.45,2.35)):
            d=U_(d,ell(P,(0,y+.05,.10),(.285,.40,.24)),.05);d=U_(d,bx_(P,(0,y+.02,.33),(.055,.13,.06),.03),.03);d=S_(d,ell(Q,(.115,y+.17,.33),(.060,.045,.05)),.02);d=U_(d,sph(Q,(.115,y+.17,.295),.032),.01);d=U_(d,cap_(Q,(.03,y+.285,.30),(.20,y+.25,.25),.032),.02);d=S_(d,bx_(P,(0,y-.17,.31),(.13,.042,.08),.02),.015);d=S_(d,cyl_(P,(0,y-.38,0),.40,.03,1,.01)*-1*-1 if 0 else bx_(P,(0,y-.40,0),(.4,.018,.4),.01),.02)
            if i==1: d=U_(d,cap_(P,(0,y+.02,.36),(0,y-.08,.60),.075,.02),.02)
        d=U_(d,cap_(Q,(.20,2.30,0),(.78,2.62,-.02),.10,.05),.04);d=U_(d,cap_(Q,(.20,2.18,0),(.66,2.32,-.02),.09,.04),.03);return U_(d,cap_(Q,(.12,h-.10,.05),(.20,h+.18,.05),.07,.03),.03)+wear(P,seed+61,.004,4.)
    g=sculpt(f,(-.90,-.02,-.32),(.90,h+.24,.66),.026,900,'wood',W);g.fin();y=g.V[:,1];r=rnd(seed);C=[hx(k) for k in (('b0432c','d8c9a0','3a6a66'),('c98a34','3a5a78','b0432c'),('3f6a4a','c9a24a','8a3426'))[seed%3]];T=np.array([C[0 if k<1. else 1 if k<1.92 else 2] for k in y]);w=.5+.5*np.sin(y*21.+np.abs(g.V[:,0])*9);wd=hx('9a8060');b=np.clip(.25+.35*w+.25*(np.abs((y-.1)%.9-.45)>.38),0,.85)[:,None];g.T=(T*(1-b)+wd*b)*(g.T.mean(1,keepdims=True))*1.35;return g
def fishr(seed=0,L=2.4):
    """rack with fish that dries"""
    g=G();r=rnd(seed+5)
    for sg in (-1,1):
        for q in (-1,1): tb(g,(sg*L/2,0,q*.42),(sg*(L/2-.02),1.95,-q*.10),.032,'wood',LOG*.9,5)
    for y,z in ((1.72,0),(1.25,.16),(1.25,-.16)): tb(g,(-L/2-.15,y,z),(L/2+.15,y,z),.022,'wood',BAM*.85,5)
    for y,z,n in ((1.72,0,8),(1.25,.16,7),(1.25,-.16,7)):
        for i in range(n):
            if r.random()<.18: continue
            x=-L/2+.18+(L-.36)*i/(n-1);s=.8+.4*r.random();q=G();c=mix_(hx('b89a78'),hx('8a8f8c'),r.random());q.tube([(0,0,0),(0,-.10*s,0),(0,-.24*s,0),(0,-.33*s,0),(0,-.40*s,0)],[.008,.045*s,.050*s,.018*s,.055*s],'plain',c,5);q.fin();q.V[:,2]*=.45;g.join(q,mv(x,y-.03,z,ry=(r.random()-.5)*1.2))
    return g
def hamm(L=2.7,seed=0):
    """hammock between two hooks at ±L/2, y=0 the hooks"""
    g=G();n=9;c=[hx(k) for k in (('b0432c','e2cfa0'),('2f7070','e2cfa0'),('c08a34','7a3426'))[seed%3]];t=np.linspace(-1,1,n);P=[]
    for q in t: w=.10+.42*(1-q*q)**.5;y=-.78*(1-q*q)-.06;P.append([(q*L*.40,y+.26*(k*k)*(1-q*q)**.5,k*w) for k in (-1,-.5,0,.5,1)])
    P=np.array(P)
    for i in range(n-1): g.sheet(P[i:i+2],'cloth',c[i%2],two=True)
    for sg in (-1,1):
        for k in (0,2,4): e=P[0 if sg<0 else -1][k];tb(g,tuple(e),(sg*L/2,0,0),.008,'wood',ROP,3)
    g.fin();return g
def cfire(seed=0,fire=1,pot=1):
    """fire with stones round it, a pot on three sticks"""
    g=G();r=rnd(seed+15)
    for i in range(9): a=i*.698+r.random()*.2;g.join(rockm(.13+.05*r.random(),seed*3+i,(1,.75,1),'moss',MOS*.8,60),mv(.48*math.cos(a),-.02,.48*math.sin(a))) if i%2==0 else blk(g,.48*math.cos(a)-.11,.48*math.cos(a)+.11,0,.15+.05*r.random(),.48*math.sin(a)-.10,.48*math.sin(a)+.10,'moss',MOS*.78,.03,seed+i,'b',.6)
    g.lathe([(.40,.015),(0,.05)],'plain',hx('2c2622'),12)
    for i in range(5): a=i*1.257+.3;tb(g,(.36*math.cos(a),.05,.36*math.sin(a)),(-.02*math.cos(a),.24,-.02*math.sin(a)),.042,'wood',hx('5a4636'),6,.03)
    if pot:
        for i in range(3): a=i*2.094+.5;tb(g,(.78*math.cos(a),0,.78*math.sin(a)),(-.05*math.cos(a),1.62,-.05*math.sin(a)),.024,'wood',LOG*.8,5)
        tb(g,(0,1.52,0),(0,.96,0),.008,'metal',hx('3a3a3a'),3);q=G();q.lathe([(0,.60),(.13,.60),(.20,.68),(.21,.80),(.18,.92),(.20,.95),(.17,.95),(.16,.90),(0,.88,hx('5a4028'))],'plain',hx('2e2c2a'),12);g.join(q)
    if fire: g.join(flames(.22,.55,seed,6),mv(0,.08,0));return alive(g)
    return g
def torchp(h=1.95,seed=0):
    """torch on a stick in the ground"""
    g=G();r=rnd(seed);g.tube([(0,-.2,0),(.02,h*.55,0),(0,h,0)],[.030,.026,.030],'wood',LOG*.85,6);g.lathe([(.032,h-.16),(.055,h-.12),(.070,h+.02),(.062,h+.10),(0,h+.12)],'wood',hx('6a5236'),8);g.lathe([(.060,h-.05),(.066,h-.03),(.066,h),(.060,h+.02)],'wood',ROP,8);g.join(flames(.075,.42,seed,3,1),mv(0,h+.06,0));return alive(g)
def torchw(seed=0):
    """torch in a stone holder on a wall, z=0 the wall, y=0 the holder"""
    g=G();g.box(-.10,.10,-.14,.14,-.02,.10,'moss',MOS*.9,.02,skip='k');g.box(-.05,.05,-.06,.02,.08,.26,'moss',MOS*.9);tb(g,(0,-.32,.16),(0,.34,.30),.028,'wood',LOG*.8,5);q=G();q.lathe([(.032,0),(.062,.05),(.070,.16),(.055,.22),(0,.24)],'wood',hx('6a5236'),8);g.join(q,mv(0,.26,.285,rx=.2));g.join(flames(.075,.40,seed,3,1),mv(0,.42,.33));return alive(g)
def mats(seed=0,w=1.2,h=2.): g=G();c=(hx('d8c48c'),hx('c9a868'),hx('b8a07a'))[seed%3];g.box(-w/2,w/2,.0,.018,-h/2,h/2,'thatch',c,.0,skip='b');[g.box(-w/2,w/2,.0,.022,z-.05,z+.05,'cloth',(hx('8a3426'),hx('2f6a66'))[i%2],0,skip='b') for i,z in enumerate((-h*.40,-h*.32,h*.32,h*.40))];return g
def bask(seed=0,s=1.):
    """tall basket with corn, roots or fruit"""
    g=G();r=rnd(seed+8);R=.24*s;H=(.30+.12*r.random())*s;t=mix_(hx('c8ac6a'),hx('a07c48'),r.random());g.lathe([(R*.70,0),(R*.95,H*.45),(R*.92,H*.80),(R*1.04,H),(R*.92,H+.01),(R*.84,H*.82),(0,H*.80)],'thatch',t*1.25,11);g.U[-1]=g.U[-1]*[3.2,2.2]
    for y in (.3,.62): g.lathe([(R*.95,H*y-.012),(R*1.02,H*y),(R*.96,H*y+.012)],'plain',t*.6,11)
    c=(('d8a83a','e2bc58'),('8a3a24','a8522e'),('6a7a34','8a9a48'))[seed%3]
    for i in range(7): a=i*2.4;d=R*.62*math.sqrt(i/7);q=trimesh.creation.icosphere(subdivisions=0,radius=.082*s);g.add(q.vertices*[1,.8,1.25]+[d*math.cos(a),H*.92+.02*(i%2),d*math.sin(a)],q.vertices,q.vertices[:,:2],q.faces,'plain',hx(c[i%2])*(.85+.3*r.random()))
    return g
def pots(seed=0,n=4):
    """clay pots of different height"""
    g=G();r=rnd(seed+21);P=[(0,0),(.46,.10),(.16,.44),(-.34,.30),(-.30,-.28)]
    for i in range(n):
        s=(1.,.72,.62,.80,.5)[i]*(.92+.2*r.random());t=ramp_([(0,'8a4a30'),(.5,'b0704a'),(1,'c99a6e')],r.random());q=G();q.lathe([(.16*s,0),(.30*s,.20*s),(.31*s,.36*s),(.20*s,.56*s),(.15*s,.62*s),(.20*s,.70*s),(.13*s,.64*s),(0,.52*s,hx('2c2018'))],'plain',t,11);k=.36*s
        if i%2==0: q.lathe([(.318*s,.28*s),(.318*s,.35*s)],'plain',hx('3a2a22'),11)
        g.join(q,mv(P[i][0],0,P[i][1]))
    g.fin();return g
# ---------------------------------------------------------------- camp
CNV=hx('d2c49c')
def tentX(w=2.8,L=3.8,h=2.15,seed=0,c=None):
    """ridge tent of canvas, open at +z: hanging cloth with seams, folds and patches, ropes and pegs"""
    g=G();c=CNV if c is None else hx(c);a=w/2;y1=.55;r=rnd(seed+77);Z=np.linspace(-L/2-.05,L/2+.35,15);T_=np.linspace(0,1,8)
    def pt(sg,z,t):
        """t: 0 at the eave, 1 at the ridge"""
        f=(z+L/2)/L;q=abs(math.sin(np.clip(f,0,1)*2*math.pi));x=(a+.04)*(1-t);y=(y1-.06)+(h-y1+.06)*t;s_=math.sin(math.pi*t);sag=.060*s_+.030*q*s_+.045*q*(1-t);w_=.012*math.sin(z*7.3+t*5+sg)*s_+.010*math.sin(z*15.1+sg*2)*(1-t);n=np.array([h-y1,a]);n=n/np.hypot(*n);return (sg*(x-(sag-w_)*n[0]),y-(sag-w_)*n[1]-.02*q*t,z)
    def tn(z,t,k): return .93+.10*math.sin(z*2.3+k)*math.sin(t*4+k*2)-.10*(1-t)**3+.05*r.random()
    for sg in (1,-1):
        P=np.array([[pt(sg,z,t) for t in T_] for z in Z]);C=np.array([[c*(1. if sg>0 else .95)*tn(z,t,sg+seed) for t in T_] for z in Z]);g.sheet(P,'cloth',C,flip=sg<0,two=True)
        # seams across, hem, patches
        for f in (.02,.27,.52,.77): z=-L/2+L*f;Q=np.array([[np.array(pt(sg,z+d,t))+np.array([sg*.5,.8,0])*.006 for t in T_] for d in (-.016,.016)]);g.sheet(Q,'cloth',c*.66,flip=sg<0)
        Q=np.array([[np.array(pt(sg,z,t))+np.array([sg*.5,.8,0])*.007 for t in (0,.045)] for z in Z]);g.sheet(Q,'cloth',c*.70,flip=sg<0)
        for k in range(2):
            z0,t0=float(r.uniform(-L*.36,L*.28)),float(r.uniform(.22,.62));dz,dt=float(r.uniform(.20,.34)),float(r.uniform(.10,.16));Q=np.array([[np.array(pt(sg,z0+dz*i/3,t0+dt*j/2))+np.array([sg*.5,.8,0])*.009 for j in range(3)] for i in range(4)]);g.sheet(Q,'cloth',hx(('b8a680','d9cba0','a89670')[int(r.integers(3))]),flip=sg<0)
        # low side wall with folds
        n=16;zz=np.linspace(-L/2,L/2,n+1);o=np.array([.018*math.sin(i*2.1+sg)+.012*math.sin(i*4.7) for i in range(n+1)]);P=np.array([[(sg*(a+o[i]*(1.6 if y==0 else .5)),y,z) for i,z in enumerate(zz)] for y in (0,y1*.55,y1-.11)]);g.sheet(P,'cloth',np.array([[c*v*(1+.10*math.sin(i*2.1+sg)) for i in range(n+1)] for v in (.62,.82,.90)]),flip=sg>0)
        g.quad((sg*a*.97,0,-sg*L/2),(sg*a*.97,0,sg*L/2),(sg*a*.97,y1-.10,sg*L/2),(sg*a*.97,y1-.10,-sg*L/2),'cloth',c*.55,n=(-sg,0,0))
        for z in (-L/2,0,L/2): tb(g,(sg*(a+.04),y1-.08,z),(sg*(a+.95),0,z*1.06),.007,'wood',ROP,3);g.box(sg*(a+.95)-.02,sg*(a+.95)+.02,-.05,.14,z*1.06-.02,z*1.06+.02,'wood',LOG,.0,skip='b')
        # rolled flaps at the front
        g.quad(*([(sg*a*.98,0,L/2),(sg*a*.55,0,L/2+.04),(sg*a*.17,h*.80,L/2+.02),(sg*a*.94,y1-.04,L/2)] if sg<0 else [(sg*a*.55,0,L/2+.04),(sg*a*.98,0,L/2),(sg*a*.94,y1-.04,L/2),(sg*a*.17,h*.80,L/2+.02)]),'cloth',c*.98)
        tb(g,(sg*a*.55,.02,L/2+.07),(sg*a*.15,h*.80,L/2+.05),.045,'cloth',c*.84,6)
    # back wall in two halves laced together
    V=[(a*.955,0,-L/2),(-a*.955,0,-L/2),(-a*.955,y1-.02,-L/2),(0,h-.12,-L/2),(a*.955,y1-.02,-L/2)];uv=[(v[0],v[1]) for v in V];g.add(V,np.tile([0,0,-1],(5,1)),uv,[(0,1,2),(0,2,3),(0,3,4)],'cloth',np.array([c*.70,c*.70,c*.88,c*.92,c*.88]));g.add(V,np.tile([0,0,1],(5,1)),uv,[(2,1,0),(3,2,0),(4,3,0)],'cloth',c*.5)
    g.box(-.05,.05,0,h-.16,-L/2-.016,-L/2-.004,'cloth',c*.66,skip='f')
    for k in range(7): y=.18+k*.25;g.box(-.075,.075,y,y+.016,-L/2-.026,-L/2-.014,'wood',ROP,skip='f')
    for x,y in ((-.70,.42),(.66,.62)): g.box(x-.16,x+.16,y,y+.24,-L/2-.012,-L/2-.004,'cloth',hx('b09e78'),skip='f')
    for z in (-L/2+.02,L/2+.02): tb(g,(0,0,z),(0,h+.06,z),.028,'wood',LOG,6)
    tb(g,(0,h-.085,-L/2-.12),(0,h-.085,L/2+.42),.024,'wood',LOG,5);tb(g,(0,h-.02,-L/2-.10),(0,.02,-L/2-1.0),.007,'wood',ROP,3);g.fin();return g
def maptab(seed=0):
    """folding table with a map, compass, lamp and papers"""
    g=G();r=rnd(seed)
    for z in (-.36,.36):
        for sg in (1,-1): tb(g,(sg*.62,0,z),(-sg*.58,.74,z),.022,'wood',LOG,4)
    g.box(-.82,.82,.74,.785,-.48,.48,'wood',LOG*1.08,.008);u=atl('chart');q=G();q.quad((-.44,0,.31),(.44,0,.31),(.44,0,-.31),(-.44,0,-.31),'atl',W,uv=u,n=(0,1,0));g.join(q,mv(-.14,.789,.02,ry=.12));g.box(.46,.70,.785,.82,-.36,-.06,'cloth',hx('7a4a30'),.006,skip='b');g.box(.48,.68,.82,.85,-.34,-.09,'plain',hx('e6dcc0'),.004,skip='b')
    g.lathe([(.045,.785),(.05,.80),(.045,.815),(0,.817,hx('e8e2cc'))],'metal',hx('c0983a'),10,c=(.30,.26));q=G();q.lathe([(.065,0),(.07,.03),(.05,.05),(.042,.14),(.05,.16),(.02,.21),(0,.21)],'metal',hx('4a5a3a'),9);q.lathe([(.040,.05),(.046,.10),(.040,.14)],'plain',hx('ffd890'),8,k=-1.);g.join(q,mv(.60,.785,.30));return g
def sievej(seed=0):
    """sieve on a frame for earth, with a heap under it"""
    g=G();r=rnd(seed)
    for x in (-.55,.55):
        tb(g,(x,0,-.45),(x*.98,1.12,.0),.03,'wood',LOG,5);tb(g,(x,0,.45),(x*.98,1.12,.0),.03,'wood',LOG,5)
    q=G()
    for a in ((-.62,.62,-.06,.08,-.42,-.38),(-.62,.62,-.06,.08,.38,.42),(-.62,-.58,-.06,.08,-.38,.38),(.58,.62,-.06,.08,-.38,.38)): q.box(*a,'wood',LOG*1.1,.006)
    q.quad((-.58,-.03,.38),(.58,-.03,.38),(.58,-.03,-.38),(-.58,-.03,-.38),'mud',hx('b8a890'),n=(0,1,0));q.quad((-.58,-.035,-.38),(.58,-.035,-.38),(.58,-.035,.38),(-.58,-.035,.38),'metal',hx('6a6a64'),n=(0,-1,0));g.join(q,mv(0,.90,0,rx=.10))
    n=13;a=np.linspace(0,2*np.pi,n);P=[[(R*math.cos(b)*(1+.10*math.sin(b*3+seed)),y,R*.8*math.sin(b)*(1+.10*math.sin(b*2+seed))) for b in a] for R,y in ((.62,0),(.50,.12),(.30,.27),(.02,.34))];g.sheet(np.array(P),'mud',W*.95,flip=True);return g
def wbar(seed=0,load=1):
    """wheelbarrow, wheel at -z"""
    g=G();r=rnd(seed)
    for sg in (1,-1): tb(g,(sg*.10,.24,-.62),(sg*.30,.52,.92),.022,'wood',LOG,5);tb(g,(sg*.26,.44,.40),(sg*.28,0,.46),.02,'metal',hx('4a4a46'),5)
    q=G();q.lathe([(.05,-.035),(.17,-.03),(.20,-.035),(.20,.035),(.17,.03),(.05,.035)],'plain',hx('2c2c2a'),14);g.join(q,mv(0,.20,-.62,rz=math.pi/2));P=[[(-.30,.72,-.52),(.30,.72,-.52),(.40,.72,.34),(-.40,.72,.34)],[(-.20,.40,-.30),(.20,.40,-.30),(.26,.40,.22),(-.26,.40,.22)]];A,B=np.array(P[0]),np.array(P[1]);c=hx('9aa884')
    A2,B2=A*[.95,1,.95],B*[.93,1,.93]+[0,.02,0]
    for i in range(4): j=(i+1)%4;g.quad(A[j],A[i],B[i],B[j],'metal',c);g.quad(A2[i],A2[j],B2[j],B2[i],'metal',c*.7);g.quad(A[i],A[j],A2[j],A2[i],'metal',c*1.1,n=(0,1,0))
    g.quad(B[0],B[1],B[2],B[3],'metal',c*.6);g.quad(B2[3],B2[2],B2[1],B2[0],'metal',c*.6)
    if load: P=np.array([[(-.33,.70,-.46),(-.1,.80,-.44),(.33,.70,-.46)],[(-.34,.72,-.05),(.04,.95,-.08),(.36,.72,-.05)],[(-.36,.70,.30),(0,.79,.30),(.37,.70,.30)]]);g.sheet(P,'mud',W,flip=True)
    return g
def scafj(w=4.,h=4.,d=1.2,seed=0,lv=2):
    """scaffold of bamboo tied with rope, boards on it; z=0 the wall side"""
    g=G();r=rnd(seed+2);n=max(1,round(w/2.));X=np.linspace(-w/2,w/2,n+1)
    for x in X:
        for z in (.12,d): g.tube([(x+(r.random()-.5)*.05,-.1,z),(x,h*.5,z),(x+(r.random()-.5)*.08,h+.35+.4*r.random(),z)],[.045,.042,.034],'wood',BAM*(.8+.25*r.random()),6)
    for k in range(1,lv+1):
        y=h*k/lv-.12
        for z in (.12,d): tb(g,(-w/2-.3,y,z+.04),(w/2+.3,y+.02,z+.04),.036,'wood',BAM*(.8+.25*r.random()),5)
        for x in X: tb(g,(x+.05,y+.06,-.02),(x+.05,y+.06,d+.25),.032,'wood',BAM*.85,5)
        for j in range(4): z=.18+j*(d-.1)/4;g.box(-w/2-.15+.2*r.random(),w/2+.15-.2*r.random(),y+.09,y+.125,z,z+(d-.1)/4-.02,'wood',LOG*(.85+.3*r.random()),0)
        for x in X:
            for z in (.12,d): g.lathe([(.052,y-.03),(.060,y),(.060,y+.06),(.052,y+.09)],'wood',ROP,6,c=(x,z))
    for i in range(n): x0,x1=X[i],X[i+1];tb(g,(x0,.1,d+.05),(x1,h-.2,d+.05),.026,'wood',BAM*.8,4);
    # ladder
    x=w/2-.55
    for sg in (0,.42): tb(g,(x+sg,0,d+.60),(x+sg,h/lv+.75,d+.10),.026,'wood',BAM,5)
    for y in np.arange(.3,h/lv+.6,.32): z=d+.60-.50*y/(h/lv+.75);tb(g,(x-.03,y,z),(x+.45,y,z),.018,'wood',BAM*.9,4)
    return g
def floodl(seed=0,h=2.3):
    """lamp of the camp on three legs, looks to +z"""
    g=G()
    for i in range(3): a=i*2.094+.52;tb(g,(.62*math.cos(a),0,.62*math.sin(a)),(0,1.15,0),.016,'metal',hx('c8a428'),5)
    tb(g,(0,.7,0),(0,h,0),.022,'metal',hx('3a3c3c'),6);tb(g,(-.42,h,0),(.42,h,0),.018,'metal',hx('3a3c3c'),5)
    for x in (-.27,.27): q=G();q.box(-.19,.19,-.13,.13,-.07,.05,'metal',hx('4a4c48'),.012);q.quad((-.165,-.105,.054),(.165,-.105,.054),(.165,.105,.054),(-.165,.105,.054),'plain',hx('fff0c8'),k=-1.);g.join(q,mv(x,h+.16,0,rx=.28))
    return g
def digr(w=4.,d=3.,seed=0):
    """square of an excavation: pegs, strings, cleared floor with finds"""
    g=G();r=rnd(seed+33);X=np.linspace(-w/2,w/2,round(w)+1);Z=np.linspace(-d/2,d/2,round(d)+1)
    for x in X:
        for z in Z: g.box(x-.018,x+.018,-.05,.20,z-.018,z+.018,'wood',LOG*1.1,0,skip='b')
    for x in X: tb(g,(x,.17,-d/2),(x,.17,d/2),.004,'plain',hx('f0e8d0'),3)
    for z in Z: tb(g,(-w/2,.17,z),(w/2,.17,z),.004,'plain',hx('f0e8d0'),3)
    for i in range(7):
        x,z=(r.random()-.5)*(w-.6),(r.random()-.5)*(d-.6);k=i%3
        if k==0: q=G();q.lathe([(0,.0),(.10,.02),(.17,.10),(.18,.16),(.165,.16),(.09,.05),(0,.04)],'plain',hx('b0704a')*(.8+.3*r.random()),10);g.join(q,mv(x,.0,z,rx=.5*r.random(),rz=.4*r.random()))
        elif k==1: blk(g,x-.2,x+.2,-.05,.10,z-.13,z+.13,'relief',REL,.02,seed+i,'b',.8)
        else: g.join(rockm(.10,seed+i),mv(x,-.02,z))
    return g
def crateb(seed=0): g=G();return g
def bowlamp(seed=0):
    """clay bowl with burning oil on three ropes, origin at the hook"""
    g=G();r=rnd(seed+5);y=-.92;t=hx('a8663f');g.tube([(0,.0,0),(0,-.16,0)],.012,'wood',ROP*.8,4)
    for i in range(3): a=6.283*i/3+.4;g.tube([(0,-.14,0),(.215*math.cos(a),y+.02,.215*math.sin(a))],.009,'wood',ROP,3)
    g.lathe([(.0,y-.17),(.09,y-.165),(.18,y-.10),(.225,y-.01),(.235,y+.03),(.21,y+.03),(.19,y-.03),(0,y-.045)],'plain',t,12);g.lathe([(.231,y-.012),(.238,y+.012)],'plain',hx('3a2a22'),12)
    for i in range(5): a=i*2.5;g.box(-.04+.10*math.cos(a),.04+.10*math.cos(a),y-.05,y-.005+.03*r.random(),-.03+.10*math.sin(a),.03+.10*math.sin(a),'plain',hx('2a2420'),.008,skip='b')
    g.join(flames(.14,.30,seed+3,4,1),mv(0,y-.03,0));return alive(g)
