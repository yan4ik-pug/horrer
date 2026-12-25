"""stones of the ruins: carved by distance fields (heads, serpents, idols) and laid from blocks (steles, altars, columns, combs, masks)"""
from kitj import *
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
import fast_simplification as FS_
MOS,LAT,REL=hx('d9d5c6'),hx('cbbfae'),hx('d6d0be')
def _v(c): return np.asarray(c,float)
def sph(P,c,r): return np.linalg.norm(P-_v(c),axis=-1)-r
def ell(P,c,r): q=P-_v(c);r=_v(r);a=np.linalg.norm(q/r,axis=-1);b=np.linalg.norm(q/(r*r),axis=-1)+1e-9;return a*(a-1)/b
def cap_(P,a,b,r,r1=None):
    a,b=_v(a),_v(b);d=b-a;t=np.clip(((P-a)@d)/(d@d+1e-12),0,1);R=r if r1 is None else r+(r1-r)*t;return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-R
def arc_(P,L,r): 
    """thick line through points"""
    d=None
    for a,b in zip(L[:-1],L[1:]): q=cap_(P,a,b,r);d=q if d is None else np.minimum(d,q)
    return d
def bx_(P,c,h,r=.03,R=None):
    q=P-_v(c)
    if R is not None: q=q@R
    q=np.abs(q)-(_v(h)-r);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def cyl_(P,c,r,h,ax=1,e=.02):
    q=P-_v(c);k=[i for i in range(3) if i!=ax];a=np.hypot(q[...,k[0]],q[...,k[1]])-r+e;b=np.abs(q[...,ax])-h+e;return np.minimum(np.maximum(a,b),0)+np.hypot(np.maximum(a,0),np.maximum(b,0))-e
