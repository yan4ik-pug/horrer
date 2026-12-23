"""Vector pictures used on the skins. Every one is drawn around (0,0) in a box of about -1..1."""
from pt import *
def frond(a,th,L,dr,col,wd=.26,n=15,al=1.):
    p=skia.Path();c,s=math.cos(th),-math.sin(th);pt=lambda t:(c*L*t,s*L*t+dr*t*t);sg=1 if c>=0 else -1
    for i in range(n):
        t=.12+.86*i/(n-1);x,y=pt(t);x2,y2=pt(min(1.,t+.05));dx,dy=x2-x,y2-y;q=math.hypot(dx,dy) or 1;dx/=q;dy/=q;w=wd*L*math.sin(math.pi*min(1,(t*.82+.14)))**.8
        for k,m in ((1,1.),(-1,.62)):
            nx,ny=-dy*k,dx*k
            if k*sg<0: nx,ny=-dy*k,dx*k
            ex,ey=x+(nx*.75+dx*.75)*w*m,y+(ny*.75+dy*.75)*w*m+abs(w)*.22;b=.045*L;p.moveTo(x-dx*b,y-dy*b);p.lineTo(ex,ey);p.lineTo(x+dx*b,y+dy*b);p.close()
    a.fill(p,col,al);sp=skia.Path();sp.moveTo(0,0)
    for i in range(1,13): sp.lineTo(*pt(i/12))
    a.line(sp,.035*L,col,al)
def palm(a,x,y,h,col='#1c0b33',lean=.12,k=1.,seed=0,trunk=True):
    """crown at (x,y), trunk h long going down"""
    rg=np.random.default_rng(seed);R=h*.42*k
    if trunk:
        t=skia.Path();w=h*.035;b=x+lean*h;t.moveTo(x-w*.55,y);t.cubicTo(x-w*.55+lean*h*.1,y+h*.4,b-w-lean*h*.35,y+h*.7,b-w*1.25,y+h);t.lineTo(b+w*1.25,y+h);t.cubicTo(b+w-lean*h*.3,y+h*.7,x+w*.55+lean*h*.12,y+h*.4,x+w*.55,y);t.close();a.fill(t,col)
    a.push(x,y,R)
    for th,L,d in ((2.85,1.02,.62),(2.35,1.05,.5),(1.85,.92,.3),(1.3,.92,.3),(.8,1.05,.5),(.3,1.02,.62),(-.2,.86,.5),(3.35,.86,.5)): frond(a,th+rg.uniform(-.1,.1),L*rg.uniform(.92,1.08),d,col)
    a.fill('O 0 0 .1',col);a.pop()
def sun(a,x,y,r,c0='#ffd84f',c1='#ff8a3c',c2='#ff4f8b',cut=True):
    a.fill(f'O {x} {y} {r*1.25}',c1,.35,blur=r*.25);sh=a.lin(x,y-r,x,y+r,[(0,c0),(.5,c1),(1,c2)])
    if not cut: a.fill(f'O {x} {y} {r}',None,sh=sh);return
    p=skia.Path();p.addCircle(x,y,r);t=skia.Path()
    for i,(q,h) in enumerate(((.12,.035),(.3,.06),(.5,.085),(.72,.11))): t.addRect(skia.Rect.MakeXYWH(x-r*1.1,y+r*q,r*2.2,r*h))
    a.fill(skia.Op(p,t,skia.PathOp.kDifference_PathOp),None,sh=sh)
