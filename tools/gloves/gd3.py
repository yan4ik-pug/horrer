from gd2 import *
import gd,gd2
from gd import finish,save
def fx(h): return (lambda x:x) if h else (lambda x:1.4-x)
@D(257)
def _(w):
    B='#2a8cff';L=base(w,'#1a1b20',21,.42,strap='#1d1a18',pad='#1f2430',dome='#1d1f26',dro=.24);n=noi(w,44,5);L.put(w.padm*ss(.52,.64,n)*.8,lea(w,'#1e5cc8',5),.36,0,.18);L.put(ss(1.0,2.0,w.v)*w.back*.18,'#10306a',None,None,.05)
    def d(a,h):
        f=fx(h);a.mat(.3,0,1);C='#2f8fff';K='#eaf6ff'
        for x0,y0,x1,y1,s,k in ((.34,1.02,.86,1.86,1,.015),(.92,.96,.46,1.60,3,.015),(.86,1.86,1.10,1.24,5,.011),(.86,1.86,.88,2.60,6,.015),(.46,1.60,.24,2.36,8,.013),(.86,1.86,1.12,2.10,9,.009),(.56,1.40,.24,1.36,11,.008)): bolt(a,f(x0),y0,f(x1),y1,C,K,k,s+(0 if h else 30),.5,.15,.8,1)
        for i,(x,y) in enumerate(((1.09,.66),(.83,.56),(.50,.68),(.25,.84))): bolt(a,f(x),y+.30,f(x+.03),y-.28,C,K,.009,50+i+h*7,.4,.2,.6,1)
        rg=np.random.default_rng(7+h)
        for i in range(60): a.fill(f'O {rg.uniform(.15,1.25)} {rg.uniform(1.1,2.55)} {rg.uniform(.004,.010)}','#9ad0ff')
    L.art(d);cords(w,L,'#2f86f4',.35,0,.7);rimc(w,L,'#4a9cff',.35,0,.9);L.put(w.labelm*(~w.left),'#4a9cff',.4,0,.5);return finish(w,L,edge=.6,ec='#a8ccff',wear=.15,thr='#3a5a8a')
@D(258)
def _(w):
    t=np.clip((w.v-.10)/2.42,0,1);n=noi(w,16,3)-.5;t=np.clip(t+.05*n+.05*(w.X*10)*(1-t)*np.where(w.left,.5,-.8),0,1);c=ramp(t,[(0,'#ff3a22'),(.10,'#ff7a1a'),(.22,'#ffd01e'),(.34,'#a6ea2a'),(.44,'#2fd46a'),(.54,'#22c8f0'),(.66,'#2f6cff'),(.78,'#6a35f4'),(.88,'#b03cf4'),(1,'#f04ad0')]);c=c*(.90+.16*rel()['gr'])[:,None];L=Lay(w,c,.30,0,.10);L.put(((w.fg)&(w.f_y<.0021))*(1-w.padm)*.30,'#101018',.6);L.put(w.pal&(w.f_y<0),lea(w,'#1a1a1f',3),.55,0,0);L.put(w.palmm,lea(w,'#141418',3),.5,0,0);L.put(w.strapm*(~w.left)*0,'#000');L.put((w.cuffm*(w.v>2.44))*w.left*.8,'#ff9a2a');cords(w,L,mix(c,V3(0,0,0)[None],.55),.4,0,0);rimc(w,L,'#ff9ad8',.35,0,.2);L.put(w.labelm,'#ffe04a',.4);return finish(w,L,edge=.55,ec='#ffffff',wear=0,thr='#ffffff',ta=.30,grime=0)
def web(a,cx,cy,R,col,n=13,rings=8,seed=3,w=.010):
    rg=np.random.default_rng(seed);T=[(i+rg.uniform(-.2,.2))/n*6.283 for i in range(n)];
    for t in T: a.line(f'M {cx} {cy} L {cx+R*1.25*math.cos(t)} {cy+R*1.25*math.sin(t)}',w*.95,col)
    for k in range(1,rings+1):
        r=R*(k/rings)**1.15
        for i in range(n):
            t0,t1=T[i],T[(i+1)%n]+(6.283 if i==n-1 else 0);tm=(t0+t1)/2;q=r*.80;a.line(f'M {cx+r*math.cos(t0)} {cy+r*math.sin(t0)} Q {cx+q*math.cos(tm)} {cy+q*math.sin(tm)} {cx+r*math.cos(t1)} {cy+r*math.sin(t1)}',w*.8,col)
