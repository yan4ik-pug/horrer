"""rows 0-4 of the sheet: Сапсан, Стриж, Таран, Іскра, Рись"""
from n120 import *
ORC=[('#ff6a26','#c42a10',('#ffd84a','#b8560e')),('#f8483a','#a01014',('#ffe07a','#c8641a')),('#ff9238','#d8440e',('#ffe27a','#a8480e'))]
LG=(('#2f8f2a','#9ae05a'),('#1f6e24','#6fc23a'))
# ================================================================ 0 Сапсан
@S(0,1)
def _(w):
    r=camo(w,['#22376a','#7d6c34','#131e3a','#4a5f8c','#a08c48'],6.5,3,(1,1.5,1.5),0,(.36,.26,.12,.06),wp=.05,o=4,g=.5);n=nz(w,40,5);r=r*(.86+.28*n[:,None]);s=np.tile(V3f(.42,.1,0),(w.N,1))
    def d(a): a.fill('E .845 .15 .085 .062','#0e1830',.6,blur=.016);a.mat(.36,0,0);eagle(a,.832,.146,.066,0,-1)
    r,s=pl(w,r,s,d);return r,s,dict(wear=.2,rim=('#c8b878',.25,.0025),rimg=0)
@S(0,2)
def _(w):
    r,s=flat2(w,'#121013','#241a1a',16,3,.34,.3);r,s=drag(w,r,s,[(.785,.150),(.745,.166),(.69,.140),(.63,.118),(.57,.146),(.51,.152),(.45,.116),(.39,.120),(.34,.152),(.285,.142),(.225,.118)],.0215,.009,RED,(.850,.142,.058,8,-1),auto=(.062,.040,.026,5),fc=FIREP,gl=.3)
    return r,s,dict(rim=('#ff6a2a',.45,.003))
@S(0,3)
def _(w):
    n=nz(w,7,3);r=mix(hx('#f7b6cc')[None],hx('#ffe6ef')[None],ss(.3,.7,n)).astype(np.float32);s=np.tile(V3f(.32,.05,0),(w.N,1));r,s=saks(w,r,s,.062,4,[('#ffeaf2','#ee6a9c'),('#ffc4d9','#e04a84'),('#fff4f8','#f28ab0')],.46,[([(.97,.20),(.90,.17),(.83,.18),(.76,.14),(.68,.16),(.60,.13)],.0052,.0018),([(.21,.14),(.28,.12),(.36,.15),(.44,.12),(.50,.14)],.0045,.0016),([(.90,.24),(.86,.20),(.80,.12)],.0032,.0012)],small=.75);return r,s,dict(wear=.06,edge=.7,grime=.03)
@S(0,4)
def _(w):
    r,s=lava(w,7.5,3,'#ff6a10','#fff0a0',ss(.40,.62,nz(w,6,4)),.030,('#100d0c','#2a211c'),.07)
    def d(a):
        a.mat(.3,0,1.)
        for i,(x0,y0,x1,y1) in enumerate(((.21,.10,.255,.17),(.36,.085,.32,.175),(.36,.035,.50,.045),(.52,.09,.545,.17),(.62,.085,.66,.18),(.72,.17,.83,.115),(.80,.09,.86,.18),(.90,.10,.93,.17),(.86,.19,.965,.225),(.72,.23,.755,.34),(.775,.22,.735,.34),(.26,.055,.23,.085))): bolt(a,x0,y0,x1,y1,'#ff6a10','#fff6c8',.0040,40+i,.8,.16,1,g2='#ffa52a')
    r,s=pl(w,r,s,d);return r,s,dict(rim=('#ff8a2a',.6,.0035))
def goldorn(w,R,seed=3,c=('#6a3c06','#b27614','#d8a236'),k=.62,avoid=(),extra=None,dk='#3e2203',top=('#f7c640','#fff8d4')):
    """engraved gold: raised scrolls, a beaded line round the edges"""
    r,s=gold(w,seed,*c);P=pds(w,R,seed,.02,avoid=avoid);rg=np.random.default_rng(seed+1);Q=[]
    for x,y in P: q=R*k*rg.uniform(.75,1.15);t0=rg.uniform(0,360);b=math.radians(t0);Q.append((x+q*math.cos(b),y+q*math.sin(b),q,t0,rg.uniform(.85,1.15),int(rg.choice([-1,1])),6+int(rg.integers(-1,2)),int(rg.integers(1e6))))
    def go(a,c,h): [scroll(a,x,y,q,math.radians(t0),tn,sg,c,h,q*.17,l,z) for x,y,q,t0,tn,sg,l,z in Q]
    def d(a):
        o=R*.028;a.mat(.5,.75,0)
        for dx,dy in ((o,o),(-o*.7,-o*.5),(o,-o*.5),(-o*.6,o)): a.push(dx,dy);go(a,dk,dk);a.pop()
        a.mat(.17,.97,0);go(a,*top)
        if extra: extra(a)
    r,s=pl(w,r,s,d);return r,s,dict(wear=.06,edge=.7,grime=.18,rim=('#ffeaa0',.35,.0025),rimg=0)
