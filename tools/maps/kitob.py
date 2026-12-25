"""last things of the oasis: palms with dates, great columns and arches of the bath, aqueduct, garlands of lamps, bed, loom"""
from kitoa import *
from kitp import dec
import kitoa
kitoa.dec=dec
def palmO(h=7.,seed=0,n=15,bend=.9,R=.18,dates=1):
    """date palm: scaly trunk, crown of bent leaves, bunches of dates"""
    g=G();r=rnd(seed+40);k=8;t=np.linspace(0,1,k);d=r.random()*6.28;B=np.array([math.cos(d),0,math.sin(d)]);P=np.array([[0,h*q-.12,0]+B*bend*q**2.2 for q in t]);rad=R*(1-.36*t);rad[0]*=1.5;a=np.linspace(0,2*np.pi,9);u=atl('bark')
    for i in range(k-1):
        m=3 # rings of old leaf feet
        for j in range(m):
            q0,q1=j/m,(j+1)/m;p0,p1=P[i]*(1-q0)+P[i+1]*q0,P[i]*(1-q1)+P[i+1]*q1;r0,r1=rad[i]*(1-q0)+rad[i+1]*q0,rad[i]*(1-q1)+rad[i+1]*q1
            A=np.array([[p0+[math.cos(q)*r0*.92,0,math.sin(q)*r0*.92] for q in a],[p1+[math.cos(q)*r1*1.13,0,math.sin(q)*r1*1.13] for q in a]]);U=np.array([[(u[0,0]+(u[1,0]-u[0,0])*z/8,u[0,1]+(u[3,1]-u[0,1])*v) for z in range(9)] for v in (j/m,(j+1)/m)]);g.sheet(A,'atl',np.array([[W*.62]*9,[W*1.02]*9])*np.array([.90,.78,.62]),uv=U,flip=True)
            if p1[1]<2.4: # ledge of the ring, seen from above
                C=np.array([A[1],np.array([p1+[math.cos(q)*r1*.80,0,math.sin(q)*r1*.80] for q in a])]);g.sheet(C,'cloth',hx('9a7a52')*.9,flip=True)
    top=P[-1];L=G();L.lathe([(rad[-1]*1.05,-.42),(rad[-1]*1.8,-.05),(rad[-1]*1.6,.22),(0,.42)],'cloth',hx('8a6f4a'),8);g.join(L,mv(*top));u=atl('frond')
    for i in range(n):
        dead=i>=n-2;az=i*2.39996+r.random()*.3;el=(1.02-1.22*(i/(n-1))) if not dead else -.80;L=(2.5+.7*r.random())*(h/7)**.35*(.72 if dead else 1);D=np.array([math.cos(az),0,math.sin(az)]);S=np.array([-D[2],0,D[0]]);m=6;s=np.linspace(0,1,m);an=el-s*(1.05+.40*r.random())*(1. if not dead else .5)
        dx=np.concatenate([[0],np.cumsum(np.cos(an[:-1]))])*L/(m-1);dy=np.concatenate([[0],np.cumsum(np.sin(an[:-1]))])*L/(m-1);C=top+[0,.18,0]+D*dx[:,None]+np.array([0,1,0])*dy[:,None];w=.50*np.array([.45,.9,1.,.95,.75,.30]);tt=np.outer(.80+.32*s,(np.array([.72,.60,.42]) if dead else np.array([.92,.98,.80])*(.92+.2*r.random())));tt=np.stack([tt,tt*1.06])
        for sg in (1,-1):
            dn=np.stack([-np.sin(an)*D[0]*-0-0*an,-.42*np.ones(m),0*an],1);Q=np.stack([C,C+(S*sg+dn)*w[:,None]]);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*q,(u[0,1]+u[3,1])/2) for q in s],[(u[0,0]+(u[1,0]-u[0,0])*q,(u[3,1] if sg>0 else u[0,1])) for q in s]]);g.sheet(Q,'atl',tt,uv=uv,two=True,k=2.)
    if dates:
        u=atl('date')
        for i in range(4):
            az=i*1.7+r.random();c=top+np.array([math.cos(az)*.34,-.02,math.sin(az)*.34]);w,hh=.24,.66
            for e in (az,az+1.57): x=np.array([math.cos(e),0,math.sin(e)])*w;g.quad(c-x-[0,hh,0],c+x-[0,hh,0],c+x,c-x,'atl',W*1.05,uv=u,n=(math.sin(e),.2,-math.cos(e)),k=2.);g.quad(c+x-[0,hh,0],c-x-[0,hh,0],c-x,c+x,'atl',W*1.05,uv=u[[1,0,3,2]],n=(-math.sin(e),.2,math.cos(e)),k=2.)
    return g
