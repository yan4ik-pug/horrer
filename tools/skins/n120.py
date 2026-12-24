"""The 120 skins of the user's sheet (12 for each of the ten new weapons): motifs. The rows are in n120a.py and n120b.py.
python3 n120.py ids... -> o/{id}.jpg + o/{id}_m.jpg   (id = 304 + row*12 + column - 1)"""
from pnew import *
WK=['sps','srj','trn','isk','rys','plz','gdk','srn','obr','jlo'];ID0=304
N_={}
def S(r,c):
    def f(g): N_[ID0+r*12+c-1]=(WK[r],g);return g
    return f
V3f=lambda *a:np.array(a,np.float32)
def prep(k):
    """the weapon, the points that get the pattern, where the painted side is, and the factory look of everything else"""
    w=Wp(k);F=w.F=Fr(w);P,Q,A=(w.cls(c) for c in 'PQA');m=P|Q|A;w.pump=np.zeros(w.N,bool);w.chk=np.zeros(w.N,bool)
    if k in('sps','gdk','isk'): m&=~(A&(F.y>-.05))
    if k=='trn': m&=~(A&(F.z<-.020)&(F.y>-.03))&~(A&(F.y>.05));w.pump=Q&(F.x>.40)&(F.y<-.018);m&=~w.pump
    if k=='rys': m&=~A
    w.pm=m;w.F=F;g=.005;s=w.pm&F.side;H=np.zeros((int(1/g)+12,int(w.h/g)+12),np.uint8);iu=np.clip(((w.u[s])/g).astype(int)+4,0,H.shape[0]-1);iv=np.clip((w.v[s]/g).astype(int)+4,0,H.shape[1]-1);H[iu,iv]=1;w.oc=cv2.morphologyEx(H,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8));w.dt=cv2.distanceTransform(w.oc,cv2.DIST_L2,3)*g;w.do=cv2.distanceTransform(1-w.oc,cv2.DIST_L2,3)*g;w.g=g
    f=f'fac_{k}.npz'
    if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime(f'bk_{k}.npz'): z=np.load(f);w.fr,w.fs=z['r'].astype(np.float32)/255,z['s'].astype(np.float32)/255
    else: r,s_,o=NW[k](w);o.setdefault('seed',1);r,s_=finish(w,r,s_,o);w.fr,w.fs=r,s_;np.savez(f,r=(r*255+.5).astype(np.uint8),s=(s_*255+.5).astype(np.uint8))
    return w
def on(w,x,y):
    """distance to the edge of the painted side: >0 inside, <0 outside"""
    i,j=int(x/w.g)+4,int(y/w.g)+4
    if i<0 or j<0 or i>=w.oc.shape[0] or j>=w.oc.shape[1]: return -1.
    return float(w.dt[i,j]-w.do[i,j])
def pds(w,r,seed,pad=.012,n=6000,avoid=(),keep=None):
    """evenly scattered points over the painted side; avoid: circles (x,y,r) that stay free"""
    rg=np.random.default_rng(seed);L=[]
    for _ in range(n):
        x,y=rg.uniform(-.01,1.01),rg.uniform(-.01,w.h+.01)
        if on(w,x,y)<-pad or any((x-a)**2+(y-b)**2<(c+r*.45)**2 for a,b,c in avoid) or (keep and not keep(x,y)): continue
        if all((x-a)**2+(y-b)**2>r*r for a,b in L): L.append((x,y))
    return L
