from skins import *;from decal2 import *
def crk(w,f,seed,wd=.03,gl=.1,wp=.03,p=None):
    """cracks between random cells: thin core and a glow around it"""
    P=warp(w.p if p is None else p,f*1.6,wp,seed);v=vor(P,f,seed+1);d=(v[:,1]-v[:,0])*(.5+1.*fbm(w.p,f*2.6,seed+6,3));return np.clip(1-d/wd,0,1)**.6,np.exp(-d/gl)
def base(w,c0,c1,f=26,seed=0,ro=.42,me=.25,st=(1,3,2)):
    n=fbm(w.p*V3(*st),f,seed,4);return mix(hx(c0)[None],hx(c1)[None],ss(.25,.75,n)),np.stack([ro+.18*(n-.5),np.full(w.N,me),np.zeros(w.N)],1).astype(np.float32)
def lay(w,rgb,sf,d,px=2100):
    a=w.art(px);d(a);return over(rgb,sf,a.get(w.u,w.v))
def glowto(rgb,sf,t,c,g=1.): return mix(rgb,hx(c)[None],np.clip(t,0,1)),np.stack([sf[:,0],sf[:,1]*(1-np.clip(t,0,1)),np.maximum(sf[:,2],np.clip(t,0,1)*g)],1).astype(np.float32)
def flame_l(a,x,y,L,h,col,hi,seed=0,n=9,sg=-1,al=1.):
    """licks of fire along a line, bending to the left"""
    rg=np.random.default_rng(seed)
    for i in range(n):
        X=x+L*(i+rg.uniform(-.3,.3))/n;H=h*rg.uniform(.5,1.15);w_=L/n*rg.uniform(.5,.8);b=-H*rg.uniform(.7,1.6);p=f'M {X-w_} {y} C {X-w_*.6} {y-H*.4} {X+b*.3} {y-H*.55} {X+b} {y-H} C {X+b*.35} {y-H*.75} {X+w_*.7} {y-H*.5} {X+w_} {y} Z';a.fill(p,col,al);a.line(f'M {X-w_*.3} {y} C {X} {y-H*.4} {X+b*.35} {y-H*.6} {X+b*.85} {y-H*.92}',w_*.16,hi,al)
def reptile(w,f,seed,cols,j=.55,st=(1,1,1),dk='#0a1406',bump=.55):
    v=vor(w.p*V3(*st),f,seed,j);d=v[:,1]-v[:,0];h=ss(.02,.34,d);t=v[:,2]*.6+.4*fbm(w.p,f*.18,seed+4,3);c=ramp(t,cols);sh=(1-bump)+bump*np.clip(h*1.1-v[:,4]*.9,0,1.5);c=c*sh[:,None];c=mix(hx(dk)[None],c,ss(.015,.1,d));hi=ss(.12,.02,np.hypot(v[:,0]-.16,0))*ss(.05,-.25,v[:,4]);c=c+(1-c)*hi[:,None]*.35;return c,d
# ---- pistols
def D84(w):
    rgb,sf=base(w,'#141214','#232024',22,3,.36,.45);c,g=crk(w,4.6,5,.02,.05,.05);m=ss(.44,.6,fbm(w.p,5,8,2))*ss(.62,.3,w.u);rgb=rgb+(g*m)[:,None]*V3(.5,.05,.02);rgb,sf=glowto(rgb,sf,c*m,'#ff4a22',.6)
    def d(a):
        a.mat(.35,.2,.35);flame_l(a,.02,.126,.6,.05,'#a81a0c','#ff6a3a',3,10);a.mat(.38,.15,0);serp(a,[(.79,.14),(.875,.24),(.805,.36),(.75,.45),(.80,.54),(.93,.60)],.066,.042,RED,spikes=1,n=110);dhead(a,.695,.142,.142,RED)
        flame_l(a,.33,.345,.26,.03,'#a81a0c','#ff6a3a',9,6)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.2,edge=.35,rim=('#ff3418',.7,.0045))
def D85(w):
    rgb,sf=base(w,'#1a1130','#2a1c4a',24,3,.4,.2)
    def d(a):
        C,M='#1fc6f4','#ee2ad6';a.mat(.35,0,.35)
        for x,y,r,c,s,k in ((.17,.05,.065,C,1,4),(.07,.1,.04,M,2,2),(.31,.045,.07,M,3,4),(.45,.07,.05,C,4,3),(.52,.13,.045,M,5,2),(.86,.06,.05,C,6,2),(.93,.03,.04,M,7,1),(.88,.3,.05,C,8,4),(.76,.36,.045,M,9,3),(.92,.5,.06,C,10,2),(.79,.56,.05,M,11,2),(.36,.3,.03,M,12,1),(.24,.15,.03,C,13,1),(.58,.33,.025,C,14,0)): splash(a,x,y,r,c,s,k)
        for i,(x,y) in enumerate(((.2,.1),(.4,.02),(.6,.03),(.83,.45))): a.line(f'M {x} {y} l'.replace(' l','')+f' L {x+.05} {y+.02}',.006,'#fff',.7)
        smile(a,.715,.115,.125);a.push(.845,.42,.055);a.line('M -.9 .6 L -.9 -.5 L -.4 .05 L 0 -.8 L .4 .05 L .9 -.5 L .9 .6 Z',.17,M);a.pop()
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.12,edge=.4,rim=('#c43af0',.55,.004))
def orn(a,L,c,h):
    for x,y,r,t0,tn,sg,lv,s in L: scroll(a,x,y,r,math.radians(t0),tn,sg,c,h,r*.16,lv,s)
def D86(w):
    rgb,sf=base(w,'#131210','#24211c',22,3,.4,.3)
    def d(a):
        a.mat(.24,.9,0);G,H='#d9a020','#fff0b0'
        orn(a,[(.05,.1,.05,200,.9,1,6,1),(.16,.03,.055,120,1.,-1,6,2),(.2,.115,.05,250,.9,1,6,3),(.31,.03,.05,100,1.,1,6,4),(.36,.115,.045,240,.9,-1,6,5),(.45,.05,.035,140,.9,1,5,6),(.75,.03,.05,70,1.,1,6,7),(.84,.11,.05,250,1.,-1,6,8),(.76,.25,.075,200,1.,1,7,9),(.86,.24,.05,20,1.,-1,6,10),(.79,.42,.085,170,1.1,-1,8,11),(.91,.4,.055,20,1.,1,6,12),(.83,.57,.075,150,1.,1,7,13),(.92,.53,.05,60,.9,-1,6,14),(.42,.33,.03,180,.8,1,4,15),(.12,.165,.03,190,.8,-1,4,16)],G,H);a.line('M .62 .2 C .7 .3 .74 .42 .78 .6',.007,G);a.line('M .62 .2 C .7 .3 .74 .42 .78 .6',.002,H);crown(a,.595,.085,.092)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.15,edge=.3,rim=('#e8b030',.75,.0045),rimg=0)