@S(0,5)
def _(w): return goldorn(w,.056)
SUN6=[(0,'#e83ac0'),(.22,'#f45ab4'),(.42,'#ff7f7a'),(.62,'#ff9a4e'),(1,'#ffb84a')]
@S(0,6)
def _(w):
    r,s=suns(w,SUN6,(.03,.27),(.826,.132,.046),((.245,.105,.062),(.385,.052,.05,-.05),(.49,.125,.055,.1),(.595,.095,.07,-.06),(.695,.150,.055,.1),(.735,.245,.075,.05),(.775,.300,.055,-.1),(.775,.205,.05,.1),(.895,.160,.075,-.04),(.955,.205,.055,.05),(.325,.125,.045,.1)),'#3a1450',3,birds_=((.55,.105),(.575,.112),(.665,.102)));return r,s,dict(rim=('#ffd0f0',.25,.0025),rimg=0)
@S(0,7)
def _(w): r,s=cir(w,'#0c1030','#1c2358',[('#18a8e8','#b8f4ff',.026),('#d02ae0','#ffb8ff',.036)],3,.0125,.0019);return r,s,dict(rim=('#38c8ff',.6,.003))
@S(0,8)
def _(w): r,s=facet(w,12,3,['#1f6fd0','#eaf6ff','#7cc4f6','#ffffff','#2f8ae0','#bfe4fb','#1a56b0'],'#ffffff',rot(w.p,-24,1,1.35,1.1),gl=.12,cut=4,cl=.22,lw=.02,ro=.12);return r,s,dict(wear=.06,edge=.8,grime=.02)
@S(0,9)
def _(w): r,s=flat2(w,'#0f1210','#1d211c',18,3,.4,.1);r,s=flow(w,r,s,ORC,.066,4,LG,.50,out='#3a0a06',buds=['#ff7a5a']);return r,s,dict(edge=.45,rim=('#9ad05a',.2,.0025),rimg=0)
@S(0,10)
def _(w):
    r,s=galaxy(w,('#12072e','#38128e','#7026d0','#c83cc8','#ffa0d8'),4.6,2)
    for x,y,q,c,k in ((.47,.105,.085,'#ff9ac8',.75),(.37,.05,.06,'#e85ad0',.5),(.90,.15,.05,'#ff7ab8',.45)): t=np.exp(-(((w.u-x)/q)**2+((w.v-y)/(q*.6))**2))*k*(.4+1.1*nz(w,14,9));r=mix(r,hx(c)[None],np.clip(t,0,.9))
    r,s=pl(w,r.astype(np.float32),s,lambda a:(a.mat(.25,0,.55),planet(a,.832,.145,.026,('#ffd0a0','#f0609a','#5a1a8a'),'#ffd8f0',-20,2.05)));return r,s,dict(rim=('#b85aff',.5,.003))
@S(0,11)
def _(w): r,s=digi(w,['#e9edf2','#8496ab','#c3cdd8','#5d7189'],4,9,(.26,.26,.07),.0135);return r,s,dict(wear=.16,edge=.6,rim=('#ffffff',.3,.0025),rimg=0)
def uawave(w,v0,amp,seed=1,k=(9,21)):
    e=v0+amp*np.sin(w.u*k[0]+1)+amp*.45*np.sin(w.u*k[1]+.4);t=ss(-.0018,.0018,w.v-e);f=.84+.20*np.sin(w.u*30+w.v*46+3*nz(w,7,seed,3));f=.5*f+.5*(.86+.26*nz(w,40,seed+1));b=mix(hx('#1a5fd6')[None],hx('#ffd318')[None],t)*f[:,None];l=np.clip(1-np.abs(w.v-e)/.0022,0,1);return mix(b,hx('#ffffff')[None],l*.55).astype(np.float32),np.tile(V3f(.28,.12,0),(w.N,1)).astype(np.float32)
@S(0,12)
def _(w): r,s=uawave(w,.137,.013);r,s=pl(w,r,s,lambda a:(a.mat(.24,.5,0),tryz(a,.836,.147,.047,'#0f2a6a','#f4c22a','#ffd84a','#081a44','#c8961e')));return r,s,dict(wear=.1,edge=.55)
# ================================================================ 1 Стриж
@S(1,1)
def _(w):
    r,s=flat2(w,'#0a1230','#142250',14,3,.32,.35);r,s=drag(w,r,s,[(.435,.080),(.47,.100),(.51,.072),(.555,.062),(.595,.095),(.635,.098),(.67,.070)],.0165,.0075,BLUE,(.396,.084,.040,0,1),auto=(.062,.044,.026,7),gl=.45);return r,s,dict(rim=('#4ab8ff',.5,.003))
@S(1,2)
def _(w):
    r=camo(w,['#1c5450','#0f2a2c','#2f7a6e','#0a1a1e'],7.5,3,shares=(.42,.18,.14),wp=.05,o=4,g=.5);r=r*(.8+.4*nz(w,30,5))[:,None]
    def d(a): a.fill('E .615 .084 .06 .05','#061214',.8,blur=.012);a.mat(.32,.05,.05);demon(a,.614,.089,.043)
    r,s=pl(w,r,np.tile(V3f(.4,.2,0),(w.N,1)),d);return r,s,dict(wear=.2,rim=('#5ac8b0',.3,.0028),rimg=0)