WCN={}
def make2(i,out,sz=1024,q=84):
    k,f=N_[i]
    if k not in WCN: WCN.clear();WCN[k]=prep(k)
    w=WCN[k];r,s,o=f(w);r=np.asarray(r,np.float32).copy();s=(np.tile(V3(.42,.1,0),(w.N,1)) if s is None else np.asarray(s)).astype(np.float32).copy();o=dict(dict(wear=.12,edge=.5,grime=.06,seed=i),**o);pm=w.pm.copy()
    if 'pump' in o and w.pump.any(): m=w.pump;n=fbm(w.p[m],60,5,3);r[m]=hx(o['pump'])*(.72+.5*n[:,None]);s[m]=[.52,.1,0];pm|=m
    c0=w.c;c=w.c.copy();c[pm]=ord('P');c[~pm&np.isin(c,[ord(t) for t in 'PQA'])]=ord('M');w.c=c;o['pc']='P';o['ac']=None;A,B=finish(w,r,s,o);w.c=c0;F=w.F
    if k=='obr': q_=pm&w.cls('Q')&(F.x>.300)&(F.x<.408)&(F.y<-.0125)&(F.y>-.0300)&(np.abs(F.x-.352)>.0135);check(F,A,B,q_,None,.0021,.58,(float(B[q_,0].mean())+.12,float(B[q_,0].mean())-.05),(.80,.28),float(B[q_,1].mean()))
    if k=='plz': q_=pm&w.cls('Q')&F.side&(F.y<-.058)&(F.y>-.128)&(F.x<.345);check(F,A,B,q_,None,.0030,.25,(.55,.34),(.80,.28),float(B[q_,1].mean()))
    A=np.where(pm[:,None],A,w.fr);B=np.where(pm[:,None],B,w.fs);save(w,A,B,out,q,sz,wq=(84,80))
# ------------------------------------------------------------------ helpers
def pl(w,rgb,sf,d,px=2600): return lay(w,rgb,sf,d,px)
def nz(w,f=20,seed=0,o=4,st=(1,1.6,1.6)): return fbm(w.p*V3f(*st),f,seed,o)
def flat2(w,c0,c1,f=14,seed=0,ro=.34,me=.2,st=(1,1.6,1.6),a=.28,b=.72):
    n=nz(w,f,seed,4,st);return mix(hx(c0)[None],hx(c1)[None],ss(a,b,n)).astype(np.float32),np.stack([ro+.12*(n-.5),np.full(w.N,me),np.zeros(w.N)],1).astype(np.float32)
def twoside(w,rgb,sf,d,px=2600):
    """letters: d(a,fx) with fx=-1 for the right side, so that nothing is mirrored"""
    for L,fx in ((w.left,1),(~w.left,-1)):
        a=w.art(px);d(a,fx);A,B=a.get(w.u,w.v);rgb,sf=over(rgb,sf,(A*L[:,None],B*L[:,None]))
    return rgb,sf
def mane(a,x,y,L,h,rot,n,C,seed=0,fx=1,fy=1,lean=1.3,ink=None):
    """a tuft of flame-like strokes that lean back"""
    rg=np.random.default_rng(seed);a.push(x,y,1,rot,fx,fy)
    for i in range(n):
        t=2*i/max(n-1,1)-1;X=L*t*.5;H=h*rg.uniform(.75,1.2)*(1-.42*abs(t)**1.5);b=H*lean*rg.uniform(.85,1.15);q=L/n*rg.uniform(.40,.56);p=f'M {X-q} {q*.3} C {X-q*.6} {-H*.45} {X+b*.30} {-H*.80} {X+b} {-H} C {X+b*.50} {-H*.52} {X+q*1.5} {-H*.32} {X+q} {q*.2} C {X+q*.4} {q*.9} {X-q*.4} {q*1.} {X-q} {q*.3} Z'
        if ink: a.line(p,q*.35,ink)
        a.fill(p,None,sh=a.lin(X,q,X+b,-H,[(0,C['b']),(.5,C['l']),(1,C['h'])]))
        a.line(f'M {X-q*.35} {-H*.1} C {X-q*.1} {-H*.5} {X+b*.4} {-H*.78} {X+b*.85} {-H*.93}',q*.18,C['h'],.8)
    a.pop()
def drag(w,rgb,sf,pts,w0,w1,C,hd,man=(),seed=1,spk=1,gl=.15,n=150,auto=None,row=.55,ink=None,extra=None,fc=None,halo='#050507'):
    """a dragon along the weapon: pts from the neck to the tail, hd=(x,y,r,rot,fx); tufts of strokes around it"""
    def d(a):
        a.mat(.30,.1,gl);M=list(man);f=fc or C
        if auto:
            r,L,h,sd=auto;P=spl(pts,40);rg=np.random.default_rng(sd)
            for x,y in pds(w,r,sd,.004):
                q=min(math.hypot(x-a_,y-b_) for a_,b_ in P)
                if q<w0*1.25+h*.3 or math.hypot(x-hd[0],y-hd[1])<hd[2]*1.35: continue
                M.append((x,y,L*rg.uniform(.7,1.2),h*rg.uniform(.7,1.2),rg.uniform(-28,28)+(0 if rg.random()<.6 else 150),int(rg.integers(4,8))))
        for i,(x,y,L,h,t,k) in enumerate(M): mane(a,x,y,L,h,t,k,f,seed*31+i,ink=ink)
        P=poly(spl(pts,60),False);a.mat(.4,.1,0);a.line(P,w0*3.0,halo,.85,blur=w0*.55);a.fill(f'O {hd[0]} {hd[1]} {hd[2]*1.05}',halo,.85,blur=hd[2]*.28)
        a.mat(.28,.3,gl*.7);serp(a,pts,w0,w1,C,spikes=spk,n=n,row=row);dhead(a,hd[0],hd[1],hd[2],C,hd[3],hd[4])
        if extra: extra(a)
    return pl(w,rgb,sf,d)