def skyline(a,x0,x1,y,h,col='#2a1259',win=None,seed=1,al=1.,wmin=.018,wmax=.045,spire=True):
    rg=np.random.default_rng(seed);x=x0;p=skia.Path();W=[]
    while x<x1:
        w=rg.uniform(wmin,wmax);H=h*rg.uniform(.35,1.);p.addRect(skia.Rect.MakeLTRB(x,y-H,x+w*1.02,y));k=rg.random()
        if spire and k<.3: p.addRect(skia.Rect.MakeLTRB(x+w*.3,y-H*1.12,x+w*.7,y-H+.001));p.addRect(skia.Rect.MakeLTRB(x+w*.47,y-H*1.3,x+w*.53,y-H))
        elif k<.45: p.addPath(poly([(x,y-H),(x+w*.5,y-H-w*.8),(x+w,y-H)]))
        W.append((x,w,H));x+=w*rg.uniform(.9,1.25)
    a.fill(p,col,al)
    if win:
        q=skia.Path();s=wmin*.16
        for x,w,H in W:
            yy=y-H+s*1.6
            while yy<y-s*2:
                xx=x+s
                while xx<x+w-s*1.4:
                    if rg.random()<.42: q.addRect(skia.Rect.MakeXYWH(xx,yy,s*.9,s*1.1))
                    xx+=s*1.9
                yy+=s*2.4
        a.fill(q,win,.9*al)
def paw(a,x,y,r,col,rot=0,al=1.):
    a.push(x,y,r,rot);a.fill('M 0 -.12 C .34 -.12 .62 .3 .6 .58 C .58 .86 .3 .9 0 .76 C -.3 .9 -.58 .86 -.6 .58 C -.62 .3 -.34 -.12 0 -.12 Z',col,al)
    for cx,cy,rx,ry,t in ((-.68,-.06,.2,.29,-22),(-.27,-.58,.21,.31,-8),(.27,-.58,.21,.31,8),(.68,-.06,.2,.29,22)): a.push(cx,cy,1,t);a.fill(f'E 0 0 {rx} {ry}',col,al);a.pop()
    a.pop()
def crown(a,x,y,r,rot=0,col=None,flat=False,out='#3a2404'):
    """flat - one colour, as on the powerful set; otherwise shaded gold"""
    a.push(x,y,r,rot);b='M -.92 -.42 L -.52 .1 L -.36 -.62 L -.12 .02 L 0 -.92 L .12 .02 L .36 -.62 L .52 .1 L .92 -.42 L .74 .62 L -.74 .62 Z'
    if flat: a.fill(b,col);a.fill('R -.74 .7 1.48 .16',col)
    else:
        g=a.lin(0,-.9,0,.8,[(0,'#fff0a8'),(.35,'#f6c02c'),(.7,'#c07f12'),(1,'#f2c13a')]);a.line(b,.13,out);a.fill(b,None,sh=g)
        for cx,cy in ((-.92,-.5),(-.36,-.7),(0,-1.),(.36,-.7),(.92,-.5)): a.fill(f'O {cx} {cy} .13',out);a.fill(f'O {cx} {cy} .1','#ffe27a')
        a.fill('M -.78 .58 Q 0 .76 .78 .58 L .76 .86 Q 0 1.04 -.76 .86 Z',out);a.fill('M -.74 .62 Q 0 .79 .74 .62 L .72 .82 Q 0 .99 -.72 .82 Z','#f0b92c')
        for cx in (-.45,0,.45): a.fill(f'M {cx} .68 L {cx+.09} .77 L {cx} .87 L {cx-.09} .77 Z','#8a1a1a' if cx==0 else '#7a4a08')
        a.line('M -.5 .16 L -.38 -.34 M -.08 .1 L 0 -.62 M .46 .16 L .42 -.2',.045,'#fff6c8',.85)
    a.pop()
def glasses(a,s=.13):
    """the pixel sunglasses of the pug"""
    k='#08080a';p=skia.Path();px=lambda x,y,w,h:p.addRect(skia.Rect.MakeXYWH(x*s,y*s,w*s,h*s))
    px(-7.2,-1,14.4,1.05);
    for sx in (-1,1):
        for i,(x0,x1) in enumerate(((.7,6.2),(.7,6.2),(1.2,5.7),(2.2,4.7))): px(*( (x0,i*.9-.1,x1-x0,1.) if sx>0 else (-x1,i*.9-.1,x1-x0,1.) ))
    a.fill(p,k);q=skia.Path()
    for ox in (-5.2,1.7):
        for i,j in ((0,0),(1,1),(2,0),(2,2),(3,1),(1,-0.0+2-1) ,(4,2)): q.addRect(skia.Rect.MakeXYWH((ox+i*.72)*s,(.15+j*.72)*s,.72*s,.72*s))
    a.fill(q,'#f6f6fa')