@S(1,3)
def _(w): r,s=zap(w,'#4a14b0','#8a3cf0','#d07aff','#ffffff','#f0c8ff',[(.13,.09,.28,.125),(.33,.055,.40,.11),(.36,.10,.34,.165),(.44,.05,.60,.085),(.50,.11,.66,.06),(.37,.19,.31,.29),(.35,.27,.29,.38),(.72,.07,.95,.10),(.75,.13,.90,.23),(.945,.10,.93,.22),(.56,.17,.58,.26),(.58,.055,.68,.11)],3,.0034,2);return r,s,dict(rim=('#d8a0ff',.55,.003))
@S(1,4)
def _(w): r,s,=baro(w,'#141c52','#25307c','#dba726','#fff2b8',.053,3,.58,sh='#080c2a');return r,s,dict(rim=('#e8b83a',.45,.0026),rimg=0,edge=.35)
@S(1,5)
def _(w): r,s=scal(w,[(0,'#0f6a4a'),(.35,'#1f9a6a'),(.7,'#4ad09a'),(1,'#a8f4cc')],50,3,(.605,.080,.0205),'#04140e',.6,md='#4ad09a');return r,s,dict(rim=('#8affcf',.3,.0026),rimg=0)
NEO=['#18c8f0','#f02a9a','#9af01e','#17171c','#f4e01e','#18c8f0','#17171c','#9af01e','#f02a9a']
@S(1,6)
def _(w): r,s=flat2(w,'#17171c','#232329',20,3,.3,.0);r,s=spls(w,r,s,NEO,.040,4,(.62,1.05),.0,(),dots=0);r,s=spls(w,r,s,NEO[::-1],.034,9,(.38,.80),.4,((.61,.083,.036),),extra=lambda a:smile(a,.610,.084,.040,'#ff3aa8','#1a1020'),dots=300);return r,s,dict(edge=.4,wear=.08)
@S(1,7)
def _(w): r,t=tigers(w,5,'#e8890f','#ffb43a','#14100c',f=13.,deg=50,sh=.47);return r,np.tile(V3f(.34,.12,0),(w.N,1)),dict(wear=.16,rim=('#ffc05a',.3,.0026),rimg=0)
@S(1,8)
def _(w):
    r,s=flat2(w,'#1c070c','#3a0f18',9,3,.36,.3);r,s=webs(w,r,s,'#e8b4bc',.115,4,(.605,.086,.085),wd=.0009,al=.72,small=.82);r,s=pl(w,r,s,lambda a:(a.mat(.22,0,.9),spider(a,.605,.086,.0225,'#f01c24','#ffb0a0',.7)));return r,s,dict(rim=('#c8404a',.4,.0026),rimg=.1)
@S(1,9)
def _(w):
    r,s=suns(w,[(0,'#8a22b0'),(.25,'#c42aa8'),(.45,'#f04a86'),(.62,'#ff8a4e'),(.80,'#ffb83a'),(1,'#ffd23a')],(.045,.25),(.605,.082,.037),((.365,.125,.085,-.06),(.335,.285,.075,-.12),(.30,.345,.05,-.1),(.545,.165,.055,.06),(.575,.215,.045,.1),(.955,.195,.05,-.05),(.215,.105,.04,.05),(.90,.205,.03,.05)),'#2a0c3e',3);return r,s,dict(rim=('#ffc0f0',.25,.0026),rimg=0)
@S(1,10)
def _(w): r,s=marb(w,[(0,'#0a4a34'),(.3,'#17805a'),(.6,'#2fae7e'),(.85,'#74d8ac'),(1,'#b8f0d4')],'#e8c04a',3,5.,.05);return r,s,dict(wear=.05,edge=.6,grime=.03)
def rhomb(x,y):
    """the classic rhomb with hooks: a lattice of double lines, big rhombs with a cross and small ones between"""
    X,Y=abs(x),abs(y);m=X+Y;n=(12-X)+(12-Y)
    if m in (10,12): return 'r'
    if m==5 or m==6 and X!=Y and min(X,Y)>0 and (X+2*Y)%3==0: return 'k'
    if m<=1: return 'r'
    if m==3: return 'k'
    if m==8 and min(X,Y)==0: return 'k'
    if n<=1: return 'k'
    if n==3: return 'r'
    if n in (6,) and min(12-X,12-Y)<=1: return 'k'
    return None