def zap(w,c0,c1,bc,core,g2,L=(),seed=1,wd=.0034,auto=0,f=9,cr=.45,gl=1.,br=.8,jag=.17,ln=(.12,.26),me=.35,hor=.6):
    """clouds, thin cracks of light and big branching lightnings; L: bolts by hand, auto: how many more"""
    k=nz(w,f,seed);rgb=mix(hx(c0)[None],hx(c1)[None],ss(.28,.74,k)).astype(np.float32);sf=np.tile(V3f(.27,me,0),(w.N,1)).astype(np.float32);c,g=crk(w,8,seed+4,.012,.07,.07);m=ss(.42,.6,fbm(w.p,6.5,seed+9,2));rgb=rgb+(g*m)[:,None]*hx(bc)[None]*cr;rgb,sf=glowto(np.clip(rgb,0,1),sf,c*m*.8,g2,.7*gl);rg=np.random.default_rng(seed);B=list(L);t=0
    while len(B)<len(L)+auto and t<4000:
        t+=1;x,y=rg.random(),rg.random()*w.h
        if on(w,x,y)<.004: continue
        a_=rg.normal(0,.35) if rg.random()<hor else rg.uniform(-1.5,1.5);l=rg.uniform(*ln);x2,y2=x+l*math.cos(a_),y+l*math.sin(a_)
        if on(w,x2,y2)<-.01 or on(w,(x+x2)/2,(y+y2)/2)<-.004: continue
        B.append((x,y,x2,y2))
    def d(a):
        a.mat(.25,0,gl)
        for i,q in enumerate(B): bolt(a,*q[:4],bc,core,wd*(q[4] if len(q)>4 else 1.),seed*100+i,br,jag,1,g2=g2)
    return pl(w,rgb,sf,d)
def eyeL(a,x,y,r,dk='#17300a',md='#8ad42e'):
    """an eye in the scales: folds of skin around it"""
    a.fill(f'E {x} {y} {r*1.95} {r*1.62}',dk,.8,blur=r*.25)
    for i in range(3): a.line(f'E {x} {y} {r*(1.75-.24*i)} {r*(1.42-.2*i)}',r*.10,(md,dk,md)[i],.9)
    a.mat(.12,.1,.18);eyeb(a,x,y,r)
def scal(w,cols,f,seed=3,eye=None,dk='#0a1406',j=.62,st=(1,1,1),ro=.3,md=None,bump=.6,me=.15,big=.0):
    c,d=reptile(w,f,seed,cols,j,st,dk,bump);n=fbm(w.p*V3f(1,1.6,1.6),6,seed+7,3);c=c*(.70+.55*ss(.25,.7,n))[:,None];sf=np.tile(V3f(ro,me,0),(w.N,1)).astype(np.float32)
    if eye: return pl(w,c.astype(np.float32),sf,lambda a:eyeL(a,*eye,dk,md or cols[-1][1]))
    return c.astype(np.float32),sf
