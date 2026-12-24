"""Factory looks of the ten new weapons: own finish, engraved Ukrainian names, marks, grip textures, glass"""
from pasn import *
class Fr:
    """the weapon in metres, as in wa.py and wb.py"""
    def __init__(s,w):
        P=np.load(f'{HERE}/geo_{w.k}.npz')['P'];s.w=w;s.lo,s.hi=P.min(0),P.max(0);s.L=float(s.hi[0]-s.lo[0]);s.D=1/s.L;s.x=w.p[:,0]*s.L+s.lo[0];s.y=w.p[:,1]*s.L+s.lo[1];s.z=w.p[:,2]*s.L+(s.lo[2]+s.hi[2])/2;s.side=np.abs(w.n[:,2])>.62;s.v=(w.h-w.p[:,1]).astype(np.float32)
    def X(s,x): return 1-(x-s.lo[0])/s.L
    def Y(s,y): return s.w.h-(y-s.lo[1])/s.L
    def way(s,P,close=True): return poly([(s.X(a),s.Y(b)) for a,b in P],close)
    def dot(s,x,y,r): return f'O {s.X(x)} {s.Y(y)} {r*s.D}'
class Side:
    """drawing on one side of the weapon in metres; letters are never mirrored"""
    def __init__(s,f,a,left): s.f=f;s.a=a;s.left=left
    def t(s,q,x,y,h,col='#0c0c0d',al=.92,f='x',sp=.05,mid=False,cut=False):
        a=s.a;F=s.f;d=F.D;m=a.m
        def go(dy,c,al_):
            if s.left: txt(a,q,F.X(x),F.Y(y)+dy,h*d,c,al_,f,sp,mid)
            else: a.push(F.X(x),F.Y(y)+dy,1,0,-1);txt(a,q,0,0,h*d,c,al_,f,sp,mid);a.pop()
        if cut: a.mat(.3,.8,0);go(.00035*d,'#aeb2b8',.35);a.mat(*m)
        go(0,col,al)
    def ln(s,P,w,col,al=1.,cap=True,close=False): s.a.line(s.f.way(P,close),w*s.f.D,col,al,cap=cap)
    def fl(s,P,col,al=1.): s.a.fill(s.f.way(P),col,al)
    def dot(s,x,y,r,col,al=1.): s.a.fill(s.f.dot(x,y,r),col,al)
    def ring(s,x,y,r,w,col,al=1.): s.a.line(s.f.dot(x,y,r),w*s.f.D,col,al)
def sides(F,r,s,fn,px=3000,cl=None):
    w=F.w
    for L in (True,False):
        q=F.side&((F.z<0)==L)
        if cl: q&=w.cls(cl)
        a=w.art(px);fn(Side(F,a,L),L);A,B=a.get(w.u,F.v);r,s=over(r,s,(A*q[:,None],B*q[:,None]))
    return r,s
def paint(w,F,tab):
    """tab: (which points, picture)"""
    r,s=blank(w)
    for m,q in tab:
        if m.any(): r[m],s[m]=q(m)
    return r,s
ST=lambda w,c,ro=.36,me=.85,seed=1,br=.22:lambda m:steel(w,m,c,ro,me,seed,br)
def PO(w,c,ro=.58,seed=2,g=.18):
    """moulded polymer: fine grain, almost no clouds"""
    def f(m): p=w.p[m];n=fbm(p,240,seed,2);k=fbm(p,9,seed+1,3);return (hx(c)[None]*(1-g*.7+g*1.4*n[:,None])*(.955+.09*k[:,None])).astype(np.float32),np.stack([ro+.14*(n-.5),np.full(m.sum(),.02),np.zeros(m.sum())],1).astype(np.float32)
    return f
WO=lambda w,c0,c1,seed=3,sc=1.:lambda m:wood(w,m,c0,c1,seed,sc=sc)
def bak(w,c0,c1,seed=4,ro=.30):
    """pressed brown resin with flakes"""
    def f(m): p=w.p[m];n=fbm(p*V3(1.4,2.4,2.4),18,seed,4);k=fbm(p,150,seed+1,2);t=ss(.30,.74,n);return (mix(hx(c0)[None],hx(c1)[None],t)*(.84+.32*k[:,None])).astype(np.float32),np.stack([ro+.14*(k-.5),np.full(m.sum(),.02),np.zeros(m.sum())],1).astype(np.float32)
    return f
def smoke(w,F,c,cen,seed=5,ro=.22):
    """see-through smoky magazine: brass shimmers inside"""
    def f(m):
        x,y=F.x[m],F.y[m];i=(y-cen[0])/cen[1]+x*2.2;t=np.abs(i%1-.5)*2;b=ss(.18,.62,1-t)*.55*F.side[m];n=fbm(w.p[m],26,seed,3);c0=hx(c)[None]*(.80+.4*n[:,None]);return mix(c0,hx('#a8772e')[None]*(.7+.5*ss(.3,.9,1-t)[:,None]),b*.62).astype(np.float32),np.stack([np.full(m.sum(),ro),.05+.25*b,np.zeros(m.sum())],1).astype(np.float32)
    return f
