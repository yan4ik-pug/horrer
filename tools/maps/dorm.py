"""models of doors that open: leaves (x from the hinge, y up, +z = the street side), frames, closets"""
from kit3 import *
from kitq import *
LT=.024 # half of the thickness of a leaf
class _S:
    """draws the same thing on both faces of a leaf"""
    def __init__(s,g,t=LT): s.g=g;s.t=t
    def box(s,x0,x1,y0,y1,d0,d1,l,t,c=0.,sides=(1,-1),**k):
        for q in sides:
            if q>0: s.g.box(x0,x1,y0,y1,s.t+d0,s.t+d1,l,t,c,skip='k',**k)
            else: s.g.box(x0,x1,y0,y1,-s.t-d1,-s.t-d0,l,t,c,skip='f',**k)
    def quad(s,x0,x1,y0,y1,d,l,t,sides=(1,-1),uv=None,**k):
        """flat plate; t may hold a tint for the corners: left low, right low, right high, left high"""
        for q in sides:
            if q>0: P=[(x0,y0,s.t+d),(x1,y0,s.t+d),(x1,y1,s.t+d),(x0,y1,s.t+d)];u=[(p[0],p[1]) for p in P];T=t
            else: P=[(x1,y0,-s.t-d),(x0,y0,-s.t-d),(x0,y1,-s.t-d),(x1,y1,-s.t-d)];u=[(-p[0],p[1]) for p in P];T=np.asarray(t)[[1,0,3,2]] if np.ndim(t)>1 else t
            s.g.quad(*P,l,T,uv=uv or u,**k)
def _lever(g,x,y,s,t=LT,c=GAL):
    """handle with its plate and lock on both faces; s = way of the lever"""
    F=_S(g,t);F.box(x-.024,x+.024,y-.13,y+.11,0,.007,'metal',c)
    for q in (1,-1):
        z=q*(t+.045);g.tube([(x,y+.04,q*(t+.006)),(x,y+.04,z),(x+s*.035,y+.04,z+q*.004),(x+s*.135,y+.034,z)],.0095,'metal',c*1.12,5);g.lathe([(0,y-.075),(.011,y-.075),(.011,y-.060),(0,y-.060)],'metal',DRK*1.6,6,c=(x,q*(t+.008)))
def _hinges(g,h,t=LT,c=GAL,ys=(.22,.5,.80)):
    for y in ys: y*=h;g.lathe([(0,y-.06),(.0135,y-.058),(.0135,y+.058),(0,y+.06)],'metal',c*.85,7,c=(-.016,t+.006));_S(g,t).box(-.004,.045,y-.05,y+.05,0,.004,'metal',c*.8,sides=(1,))
def _skin(g,x0,x1,y0,y1,c,l='metal',t=LT,k=.12,low=.80):
    """both big faces with darker feet, and the edges"""
    c=np.asarray(c);F=_S(g,t);m=y0+(y1-y0)*.17
    F.quad(x0,x1,y0,m,0,l,np.array([c*low,c*low,c,c]),k=k);F.quad(x0,x1,m,y1,0,l,c,k=k);g.box(x0,x1,y0,y1,-t,t,l,c*.86,skip='fk')
