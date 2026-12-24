"""roller gates and shop shutters that go up: hole, curtain, roll, garages and shops behind"""
from dorm import *
from kitp import pallet_wrap,drumS,tubelamp
from kit2 import tires,sack,amph,crate,wbarrel,fruitbox,carpfl
GT=.018 # half of the thickness of a curtain
def gfr(w,h,d,c=None,wt=W,wl='brick',big=1,H=.46,roll=1):
    """hole of a gate: reveal, rails, housing outside, the roll inside, floor under it"""
    g=G();c=hx('6f7f86') if c is None else np.asarray(c,float);reveal(g,w,h,d,wt,wl,True,False);r=.09 if big else .06
    g.quad((-w/2,.006,.02),(w/2,.006,.02),(w/2,.006,-d-.04),(-w/2,.006,-d-.04),'conc' if big else 'pave',(CON if big else STO)*.62,n=(0,1,0),uv=[(-w/2,0),(w/2,0),(w/2,d),(-w/2,d)])
    for s in (-1,1):
        x=s*w/2;a,b=min(x,x-s*r),max(x,x-s*r);t=STL if big else c*.7
        g.box(a,b,0,h,-d+.045,-.02,'metal',t,skip='k');g.box(a,b,0,h,-d-.05,-d-.022,'metal',t*.9);g.box(min(x,x-s*.012),max(x,x-s*.012),0,h,-d-.022,-d+.045,'metal',t*.7,skip='tb')
        if big:
            g.box(min(x+s*.02,x+s*.16),max(x+s*.02,x+s*.16),0,1.1,-.02,.10,'metal',YEL,skip='k')
            for y in (.25,.68): g.box(min(x+s*.015,x+s*.165),max(x+s*.015,x+s*.165),y,y+.14,-.02,.105,'metal',DRK,skip='k')
    if big: g.box(-w/2-.16,w/2+.16,h,h+.34,-.02,.20,'metal',c*.85,.02,skip='k')
    else: g.box(-w/2-.12,w/2+.12,h-.02,h+.3,-.02,.16,'metal',c*.95,.02,skip='k')
    if not roll: return g
    # the roll under the ceiling of the room behind
    y,z,q=h+H*.48,-d-.05-.17,.17 if big else .14;g.tube([(-w/2+.02,y,z),(w/2-.02,y,z)],q,'metal',c*.62,12);t=STL*.8
    for s in (-1,1): x=s*(w/2-.0);g.box(min(x,x+s*.05),max(x,x+s*.05),h+.02,h+H-.02,z-.21,z+.17,'metal',t)
    if big: g.box(w/2-.62,w/2-.20,y-.10,y+.12,z-.46,z-.16,'metal',hx('c79a2c')*.9,.01)
    return g
def gblk(w,h,c=None,wt=W,wl='brick',seed=0):
    """a gate that was walled up long ago: a flat niche with other masonry in it, the old angles and the box of the roll still there"""
    g=G();c=hx('6f7f86') if c is None else np.asarray(c,float);wt=np.asarray(wt,float);d=.14;reveal(g,w,h,d,wt,wl,True,False)
    l,t=(('brick',hx('b9a294')) if wl!='brick' else ('brick',wt*np.array([.80,.86,.92]))) if seed<2 else ('plaster',hx('a9a69c'));u0=.37*seed
    n=6;Y=np.linspace(0,h,n+1)
    for i in range(n):
        a,b=[1-.22*max(0,1-y/.9)-.10*max(0,(y-h+.5)/.5) for y in Y[i:i+2]]
        g.quad((-w/2,Y[i],-d),(w/2,Y[i],-d),(w/2,Y[i+1],-d),(-w/2,Y[i+1],-d),l,np.array([t*a,t*a,t*b,t*b]),uv=[(u0,Y[i]),(u0+w,Y[i]),(u0+w,Y[i+1]),(u0,Y[i+1])])
    g.quad((-w/2,.006,.02),(w/2,.006,.02),(w/2,.006,-d),(-w/2,.006,-d),'conc',CON*.6,n=(0,1,0),uv=[(-w/2,0),(w/2,0),(w/2,d),(-w/2,d)])
    for s in (-1,1):
        x=s*w/2;g.box(min(x,x-s*.07),max(x,x-s*.07),0,h,-d,-.02,'metal',STL*.85,skip='k')
        g.box(min(x+s*.02,x+s*.16),max(x+s*.02,x+s*.16),0,1.1,-.02,.10,'metal',YEL*.9,skip='k')
        for y in (.25,.68): g.box(min(x+s*.015,x+s*.165),max(x+s*.015,x+s*.165),y,y+.14,-.02,.105,'metal',DRK,skip='k')
    g.box(-w/2,w/2,h-.16,h,-d,.03,'metal',STL*.8,.01,skip='k');return g
