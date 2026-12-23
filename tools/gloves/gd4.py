from gd3 import *
import gd,gd2,gd3
from gd import finish,save
WH=('#ffffff','#d5d9e0','#6b7079')
def feather(a,x,y,L,t,w,c=WH,o='#16171a'):
    a.push(x,y,L,t);p=f'M 0 {-w*.5} C .35 {-w*1.25} .78 {-w*1.15} 1 {-w*.05} C .86 {w*.75} .4 {w*1.05} 0 {w*.5} Z';a.line(p,.045,o);a.fill(p,None,sh=a.lin(0,0,1,0,[(0,c[2]),(.30,c[1]),(1,c[0])]));a.line('M .08 0 L .92 -.01',.016,o,.55);a.line(f'M .4 0 L .52 {-w*.7} M .58 0 L .70 {-w*.7} M .5 0 L .62 {w*.6} M .72 0 L .82 {w*.45}',.012,o,.35);a.pop()
def bigwing(a,x,y,r,rot,fx=1,c=WH,o='#16171a'):
    """a spread wing: long flight feathers hang down, small ones cover the arm"""
    a.push(x,y,r,rot,fx)
    for n,L0,L1,t0,t1,w,k in ((9,1.42,.72,100,18,.105,0),(8,.92,.50,104,14,.115,1),(7,.56,.34,108,10,.13,2)):
        for i in range(n): q=i/(n-1);px=-.62+1.12*q;py=-.52+.10*math.sin(q*3.1)-.02+.42*q**2.2;feather(a,px,py,L0+(L1-L0)*q**.9,t0+(t1-t0)*q,w/(1-.35*q)*.9,c,o)
    b='M -.80 -.46 C -.66 -.72 -.20 -.70 .06 -.58 C .32 -.46 .50 -.26 .60 .0 C .56 .08 .46 .08 .40 .0 C .26 -.24 .06 -.36 -.20 -.38 C -.44 -.40 -.66 -.32 -.80 -.46 Z';a.line(b,.06,o);a.fill(b,None,sh=a.lin(0,-.7,0,.1,[(0,c[0]),(1,c[1])]))
    for i in range(9): q=i/8;a.line(f'M {-.62+1.1*q} {-.56+.42*q**2.2} q',.0,o) if False else None
    a.line('M -.62 -.52 C -.30 -.60 .10 -.50 .44 -.10',.022,o,.5);a.pop()
def phoenix(a,f,o='#16171a',c=WH):
    """a rising bird: body along the hand, head turned to the side, wing open"""
    for t,L in ((104,.62),(92,.74),(80,.70),(68,.58),(116,.48)): feather(a,f(.52),2.02,L,t if f(1)==1 else 180-t,.10,c,o)
    a.push(f(.86),1.62,.36,-20 if f(1)==1 else 20,1 if f(1)==1 else -1);a.pop()
    s=1 if f(1)==1 else -1
    a.push(f(.92),1.62,.44,-26*s,s);
    for n,L0,L1,t0,t1,w in ((8,1.25,.75,-46,58,.12),(7,.80,.48,-42,60,.13),(5,.48,.32,-38,60,.14)):
        for i in range(n): q=i/(n-1);feather(a,-.50+.10*q,-.30+.42*q,L0+(L1-L0)*q,t0+(t1-t0)*q,w,c,o)
    a.line('M -.62 -.36 C -.44 -.50 -.36 -.10 -.34 .26',.16,o);a.line('M -.62 -.36 C -.44 -.50 -.36 -.10 -.34 .26',.11,c[0]);a.pop()
    b=' '.join(str(v) for v in ('M',f(.40),1.36,'C',f(.34),1.58,f(.36),1.86,f(.52),2.16,'C',f(.70),1.98,f(.76),1.70,f(.62),1.44,'C',f(.58),1.36,f(.60),1.26,f(.68),1.24,'L',f(.82),1.29,'L',f(.70),1.16,'C',f(.60),1.08,f(.44),1.14,f(.40),1.36,'Z'))
    a.line(b,.030,o);a.fill(b,None,sh=a.lin(f(.38),1.2,f(.72),1.9,[(0,c[0]),(.6,c[1]),(1,c[2])]));a.fill(f'O {f(.655)} 1.195 .018',o)
    for k in range(5): y=1.48+k*.115;a.line(f'M {f(.44+.015*k)} {y} Q {f(.54)} {y+.07} {f(.62)} {y-.01}',.012,o,.6)
    for dx,dy in ((-.02,-.10),(.04,-.13),(-.07,-.05)): a.line(f'M {f(.52+dx*.4)} 1.13 Q {f(.48+dx)} {1.06+dy*.5} {f(.40+dx)} {1.05+dy}',.018,c[0])
@D(267)
def _(w):
    L=base(w,'#1a1a1c',31,.44,strap='#19191b',dro=.26);n=noi(w,66,5);L.put(w.padm*ss(.52,.58,n)*.9,lea(w,'#c9ccd2',4),.42);L.put(padring(w,-.0008,.0004),'#c9ccd2',.42)
    def d(a,h):
        f=fx(h);a.mat(.36)
        if h: bigwing(a,.70,1.62,.50,-6,1)
        else: phoenix(a,f)
        for i,(x,y) in enumerate(((.30,2.40),(.52,2.35),(.90,2.42),(1.14,2.36))): a.line(f'M {f(x)} {y} C {f(x+.05)} {y-.08} {f(x+.10)} {y+.06} {f(x+.15)} {y-.03}',.014,'#c9ccd2')
    L.art(d);cords(w,L,'#7f838a',.42);rimc(w,L,'#d4d7dc',.38);L.put(w.labelm*(w.left),'#dfe2e6',.4);return finish(w,L,edge=.75,wear=.18,thr='#85888e')