@S(1,11)
def _(w): r,s=emb(w,'#f3efe6',dict(r='#c8141e',k='#17161a'),.0052,24,rhomb,off=(4,3));return r,s,dict(wear=0,edge=.25,grime=.05)
@S(1,12)
def _(w): r,s,t=fire(w,11,'#140a06',5.2,lift=1.04,p0=(('#6a1a06',.32),('#d8480c',.42),('#ff8a14',.54),('#ffc02e',.72),('#fff0a8',.94)));return r,s,dict(rim=('#ffb03a',.4,.003))
# ================================================================ 2 Таран
DEC=(.404,.0985)
@S(2,1)
def _(w):
    r=camo(w,['#64100f','#24080a','#8e1a18','#140609'],6.5,3,shares=(.36,.18,.12),wp=.05,o=4,g=.5);r=r*(.78+.44*nz(w,34,5))[:,None]
    def d(a): a.fill('E .404 .10 .072 .056','#120305',.75,blur=.012);a.mat(.32,.05,.05);demon(a,DEC[0],DEC[1]+.004,.0475)
    r,s=pl(w,r,np.tile(V3f(.4,.25,0),(w.N,1)),d);return r,s,dict(pump='#4a1012',wear=.25,rim=('#ff4a3a',.3,.003),rimg=0)
@S(2,2)
def _(w):
    n=nz(w,26,3);y=hx('#f4d318')[None]*(.88+.2*n[:,None]);k=hx('#17170f')*(.8+.6*n[:,None]);b=eq(fbm(warp(w.p,14,.03,4),8,6,4));u,v=w.u,w.v;hz=((u+v*.9)/.036%1)<.5;m=np.zeros(w.N,bool);m|=(u>.72)&(u<.80);m|=(u>.80)&(b<.52);g=(v>.165)&(u>.48)&(u<.66);m=np.where(g,hz,m);m|=(b<.12)&~g;r=np.where(m[:,None],k,y).astype(np.float32);s=np.tile(V3f(.36,.1,0),(w.N,1))
    def d(a):
        haz(a,.300,.045,.036,.108,3,'#f4d318','#17170f') if 0 else None;a.mat(.32,0,.1);a.fill(f'O {DEC[0]} {DEC[1]} .049','#15160f');a.line(f'O {DEC[0]} {DEC[1]} .0465',.0030,'#f4d318');radi(a,*DEC,.040,'#f4d318');[a.line(f'M {.300+i*.0} {.062+i*.012} l'.replace(' l','')+f' L .325 {.062+i*.012}',.003,'#17170f') for i in range(0)]
        rg=np.random.default_rng(3)
        for i in range(26): splash(a,rg.uniform(.68,.97),rg.uniform(.05,.24),rg.uniform(.004,.012),'#17170f' if i%2 else '#f4d318',i,0)
    r,s=pl(w,r,s,d);return r,s,dict(pump='#2a2a18',wear=.3,rim=('#fff08a',.25,.0026),rimg=0)
@S(2,3)
def _(w):
    r,s=flat2(w,'#100e0b','#221c10',16,3,.32,.45);r,s=drag(w,r,s,[(.45,.095),(.49,.118),(.54,.100),(.60,.075),(.66,.095),(.70,.125),(.75,.110),(.785,.070)],.020,.0085,GOLD,(.392,.092,.055,0,1),auto=(.058,.044,.026,5),gl=.25);return r,s,dict(pump='#3a2c0c',rim=('#ffc83a',.55,.003),rimg=.1)
@S(2,4)
def _(w):
    r,s=lava(w,7,5,'#ff5a0c','#ffd890',ss(.40,.62,nz(w,6,4)),.028,('#1c0d09','#4a2012'),.07)
    def d(a):
        a.mat(.3,0,1.)
        for i,q in enumerate(((.11,.095,.27,.075),(.30,.06,.36,.14),(.36,.05,.43,.10),(.40,.13,.50,.06),(.46,.15,.51,.045),(.74,.05,.77,.15),(.83,.08,.95,.08),(.94,.10,.95,.22),(.52,.17,.50,.31),(.62,.17,.635,.31),(.55,.34,.62,.36))): bolt(a,*q,'#ff5a0c','#ffeec0',.0027,60+i,.6,.16,.8,g2='#ff8a2a')
    r,s=pl(w,r,s,d);return r,s,dict(pump='#4a2010',rim=('#ff7a2a',.45,.0028))
@S(2,5)
def _(w): r,s=baro(w,'#7a0f10','#b01c18','#e2a822','#fff2b8',.05,5,.62,sh='#3a0506',avoid=((*DEC,.044),),extra=lambda a:tryz(a,*DEC,.050,'#7a0f10','#f0bc34','#fff0c8','#3a0506','#e2a822'));return r,s,dict(pump='#4a3a10',rim=('#ffd05a',.4,.0028),rimg=0,edge=.35)
@S(2,6)
def _(w):
    r=camo(w,['#195610','#0b260b','#2f8a1a','#061506'],6.5,7,shares=(.40,.20,.14),wp=.08,o=5,g=.6);n=nz(w,11,5,5);r=r*(.50+.86*n)[:,None]
    def d(a): a.fill(f'O {DEC[0]} {DEC[1]} .062','#061206',.7,blur=.014);a.fill(f'O {DEC[0]} {DEC[1]} .05','#8aff1e',.35,blur=.012);a.mat(.32,0,.4);skull(a,DEC[0],DEC[1],.0475)
    r,s=pl(w,r,np.tile(V3f(.38,.2,0),(w.N,1)),d);return r,s,dict(pump='#14300f',rim=('#7aff3a',.35,.003))