def gtun(w,h,th,d,c=None,wt=W,wl='brick'):
    """the rest of the hole of a gate right through a wall, with angles on the far side"""
    g=G();c=hx('6f7f86') if c is None else np.asarray(c,float);Z=np.linspace(-d,-th,3)
    for z0,z1 in zip(Z[:-1],Z[1:]): L=G();reveal(L,w,h,z0-z1,wt,wl,True,True);g.join(L,mv(0,0,z0))
    for x0,x1,y0,y1 in ((-w/2-.09,-w/2+.012,0,h+.09),(w/2-.012,w/2+.09,0,h+.09),(-w/2+.012,w/2-.012,h-.012,h+.09)): g.box(x0,x1,y0,y1,-th-.018,-th+.03,'metal',c*.8,skip='f')
    return g
def lfG(w,h,c=None,wt=W,num=None,st=.17,seed=0):
    """curtain: slats outside, bands inside, a rubber foot with a handle; stands like a leaf whose hinge is on the left"""
    g=G();c=hx('6f7f86') if c is None else np.asarray(c,float);a,b=-.030,w-.030;n=max(6,int(round(h/st)));m_=(a+b)/2
    for i in range(n):
        y0,y1=h*i/n,h*(i+1)/n;m=(y0+y1)/2;z0,z1=-GT+.004,GT+.002
        g.quad((a,y0,z0),(b,y0,z0),(b,m,z1),(a,m,z1),'metal',c*.90,uv=[(0,y0),(w,y0),(w,m),(0,m)]);g.quad((a,m,z1),(b,m,z1),(b,y1,z0),(a,y1,z0),'metal',c*1.05,uv=[(0,m),(w,m),(w,y1),(0,y1)])
        g.quad((b,y0,-GT),(a,y0,-GT),(a,y1,-GT),(b,y1,-GT),'metal',np.array([c*.52,c*.52,c*.80,c*.80]),uv=[(0,y0),(w,y0),(w,y1),(0,y1)])
    g.box(a,b,.0,.10,-GT-.022,GT+.034,'plain',DRK*1.1);g.box(a,b,.10,.135,-GT-.012,GT+.022,'metal',GAL*.8,skip='b')
    for s in (1,-1):
        z=s*(GT+.018);e=z+s*.045
        for q in (-.13,.13): g.tube([(m_+q,.36,z*.5),(m_+q,.36,e)],.010,'metal',GAL,5)
        g.tube([(m_-.17,.36,e),(m_+.17,.36,e)],.012,'metal',GAL*1.1,6)
    if num is not None: digit(g,num,m_,h*.50,.95,GT+.006,W*.92)
    return g
_c=.16
_DG={0:[[(_c,0),(.6-_c,0),(.6,_c),(.6,1-_c),(.6-_c,1),(_c,1),(0,1-_c),(0,_c),(_c,0)]],1:[[(.08,.80),(.32,1),(.32,0)],[(.10,0),(.54,0)]],2:[[(0,1-_c),(_c,1),(.6-_c,1),(.6,1-_c),(.6,.62),(0,0),(.6,0)]],
 3:[[(0,1-_c),(_c,1),(.6-_c,1),(.6,1-_c),(.6,.62),(.6-_c*.8,.5),(.6,.38),(.6,_c),(.6-_c,0),(_c,0),(0,_c)],[(.22,.5),(.6-_c*.8,.5)]],4:[[(.44,0),(.44,1),(0,.30),(.6,.30)]],5:[[(.6,1),(0,1),(0,.56),(.6-_c,.56),(.6,.56-_c),(.6,_c),(.6-_c,0),(_c,0),(0,_c)]],
 6:[[(.6,1-_c),(.6-_c,1),(_c,1),(0,1-_c),(0,_c),(_c,0),(.6-_c,0),(.6,_c),(.6,.54-_c),(.6-_c,.54),(0,.54)]],7:[[(0,1),(.6,1),(.22,0)]],8:[[(_c,0),(.6-_c,0),(.6,_c),(.6,1-_c),(.6-_c,1),(_c,1),(0,1-_c),(0,_c),(_c,0)],[(0,.51),(.6,.51)]]}
_DG[9]=[[(.6-x,1-y) for x,y in q] for q in _DG[6]]
def digit(g,n,x,y,s,z,t,b=.135):
    """big painted number: x middle, y foot, s height"""
    for q in _DG[int(n)]:
        for (a0,b0),(a1,b1) in zip(q[:-1],q[1:]):
            A=np.array([a0-.3,b0])*s;B=np.array([a1-.3,b1])*s;e=(B-A)/np.linalg.norm(B-A);m=np.array([-e[1],e[0]])*b*s/2;A=A-e*b*s*.30;B=B+e*b*s*.30;g.quad(*[(x+p[0],y+p[1],z) for p in (A-m,B-m,B+m,A+m)],'plain',t,n=(0,0,1.))