@D(268)
def _(w):
    C=dict(o='#1a0403',d='#7a100a',b='#cc2a18',l='#f0523a',h='#ff9a78',e='#ffd23a',t='#fff2dc',m='#2a0403');L=base(w,'#1e1d1f',32,.46,strap='#1b1a1c',dro=.28);n=noi(w,60,8);L.put(w.padm*ss(.62,.70,n)*.8,lea(w,'#a8221a',4),.42)
    def d(a,h):
        a.mat(.40,0,.05)
        if h: serp(a,[(.60,1.36),(.34,1.46),(.24,1.74),(.44,2.00),(.78,2.06),(.92,2.26),(.66,2.46),(.20,2.50)],.15,.055,C,spikes=1,n=150);dhead(a,.82,1.44,.31,C,14,-1)
        else: serp(a,[(.70,1.72),(.98,1.86),(.98,2.12),(.62,2.18),(.40,2.36),(.70,2.52),(1.2,2.46)],.16,.06,C,spikes=-1,n=140);dhead(a,.62,1.50,.40,C,-4,-1)
    L.art(d);cords(w,L,'#c22a1a',.4,0,.14);rimc(w,L,'#d3321f',.4,0,.22);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.6,wear=.2)
def wolfmask(a,x,y,r,C='#2f9dff',K='#eaf8ff'):
    """a wolf face drawn by glowing lines, looking straight"""
    a.push(x,y,r);T=['M 0 -.42 L .22 -.62 L .56 -1.06 L .74 -.52 C .92 -.38 .98 -.22 1.02 -.02 L .84 .02 L .90 .24 L .70 .24 L .66 .48 L .48 .44 L .36 .78 L .16 1.02 L 0 1.06','M .30 -.56 L .54 -.84 L .60 -.46','M .10 -.30 C .26 -.34 .44 -.30 .70 -.20','M .18 -.06 C .30 -.22 .50 -.20 .60 -.10 C .48 .04 .30 .06 .18 -.06 Z','M .08 -.10 C .16 .10 .20 .30 .24 .52','M .14 .52 C .10 .62 .04 .66 0 .66','M .30 .46 C .30 .66 .20 .82 0 .86','M .74 .02 C .62 .16 .52 .26 .40 .30','M .82 -.16 C .70 -.06 .66 .0 .60 .10','M .10 .74 L .13 .88 L .17 .72','M 0 -.36 L .10 -.18 L 0 .10']
    for s in (-1,1):
        a.push(0,0,1,0,s)
        for wd,al,bl,c in ((.24,.22,.10,C),(.11,.60,.035,C),(.050,1,0,C),(.020,.95,0,K)):
            for p in T: a.line(p,wd,c,al,blur=bl)
        a.fill('M .24 -.07 C .32 -.17 .46 -.16 .54 -.10 C .46 -.01 .32 .0 .24 -.07 Z',K);a.pop()
    a.fill('M -.16 .44 L .16 .44 L .08 .56 L 0 .62 L -.08 .56 Z',C);a.pop()
def wolfhead(a,x,y,r,fxx=1,C='#2f9dff',K='#eaf8ff',dk='#081a3a'):
    """a wolf in profile with glowing fur"""
    a.push(x,y,r,0,fxx);h='M -1.02 .10 C -.86 -.06 -.70 -.14 -.56 -.24 C -.44 -.44 -.30 -.54 -.14 -.60 L -.10 -1.12 L .16 -.78 L .30 -1.18 L .48 -.70 C .66 -.62 .82 -.46 .90 -.26 L 1.12 -.24 L .98 .02 L 1.14 .16 L .94 .30 L 1.06 .56 L .80 .62 L .82 .94 L .54 .82 L .44 1.16 L .22 .90 L .0 1.10 L -.02 .76 L -.24 .78 L -.18 .52 C -.38 .54 -.62 .50 -.80 .42 L -.52 .32 L -.90 .28 Z'
    a.fill(h,dk,.92)
    F=['M .04 -.44 C .30 -.42 .48 -.24 .54 .02 L .74 -.10 L .66 .16 L .88 .22 L .66 .38 L .76 .60 L .50 .54 L .46 .80 L .24 .60 L .06 .76 L .06 .50 L -.10 .52','M .20 -.62 C .42 -.56 .62 -.40 .72 -.22','M .28 -.02 L .44 .10 L .34 .24 L .50 .36 L .30 .40','M -.92 .16 C -.70 .12 -.50 .14 -.30 .26 C -.22 .30 -.12 .34 -.04 .30','M -.56 -.20 C -.44 -.12 -.34 -.10 -.22 -.12','M -.10 -.92 L -.02 -.62 L .10 -.72','M .28 -.94 L .30 -.66','M -.74 .30 L -.70 .18 L -.64 .30 M -.54 .30 L -.50 .20 L -.45 .32']
    for wd,al,bl,c in ((.26,.22,.10,C),(.12,.60,.035,C),(.055,1,0,C),(.022,.95,0,K)):
        for p in [h]+F: a.line(p,wd,c,al,blur=bl)
    e='M -.34 -.24 C -.24 -.38 -.08 -.36 .02 -.24 C -.08 -.16 -.24 -.14 -.34 -.24 Z';a.fill(e,K);a.line(e,.10,C,.6,blur=.04);a.fill('M -1.02 .10 L -.88 .02 L -.84 .14 L -.96 .18 Z',C);a.pop()
@D(269)
def _(w):
    B='#2f96ff';L=base(w,'#171a24',33,.42,strap='#161821',pad='#1d2434',dome='#1a1e2a',dro=.24);n=noi(w,44,6);L.put(w.padm*ss(.56,.68,n)*.75,lea(w,'#2a6ad0',5),.36,0,.2)
    def d(a,h):
        f=fx(h);a.mat(.3,0,1)
        if h: wolfmask(a,.70,1.72,.44)
        else: wolfhead(a,.72,1.72,.44,-1)
        for k,p in enumerate((((1.09,.92),(1.13,.70),(1.10,.54)),((.80,.86),(.86,.66),(.82,.44)),((.54,.90),(.50,.70),(.46,.52)),((.30,1.04),(.24,.86),(.20,.72)))): q=' '.join(f'{"M" if i==0 else "L"} {f(x)} {y}' for i,(x,y) in enumerate(p));a.line(q,.05,B,.3,blur=.02);a.line(q,.012,B)
    L.art(d);cords(w,L,'#3a7ce0',.35,0,.45);rimc(w,L,'#5a9cff',.35,0,.6);L.put(w.labelm*(w.left),'#6ab0ff',.4,0,.3);return finish(w,L,edge=.65,ec='#a8c8ff',wear=.12,thr='#3a4c70')