def lfS(w,h,c=None,wt=W,kind=0,ast=0,seed=0):
    """steel leaf; kind 0 window above and pressed plate below, 1 louvres below and a small round window, 2 plain with ribs, 3 half glazed; ast = strip that covers the gap between two leaves"""
    g=G();c=SBL if c is None else np.asarray(c);a,b=-.026,w-.026;F=_S(g);_skin(g,a,b,.010,h,c);m=(a+b)/2;q=(b-a)/2-.105;hx_=b-.075
    if kind in(0,1,3): F.box(a+.03,b-.03,.035,.235,0,.0035,'metal',GAL*.86,k=.25)
    if kind==0:
        F.box(m-q,m+q,.33,.88,0,.011,'metal',c*1.05,.006,k=.12)
        y0,y1=1.24,1.86;u=min(q*.72,.24);F.box(m-u-.035,m+u+.035,y0-.035,y1+.035,0,.013,'metal',c*.74,.004);F.quad(m-u,m+u,y0,y1,.0142,'plain',np.array([GLS*.7,GLS*.9,GLS*1.9,GLS*1.5]),k=.9)
        for i in (1,2): x=m-u+2*u*i/3;F.quad(x-.0022,x+.0022,y0,y1,.0150,'plain',GLS*2.4)
        for i in range(1,5): y=y0+(y1-y0)*i/5;F.quad(m-u,m+u,y-.0022,y+.0022,.0150,'plain',GLS*2.4)
    elif kind==1:
        F.box(m-q,m+q,.33,.83,0,.012,'metal',c*.80,.004)
        for i in range(8):
            y=.365+i*.054
            for s in (1,-1): z0,z1=s*(LT+.013),s*(LT+.030);P=[(m-q+.03,y,z1),(m+q-.03,y,z1),(m+q-.03,y+.044,z0),(m-q+.03,y+.044,z0)];g.quad(*(P if s>0 else [P[1],P[0],P[3],P[2]]),'metal',c*1.08);P=[(m-q+.03,y,z0),(m+q-.03,y,z0),(m+q-.03,y,z1),(m-q+.03,y,z1)];g.quad(*(P if s>0 else P[::-1]),'plain',DRK)
        for s in (1,-1): z=s*LT;g.join(_disc(.135,.105,c),mv(m,1.58,z,ry=0 if s>0 else math.pi))
    elif kind==2:
        for i in range(4): x=a+.10+(b-a-.20)*(i+.5)/4;F.box(x-.045,x+.045,.10,h-.12,0,.010,'metal',c*1.04,.007,k=.12)
    else:
        F.box(m-q,m+q,.33,.86,0,.011,'metal',c*1.05,.006,k=.12);y0,y1=1.08,h-.20;F.box(m-q-.02,m+q+.02,y0-.03,y1+.03,0,.012,'metal',c*.74,.004)
        for x0,x1 in ((m-q+.01,m-.012),(m+.012,m+q-.01)): F.quad(x0,x1,y0,y1,.0132,'plain',np.array([GLS*.6,GLS*.8,GLS*2.,GLS*1.6]),k=.95)
    _lever(g,hx_,1.03,-1);_hinges(g,h)
    if ast: F.box(b-.024,b+.026,.012,h-.004,.001,.006,'metal',c*.92)
    return g
def _disc(R,r,c):
    """round window with a ring, faces +z"""
    g=G();L=G();L.lathe([(r,0),(r,.012),(R-.01,.015),(R,.008),(R,0)],'metal',np.asarray(c)*.7,12);L.lathe([(0,.009),(r,.009)][::-1],'plain',GLS*1.2,12,k=.9);g.join(L,mv(0,0,0,rx=math.pi/2));return g
def _ring(g,x,y,s,c=IRON,t=LT):
    F=_S(g,t);F.box(x-.034,x+.034,y+.015,y+.095,0,.008,'metal',c)
    for q in (1,-1): z=q*(t+.024);g.tube([(x+.052*math.sin(a),y-.052*math.cos(a),z) for a in np.linspace(.0,2*np.pi,8)],.0095,'metal',c*1.35,4)