def baro(w,b0,b1,col,hi,R=.05,seed=1,k=.62,lv=6,sh='#000000',shk=.5,me=.9,ro=.24,bme=.45,bro=.34,avoid=(),bg=None,extra=None,eng=False,wd=.17,turns=(.85,1.15),pad=.02,g=0.):
    """rich scrolls with acanthus leaves over everything"""
    rgb,sf=bg if bg else base(w,b0,b1,18,seed,bro,bme);P=pds(w,R,seed,pad,avoid=avoid);rg=np.random.default_rng(seed+1);Q=[]
    for x,y in P:
        r=R*k*rg.uniform(.75,1.15);t0=rg.uniform(0,360);c=math.radians(t0);Q.append((x+r*math.cos(c),y+r*math.sin(c),r,t0,rg.uniform(*turns),int(rg.choice([-1,1])),lv+int(rg.integers(-1,2)),int(rg.integers(1e6))))
    def go(a,c,h): [scroll(a,x,y,r,math.radians(t0),tn,sg,c,h,r*wd,l,s) for x,y,r,t0,tn,sg,l,s in Q]
    def d(a):
        if eng: engr(a,go)
        else:
            a.mat(bro+.1,bme,0);o=R*.030
            for dx,dy in ((o,o),(-o*.6,-o*.4),(o,-o*.5),(-o*.5,o)): a.push(dx,dy);go(a,sh,sh);a.pop()
            a.mat(ro,me,g);go(a,col,hi)
        if extra: extra(a)
    return pl(w,rgb,sf,d)
def suns(w,st,v,sun_=None,palms=(),ink=INK,seed=3,ro=.28,me=.15,birds_=(),nzk=.16,sc=('#ffe27a','#ff9a3c','#ff5a7a'),cut=False,far=None,steps=0):
    """sunset over the height of the weapon, a sun, palms"""
    n=nz(w,9,seed,3,(1,3.,2.));t=np.clip((w.v-v[0])/(v[1]-v[0])+(n-.5)*nzk,0,1);rgb=ramp(t,st).astype(np.float32);sf=np.tile(V3f(ro,me,0),(w.N,1)).astype(np.float32)
    if far is not None: rgb=far(rgb,n)
    def d(a):
        a.mat(ro,.05,.28)
        if sun_: sun(a,*sun_,*sc,cut=cut)
        a.mat(ro+.05,0,0)
        for i,q in enumerate(palms): palm(a,q[0],q[1],q[2],ink,q[3] if len(q)>3 else .08,q[4] if len(q)>4 else 1.15,seed*10+i)
        if birds_: birds(a,birds_,.008,ink)
    return pl(w,rgb,sf,d,3000)
def circ2(a,P,seed,c,hi,w=.0018,st=.013,gl=1.,ln=(1,5),k=(2,6),dot=1.9):
    """lines of a circuit board that start at the points P"""
    rg=np.random.default_rng(seed)
    for x,y in P:
        x=round(x/st)*st;y=round(y/st)*st;q=[(x,y)];dx,dy=int(rg.choice([-1,1])),0
        for _ in range(int(rg.integers(*k))):
            L=st*rg.integers(*ln)*(1 if dx==0 or dy==0 else .7);x+=dx*L;y+=dy*L;q.append((x,y));t=rg.random()
            if dy==0: dy=int(rg.choice([-1,1]));dx=dx if t<.6 else 0
            else: dx,dy=(dx or int(rg.choice([-1,1]))),0
        p=poly(q,False)
        if gl: a.line(p,w*4.5,c,.38*gl,blur=w*2.)
        a.line(p,w*1.25,c);a.line(p,w*.62,hi)
        for X,Y in (q[0],q[-1]): a.fill(f'O {X} {Y} {w*dot}',hi);a.fill(f'O {X} {Y} {w*dot*.45}',c)
def cir(w,b0,b1,lays,seed=1,st=.013,wd=.0018,R=.03,bg=None,extra=None,me=.35,gl=.95,hz=1.,**k):
    """lays: (colour, light colour, spacing of the starts); hz = haze of light around the lines"""
    rgb,sf=bg if bg else flat2(w,b0,b1,8,seed,.3,me)
    def d(a):
        a.mat(.25,0,gl)
        for i,(c,h,r) in enumerate(lays): circ2(a,pds(w,r,seed*7+i,.0),seed*13+i,c,h,wd,st,hz,**k)
        if extra: extra(a)
    return pl(w,rgb,sf,d)