def palmt(a,x,y,h,lean=0,col='#140a16',seed=0):
    """a palm: thin trunk from the ground (y) up, crown of drooping leaves"""
    rg=np.random.default_rng(seed);tx,ty=x+lean*h,y-h;P=[(x+lean*h*q**1.8,y-h*q) for q in np.linspace(0,1,14)]
    for i in range(13): a.line(poly([P[i],P[i+1]],False),h*(.050-.022*i/13),col)
    for k,t in enumerate((-172,-150,-124,-98,-72,-48,-24,-4,172)):
        t=t+rg.uniform(-6,6);L=h*rg.uniform(.50,.62);x0,y0=tx,ty;dx,dy=math.cos(math.radians(t)),math.sin(math.radians(t));Q=[]
        for i in range(11): q=i/10;Q.append((x0+dx*L*q,y0+dy*L*q*(1-.35*q)+L*.62*q*q))
        for i in range(10):
            w=h*.022*(1-i/12);a.line(poly([Q[i],Q[i+1]],False),w,col);ex,ey=Q[i+1][0]-Q[i][0],Q[i+1][1]-Q[i][1];l=math.hypot(ex,ey);ex/=l;ey/=l;m=h*.17*math.sin(math.pi*(i+1.2)/11.6)
            for s in (-1,1): bx,by=Q[i+1][0]+(-ey*s*.62+ex*.62)*m,Q[i+1][1]+(ex*s*.62+ey*.62)*m+m*.40;a.fill(poly([(Q[i][0],Q[i][1]),(bx,by),Q[i+1]]),col);a.line(poly([Q[i+1],(bx,by)],False),h*.010,col)
    a.fill(f'O {tx} {ty} {h*.035}',col)
@D(270)
def _(w):
    t=np.clip((w.v-.15)/2.3,0,1);c=ramp(t,[(0,'#4aa8c0'),(.10,'#5a86b8'),(.22,'#d45aa8'),(.40,'#ff5aa6'),(.52,'#ff6a72'),(.62,'#ff8a3c'),(.72,'#ffb02e'),(.80,'#ffd83c'),(.90,'#ffe26a'),(1,'#ffe26a')]);c=c*(.90+.16*rel()['gr'])[:,None];L=Lay(w,c,.40);n=noi(w,58,4);L.put(w.padm*ss(.55,.60,n),lea(w,'#3a3f66',4),.42);L.put(w.padm*((w.padi==2)|(w.fk==0)&(w.padi==1))*ss(.62,.56,n),lea(w,'#46b4cc',4),.40);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.7,'#2a1c34',.6);L.put(w.pal&(w.f_y<0),lea(w,'#1d171f',3),.58);L.put(w.palmm,lea(w,'#17131a',3),.52);L.put(w.strapm,lea(w,'#43b9c4',5),.42);L.put((w.cuffm*(w.v>2.53)),lea(w,'#2f97a6',5),.42)
    def d(a,h):
        f=fx(h);a.mat(.5);K='#150b18'
        a.fill('O %s 1.86 .30'%f(.80),'#fff2a0',.55,blur=.06)
        if h: a.fill('M -.1 2.06 C .2 1.90 .5 2.02 .7 2.04 C .9 2.06 1.1 1.96 1.5 2.06 L 1.5 2.21 L -.1 2.21 Z',K)
        else: a.fill('M -.1 2.12 C .3 2.06 .8 2.14 1.5 2.08 L 1.5 2.21 L -.1 2.21 Z','#2f97a6')
        palmt(a,f(.62),2.20,.78,.12 if h else -.10,K,2);palmt(a,f(.92),2.20,.42,.10 if h else -.1,K,4);palmt(a,f(.26),2.20,.46,-.08 if h else .08,K,6);palmt(a,f(1.12),2.20,.55,.05,K,8)
        for y,x0,x1 in ((2.28,.2,.6),(2.34,.5,1.1),(2.40,.15,.7),(2.46,.6,1.25)): a.line(f'M {x0} {y} L {x1} {y+.005}',.010,'#0f5a68',.8)
        for x in (.62,.26,.92): a.line(f'M {f(x)} 2.21 L {f(x)} 2.50',.022,K,.85)
    L.art(d,~w.fg);cords(w,L,'#2a2030',.5);rimc(w,L,'#7ae0e8',.4,0,.1);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.45,ec='#fff0f6',wear=.10,thr='#ffe6f0',ta=.35)
@D(271)
def _(w):
    n=noi(w,42,3);n2=noi(w,130,6);b=lea(w,'#1f55c4',4)*(.86+.3*n)[:,None];y=lea(w,'#f3c21c',6)*(.88+.24*n)[:,None];n3=noi(w,34,9);e=noi(w,100,12);lim=np.where(w.left,1.80,1.62);t=ss(-.04,.04,w.v-lim+.55*(n3-.5)+.35*(e-.5));L=Lay(w,b,.44);L.put(t*w.back*(~w.fg),y,.42);L.put(w.padm*ss(.58,.62,n2+.18*(n-.5)),y,.42);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.6,'#10254f',.65);L.put(w.pal&(w.f_y<0),lea(w,'#1b2742',3),.58);L.put(w.palmm,lea(w,'#141d33',3),.52);L.put(w.strapm,lea(w,'#1d50b8',5),.42);L.put(w.strapm*ss(.0,.05,.30*(e-.5)+.5*(n3-.5)-(w.v-2.26)*.9),y,.42)
    def d(a,h):
        a.mat(.40);rg=np.random.default_rng(3+h)
        for i in range(46): x,yy=rg.uniform(.1,1.3),rg.uniform(1.35,1.75) if h else rg.uniform(1.2,1.62);a.fill(f'O {x} {yy} {rg.uniform(.006,.022)}','#f3c21c')
        for i in range(30): a.fill(f'O {rg.uniform(.1,1.3)} {rg.uniform(1.75,2.15)} {rg.uniform(.006,.018)}','#1f55c4')
        if h:
            a.push(.70,1.70,.40);p='M -.62 -.88 L -.50 -.70 L -.50 .34 L -.20 .34 M .62 -.88 L .50 -.70 L .50 .34 L .20 .34 M -.62 -.88 C -.30 -.62 -.26 -.26 -.30 .04 C -.32 .24 -.16 .36 0 .74 M .62 -.88 C .30 -.62 .26 -.26 .30 .04 C .32 .24 .16 .36 0 .74 M -.30 .06 C -.10 .10 -.02 .30 0 .52 M .30 .06 C .10 .10 .02 .30 0 .52'
            a.line(p,.36,'#143a8c');k='M 0 -1.06 C .10 -.90 .12 -.70 .09 -.50 C .06 -.24 .10 -.04 .04 .10 L 0 .20 L -.04 .10 C -.10 -.04 -.06 -.24 -.09 -.50 C -.12 -.70 -.10 -.90 0 -1.06 Z';a.line(k,.24,'#143a8c');a.line(p,.13,'#ffd528',cap=False);a.fill(k,'#ffd528');a.line(p,.04,'#fff0a0',.6,cap=False);a.pop()
    L.art(d,~w.fg);cords(w,L,'#17336e',.5);rimc(w,L,'#2f6ce0',.42);L.put(w.labelm*(~w.left),'#f3c21c',.4);return finish(w,L,edge=.55,wear=.20,thr='#c8d6f4',ta=.4)