def pug(a,x,y,r,rot=0,tongue=True,flip=1):
    a.mat(.5,0,0);a.push(x,y,r,rot,flip);O='#1d1114'
    for sx in (-1,1):
        a.push(0,0,1,0,sx);e='M .38 -.86 C .62 -.98 .98 -.8 1.1 -.42 C 1.18 -.12 1.1 .14 .98 .2 C .86 .12 .74 -.12 .7 -.36 Z';a.line(e,.12,O);a.fill(e,None,sh=a.lin(.5,-.9,1.,.2,[(0,'#5a4038'),(.6,'#3a2825'),(1,'#241819')]));a.line('M .62 -.8 C .84 -.72 .98 -.48 1.0 -.2',.05,'#7a5a4a',.8);a.pop()
    h='M 0 -.96 C .46 -.98 .82 -.7 .88 -.26 C .96 .06 .98 .36 .82 .62 C .6 .92 .3 .98 0 .98 C -.3 .98 -.6 .92 -.82 .62 C -.98 .36 -.96 .06 -.88 -.26 C -.82 -.7 -.46 -.98 0 -.96 Z'
    a.line(h,.12,O);a.fill(h,None,sh=a.rad(-.1,-.35,1.35,[(0,'#f7d6a6'),(.5,'#eabc86'),(.85,'#cf935e'),(1,'#b87a4a')]))
    a.line('M -.02 -.8 C -.06 -.66 -.06 -.56 0 -.46 M -.3 -.8 C -.2 -.68 -.16 -.6 -.14 -.5 M .28 -.8 C .2 -.68 .15 -.6 .14 -.5',.05,'#8d5a3a')
    a.line('M -.66 -.52 C -.48 -.74 -.28 -.7 -.2 -.5 M .66 -.52 C .48 -.74 .28 -.7 .2 -.5',.05,'#8d5a3a');a.line('M -.6 -.42 C -.48 -.56 -.34 -.56 -.24 -.42 M .6 -.42 C .48 -.56 .34 -.56 .24 -.42',.035,'#fbe3bd',.8)
    a.line('M -.8 .2 C -.86 .42 -.8 .6 -.66 .76 M .8 .2 C .86 .42 .8 .6 .66 .76',.045,'#a06c44');a.fill('M .52 .1 C .8 .2 .86 .5 .72 .72 C .82 .5 .74 .3 .52 .1 Z','#a8744a',.6)
    m='M 0 -.12 C .2 -.14 .36 -.02 .44 .14 C .62 .22 .74 .42 .66 .6 C .56 .78 .3 .74 .12 .62 L 0 .54 L -.12 .62 C -.3 .74 -.56 .78 -.66 .6 C -.74 .42 -.62 .22 -.44 .14 C -.36 -.02 -.2 -.14 0 -.12 Z'
    if tongue: t='M -.2 .5 C -.24 .8 -.18 1.02 .02 1.02 C .22 1.02 .26 .8 .2 .5 Z';a.line(t,.09,O);a.fill(t,None,sh=a.lin(0,.5,0,1.02,[(0,'#c04a5e'),(.45,'#f27e90'),(1,'#ff9aa6')]));a.line('M .01 .62 L .02 .92',.035,'#c4566a')
    else: a.fill('M -.36 .6 C -.2 .5 .2 .5 .36 .6 C .24 .84 -.24 .84 -.36 .6 Z','#2a1c20');a.fill('M -.24 .66 C -.1 .6 .1 .6 .24 .66 C .14 .78 -.14 .78 -.24 .66 Z','#b06a72')
    a.line(m,.09,O);a.fill(m,None,sh=a.rad(-.1,.1,.8,[(0,'#6a6066'),(.5,'#4c4449'),(1,'#322b30')]));a.line('M 0 .18 L 0 .5 M 0 .5 C .1 .6 .3 .64 .46 .54 M 0 .5 C -.1 .6 -.3 .64 -.46 .54',.05,O)
    a.line('M -.5 .3 C -.42 .26 -.36 .26 -.3 .3 M .5 .3 C .42 .26 .36 .26 .3 .3',.03,'#837880',.7)
    nz='M -.2 -.04 C -.16 -.16 .16 -.16 .2 -.04 C .2 .1 .1 .18 0 .2 C -.1 .18 -.2 .1 -.2 -.04 Z';a.fill(nz,'#151013');a.line('M -.1 -.07 C -.05 -.1 .05 -.1 .1 -.07',.035,'#7a7078');a.fill('E -.09 .05 .045 .03','#000');a.fill('E .09 .05 .045 .03','#000')
    a.push(0,-.32,1,-7);glasses(a);a.pop();a.pop()