@S(2,7)
def _(w):
    r,s=zap(w,'#03050d','#081638','#1c7aff','#ffffff','#5ac0ff',[(.10,.10,.27,.08),(.30,.08,.40,.135),(.38,.055,.41,.13),(.41,.10,.52,.07),(.72,.06,.78,.13),(.84,.075,.95,.07),(.95,.09,.945,.22),(.51,.30,.62,.33),(.54,.36,.63,.345)],5,.0030,0,cr=.22);C=dict(b='#0c3ac8',l='#2a9aff',h='#d8f6ff')
    r,s=pl(w,r,s,lambda a:(a.mat(.3,0,.7),[mane(a,x,y,L,h,t,k,C,i) for i,(x,y,L,h,t,k) in enumerate(((.16,.112,.06,.024,8,6),(.235,.075,.04,.018,-12,5),(.33,.145,.05,.026,0,6),(.46,.152,.05,.024,-8,6),(.765,.145,.05,.03,-15,5),(.87,.09,.05,.020,5,5),(.93,.20,.045,.026,-60,5),(.58,.185,.10,.022,0,9),(.60,.325,.06,.022,-10,6),(.52,.24,.05,.02,-80,5)))]));return r,s,dict(pump='#0f2444',rim=('#3aa0ff',.65,.0035))
@S(2,8)
def _(w):
    r,s=facet(w,9.0,8,['#a8d4f2','#5fa8e0','#eef6fc','#3a88cc','#c4e2f7','#7cbcea','#ffffff'],'#ffffff',rot(w.p,-34,1,1.5,1.1),gl=.08,cut=5,cl=.26,lw=.022,ro=.12);return r,s,dict(pump='#1b1d22',wear=.05,edge=.8,grime=.02)
@S(2,9)
def _(w): r,s=cir(w,'#180a28','#341648',[('#d8b42a','#fff0a8',.050),('#1fb0d8','#b8f4ff',.056),('#d8c8a8','#fffaf0',.066)],5,.0125,.0017,me=.3,hz=.45,gl=.6);return r,s,dict(pump='#c8b41a',rim=('#c87aff',.45,.003))
@S(2,10)
def _(w):
    r=camo(w,['#5b7038','#2c3a22','#8d9a58','#16180f','#b49a62'],6,4,(1,1.5,1.5),0,(.36,.20,.13,.08),wp=.05,o=4,g=.5)*(.88+.24*nz(w,40,5))[:,None]
    r,s=pl(w,r,np.tile(V3f(.5,.05,0),(w.N,1)),lambda a:(a.mat(.5,0,0),star5(a,DEC[0]+.0015,DEC[1]+.004,.0415,'#23301a'),star5(a,DEC[0],DEC[1]+.002,.0400,'#eef0ea')));return r,s,dict(pump='#23262c',wear=.32,edge=.4)
@S(2,11)
def _(w): r,s=marb(w,[(0,'#b9b4ab'),(.22,'#e2ded6'),(.5,'#f4f2ed'),(1,'#fdfcfa')],'#c89a3a',5,4.2,.042,vf=4.,thin=.9);return r,s,dict(pump='#1b1c20',wear=.05,edge=.6,grime=.04)
@S(2,12)
def _(w):
    r,s=bands(w,[(.000,.034,'#d8202a'),(.040,.074,'#1f56c8'),(.080,.092,'#16171c')],.168,.75,seed=3,ink=None);t=((w.u-DEC[0])**2+(w.v-DEC[1])**2)**.5
    def d(a,fx): a.mat(.24,0,0);a.fill(f'O {DEC[0]} {DEC[1]} .0485','#16171c');a.fill(f'O {DEC[0]} {DEC[1]} .0445','#fbfbfc');txtc(a,'12',DEC[0],DEC[1],.040,'#16171c',fx)
    r,s=twoside(w,r,s,d,3000);return r,s,dict(pump='#1b1c20',wear=.12,edge=.6)
# ================================================================ 3 Іскра
@S(3,1)
def _(w): r,s=zap(w,'#0a2a98','#1a58dc','#4ab4ff','#ffffff','#a8ecff',[(.02,.205,.26,.18),(.30,.045,.50,.13),(.50,.10,.62,.24),(.42,.09,.40,.14),(.62,.05,.80,.14),(.72,.21,.96,.17),(.80,.15,.74,.06),(.69,.30,.76,.62),(.86,.30,.95,.58),(.05,.06,.16,.14),(.74,.56,.72,.66),(.90,.50,.97,.55)],3,.0054,1,ln=(.2,.4),gl=1.,cr=.2);return r,s,dict(rim=('#8ad8ff',.45,.005))
@S(3,2)
def _(w):
    R=.074;rg=np.random.default_rng(3);P=pds(w,.052,9,.01,avoid=((.5,.098,.06),),keep=lambda x,y:x<.62 and y<.24)
    r,s=baro(w,'#0f0d0b','#1f1a12','#dca326','#fff0b0',R,4,.58,sh='#000000',avoid=((.5,.098,.075),),me=.92)
    def d(a):
        a.mat(.24,.9,0)
        for x,y in P[::2]:
            t=rg.uniform(0,360);q=.015*rg.uniform(.8,1.15);a.push(x,y,q,t);a.fill('E 0 0 1.05 .95','#0d0b09');[a.line(p,.34,'#e8b030') for p in ('M .55 -.55 C -.1 -1. -.9 -.6 -.85 .1','M -.6 .6 C -.1 .95 .6 .85 .85 .2')];a.fill('O .05 0 .34','#a86a12');a.pop()
        a.fill('O .5 .098 .074','#0d0b09',.85,blur=.012);crown(a,.5,.098,.060)
    r,s=pl(w,r,s,d,3000);return r,s,dict(rim=('#e8b83a',.5,.006),rimg=0,edge=.35)