def daisy(a,x,y,r,rot,c0,c1,cc=('#ffd84a','#c8761a'),n=10,out=None,al=1.,wd=1.,in_=None):
    """a flower seen from above: petals with veins and a centre with seeds"""
    a.push(x,y,r,rot);g=360/n;W=math.tan(math.radians(g/2))*.98*wd
    for j,(L,sh) in enumerate(((1.,0),(.80,g/2))):
        if j and n>9: pass
        for i in range(n):
            a.push(0,0,1,i*g+sh);p=f'M 0 -.10 C {W*.62} {-L*.36} {W*1.18} {-L*.70} {W*.50} {-L*.95} C {W*.22} {-L*1.03} {-W*.22} {-L*1.03} {-W*.50} {-L*.95} C {-W*1.18} {-L*.70} {-W*.62} {-L*.36} 0 -.10 Z';a.line(p,.07,out or in_ or c1,al);a.fill(p,None,al,sh=a.lin(0,-L,0,0,[(0,c0),(.45,c0 if not j else c0),(1,c1)]));a.line(f'M 0 {-L*.30} L 0 {-L*.82}',.03,c1,.7*al);a.pop()
    a.fill('O 0 0 .27',out or cc[1],al);a.fill('O 0 0 .235',None,al,sh=a.rad(-.05,-.06,.27,[(0,cc[0]),(1,cc[1])]))
    for i in range(13): t=i*2.4;q=.055*math.sqrt(i);a.fill(f'O {q*math.cos(t)} {q*math.sin(t)} .022',cc[1],al);a.fill(f'O {q*math.cos(t)-.006} {q*math.sin(t)-.008} .012','#fff4b8',al)
    a.pop()
def sprig(a,x,y,L,rot,col,hi,n=3,seed=0,bud=None):
    """a stem with leaves on both sides"""
    rg=np.random.default_rng(seed);a.push(x,y,L,rot);b=rg.uniform(-.25,.25);a.line(f'M 0 0 Q .5 {b} 1 0',.05,col)
    for i in range(n):
        t=(i+.35)/n;X=t;Y=2*t*(1-t)*b
        for s in (-1,1): leaf(a,X,Y,.44*(1.1-.35*t)*rg.uniform(.85,1.15),s*rg.uniform(.6,1.),col,hi,.32)
    leaf(a,1,0,.40,0,col,hi,.32)
    if bud: a.fill('O 1.2 0 .16',bud)
    a.pop()
def flow(w,rgb,sf,cols,R=.075,seed=1,leafc=(('#2f8a2a','#a8e06a'),),k=.5,avoid=(),spr=1,buds=None,out=None,fill_=True,n=(9,12),ro=.34,small=True):
    """flowers in all sizes with leaves between them; cols: (petal, petal at the centre, (centre, centre edge))"""
    rg=np.random.default_rng(seed);P=pds(w,R,seed,.014,avoid=avoid);G=pds(w,R*.42,seed+1,.012,avoid=avoid)
    def d(a):
        a.mat(ro+.06,0,0)
        for i,(x,y) in enumerate(G):
            q=min([math.hypot(x-u,y-v) for u,v in P] or [9.])
            if q<R*.36: continue
            c=leafc[int(rg.integers(len(leafc)))];sprig(a,x,y,R*rg.uniform(.30,.46)*spr,rg.uniform(0,360),*c,int(rg.integers(1,4)),i,buds[int(rg.integers(len(buds)))] if buds and rg.random()<.4 else None)
        a.mat(ro,0,.05)
        for x,y in P: c=cols[int(rg.integers(len(cols)))];daisy(a,x,y,R*k*rg.uniform(.82,1.1),rg.uniform(0,60),c[0],c[1],c[2],int(rg.integers(*n)),out=out)
        if small:
            for x,y in G:
                q=min([math.hypot(x-u,y-v) for u,v in P] or [9.])
                if R*.62<q<R*.95 and rg.random()<.5: c=cols[int(rg.integers(len(cols)))];daisy(a,x,y,R*.17,rg.uniform(0,60),c[0],c[1],c[2],6,out=out)
    return pl(w,rgb,sf,d,3000)