def spider(a,x,y,r,col,hi='#ffffff'):
    a.push(x,y,r)
    for s in (-1,1):
        for k,(p) in enumerate(('M .10 -.18 C .30 -.42 .46 -.62 .40 -1.10 ','M .12 -.10 C .46 -.34 .74 -.40 .86 -.92','M .12 .02 C .50 -.06 .78 .10 .98 .60','M .10 .10 C .36 .18 .52 .46 .54 1.16')): a.push(0,0,1,0,s);a.line(p,.085-.012*(k%2),col);a.pop()
    a.fill('E 0 -.14 .17 .19',col);a.fill('M 0 .02 C .24 .06 .32 .34 .24 .60 C .18 .80 .08 .92 0 .96 C -.08 .92 -.18 .80 -.24 .60 C -.32 .34 -.24 .06 0 .02 Z',col);a.fill('E 0 -.36 .10 .10',col);a.fill('M -.07 .30 L .07 .30 L .02 .44 L .08 .62 L -.08 .62 L -.02 .44 Z','#2a2a2e',.55);a.pop()
@D(259)
def _(w):
    L=base(w,'#1b1b1d',22,.44,strap='#18181a',dro=.24)
    def d(a,h):
        a.mat(.5)
        if h: web(a,.62,1.72,.62,'#eef0f3',14,9,3)
        else: spider(a,.69,1.72,.42,'#f4f5f7')
        f=fx(h);rg=np.random.default_rng(5+h)
        for x,y,dx in ((1.09,.66,.04),(.83,.54,.02),(.50,.68,-.03),(.25,.86,-.06)):
            c=(x+dx,y-.18);P=[(x-.12,y+.30),(x+.13,y+.30),(x+.15+dx,y-.02),(x-.11+dx,y+.02),(x+.13+dx*2,y-.40),(x-.10+dx*2,y-.38)]
            for p in P: a.line(f'M {f(c[0])} {c[1]} L {f(p[0])} {p[1]}',.009,'#e6e8ec')
            for k in (.35,.7,1.): a.line(' '.join(f'{"M" if i==0 else "L"} {f(c[0]+(p[0]-c[0])*k)} {c[1]+(p[1]-c[1])*k}' for i,p in enumerate((P[0],P[2],P[4],P[5],P[3],P[1],P[0]))),.007,'#dadde2')
    L.art(d);cords(w,L,'#84878d',.45);rimc(w,L,'#b9bcc2',.4);L.put(w.labelm*(w.left),'#d9dbdf',.45);return finish(w,L,edge=.75,wear=.18,thr='#8a8d93')
def flower(a,x,y,r,rot,k=0):
    a.push(x,y,r,rot);P=(('#ffd9e6','#f79ac0','#d23a78'),('#ffc6da','#f486b2','#c22c6a'),('#ffeaf1','#f9b2cd','#d84a84'))[k%3]
    for i in range(5):
        a.push(0,0,1,i*72);p='M 0 -.06 C .30 -.18 .50 -.52 .34 -.84 C .28 -.98 .14 -1.02 .05 -.90 L 0 -.82 L -.05 -.90 C -.14 -1.02 -.28 -.98 -.34 -.84 C -.50 -.52 -.30 -.18 0 -.06 Z';a.line(p,.07,'#5a1430',.75);a.fill(p,None,sh=a.rad(0,0,1.,[(0,P[2]),(.28,P[1]),(.75,P[0]),(1,P[0])]));a.line('M 0 -.16 L 0 -.66 M -.04 -.18 C -.12 -.36 -.18 -.50 -.18 -.62 M .04 -.18 C .12 -.36 .18 -.50 .18 -.62',.025,P[2],.6);a.pop()
    for i in range(9): t=i*.698+.2;q=.30+.08*(i%2);a.line(f'M 0 0 L {q*math.cos(t)} {q*math.sin(t)}',.03,'#a01c50');a.fill(f'O {q*math.cos(t)} {q*math.sin(t)} .045','#ffd45a')
    a.fill('O 0 0 .11','#c8326a');a.fill('O 0 0 .05','#ffe28a');a.pop()