# ---- things done after the wear: textures of soft parts, glass, marks
def pebble(w,o,S_,q,c='#212226',f=250,k=1.):
    if q.any(): v=vor(w.p[q],f,3);d=ss(.0,.5,v[:,1]-v[:,0]);o[q]=hx(c)*(.62+.62*k*d[:,None]);S_[q]=np.stack([.82-.18*d,np.full(q.sum(),.02),np.zeros(q.sum())],1)
def check(F,o,S_,q,c,cell=.0024,tilt=.29,rough=(.80,.58),k=(.55,.8),me=.02):
    """rows of little pyramids"""
    if not q.any(): return
    a_=(F.x+F.y*tilt)[q];b_=F.y[q];i=np.floor(b_/(cell*.866));f_=np.abs(((a_/cell+(i%2)*.5)%1)-.5)*2;g_=np.abs((b_/(cell*.866))%1-.5)*2;t=ss(.0,.5,np.clip(1-np.hypot(f_,g_),0,1));b=o[q] if c is None else np.tile(hx(c),(q.sum(),1));o[q]=b*(k[0]+k[1]*t[:,None]);S_[q]=np.stack([rough[0]+(rough[1]-rough[0])*t,np.full(q.sum(),me),np.zeros(q.sum())],1)
def rubber(F,o,S_,q,c='#19191b',st=.0072):
    if q.any(): t=np.abs((F.y[q]/st)%1-.5)*2;o[q]=hx(c)*(.45+.95*ss(.1,.5,t)[:,None]);S_[q]=np.stack([np.full(q.sum(),.86),np.zeros(q.sum()),np.zeros(q.sum())],1)
def brass(w,o,S_,q,c='#c8963e'):
    if q.any(): n=fbm(w.p[q],60,8,3);o[q]=hx(c)*(.80+.4*n[:,None]);S_[q]=np.stack([.24+.14*n,np.full(q.sum(),1.),np.zeros(q.sum())],1)
def scopef(w,F,o,S_,yc,xt,xe,xo,re,ro,tube):
    x,y,z=F.x,F.y-yc,F.z;K=w.cls('K');M=w.cls('M');G=w.cls('G');R=w.cls('R');rr=np.hypot(y,z);sc=(rr<max(re,ro)+.004)&(x>xe-.001)&(x<xo+.002)&(F.y>yc-ro-.001);n=fbm(w.p,260,31,2);q=sc&K;o[q]=hx('#1c1d21')*(.9+.24*n[q,None]);S_[q]=np.stack([.36+.12*n[q],np.full(q.sum(),.35),np.zeros(q.sum())],1);deg=np.degrees(np.arctan2(z,y))
    for c,a,b,wd in ((15,.0195,.0225,1.2),(60,.0185,.0232,1.7)): t=(np.abs((deg+c/2)%c-c/2)<wd)&(x>xe+a)&(x<xe+b)&K&sc;o[t]=[.86,.87,.88];S_[t]=[.5,0,0]
    for ax in 'ylr':
        if ax=='y': d=y;ph=np.degrees(np.arctan2(z,x-xt));r=np.hypot(z,x-xt)
        else: d=(-z if ax=='l' else z);ph=np.degrees(np.arctan2(y,x-xt));r=np.hypot(y,x-xt)
        t=M&(r<.0133)&(r>.0112)&(d>tube+.0030)&(d<tube+.0056)&(np.abs((ph+7.5)%15-7.5)<2.);o[t]=[.86,.87,.88];S_[t]=[.5,0,0];e=tube+(.0165 if ax=='y' else .0115);t=K&(r<.0082)&(r>.0062)&(d>e)&(np.abs(((ph+200)%360)-180)<140);o[t]=[.80,.81,.83];S_[t]=[.5,0,0];t=K&(r<.0020)&(d>e);o[t]=hx('#5a5d63');S_[t]=[.3,1,0]
    if G.any():
        q=rr[G];e=x[G]<xt;rad=q/np.where(e,re-.0044,ro-.0036);c=ramp(np.clip(rad,0,1),[(0,'#0a1526'),(.45,'#12305c'),(.78,'#3a3a94'),(1,'#7a3f98')]);t=ss(.30,.0,np.abs(rad-.62))*ss(20,60,deg[G]*-1)*ss(150,110,deg[G]*-1);c=c+(1-c)*(t*.35)[:,None];o[G]=c;S_[G]=np.stack([np.full(len(q),.07),np.full(len(q),.75),np.full(len(q),.05)],1)
def heat(w,F,o,x0,x1,r=.0135,yc=0.):
    """blue and straw colours of a hot muzzle"""
    b=w.cls('M')&(F.x>x0-.03)&(np.hypot(F.y-yc,F.z)<r);t=ss(x0,x1,F.x)*b;return mix(o,ramp(np.clip((F.x-x0)/(x1-x0),0,1),[(0,'#2c2f35'),(.45,'#4a3b30'),(.75,'#3b3350'),(1,'#2a3c56')]),t*.6)