def bigcol(h=4.6,R=.40,seed=0,tile=1.25):
    """thick marble column with tiles below and a carved capital"""
    g=G();b=R*1.38;g.box(-b,b,0,.16,-b,b,'ashlar',MAR,.02,skip='b');g.lathe([(R*1.34,.16),(R*1.38,.24),(R*1.12,.34)],'plain',MAR,16)
    if tile: g.lathe([(R*1.05,.34),(R*1.05,tile)],'zel',W,16);g.lathe([(R*1.05,tile),(R*1.14,tile+.03),(R*1.14,tile+.09),(R,tile+.12)],'plain',MAR,16);y0=tile+.12
    else: y0=.34
    y=h-.95;g.lathe([(R,y0),(R*.985,(y0+y)/2),(R*.93,y)],'plain',MAR*.98,16);g.lathe([(R*.93,y),(R*1.08,y+.05),(R*.95,y+.10)],'plain',GLD2*.95,16);g.lathe([(R*.95,y+.10),(R*1.12,y+.42),(R*1.55,y+.80)],'carv',MAR,16);b=R*1.62;g.box(-b,b,h-.16,h,-b,b,'ashlar',MAR,.02);return g
def bigarch(L=9.2,h=8.7,top=9.2,th=.62,seed=0,e=.10,sp=.44,band=1):
    """great arch between two columns L apart; x from -L/2 to L/2, y=0 at the floor; the columns are not part of it"""
    g=G();ow=L-2*sp;z=th/2;ys=hsface(g,ow,h,z,'plaster',WHP,1,ytop=top,x0=-L/2,x1=L/2,e=e);hsface(g,ow,h,-z,'plaster',WHP,-1,ytop=top,x0=-L/2,x1=L/2,e=e);hsintr(g,ow,h,-z,z,'carv',CRM*.98,e=e)
    for s in (1,-1): hsring(g,ow,h,s*z,.46,.035,'plaster',(CRM,RVO),sg=s,n=25,e=e);hsring(g,ow+.92,h+.46,s*z,.10,.055,'plain',(MAR,),sg=s,n=25,e=e) if h+.6<top+.6 else 0
    return g
def bigys(L=9.2,h=8.7,e=.10,sp=.44): R=(L-2*sp)/2;return h-R-math.sin(math.acos(1-e))*R
def aqua(n=5,w=7.,h=10.,th=1.7,seed=0):
    """old aqueduct: arches on thick feet, water runs on the top; along x from 0"""
    g=G();c=hx('dcb98c');r=rnd(seed);p=1.7;ow=w-p
    for i in range(n):
        L=G();ys=hsface(L,ow,h-1.5,th/2,'ashlar',c,1,ytop=h,x0=-w/2,x1=w/2,e=.0001);hsface(L,ow,h-1.5,-th/2,'ashlar',c,-1,ytop=h,x0=-w/2,x1=w/2,e=.0001);hsintr(L,ow,h-1.5,-th/2,th/2,'ashlar',c*.93,e=.0001)
        for s in (1,-1): hsring(L,ow,h-1.5,s*th/2,.55,.07,'ashlar',(c*1.04,c*.90),sg=s,n=17,e=.0001)
        g.join(L,mv(w/2+i*w,0,0))
    for i in range(n+1): x=i*w;g.box(x-p/2,x+p/2,-3.,ys,-th/2,th/2,'ashlar',c*(.94+.1*r.random()),skip='bt');g.box(x-p/2-.18,x+p/2+.18,ys-.35,ys+.04,-th/2-.18,th/2+.18,'ashlar',c*1.02,.03);g.box(x-p/2-.3,x+p/2+.3,-3.,.7,-th/2-.3,th/2+.3,'ashlar',c*.9,.05,skip='b')
    X=n*w;g.box(-p/2,X+p/2,h,h+.28,-th/2-.22,th/2+.22,'ashlar',c*1.03,.03);[g.box(-p/2,X+p/2,h+.28,h+.95,*sorted((s*th/2,s*(th/2-.34))),'ashlar',c*.97,.02,skip='b') for s in (1,-1)];g.box(-p/2,X+p/2,h+.28,h+.50,-th/2+.34,th/2-.34,'water',np.array([.35,.75,.80]),skip='bfk');return g