def lfW(w,h,c=TEAL,wt=W,kind=0,ast=0,seed=0):
    """wooden leaf; kind 0 boards on iron straps with rows of nails, 1 frame with sunk panels, 2 battens with nails"""
    g=G();c=np.asarray(hx(c),float);r=rnd(seed+int(w*100));a,b=-.026,w-.026;F=_S(g);ir=IRON*1.15
    if kind!=1:
        n=max(3,round((b-a)/.165));q=(b-a)/n
        for i in range(n): e=.0015*(r.random()*2);g.plank(a+i*q,a+(i+1)*q,.012,h,-LT+e,LT-e,r,c*(.88+.20*r.random()),'pwood',0,skip=('' if i==0 else 'l')+('' if i==n-1 else 'r'))
        # ledges and a brace on the inner face
        for y in (h*.13,h*.50,h*.86): g.plank(a+.03,b-.03,y-.055,y+.055,-LT-.026,-LT+.001,r,c*.86,'pwood',0,skip='f')
        for y0,y1 in ((h*.13+.055,h*.50-.055),(h*.50+.055,h*.86-.055)): P=[(a+.05,y0,-LT-.022),(a+.15,y0,-LT-.022),(b-.05,y1,-LT-.022),(b-.15,y1,-LT-.022)];g.quad(P[1],P[0],P[3],P[2],'pwood',c*.90,n=(0,0,-1.));[g.quad((u[0],u[1],-LT),(u[0],u[1],-LT-.022),(v[0],v[1],-LT-.022),(v[0],v[1],-LT),'pwood',c*.7) for u,v in ((P[0],P[3]),(P[2],P[1]))]
    else:
        g.plank(a,b,.012,h,-LT+.012,LT-.012,r,c*.84,'pwood',0,skip='lrtb');s=.095;Y=[.012,.20,h*.47-.05,h*.47+.05,h-.10,h]
        for x0,x1 in ((a,a+s),(b-s,b)): g.plank(x0,x1,.012,h,-LT,LT,r,c*(.95+.08*r.random()),'pwood',0)
        for y0,y1 in ((Y[0],Y[1]),(Y[2],Y[3]),(Y[4],Y[5])): g.plank(a+s,b-s,y0,y1,-LT,LT,r,c*(.95+.08*r.random()),'pwood',0,skip='lr')
        for y0,y1 in ((Y[1],Y[2]),(Y[3],Y[4])): F.box(a+s+.035,b-s-.035,y0+.035,y1-.035,-.012,-.002,'pwood',c*1.04,.012)
    if kind==0:
        for y in (h*.13,h*.86):
            F.box(-.012,w*.74,y-.026,y+.026,0,.006,'metal',ir,sides=(1,));g.join(_cap(.040,.008,ir),mv(w*.74,y,LT))
            for i in range(4): g.join(_cap(.012,.012,ir*1.5),mv(.05+i*w*.20,y,LT+.006))
        m=max(3,round(w/.17))
        for y in (h*.33,h*.50,h*.68):
            for i in range(m): g.join(_cap(.017,.016,ir*1.3),mv(a+.06+(b-a-.12)*i/(m-1),y,LT))
    elif kind==2:
        for y in (h*.14,h*.5,h*.84):
            g.plank(a+.02,b-.02,y-.062,y+.062,LT-.001,LT+.024,r,c*.86,'pwood',0,skip='k');m=max(3,round(w/.22))
            for i in range(m): g.join(_cap(.016,.014,ir*1.4),mv(a+.08+(b-a-.16)*i/(m-1),y,LT+.024))
    if kind!=0: _hinges(g,h,c=ir,ys=(.14,.84))
    _ring(g,b-.10,h*.465,-1,t=LT+(.024 if kind==2 else 0))
    if ast: g.plank(b-.024,b+.026,.014,h-.004,LT,LT+.012,r,c*.92,'pwood',0,skip='k');g.plank(b-.024,b+.026,.014,h-.004,-LT-.012,-LT,r,c*.92,'pwood',0,skip='f')
    return g
def _cap(r,d,c):
    """head of a nail, faces +z"""
    g=G();A=np.linspace(0,2*np.pi,7)[:-1]+.3;P=[(r*math.cos(a),r*math.sin(a),0) for a in A];g.add(P+[(0,0,d)],[(math.cos(a)*.8,math.sin(a)*.8,.6) for a in A]+[(0,0,1.)],[(p[0],p[1]) for p in P]+[(0,0)],[(i,(i+1)%6,6) for i in range(6)],'metal',c);return g
# ------------------------------------------------------------- frames
def frS(w,h,d,c=None,wt=W,wl='brick',z0=None):
    """hole of a steel door: reveal, threshold, frame flush with its back"""
    g=G();c=SBL if c is None else np.asarray(c);reveal(g,w,h,d,wt,wl,True,True);f=.05;g.box(-w/2,w/2,-.004,.010,-d,.03,'metal',GAL*.75,skip='kb')
    for x0,x1,y0,y1,s in ((-w/2,-w/2+f,0,h,'klb'),(w/2-f,w/2,0,h,'krb'),(-w/2+f,w/2-f,h-f,h,'ktlr')): g.box(x0,x1,y0,y1,-d,-d+.09,'metal',c*.72,skip=s.replace('k',''))
    return g