@D(260)
def _(w):
    L=base(w,'#1c1a1e',23,.42,strap='#1b181c',dro=.26)
    n=vor(w.q,55,8,1.);m=ss(.40,.32,n[:,0]+.35*(noi(w,120,4)-.5))*(n[:,2]>.35);L.put(m*(w.fg|w.th)*w.back,mix(hx('#f7a0c2')[None],hx('#ffdde9')[None],n[:,3]),.45)
    def d(a,h):
        a.mat(.42);f=fx(h);rg=np.random.default_rng(4+h)
        for i in range(70): a.push(rg.uniform(.05,1.35),rg.uniform(1.0,2.6),rg.uniform(.018,.034),rg.uniform(0,360));a.fill('M 0 -1 C .7 -.6 .6 .5 0 1 C -.6 .5 -.7 -.6 0 -1 Z',['#f58ab4','#ffc6da','#e0558c'][i%3]);a.pop()
        F=[(.86,1.88,.235,8),(.78,1.30,.205,30),(.33,1.50,.170,-20),(.42,2.02,.150,12),(.56,2.42,.165,40),(1.12,1.52,.13,0),(1.06,2.36,.15,20),(.55,1.70,.09,5),(.22,1.90,.10,50),(.20,2.32,.11,10),(1.12,1.14,.09,30),(.50,1.18,.10,0),(1.09,.86,.085,10),(.82,.78,.09,40),(.52,.88,.085,0),(1.13,.50,.08,33),(.86,.40,.08,0),(.47,.52,.08,20),(.28,1.02,.07,0),(.42,.28,.06,0),(.92,.16,.06,0),(.22,.74,.06,40),(1.38,1.70,.11,0),(1.45,1.36,.09,20),(1.50,1.16,.07,0)]
        for i,(x,y,r,t) in enumerate(F): flower(a,f(x),y,r*(1.04 if h else 1),t+(0 if h else 37),i+h)
    L.art(d);cords(w,L,'#5c2a40',.45);rimc(w,L,'#e58ab0',.4);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.5,ec='#ffe0ec',wear=.05,thr='#7a4a5e',ta=.5)
@D(261)
def _(w):
    G='#9be61a';L=base(w,'#1b1d19',24,.46,strap='#1a1c18',dro=.28);n=noi(w,46,5);n2=noi(w,95,7);t=tornm(w,58,4,60,sh=.5);L.put(padring(w,-.0010,.0009),lea(w,G,4),.42,0,.16);L.put(w.padm*t*.95,lea(w,G,4),.42,0,.16)
    L.put(w.guardm*(1-w.domem)*(~w.left)*w.back,lea(w,G,6),.42,0,.15);L.put(ring(w.dome,.0004,.0008)*(~w.left)*w.back,G,.42,0,.2)
    def d(a,h):
        a.mat(.42,0,.15);rg=np.random.default_rng(3)
        if h:
            P=[]
            for i in range(40): tt=i/40*6.283;R=.505*(1+(.10 if i%5==0 else -.02 if i%2 else .03));P.append((.70+R*math.cos(tt),1.66+R*math.sin(tt)))
            a.fill(poly(P),'#14160f');a.fill('O .70 1.66 .490',G);a.push(.70,1.66,.455,0)
            for i in range(3): a.push(0,0,1,i*120);p=skia.Path();p.moveTo(0,0);p.arcTo(skia.Rect.MakeLTRB(-.93,-.93,.93,.93),-120,60,False);p.close();a.fill(p,'#15170f');a.pop()
            a.fill('O 0 0 .235',G);a.fill('O 0 0 .15','#15170f');a.pop()
            for x,y,w_,h_ in ((.12,2.18,.30,.10),(.44,2.22,.10,.26),(.92,2.2,.24,.13),(1.05,2.32,.16,.24)): a.fill(slashp(x,y+h_/2,x+w_,y+h_/2+.02,h_/2,int(x*50),.02),G)
        else:
            for x0,y0,x1,y1,k,s in ((.30,1.98,1.18,1.90,.075,1),(.26,2.13,1.18,2.12,.045,2),(.40,1.98,.42,1.78,.05,3),(.96,1.92,.98,1.72,.045,4),(.64,1.94,.66,1.84,.035,5),(1.02,2.24,1.20,2.50,.05,6),(.26,2.36,.60,2.40,.035,7)): a.fill(slashp(x0,y0,x1,y1,k,s,.02),G)
    L.art(d,1-w.domem*(~w.left));v=ss(.60,.66,n2);L.put(v*w.back*.7*(L.c[:,1]>.5),'#23281a',.5,0,0);cords(w,L,'#84c81a',.42,0,.2);rimc(w,L,G,.42,0,.22);L.put(w.labelm,G,.42,0,.1);return finish(w,L,edge=.5,ec='#eaffb8',wear=.35,wc='#3a441c',thr='#6a8a24',ta=.6)