def D87(w):
    u,v=w.u,w.v;t=(u+v*.62)*10.5+.18*(fbm(w.p,9,3,3)-.5);k=np.floor(t).astype(int)%6;C=np.stack([hx(c) for c in ('#f0f1f4','#8f949e','#e2a520','#f6f7f9','#5b5f68','#c9ccd3')]);rgb=C[k]*(.86+.28*fbm(w.p*V3(1,3,2),30,5,4))[:,None];f=t%1;rgb[f<.045]=hx('#1a1b1f');me=np.where(k==2,.85,.45);sf=np.stack([np.where(k==2,.28,.38),me,np.zeros(w.N)],1).astype(np.float32)
    c,g=crk(w,7.5,7,.014,.03,.05);m=ss(.4,.55,fbm(w.p,6,8,2));rgb=mix(rgb,hx('#15161a')[None],c*m*.95);gr=(w.p[:,1]<w.h-.2)|((u>.6)&(v>.17));n=fbm(w.p*V3(1,2,2),26,11,4);rgb[gr]=(hx('#17181b')*(.7+.8*n[:,None]))[gr];sf[gr]=[.5,.2,0]
    def d(a):
        a.mat(.26,.85,0)
        for x0,y0,x1,y1 in ((.7,.3,.9,.36),(.68,.38,.9,.5),(.72,.52,.9,.44),(.66,.44,.76,.55)): bolt(a,x0,y0,x1,y1,'#d99a1c','#ffd968',.007,int(x0*100+y0*10),.7,.1,0,g2='#d99a1c')
        a.mat(.4,.1,0)
        for i,(x,y,L,t) in enumerate(((.74,.24,.16,78),(.80,.24,.2,88),(.86,.22,.17,98),(.70,.28,.13,70),(.77,.34,.16,82),(.83,.36,.16,94),(.80,.44,.12,88))): a.push(x,y,L,t);p='M 0 -.2 C .3 -.3 .7 -.2 1 .03 C .7 .14 .3 .24 0 .2 Z';a.line(p,.06,'#121317');a.fill(p,None,sh=a.lin(0,0,1,0,[(0,'#ffffff'),(.6,'#dfe2ea'),(1,'#9298a6')]));a.line('M 0 0 C .3 -.02 .6 0 .9 .03 M .3 -.13 L .5 -.05 M .5 .11 L .68 .05',.025,'#6a6f7c',.8);a.pop()
        eagle(a,.68,.135,.155)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.2,edge=.6,rim=('#e8b030',.45,.0035),rimg=0)
def D88(w):
    n=fbm(w.p*V3(1,2,2),11,3,4);rgb=mix(hx('#220a55')[None],hx('#7a26dd')[None],ss(.3,.72,n));sf=np.tile(V3(.3,.45,0),(w.N,1));c,g=crk(w,5.2,5,.012,.06,.07);m=ss(.45,.6,fbm(w.p,6,9,2));rgb=rgb+(g*m)[:,None]*V3(.32,.12,.5)*.8;rgb,sf=glowto(rgb,sf,c*m,'#d8b0ff',.7)
    def d(a):
        a.mat(.3,.1,.9)
        for i,(x0,y0,x1,y1,s) in enumerate(((.02,.06,.36,.14,3),(.3,.17,.56,.05,4),(.55,.03,.66,.2,5),(.6,.12,.95,.09,6),(.86,.24,.68,.54,7),(.7,.28,.9,.5,8),(.12,.16,.3,.05,9),(.4,.1,.62,.18,10))): bolt(a,x0,y0,x1,y1,'#9a3cff','#ffffff',.0052,s,.8,.2,1,g2='#d9a0ff')
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.1,edge=.4,rim=('#b04cff',.7,.005))
def lava(w,f,seed,c0='#ff5a10',c1='#ffe070',hot=None,wd=.05,rock=('#141212','#2c2624'),gl=.16):
    n=fbm(w.p,34,seed,5);rgb=mix(hx(rock[0])[None],hx(rock[1])[None],ss(.3,.75,n));sf=np.stack([.72+.2*(n-.5),np.full(w.N,.05),np.zeros(w.N)],1).astype(np.float32);c,g=crk(w,f,seed+2,wd,gl,.05);c2,g2=crk(w,f*2.3,seed+7,wd*.7,gl*.6,.03);m=np.ones(w.N) if hot is None else hot;m2=m*ss(.5,.7,fbm(w.p,f*1.3,seed+9,2))
    rgb=mix(rgb,hx(c0)[None]*.75,np.clip((g*m)**1.5*.95+(g2*m2)**2*.6,0,1));rgb,sf=glowto(rgb,sf,np.maximum(c*m,c2*m2*.8),c0,.9);cc=np.clip(np.maximum(c*m,c2*m2*.7)*1.9-.9,0,1);return glowto(rgb,sf,cc,c1,1.)
def D89(w):
    hot=ss(.0,.42,w.u+.35*(fbm(w.p,5,4,2)-.5))*.9+.1;rgb,sf=lava(w,5.4,3,hot=hot);return rgb,sf,dict(wear=.08,edge=.3,rim=('#ff6a1a',.6,.0045))
def D90(w):
    n=fbm(w.p,26,3,4);rgb=mix(hx('#0c100a')[None],hx('#1c2216')[None],n);sf=np.tile(V3(.4,.35,0),(w.N,1));c,g=crk(w,6.2,5,.03,.11,.07);m=ss(.36,.56,fbm(w.p,6.5,8,2));rgb=rgb+(g*m)[:,None]*V3(.16,.46,.02);rgb,sf=glowto(rgb,sf,c*m,'#b8ff3a',.9)
    def d(a):
        a.mat(.3,0,.8)
        for x0,y0,x1,y1,s in ((.02,.15,.22,.13,1),(.2,.13,.42,.16,2),(.52,.13,.72,.2,3),(.6,.22,.8,.14,4),(.86,.34,.94,.54,5),(.93,.33,.86,.5,6)): bolt(a,x0,y0,x1,y1,'#6adf0a','#f0ffc0',.0036,s,.8,.2,.9,g2='#a6ff2a')
        a.mat(.36,0,.35);skull(a,.885,.195,.088)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.12,edge=.4,rim=('#8aff1e',.65,.0035))