@D(272)
def _(w):
    n=noi(w,40,3);e=noi(w,88,7);f=noi(w,170,9);W=lea(w,'#dedbd8',4);R=lea(w,'#a01210',6)*(.75+.6*n)[:,None];L=Lay(w,W,.46);x=.62*(n-.5)+.42*(e-.5)+.16*(f-.5);v=np.clip((w.v-1.35)/.9,-.6,1);t=ss(.0,.035,x-.10+.16*v*(~w.fg)+.06*w.fg);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.8,'#241a1a',.65);L.put(t*w.back,R,.24);L.put(ss(.09,.13,x-.10+.16*v)*w.back*(~w.fg)*.75,lea(w,'#5e0808',6),.20)
    L.put(w.pal&(w.f_y<0),lea(w,'#201a1b',3),.58);L.put(w.palmm,lea(w,'#1a1617',3),.52);L.put(w.strapm,lea(w,'#1e1c1d',5),.44);L.put(w.strapm*ss(.05,.09,x-.03),lea(w,'#7a0f0d',5),.3)
    def d(a,h):
        a.mat(.22);rg=np.random.default_rng(6+h)
        for i in range(12):
            x,y,r=rg.uniform(.15,1.25),rg.uniform(.95,2.0),rg.uniform(.025,.070);P=[(x+r*(1+rg.uniform(-.25,.25))*math.cos(t),y+r*(1+rg.uniform(-.25,.25))*math.sin(t)) for t in np.linspace(0,6.283,10)[:-1]];a.fill(poly(spl(P+[P[0]],60)),'#a01210')
            for j in range(4): t=rg.uniform(0,6.28);q=r*rg.uniform(1.2,2.1);a.line(f'M {x+r*.7*math.cos(t)} {y+r*.7*math.sin(t)} L {x+q*math.cos(t)} {y+q*math.sin(t)}',r*rg.uniform(.10,.28),'#a01210');a.fill(f'O {x+q*1.12*math.cos(t)} {y+q*1.12*math.sin(t)} {r*rg.uniform(.10,.24)}','#a01210')
        for i in range(110): a.fill(f'O {rg.uniform(.05,1.35)} {rg.uniform(.2,2.15)} {rg.uniform(.004,.018)}','#a81612')
    L.art(d);cords(w,L,'#5a1412',.4);rimc(w,L,'#d0261c',.4,0,.22);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.45,wear=.10,thr='#8a8482',ta=.4)
@D(273)
def _(w):
    C='#33d8f6';L=base(w,'#14181d',35,.40,strap='#141a20',pad='#182029',dome='#161c23',dro=.22)
    def d(a,h):
        f=fx(h);a.mat(.28,0,1);rg=np.random.default_rng(2);T=[]
        X=[-.05,.20,.42,.66,.90,1.14,1.42];Y=[1.04,1.36,1.62,1.90,2.18,2.36,2.54]
        G=[[(x+.045*math.sin(j*1.7+i*2.1)*(1 if h else .8),y+.05*math.sin(i*1.9+j)-.10*math.cos((x-.7)*2.0)+.10) for i,x in enumerate(X)] for j,y in enumerate(Y)]
        for j in range(len(Y)): T.append(poly([(f(p),q) for p,q in G[j]],False))
        for i in range(len(X)): T.append(poly([(f(G[j][i][0]),G[j][i][1]) for j in range(len(Y))],False))
        for x,y,dx in ((1.10,.70,.03),(.83,.58,.01),(.50,.70,-.03),(.26,.88,-.05)):
            T.append(poly([(f(x-dx),y+.42),(f(x),y),(f(x+dx),y-.36)],False))
            for k in (.22,.02,-.20): T.append(poly([(f(x-.16+dx*(.2-k)),y+k+.02),(f(x+.16+dx*(.2-k)),y+k-.02)],False))
        for wd,al,bl in ((.075,.22,.035),(.034,.6,.010),(.016,1,0)):
            for p in T: a.line(p,wd,C,al,blur=bl)
        for p in T: a.line(p,.006,'#eafcff',.9)
    L.art(d);cords(w,L,'#2ab8dc',.35,0,.6);rimc(w,L,'#6ae8ff',.35,0,.9);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.65,ec='#a8f0ff',wear=.08,thr='#2a5a6a')