@D(262)
def _(w):
    L=base(w,'#1c1a19',25,.52,strap='#1a1817',dome='#201e1d',dro=.34);q=w.q+np.stack([fbm(w.q,55,k,3)-.5 for k in range(3)],1)*.010;v=vor(q,33,12,.95);d=v[:,1]-v[:,0];q2=w.q+np.stack([fbm(w.q,90,k+5,3)-.5 for k in range(3)],1)*.006;v2=vor(q2,62,5,.95);d2=v2[:,1]-v2[:,0];f=(w.fg|w.th)
    d=np.where(f,d2*1.0,d);g=np.where(w.domem>.3,9,d);g=np.where(w.back,g,9);r1=np.minimum(g,np.where(w.back&~w.fg,np.abs(w.guard+.0002)*42,9));t=np.clip(1-r1/.085,0,1);wd=np.exp(-r1/.16)*w.back
    L.put(np.clip(wd*1.2,0,1),'#7a2204',None,None,.18);c=ramp(t,[(0,'#c23a06'),(.35,'#ff7a14'),(.75,'#ffb63a'),(1,'#fff0a8')]);L.put(ss(.04,.30,t),c,.4,0,.35+.65*t);cords(w,L,'#ff7a14',.4,0,.75);rimc(w,L,'#ff9428',.4,0,.95);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.6,ec='#ffcf9a',wear=.10,thr='#7a4a26',ta=.6)
@D(263)
def _(w):
    c=camog(w,['#8f8258','#3f4a2c','#c9b686','#262d1c'],44,7,(.38,.24,.20),px=.0032);L=Lay(w,cloth(w,c,3),.60);L.put(w.pal&(w.f_y<0),lea(w,'#2a2c20',3),.6);L.put(w.palmm,lea(w,'#20221a',4),.55);cords(w,L,'#5c5334',.55);rimc(w,L,'#c8b88a',.5);L.put(w.labelm*0,'#fff');L.s[:,0]-=.18*w.domem+.10*w.guardm;return finish(w,L,edge=.5,ec='#fff2c8',wear=.25,thr='#a59768',ta=.6)
@D(264)
def _(w):
    W='#dcdee1';K='#202124';O_='#e8841c';L=base(w,W,26,.42,side=K,palm='#1d1e21',strap=W,pad=W,dome='#d6d8dc',dro=.34)
    for i,k,h in ((0,0,1),(1,1,1),(2,0,1),(3,1,1),(0,2,1),(4,1,1),(2,2,1),(0,1,0),(1,0,0),(2,1,0),(3,0,0),(1,2,0),(4,0,0)): L.put(ss(-.0014,-.0018,w.f_pad)*((w.fk==i)&(w.padi==k)&((w.left==bool(h))|(w.L==9)))*(w.fg|w.th),lea(w,K if (i+k)%3 else '#8a3c10',4),.42)
    L.put(padring(w,-.0014,.0004),O_,.4)
    def d(a,h):
        f=fx(h);a.mat(.40)
        def pan(p,c=K): a.line(p,.035,'#9a9da3');a.fill(p,c)
        if h:
            pan('M .34 1.56 L .62 1.42 L 1.00 1.46 L 1.04 1.62 L 1.0 2.04 L .42 2.06 L .34 1.86 Z');a.fill('M .28 1.96 L 1.00 1.44 L 1.12 1.50 L .40 2.06 Z',W);a.line('M .33 1.90 L .98 1.44 M .47 2.03 L 1.07 1.58',.012,'#8f9298');a.fill('O 1.10 1.62 .022','#3a3b3f')
        else:
            pan('M .32 1.50 C .50 1.40 .90 1.38 1.08 1.48 L 1.10 1.62 C 1.02 1.74 .92 1.72 .84 1.70 C .66 1.66 .46 1.74 .36 1.70 Z');pan('M .34 1.84 C .52 1.78 .86 1.82 1.04 1.84 L 1.0 2.02 C .88 2.08 .54 2.08 .42 2.04 Z')
        a.fill('M .10 2.24 L 1.32 2.24 L 1.32 2.44 L .10 2.44 Z',K);a.fill('M .10 2.40 L 1.32 2.40 L 1.32 2.47 L .10 2.47 Z',O_);a.fill(f'M {f(.90)} 2.18 L {f(1.32)} 2.18 L {f(1.32)} 2.56 L {f(.90)} 2.56 Z',W)
        a.fill(f'M {f(1.16)} 1.30 L {f(1.34)} 1.30 L {f(1.34)} 2.0 L {f(1.22)} 2.0 Z',O_,.0)
    L.art(d,~w.fg);L.put(ring(w.panel,.0,.0)*0,W);cords(w,L,'#232428',.5);L.put((w.cordm*(~w.fg)*(~w.th)),O_,.4,0,.05);rimc(w,L,O_,.4,0,.10);L.put((w.cuffm*(w.v>2.53)),O_,.4,0,.08);L.put(w.labelm,'#2a2b2e',.4);return finish(w,L,edge=.35,wear=.12,wc='#9a9ca0',thr='#8a8d93',ta=.5)