def U_(a,b,k=.05): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def S_(a,b,k=.05): return -U_(-a,b,k)
def mir(P): Q=P.copy();Q[...,0]=np.abs(Q[...,0]);return Q
def rot_(ax,a):
    c,s=math.cos(a),math.sin(a);return np.array({0:[[1,0,0],[0,c,-s],[0,s,c]],1:[[c,0,s],[0,1,0],[-s,0,c]],2:[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def wear(P,seed,a=.02,f=2.6):
    """soft noise: lost sharpness and small hollows"""
    r=rnd(seed);d=0
    for k in range(4): K=r.normal(size=3)*f*(1.7**k);d=d+np.sin(P@K+r.random()*6.28)*np.sin(P@np.roll(K,1)*.8+r.random()*6.28)/1.6**k
    return d*a
def chips(P,d,seed,lo,hi,n=4,R=.35):
    """pieces that broke off at edges"""
    r=rnd(seed+5);lo,hi=_v(lo),_v(hi)
    for i in range(n):
        c=lo+(hi-lo)*r.random(3);k=int(r.integers(3));c[k]=(lo,hi)[int(r.integers(2))][k];q=r.normal(size=3);q/=np.linalg.norm(q);w=R*(.5+.7*r.random());s=np.linalg.norm(P-c,axis=-1)-w+.16*w*np.sin(P@(q*9/w)+i);d=S_(d,s,.03)
    return d
def sculpt(f,lo,hi,res=.03,n=900,l='moss',t=MOS,flat=.0,sc=1.,shade=.9):
    """mesh of f(P)<0 with n triangles; normals come from the fine shape; hollows get darker"""
    lo,hi=_v(lo),_v(hi);N=np.ceil((hi-lo)/res).astype(int)+1;ax=[lo[i]+res*np.arange(N[i]) for i in range(3)];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1);D=f(P).astype(np.float32);D[[0,-1]]=np.maximum(D[[0,-1]],.01);D[:,:,[0,-1]]=np.maximum(D[:,:,[0,-1]],.01);D[:,-1]=np.maximum(D[:,-1],.01)
    V,F,_,_=marching_cubes(np.pad(D,((0,0),(1,0),(0,0)),constant_values=.01),0.);V[:,1]-=1;V=V.astype(np.float32);F=F[:,::-1].astype(np.int32) if 0 else F.astype(np.int32)
    for ag in (4,6,7,8,9,10):
        if len(F)>n*1.05: V,F=FS_.simplify(V,np.asarray(F,np.int32),target_count=n,agg=ag)
    V=np.asarray(V,float);Gd=[np.gradient(D,axis=i) for i in range(3)];Q=np.clip(V,0,np.array(D.shape)-1).T;Nn=np.stack([map_coordinates(q,Q,order=1,mode='nearest') for q in Gd],1);Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-9
    # hollows: the shape blurred is still inside
    from scipy.ndimage import gaussian_filter
    B=gaussian_filter(D,3.);h=map_coordinates(B-D,Q,order=1,mode='nearest')/res;T=np.clip(1+shade*np.clip(-h*.0+(-h),-.45,.12)*.9,.45,1.12) if 0 else np.clip(1+shade*np.clip(h,-.5,.12),.5,1.12)
    V=V*res+lo;c=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    if (c*Nn[F].mean(1)).sum(1).mean()<0: F=F[:,::-1]
    g=G();skin(g,V,F,l,np.asarray(t)[None]*T[:,None],flat,Nn,sc);return g
def fhead(seed=0):
    """giant head with a band, closed eyes and ear discs"""
    def f(P):
        Q=mir(P);d=ell(P,(0,1.10,-.05),(1.0,1.42,1.02));d=U_(d,bx_(P,(0,.55,.10),(.74,.70,.78),.30),.22)
        d=U_(d,ell(Q,(.52,.98,.62),(.34,.34,.30)),.16)                    # cheeks
        d=U_(d,arc_(Q,[(0,1.52,.98),(.34,1.60,.90),(.74,1.44,.62)],.115),.10)   # brow
        d=S_(d,ell(Q,(.42,1.27,1.02),(.30,.17,.20)),.08);d=U_(d,ell(Q,(.42,1.25,.80),(.235,.125,.115)),.03);d=S_(d,arc_(Q,[(.20,1.235,.96),(.42,1.185,.99),(.64,1.235,.90)],.022),.02)
        d=U_(d,cap_(P,(0,1.46,.94),(0,1.02,1.20),.10,.17),.08);d=U_(d,sph(Q,(.17,.97,1.08),.135),.07);d=S_(d,sph(Q,(.12,.87,1.16),.055),.03)
        d=U_(d,arc_(Q,[(0,.69,1.10),(.22,.71,1.05),(.42,.64,.86)],.105),.04);d=U_(d,arc_(Q,[(0,.47,1.07),(.20,.48,1.01),(.40,.58,.86)],.115),.04);d=S_(d,arc_(Q,[(0,.585,1.22),(.22,.60,1.14),(.46,.61,.90)],.028),.03)
        d=U_(d,ell(P,(0,.20,.84),(.34,.20,.26)),.12)
        d=U_(d,cyl_(P*[1,1,1],(0,1.94,-.05),1.07,.17,1,.06),.03);d=U_(d,ell(P,(0,2.05,-.05),(1.0,.62,1.0)),.05)       # band and cap
        for a in (-1.05,-.52,.52,1.05): d=U_(d,bx_(P,(1.07*math.sin(a),1.94,-.05+1.07*math.cos(a)),(.13,.12,.07),.03,rot_(1,a)),.02)
        d=U_(d,bx_(P,(0,2.02,1.02),(.27,.30,.13),.05),.03);d=S_(d,cyl_(P,(0,2.02,1.17),.19,.04,2),.02);d=U_(d,cyl_(P,(0,2.02,1.12),.10,.06,2,.03),.02)
        d=U_(d,bx_(Q,(.98,1.16,-.02),(.13,.42,.24),.10),.05);d=U_(d,cyl_(Q,(1.08,.84,.06),.21,.10,0,.04),.02);d=S_(d,cyl_(Q,(1.20,.84,.06),.11,.05,0),.02)
        d=d+wear(P,seed+11,.016);return chips(P,d,seed,(-1,.4,-1),(1,2.5,1),4,.42)
    return mossy(sculpt(f,(-1.3,-.12,-1.2),(1.3,2.75,1.4),.036,2100,'moss',MOS),.95,.45,.9,seed,low=.35)
def fserp(seed=0,s=1.):
    """head of a snake with a ring of feathers, at the foot of a stair; looks to +z"""
    def f(P):
        Q=mir(P);d=bx_(P,(0,.52,-.62),(.43,.52,.56),.09)
        d=U_(d,bx_(P,(0,.83,.36),(.37,.18,.62),.12,rot_(0,.07)),.08);d=U_(d,bx_(P,(0,.86,.92),(.30,.15,.16),.10),.10);d=U_(d,bx_(P,(0,.18,.32),(.35,.14,.62),.09,rot_(0,-.07)),.08)
        d=S_(d,bx_(P,(0,.485,.86),(.27,.135,.66),.05),.03);d=U_(d,bx_(P,(0,.345,.66),(.11,.03,.50),.025,rot_(0,-.10)),.02);d=U_(d,bx_(P,(0,.30,1.12),(.085,.025,.10),.02,rot_(0,.25)),.02)
        for z in (.40,.60,.80): d=U_(d,cap_(Q,(.285,.70,z),(.285,.51,z+.03),.072,.030),.02);d=U_(d,cap_(Q,(.275,.27,z-.08),(.275,.43,z-.05),.062,.028),.02)
        d=U_(d,cap_(Q,(.19,.72,.98),(.18,.40,1.05),.082,.028),.02);d=U_(d,cap_(P,(0,.74,1.04),(0,.56,1.07),.06,.03),.02)
        d=U_(d,sph(Q,(.36,.97,.22),.13),.02);d=U_(d,arc_(Q,[(.33,1.00,.50),(.38,1.14,.34),(.40,1.17,.14),(.40,1.05,-.02),(.40,.88,-.02)],.062),.03);d=S_(d,sph(Q,(.465,.975,.24),.055),.015);d=S_(d,sph(Q,(.13,.98,1.075),.055),.03);d=U_(d,arc_(Q,[(.06,1.02,.95),(.15,1.10,.84),(.24,1.02,.78)],.05),.03)
        for i in range(6):
            a=-.10+i*.335;c,q=math.cos(a),math.sin(a);rx,ry=.43+.30*1.,.52+.30;o=(rx*c*.98,.54+ry*q*.92,-.30-.02*(i%2));d=U_(d,bx_(Q,o,(.105,.24,.05),.045,rot_(2,-(math.pi/2-a))),.02);d=S_(d,bx_(Q,(o[0],o[1],o[2]+.055),(.014,.20,.02),.008,rot_(2,-(math.pi/2-a))),.01)
        d=d+wear(P,seed+23,.009,3.4);return chips(P,d,seed,(-.5,.1,-1),(.5,1.1,1.1),2,.20)
    return mossy(sculpt(lambda P:f(P/s)*s,(-1.12*s,-.1*s,-1.25*s),(1.12*s,1.70*s,1.32*s),.029*s,1500,'moss',MOS),.8,.5,.92,seed,low=.25)
def fidol(seed=0,k=0):
    """seated guard with hands on the knees; k=1 hands hold a bowl"""
    def f(P):
        Q=mir(P);d=bx_(P,(0,.86,-.10),(.40,.46,.28),.16);d=U_(d,bx_(P,(0,.44,-.06),(.46,.16,.34),.12),.08);d=U_(d,cap_(Q,(.40,1.18,-.10),(.52,.84,.10),.135,.115),.06)
        if k: d=U_(d,cap_(Q,(.52,.84,.10),(.17,.80,.42),.11,.095),.05);d=U_(d,cyl_(P,(0,.90,.44),.25,.10,1,.04),.03);d=S_(d,ell(P,(0,1.02,.44),(.18,.10,.18)),.02)
        else: d=U_(d,cap_(Q,(.52,.84,.10),(.36,.60,.44),.11,.09),.05);d=U_(d,ell(Q,(.35,.56,.50),(.12,.07,.12)),.03)
        d=U_(d,cap_(Q,(.30,.42,.05),(.36,.46,.44),.17,.15),.05);d=U_(d,cap_(Q,(.36,.44,.46),(.34,.08,.44),.14,.12),.05);d=U_(d,bx_(Q,(.34,.06,.56),(.14,.07,.20),.05),.03)
        d=U_(d,bx_(P,(0,1.62,.02),(.36,.34,.32),.15),.05);d=U_(d,cap_(P,(0,1.70,.32),(0,1.54,.42),.06,.09),.04);d=S_(d,ell(Q,(.17,1.68,.38),(.11,.075,.07)),.03);d=U_(d,sph(Q,(.17,1.675,.315),.062),.015);d=S_(d,bx_(P,(0,1.42,.36),(.19,.045,.08),.03),.02)
        for x in (.045,.135): d=U_(d,bx_(Q,(x,1.435,.325),(.032,.04,.03),.01),.01)
        d=U_(d,arc_(Q,[(0,1.80,.34),(.17,1.83,.33),(.33,1.76,.22)],.055),.03);d=U_(d,cyl_(Q,(.41,1.56,.03),.13,.07,0,.03),.02)
        d=U_(d,bx_(P,(0,1.98,.0),(.47,.10,.38),.05),.03);d=U_(d,bx_(P,(0,2.20,-.02),(.36,.17,.28),.07),.03);d=U_(d,bx_(P,(0,2.40,-.02),(.22,.12,.18),.05),.03);d=U_(d,cyl_(P,(0,2.16,.27),.12,.05,2,.02),.02)
        for a in (-.62,.62): d=U_(d,bx_(P,(.52*math.sin(a)*1.25,2.22+.02,-.05),(.075,.32,.05),.03,rot_(2,-a*.7)),.02)
        d=U_(d,cyl_(P,(0,1.20,.18),.17,.05,2,.02),.02);d=d+wear(P,seed+31,.010,3.);return chips(P,d,seed,(-.5,.3,-.4),(.5,2.4,.5),3+seed%3,.22)
    g=mossy(sculpt(f,(-.86,-.02,-.62),(.86,2.62,.86),.029,1500,'moss',MOS),.85,.5,.92,seed,low=.2);b=G();b.box(-.72,.72,-.55,-.10,-.62,.86,'relief',REL,.03,skip='b');b.box(-.82,.82,-.12,.015,-.72,.96,'moss',MOS,.03);b.box(-.86,.86,-.70,-.50,-.76,1.0,'moss',MOS*.92,.03,skip='b');mossy(b,.6,.5,.9,seed);h=G();h.join(g,mv(0,.70,0));h.fin();q=G();q.join(b,mv(0,.70,0));q.fin();return two(q,h)
def two(*L):
    """joins finished pieces and keeps their moss"""
    g=G();S=[]
    for a in L: a.fin();s=getattr(a,'Sn',None);S.append(np.zeros(len(a.V)) if s is None else np.asarray(s));g.join(a)
    g.fin();g.Sn=np.concatenate(S);return g
def fjag(seed=0):
    """cat of stone that lies and watches, looks to +z; traces of red paint"""
    def f(P):
        Q=mir(P);d=bx_(P,(0,.46,-.20),(.36,.30,.82),.22);d=U_(d,ell(Q,(.36,.40,-.70),(.20,.36,.42)),.06);d=U_(d,cap_(Q,(.40,.16,-.80),(.42,.12,-.28),.13,.115),.05)
        d=U_(d,ell(Q,(.33,.52,.46),(.19,.36,.28)),.07);d=U_(d,cap_(Q,(.34,.16,.36),(.32,.12,1.10),.135,.125),.05);d=U_(d,bx_(Q,(.32,.10,1.18),(.15,.10,.16),.07),.03)
        for x in (.24,.32,.40): d=S_(d,bx_(Q,(x,.10,1.35),(.010,.07,.08),.006),.01)
        d=U_(d,bx_(P,(0,.92,.62),(.31,.29,.30),.15),.12);d=U_(d,bx_(P,(0,.80,.90),(.215,.145,.16),.09),.05);d=S_(d,bx_(P,(0,.735,1.04),(.17,.042,.15),.03),.02);d=U_(d,cap_(Q,(.105,.79,1.02),(.105,.68,1.03),.036,.016),.01);d=U_(d,cap_(P,(0,.99,.86),(0,.91,1.05),.07,.075),.04)
        d=S_(d,ell(Q,(.175,.985,.94),(.095,.07,.09)),.02);d=U_(d,sph(Q,(.175,.985,.865),.062),.01);d=U_(d,cap_(Q,(.22,1.14,.56),(.27,1.27,.52),.10,.06),.03);d=S_(d,sph(Q,(.27,1.25,.61),.055),.02);d=U_(d,arc_(P,[(.10,.55,-1.0),(.40,.30,-1.16),(.62,.14,-.96),(.66,.12,-.60)],.075),.05)
        d=U_(d,cyl_(P,(0,.70,.62),.40,.055,1,.03),.03);r=rnd(3)
        for i in range(24): d=S_(d,cyl_(P,((r.random()-.5)*.62,.78,-.85+1.15*r.random()),.05,.035,1,.01),.01)
        return d+wear(P,seed+41,.008,3.)
    g=sculpt(f,(-.78,-.02,-1.32),(.78,1.42,1.42),.027,1700,'moss',MOS*np.array([1.12,.80,.68]));b=G();b.box(-.74,.74,-.42,.02,-1.3,1.48,'relief',REL,.03,skip='b');b.box(-.84,.84,-.56,-.38,-1.4,1.58,'moss',MOS*.94,.035,skip='b');b.fin();mossy(b,.7,.5,.92,seed,low=0);mossy(g,.6,.55,.95,seed);h=G();S=np.concatenate([b.Sn,g.Sn]);h.join(b,mv(0,.56,0));h.join(g,mv(0,.56,0));h.fin();h.Sn=S;return h
# ---------------------------------------------------------------- laid stones
def blk(g,x0,x1,y0,y1,z0,z1,l='moss',t=MOS,c=.035,seed=0,skip='',j=.02):
    """block with worn edges, slightly turned"""
    r=rnd(seed*7+int(abs(x0*13+y0*29+z0*7)*10));q=G();cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2;q.box(x0-cx,x1-cx,y0-cy,y1-cy,z0-cz,z1-cz,l,np.asarray(t)*(.88+.20*r.random()),c,skip=skip,uo=r.random(2)*3);g.join(q,mv(cx,cy,cz,ry=(r.random()-.5)*j*2,rx=(r.random()-.5)*j*.6,rz=(r.random()-.5)*j*.6))
def stele(seed=0,h=3.1,w=1.05,d=.52):
    """tall stone with a king on the front and signs at the sides"""
    def f(P):
        Q=mir(P);d_=bx_(P,(0,h/2,0),(w/2,h/2,d/2),.06);d_=np.maximum(d_,np.where(P[...,1]>h-.95,cyl_(P,(0,h-.95,0),.95,d,2,.02),-9.)) if seed%2 else S_(d_,bx_(P,(w*.55,h+.05,0),(.35,.30,1.),.02,rot_(2,.5)),.03)
        z=d/2;rel=np.minimum.reduce([bx_(P,(0,1.42,z),(.24,.42,.10),.05),bx_(P,(0,2.06,z),(.17,.20,.13),.07),bx_(P,(0,2.38,z),(.30,.10,.12),.03),bx_(P,(0,2.56,z),(.20,.10,.10),.03),bx_(P,(0,.98,z),(.33,.09,.13),.03),cap_(Q,(.10,.98,z+.02),(.13,.40,z+.02),.09),bx_(Q,(.15,.33,z),(.13,.05,.12),.02),cap_(Q,(.24,1.70,z+.03),(.36,1.36,z+.06),.065),cap_(Q,(.36,1.36,z+.06),(.10,1.30,z+.10),.055),cyl_(Q,(.25,2.04,z),.075,.10,2),bx_(P,(0,1.30,z+.05),(.34,.055,.07),.02),cap_(P,(0,2.10,z+.10),(0,1.98,z+.13),.03,.045)])
        for a in (.35,.8,1.25): rel=np.minimum(rel,cap_(Q,(.12,2.52,z+.02),(.12+.42*math.cos(a),2.52+.42*math.sin(a),z+.02),.05,.02))
        fr=np.maximum(np.abs(np.abs(P[...,0])-(w/2-.05))-.045,np.abs(P[...,2]-z)-.035);d_=U_(d_,np.maximum(rel,np.abs(P[...,1]-h/2)-h/2+.08),.02);d_=U_(d_,np.maximum(fr,P[...,1]-h+.25),.015);return chips(P,d_+wear(P,seed+51,.007,3.),seed,(-w/2,.3,-d/2),(w/2,h,d/2),3,.24)
    g=sculpt(f,(-w/2-.12,-.02,-d/2-.14),(w/2+.12,h+.08,d/2+.24),.026,820,'moss',MOS);b=G()
    # signs on the sides and on the back
    for sg in (-1,1): x=sg*(w/2+.006);P=[(x,.35,sg*-d*.36),(x,.35,sg*d*.36),(x,h-.75,sg*d*.36),(x,h-.75,sg*-d*.36)];P=P if sg<0 else P;b.quad(*([P[1],P[0],P[3],P[2]] if 0 else P),'relief',REL,uv=[(0,0),(d*.72,0),(d*.72,h-1.1),(0,h-1.1)],n=(sg,0,0))
    b.box(-w/2-.22,w/2+.22,0,.24,-d/2-.24,d/2+.30,'moss',MOS*.94,.04,skip='b');b.fin();mossy(g,.8,.5,.92,seed,low=.4);mossy(b,.8,.4,.9,seed+1);return two(g,b)
def altar(seed=0,w=2.4,d=1.25,h=.95):
    """stone table with carved sides on feet"""
    g=G()
    for x in (-w/2+.32,w/2-.32):
        for z in (-d/2+.26,d/2-.26): g.box(x-.18,x+.18,0,.32,z-.16,z+.16,'moss',MOS*.9,.03,skip='tb')
    g.box(-w/2+.30,w/2-.30,0,.30,-d/2+.3,d/2-.3,'moss',MOS*.6,0,skip='tb');g.box(-w/2,w/2,.30,h-.17,-d/2,d/2,'relief',REL,.03);g.box(-w/2-.09,w/2+.09,h-.17,h,-d/2-.09,d/2+.09,'moss',MOS*1.03,.035);return mossy(g,.55,.5,.92,seed)
def ralt(seed=0,R=1.15,h=.62):
    """round altar with a carved rim"""
    g=G();n=22;g.lathe([(R*.86,0),(R*.86,.12),(R,.14),(R,h-.10),(R*.96,h-.02),(R*.90,h),(R*.72,h),(R*.68,h-.035),(0,h-.035)],'moss',MOS,n);g.fin()
    k=g.L==LI['moss'];g.U=g.U;return mossy(g,.45,.5,.92,seed)
def cold(R=.42,h=.8,seed=0,n=16,t=MOS): r=rnd(seed);g=G();e=.035;g.lathe([(0,0),(R-e,0),(R,e),(R*(1+.01*r.random()),h-e),(R-e,h),(0,h)],'moss',np.asarray(t)*(.88+.2*r.random()),n);return g
def colr(h=3.6,R=.42,seed=0,top=1,broken=0):
    """column laid from drums; broken=1 has lost its head"""
    g=G();r=rnd(seed);g.box(-R*1.35,R*1.35,0,.26,-R*1.35,R*1.35,'moss',MOS*.95,.035,skip='b');y=.26;H=h-(.0 if broken else .52);i=0
    while y<H-.05: k=min(.62+.25*r.random(),H-y);k=H-y if H-y-k<.3 else k;g.join(cold(R*(1-.02*r.random()),k,seed*11+i,15),mv((r.random()-.5)*.05*(1+broken),y,(r.random()-.5)*.05*(1+broken),ry=r.random()*6));y+=k;i+=1
    if broken: g.join(rockm(R*.9,seed+3,(1,.55,1)),mv(0,H-.12,0))
    else: g.lathe([(R,H),(R*1.22,H+.16),(R*1.30,H+.20),(R*1.30,H+.28)],'moss',MOS,15);g.box(-R*1.45,R*1.45,H+.26,h,-R*1.45,R*1.45,'relief',REL,.03,skip='')
    return mossy(g,.8,.5,.92,seed,low=.3)
def pilr(h=4.,w=.9,seed=0,rel=1,cap=1):
    """square pillar with carved sides"""
    g=G();y1=h-.42 if cap else h;a=w/2;g.box(-a-.12,a+.12,0,.34,-a-.12,a+.12,'moss',MOS*.94,.04,skip='b');g.box(-a,a,.30,y1,-a,a,'relief' if rel else 'moss',REL if rel else MOS,.03,skip='tb')
    if cap: g.box(-a-.10,a+.10,y1-.02,y1+.17,-a-.10,a+.10,'moss',MOS,.03);g.box(-a-.22,a+.22,y1+.16,h,-a-.22,a+.22,'moss',MOS*1.03,.035)
    return mossy(g,.7,.5,.92,seed,low=.3)
def rockm(R=.4,seed=0,sq=(1,.72,.9),l='moss',t=MOS,n=130):
    from kit2 import blob
    V,F=blob(R,seed,2,.2,sq);o=G();V=V-[0,V[:,1].min()+R*.12,0];V,F=FS_.simplify(V.astype(np.float32),np.asarray(F,np.int32),target_count=n);skin(o,V,F,l,np.asarray(t)*(.86+.24*rnd(seed).random()),.72);return o
def bpile(w=2.4,seed=0,n=11,rocks=5,l='moss',t=MOS):
    """fallen blocks: a layer on the ground, the rest lies on it, every block leans on what is under it"""
    g=G();r=rnd(seed);R=w*.5;st=.06;K=int(R*3/st);HM=np.zeros((2*K+1,2*K+1));m=max(1,int(math.ceil(n*.62)));A=np.linspace(-.5,.5,6)
    for i in range(n):
        low=i<m;s=np.array([.44+.30*r.random(),.28+.15*r.random(),.38+.20*r.random()])*(1. if low else .86);a=i*2.4+r.random()*.7;d=R*(.25+.65*math.sqrt((i+.5)/m)) if low else R*.50*math.sqrt(r.random());x,z=math.cos(a)*d,math.sin(a)*d*.82;yaw=r.random()*6.28;c,q=math.cos(yaw),math.sin(yaw)
        U,V_=[k.ravel() for k in np.meshgrid(A*s[0],A*s[2],indexing='ij')];X=x+U*c+V_*q;Z=z-U*q+V_*c;h=HM[np.clip(np.round(X/st).astype(int)+K,0,2*K),np.clip(np.round(Z/st).astype(int)+K,0,2*K)];ca,cb,cc=np.linalg.lstsq(np.stack([U,V_,np.ones(len(U))],1),h,rcond=None)[0];ca,cb=[float(np.clip(k,-.42,.42)) for k in (ca,cb)]
        if low: ca+=(r.random()-.5)*.16;cb+=(r.random()-.5)*.16
        y0=float(h.mean()+.30*(h.max()-h.mean()))-(.05 if low else .02);o=G();o.box(-s[0]/2,s[0]/2,-s[1]/2,s[1]/2,-s[2]/2,s[2]/2,l if i%4 else 'relief',np.asarray(t)*(.84+.26*r.random()),.03,uo=r.random(2)*3);g.join(o,mv(x,y0+s[1]/2,z,ry=yaw,rx=-math.atan(cb),rz=math.atan(ca)))
        gu,gv=[k.ravel() for k in np.meshgrid(np.arange(-s[0]/2,s[0]/2+.01,st*.7),np.arange(-s[2]/2,s[2]/2+.01,st*.7),indexing='ij')];ix=np.clip(np.round((x+gu*c+gv*q)/st).astype(int)+K,0,2*K);iz=np.clip(np.round((z-gu*q+gv*c)/st).astype(int)+K,0,2*K);np.maximum.at(HM,(ix,iz),y0+s[1]+ca*gu+cb*gv)
    for i in range(rocks): a=r.random()*6.28;d=(.55+.60*r.random())*w*.56;g.join(rockm(.11+.12*r.random(),seed*5+i),mv(math.cos(a)*d,.02,math.sin(a)*d*.85))
    return mossy(g,1.,.4,.88,seed,low=.18)
def comb(L=8.,h=5.,seed=0,d=.9,lost=.10):
    """high comb on the roof of a temple: rows of openings, blocks lost at the top"""
    g=G();r=rnd(seed);y=0;k=0;W0=L;g.box(-L/2,L/2,0,.35,-d/2,d/2,'moss',MOS,.04,skip='b');y=.35;hs=[1.05,1.0,.95,.9,.8];base=[(-L/2,L/2)]
    on=lambda x0,x1:any(a-.02<=x0 and x1<=b+.02 for a,b in base)
    while y<h-.6 and base:
        w=W0*(1-.10*k);H=hs[min(k,4)];m=max(2,round(w/1.25));b=w/m;dd=d*(1-.12*k);X=[min(max(-w/2+b*i,-w/2+.18),w/2-.18) for i in range(m+1)];ok=[on(x-.19,x+.19) and not(k>1 and r.random()<lost*k) for x in X];nb=[]
        for i,x in enumerate(X):
            if ok[i]: g.box(x-.19,x+.19,y,y+H,-dd/2+.06,dd/2-.06,'relief' if (i+k)%2 else 'moss',REL if (i+k)%2 else MOS,.02,skip='b')
        for i in range(m):
            if k==0 and i%2==0: x=-w/2+b*(i+.5);g.box(x-b*.30,x+b*.30,y,y+H-.1,-dd*.12,dd*.12,'moss',MOS*.7,.02,skip='b')
            if ok[i] and ok[i+1] and not(k>=1 and r.random()<lost*k):
                x0,x1=-w/2+b*i-.005,-w/2+b*(i+1)+.005;g.box(x0,x1,y+H,y+H+.28,-dd/2,dd/2,'moss',MOS*(.92+.14*r.random()),.03)
                if nb and abs(nb[-1][1]-x0)<.05: nb[-1]=(nb[-1][0],x1)
                else: nb.append((x0,x1))
        base=nb;y+=H+.28;k+=1
    for a,b in base:
        for i in range(int((b-a)/.9)):
            if r.random()<.6: x=a+.45+.9*i;blk(g,x-.24,x+.24,y,y+.32+.25*r.random(),-d*.24,d*.24,seed=seed+i,skip='b',j=.06)
    return mossy(g,.9,.45,.9,seed)
def mask(w=1.9,h=1.7,seed=0):
    """face of the rain god laid from blocks, on a wall (z=0), looks to +z, y=0 at its foot"""
    g=G();r=rnd(seed);k=w/1.9;B=lambda x0,x1,y0,y1,z,l='moss',t=MOS,c=.025,n=0.:g.box(x0*k,x1*k,y0*k,y1*k,n,z,l,np.asarray(t)*(.92+.14*r.random()),c,skip='k')
    B(-.95,.95,0,.16,.16);B(-.95,.95,1.54,1.70,.16)
    for s in (-1,1):
        q=lambda a,b:(min(s*a,s*b),max(s*a,s*b));B(*q(.95,.70),.16,1.54,.12,'relief',REL);B(*q(.14,.62),.92,1.36,.10);g.lathe([(.20*k,0),(.20*k,.14),(.15*k,.18),(.10*k,.18),(.08*k,.13),(0,.13)],'moss',MOS*1.05,8);V=g.V[-1];V[:]=V[:,[0,2,1]]*[1,-1,1]+[s*.38*k,1.14*k,.04];N=g.N[-1];N[:]=N[:,[0,2,1]]*[1,-1,1];B(*q(.12,.66),1.38,1.50,.20);B(*q(.72,.90),.60,.95,.22,'moss',MOS,.04);B(*q(.30,.62),.62,.84,.15)
        for i in range(3): x=.09+.17*i;B(*q(x,x+.12),.30,.50,.17,'moss',MOS*1.06,0)
    B(-.62,.62,.18,.30,.14);B(-.62,.62,.50,.60,.18)
    # hooked nose
    P=[(0,1.30*k,.06),(0,1.24*k,.40*k),(0,1.02*k,.62*k),(0,.78*k,.60*k),(0,.70*k,.46*k)];g.tube(P,[.12*k,.13*k,.12*k,.10*k,.08*k],'moss',MOS*1.04,6);g.fin();return mossy(g,.6,.55,.95,seed)
def corbf(w,h,d=.10,seed=0,rel=1):
    """frame of a stone passage: laid jambs, steps at the top corners, carved lintel; z=0 wall face, opening w×h from y=0"""
    g=G();r=rnd(seed);a=w/2;y=0;i=0
    for s in (-1,1):
        y=0;i=0
        while y<h-.02:
            k=min(.46+.22*r.random(),h-y);k=h-y if h-y-k<.22 else k;b=.34+.12*(i%2);x0,x1=(a,a+b) if s>0 else (-a-b,-a);g.box(x0,x1,y+.006,y+k-.006,-.02,d+.025*r.random(),'moss',MOS*(.90+.18*r.random()),.022,skip='k',uo=r.random(2)*3);y+=k;i+=1
    L=a+.52;g.box(-L,L,h,h+.44,-.02,d+.05,'relief' if rel else 'moss',REL if rel else MOS,.03,skip='k');g.box(-L-.08,L+.08,h+.44,h+.60,-.02,d+.14,'moss',MOS*1.02,.03,skip='k');return mossy(g,.55,.5,.95,seed)
def corbs(w,h,th,n=3):
    """steps in the upper corners of a passage (corbelled vault), as deep as the wall; centre of the passage, y=0 the floor"""
    g=G();a=w/2;st=min(.20,w*.10);H=.24
    for s in (-1,1):
        for i in range(n): x=st*(i+1);y=h-H*(n-i);x0,x1=(a-x,a) if s>0 else (-a,-a+x);g.box(x0,x1,y,y+H+(.001 if i<n-1 else 0),-th/2-.03,th/2+.03,'moss',MOS*(.90+.05*i),.02,skip='t' if i==n-1 else '')
    g.fin();return g
def balus3(w=1.6,h=1.3,d=.3):
    """window with turned stone bars; opening w×h from y=0, wall face z=0, deep to −d"""
    g=G();a=w/2
    for x0,x1,y0,y1 in ((-a-.16,-a,-.14,h+.14),(a,a+.16,-.14,h+.14),(-a,a,-.14,0),(-a,a,h,h+.14)): g.box(x0,x1,y0,y1,-.03,.07,'moss',MOS,.025,skip='k')
    for x0,x1,n in ((-a,-a,1),(a,a,-1)): g.quad(*[(x0,0,0 if n>0 else -d),(x0,0,-d if n>0 else 0),(x0,h,-d if n>0 else 0),(x0,h,0 if n>0 else -d)],'moss',MOS*.72,n=(n,0,0))
    g.quad((-a,0,-d),(a,0,-d),(a,h,-d),(-a,h,-d),'plain',hx('17180f'));g.quad((-a,0,0),(a,0,0),(a,0,-d),(-a,0,-d),'moss',MOS*.8,n=(0,1,0));g.quad((-a,h,-d),(a,h,-d),(a,h,0),(-a,h,0),'moss',MOS*.55,n=(0,-1,0));n=max(3,round(w/.27));m=7
    for i in range(n):
        x=-a+w*(i+.5)/n;R=w/n*.40;pr=[(1,0),(1,.09),(.58,.13),(.95,.24),(.70,.32),(1.,.5),(.70,.68),(.95,.76),(.58,.87),(1,.91),(1,1.)];q=G();q.lathe([(R*b,h*y) for b,y in pr],'moss',MOS*(.9+.12*(i%2)),m);g.join(q,mv(x,0,-d*.42))
    g.fin();return g
def bowls(h=1.15,seed=0,fire=1):
    """stone fire bowl on a stepped foot"""
    g=G();g.box(-.42,.42,0,.20,-.42,.42,'moss',MOS*.94,.03,skip='b');g.box(-.31,.31,.19,h-.42,-.31,.31,'relief',REL,.025,skip='tb');g.box(-.38,.38,h-.44,h-.32,-.38,.38,'moss',MOS,.025);g.lathe([(.26,h-.33),(.40,h-.22),(.52,h-.06),(.54,h),(.47,h+.005),(.42,h-.09),(0,h-.11)],'moss',MOS*.86,16);q=G();r=rnd(seed)
    for i in range(7): a=i*2.4;d=.32*math.sqrt(i/7);s=.08+.05*r.random();q.join(rockm(s,seed+i,(1,.7,1),'plain',hx('2a2420'),40),mv(d*math.cos(a),h-.10,d*math.sin(a)))
    g.join(q)
    if fire: g.join(flames(.34,.85,seed,7),mv(0,h-.09,0));return alive(g)
    return g