def frW(w,h,d,c=TEAL,wt=PL,ri=0.,sn=1,wl='plaster',seed=0,l='pwood'):
    """hole of a wooden door: niche, frame, coloured glass under the round top, stones round it"""
    g=G();c=np.asarray(c);reveal(g,w,h,d,wt,wl,top=ri==0);hd=h-ri
    for x0,x1,s in ((-w/2,-w/2+.05,'lb'),(w/2-.05,w/2,'rb')): g.box(x0,x1,0,hd,-d,-d+.09,l,c*.8,skip=s)
    g.box(-w/2+.05,w/2-.05,hd-.06,hd+(.04 if ri else 0),-d,-d+.10,l,c*.8,skip='lr')
    if ri:
        x,y=arcpts(w,hd,ri,12,.25)
        for i in range(12): g.quad((x[i],hd,-d+.02),(x[i+1],hd,-d+.02),(x[i+1],y[i+1],-d+.02),(x[i],y[i],-d+.02),'plain',GLS,n=(0,0,1),k=.6)
        for a in np.linspace(.25,np.pi-.25,6): p=(-math.cos(a)*w*.47,hd+math.sin(a)*ri*.92,-d+.04);g.tube([(0,hd,-d+.04),p],.016,l,c*.85,4)
        spandrel(g,w,hd,ri,h,0,wl,wt,12,.25);intrados(g,w,hd,ri,-d,0,wl,np.asarray(wt)*.96,12,.25)
    if sn==1:
        if ri: voussoir(g,w,hd,ri,0,.05,.22,11,.25,legs=hd,seed=seed)
        else: voussoir(g,w,hd,0,0,.05,.2,1,0,legs=hd,seed=seed);g.box(-w/2-.26,w/2+.26,h,h+.24,-.02,.07,'ashlar',STO,.014,skip='k');g.box(-w/2-.34,w/2+.34,h+.24,h+.32,-.02,.14,'ashlar',STO*1.05,.014,skip='k')
    elif sn==2: g.box(-w/2-.18,w/2+.18,h,h+.2,-.04,.04,'wood',WDK*1.2,.01,skip='k')
    g.box(-w/2-.12,w/2+.12,-.02,.05,-.06,.26,'ashlar',STO*.95,.012,skip='kb');return g
def frP(w,h,c=None,ri=0.,kind='S',b=.05,d=.10):
    """frame inside a passage, origin on its middle; ri = glass under a round top"""
    g=G();c=np.asarray(hx('5a6a72') if c is None else hx(c),float);l='metal' if kind=='S' else 'pwood';hd=h-ri
    for x0,x1 in ((-w/2,-w/2+b),(w/2-b,w/2)): g.box(x0,x1,0,hd,-d/2,d/2,l,c*.8,skip='b')
    g.box(-w/2+b,w/2-b,hd-b,hd,-d/2,d/2,l,c*.8,skip='lr'+('' if ri else 't'));g.box(-w/2,w/2,-.004,.008,-d/2-.03,d/2+.03,'metal' if kind=='S' else l,(GAL if kind=='S' else c)*.75,skip='b')
    if ri:
        x,y=arcpts(w,hd,ri,12,.25)
        for q in (1,-1):
            for i in range(12): P=[(x[i],hd,q*.012),(x[i+1],hd,q*.012),(x[i+1],y[i+1],q*.012),(x[i],y[i],q*.012)];g.quad(*(P if q>0 else P[::-1]),'plain',GLS*(1.2+.5*(i%2)),n=(0,0,float(q)),k=.6)
        for a in np.linspace(.0,np.pi,7): p=(-math.cos(a)*w*.485,hd+.01+math.sin(a)*ri*.95,0);g.tube([(0,hd,0),p],.022,l,c*.85,4)
        g.tube([(-math.cos(a)*w*.22,hd+math.sin(a)*ri*.42,0) for a in np.linspace(0,np.pi,9)],.018,l,c*.85,4);g.tube([(-math.cos(a)*(w/2-.02),hd+math.sin(a)*(ri-.02),0) for a in np.linspace(0,np.pi,13)],.03,l,c*.8,4)
    return g