@D(274)
def _(w):
    R='#d8261a';L=base(w,'#1f1f22',36,.44,strap='#1b1b1e',dro=.24);t=tornm(w,54,8,-48,sh=.34)
    for i,k,h in ((0,2,1),(0,1,1),(1,2,1),(3,2,0),(2,1,0),(0,0,0),(4,0,1)): L.put(w.padm*((w.fk==i)&(w.padi==k)&((w.left==bool(h))|(w.L==9))),lea(w,R,5),.40)
    L.put(t*w.padm*.8,lea(w,R,5),.42)
    def d(a,h):
        a.mat(.42,0,.08)
        P=((.60,1.16,.20,1.62,.040),(.80,1.20,.20,1.92,.060),(.96,1.28,.32,2.06,.058),(1.04,1.46,.52,2.12,.045)) if h else ((1.18,1.42,.50,1.92,.045),(1.20,1.62,.34,2.18,.060),(1.14,1.84,.30,2.42,.058),(1.10,2.06,.52,2.48,.040))
        for i,(x0,y0,x1,y1,k) in enumerate(P):
            a.fill(slashp(x0,y0,x1,y1,k,i+h*9,.03,12),R);rg=np.random.default_rng(i)
            for j in range(5): q=rg.uniform(.1,.9);x,y=x0+(x1-x0)*q,y0+(y1-y0)*q;o=k*rg.uniform(1.2,1.8)*rg.choice([-1,1]);a.fill(slashp(x+o*.7+.05,y+o*.7-.05,x+o*.7-.06,y+o*.7+.06,k*.16,j),R)
    L.art(d,1-w.strapm*w.left);cords(w,L,'#c4241a',.4,0,.12);rimc(w,L,R,.4,0,.24);L.put(w.labelm*(w.left),R,.4);return finish(w,L,edge=.75,wear=.25)
@D(275)
def _(w):
    q=w.q;p=q+np.stack([fbm(q,28,k+4,3)-.5 for k in range(3)],1)*.034;n=fbm(p,22,15,5,.55);m=fbm(p,14,19,4);t=np.clip((n-.30)*2.2,0,1);A=ramp(t,[(0,'#0a0626'),(.4,'#22107a'),(.65,'#4a22c8'),(.85,'#8a3af0'),(1,'#d08aff')]);B=ramp(t,[(0,'#0a0a34'),(.4,'#1430a0'),(.65,'#2a64f0'),(.85,'#5ac8ff'),(1,'#eaffff')]);c=mix(A,B,ss(.48,.60,m+.10*(w.v-1.6)));L=Lay(w,c,.36,0,.22+.30*t);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.8,'#120a26',.6,0,0);L.put(w.pal&(w.f_y<0),lea(w,'#17122a',3),.55,0,0);L.put(w.strapm*.55,'#4a1ea8',.36,0,.25);rp=ss(.52,.62,noi(w,38,5));L.put(w.padm*rp*.7,'#a02ae0',None,None,.3)
    def planet(a,x,y,r,c0,c1,c2,ring=None):
        a.fill(f'O {x} {y} {r*1.9}',None,.8,sh=a.rad(x,y,r*1.9,[(0,c1,.9),(.5,c1,.35),(1,c1,0)]));a.fill(f'O {x} {y} {r}',None,sh=a.rad(x-r*.35,y-r*.4,r*1.6,[(0,'#ffffff'),(.25,c0),(.65,c1),(1,c2)]))
        if ring: a.push(x,y,r,-24);a.line('E 0 0 1.75 .42',.13,ring,.85);a.fill('M -1 0 A 1 1 0 0 1 1 0 Z' if False else 'M -.98 -.05 C -.9 -.8 .9 -.8 .98 -.05 C .5 .16 -.5 .16 -.98 -.05 Z',None,sh=a.rad(-.35,-.4,1.6,[(0,'#ffffff'),(.25,c0),(.65,c1),(1,c2)]));a.pop()
    def d(a,h):
        f=fx(h);a.mat(.3,0,.75);rg=np.random.default_rng(8+h)
        a.push(f(.86),2.0,.36,-20 if h else 20)
        for k,al in ((1.,.25),(.7,.35),(.4,.6)): a.fill(f'E 0 0 {1.3*k} {.34*k}',None,al,sh=a.rad(0,0,1.3*k,[(0,'#ffffff',1),(.3,'#8ae8ff',.8),(1,'#4a6aff',0)]))
        a.pop()
        if h: planet(a,.52,1.42,.095,'#f0a8ff','#a83cf0','#3a0f7a','#e8b8ff');planet(a,.84,1.30,.055,'#ffb0e8','#e03ac0','#5a0f5a')
        else: planet(a,f(.96),1.66,.150,'#ff9af0','#d03ae8','#4a0f7a');planet(a,f(.66),1.36,.10,'#ff8ad8','#c02ab0','#4a0a5a');planet(a,f(.48),1.98,.05,'#a8e0ff','#3a8af0','#0f2a7a')
        a.mat(.3,0,1)
        for i in range(200): x,y,r=rg.uniform(-.1,1.5),rg.uniform(.05,2.6),rg.choice([.005,.007,.011,.016],p=[.45,.3,.18,.07]);a.fill(f'O {x} {y} {r}','#ffffff',rg.uniform(.6,1))
        for i in range(5): x,y,R=rg.uniform(.2,1.2),rg.uniform(1.1,2.5),rg.uniform(.05,.10);a.line(f'M {x-R} {y} L {x+R} {y} M {x} {y-R} L {x} {y+R}',.007,'#fff')
    L.art(d);cords(w,L,'#7a4af0',.35,0,.5);rimc(w,L,'#a060ff',.35,0,.85);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.55,ec='#d0b8ff',wear=0,thr='#8a6af0',ta=.3,grime=.05)