def D91(w): return camo(w,['#2a5cb4','#cfd8ea','#14264c','#6c93d4'],10,7,shares=(.34,.28,.2),px=.0125,wp=0,o=2),None,dict(ac='#4a78c8',wear=.15,edge=.6,rim=('#9cc0ff',.3,.003),rimg=0)
def D92(w):
    n=fbm(w.p*V3(1,1.6,1.6),13,3,4);rgb=mix(hx('#f2a3c2')[None],hx('#ffeaf2')[None],ss(.28,.66,n));sf=np.tile(V3(.3,.08,0),(w.N,1))
    def d(a):
        a.mat(.45,0,0);E=[];K='#3a1a22'
        for pts,w0,w1,s,tw in (([(.45,.165),(.36,.14),(.27,.155),(.16,.13),(.05,.15)],.0075,.003,1,6),([(.90,.57),(.93,.46),(.89,.36),(.92,.27),(.86,.21),(.74,.17),(.62,.16),(.52,.2)],.014,.004,2,10),([(.93,.40),(.87,.45),(.84,.52)],.006,.0025,4,3),([(.86,.21),(.93,.15),(.99,.14)],.006,.0025,5,3)): limb(a,pts,w0,w1,K,s,tw,E,'#7a4a50')
        rg=np.random.default_rng(4);a.mat(.35,0,.1)
        for (x,y),dp in E: sakura(a,x+rg.normal(0,.008),y+rg.normal(0,.008),rg.uniform(.014,.026) if dp else .03,rg.uniform(0,72),*(('#ffd3e4','#f0508c') if rg.random()<.7 else ('#ff9cc0','#d82a6a')))
        for _ in range(60): x,y=rg.random(),rg.uniform(.1,.57);a.push(x,y,.008,rg.uniform(0,360));a.fill('M 0 0 C .5 -.8 1.2 -.5 1.3 0 C 1.1 .5 .4 .5 0 0 Z','#f0608f',.85);a.pop()
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#e88aac',acm=.2,wear=.08,edge=.7,grime=.04)
# ---- rifles
def D93(w):
    n=fbm(w.p*V3(1,3,2),12,3,4);t=np.clip(w.u*1.25-.28+.3*(n-.5),0,1);rgb=ramp(t,[(0,'#f0701a'),(.2,'#d83a10'),(.45,'#8a1a0c'),(.62,'#5a100a'),(.8,'#a02a0e'),(1,'#4a0c08')]);sf=np.stack([.32+.1*(n-.5),np.full(w.N,.45),np.zeros(w.N)],1).astype(np.float32);c,g=crk(w,8,5,.02,.05,.08);m=ss(.48,.62,fbm(w.p,8,9,2));rgb=mix(rgb,hx('#ffb02a')[None],c*m*.6)
    def d(a):
        a.mat(.3,.2,.45);F=[(.27,.075,.15,.05,1,7),(.43,.1,.22,.055,2,9),(.73,.125,.27,.06,3,10)]
        for x,y,L,h,s,k in F: flame_l(a,x,y,L,h,'#ff8a14','#fff0a0',s,k,al=.9)
        for i in range(5): a.line(f'M {.5-i*.013} {.115+i*.03} C {.52-i*.012} {.13+i*.03} {.53-i*.01} {.15+i*.025} {.51-i*.016} {.19+i*.02}',.0035,'#ffc23a',.9)
        a.mat(.32,.25,.15);serp(a,[(.545,.05),(.60,.075),(.665,.045),(.735,.075),(.80,.06),(.87,.095),(.93,.075),(.985,.11)],.0165,.011,FIREP,spikes=1,n=160,row=.6);dhead(a,.512,.048,.047,FIREP)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#c87a1a',acm=.9,acr=.3,wear=.2,edge=.55,rim=('#ffb03a',.35,.0022),fin=lambda w,o,s:(np.where(w.cls('Q')[:,None],o*.55,o),s))
def D94(w):
    n=fbm(w.p*V3(1,2,2),9,3,4);t=np.clip(.5+.55*np.sin(w.u*7.5+1.4)+.5*(n-.5)-w.v*.8,0,1);rgb=ramp(t,[(0,'#1238c8'),(.35,'#3a2ce0'),(.7,'#8a24e0'),(1,'#c42ae8')])*(.62+.6*n[:,None]);sf=np.tile(V3(.26,.5,0),(w.N,1));c,g=crk(w*1 if False else w,7.5,5,.02,.07,.1);m=ss(.4,.6,fbm(w.p,7,9,2));rgb=rgb+(g*m)[:,None]*V3(.2,.12,.42);rgb,sf=glowto(rgb,sf,c*m*.9,'#8fd8ff',.8)
    def d(a):
        a.mat(.25,0,.95)
        for x0,y0,x1,y1,s,c in ((.27,.06,.43,.05,1,'#3ac8ff'),(.45,.03,.72,.08,2,'#ff4af0'),(.46,.09,.73,.03,3,'#3ac8ff'),(.55,.1,.43,.27,4,'#ff4af0'),(.5,.12,.46,.25,5,'#3ac8ff'),(.72,.06,.99,.1,6,'#ff4af0'),(.74,.09,.98,.14,7,'#3ac8ff'),(.67,.11,.7,.2,8,'#3ac8ff'),(.27,.03,.38,.03,9,'#ff4af0')): bolt(a,x0,y0,x1,y1,c,'#fff',.0025,s,.8,.16,1)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#8a3af0',acm=.6,acg=.15,wear=.1,edge=.5,rim=('#b06aff',.45,.0025))
def astro(w,d,ac='#f06a14'):
    n=fbm(w.p,30,3,4);rgb=hx('#eceef1')[None]*(.94+.1*n[:,None]);sf=np.tile(V3(.34,.05,0),(w.N,1));rgb,sf=lay(w,rgb.astype(np.float32),sf,d,2600);return rgb,sf,dict(ac=ac,acm=.2,wear=.3,edge=.5,grime=.1)
OR,BK_,GY='#f26a12','#17181c','#a9aeb8'
def pan(a,p,c,g=.0011):
    a.fill(p,c);a.line(p,g,'#30333a',.9,cap=False)
def ring_(a,x,y,r,c0=BK_,c1=OR):
    """round badge: a planet with its ring"""
    a.fill(f'O {x} {y} {r}',c0);a.fill(f'O {x} {y} {r*.5}',c1);a.push(x,y,r,-24);a.line('E 0 0 .86 .24',.12,'#fff');a.pop();a.push(x,y,r,-24);a.fill('M -.5 -.0 A'.replace(' A','')+' C -.4 -.5 .4 -.5 .5 0 L .5 -.02 L -.5 -.02 Z',c1);a.pop()