@S(3,3)
def _(w):
    n=nz(w,9,3);r=mix(hx('#4a1a9a')[None],hx('#8a45e0')[None],ss(.28,.72,n)).astype(np.float32);b=eq(fbm(warp(w.p,10,.04,3),7,5,4));r[b<.16]=hx('#35126e');s=np.tile(V3f(.34,.1,0),(w.N,1));rg=np.random.default_rng(5);P=pds(w,.092,5,.0,avoid=((.49,.10,.075),))
    def d(a):
        a.mat(.32,0,.12)
        for i,(x,y) in enumerate(P): paw(a,x,y,.026*rg.uniform(.75,1.2),('#ff9af0','#d8a0ff','#ffc4f6')[i%3],rg.uniform(-40,40))
        a.fill('O .49 .10 .082','#1d0a40',.7,blur=.014);a.mat(.32,.1,0);badge(a,.49,.098,.070,'#3a1a80','#e8b84a');pug(a,.49,.103,.058)
    r,s=pl(w,r,s,d,3000);return r,s,dict(rim=('#d08aff',.4,.006),rimg=.1)
@S(3,4)
def _(w):
    r,s=suns(w,[(0,'#160608'),(.25,'#3a0c0c'),(.5,'#8a1812'),(.75,'#d02a18'),(1,'#f04a24')],(.02,.45),(.485,.082,.058),((.485,.072,.115,.03,1.25),(.10,.115,.08,.05),(.22,.125,.07,-.06),(.70,.105,.10,.05),(.85,.115,.09,-.05),(.93,.40,.15,-.05),(.70,.50,.10,.1),(.34,.150,.06,.08),(.62,.165,.05,-.05)),'#0d0406',3,sc=('#ffd07a','#ff8a3a','#ff4a2a'));return r,s,dict(rim=('#ff6a4a',.4,.006),rimg=.1)
@S(3,5)
def _(w): r,s=flat2(w,'#1f6a48','#3a9468',11,3,.36,.05);r,s=saks(w,r,s,.068,4,[('#fff0f5','#f2a0bf'),('#ffffff','#f4b4cc'),('#ffe2ec','#ee8cb0')],.52,(),pet='#ffe0ea',small=.95);return r,s,dict(wear=.06,edge=.5,grime=.04)
@S(3,6)
def _(w): r,s,o=goldorn(w,.094);o['rim']=('#ffeaa0',.4,.006);return r,s,o
@S(3,7)
def _(w):
    p=warp(w.p*V3f(1,1.5,1.5),5,.16,3);n=fbm(p,4.6,4,5,.55);k=1-np.abs(fbm(p+2.7,5.5,8,4,.5)*2-1);t=eq(.6*n+.4*k);r=ramp(t,[(0,'#050a2a'),(.28,'#0b2a7c'),(.52,'#1463cc'),(.74,'#24b4e6'),(.90,'#7cecfa'),(1,'#eaffff')])*(.80+.36*fbm(w.p,16,9,3))[:,None];s=np.stack([np.full(w.N,.24),np.full(w.N,.3),ss(.72,1,t)*.6],1);return np.clip(r,0,1).astype(np.float32),s.astype(np.float32),dict(rim=('#5ad0ff',.5,.006))
@S(3,8)
def _(w):
    r,s=flat2(w,'#0a100b','#16241a',14,3,.32,.35);r,s=drag(w,r,s,[(.44,.098),(.385,.128),(.32,.105),(.26,.060),(.195,.068),(.14,.120),(.08,.122),(.03,.070)],.026,.012,GRN,(.518,.090,.062,0,-1),auto=(.092,.072,.042,6),gl=.45,row=.6);return r,s,dict(rim=('#7aff4a',.55,.006))