@D(265)
def _(w):
    V='#a83cff';L=base(w,'#1a1620',27,.40,strap='#3a1470',pad='#231632',dome='#1f1829',dro=.24);q=w.q+np.stack([fbm(w.q,40,k,3)-.5 for k in range(3)],1)*.004;v=vor(q,52,4,.55);d=v[:,1]-v[:,0];g=np.where(w.back&~w.fg&~w.th&(w.strapm<.5),d,9.);t=np.clip(1-g/.075,0,1);wd=np.exp(-g/.15);L.put(wd*(g<8),'#4a1690',None,None,.25);c=ramp(t,[(0,'#7a22d8'),(.4,'#b04aff'),(1,'#f2d8ff')]);L.put(ss(.03,.35,t),c,.35,0,.4+.6*t)
    n=noi(w,60,6);L.put(w.padm*ss(.55,.66,n)*.8,'#7a2ae0',.38,0,.4);L.put(w.strapm,mix(hx('#5a1cb4')[None],hx('#c07aff')[None],np.exp(-((w.p[:,2]+.013)/.006)**2)),.35,0,.45+.5*np.exp(-((w.p[:,2]+.013)/.006)**2));L.put((w.cuffm*(w.v>2.53)),'#7a2ae0',.35,0,.6);cords(w,L,V,.35,0,.7);rimc(w,L,'#c878ff',.35,0,1.);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.6,ec='#d8b0ff',wear=.06,thr='#6a3aa8')
@D(266)
def _(w):
    G='#d59a24';H='#ffeaa8';L=base(w,'#19181a',28,.42,strap='#181719',dro=.26);n=noi(w,55,5);L.put(w.padm*ss(.49,.55,n+.05*(w.padi==1)),bronze(w,3,1.05),.30,.8);L.put(padring(w,-.0009,.0005),G,.28,.9)
    def d(a,h):
        f=fx(h);sg=1 if h else -1;a.mat(.24,.92,.06)
        stem='M %s 2.12 C %s 1.86 %s 1.62 %s 1.10'%tuple(map(str,(f(.62),f(.66),f(.60),f(.74))));a.line(stem,.040,'#5a3a08');a.line(stem,.026,G);a.line(stem,.008,H)
        for x,y,r,t0,tn,s,lv,sd in ((.50,1.72,.155,-20,1.0,-1,8,1),(.84,1.62,.150,200,1.0,1,8,2),(.42,1.36,.115,20,.9,-1,7,3),(.98,1.32,.115,170,.9,1,7,4),(.40,2.02,.10,0,.9,-1,6,5),(.90,1.98,.105,180,.9,1,6,6),(1.08,1.78,.085,150,.9,1,5,7),(.26,1.64,.085,20,.9,-1,5,8)): scroll(a,f(x),y,r,math.radians(t0 if h else 180-t0),tn,s*sg,G,H,r*.15,lv,sd)
        for y,t in ((1.98,-60),(1.98,240),(1.82,-58),(1.82,238),(1.66,-62),(1.66,242),(1.48,-64),(1.48,244),(1.32,-70),(1.32,250),(1.20,-90)): acan(a,f(.64),y,.19,math.radians(t),1 if (t<0)==(h==1) else -1,G,H)
        for x in (.34,.62,.90,1.14): scroll(a,f(x),2.37,.060,math.radians(180),1.,1 if int(x*10)%2 else -1,G,H,.011,4,int(x*100))
        a.line('M .1 2.235 L 1.3 2.235 M .1 2.495 L 1.3 2.495',.012,G)
    L.art(d,~w.fg);cords(w,L,'#c48e26',.28,.85,.06);rimc(w,L,'#e8b03a',.26,.85,.18);L.put(w.labelm*0,'#fff');return finish(w,L,edge=.45,ec='#ffe4a0',wear=.10,thr='#8a6a24')