def D95(w):
    def d(a):
        a.mat(.36,.05,0)
        for p,c in (('M .255 .0 L .33 .0 L .31 .045 L .255 .045 Z',OR),('M .33 .0 L .345 .0 L .325 .045 L .31 .045 Z',BK_),('M .27 .05 L .33 .05 L .35 .09 L .27 .09 Z',BK_),('M .335 .05 L .352 .05 L .372 .09 L .355 .09 Z',OR),('M .56 .01 L .62 .01 L .60 .05 L .54 .05 Z',OR),('M .625 .01 L .64 .01 L .62 .05 L .605 .05 Z',BK_),('M .66 .01 L .75 .01 L .75 .05 L .64 .05 Z',GY),('M .455 .05 L .50 .05 L .49 .1 L .45 .1 Z',BK_),('M .505 .05 L .525 .05 L .515 .1 L .495 .1 Z',OR),('M .60 .07 L .73 .055 L .73 .1 L .62 .1 Z',BK_),('M .44 .18 L .56 .15 L .55 .18 L .43 .215 Z',OR),('M .43 .222 L .545 .187 L .54 .2 L .42 .235 Z',BK_),('M .40 .235 L .47 .28 L .45 .3 L .38 .25 Z',OR),('M .49 .1 L .57 .1 L .565 .125 L .485 .13 Z',BK_)): pan(a,p,c)
        for p,c in (('M .73 .04 L .79 .055 L .77 .11 L .73 .1 Z',BK_),('M .795 .055 L .81 .055 L .79 .112 L .775 .11 Z',OR),('M .92 .045 L 1 .045 L 1 .15 L .90 .13 Z',OR),('M .905 .045 L .915 .045 L .895 .13 L .885 .127 Z',BK_)): pan(a,p,c)
        ring_(a,.853,.085,.02);a.line('M .27 .025 L .38 .025 M .37 .055 L .43 .075 M .52 .06 L .6 .06 M .64 .03 L .73 .03 M .81 .115 L .88 .125',.0012,'#5a5f69');
        for i in range(4): a.fill(f'R {.965+i*.008} .06 .004 .016','#17181c')
    return astro(w,d)
def D119(w):
    def d(a):
        a.mat(.36,.05,0)
        for p,c in (('M .40 .06 L .47 .06 L .50 .11 L .40 .11 Z',OR),('M .475 .06 L .487 .06 L .517 .11 L .505 .11 Z',BK_),('M .53 .06 L .60 .06 L .58 .09 L .515 .09 Z',GY),('M .60 .09 L .68 .075 L .70 .1 L .63 .125 Z',BK_),('M .685 .074 L .71 .07 L .73 .092 L .706 .1 Z',OR),('M .57 .115 L .61 .115 L .62 .135 L .57 .13 Z',OR),('M .62 .13 L .70 .13 L .70 .18 L .62 .18 Z',BK_),('M .74 .07 L .79 .075 L .77 .1 L .74 .1 Z',BK_),('M .755 .15 L .83 .165 L .81 .19 L .755 .19 Z',OR),('M .82 .08 L .86 .08 L .84 .12 L .82 .11 Z',GY),('M .87 .06 L .93 .06 L .90 .12 L .85 .11 Z',OR),('M .935 .06 L .95 .06 L .92 .125 L .905 .12 Z',BK_),('M .90 .13 L .97 .135 L .97 .18 L .91 .17 Z',BK_)): pan(a,p,c)
        ring_(a,.655,.107,.015);a.line('M .49 .1 L .57 .1 M .71 .115 L .75 .115 M .8 .16 L .86 .16 M .54 .075 L .62 .075',.001,'#5a5f69')
        for i in range(5): a.fill(f'R {.545+i*.007} .098 .0035 .012','#17181c')
    return astro(w,d)
def D96(w):
    n=torn(w,7,3,-20,(1,2.4,2));k=fbm(w.p,60,4,3);r=n<.46;rgb=np.where(r[:,None],hx('#c81a14')*(.7+.6*k[:,None]),hx('#17171a')*(.7+.7*k[:,None])).astype(np.float32);e=np.abs(n-.46)<.02;rgb[e]=hx('#5a0c0a');gr=np.floor(np.stack([w.u,w.v],1)/.011).astype(np.int64);h=np.sin(gr[:,0]*127.1+gr[:,1]*311.7)*43758.55;h-=np.floor(h);f=np.stack([w.u,w.v],1)/.011;f-=np.floor(f);sq=(h<.13)&(fbm(w.p,7,6,2)>.48);b=(np.minimum(f,1-f).min(1)<.16);rgb[sq]=np.where(b[sq,None],hx('#ff5a48'),hx('#2a0808'));sf=np.tile(V3(.42,.3,0),(w.N,1));sf[sq&b]=[.3,0,.6]
    def d(a):
        a.mat(.3,0,.6);rg=np.random.default_rng(3)
        for i in range(26):
            x,y=rg.uniform(.27,.98),rg.uniform(.05,.25);P=[(x,y)]
            for _ in range(rg.integers(2,5)): x+=rg.choice([-1,1])*rg.choice([.011,.022,.033]);P.append((x,y));y+=rg.choice([-1,1])*rg.choice([.011,.0]);P.append((x,y))
            a.line(poly(P,False),.0014,'#ff4a38',.9);a.fill(f'O {P[-1][0]} {P[-1][1]} .0024','#ff8a78')
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#a81812',acm=.4,wear=.5,edge=.5,rim=('#ff3a28',.35,.0025))
def D97(w):
    rgb,sf=base(w,'#101a42','#24357a',20,3,.32,.45)
    def d(a):
        a.mat(.24,.92,0);G,H='#dca526','#fff0b0';emblem(a,.605,.105,.055)
        orn(a,[(.30,.075,.022,180,1,1,5,1),(.35,.105,.02,0,1,-1,5,2),(.40,.07,.022,170,1,-1,5,3),(.44,.105,.018,10,1,1,5,4),(.51,.09,.02,200,1,1,5,5),(.52,.13,.016,30,1,-1,4,6),(.69,.09,.016,20,1,1,4,7),(.67,.13,.016,200,1,-1,4,8),(.52,.21,.022,190,1,1,6,9),(.545,.25,.02,20,1,-1,5,10),(.69,.2,.02,150,1,1,5,11),(.70,.26,.017,20,1,-1,5,12),(.86,.09,.026,180,1,1,6,13),(.92,.1,.026,10,1,-1,6,14),(.97,.08,.02,190,1,1,5,15),(.96,.16,.024,170,1,-1,6,16),(.97,.21,.018,20,1,1,5,17)],G,H)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#d9a326',acm=.92,acr=.26,wear=.2,edge=.5,rim=('#e0aa30',.5,.0025),rimg=0)
def D98(w):
    n=fbm(w.p*V3(1,1.4,1.4),6,3,3);t=np.clip(w.u*.95+w.v*-.55+.10+.12*(n-.5),0,1);rgb=ramp(t,[(0,'#ff3ab0'),(.22,'#c42ae0'),(.42,'#7a2ae8'),(.56,'#d81a9a'),(.7,'#f0303a'),(.84,'#ff7a28'),(1,'#ffb238')]);return rgb,np.tile(V3(.22,.72,0),(w.N,1)).astype(np.float32),dict(ac='#ff3ab0',acm=.8,acr=.2,wear=.12,edge=.6)