def white(o,S_,q,c='#e8e6da',gl=0.): o[q]=hx(c);S_[q]=[.5,0,gl]
BASE=dict(pc='PQA',ac='#33363b',acm=0.,wear=.30,edge=.5,grime=.12)
def vine(d,L,col='#232326',al=.85,w=.00055):
    """engraved stems: (x,y,radius,start,turns,side)"""
    for x,y,r,a0,tn,sg in L:
        n=int(26*tn)+8;P=[]
        for i in range(n): t=i/(n-1);a=math.radians(a0)+sg*t*tn*2*math.pi;q=r*(1-.80*t);P.append((x+q*math.cos(a),y+q*math.sin(a)))
        d.ln(P,w,col,al)
        for i in range(2,int(n*.62),max(3,n//9)):
            a=math.radians(a0)+sg*i/(n-1)*tn*2*math.pi;q=r*(1-.80*i/(n-1));o=(x+q*math.cos(a),y+q*math.sin(a));b=a+sg*.75;e=(o[0]+r*.34*math.cos(b),o[1]+r*.34*math.sin(b));c=(o[0]+r*.20*math.cos(b-.55),o[1]+r*.20*math.sin(b-.55));c2=(o[0]+r*.20*math.cos(b+.55),o[1]+r*.20*math.sin(b+.55));d.fl([o,c,e,c2],col,al*.85)
        d.dot(x,y,w*.9,col,al)
# ---- signs of the names
def zig(d,x0,x1,y,h,n,col,al):
    """back of a viper: a row of joined rhombs"""
    st=(x1-x0)/n
    for i in range(n): c=x0+st*(i+.5);d.fl([(c-st*.52,y),(c-st*.16,y+h),(c+st*.16,y+h),(c+st*.52,y),(c+st*.16,y-h),(c-st*.16,y-h)],col,al)
def snake(d,x,y,k,col,al=.9):
    """a running snake"""
    P=[(x-i*.0016*k,y+.0030*k*math.sin(i*.62)*(1-.35*i/22)) for i in range(23)];n=len(P)
    for i in range(n-1): d.ln(P[i:i+2],.0017*k*(1-.86*(i/n)**1.6),col,al)
    d.fl([(x-.0004*k,y+.0013*k),(x+.0022*k,y+.0012*k),(x+.0040*k,y+.0003*k),(x+.0042*k,y-.0004*k),(x+.0022*k,y-.0012*k),(x-.0004*k,y-.0013*k)],col,al);d.ln([(x+.0040*k,y),(x+.0062*k,y)],.0003*k,col,al);d.ln([(x+.0060*k,y),(x+.0072*k,y+.0008*k)],.0003*k,col,al);d.ln([(x+.0060*k,y),(x+.0072*k,y-.0008*k)],.0003*k,col,al)
def wing3(d,x,y,k,col,al=.9):
    """a diving falcon: three swept feathers and a beak"""
    for i in range(3): a=.0030*i*k;d.fl([(x+.0110*k-a*1.2,y+.0040*k-a),(x-.0020*k-a*1.6,y+.0058*k-a),(x-.0110*k-a*.3,y+.0030*k-a*1.05),(x-.0010*k-a*1.4,y+.0034*k-a)],col,al*(1-.12*i))
    d.fl([(x+.0110*k,y+.0040*k),(x+.0152*k,y+.0028*k),(x+.0140*k,y+.0008*k),(x+.0118*k,y+.0016*k),(x+.0086*k,y+.0010*k)],col,al)
def swift(d,x,y,k,col,al=.9):
    """a swift: long thin wings bent like a sickle"""
    a=[(x+math.cos(t)*.0100*k*1.0,y+.0062*k*math.sin(t)*1.-.0030*k) for t in np.linspace(.05,math.pi-.05,18)];b=[(x+math.cos(t)*.0098*k,y+.0036*k*math.sin(t)*1.-.0030*k) for t in np.linspace(math.pi-.05,.05,18)];d.fl(a+b,col,al);d.fl([(x-.0012*k,y+.0034*k),(x,y+.0052*k),(x+.0012*k,y+.0034*k),(x+.0010*k,y-.0018*k),(x+.0020*k,y-.0056*k),(x,y-.0034*k),(x-.0020*k,y-.0056*k),(x-.0010*k,y-.0018*k)],col,al)
def ram(d,x,y,k,col,al=.9):
    """horns of a ram"""
    for s in (-1,1): P=[(x+s*(.0016+.0052*(1-math.exp(-t*.9))*1.+.0028*math.cos(-1.9+t*1.45)*(1-t*.10))*k,y+(.0020+.0034*math.sin(-1.9+t*1.45+3.3)*(1-t*.12))*k) for t in np.linspace(0,4.6,26)];[d.ln(P[i:i+2],(.0024-.0018*i/26)*k,col,al) for i in range(25)]
    d.fl([(x-.0020*k,y+.0040*k),(x+.0020*k,y+.0040*k),(x+.0015*k,y-.0020*k),(x+.0006*k,y-.0048*k),(x-.0006*k,y-.0048*k),(x-.0015*k,y-.0020*k)],col,al)
def spark(d,x,y,k,col,al=.95):
    P=[(x+(r:=(.0052 if i%2==0 else .0010)*(1.25 if i%4==0 else 1.)*k)*math.sin(i*math.pi/4),y+r*math.cos(i*math.pi/4)) for i in range(8)];d.fl(P,col,al);d.fl([(x+.0042*k+u*.0016*k,y+.0036*k+v*.0016*k) for u,v in ((0,1),(.25,.25),(1,0),(.25,-.25),(0,-1),(-.25,-.25),(-1,0),(-.25,.25))],col,al)
def lynx(d,x,y,k,col,al=.92):
    """head of a lynx with tufts on the ears"""
    d.fl([(x-.0046*k,y+.0000*k),(x-.0044*k,y+.0030*k),(x-.0060*k,y+.0084*k),(x-.0032*k,y+.0050*k),(x-.0014*k,y+.0040*k),(x+.0014*k,y+.0040*k),(x+.0032*k,y+.0050*k),(x+.0060*k,y+.0084*k),(x+.0044*k,y+.0030*k),(x+.0046*k,y+.0000*k),(x+.0068*k,y-.0034*k),(x+.0036*k,y-.0030*k),(x+.0014*k,y-.0056*k),(x-.0014*k,y-.0056*k),(x-.0036*k,y-.0030*k),(x-.0068*k,y-.0034*k)],col,al)
    for s in (-1,1): d.fl([(x+s*.0008*k,y+.0002*k),(x+s*.0030*k,y+.0018*k),(x+s*.0030*k,y+.0006*k)],'#101113',.95)
    d.fl([(x-.0009*k,y-.0026*k),(x+.0009*k,y-.0026*k),(x,y-.0038*k)],'#101113',.95)
def wasp(d,x,y,k,col,dk='#101113',al=.95):
    """a wasp with its sting forward"""
    B=[(x-.0060*k,y),(x-.0040*k,y+.0024*k),(x+.0010*k,y+.0030*k),(x+.0050*k,y+.0014*k),(x+.0074*k,y),(x+.0050*k,y-.0014*k),(x+.0010*k,y-.0030*k),(x-.0040*k,y-.0024*k)];d.fl(B,col,al)
    for a,h in ((-.0026,.0026),(.0002,.0029),(.0030,.0021)): d.fl([(x+(a-.0005)*k,y+h*k),(x+(a+.0007)*k,y+h*k),(x+(a+.0007)*k,y-h*k),(x+(a-.0005)*k,y-h*k)],dk,.95)
    d.ln([(x+.0070*k,y),(x+.0104*k,y)],.0006*k,col,al);d.dot(x-.0078*k,y,.0021*k,col,al)
    for s in (-1,1): d.fl([(x-.0036*k,y+s*.0020*k),(x-.0010*k,y+s*.0074*k),(x+.0034*k,y+s*.0086*k),(x+.0018*k,y+s*.0040*k)],col,al*.55)
def hopper(d,x,y,k,col,al=.9):
    """a locust in a jump"""
    d.fl([(x+.0090*k,y+.0010*k),(x+.0072*k,y+.0032*k),(x+.0040*k,y+.0034*k),(x-.0100*k,y+.0002*k),(x-.0040*k,y-.0012*k),(x+.0060*k,y-.0012*k)],col,al);d.ln([(x-.0008*k,y-.0002*k),(x-.0060*k,y+.0062*k),(x-.0098*k,y-.0044*k)],.0010*k,col,al);d.ln([(x+.0040*k,y-.0010*k),(x+.0058*k,y-.0046*k)],.0006*k,col,al);d.ln([(x+.0014*k,y-.0010*k),(x+.0008*k,y-.0046*k)],.0006*k,col,al);d.ln([(x+.0084*k,y+.0028*k),(x+.0126*k,y+.0062*k)],.0004*k,col,al)
# ---- T side
def P_plz(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');r,s=paint(w,F,[(P,ST(w,'#3b3e44',.40,.80,1,.20)),(Q,bak(w,'#3a160c','#7a3418',4)),(A,ST(w,'#2a2c31',.42,.75,3,.18))])
    def dr(d,L):
        d.a.mat(.6,.2,0);d.t('ПОЛОЗ',.5150 if L else .4500,-.0125,.0086,'#d2d5da',.86);d.t('5,45',.5150 if L else .4500,-.0190,.0040,'#d2d5da',.7,'m');d.t('№ 2217-П',.4960 if L else .4310+.038,-.0190,.0034,'#d2d5da',.6,'m');L and snake(d,.4490,-.0085,1.0,'#d2d5da',.8)
        d.a.mat(.55,0,0)
        for i,q in enumerate(('0','1','А')): d.t(q,.3300+.0135*i-.0040,-.0132+.0010*i,.0040,('#e8e6da','#e8341c','#e8341c')[i],.9,'b',mid=True)
    r,s=sides(F,r,s,dr,3400,'P')
    def fin(w,o,S_): check(F,o,S_,w.cls('Q')&F.side&(F.y<-.058)&(F.y>-.128)&(F.x<.345),None,.0030,.25,(.62,.34),(.55,.62));rubber(F,o,S_,w.cls('R'));o=heat(w,F,o,.90,.985,.0140);return o,S_
    return r,s,dict(BASE,wear=.36,fin=fin,seed=21,wm=np.where(Q,.22,np.where(A,.5,1.)))
def P_gdk(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');mg=A&(F.y<-.05);r,s=paint(w,F,[(P,PO(w,'#33363c',.46,1,.12)),(Q,PO(w,'#454c36',.60,2,.16)),(A&~mg,PO(w,'#c8862e',.4)),(mg,smoke(w,F,'#3c3a30',(-.07,.0118)))])
    def dr(d,L):
        d.a.mat(.62,.05,0);zig(d,.2960,.4660 if L else .3820,.0236 if 0 else -.0062,.0030,17 if L else 9,'#15161a',.85);d.a.mat(.55,.2,0);d.t('ГАДЮКА',.3560,.0190 if L else .0200,.0072,'#d9dbd2',.88);d.t('7,62×39',.3280,.0205,.0036,'#d9dbd2',.65,'m') if not L else None
        d.a.mat(.6,0,0);d.t('КАЛ. 7,62',.4860 if L else .4600,-.0270,.0036,'#e0e2d6',.7,'m');d.t('№ 0830-Г',.4600 if L else .4180,-.0450,.0040,'#e0e2d6',.7,'m')
        for i,(q,c) in enumerate((('0','#e8e6da'),('1','#e8341c'),('А','#e8341c'))): d.t(q,(.3180,.3300,.3440)[i],(-.0395,-.0215,-.0215)[i],.0036,c,.9,'b',mid=True)
    r,s=sides(F,r,s,dr,3400,'PQ')
    def fin(w,o,S_):
        K=w.cls('K')&(F.y<-.045)&(F.x<.335);check(F,o,S_,K&F.side&(F.y>-.124),'#1f2023',.0034,.24);pebble(w,o,S_,K&~(F.side&(F.y>-.124)));rubber(F,o,S_,w.cls('R')&(F.y<.05));scopef(w,F,o,S_,.0690,.3560,.2560,.4460,.0188,.0196,.0140);return heat(w,F,o,.72,.80,.0135),S_
    return r,s,dict(BASE,wear=.22,fin=fin,seed=22,wm=np.where(mg,.35,np.where(Q,.6,1.)))
def P_srn(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');wd=Q&(F.x>.455)&(F.y<-.0425);r,s=paint(w,F,[(P,ST(w,'#666a6b',.52,.62,1,.16)),(Q&~wd,PO(w,'#26282b',.55,2,.14)),(wd,WO(w,'#3a1a0c','#7e4420',5,1.)),(A,ST(w,'#2c2e33',.44,.75,3,.18))])
    def dr(d,L):
        d.a.mat(.62,.3,0);x=.4270 if L else .4230
        if L: d.t('САРАНА',.4245,.0030,.0062,cut=True);d.t('КАЛ. 9 ММ',.4190,-.0036,.0033,f='m',al=.8);d.t('№ 1406-С',.4190,-.0092,.0033,f='m',al=.8);hopper(d,.3985,.0152,.92,'#0c0c0d',.88)
        else: d.t('САРАНА',.3440,-.0092,.0050,cut=True) if 0 else None;d.t('№ 1406-С',.4250,.0170,.0032,f='m',al=.8) if 0 else None
        d.a.mat(.55,0,0)
        if L: d.t('0',.3990,-.0230,.0040,'#e8e6da',.9,'b',mid=True);d.t('А',.4180,-.0230,.0040,'#e8341c',.9,'b',mid=True)
    r,s=sides(F,r,s,dr,4200,'PQ')
    def fin(w,o,S_):
        R=w.cls('R');tp=R&(F.y<-.045)&(F.x>.33);n=fbm(w.p,300,5,2)
        if tp.any(): k=.0011;a_=np.sin((F.x+F.z)[tp]/k*2.2)*np.sin(F.y[tp]/k*2.2);o[tp]=hx('#25241f')*(.86+.18*a_[:,None]+.25*(n[tp,None]-.5));S_[tp]=[.88,0,0]
        rubber(F,o,S_,R&~tp,st=.0060);brass(w,o,S_,w.cls('B')&(F.y<-.10));return heat(w,F,o,.585,.606,.0125,.005),S_
    return r,s,dict(BASE,wear=.62,edge=.6,grime=.18,fin=fin,seed=23,wm=np.where(P,1.,np.where(wd,.3,.45)))
def P_obr(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');ac=P&(F.x<.2375);ac|=P&(F.y<-.0165)&(F.x<.29);tip=A&(F.x>.40);pl=A&(F.x<.30)
    def cased(m):
        """colours of hardened steel: straw, brown, violet and blue clouds"""
        n=fbm(warp(w.p[m],7,.10,3),9,4,4);t=eq(n);c=ramp(t,[(0,'#4b4a48'),(.22,'#6a5a48'),(.42,'#5a4650'),(.6,'#3f4c66'),(.8,'#6c7076'),(1,'#8a8478')]);k=fbm(w.p[m],70,6,3);return (c*(.82+.36*k[:,None])).astype(np.float32),np.stack([.30+.14*k,np.full(m.sum(),.88),np.zeros(m.sum())],1).astype(np.float32)
    r,s=paint(w,F,[(P&~ac,ST(w,'#2c3038',.28,.90,1,.22)),(ac,cased),(Q,WO(w,'#24100a','#643218',7,1.)),(A,ST(w,'#a2a6ab',.26,.95,4,.12)),(tip,ST(w,'#33363b',.30,.9,5,.15))])
    def dr(d,L):
        F_=d.f;a=d.a;D=F_.D;a.mat(.5,.7,0);X=F_.X;Y=F_.Y
        # engraving of the side plates
        B=[(.1600,-.0040),(.1800,.0034),(.2290,.0110),(.2310,-.0172),(.1880,-.0212),(.1640,-.0156)];c=(.2000,-.0050);d.ln([(c[0]+(x-c[0])*.90,c[1]+(y-c[1])*.86) for x,y in B],.0005,'#1a1a1c',.9,close=True)
        vine(d,[(.2135,-.0062,.0056,150,1.2,-1),(.1860,-.0090,.0050,20,1.2,1),(.1985,-.0150,.0034,200,1.1,-1),(.1930,.0010,.0032,-40,1.1,1),(.2230,.0040,.0030,200,1.1,1),(.1735,-.0050,.0030,0,1.1,-1),(.2080,.0045,.0024,120,1.,-1),(.2240,-.0128,.0028,160,1.1,1)])
        d.a.mat(.6,.2,0);d.t('ОБРІЗ',.4000 if 0 else .3850,.0010,.0062,'#c9ccd2',.80);d.t('КАЛ. 12',.4900,.0010,.0040,'#c9ccd2',.62,'m')
    r,s=sides(F,r,s,dr,4600)
    def fin(w,o,S_):
        R=w.cls('R')&(F.x<.16)
        if R.any(): n=fbm(w.p[R],120,5,3);k=fbm(w.p[R],20,7,3);o[R]=hx('#4a2a17')*(.60+.50*n[:,None]+.40*(k[:,None]-.5));S_[R]=np.stack([.58+.2*n,np.zeros(R.sum()),np.zeros(R.sum())],1)
        q=w.cls('Q')&(F.x>.300)&(F.x<.408)&(F.y<-.0125)&(F.y>-.0300)&(np.abs(F.x-.352)>.0135);check(F,o,S_,q,None,.0021,.58,(.66,.46),(.52,.62));brass(w,o,S_,w.cls('B')&(F.x>.49));b=w.cls('P')&(F.x>.500);t=ss(.500,.518,F.x)*b;o=mix(o,ramp(np.clip((F.x-.50)/.018,0,1),[(0,'#2c3038'),(.5,'#54453a'),(1,'#6d7076')]),t*.8);return o,S_
    return r,s,dict(BASE,wear=.42,edge=.55,grime=.14,fin=fin,seed=24,wm=np.where(Q,.3,1.))
def P_jlo(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');r,s=paint(w,F,[(P,ST(w,'#3a3d43',.34,.86,1,.20)),(Q,PO(w,'#2a2c2f',.56,2,.14)),(A,ST(w,'#303338',.42,.8,3,.18))])
    def dr(d,L):
        d.a.mat(.5,0,0);wasp(d,.1625,-.0432,1.05 if L else 1.05,'#e8a21e')
        d.a.mat(.6,.05,0);d.t('ЖАЛО',.1770 if L else .1450,-.0292,.0074,'#d8dade',.88)
        if L: d.t('0',.0700,-.0212,.0036,'#e8e6da',.9,'b',mid=True);d.t('1',.0985,-.0212,.0036,'#e8341c',.9,'b',mid=True)
        else: d.t('9 ММ',.0620,-.0292,.0040,'#d8dade',.6,'m');d.t('№ 0099-Ж',.0480,-.0360,.0030,'#d8dade',.5,'m') if 0 else None
        d.a.mat(.4,.6,0);d.t('КАЛ. 9 ММ',.0920,-.0055 if 0 else .0128,.0030,'#c9ccd2',.0,'m')
    r,s=sides(F,r,s,dr,4600,'Q')
    def fin(w,o,S_): brass(w,o,S_,w.cls('B')&(F.y<-.07));q=w.cls('Q')&(F.y<-.046)&(F.x<.09)&~F.side;pebble(w,o,S_,q,'#26282b',300);t=w.cls('M')&(F.y>.027)&(F.x>.19)&(F.x<.205)&(np.abs(F.z)<.0014)&(F.y<.0292);white(o,S_,t,'#ff7a1e');return heat(w,F,o,.297,.322,.0100),S_
    return r,s,dict(BASE,wear=.40,fin=fin,seed=25,wm=np.where(P,1.,.42))
# ---- CT side
def P_sps(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');mg=A&(F.y<-.05);r,s=paint(w,F,[(P,PO(w,'#868b8f',.55,1,.10)),(Q,PO(w,'#2f3338',.55,2,.14)),(A&~mg,ST(w,'#e0761e',.4,.0,5,.05)),(mg,smoke(w,F,'#45484c',(-.07,.0112)))])
    def dr(d,L):
        d.a.mat(.6,.05,0);d.t('САПСАН',.3300 if L else .3140,-.0062 if L else -.0062,.0092,'#1c1f23',.92);d.t('5,56×45',.3300 if L else .3140,-.0132,.0036,'#1c1f23',.75,'m');wing3(d,.4380,.0225 if 0 else -.0100,.0 if 0 else 1.0,'#1c1f23',.9) if 0 else None;wing3(d,.0980,.0060,1.25,'#1c1f23',.9)
        d.t('№ 3104-С',.1300 if L else .1050,-.0120,.0034,'#1c1f23',.75,'m')
        for i in range(3): d.fl([(.4480-.0050*i,.0010),(.4452-.0050*i,.0010),(.4412-.0050*i,-.0090),(.4440-.0050*i,-.0090)],'#e0761e' if i<2 else '#1c1f23',.95)
        d.a.mat(.5,0,0);d.t('0',.3880,-.0085,.0036,'#1c1f23',.9,'b',mid=True);d.t('А',.4240,-.0150,.0036,'#d8341c',.95,'b',mid=True)
        for i in range(4): d.ln([(.5050-.0200*i if 0 else .4980+.0,-.0300),(.4980,-.0300)],.0001,'#000',.0)
    r,s=sides(F,r,s,dr,3400,'PQ')
    def fin(w,o,S_):
        K=w.cls('K');g=K&(F.y<-.03);check(F,o,S_,g&F.side&(F.y>-.114),'#1f2023',.0034,.26);pebble(w,o,S_,g&~(F.side&(F.y>-.114)));pebble(w,o,S_,K&(F.y>.03)&(F.x<.24));rubber(F,o,S_,w.cls('R'));t=w.cls('M')&(F.x>.53)&(F.x<.55)&(F.y>.0872)&(np.abs(F.z)<.0022);white(o,S_,t,'#8aff5a',.35);return heat(w,F,o,.70,.76,.0130),S_
    return r,s,dict(BASE,wear=.20,edge=.45,fin=fin,seed=26,wm=np.where(mg,.3,.8))
def P_srj(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');r,s=paint(w,F,[(P,ST(w,'#2f3237',.40,.72,1,.14)),(Q,PO(w,'#3d4855',.57,2,.14)),(A,ST(w,'#33363b',.38,.8,3,.16))])
    def dr(d,L):
        d.a.mat(.55,.1,0);x=.4360 if L else .4300
        d.t('СТРИЖ',.3780 if L else .3100,-.0130 if L else -.0130,.0074,'#d8dce2',.88);d.t('9 ММ',.3180 if L else .2560,-.0130,.0040,'#d8dce2',.62,'m');swift(d,.3960 if L else .2940,-.0085,.95,'#d8dce2',.88);d.t('№ 5512-С',.2820,-.0130,.0034,'#d8dce2',.55,'m') if L else None
        d.a.mat(.5,0,0)
        for i,(q,c) in enumerate((('0','#e8e6da'),('1','#e8341c'),('А','#e8341c'))): d.t(q,(.3130,.3460,.3590)[i],(-.0355,-.0215 if 0 else -.0228,-.0228)[i],.0036,c,.9,'b',mid=True)
    r,s=sides(F,r,s,dr,3800,'PQ')
    def fin(w,o,S_): K=w.cls('K')&(F.y<-.045);check(F,o,S_,K,'#1d1f22',.0030,.25);q=w.cls('Q')&(F.y<-.05)&(F.x<.33)&(F.x>.25)&~F.side;pebble(w,o,S_,q,'#36404c',280);rubber(F,o,S_,w.cls('R'));t=w.cls('M')&(F.x>.602)&(F.x<.608)&(F.y>.0445)&(F.y<.0468)&(np.abs(F.z)<.0014);white(o,S_,t,'#8aff5a',.35);return heat(w,F,o,.63,.676,.0125),S_
    return r,s,dict(BASE,wear=.28,fin=fin,seed=27,wm=np.where(A,.45,np.where(Q,.6,1.)))
def P_trn(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');sh=A&(F.z<-.020)&(F.y>-.03);fb=A&(F.y>.05);mg=A&~sh&~fb
    def hull(m): t=np.abs((np.arctan2(F.x[m]*0+1,1)*0+(F.y[m]/.0021))%1-.5)*2;n=fbm(w.p[m],80,5,3);return (hx('#a3201a')[None]*(.74+.22*ss(.1,.5,t)[:,None]+.22*n[:,None])).astype(np.float32),np.stack([.34+.1*n,np.zeros(m.sum()),np.zeros(m.sum())],1).astype(np.float32)
    r,s=paint(w,F,[(P,ST(w,'#43474c',.48,.62,1,.14)),(Q,PO(w,'#25272a',.56,2,.14)),(mg,ST(w,'#2b2d32',.42,.75,3,.16)),(sh,hull),(fb,PO(w,'#ff5a1e',.3))]);s[fb]=[.3,0,.4]
    def dr(d,L):
        d.a.mat(.58,.1,0)
        if L: d.t('ТАРАН',.3520,.0138,.0084,'#d8dce2',.90);ram(d,.3640,.0184,1.10,'#d8dce2',.9)
        else: d.t('ТАРАН',.1960,.0120,.0120,'#d8dce2',.90);ram(d,.1790,.0186,1.45,'#d8dce2',.9);d.t('№ 1201-Т',.2300,.0030,.0040,'#d8dce2',.6,'m')
        d.t('КАЛ. 12',.3480 if L else .1960,-.0075 if L else .0030,.0042,'#d8dce2',.62,'m')
        # yellow and black stripes in front of the door crown
        for i in range(5): x=.3990-.0002-i*.0;break
    r,s=sides(F,r,s,dr,4200,'P')
    def fin(w,o,S_):
        brass(w,o,S_,w.cls('B')&(F.z<-.022)&(F.y>.018));q=w.cls('Q')&(F.x>.40)&(F.y<-.018);pebble(w,o,S_,q,'#25272a',300,.9);rubber(F,o,S_,w.cls('R'));cr=w.cls('M')&(F.x>.5555)&(np.hypot(F.y-.012,F.z)>.0135);n=fbm(w.p,90,4,3);o[cr]=mix(o[cr],hx('#8d9197')[None]*(.8+.4*n[cr,None]),.75*ss(.5555,.5640,F.x[cr]));return heat(w,F,o,.53,.566,.0205,.012),S_
    return r,s,dict(BASE,wear=.34,fin=fin,seed=28,wm=np.where(P,1.,np.where(Q,.22,.5)))
def P_isk(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');mg=A&(F.y<-.05);r,s=paint(w,F,[(P,ST(w,'#282b30',.32,.80,1,.16)),(Q,PO(w,'#5c6975',.60,2,.12)),(mg,ST(w,'#6c7177',.34,.9,3,.14)),(A&~mg,PO(w,'#f2f2ee',.4))]);fr=A&(F.x>.17)&(F.y>0);r[fr]=hx('#ff6a1a');s[fr]=[.4,0,.45]
    def dr(d,L):
        d.a.mat(.5,.4,0);d.t('ІСКРА',.1660 if L else .0980,-.0036 if L else -.0066,.0064 if L else .0056,'#d8dce2',.88);d.t('9×19',.1290 if L else .0980,-.0085,.0026,'#d8dce2',.6,'m') if L else None;spark(d,.0860 if L else .1640,.0000,.86,'#ff8a2a',.95)
        d.a.mat(.6,0,0);d.t('№ 7040-І',.1740 if 0 else .1420,-.0245,.0024,'#e4e8ec',.6,'m')
    r,s=sides(F,r,s,dr,5200,'PQ')
    def fin(w,o,S_): K=w.cls('K')&(F.y<-.03)&(F.y>-.105);check(F,o,S_,K,'#1d1f22',.0022,.23);q=w.cls('Q')&(F.y<-.036)&(F.x<.085)&~F.side;pebble(w,o,S_,q,'#51606c',420);t=w.cls('B')&(F.x>.19);o[t]=hx('#3a3d43');S_[t]=[.3,1,0];return o,S_
    return r,s,dict(BASE,wear=.26,fin=fin,seed=29,wm=np.where(Q,.5,1.))
def P_rys(w):
    F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');r,s=paint(w,F,[(P,PO(w,'#555a45',.58,1,.12)),(A,ST(w,'#b8862c',.28,1.,4,.08))])
    def dr(d,L):
        d.a.mat(.62,.05,0);d.t('РИСЬ',.5500 if L else .4900,-.0430,.0088,'#e2e4d6',.90);d.t('КАЛ. 6,5',.4990 if L else .4560,-.0380,.0038,'#e2e4d6',.75,'m');d.t('№ 0615-Р',.4990 if L else .4560,-.0436,.0034,'#e2e4d6',.65,'m');lynx(d,.0480,-.0550 if 0 else .0,.0 if 0 else 0.0,'#14160f',.0) if 0 else None
        lynx(d,.5720 if L else .4400,-.0368,1.05,'#e2e4d6',.9)
    r,s=sides(F,r,s,dr,3400,'P')
    def fin(w,o,S_):
        K=w.cls('K');g=K&(F.y<-.05)&(F.x>.27)&(F.x<.34);check(F,o,S_,g,'#1f2023',.0026,.30);pebble(w,o,S_,K&(F.x<.23)&(F.y>.012));rubber(F,o,S_,w.cls('R')&(F.x<.04));scopef(w,F,o,S_,.0560,.4540,.2960,.6220,.0195,.0250,.0128);o=heat(w,F,o,.96,1.045,.0150);return o,S_
    return r,s,dict(BASE,wear=.20,edge=.45,fin=fin,seed=30)
NW={k:globals()['P_'+k] for k in ('plz','gdk','srn','obr','jlo','sps','srj','trn','isk','rys')};DW.update(NW)
if __name__=='__main__':
    for k in sys.argv[1:] or list(NW): SK[k]=(k,NW[k]);t=time.time();make(k,f'o/{k}',1024);print(k,round(time.time()-t,1),'s',os.path.getsize(f'o/{k}.jpg')//1024,'+',os.path.getsize(f'o/{k}_m.jpg')//1024,'KB',flush=True)