def garl(L=9.,n=7,sag=.7,seed=0):
    """rope with small lamps between two walls; along x, ends at y=0"""
    g=G();x=np.linspace(-L/2,L/2,15);y=-sag*(1-(2*x/L)**2);g.tube([(a,b,0) for a,b in zip(x,y)],.012,'plain',hx('4a3a2c'),4)
    for i in range(n): a=-L/2+L*(i+1)/(n+1);b=-sag*(1-(2*a/L)**2);g.join(lampO([0,2,1][i%3],.10,.8),mv(a,b,0,ry=i*.7))
    return g
def bedO(seed=0):
    """low bed with a bolster and a striped cover, head at -z"""
    g=G();r=rnd(seed);c=WDD*1.05;w,l=.52,1.02;t=hx(('8a3a2c','2f5f7a','6a5a3a')[seed%3])
    for x in (-w,w-.07):
        for z in (-l,l-.07): g.box(x,x+.07,0,.46 if z<0 else .34,z,z+.07,'wood',c,.008,skip='b')
    g.box(-w,w,.20,.30,-l,l,'wood',c,.01);g.box(-w+.07,w-.07,.30,.66,-l,-l+.05,'carv',c*1.7);X=(-w+.02,-w+.05,0,w-.05,w-.02);Z=np.linspace(-l+.06,l-.04,6);P=np.array([[(x,.302 if i in (0,4) else .30+(.14+.02*math.sin(i*2.1+j*1.7))*(1 if 0<j<5 else .25),z) for i,x in enumerate(X)] for j,z in enumerate(Z)]);g.sheet(P,'cloth',hx('d8ccb4'),flip=True)
    XB=(-w-.028,-w+.015,0,w-.015,w+.028);ZB=(-.25,.15,.57,l-.035,l+.025);HB=np.array([[(.24 if i in (0,4) else .26) if j==4 else .245 if i in (0,4) else .492+.012*math.sin(i*2.3+j*1.1)-(.012 if j==0 else 0) for i in range(5)] for j in range(5)]);hb=lambda i,z:float(np.interp(z,ZB,HB[:,i]))
    P=np.array([[(x,HB[j,i],z) for i,x in enumerate(XB)] for j,z in enumerate(ZB)]);g.sheet(P,'cloth',t,flip=True)
    for z in (-.05,.35,.75): P=np.array([[(x*(1.008 if i in (0,4) else 1.012),hb(i,z+q)+(.002 if i in (0,4) else .008),z+q) for i,x in enumerate(XB)] for q in (0,.07)]);g.sheet(P,'cloth',hx('d8b060'),flip=True)
    g.join(cush(seed+5,.80,.18,.36),mv(0,.43,-l+.26));return g