def bench_(seed=0,w=1.7):
    """work bench at a wall: vice, box of tools, board with tools above; back at z=0"""
    g=G();r=rnd(seed);c=hx('4a6a7a')
    for x in (-w/2+.03,w/2-.09):
        for z in (.05,.55): g.box(x,x+.06,0,.84,z,z+.06,'metal',c*.8,skip='tb')
    g.box(-w/2+.04,w/2-.04,.22,.25,.06,.60,'metal',c*.7);g.plank(-w/2,w/2,.84,.90,0,.66,r,WD*.8,'wood',.006);g.box(w/2-.62,w/2-.10,.56,.83,.10,.62,'metal',c,.006)
    for y in (.60,.72): g.box(w/2-.44,w/2-.28,y+.03,y+.05,.62,.64,'metal',GAL,skip='k')
    x=-w/2+.30;g.box(x-.06,x+.06,.90,.94,.42,.62,'metal',hx('2f5d86'));g.box(x-.07,x+.07,.94,1.04,.44,.50,'metal',hx('2f5d86'),.008);g.box(x-.07,x+.07,.94,1.04,.60,.65,'metal',hx('2f5d86'),.008);g.tube([(x,.975,.62),(x,.975,.75)],.012,'metal',GAL,5);g.tube([(x-.08,.975,.745),(x+.08,.975,.745)],.007,'metal',GAL,4)
    t=hx('a8402e');g.box(.02,.42,.90,1.06,.14,.36,'metal',t,.01);g.box(.02,.42,1.06,1.09,.14,.36,'metal',t*.8,.008);g.tube([(.12,1.09,.25),(.14,1.15,.25),(.30,1.15,.25),(.32,1.09,.25)],.009,'metal',DRK*1.6,5)
    g.box(-w/2+.05,w/2-.05,1.22,1.92,0,.02,'wood',WD*.62,skip='k')
    for i in range(6):
        x=-w/2+.20+i*(w-.40)/5;L=.20+.22*r.random();y=1.80;k=i%3
        if k==0: g.box(x-.012,x+.012,y-L,y,.02,.034,'metal',GAL*.9);g.box(x-.034,x+.034,y-.05,y+.01,.02,.036,'metal',GAL)
        elif k==1: g.box(x-.014,x+.014,y-L,y-.06,.02,.044,'wood',hx('b07a3a'));g.box(x-.07,x+.05,y-.07,y-.01,.02,.05,'metal',DRK*1.9)
        else: g.box(x-.016,x+.016,y-L*.5,y,.02,.046,'plain',hx(('c8a030','a8402e')[i%2]));g.box(x-.006,x+.006,y-L-.06,y-L*.5,.026,.038,'metal',GAL)
    return g
def counter(w=1.7,seed=0):
    """counter of a shop with scales and boxes; the middle of its foot at the origin, front to +z"""
    g=G();r=rnd(seed);n=max(4,round(w/.17));q=w/n
    for i in range(n): g.plank(-w/2+i*q,-w/2+(i+1)*q,.05,.88,.20,.225,r,hx(('3f7478','7a5634','6a4a30')[seed%3])*(.86+.24*r.random()),'pwood',0,skip='k'+('' if i==0 else 'l')+('' if i==n-1 else 'r'))
    for s in (-1,1): g.plank(min(s*w/2,s*(w/2-.03)),max(s*w/2,s*(w/2-.03)),.0,.88,-.22,.20,r,WD*.7,'wood',0)
    g.plank(-w/2-.05,w/2+.05,.88,.93,-.26,.27,r,WD*.95,'wood',.008)
    x=-w*.24;b=hx('b8923c');g.lathe([(0,.93),(.10,.93),(.10,.95),(.03,.97),(.02,1.20),(0,1.21)],'metal',b,9,c=(x,0));g.tube([(x-.19,1.19,0),(x,1.22,0),(x+.19,1.19,0)],.008,'metal',b,5)
    for s in (-1,1): g.lathe([(0,1.0),(.05,1.005),(.085,1.03),(.09,1.035),(.05,1.018),(0,1.012)],'metal',b*.9,9,c=(x+s*.19,0));[g.tube([(x+s*.19,1.19,0),(x+s*.19+.07*math.cos(a),1.033,.07*math.sin(a))],.0025,'metal',b*.6,3) for a in (0,2.1,4.2)]
    g.join(fruitbox(seed%6),mv(w*.22,.93,0,s=.62));return g
def carpr(seed=0):
    """rolls of carpets that lean to the wall behind (z=0)"""
    g=G();r=rnd(seed);C=('8a2f2a','2f5a6a','b07a3a','6a3a5a','4a6a4a')
    for i in range(5):
        x=-.52+i*.26;L=1.5+.4*r.random();q=.095+.02*r.random();t=hx(C[(i+seed)%5]);a=(r.random()-.5)*.10;P=[(x,.0+q*.2,.42),(x+a,L,.10+q)];g.tube(P,q,'cloth',t,9)
        for k in (.12,.86): p=np.array(P[0])+(np.array(P[1])-np.array(P[0]))*k;d=(np.array(P[1])-np.array(P[0]))/L*.03;g.tube([tuple(p-d),tuple(p+d)],q*1.03,'cloth',hx('e6d6b8')*.9,9)
    return g