def lotusorn(a,x,y,r,c,o):
    for i in range(12): a.push(x,y,r,i*30);a.line('M 0 0 C .3 -.36 .26 -.8 0 -1 C -.26 -.8 -.3 -.36 0 0 Z',.045,c);a.pop()
    for i in range(12): a.push(x,y,r*.6,15+i*30);a.fill('M 0 0 C .34 -.36 .3 -.8 0 -1 C -.3 -.8 -.34 -.36 0 0 Z',o,.85);a.line('M 0 0 C .34 -.36 .3 -.8 0 -1 C -.3 -.8 -.34 -.36 0 0 Z',.06,c);a.pop()
    a.fill(f'O {x} {y} {r*.16}',c)
def D99(w):
    rgb,sf=base(w,'#3b1f86','#8450d6',16,3,.3,.5);q=lambda x:.178+x*.822;o=getattr(w,'dy',0)
    def d(a):
        a.mat(.34,.4,0);K='#150a2e';[lotusorn(a,x,y,r,'#c9a2ff','#160a30') for x,y,r in ((q(.60),o+.095,.042),(q(.93),o+.115,.038),(q(.52),o+.18,.032),(.09,o+.075,.028),(q(.36),o+.085,.026))]
        orn(a,[(q(.31),o+.07,.02,180,1,1,6,1),(q(.37),o+.09,.02,0,1,-1,6,2),(q(.43),o+.07,.018,170,1,-1,5,3),(q(.53),o+.09,.017,200,1,1,5,5),(q(.68),o+.09,.016,20,1,1,5,7),(q(.545),o+.21,.018,190,1,1,5,9),(q(.86),o+.075,.02,180,1,1,6,13),(.03,o+.075,.018,180,1,1,5,14),(.15,o+.075,.018,0,1,-1,5,15),(q(.7),o+.2,.016,20,1,-1,4,12)],K,'#c49aff')
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#6a3ac0',acm=.6,wear=.15,edge=.55,rim=('#b084ff',.4,.0022),rimg=.1)
def gold(w,seed,c0='#a86a0c',c1='#f4bc34',c2='#ffe69a'):
    n=fbm(w.p*V3(1,4,3),14,seed,4);k=fbm(w.p,60,seed+1,3);t=np.clip(.55*n+.45*ss(.0,1,1-w.v/w.h)+.1*(k-.5),0,1);return ramp(t,[(0,c0),(.5,c1),(1,c2)]),np.stack([.2+.16*k,np.full(w.N,.95),np.zeros(w.N)],1).astype(np.float32)
def engr(a,f):
    """raised ornament: a dark groove around, bright gold on top"""
    a.mat(.5,.7,0)
    for dx,dy in ((.0011,.0011),(-.0008,-.0006),(.0011,-.0006),(-.0008,.0011)): a.push(dx,dy);f(a,'#5a3204','#5a3204');a.pop()
    a.mat(.2,.95,0);f(a,'#e9b22c','#fff3c0')
GOLDE=dict(o='#4a2a04',d='#9a6208',b='#d89a1a',l='#f6c840',h='#fff0a8',e='#fff',t='#fff6d8',m='#4a2a04')
def D100(w):
    rgb,sf=gold(w,3);q=lambda x:.178+x*.822;o=getattr(w,'dy',0)
    def d(a):
        engr(a,lambda a,c,h:orn(a,[(q(.31),o+.07,.02,180,1,1,6,1),(q(.37),o+.09,.02,0,1,-1,6,2),(q(.43),o+.07,.018,170,1,-1,5,3),(q(.52),o+.18,.022,200,1,1,6,5),(q(.545),o+.215,.018,20,1,-1,5,9),(q(.86),o+.075,.022,180,1,1,6,13),(q(.92),o+.09,.02,0,1,-1,6,16),(q(.96),o+.15,.02,180,1,1,5,17),(.03,o+.075,.018,180,1,1,5,14),(.09,o+.075,.019,0,1,-1,6,15),(.15,o+.075,.018,180,1,1,5,18),(q(.7),o+.2,.016,20,1,-1,4,12)],c,h))
        a.mat(.24,.9,0);serp(a,[(q(.575),o+.085),(q(.61),o+.11),(q(.65),o+.085),(q(.69),o+.105)],.0125,.008,GOLDE,n=80,row=.6);dhead(a,q(.545),o+.08,.034,GOLDE)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#e0a624',acm=.95,acr=.22,wear=.08,edge=.7,grime=.2)
def D101(w):
    n=fbm(w.p*V3(1,1.8,1.8),7,3,4);rgb=mix(hx('#2c4f96')[None],hx('#6d9be0')[None],ss(.25,.75,n));q=warp(w.p*V3(1,2.6,2),7,.09,5);l=np.abs(((fbm(q,5,8,3)*9)%1)-.5)*2;t=ss(.8,.96,l);rgb=mix(rgb,hx('#cfe4ff')[None],t*.9);return rgb,np.stack([.26-.06*t,np.full(w.N,.7),t*.12],1).astype(np.float32),dict(ac='#5a86cc',acm=.8,acr=.25,wear=.15,edge=.6)
def D102(w):
    c,d=reptile(w,58,3,[(0,'#2f7a12'),(.4,'#4fae1c'),(.7,'#8ad42e'),(1,'#c8f04a')],.7);u,v=w.u,w.v;m=ss(.3,.62,u);c=c*(.55+.55*m)[:,None];b=eq(fbm(w.p*V3(1,1.6,1.6),9,7,3));c=np.where((b<.16)[:,None],c*V3(.45,.75,.35),c);sf=np.stack([np.full(w.N,.32),np.full(w.N,.15),np.zeros(w.N)],1).astype(np.float32);q=w.cls('Q');c[q]=c[q]*.4
    def dr(a):
        a.fill('E .885 .19 .068 .058','#1d3a0c',.75,blur=.008);a.push(.885,.19,1)
        for i in range(3): a.line(f'E 0 0 {.062-i*.008} {.05-i*.007}',.0035,('#17300a','#8ad42e','#17300a')[i])
        a.pop();a.mat(.12,.1,.12);eyeb(a,.885,.19,.032)
    c,sf=lay(w,c,sf,dr);return c,sf,dict(ac='#4a8a1c',wear=.12,edge=.5,rim=('#c8ff6a',.3,.003),rimg=0)
def shards(w,f,seed,cols,p=None,ln='#ffffff',lw=.03,la=.8,vr=.22,cut=0,cl=.5):
    """angular cells; cut>0 splits every cell into facets like a cut stone"""
    P=w.p if p is None else p;v=vor(P,f,seed);k=(v[:,2]*len(cols)*.9999).astype(int);C=np.stack([hx(c) for c in cols]);n=v[:,4]*.5+.5;rgb=C[k]*(1-vr+2*vr*v[:,3:4])*(.86+.28*n[:,None]);d=v[:,1]-v[:,0];t=np.clip(1-d/lw,0,1)
    if cut:
        th=(np.arctan2(v[:,4]+.6*v[:,6],v[:,5])/6.2832+v[:,3])%1*cut;i=np.floor(th);h=np.sin(i*91.7+v[:,2]*977.1+v[:,3]*331.3)*43758.5;h-=np.floor(h);rgb=rgb*(1-cl+2*cl*h)[:,None]+(np.clip(h-.72,0,1)*1.2)[:,None]*cl;fr=np.minimum(th-i,1-th+i)*v[:,0]*6.28/cut;t=np.maximum(t,np.clip(1-fr/(lw*.55),0,1)*.6)
    return mix(np.clip(rgb,0,1),hx(ln)[None],t*la),d,v