def saks(w,rgb,sf,R,seed,cols,k=.52,twigs=(),bark='#3a1a22',pet='#f0608f',ro=.32,small=.5,avoid=(),hi='#7a4a50',pn=70):
    """cherry blossom: big and small flowers, twigs, falling petals"""
    rg=np.random.default_rng(seed);P=pds(w,R,seed,.014,avoid=avoid);G=pds(w,R*.5,seed+2,.01,avoid=avoid)
    def d(a):
        a.mat(ro+.12,0,0);E=[]
        for j,(pts,w0,w1) in enumerate(twigs): limb(a,pts,w0,w1,bark,seed+j,5,E,hi)
        a.mat(ro,0,.04)
        for x,y in G:
            q=min([math.hypot(x-u,y-v) for u,v in P] or [9.])
            if q>R*.55 and rg.random()<small: c=cols[int(rg.integers(len(cols)))];sakura(a,x,y,R*.24*rg.uniform(.8,1.2),rg.uniform(0,72),c[0],c[1])
        for x,y in P: c=cols[int(rg.integers(len(cols)))];sakura(a,x,y,R*k*rg.uniform(.80,1.12),rg.uniform(0,72),c[0],c[1])
        for _ in range(pn):
            x,y=rg.random(),rg.random()*w.h
            if on(w,x,y)>-.01: a.push(x,y,R*.12*rg.uniform(.7,1.3),rg.uniform(0,360));a.fill('M 0 0 C .5 -.8 1.2 -.5 1.3 0 C 1.1 .5 .4 .5 0 0 Z',pet,.9);a.pop()
    return pl(w,rgb,sf,d,3000)
def planet(a,x,y,r,c=('#ffd9a0','#f0709a','#6a1a8a'),ring='#ffe0f0',rot=-20,k=2.0,glow='#ff9ad8'):
    a.fill(f'O {x} {y} {r*1.5}',glow,.35,blur=r*.4);a.push(x,y,r,rot);R=f'E 0 0 {k} {k*.24}';top=skia.Path();top.addRect(skia.Rect.MakeLTRB(-3,-3,3,0));bot=skia.Path();bot.addRect(skia.Rect.MakeLTRB(-3,0,3,3))
    a.clip(top);a.line(R,.17,ring,.55);a.line(R,.07,'#ffffff',.9);[q.restore() for q in (a.ca,a.cb)]
    a.fill('O 0 0 1',None,sh=a.rad(-.35,-.4,1.7,[(0,c[0]),(.45,c[1]),(1,c[2])]));p=skia.Path();p.addCircle(0,0,1);a.clip(p)
    for y0,h,q,al in ((-.62,.16,c[0],.5),(-.28,.10,c[2],.35),(.02,.22,c[0],.45),(.42,.12,c[2],.4)): a.fill(f'M -1.1 {y0} Q 0 {y0+.22} 1.1 {y0} L 1.1 {y0+h} Q 0 {y0+h+.22} -1.1 {y0+h} Z',q,al)
    [q.restore() for q in (a.ca,a.cb)]
    a.clip(bot);a.line(R,.17,ring,.6);a.line(R,.07,'#ffffff',.95);[q.restore() for q in (a.ca,a.cb)];a.pop()
def web(a,x,y,r,col,seed=0,sp=9,rings=6,wd=.0011,al=.9):
    rg=np.random.default_rng(seed);t=[2*math.pi*(i+rg.uniform(-.28,.28))/sp for i in range(sp)];t0=rg.uniform(0,6.28);t=[q+t0 for q in t]
    for q in t: a.line(f'M {x} {y} L {x+r*1.12*math.cos(q)} {y+r*1.12*math.sin(q)}',wd*1.1,col,al,cap=False)
    for j in range(1,rings+1):
        R=r*(j/rings)**1.25;p=skia.Path()
        for i in range(sp):
            u,v=t[i],t[(i+1)%sp]+(2*math.pi if i==sp-1 else 0);m=(u+v)/2;k=R*(.80+rg.uniform(-.05,.05));q=R*rg.uniform(.97,1.03);p.moveTo(x+R*math.cos(u),y+R*math.sin(u));p.quadTo(x+k*math.cos(m),y+k*math.sin(m),x+R*math.cos(v),y+R*math.sin(v))
        a.line(p,wd,col,al*.92,cap=False)
def spider(a,x,y,r,col,hi,glow=1.,dk='#140306'):
    a.fill(f'O {x} {y} {r*1.9}',col,.42*glow,blur=r*.75);a.push(x,y,r)
    for s in (-1,1):
        for i,(ax,ay,bx,by) in enumerate(((.70,-.95,.62,-1.55),(1.05,-.52,1.55,-.86),(1.08,.12,1.62,.46),(.80,.62,.98,1.42))): p=f'M {s*.16} {-.18+i*.12} L {s*ax} {ay} L {s*bx} {by}';a.line(p,.17,dk);a.line(p,.095,col);a.line(p,.035,hi)
    for e in ('E 0 .36 .36 .50','E 0 -.30 .24 .26'): a.line(e,.10,dk);a.fill(e,None,sh=a.rad(-.1,.1,.75,[(0,hi),(.45,col),(1,dk)]))
    a.fill('M -.12 .18 L .12 .18 L -.12 .60 L .12 .60 Z',hi,.95);a.fill('O -.08 -.42 .045','#fff');a.fill('O .08 -.42 .045','#fff');a.pop()