def bolt(a,x0,y0,x1,y1,col,core='#fff',w=.004,seed=0,br=.5,jag=.18,glow=1.,dep=0,g2=None):
    """a branching lightning"""
    rg=np.random.default_rng(seed);pts=[(x0,y0),(x1,y1)];amp=math.hypot(x1-x0,y1-y0)*jag
    for _ in range(6):
        q=[pts[0]]
        for p,n in zip(pts,pts[1:]):
            dx,dy=n[0]-p[0],n[1]-p[1];l=math.hypot(dx,dy) or 1;o=rg.normal(0,1)*amp*.5;q+= [((p[0]+n[0])/2-dy/l*o,(p[1]+n[1])/2+dx/l*o),n]
        pts=q;amp*=.52
    P=poly(pts,False);gl=a.m
    if glow>0: a.line(P,w*7,col,.22*glow,blur=w*3.2,mat=False);a.line(P,w*3.2,g2 or col,.75*glow,blur=w*.9)
    a.line(P,w*1.25,g2 or col,1);a.line(P,w*.6,core,1)
    if dep<2:
        for i in range(8,len(pts)-6,1):
            if rg.random()<br*.09:
                p=pts[i];t=math.atan2(y1-y0,x1-x0)+rg.choice([-1,1])*rg.uniform(.35,1.);L=math.hypot(x1-x0,y1-y0)*rg.uniform(.14,.36);bolt(a,p[0],p[1],p[0]+L*math.cos(t),p[1]+L*math.sin(t),col,core,w*.6,int(rg.integers(1e6)),br*.8,jag,glow,dep+1,g2)
def leaf(a,x,y,L,t,col,hi=None,wd=.34):
    a.push(x,y,L,math.degrees(t));p=f'M 0 0 C .25 {-wd} .7 {-wd*.9} 1 0 C .7 {wd*.55} .3 {wd*.6} 0 0 Z';a.fill(p,col)
    if hi: a.line('M .06 -.01 C .35 -.08 .65 -.07 .92 -.01',.05,hi,.8)
    a.pop()
def acan(a,x,y,L,t,sg,col,hi):
    """a curled acanthus leaf with lobes"""
    a.push(x,y,L,math.degrees(t),1,sg);p='M 0 -.05 C .1 -.3 .22 -.42 .4 -.4 C .36 -.34 .37 -.3 .41 -.27 C .52 -.46 .7 -.52 .86 -.42 C .8 -.38 .78 -.33 .8 -.29 C .92 -.34 1.05 -.27 1.06 -.12 C 1.06 .02 .94 .08 .85 .03 C .93 -.02 .94 -.1 .88 -.13 C .74 -.18 .5 .1 .28 .13 C .16 .14 .06 .1 0 .05 Z';a.fill(p,col);a.line('M .04 0 C .25 .02 .5 -.16 .8 -.22 M .24 -.02 C .28 -.14 .32 -.24 .36 -.33 M .52 -.12 C .58 -.24 .66 -.34 .76 -.38',.032,hi,.85);a.pop()