def D103(w):
    p=rot(w.p,-32,1,1.9,1.4);rgb,d,v=shards(w,11,3,['#f2f6fc','#dfe9f6','#9fbfe6','#5a8ed2','#f8fbff','#2f62b0','#c6daf0'],p,'#ffffff',.015,.5,.1,5,.2);return rgb.astype(np.float32),np.tile(V3(.28,.15,0),(w.N,1)),dict(ac='#7aa6de',wear=.15,edge=.7,grime=.05)
def circ(a,seed,box_,n,c,hi,w=.0016,st=.011,gl=1.):
    rg=np.random.default_rng(seed)
    for i in range(n):
        x=box_[0]+rg.random()*(box_[2]-box_[0]);y=box_[1]+rg.random()*(box_[3]-box_[1]);x=round(x/st)*st;y=round(y/st)*st;P=[(x,y)];dx,dy=rg.choice([-1,1]),0
        for _ in range(int(rg.integers(2,6))):
            L=st*rg.integers(1,5);x+=dx*L;y+=dy*L;P.append((x,y));t=rg.random()
            if dy==0: dy=rg.choice([-1,1]);dx=dx if t<.6 else 0
            else: dx,dy=(dx or rg.choice([-1,1])),0
        q=poly(P,False)
        if gl: a.line(q,w*4,c,.35*gl,blur=w*1.8)
        a.line(q,w,hi);[a.fill(f'O {X} {Y} {w*1.9}',hi) for X,Y in (P[0],P[-1])]
def D104(w):
    n=fbm(w.p*V3(1,1.6,1.6),8,3,4);t=np.clip(w.u*.9+.35*(n-.5)+.05,0,1);rgb=ramp(t,[(0,'#c81ab0'),(.35,'#a018c8'),(.62,'#5a1a9a'),(.85,'#7a18b0'),(1,'#e02ac0')])*(.7+.5*n[:,None]);sf=np.tile(V3(.3,.35,0),(w.N,1));q=w.cls('Q');rgb[q]=hx('#22305a')
    def d(a): a.mat(.25,0,.95);circ(a,4,(.5,.12,.98,.3),40,'#28d8ff','#a8f4ff',.0017,.0125);circ(a,5,(.27,.13,.55,.33),18,'#ff4ae8','#ffc0f8',.0017,.0125);circ(a,6,(.64,.23,.76,.39),10,'#28d8ff','#7ae8ff',.0016,.0125);circ(a,7,(.18,.22,.22,.36),5,'#28d8ff','#a8f4ff',.0016,.0125)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#e02ac0',acm=.4,acg=.2,wear=.1,edge=.45,rim=('#ff5af0',.6,.003))
def D105(w):
    n=fbm(w.p,24,3,4);rgb=hx('#b8161a')[None]*(.72+.6*n[:,None]);sf=np.tile(V3(.34,.2,0),(w.N,1));b=eq(fbm(warp(w.p,20,.02,5),10,7,4,.55));rgb=np.where((b<.3)[:,None],hx('#19090b')*(.8+.6*n[:,None]),rgb).astype(np.float32)
    def d(a):
        rg=np.random.default_rng(4)
        for i in range(34): x,y=rg.random(),rg.uniform(.02,.44);splash(a,x,y,rg.uniform(.008,.034),'#14070a' if i%3 else '#e8323a',i,int(rg.integers(0,3)))
        for x,y,r,s in ((.17,.07,.03,3),(.42,.09,.014,4),(.35,.24,.016,5),(.95,.12,.012,6)): splash(a,x,y,r,'#f3cfc6',s,2)
        a.push(.175,.072,.022,8);a.fill('M 0 -1 L .24 -.33 L .95 -.31 L .39 .13 L .59 .81 L 0 .42 L -.59 .81 L -.39 .13 L -.95 -.31 L -.24 -.33 Z','#b8161a');a.pop();[a.line(f'M {.25+i*.012} .12 L {.29+i*.012} .02',.0022,'#f3cfc6',.75) for i in range(4)]
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#8a1216',acm=.4,wear=.4,edge=.5,rim=('#ff4a4a',.3,.0025),rimg=0)
def D106(w):
    n=fbm(w.p,20,3,4);rgb=mix(hx('#0e1836')[None],hx('#1d3166')[None],n);u,v=w.u,w.v;pr=(v>.135)&(u<.45);rgb=np.where(pr[:,None],mix(hx('#5a1a9a')[None],hx('#8a2ad0')[None],n),rgb).astype(np.float32);sf=np.tile(V3(.32,.3,0),(w.N,1))
    def d(a):
        a.mat(.25,0,1.);C='#28d8ff'
        def X(x,y,r,c): [a.line(f'M {x-r} {y-r} L {x+r} {y+r} M {x+r} {y-r} L {x-r} {y+r}',r*k,c2,al,blur=b) for k,c2,al,b in ((.9,c,.4,r*.25),(.36,c,1,0),(.12,'#fff',.9,0))]
        X(.115,.075,.022,'#f0f4ff');X(.36,.24,.02,C);X(.105,.23,.018,C);X(.94,.1,.013,'#ff4ae8');X(.27,.09,.012,'#ff4ae8')
        for p in ('M .045 .115 L .1 .035 L .5 .035 L .5 .125 M .16 .13 L .2 .055 L .24 .055 M .3 .12 L .33 .05 L .48 .05','M .41 .04 L .44 .125','M .55 .09 L .84 .09'): a.line(p,.006,C,.4,blur=.003);a.line(p,.0022,'#a8f4ff')
        circ(a,8,(.18,.04,.5,.12),10,C,'#a8f4ff',.0015,.011)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#28b8f0',acm=.3,acg=.3,wear=.1,edge=.4,rim=('#35d6ff',.95,.004),rimg=.8)
def D107(w): return camo(w,['#c99a5c','#8a5c30','#e0bd86','#5c3c22'],8,3,shares=(.24,.2,.1),px=.0105,wp=0),None,dict(ac='#a87a46',acm=.1,wear=.3,edge=.45)
def tigers(w,seed,c0='#f0800f',c1='#ffb03a',dk='#120c08',f=9,deg=68,sh=.5):
    p=rot(w.p,deg,1,.26,.55);q=warp(p,9,.045,seed);s=np.sin(q[:,0]*f*6.28+4*fbm(w.p,5,seed+1,3));wv=fbm(w.p,16,seed+2,3);t=s+1.1*(wv-.5)+(.5-sh)*2;n=fbm(w.p*V3(1,3,2),30,seed+3,4);o=mix(hx(c0)[None],hx(c1)[None],n);rgb=mix(o,hx(dk)[None],ss(-.06,.06,t));return rgb.astype(np.float32),t