@S(3,9)
def _(w): r,s=cir(w,'#260a36','#4a1660',[('#f04ae0','#ffd0ff',.052),('#38b8f0','#c8f8ff',.075)],4,.021,.0032,extra=lambda a:(a.fill('O .5 .092 .06','#2a0a3a',.55,blur=.012),xglow(a,.5,.093,.040,'#ff6af0')));return r,s,dict(rim=('#ff6af0',.6,.006))
@S(3,10)
def _(w): r,s=facet(w,8.5,5,['#c81e34','#f05a6a','#8a0c20','#e8344a','#ff96a0','#5a0818','#d42840'],'#ffd0d4',rot(w.p,20,1,1.3,1.1),gl=.25,cut=5,cl=.30,lw=.022);return r,s,dict(rim=('#ff9aa0',.4,.006),rimg=.1,edge=.6)
def honey(w,s_,c,ln,seed,hot=.5,lw=.10,ro=.26,me=.6,g=0):
    """cells: c = dark, dark2, gold, light gold; every cell with a bevel"""
    x=w.u/s_;y=w.v/s_/.8660254;r=np.floor(y).astype(int);B=np.full(w.N,9.,np.float32);S2=np.full(w.N,9.,np.float32);CX=np.zeros(w.N);CY=np.zeros(w.N)
    for dr in (-1,0,1):
        q=r+dr
        for dc in (-1,0,1): cx=np.floor(x-.5*(q%2))+dc+.5*(q%2)+.5;cy=q+.5;d=np.hypot(x-cx,(y-cy)*.8660254);k=d<B;S2=np.where(k,B,np.minimum(S2,d));CX=np.where(k,cx,CX);CY=np.where(k,cy,CY);B=np.where(k,d,B)
    e=S2-B;h=np.sin(CX*2*127.1+CY*311.7+seed)*43758.5;h-=np.floor(h);cl=fbm(np.stack([CX*s_,CY*s_,CX*0],1).astype(np.float32),7,seed+5,2);t=np.clip(ss(.35,.65,cl)*.42+h*.58,0,1);gm=t>1-hot;C=ramp(np.clip((t-(1-hot))/hot,0,1),[(0,c[2]),(1,c[3])]);D=ramp(np.clip(t/(1-hot),0,1),[(0,c[0]),(1,c[1])]);C=np.where(gm[:,None],C,D);bev=(y-CY)*.8660254;up=ss(.30,.05,e)*np.sign(-bev)*ss(.0,.35,np.abs(bev));C=C*(1+.28*up)[:,None]*(.90+.2*fbm(w.p,50,seed,3))[:,None];l=ss(lw,lw*.45,e);return mix(C,hx(ln)[None],l).astype(np.float32),np.stack([np.where(gm,ro,.42),np.where(gm,me,.15),g*gm*(1-l)],1).astype(np.float32)
@S(3,11)
def _(w): r,s=honey(w,.031,('#17100a','#33200a','#c07c0c','#f8c43a'),'#ffeaa0',5,.66,.11);return r,s,dict(rim=('#ffe08a',.35,.006),rimg=0)
@S(3,12)
def _(w): n=nz(w,6,3,3);r=rainbow(.20+w.u*1.75-w.v*.80+.06*(n-.5));return (r*.94+.03).astype(np.float32),np.tile(V3f(.17,.65,0),(w.N,1)),dict(wear=.05,edge=.7,grime=.02)
# ================================================================ 4 Рись
@S(4,1)
def _(w): r,s=scal(w,[(0,'#9a5a0c'),(.3,'#d08a1c'),(.65,'#f0bc4a'),(1,'#ffe9a8')],62,3,(.778,.108,.0125),'#1c0e04',.6,md='#ffd07a');return r,s,dict(rim=('#ffe0a0',.3,.002),rimg=0)
@S(4,2)
def _(w):
    C=dict(b='#4a14a0',l='#9a4af0',h='#f0d8ff');r,s=flat2(w,'#0c0716','#24104a',12,3,.32,.3);t=np.exp(-(((w.u-.80)/.05)**2+((w.v-.105)/.02)**2));r=mix(r,hx('#d8b0ff')[None],t*.75).astype(np.float32);s[:,2]=np.maximum(s[:,2],t*.5);rg=np.random.default_rng(5);P=pds(w,.034,5,.0)
    r,s=pl(w,r,s,lambda a:(a.mat(.28,0,.55),[mane(a,x,y,.050*rg.uniform(.8,1.2),.022*rg.uniform(.8,1.2),rg.uniform(-16,16)+(0 if rg.random()<.65 else 165),int(rg.integers(5,8)),C,i) for i,(x,y) in enumerate(P)]),3000);return r,s,dict(rim=('#c88aff',.55,.0024))
@S(4,3)
def _(w):
    r=camo(w,['#6e4a26','#3a2412','#97693a','#20140a'],9.5,8,(1,1.4,1.4),0,(.38,.22,.12),wp=.05,o=4,g=.5)*(.84+.32*nz(w,36,5))[:,None]
    def d(a): a.fill('E .772 .112 .036 .026','#160c05',.8,blur=.007);a.mat(.4,0,0);skull(a,.773,.110,.0215,'#fffaf0','#e6dcc4','#241505')
    r,s=pl(w,r,np.tile(V3f(.45,.2,0),(w.N,1)),d,3400);return r,s,dict(wear=.28,rim=('#e0b87a',.25,.0022),rimg=0)