def webs(w,rgb,sf,col,R=.10,seed=1,main=None,sp=(8,11),wd=.0011,al=.85,gl=.1,small=1.05):
    rg=np.random.default_rng(seed);P=pds(w,R,seed,.03,avoid=[(main[0],main[1],main[2]*.6)] if main else ())
    def d(a):
        a.mat(.3,0,gl)
        for i,(x,y) in enumerate(P): web(a,x,y,R*small*rg.uniform(.85,1.15),col,seed*17+i,int(rg.integers(*sp)),int(rg.integers(5,7)),wd,al)
        if main: web(a,*main[:3],col,seed+99,13,8,wd*1.2,1.)
    return pl(w,rgb,sf,d,3000)
def marb(w,cols,vein=None,seed=1,f=5.5,vw=.05,ro=.18,me=.1,vf=5.,wp=.09,vme=.9,gl=0,va=1.,st=(1,1.5,1.5),amp=1.,thin=1.):
    """polished stone: folded clouds and thin veins"""
    q=warp(w.p*V3f(*st),6,wp,seed);n=fbm(q,f,seed+3,5,.55);k=1-np.abs(fbm(q+2.2,f*1.7,seed+5,4,.5)*2-1);t=eq(.7*n+.3*k);rgb=ramp(t,cols).astype(np.float32)*(.93+.14*fbm(w.p,50,seed+8,3))[:,None];sf=np.tile(V3f(ro,me,0),(w.N,1)).astype(np.float32)
    if vein:
        q2=warp(w.p*V3f(*st),vf*1.4,.11,seed+11);l=np.abs(fbm(q2,vf,seed+13,3,.5)-.5);l2=np.abs(fbm(q2+5.1,vf*2.1,seed+17,3,.5)-.5);m=ss(.38,.62,fbm(w.p,5,seed+19,2));v=np.maximum(np.clip(1-l/(vw*.32*thin),0,1)*(.35+.65*m),np.clip(1-l2/(vw*.18*thin),0,1)*m*.8)*va;g=np.exp(-l/(vw*.9))*(.35+.65*m)*.35*va;rgb=mix(rgb,hx(vein)[None],np.clip(g,0,1));rgb=mix(rgb,hx(vein)[None]*1.05,np.clip(v*1.4,0,1));sf[:,1]=np.maximum(sf[:,1],v*vme);sf[:,2]=np.maximum(sf[:,2],v*gl)
    return np.clip(rgb,0,1).astype(np.float32),sf