@D(276)
def _(w):
    GC=['#8a5c10','#c88c22','#e8b440','#5a3a08','#a87218','#f8d47a'];c,d,v=facets(w,30,4,GC,'#fff4cc',.018,.6,.16,5,.34);c2,_,_=facets(w,70,9,GC,'#fff4cc',.03,.5,.16,0,.2);f=w.fg|w.th;c[f]=c2[f];L=Lay(w,np.clip(c,0,1),.24,.85);n=noi(w,46,4);L.put(w.padm*ss(.54,.60,n),lea(w,'#3a2c18',4),.40,.35);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.85,'#241a0e',.6,.1);L.put(w.pal&(w.f_y<0),lea(w,'#241c12',3),.55,0);L.put(w.palmm,lea(w,'#1c160f',3),.50,0)
    def d(a,h):
        fxx=fx(h);a.mat(.22,.88)
        def fan(x,y,r,s,n=9):
            rg=np.random.default_rng(s);P=[(x+r*rg.uniform(.75,1.12)*math.cos(i/n*6.283+.35),y+r*1.15*rg.uniform(.75,1.12)*math.sin(i/n*6.283+.35)) for i in range(n)];K=['#ffe094','#8a5c10','#d8a02e','#5a3a08','#f0c050','#9c6a16','#c88c22','#6e480c','#f8d06a']
            for i in range(n): q=[(fxx(x),y),(fxx(P[i][0]),P[i][1]),(fxx(P[(i+1)%n][0]),P[(i+1)%n][1])];a.fill(poly(q),K[(i*4+s)%9]);a.line(poly(q),.006,'#fff6d6',.75)
        fan(.28,1.30,.30,3);fan(1.06,1.34,.30,5);fan(.34,2.02,.32,6);fan(1.04,1.98,.32,8);fan(.68,1.66,.42,2,11)
    L.art(d,~w.fg);cords(w,L,'#8a6420',.3,.8);rimc(w,L,'#f0c860',.24,.88,.08);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.75,ec='#fff4d0',wear=.05,thr='#c8a050',ta=.35,ink=.5)
def firel(a,f,pts,w0,col,hi,seed=0):
    """a curled tongue of flame along a line, thick at the start"""
    P=spl(pts,60);n=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.stack([-T[:,1],T[:,0]],1);q=np.linspace(0,1,n);W=w0*(1-q)**.72;A=P-N*W[:,None];B=P+N*W[:,None];z=np.vstack([A,B[::-1]]);z[:,0]=[f(x) for x in z[:,0]];a.fill(poly(z),col)
    if hi: A=P-N*W[:,None]*.45;B=P+N*W[:,None]*.35;z=np.vstack([A,B[::-1]])[:];z[:,0]=[f(x) for x in z[:,0]];a.fill(poly(z),hi,.75)
@D(277)
def _(w):
    G='#8ee21a';H='#d6ff6a';L=base(w,'#1a1c1a',37,.44,strap='#19191a',dro=.24);t=tornm(w,56,6,80,sh=.50,st=(1,1,.5));L.put(t*w.padm*.95,lea(w,G,5),.40,0,.16);L.put(padring(w,-.0009,.0004),G,.4,0,.2)
    def d(a,h):
        f=fx(h);a.mat(.38,0,.25);a.fill('M .0 2.08 C .3 2.0 .6 2.10 .8 2.04 C 1.0 2.0 1.2 2.08 1.4 2.04 L 1.4 2.21 L .0 2.21 Z',G)
        T=[([(.50,2.16),(.52,1.88),(.66,1.66),(.62,1.42),(.74,1.20),(.70,1.02)],.115),([(.56,1.92),(.42,1.72),(.44,1.50),(.32,1.32),(.36,1.16)],.080),([(.72,1.72),(.90,1.58),(.88,1.40),(1.02,1.24),(.98,1.08)],.070),([(.30,2.14),(.20,1.96),(.28,1.80),(.20,1.66)],.070),([(.88,2.16),(.98,1.98),(.90,1.84),(1.04,1.74),(1.10,1.84),(1.04,1.92)],.080),([(1.16,2.16),(1.24,1.98),(1.18,1.82),(1.28,1.68)],.060),([(.64,2.12),(.78,2.02),(.80,1.90),(.72,1.86)],.055),([(1.30,1.80),(1.38,1.62),(1.34,1.48),(1.46,1.32)],.055)]
        for p,k in T: firel(a,f,p,k,G,None)
        for p,k in T[:5]: firel(a,f,p,k*.8,G,H)
    L.art(d);cords(w,L,'#7ac81a',.4,0,.3);rimc(w,L,'#5a8a20',.42,0,.10);L.put(w.labelm*(w.left),G,.4,0,.2);return finish(w,L,edge=.6,ec='#e0ffc0',wear=.15,thr='#4a6a24')
@D(278)
def _(w):
    n=noi(w,18,3);L=base(w,'#1a1a1c',38,.26,strap='#19191b',pad='#1d1d20',dome='#1e1e21',dro=.18);L.c[:]=L.c*(.75+.55*n)[:,None];r=rid(w.q+np.stack([fbm(w.q,45,k,3)-.5 for k in range(3)],1)*.014,24,7,3,.45);th=np.clip((r-.955)/.045,0,1);L.put(th*.55*w.back,'#c9ccd2',.25)
    def d(a,h):
        f=fx(h);a.mat(.24)
        def vein(P,k,s):
            for (x0,y0),(x1,y1) in zip(P,P[1:]): bolt(a,f(x0),y0,f(x1),y1,'#e6e8ec','#ffffff',k,s,.35,.13,0,1);s+=1
        vein([(.36,1.04),(.46,1.42),(.66,1.76),(.94,2.02),(.90,2.56)],.0125,3 if h else 13);vein([(1.02,1.10),(.90,1.44),(.66,1.76),(.40,2.04),(.52,2.56)],.0125,23 if h else 33);vein([(.46,1.42),(.18,1.56)],.009,43);vein([(.94,2.02),(1.20,1.86)],.010,53)
        for i,(x,y) in enumerate(((1.09,.66),(.83,.56),(.50,.68),(.25,.84))): bolt(a,f(x),y+.30,f(x+.03),y-.26,'#d9dce2','#ffffff',.007,60+i+h*5,.35,.2,0,1)
    L.art(d);cords(w,L,'#6d7076',.35);rimc(w,L,'#9a9da3',.3);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.85,wear=.05,thr='#5a5d63')