def D108(w):
    rgb,t=tigers(w,3,f=10.,deg=62,sh=.44);sf=np.tile(V3(.34,.15,0),(w.N,1));q=w.cls('Q');rgb[q]=rgb[q]*.75
    def d(a): a.fill('O .868 .188 .098','#120c08',.8,blur=.012);tiger(a,.868,.188,.08)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#d8761a',acm=.4,wear=.2,edge=.5,rim=('#ffa53a',.35,.003),rimg=0)
def D109(w):
    n=fbm(w.p,9,3,3);t=np.clip(w.v/w.h*1.05+.16*(n-.5),0,1);rgb=ramp(t,[(0,'#141a52'),(.35,'#2a2590'),(.62,'#6a22b0'),(.85,'#b81fae'),(1,'#3a1a8a')])*(.8+.3*n[:,None]);sf=np.tile(V3(.26,.25,0),(w.N,1))
    def d(a):
        rg=np.random.default_rng(4);a.mat(.25,0,.25);skyline(a,.36,1.02,.315,.17,'#1a1050','#ff6ae0',5,1,.018,.036);a.mat(.25,0,.95)
        x=.42
        while x<1.0:
            h=rg.uniform(.05,.15);c=('#ff3ad0','#38c8ff','#a45aff')[int(rg.integers(3))];a.line(f'M {x} .312 L {x} {.312-h}',.007,c,.35,blur=.004);a.line(f'M {x} .312 L {x} {.312-h}',.0026,c);[a.line(f'M {x+.006} {.305-j*.012} L {x+.02} {.305-j*.012}',.0022,c,.9) for j in range(int(h/.014))];x+=rg.uniform(.022,.05)
        for x,y,c in ((.13,.2,'#ff3ad0'),(.2,.28,'#38c8ff'),(.27,.32,'#ff3ad0'),(.3,.17,'#38c8ff'),(.45,.33,'#38c8ff')): a.line(f'M {x} {y} L {x+.07} {y}',.007,c,.4,blur=.004);a.line(f'M {x} {y} L {x+.07} {y}',.0024,'#fff',.9)
        a.fill('O .8 .125 .022','#ff8ae8');[a.fill(f'O {rg.uniform(.45,1)} {rg.uniform(.09,.16)} .0011','#fff',.9) for _ in range(40)]
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#8a2ad8',acm=.4,acg=.2,wear=.08,edge=.45,rim=('#6a8aff',.5,.003))
def D110(w):
    n=eq(fbm(warp(w.p,9,.04,3),7,5,4));k=fbm(w.p*V3(1,2,2),30,7,4);rgb=ramp(n,[(0,'#6a675f'),(.18,'#a5a19a'),(.3,'#d8d5d2'),(.5,'#f1efee'),(.8,'#fbfafa'),(1,'#c9c4c2')])*(.92+.14*k[:,None]);sf=np.tile(V3(.26,.05,0),(w.N,1));q=w.cls('Q');rgb[q]=rgb[q]*V3(.75,.68,.55)
    def d(a):
        a.fill('E .865 .19 .11 .085','#2e312d',.8,blur=.014);a.mat(.25,0,0)
        for i,(x,y,r,t) in enumerate(((.79,.245,.055,18),(.94,.25,.055,-18),(.865,.268,.05,0))): a.push(x,y,r,t);a.fill('E 0 0 1 .34','#5c6b4a');a.line('M -.9 0 L .9 0 M 0 0 L -.5 -.2 M 0 0 L .5 -.2 M 0 0 L -.5 .2 M 0 0 L .5 .2',.03,'#2f3a26');a.pop()
        lotus(a,.865,.19,.078,'#ffffff','#e6c88a',out='#8a7a5a')
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#c8c4bc',acm=.5,wear=.12,edge=.6,grime=.06)
# ---- shotguns
def pumpk(w,o,s,rk,c='#17181a'): m=np.isin(w.r,rk)&w.cls('PQ');o[m]=o[m]*.0+hx(c)*(.8+.5*fbm(w.p[m],40,3,3)[:,None]);s[m]=[.55,.1,0];return o,s
def D111(w):
    c,d=reptile(w,46,3,[(0,'#1f5a10'),(.4,'#3f8a1a'),(.7,'#6cb528'),(1,'#a8e04a')],.85,dk='#060d04');sf=np.tile(V3(.3,.2,0),(w.N,1));fr=w.u<.42;c[fr]=hx('#1a1c18')*(.8+.5*fbm(w.p[fr],40,3,3)[:,None]);sf[fr]=[.55,.1,0];return c,sf,dict(wear=.15,edge=.5,rim=('#a8f04a',.3,.0025),rimg=0)
def fire(w,seed,dk='#140806',f=7.,p0=(('#5a1206',.34),('#c8300a',.45),('#ff7a10',.55),('#ffc02a',.67),('#fff2a0',.8)),deg=0,lift=1.,base_=None):
    """flames that stream towards the butt"""
    q=warp(w.p*V3(.62,1.9,1.5),6.5,.12,seed);r=1-np.abs(fbm(q,f,seed+3,2)*2-1);n=.55*r+.45*fbm(q+3.1,f*1.7,seed+5,4,.55);n=eq(n);t=n*lift;rgb=ramp(t,[(0,dk),(.42,dk)]+[(.42+b*.62,a) for a,b in p0]);g=ss(.62,.95,t);return rgb,np.stack([.42-.1*g,np.full(w.N,.1),g*.75],1).astype(np.float32),t
def D112(w):
    rgb,sf,t=fire(w,3);
    def d(a): a.mat(.35,0,.6);flame_l(a,.2,.085,.17,.03,'#ff8a14','#fff0a0',2,8);flame_l(a,.47,.075,.17,.045,'#ff8a14','#fff0a0',3,8);flame_l(a,.78,.165,.18,.07,'#ff7a10','#ffe27a',4,8)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(wear=.15,edge=.4,rim=('#ffa52a',.4,.0025))
def D113(w):
    p=rot(w.p,18,1,.45,.8);rgb,d,v=shards(w,22,3,['#2a6fc4','#5aa8ea','#9ad4fb','#1c4f9c','#d8f1ff','#3c8ad8'],p,'#eefaff',.035,.8,.14,5,.34);n=fbm(w.p,10,5,3);rgb=mix(rgb,hx('#ffffff')[None],ss(.6,.85,n)*.45);return rgb.astype(np.float32),np.stack([np.full(w.N,.14),np.full(w.N,.25),np.clip(1-d/.03,0,1)*.2],1).astype(np.float32),dict(wear=.08,edge=.8,grime=.03)