def tun(w,h,th,d,c=None,wt=W,wl='brick',steel=1):
    """door right through a wall: d = where the leaves stand; metal angles on the far side; a wooden door brings its own frame, here is only the rest of the hole"""
    g=G();c=SBL if c is None else np.asarray(c);Z=np.linspace(0 if steel else -d,-th,3)
    for z0,z1 in zip(Z[:-1],Z[1:]): L=G();reveal(L,w,h,z0-z1,wt,wl,True,True);g.join(L,mv(0,0,z0))
    f=.05
    if steel:
        for x0,x1,y0,y1,s in ((-w/2,-w/2+f,0,h,'lb'),(w/2-f,w/2,0,h,'rb'),(-w/2+f,w/2-f,h-f,h,'tlr')): g.box(x0,x1,y0,y1,-d,-d+.09,'metal',c*.72,skip=s)
        g.box(-w/2,w/2,-.004,.010,-d-.06,-d+.12,'metal',GAL*.75,skip='b')
    l='metal' if steel else 'pwood'
    for x0,x1,y0,y1 in ((-w/2-.07,-w/2+.012,0,h+.07),(w/2-.012,w/2+.07,0,h+.07),(-w/2+.012,w/2-.012,h-.012,h+.07)): g.box(x0,x1,y0,y1,-th-.018,-th+.03,l,c*.8,skip='f')
    return g
def boards(w,h,seed=0):
    """planks nailed across a door that is closed for good"""
    g=G();r=rnd(seed)
    for i,(y,a) in enumerate(((h*.30,.10),(h*.52,-.13),(h*.72,.07))):
        L=G();l=w/2+.16+.06*r.random();L.plank(-l,l,-.085,.085,.012+.022*(i%2),.036+.022*(i%2),r,WD*(.72+.2*r.random()),'wood',0,skip='k')
        for s in (-1,1):
            for q in (-.03,.035): L.join(_cap(.011,.007,IRON*1.6),mv(s*(l-.09)+q*.7,q,.036+.022*(i%2)))
        c,s_=math.cos(a),math.sin(a);M=np.array([[c,-s_,0,0],[s_,c,0,y],[0,0,1.,0]]);g.join(L,M)
    return g
# ------------------------------------------------------------- what is behind the door
def room(x0,x1,D,H,w,h,st,seed=0):
    """inner faces of a closet: x across, z 0 at the door .. -D; st=(floor layer, tint, wall layer, tint of the lower part, tint of the upper part, height of the lower part)"""
    g=G();fl,ft,wl,w1,w2,wh=st;ft,w1,w2=(np.asarray(hx(q),float) for q in (ft,w1,w2));cut=lambda a,b,s=.5:np.linspace(a,b,max(1,int(math.ceil(abs(b-a)/s)))+1)
    X=cut(x0,x1);Z=cut(0,-D);Y=np.concatenate([cut(0,wh)[:-1],cut(wh,H)])
    def face(U,V_,f,l,t,n):
        for a,b in zip(U[:-1],U[1:]):
            for c,d in zip(V_[:-1],V_[1:]): P=[f(a,c),f(b,c),f(b,d),f(a,d)];q=t((c+d)/2);g.quad(*P,l,q,n=n,uv=[(a,c),(b,c),(b,d),(a,d)])
    tw=lambda y:w1 if y<wh else w2
    face(X,Z,lambda a,c:(a,0,c),fl,lambda y:ft,(0,1.,0));face(X,Z,lambda a,c:(a,H,c),wl,lambda y:w2*.94,(0,-1.,0))
    face(X,Y,lambda a,c:(a,c,-D),wl,tw,(0,0,1.));face(Z,Y,lambda a,c:(x0,c,a),wl,tw,(1.,0,0));face(Z,Y,lambda a,c:(x1,c,a),wl,tw,(-1.,0,0))
    Yh=np.unique(np.concatenate([Y,[h]]))
    for a,b,V_ in ((x0,-w/2,Yh),(w/2,x1,Yh),(-w/2,w/2,Yh[Yh>=h-1e-6])): face(cut(a,b),V_,lambda a,c:(a,c,0),wl,tw,(0,0,-1.))
    # line between the colours and a skirting board
    for y0,y1,t,e in ((wh-.02,wh+.025,w1*.62,.006),(0,.10,w1*.5,.012)):
        g.box(x0,x1,y0,y1,-D,-D+e,'plain',t,skip='klrb');g.box(x0,x0+e,y0,y1,-D,0,'plain',t,skip='lfkb');g.box(x1-e,x1,y0,y1,-D,0,'plain',t,skip='rfkb')
    F=g
    # winding by the wanted normal
    g.fin();V=g.V;f=g.F;n=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]);bad=(n*g.N[f[:,0]]).sum(1)<0;g.F[bad]=g.F[bad][:,[0,2,1]];return g