# ---- gloves of the sets
@D(136)
def _(w):
    t=np.clip((w.v-1.0)/1.25,0,1);n=noi(w,40,5);c=ramp(t+.05*(n-.5),[(0,'#7a2ac8'),(.22,'#c83ad0'),(.45,'#ff4aa8'),(.68,'#ff7a6a'),(.88,'#ffb04a'),(1,'#ffc85a')]);L=Lay(w,lea(w,'#1c1626',3),.46);b=w.back&~w.fg;L.put(b,c*(.88+.2*rel()['gr'])[:,None],.40,0,.06);m=tornm(w,58,7,30,sh=.52);L.put(w.padm*m,mix(hx('#e83ab8')[None],hx('#ff7ac8')[None],ss(.4,.6,n)),.38,0,.08);L.put(w.domem*.55,'#8a2ab8');L.put(w.strapm,lea(w,'#1d1a22',5),.44);L.put((w.cuffm*(w.v>2.53)),lea(w,'#1d1a22',5),.44);L.put(w.pal&(w.f_y<0),lea(w,'#1c1722',3),.58)
    def d(a,h):
        f=fx(h);a.mat(.5);K='#180a20';a.mat(.4,0,.2);a.fill(f'O {f(.44)} 1.98 .20',None,sh=a.lin(0,1.8,0,2.16,[(0,'#ffe86a'),(.6,'#ff9a4a'),(1,'#ff5a8a')]));a.mat(.5)
        rg=np.random.default_rng(3);x=-.05
        while x<1.45: ww=rg.uniform(.05,.11);hh=rg.uniform(.05,.17);a.fill(f'M {f(x)} {2.21} L {f(x)} {2.18-hh} L {f(x+ww)} {2.18-hh} L {f(x+ww)} 2.21 Z',K);x+=ww
        palmt(a,f(.74),2.20,.82,.06 if h else -.06,K,2);palmt(a,f(.24),2.20,.42,-.05 if h else .05,K,5);palmt(a,f(1.10),2.20,.52,.08 if h else -.08,K,7)
    L.art(d,~w.fg);cords(w,L,'#c83ac0',.4,0,.25);rimc(w,L,'#e05ad8',.4,0,.45);L.put(w.labelm*(w.left),'#e05ad8',.4,0,.2);return finish(w,L,edge=.5,ec='#ffd0f4',wear=.10,thr='#8a4a9a',ta=.4)
def violet(w,seed=0,f=44):
    c=camog(w,['#6a2ad0','#1d1430','#b04af0','#3a1c80'],f,seed,(.42,.24,.22),st=(1,1,.6),deg=35);return c*(.86+.24*rel()['gr'])[:,None]
@D(137)
def _(w):
    L=base(w,'#1b1820',41,.44,strap='#1c1a20',dro=.28);f=w.fg|w.th;L.put(w.padm,violet(w,3,52),.38,0,.12);L.put(np.clip(w.guardm+w.domem,0,1),violet(w,5,46),.36,0,.10);L.put((w.back&~w.fg&(w.strapm<.5)&(w.v<2.2))*(1-w.panelm)*.85*ss(.45,.55,noi(w,40,7)),violet(w,7,46),.40,0,.08)
    def d(a,h):
        f_=fx(h);pug(a,f_(.70),1.76,.43,-5 if h else 5,False,1)
        def cr(k,c,al,bl): a.push(f_(.72),1.235,.24,-6 if h else 6);a.line('M -.92 .52 L -1.02 -.42 L -.48 .10 L 0 -.72 L .48 .10 L 1.02 -.42 L .92 .52 Z',k,c,al,blur=bl);a.pop()
        a.mat(.3,0,1);cr(.42,'#ff9a1e',.35,.12);cr(.17,'#ffb02a',1,0);cr(.06,'#fff2b8',1,0)
    L.art(d);cords(w,L,'#a03af0',.38,0,.45);rimc(w,L,'#b85aff',.38,0,.7);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.5,ec='#e0c0ff',wear=.10,thr='#6a4a8a')
@D(138)
def _(w):
    C='#7ad8ff';L=base(w,'#17171d',42,.46,strap='#17171c',pad='#1c1c23',dome='#1b1b22',dro=.28);s,k=stars(w,5,700,.10);L.put(s*.5*w.back,'#8a9ac0',.3)
    def d(a,h):
        f=fx(h);a.mat(.28,0,1)
        T=[[(.36,1.52),(.50,1.42),(.72,1.50),(.96,1.42),(1.08,1.52)],[(.50,1.42),(.42,1.72),(.36,2.0),(.46,2.10)],[(.96,1.42),(.92,1.70),(1.0,1.98),(.92,2.10)],[(.42,1.72),(.62,1.84),(.80,1.84),(.92,1.70)],[(.20,2.27),(1.20,2.27)],[(.20,2.40),(1.20,2.40)],[(.36,1.52),(.24,1.70)],[(1.08,1.52),(1.18,1.70)]]
        for x,y in ((1.09,.70),(.83,.60),(.50,.72),(.25,.88)): T+=[[(x-.10,y+.20),(x+.11,y+.18)],[(x-.10,y-.16),(x+.13,y-.18)]]
        for wd,al,bl in ((.09,.22,.04),(.042,.6,.012),(.022,1,0)):
            for t in T: a.line(poly([(f(x),y) for x,y in t],False),wd,C,al,blur=bl)
        for t in T: a.line(poly([(f(x),y) for x,y in t],False),.009,'#ffffff')
    L.art(d);cords(w,L,'#2a2a34',.45);rimc(w,L,'#5ac0ff',.38,0,.65);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.7,ec='#b8d8ff',wear=.20,thr='#55586a')
@D(149)
def _(w):
    L=base(w,'#1a171f',43,.44,strap='#1b1920',dro=.28);L.put(w.padm,violet(w,13,50),.38,0,.12);L.put(np.clip(w.guardm+w.domem,0,1)*w.left,violet(w,15,46),.36,0,.10);t=ss(.50,.56,noi(w,46,17));L.put((w.back&~w.fg&(w.strapm<.5)&(w.v<2.2))*t*(1-w.panelm*(~w.left)),violet(w,17,46),.40,0,.08);L.put((w.cuffm*(w.v>2.53)),lea(w,'#1c1920',3),.44)
    def d(a,h):
        f=fx(h)
        if h: pug(a,.70,1.74,.45,-5,True,1)
        else: a.mat(.34,0,.45);paw(a,f(.71),1.78,.27,'#a83cf4',5);a.mat(.34,0,.3);paw(a,f(.71),1.78,.27,'#d28aff',5,.25)
        a.mat(.36,0,.25)
        for x,y,r,t in ((1.09,.92,.062,10),(.82,.84,.066,0),(.52,.92,.062,-8),(.27,1.05,.052,-14),(1.13,.56,.05,12),(.85,.45,.052,0)): paw(a,f(x),y,r,'#e0a0ff',t if h else -t)
    L.art(d);cords(w,L,'#7a35c0',.40,0,.25);rimc(w,L,'#b050f4',.38,0,.55);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.55,ec='#e0c0ff',wear=.10,thr='#6a4a8a')