def haz(a,x,y,w_,h,n,c0='#f2d21a',c1='#15160f'):
    a.fill(f'R {x} {y} {w_} {h}',c1);a.clip(pth(f'R {x} {y} {w_} {h}'))
    for i in range(-1,n+1): X=x+w_*i/n;q=w_/n*.5;a.fill(f'M {X} {y+h} L {X+q} {y+h} L {X+q+h*.8} {y} L {X+h*.8} {y} Z',c0)
    [c.restore() for c in (a.ca,a.cb)]
def D114(w):
    n=fbm(w.p,26,3,4);b=eq(fbm(warp(w.p,14,.03,4),10,6,4));rgb=np.where((b<.42)[:,None],hx('#141712')*(.8+.6*n[:,None]),mix(hx('#2f5a16')[None],hx('#6a9a22')[None],n)).astype(np.float32);sf=np.tile(V3(.42,.2,0),(w.N,1))
    def d(a):
        Y='#f2dc1e';haz(a,.30,.035,.075,.045,4);a.mat(.35,0,.3);a.fill('O .575 .05 .034','#12140e',.85);bio(a,.575,.055,.031,Y);splash(a,.7,.11,.013,Y,3,2);splash(a,.715,.16,.012,Y,4,1);splash(a,.41,.055,.009,Y,5,1);splash(a,.87,.075,.012,Y,6,1)
        [a.line(f'M {.685+i*.011} {.095+i*.006} L {.678+i*.012} {.125+i*.012}',.0035,Y) for i in range(3)]
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#c8b81a',acm=.3,wear=.3,edge=.45,rim=('#a8e02a',.35,.0025),rimg=.1)
def D115(w):
    n=fbm(w.p,40,3,4);rgb=hx('#26272b')[None]*(.72+.6*n[:,None]);sf=np.tile(V3(.5,.35,0),(w.N,1))
    def d(a):
        rg=np.random.default_rng(3);a.mat(.35,.1,.12)
        for i in range(17):
            x=.24+i*.045;y=rg.uniform(.01,.05);P=[(x,y)];s=1
            while y<.2 and len(P)<9: x+=s*rg.uniform(.012,.03);y+=rg.uniform(.012,.024);P.append((x,y));s=-s
            a.line(poly(P,False),rg.choice([.003,.006,.0085]),rg.choice(['#8a1212','#b81a18','#5a0c0e']),cap=False)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#8a1414',acm=.4,wear=.35,edge=.5,rim=('#c82420',.25,.0022),rimg=0)
def D116(w):
    n=eq(fbm(warp(w.p,8,.05,3),9,5,4,.6));k=fbm(w.p,40,7,4);rgb=ramp(n,[(0,'#3f4044'),(.1,'#6f7177'),(.2,'#b4b6bb'),(.34,'#e4e5e8'),(1,'#f7f7f9')])*(.92+.14*k[:,None]);return rgb,None,dict(ac='#a8aab0',wear=.25,edge=.5)
# ---- sniper
def D117(w):
    rgb,sf=gold(w,3,'#a4660a','#f0b42a','#ffe48a');u,v=w.u,w.v;n=fbm(w.p,24,5,4);red=(u<.54)|((u>.74));e=np.minimum(np.abs(u-.54),np.abs(u-.74));rgb=np.where(red[:,None],mix(hx('#6a0e0a')[None],hx('#b8241a')[None],n),rgb).astype(np.float32);sf[red]=[.3,.25,0];rgb[e<.0035]=hx('#ffe48a')
    def d(a):
        a.mat(.24,.92,0);G,H='#e2a824','#fff0b0';orn(a,[(.43,.09,.02,180,1,1,6,1),(.47,.085,.018,0,1,-1,6,2),(.51,.095,.02,190,1,1,6,3),(.78,.095,.018,180,1,1,6,4),(.775,.155,.02,170,1,-1,6,5),(.86,.095,.02,0,1,1,6,6),(.90,.115,.024,180,1,-1,7,7),(.94,.145,.02,10,1,1,6,8),(.83,.16,.014,20,1,-1,4,9),(.94,.09,.018,200,1,1,6,10)],G,H)
        a.mat(.26,.7,0);serp(a,[(.605,.088),(.635,.118),(.675,.09),(.71,.112),(.74,.095)],.0125,.008,RED,n=90,row=.6);dhead(a,.578,.09,.034,RED)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#e0a624',acm=.95,acr=.22,wear=.08,edge=.7)
def D118(w):
    n=fbm(w.p,20,3,4);rgb=mix(hx('#150a2c')[None],hx('#38156e')[None],n);sf=np.tile(V3(.28,.35,0),(w.N,1))
    def d(a):
        a.mat(.25,0,1.);P=[(.41,.095),(.46,.085),(.485,.105),(.515,.075),(.545,.11),(.58,.08),(.61,.118),(.645,.078),(.675,.115),(.70,.085),(.73,.1),(.76,.085),(.79,.09)];p=poly(P,False);a.line(p,.011,'#ff2ae0',.4,blur=.005);a.line(p,.0042,'#ff4af0',cap=False);a.line(p,.0015,'#ffe0ff',cap=False)
        for q,c in (([(.76,.18),(.79,.155),(.815,.175),(.85,.15),(.88,.165)],'#28d8ff'),([(.84,.1),(.87,.085),(.89,.115),(.92,.08),(.945,.13),(.955,.1)],'#28d8ff'),([(.88,.15),(.91,.13),(.935,.165),(.955,.14)],'#ff4af0')): z=poly(q,False);a.line(z,.008,c,.4,blur=.004);a.line(z,.003,c,cap=False);a.line(z,.001,'#fff',cap=False)
    rgb,sf=lay(w,rgb,sf,d);return rgb,sf,dict(ac='#c02af0',acm=.4,acg=.3,wear=.08,edge=.4,rim=('#7a5aff',.8,.003),rimg=.5)
SK.update({84:('g17',D84),85:('g17',D85),86:('g17',D86),87:('de',D87),88:('de',D88),89:('de',D89),90:('usp',D90),91:('usp',D91),92:('usp',D92),93:('ak',D93),94:('ak',D94),95:('ak',D95),96:('m4',D96),97:('m4',D97),98:('m4',D98),99:('m4s',D99),100:('m4s',D100),101:('m4s',D101),102:('aug',D102),103:('aug',D103),104:('aug',D104),105:('tpm',D105),106:('tpm',D106),107:('tpm',D107),108:('p90',D108),109:('p90',D109),110:('p90',D110),111:('r870',D111),112:('r870',D112),113:('r870',D113),114:('xm',D114),115:('xm',D115),116:('xm',D116),117:('awp',D117),118:('awp',D118),119:('awp',D119)})
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]];ids.sort(key=lambda i:SK[i][0])
    for i in ids: t=time.time();make(i,f'o/{i}');print(i,SK[i][0],round(time.time()-t,1),'s',os.path.getsize(f'o/{i}.jpg')//1024,'+',os.path.getsize(f'o/{i}_m.jpg')//1024,'KB',flush=True)