def _can(g,x,y,z,r,h,t,l='metal'): g.lathe([(0,y),(r,y),(r,y+h),(r*.9,y+h+.004),(0,y+h+.004)],l,t,9,c=(x,z))
def shelfC(w,h,d,seed=0,metal=1,kind=0):
    """rack at the back wall full of small things; back at z=0, front to +z"""
    g=G();r=rnd(seed);c=hx('8a9598') if metal else WD*.74;l='metal' if metal else 'wood';p=lambda *a,**k:g.box(*a,l,c,**k) if metal else g.plank(*a,r,c,**k);n=max(3,round(h/.45))
    for x in (-w/2,w/2-.035):
        for z in (.01,d-.045): p(x,x+.035,0,h,z,z+.035)
    for i in range(n):
        y=.12+i*(h-.17)/(n-1);p(-w/2+.004,w/2-.004,y-.022,y,.012,d-.012)
        if i==n-1 and r.random()<.4: continue
        x=-w/2+.05;top=(h-.17)/(n-1)-.05 if i<n-1 else .3
        while x<w/2-.10:
            q=r.random();a=.12+.20*r.random();a=min(a,w/2-.05-x);hh=min(top,.10+.22*r.random());dd=min(d-.06,.16+.16*r.random())
            if a<.09: break
            if q<.45: g.join(crb(a,hh,dd,r),mv(x+a/2,y,d*.5,ry=(r.random()-.5)*.14))
            elif q<.72:
                m=max(1,int(a/.10));t=hx(('8a3a2a','3a5a74','c8a030','5a6a4a','b8b4a8','c8662a')[r.integers(6)])
                for j in range(m): _can(g,x+.05+j*.10,y,d*.5+(r.random()-.5)*.08,.042,min(top,.10+.05*r.random()),t*(.85+.3*r.random()),'metal' if r.random()<.6 else 'plain')
            elif q<.86: t=hx(('4a5a3a','2f3d4a','7a5a3a')[r.integers(3)]);g.box(x,x+a,y,y+hh*.7,d*.5-dd/2,d*.5+dd/2,'metal' if metal else 'cloth',t,.008,skip='b');g.box(x+a*.3,x+a*.7,y+hh*.7,y+hh*.7+.018,d*.5-.012,d*.5+.012,'metal',t*.6)
            x+=a+.03+.10*r.random()
    return g
def eboard(seed=0):
    """switch board on a wall with pipes of cables; back at z=0"""
    g=G();r=rnd(seed);c=hx('8f999c');g.box(-.36,.36,.70,1.62,0,.16,'metal',c,.008,skip='k');D=G();D.box(0,.70,.0,.90,0,.02,'metal',c*1.05,.005);D.quad((.22,.52,.0215),(.48,.52,.0215),(.35,.76,.0215),(.35,.76,.0215),'plain',YEL);D.quad((.335,.565,.0225),(.365,.565,.0225),(.355,.70,.0225),(.345,.70,.0225),'plain',DRK);g.join(D,mv(-.35,.71,.16,ry=-.0))
    for i in range(5): x=-.28+i*.12;g.box(x,x+.05,1.62,H_e,.03,.08,'metal' if i%2 else 'plain',(c*.7,DRK*1.5,hx('a8482a'))[i%3],skip='ktb') if (H_e:=2.36) else 0
    g.box(-.62,-.42,1.05,1.45,0,.12,'metal',hx('5f6f78'),.006,skip='k');g.quad((-.58,1.28,.1215),(-.46,1.28,.1215),(-.46,1.38,.1215),(-.58,1.38,.1215),'plain',hx('b8c8a8'));g.tube([(-.42,1.2,.05),(-.39,1.2,.05),(-.36,1.2,.05)],.015,'metal',c*.7,5);g.box(-.60,-.44,.55,.95,0,.09,'metal',c*.8,.006,skip='k');g.tube([(-.52,.95,.04),(-.52,1.05,.04)],.016,'metal',c*.7,5);return g