def emb(w,bg,col,s=.0046,T=24,pat=None,seed=1,ro=.72,ln=.10,off=(0,0)):
    """cross-stitch embroidery on linen: pat(x,y) with x,y in -T/2..T/2 gives a letter of col or None"""
    u,v=w.u/s+off[0],w.v/s+off[1];i,j=np.floor(u).astype(int),np.floor(v).astype(int);fx,fy=(u-i)*2-1,(v-j)*2-1;L=np.zeros((T,T),int);K=list(col)
    for a in range(T):
        for b in range(T): q=pat(a-T//2,b-T//2);L[a,b]=K.index(q)+1 if q else 0
    c=L[i%T,j%T];tb=np.stack([hx(bg)]+[hx(col[q]) for q in K]);wv=.5+.5*np.sin(w.u/s*2*np.pi*2)*np.sin(w.v/s*2*np.pi*2);n=fbm(w.p,80,seed,3);lin=hx(bg)[None]*(1-ln+ln*1.4*wv[:,None])*(.94+.12*n[:,None])
    d1,d2=np.abs(fx-fy)*.7071,np.abs(fx+fy)*.7071;d=np.minimum(d1,d2);top=d1<=.40;t=np.clip(1-d/.44,0,1);inb=(np.abs(fx)<.97)&(np.abs(fy)<.97);al=np.where((c>0)&inb,ss(.0,.22,t),0.);tw=.80+.30*np.sqrt(t)+.10*np.sin((fx+fy)*9*np.where(top,1,-1));th=tb[c]*tw[:,None]*np.where(top,1.,.86)[:,None]*(.92+.16*n[:,None])
    sh=np.where(c>0,.80,1.);return mix(lin*sh[:,None],th,al).astype(np.float32),np.tile(V3f(ro,0,0),(w.N,1)).astype(np.float32)
def badge(a,x,y,r,bg,ring,ring2=None):
    a.fill(f'O {x} {y} {r*1.06}','#000000',.35,blur=r*.08);a.fill(f'O {x} {y} {r}',ring);a.fill(f'O {x} {y} {r*.90}',bg)
    if ring2: a.line(f'O {x} {y} {r*.80}',r*.035,ring2)
def tryz(a,x,y,r,bg,ring,col,dk,ring2=None):
    """the trident in a round badge"""
    badge(a,x,y,r,bg,ring,ring2);a.push(0,0);tryzub(a,x+r*.02,y+r*.045,r*.80,dk);tryzub(a,x,y+r*.02,r*.80,col);a.pop()
def spls(w,rgb,sf,cols,R=.05,seed=1,k=(.35,.75),drip=.3,avoid=(),ro=.26,extra=None,dots=140,gl=.06):
    rg=np.random.default_rng(seed);P=pds(w,R,seed,.02,avoid=avoid);rg.shuffle(P)
    def d(a):
        a.mat(ro,0,gl)
        for i,(x,y) in enumerate(P): splash(a,x,y,R*rg.uniform(*k),cols[i%len(cols)],seed*31+i,int(rg.integers(1,4)) if rg.random()<drip else 0)
        for _ in range(dots):
            x,y=rg.random(),rg.random()*w.h
            if on(w,x,y)>-.004: a.fill(f'O {x} {y} {R*rg.uniform(.02,.09)}',cols[int(rg.integers(len(cols)))])
        if extra: extra(a)
    return pl(w,rgb,sf,d,3000)
def txtc(a,s,x,y,h,col,fx=1,f='b'):
    """letters in the middle of a badge, never mirrored"""
    a.push(x,y,1,0,fx);txt(a,s,0,h*.36,h,col,1.,f,.0,True);a.pop()
def bands(w,L,per,k=.75,bg='#f2f3f5',seed=1,ro=.24,me=.08,edge=.0022,ink=None):
    """slanting racing stripes: L=[(from,to,colour)] inside the period"""
    t=(w.u+(w.v-.09)*k)%per;n=fbm(w.p,30,seed,3);rgb=(np.tile(hx(bg),(w.N,1))*(.95+.10*n[:,None])).astype(np.float32)
    for a,b,c in L: m=(t>=a)&(t<b);rgb[m]=hx(c)*(.94+.12*n[m,None]);
    if ink:
        for a,b,c in L:
            for e in (a,b): q=np.abs(t-e)<edge*.5;rgb[q]=hx(ink)
    return rgb,np.tile(V3f(ro,me,0),(w.N,1)).astype(np.float32)
def xglow(a,x,y,r,c,core='#ffffff'):
    p=f'M {x-r} {y-r} L {x+r} {y+r} M {x+r} {y-r} L {x-r} {y+r}';a.line(p,r*.9,c,.4,blur=r*.3);a.line(p,r*.40,c);a.line(p,r*.16,core)
def star5(a,x,y,r,col,rot=0): a.push(x,y,r,rot);a.fill('M 0 -1 L .2245 -.309 L .951 -.309 L .363 .118 L .588 .809 L 0 .382 L -.588 .809 L -.363 .118 L -.951 -.309 L -.2245 -.309 Z',col);a.pop()
if __name__=='__main__':
    import n120 as M_;import n120a;
    try: import n120b
    except ImportError: pass
    A=[];
    for a in sys.argv[1:]: A+=range(int(a.split('-')[0]),int(a.split('-')[1])+1) if '-' in a else [int(a)]
    A=[i for i in A if i in M_.N_];A.sort(key=lambda i:M_.N_[i][0])
    for i in A: t=time.time();M_.make2(i,f'o/{i}');print(i,M_.N_[i][0],round(time.time()-t,1),'s',os.path.getsize(f'o/{i}.jpg')//1024,'+',os.path.getsize(f'o/{i}_m.jpg')//1024,'KB',flush=True)