def scroll(a,x,y,r,t0,turns,sg,col,hi,w=.012,leaves=7,seed=0,n=60):
    """a spiral stem with acanthus leaves"""
    rg=np.random.default_rng(seed);P=[]
    for i in range(n+1):
        q=i/n;th=t0+sg*turns*6.283*q**1.1;rr=r*(1-q)**.75+.05*r;P.append((x+rr*math.cos(th)-r*math.cos(t0),y+rr*math.sin(th)-r*math.sin(t0)))
    for j in range(leaves):
        i=int(n*(.02+.66*j/leaves));dx,dy=P[i+1][0]-P[i][0],P[i+1][1]-P[i][1];t=math.atan2(dy,dx);L=r*(1.05-.62*j/leaves)*rg.uniform(.9,1.1);acan(a,*P[i],L,t-sg*.5,-sg,col,hi)
        if j%2==0 and j<leaves-2: acan(a,*P[i],L*.55,t+sg*.45,sg,col,hi)
    for i in range(n): a.line(poly([P[i],P[i+1]],False),w*(1-.6*i/n),col)
    for i in range(0,n,3): a.line(poly([P[i],P[min(n,i+3)]],False),w*.3*(1-.6*i/n),hi,.9)
    a.fill(f'O {P[-1][0]} {P[-1][1]} {w*1.5}',col);a.fill(f'O {P[-1][0]} {P[-1][1]} {w*.6}',hi)
def lotus(a,x,y,r,c0='#ffffff',c1='#c9ccd6',cen=True,out='#8a8f9c',al=1.):
    a.push(x,y,r)
    def petal(t,L,w,s0,s1):
        a.push(0,.35,1,t);p=f'M 0 0 C {w} {-L*.28} {w*.95} {-L*.75} 0 {-L} C {-w*.95} {-L*.75} {-w} {-L*.28} 0 0 Z';a.fill(p,None,al,sh=a.lin(0,-L,0,0,[(0,s0),(.55,s0),(1,s1)]));a.line(p,.018,out,.8*al);a.line(f'M 0 {-L*.12} L 0 {-L*.8} M {-w*.22} {-L*.2} C {-w*.4} {-L*.5} {-w*.3} {-L*.7} {-w*.1} {-L*.85} M {w*.22} {-L*.2} C {w*.4} {-L*.5} {w*.3} {-L*.7} {w*.1} {-L*.85}',.012,out,.5*al);a.pop()
    for t,L,w in ((-82,1.12,.2),(82,1.12,.2),(-62,1.2,.25),(62,1.2,.25),(-42,1.25,.28),(42,1.25,.28),(-22,1.28,.3),(22,1.28,.3),(0,1.3,.32)): petal(t,L,w,c0,c1)
    if cen: a.fill('E 0 .02 .3 .2',None,al,sh=a.rad(0,0,.3,[(0,'#fff0a0'),(.5,'#f2b92c'),(1,'#b9780e')]));[a.fill(f'O {.13*math.cos(i*.9)*(1+(i%2)*.4)} {.02+.09*math.sin(i*.9)*(1+(i%2)*.4)} .018','#7a4a06',al) for i in range(12)]
    for t,L,w in ((-66,.72,.2),(66,.72,.2),(-38,.5,.2),(38,.5,.2),(0,.34,.2)): petal(t,L,w,c0,c1)
    a.pop()
def sakura(a,x,y,r,rot=0,c0='#ffd3e4',c1='#f0508c',al=1.):
    a.push(x,y,r,rot)
    for i in range(5): a.push(0,0,1,i*72);p='M 0 0 C .34 -.2 .5 -.62 .26 -.92 L 0 -.76 L -.26 -.92 C -.5 -.62 -.34 -.2 0 0 Z';a.fill(p,None,al,sh=a.rad(0,0,1.,[(0,c1),(.35,'#f884ae' if c0=='#ffd3e4' else c1),(1,c0)]));a.line(p,.05,c1,.55*al);a.pop()
    for i in range(7): t=i*.9;a.line(f'M 0 0 L {.4*math.cos(t)} {.4*math.sin(t)}',.03,'#fff',.8*al);a.fill(f'O {.42*math.cos(t)} {.42*math.sin(t)} .05','#ffe27a',al)
    a.pop()