def valves(w=1.4,seed=0):
    """pipes along the back wall with wheels; back at z=0"""
    g=G();r=rnd(seed)
    for i,(y,q,t) in enumerate(((.38,.07,'9a4a34'),(.78,.05,'4a6a7a'),(1.75,.09,'b8b4a4'))): t=hx(t);g.tube([(-w/2,y,.16),(w/2,y,.16)],q,'metal',t,8);[g.lathe([(q*1.45,-.018),(q*1.45,.018)],'metal',t*.8,8) if 0 else g.tube([(x-.02,y,.16),(x+.02,y,.16)],q*1.45,'metal',t*.8,8) for x in (-w*.30,w*.32)]
    for x,y0,y1,q,t in ((-w*.12,.38,1.75,.045,'9a4a34'),(w*.16,.78,2.3,.04,'4a6a7a')): g.tube([(x,y0,.16),(x,y1,.16)],q,'metal',hx(t)*.95,7)
    for x,y,t in ((-w*.12,1.12,'b8402e'),(w*.16,1.36,'c8a030')):
        a=np.linspace(0,2*np.pi,11);g.tube([(x+.105*math.cos(b),y+.105*math.sin(b),.27) for b in a],.013,'metal',hx(t),5);g.tube([(x,y,.16),(x,y,.275)],.014,'metal',GAL,5)
        for b in (0,1.05,2.09): g.tube([(x-.10*math.cos(b),y-.10*math.sin(b),.27),(x+.10*math.cos(b),y+.10*math.sin(b),.27)],.008,'metal',hx(t),4)
    g.join(_disc(.075,.06,GAL),mv(-w*.30,1.42,.14));g.tube([(-w*.30,.78,.16),(-w*.30,1.36,.15)],.014,'metal',GAL,5);return g
def mop(seed=0):
    """bucket with a mop, leans to the wall behind (z=0)"""
    g=G();r=rnd(seed);t=hx(('6a7a82','a8482a')[seed%2]);g.lathe([(0,.012),(.115,.012),(.15,.27),(.158,.275),(.145,.262),(.112,.04),(0,.04)],'metal',t,11,c=(0,.24));g.tube([(.04,.10,.24),(.10,1.38,.05)],.014,'wood',WD*.8,5);g.lathe([(0,.03),(.07,.04),(.08,.10),(.03,.20),(0,.21)],'cloth',hx('b8b0a0'),8,c=(.04,.24));return g
def exting(seed=0):
    g=G();t=hx('b02a22');g.lathe([(0,0),(.075,0),(.08,.02),(.08,.40),(.06,.46),(.025,.49),(.025,.53),(0,.53)],'metal',t,11,c=(0,.10));g.box(-.05,.03,.53,.555,.085,.115,'metal',DRK*1.4);g.tube([(.02,.52,.10),(.10,.46,.11),(.105,.20,.12)],.012,'plain',DRK,5);g.quad((-.05,.17,.182),(.05,.17,.182),(.05,.32,.182),(-.05,.32,.182),'plain',W*.9);return g
def bulbC(seed=0):
    """bare bulb under the ceiling, origin at the ceiling"""
    g=G();g.lathe([(0,0),(.045,0),(.045,-.03),(.02,-.05),(.02,-.10),(0,-.10)][::-1],'plain',DRK*1.4,8);g.lathe([(0,-.20),(.030,-.185),(.036,-.155),(.024,-.115),(.016,-.10)],'plain',hx('ffdca0'),8,k=-1.);return g