def loom(seed=0):
    """weaver's frame with a carpet half done, front at +z"""
    g=G();c=WDD*.95;w,h=1.0,2.1
    for x in (-w,w-.10): g.box(x,x+.10,0,h,-.06,.06,'wood',c,.01,skip='b',grain='y');g.box(x-.02,x+.12,0,.10,-.40,.40,'wood',c*.9,.01,skip='b')
    for y in (.28,1.92): g.tube([(-w-.10,y,.0),(w+.10,y,.0)],.055,'wood',c*1.1,7)
    u=atl('carp%d'%(1+seed%2));v=u.copy();y1=1.15;f=(y1-.28)/1.7;v[2:,1]=u[0,1]+(u[2,1]-u[0,1])*f*.9;k=.86
    for s in (1,-1): P=[(-k,.30,s*.062),(k,.30,s*.062),(k,y1,s*.062),(-k,y1,s*.062)];g.quad(*(P if s>0 else P[::-1]),'atl',W,uv=v if s>0 else v[::-1],n=(0,0,float(s)));g.quad(*([(-k,y1,s*.05),(k,y1,s*.05),(k,1.88,s*.03),(-k,1.88,s*.03)][::s]),'cloth',hx('d8ccb0'),n=(0,0,float(s)))
    g.box(-.9,.9,.34,.42,.45,.72,'wood',c,.01);[g.box(x-.04,x+.04,0,.34,.48,.69,'wood',c*.9,skip='bt') for x in (-.8,.8)];return g
def basO(seed=0,d=0):
    """big round basket; d = full of dates"""
    g=G();c=hx('b48a52');g.lathe([(.26,0),(.34,.10),(.37,.26),(.34,.40),(.36,.43),(.33,.44),(.31,.34)],'cloth',c,12);t=hx(('8a4a24','d8902a','a83a2a')[seed%3]);g.lathe([(.32,.36),(.22,.43),(.10,.47),(0,.48)],'cloth' if d==0 else 'plain',t,10)
    if d:
        r=rnd(seed)
        for i in range(12): a,q=r.random()*6.28,.27*math.sqrt(r.random());s=trimesh.creation.icosphere(subdivisions=0,radius=.045);s=s.vertices*[1,.8,1.4],s.faces;y=.44+.04*(1-q/.3);g.add(s[0]+[q*math.cos(a),y,q*math.sin(a)],s[0],s[0][:,:2],s[1],'plain',t*(.8+.4*r.random()))
    return g
def parasol(seed=0,R=1.9,h=2.6):
    """big sun shade on a pole with stripes and a fringe"""
    g=G();n=12;a=np.linspace(0,2*np.pi,n+1);c1,c2=hx(('b8432e','2f6f8a','d8a23a')[seed%3]),hx('ece0c4');g.tube([(0,0,0),(0,h+.25,0)],.035,'wood',WDD,6);g.lathe([(.32,0),(.30,.10),(.06,.14)],'ashlar',CRM,10)
    for i in range(n):
        p,q=(math.cos(a[i]),math.sin(a[i])),(math.cos(a[i+1]),math.sin(a[i+1]));t=c1 if i%2 else c2;y=h-.35;P=[(p[0]*R,y,p[1]*R),(q[0]*R,y,q[1]*R),(q[0]*R*.5,h-.02,q[1]*R*.5),(p[0]*R*.5,h-.02,p[1]*R*.5)];T=(0,h+.18,0);m=((p[0]+q[0])/2,(p[1]+q[1])/2)
        for s in (1,-1):
            N_=(m[0]*.35*s,.93*s,m[1]*.35*s);A=[P[1],P[0],P[3],P[2]] if s>0 else P;g.quad(*A,'cloth',t*(1 if s>0 else .8),n=N_);B=[P[2],P[3],T] if s>0 else [P[3],P[2],T];g.add(np.array(B),np.tile(N_,(3,1)),np.array([(0,0),(.4,0),(.2,.8)]),[(0,1,2)],'cloth',t*(1 if s>0 else .8))
            F=[(q[0]*R,y-.20,q[1]*R),(p[0]*R,y-.20,p[1]*R),(p[0]*R,y,p[1]*R),(q[0]*R,y,q[1]*R)];g.quad(*(F if s>0 else [F[1],F[0],F[3],F[2]]),'cloth',t*(.95 if s>0 else .75),n=(m[0]*s,0,m[1]*s))
    return g