def branch(a,x,y,t,L,w,col='#2a1a1c',seed=0,dep=0,ends=None):
    rg=np.random.default_rng(seed);P=[(x,y)];n=9
    for i in range(n): t+=rg.normal(0,.2);x+=L/n*math.cos(t);y+=L/n*math.sin(t);P.append((x,y))
    for i in range(n): a.line(poly([P[i],P[i+1]],False),w*(1-.7*i/n),col)
    if ends is not None: ends.append((P[-1],dep));ends.append((P[n//2],dep))
    if dep<2:
        for i in range(2,n,2): branch(a,*P[i],t+rg.choice([-1,1])*rg.uniform(.5,1.1),L*rg.uniform(.35,.6),w*.55,col,int(rg.integers(1e6)),dep+1,ends)
def limb(a,pts,w0,w1,col,seed=0,twigs=6,ends=None,hi=None):
    """a long branch along the points, with twigs"""
    rg=np.random.default_rng(seed);P=np.array(pts,float);T=np.linspace(0,1,len(P));q=np.linspace(0,1,46);X=np.stack([np.interp(q,T,P[:,0]),np.interp(q,T,P[:,1])],1);k=np.ones(5)/5;X[2:-2]=np.stack([np.convolve(X[:,i],k,'valid') for i in (0,1)],1);X+=rg.normal(0,.0022,X.shape)
    for i in range(45):
        w=w0+(w1-w0)*q[i];a.line(poly([X[i],X[i+1]],False),w,col)
        if hi: a.line(poly([X[i]-[0,w*.22],X[i+1]-[0,w*.22]],False),w*.22,hi,.6)
    L=np.linalg.norm(P[1:]-P[:-1],axis=1).sum()
    for j in range(twigs):
        i=int(4+38*(j+rg.uniform(0,.7))/twigs);d=X[min(45,i+2)]-X[i];t=math.atan2(d[1],d[0])+(1 if j%2 else -1)*rg.uniform(.5,1.);branch(a,*X[i],t,L*rg.uniform(.13,.26),(w0+(w1-w0)*q[i])*.62,col,int(rg.integers(1e6)),1,ends)
    if ends is not None: ends.append((tuple(X[-1]),0));ends+= [(tuple(X[int(i)]),1) for i in rg.integers(6,44,max(2,twigs//2))]
def skull(a,x,y,r,c0='#c8ff3a',c1='#5aa80a',dk='#0c1406',rot=0):
    a.push(x,y,r,rot);h='M 0 -1 C .56 -1.02 .88 -.66 .86 -.2 C .86 .06 .74 .2 .66 .3 C .62 .42 .6 .5 .46 .56 L .42 .86 C .2 .98 -.2 .98 -.42 .86 L -.46 .56 C -.6 .5 -.62 .42 -.66 .3 C -.74 .2 -.86 .06 -.86 -.2 C -.88 -.66 -.56 -1.02 0 -1 Z';a.line(h,.12,dk);a.fill(h,None,sh=a.rad(-.2,-.5,1.5,[(0,'#f4ffc0' if c0=='#c8ff3a' else '#ffffff'),(.35,c0),(.8,c1),(1,dk)]))
    for sx in (-1,1):
        a.push(0,0,1,0,sx);a.fill('M .14 -.02 C .2 -.2 .5 -.28 .66 -.16 C .72 .06 .58 .28 .36 .28 C .2 .28 .1 .14 .14 -.02 Z',dk);a.fill('M .1 -.14 C .24 -.34 .54 -.4 .74 -.22 C .54 -.28 .3 -.2 .16 .02 Z',dk,.9);a.line('M .72 .08 C .66 .3 .56 .36 .46 .4',.05,dk,.7);a.line('M .3 -.62 C .5 -.6 .64 -.5 .7 -.36',.04,c1,.6);a.pop()
    a.fill('M 0 .16 C .1 .24 .18 .4 .12 .46 C .06 .5 .03 .44 0 .4 C -.03 .44 -.06 .5 -.12 .46 C -.18 .4 -.1 .24 0 .16 Z',dk);a.line('M -.44 .6 C -.2 .68 .2 .68 .44 .6',.04,dk)
    for i in range(-3,4): a.line(f'M {i*.115} .56 L {i*.11} .86',.032,dk)
    a.line('M -.4 .74 C -.2 .8 .2 .8 .4 .74',.035,dk,.8);a.pop()
def bio(a,x,y,r,col,rot=0):
    a.push(x,y,r,rot)
    for i in range(3):
        a.push(0,0,1,i*120);p=skia.Path();p.addCircle(0,-.5,.44);q=skia.Path();q.addCircle(0,-.62,.36);z=skia.Op(p,q,skia.PathOp.kDifference_PathOp);g=skia.Path();g.addRect(skia.Rect.MakeXYWH(-.13,-1.1,.26,.3));a.fill(skia.Op(z,g,skia.PathOp.kDifference_PathOp),col);a.pop()
    p=skia.Path();p.addCircle(0,0,.56);q=skia.Path();q.addCircle(0,0,.42);z=skia.Op(p,q,skia.PathOp.kDifference_PathOp)
    for i in range(3):
        g=skia.Path();g.addCircle(0,-.5,.5);m=skia.Matrix();m.setRotate(i*120);g.transform(m);z=skia.Op(z,g,skia.PathOp.kDifference_PathOp)
    a.fill(z,col);a.fill('O 0 0 .13',col);a.pop()
def radi(a,x,y,r,col,rot=0,ring=None):
    a.push(x,y,r,rot)
    if ring: a.line('O 0 0 .98',.1,ring)
    for i in range(3): a.push(0,0,1,i*120);p=skia.Path();p.moveTo(0,0);p.arcTo(skia.Rect.MakeLTRB(-.82,-.82,.82,.82),-120,60,False);p.close();q=skia.Path();q.addCircle(0,0,.24);a.fill(skia.Op(p,q,skia.PathOp.kDifference_PathOp),col);a.pop()
    a.fill('O 0 0 .16',col);a.pop()
def tryzub(a,x,y,r,col='#ffd500',lw=None):
    """the trident of Ukraine"""
    a.push(x,y,r);w=.11
    a.line('M -.62 -.82 L -.62 .42 L -.2 .42 M .62 -.82 L .62 .42 L .2 .42 M -.62 -.82 C -.4 -.56 -.28 -.24 -.28 .06 C -.28 .3 -.12 .4 0 .78 M .62 -.82 C .4 -.56 .28 -.24 .28 .06 C .28 .3 .12 .4 0 .78',w,col,cap=False)
    a.fill('M 0 -.98 C .1 -.86 .13 -.74 .11 -.6 C .06 -.2 .09 -.02 .2 .1 C .3 .22 .24 .38 .12 .44 C .06 .5 .02 .6 0 .72 C -.02 .6 -.06 .5 -.12 .44 C -.24 .38 -.3 .22 -.2 .1 C -.09 -.02 -.06 -.2 -.11 -.6 C -.13 -.74 -.1 -.86 0 -.98 Z',col);a.pop()
def snow(a,x,y,r,col='#fff',al=1.,rot=0):
    a.push(x,y,r,rot)
    for i in range(6): a.push(0,0,1,i*60);a.line('M 0 0 L 0 -1 M 0 -.62 L .24 -.84 M 0 -.62 L -.24 -.84 M 0 -.36 L .2 -.54 M 0 -.36 L -.2 -.54',.075,col,al);a.pop()
    a.pop()