@S(4,4)
def _(w): r,s=suns(w,[(0,'#1c86e0'),(.32,'#30b4e8'),(.55,'#3cd0d0'),(1,'#7ce8c4')],(.06,.17),(.787,.106,.0145),((.455,.098,.032,.05),(.52,.108,.026,-.06),(.60,.104,.030,.05),(.70,.150,.045,-.05),(.86,.152,.030,.05),(.945,.110,.052,-.05),(.385,.098,.026,.06),(.90,.158,.024,-.05)),'#0c3a4e',3,sc=('#fffdf0','#fff2c8','#ffe6a0'));return r,s,dict(wear=.06,edge=.6,grime=.03)
@S(4,5)
def _(w): r,s=baro(w,'#12300f','#24501c','#d8a824','#fff0a8',.032,4,.62,sh='#061405');return r,s,dict(rim=('#e8c04a',.4,.002),rimg=0,edge=.35)
@S(4,6)
def _(w): r,s=flat2(w,'#430a74','#9a1cb4',8,3,.28,.35);r,s=cir(w,0,0,[('#28c8f8','#d8fbff',.034),('#ff4ae0','#ffc8ff',.034)],4,.0095,.0013,bg=(r,s),hz=.5);return r,s,dict(rim=('#ff7af0',.55,.0022))
@S(4,7)
def _(w):
    r,s=lava(w,7,5,'#ff7414','#fff0a0',ss(.42,.62,nz(w,6,4)),.026,('#3a1a08','#8a4412'),.08)
    def d(a):
        a.mat(.3,0,1.)
        for i,q in enumerate(((.33,.105,.43,.10),(.44,.115,.56,.095),(.55,.12,.64,.10),(.68,.10,.72,.19),(.70,.14,.74,.195),(.72,.11,.80,.095),(.82,.085,.95,.08),(.96,.09,.955,.17),(.84,.14,.95,.175))): bolt(a,*q,'#ff7414','#fff6c8',.0022,60+i,.6,.16,.8,g2='#ffb03a')
    r,s=pl(w,r,s,d);return r,s,dict(rim=('#ff9a3a',.6,.0024))
@S(4,8)
def _(w):
    n=nz(w,8,3);r=mix(hx('#f8c2d6')[None],hx('#ffeaf2')[None],ss(.3,.7,n)).astype(np.float32);b=eq(fbm(warp(w.p,10,.05,3),8,5,4));r=np.where((b<.24)[:,None],mix(hx('#a8c8f0')[None],hx('#cfe2fa')[None],n),r).astype(np.float32);r,s=saks(w,r,np.tile(V3f(.32,.03,0),(w.N,1)),.036,4,[('#ffeaf2','#ee6a9c'),('#ffc4d9','#e04a84'),('#ffffff','#f28ab0')],.48,[([(.97,.16),(.93,.13),(.96,.09),(.88,.085)],.0030,.0010),([(.34,.10),(.42,.11),(.50,.10),(.58,.115)],.0028,.0010)],small=.8);return r,s,dict(wear=.05,edge=.6,grime=.03)
@S(4,9)
def _(w): r,t=tigers(w,3,'#f2f2f0','#ffffff','#141416',f=16,deg=50,sh=.46);return r,np.tile(V3f(.30,.05,0),(w.N,1)),dict(wear=.14,edge=.5)
@S(4,10)
def _(w): r,s=facet(w,15,3,['#2a7ae0','#8ad0f8','#1f5ab8','#dff2ff','#4aa4ee','#1a4a9a','#bfe4fb'],'#f4fcff',rot(w.p,-24,1,1.35,1.1),gl=.2,cut=5,cl=.28,lw=.022);t=ss(.50,.32,w.u);r=mix(r,hx('#eef8ff')[None],t*.55).astype(np.float32);return r,s,dict(wear=.05,edge=.75,grime=.02)
@S(4,11)
def _(w): r=camo(w,['#46532f','#1a2016','#6b7a48','#8d9488','#0e110c'],8,3,(1,1.5,1.5),0,(.38,.22,.12,.10),wp=.05,o=4,g=.5)*(.86+.28*nz(w,40,5))[:,None];return r,np.tile(V3f(.52,.05,0),(w.N,1)),dict(wear=.28,edge=.4)
@S(4,12)
def _(w):
    p=warp(w.p,5,.1,3);n=eq(fbm(p*V3f(1,1.4,1.4),7.5,4,5,.55));t=np.clip((w.u-.32)/.64+.62*(n-.5),0,1);r=ramp(t,[(0,'#7a1038'),(.22,'#c02a5a'),(.40,'#5a1466'),(.58,'#d8385a'),(.78,'#ff7a34'),(1,'#ffb04a')])*(.42+1.02*fbm(p+3,9,8,5))[:,None];v=vor(w.p,75,9);st=(v[:,2]<.35)*np.clip(1-v[:,0]/(.05+.12*v[:,3]**4),0,1);r=mix(np.clip(r,0,1),V3f(1,.95,.9)[None],st);s=np.stack([np.full(w.N,.24),np.full(w.N,.25),st*.8],1);return r.astype(np.float32),s.astype(np.float32),dict(rim=('#ff9a6a',.4,.0024),rimg=.1)