@D(160)
def _(w):
    R='#cc2c1c';L=base(w,'#201e1f',44,.48,strap='#1f1c1d',dro=.24,dome='#3a2c28');t=tornm(w,50,5,-38,sh=.46);t2=tornm(w,62,9,-38,sh=.40);b=w.back&(w.strapm<.5);r=lea(w,R,5);L.put(w.padm*t2,r,.42);L.put((b&~w.fg&~w.th)*t*(1-w.panelm*w.left)*(1-w.domem)*np.where(w.left,1,.45),r,.44);L.put(w.strapm*tornm(w,60,3,-20,sh=.25)*.9,r,.44);L.put(w.domem,lea(w,'#4a3630',6),.24)
    def d(a,h):
        if h: a.mat(.46);q='M .43 1.50 C .60 1.45 .82 1.45 .98 1.50 L .96 2.0 C .80 2.04 .60 2.04 .45 2.0 Z';a.line(q,.05,'#c42a1a');a.fill(q,'#2a2526');paw(a,.705,1.77,.205,'#d8301e',-3)
        else:
            a.mat(.44)
            for x,y in ((.36,1.62),(1.04,1.62),(.36,2.0),(1.04,2.0)): a.fill(f'O {x} {y} .022','#7a5a50')
            a.line('M .36 1.74 L .92 1.74 M .40 1.86 L 1.0 1.86',.016,'#5a2a22')
    L.art(d);cords(w,L,'#8a2418',.42,0,.06);rimc(w,L,'#d8301e',.4,0,.24);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.85,ec='#ffe0d0',wear=.60,wc='#8a7a74',thr='#7a4a40',grime=.25)
@D(175)
def _(w):
    c=camog(w,['#4f5a30','#b3965e','#1f2818','#6f6238'],38,9,(.34,.32,.20));L=Lay(w,cloth(w,c,3),.60);b=lea(w,'#1b1c18',4);L.put(w.strapm*w.left,b,.46);L.put((w.cuffm*(w.v>2.53))*w.left,b,.46);L.put(w.pal&(w.f_y<0),lea(w,'#23251c',3),.6);L.put(w.palmm,lea(w,'#1b1d17',4),.55)
    def d(a,h):
        if h: a.mat(.46);q='M .43 1.50 C .60 1.45 .82 1.45 .98 1.50 L .96 2.0 C .80 2.04 .60 2.04 .45 2.0 Z';a.line(q,.045,'#4a5232');a.fill(q,'#1f211b');paw(a,.705,1.77,.205,'#c9b27a',-3)
    L.art(d);cords(w,L,'#4a4a2c',.55);rimc(w,L,np.where(w.left[:,None],hx('#5a6238')[None],hx('#b8a068')[None]),.48);L.put(w.labelm*0,'#fff');L.s[:,0]-=.16*w.domem;return finish(w,L,edge=.55,ec='#fff4cc',wear=.35,thr='#a59768',ta=.6,grime=.2)
@D(190)
def _(w):
    G='#e8b02a';L=base(w,'#1c1b1a',46,.44,strap='#1c1a19',dro=.24);t=tornm(w,56,7,-50,sh=.44);L.put(w.padm*t,mix(hx('#b87a12')[None],hx('#ffd45a')[None],ss(.35,.65,noi(w,80,4))),.28,.78,.05);t2=tornm(w,50,11,-40,sh=.18);L.put((w.guardm+w.strapm*.7)*t2*(1-w.domem)*w.back,G,.28,.8,.04)
    def d(a,h):
        f=fx(h);a.mat(.24,.88,.10);a.push(f(.70),1.78,.27,-3 if h else 3);b='M -.96 -.50 L -.50 .06 L -.42 -.62 L -.12 -.02 L 0 -1.0 L .12 -.02 L .42 -.62 L .50 .06 L .96 -.50 L .76 .60 L -.76 .60 Z';a.line(b,.09,'#4a3006');a.fill(b,None,sh=a.lin(0,-1,0,.6,[(0,'#ffeaa0'),(.45,'#f4bf34'),(1,'#c8880e')]));a.line('M -.70 .42 L .70 .42',.05,'#7a5008');[a.fill(f'O {x} {y} .08','#ffe48a') for x,y in ((-.96,-.56),(-.42,-.70),(0,-1.08),(.42,-.70),(.96,-.56))];a.pop();a.mat(.3,.2,.8)
        for x0,y0,x1,y1,s in ((.24,2.10,.40,1.66,1),(1.16,2.08,1.04,1.62,2)): bolt(a,f(x0),y0,f(x1),y1,'#ffb01e','#fff4c0',.009,s+h*4,.3,.2,.6,1)
    L.art(d);cords(w,L,'#c08a1e',.30,.8,.10);rimc(w,L,'#f0b830',.28,.8,.28);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.65,ec='#ffe6a8',wear=.22,thr='#8a6a24')
# ---- plain gloves of the agents
def plain(c,seed,pad=None,cord=None,dome=None,strap=None,edge=.8,thr=None,ec='#dfe6f0',ro=.5):
    def f(w): L=base(w,c,seed,ro,strap=strap,pad=pad,dome=dome,cord=cord,dro=.3);L.put(w.labelm*0,'#fff');return finish(w,L,edge=edge,ec=ec,wear=.35,thr=thr,grime=.18)
    return f
gd.G_[1001]=plain('#212124',51,cord='#303035');gd.G_[1002]=plain('#4a3825',52,pad='#5a452e',cord='#6a5236',dome='#54402a',strap='#3c2d1e',ec='#f0dcb8',thr='#9a7c54');gd.G_[1003]=plain('#5e6468',53,pad='#70767a',cord='#3c4144',dome='#666c70',strap='#4a4f53',thr='#a8aeb2');gd.G_[1004]=plain('#4a4c34',54,pad='#595c40',cord='#34361f',dome='#52543a',strap='#3a3c28',ec='#ece8c4',thr='#8c8a62')
