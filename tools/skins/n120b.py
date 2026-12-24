"""rows 5-9 of the sheet: Полоз, Гадюка, Сарана, Обріз, Жало"""
from n120 import *
from n120a import goldorn,ORC,LG,honey,NEO,rhomb,uawave
import n120a
# ================================================================ 5 Полоз
@S(5,1)
def _(w):
    r,t=tigers(w,7,'#e8720c','#ffa02a','#160c06',f=15,deg=24,sh=.52);s=np.tile(V3f(.32,.15,0),(w.N,1)).astype(np.float32);C=dict(b='#c84a08',l='#ff9a1e',h='#ffe07a');K=dict(b='#1a0d06',l='#1a0d06',h='#2c160a');rg=np.random.default_rng(4);P=pds(w,.040,4,.0,avoid=((.565,.075,.05),))
    def d(a):
        a.mat(.32,.1,.12)
        for i,(x,y) in enumerate(P): mane(a,x,y,.050*rg.uniform(.8,1.2),.026*rg.uniform(.8,1.2),rg.uniform(-18,18),int(rg.integers(5,8)),C if i%2 else K,i)
        pts=[(.525,.080),(.50,.100),(.47,.085),(.455,.060),(.42,.075),(.37,.090),(.31,.070),(.25,.085),(.215,.070)];a.mat(.4,.1,0);a.line(poly(spl(pts,60),False),.036,'#160a05',.8,blur=.006);a.fill('O .575 .072 .042','#160a05',.8,blur=.010);a.mat(.28,.3,.15);serp(a,pts,.0145,.006,FIREP,spikes=1,n=150,row=.6);dhead(a,.572,.074,.038,FIREP,4,-1)
    r,s=pl(w,r,s,d,3400);return r,s,dict(rim=('#ffc05a',.35,.0024),rimg=0)
@S(5,2)
def _(w): r,s=scal(w,[(0,'#5a640e'),(.35,'#8f9a1c'),(.7,'#c8cc34'),(1,'#f0ec7a')],60,3,(.567,.068,.0195),'#0f1204',.6,md='#d8d84a');return r,s,dict(rim=('#f4f08a',.3,.0022),rimg=0)
@S(5,3)
def _(w): r,s=flat2(w,'#0e110f','#1c201b',18,3,.4,.1);r,s=flow(w,r,s,ORC,.058,6,LG,.50,out='#3a0a06',buds=['#ff7a5a']);return r,s,dict(edge=.45)
@S(5,4)
def _(w):
    r=camo(w,['#571011','#200b0c','#7c1716','#150a0b'],9.5,5,(1,1.6,1.6),0,(.40,.20,.16),wp=.08,o=5,g=.6)*(.62+.76*nz(w,24,5,5))[:,None];s=np.tile(V3f(.5,.15,0),(w.N,1))
    def d(a):
        rg=np.random.default_rng(4);a.mat(.5,0,0)
        for i in range(60): x,y=rg.uniform(.2,1),rg.uniform(.02,.3);on(w,x,y)>-.004 and splash(a,x,y,rg.uniform(.003,.013),'#120608' if i%3 else '#b02420',i,0)
        a.fill('E .562 .074 .058 .048','#0a0304',.8,blur=.011);a.mat(.4,0,0);skull(a,.562,.072,.0385,'#fffaf0','#e8dfca','#24100e')
    r,s=pl(w,r,s,d,3000);return r,s,dict(wear=.3,rim=('#d84a3a',.25,.0024),rimg=0)
@S(5,5)
def _(w):
    r,s=flat2(w,'#2fae12','#6ef02a',9,3,.28,.12);K=dict(b='#081006',l='#0c1a08',h='#163010');H=dict(b='#7aff3a',l='#c8ff8a',h='#ffffff');rg=np.random.default_rng(5);P=pds(w,.036,5,.0)
    def d(a):
        a.mat(.32,.05,0)
        for i,(x,y) in enumerate(P):
            q=rg.random();mane(a,x,y,.060*rg.uniform(.8,1.3),.036*rg.uniform(.7,1.2),rg.uniform(-30,20)+(0 if rg.random()<.7 else 180),int(rg.integers(4,7)),K if q<.72 else H,i,lean=1.7)
        a.mat(.25,0,.9)
        for x,y,q in ((.34,.062,.022),(.55,.075,.030),(.70,.06,.018),(.845,.076,.012),(.665,.165,.016)): a.fill(f'O {x} {y} {q*1.8}','#b8ff7a',.55,blur=q*.8);a.fill(f'O {x} {y} {q*.5}','#ffffff',.9,blur=q*.3);a.line(f'M {x-q*2.2} {y+q*.35} L {x+q*2.2} {y-q*.35}',q*.13,'#f4ffe0',.9,blur=q*.05)
    r,s=pl(w,r,s,d,3000);return r,s,dict(rim=('#b8ff6a',.4,.0024),rimg=.1)
@S(5,6)
def _(w):
    r,s=baro(w,'#173a9a','#2a5cd0','#f0c81e','#fff6b0',.044,6,.60,sh='#0a1c50',me=.45,ro=.28,avoid=((.567,.072,.036),),extra=lambda a:tryz(a,.567,.073,.0375,'#153a9c','#f4d02a','#ffffff','#0a1c50'));return r,s,dict(rim=('#ffe05a',.35,.0024),rimg=0,edge=.35)
@S(5,7)
def _(w):
    r,s=suns(w,[(0,'#b0209a'),(.28,'#d82a94'),(.45,'#f4507a'),(.62,'#ff8a4a'),(.80,'#ffb838'),(1,'#ffd03a')],(.03,.23),(.567,.066,.0335),((.505,.100,.062,-.05),(.465,.185,.055,-.1),(.672,.125,.062,.08),(.980,.105,.060,-.05),(.975,.150,.040,.05),(.62,.095,.04,.05),(.655,.095,.034,-.05),(.32,.082,.030,.05),(.27,.085,.026,-.05)),'#2a0c3e',3);return r,s,dict(rim=('#ffc0f0',.25,.0024),rimg=0)
@S(5,8)
def _(w): r,s=zap(w,'#0c3450','#1a5a80','#38c8f8','#ffffff','#b0f0ff',[(.215,.055,.33,.095),(.30,.09,.435,.055),(.455,.10,.56,.055),(.52,.05,.63,.10),(.60,.09,.70,.05),(.49,.13,.52,.19),(.51,.18,.45,.28),(.66,.12,.68,.20),(.79,.078,.93,.072),(.978,.06,.975,.18)],3,.0030,1);return r,s,dict(rim=('#7ae0ff',.5,.0026))
@S(5,9)
def _(w):
    r,s=flat2(w,'#eeeef0','#ffffff',20,3,.3,0);r,s=spls(w,r,s,['#d81e24','#1c6ad8','#f4c41a','#17171b','#d81e24','#f4c41a','#1c6ad8','#17171b','#ffffff'],.040,5,(.45,.95),.35,(),dots=300);return r,s,dict(wear=.08,edge=.45)
@S(5,10)
def _(w): r,s=digi(w,['#cdb285','#9a7a4e','#e2cda4','#6b5030'],4,9,(.30,.24,.10),.0105);return r,s,dict(wear=.24,edge=.5)
@S(5,11)
def _(w): r,s=facet(w,13,5,['#4ad0a4','#9af0d0','#1f8a6a','#c8f8e4','#2fb48a','#0f4a3a','#70e0bc'],'#eafff6',rot(w.p,28,1,1.3,1.1),gl=.12,cut=5,cl=.26,lw=.022);return r,s,dict(rim=('#c8ffec',.3,.0024),rimg=0,edge=.6)
@S(5,12)
def _(w):
    r,s=galaxy(w,('#0a0620','#1f1060','#4a22b0','#7a4ae0','#c8a0ff'),6,5);r=r*(1-.62*ss(.10,.16,w.v)*(w.u<.6))[:,None];t=np.exp(-(((w.u-.672)/.045)**2+((w.v-.060)/.034)**2))*(.5+1.*nz(w,16,9));r=mix(r,hx('#f0dcff')[None],np.clip(t,0,.95));s[:,2]=np.maximum(s[:,2],np.clip(t,0,1)*.6)
    r,s=pl(w,r.astype(np.float32),s,lambda a:(a.mat(.25,0,1.),[a.line(f'M {x-q} {y} L {x+q} {y} M {x} {y-q} L {x} {y+q}',q*.10,'#ffffff',.95) for x,y,q in ((.672,.058,.016),(.50,.055,.008),(.60,.095,.007),(.29,.06,.007),(.38,.085,.008),(.49,.20,.008))]));return r,s,dict(rim=('#a88aff',.5,.0026))
# ================================================================ 6 Гадюка
@S(6,1)
def _(w): r,s=scal(w,[(0,'#2c6a0c'),(.35,'#4c9a16'),(.7,'#8ad42c'),(1,'#ccf470')],50,3,(.498,.122,.0235),'#081202',.6,md='#a8e04a');return r,s,dict(rim=('#ccff7a',.3,.0024),rimg=0)
TEA=dict(o='#02100c',d='#0c4a3a',b='#14a078',l='#3cf0b8',h='#d0ffee',e='#ffe25a',t='#f0fff8',m='#04241c');LIM=dict(o='#0a1203',d='#3a5a0c',b='#7ab01c',l='#c8ee3a',h='#f8ffb8',e='#ff6a1a',t='#fffff0',m='#1a2a06')
@S(6,2)
def _(w):
    r,s=flat2(w,'#08110f','#12241f',14,3,.32,.35);r,s=drag(w,r,s,[(.465,.132),(.50,.108),(.54,.110),(.58,.140),(.62,.150),(.655,.120),(.675,.10)],.0185,.0085,LIM,(.415,.130,.046,0,1),auto=(.058,.052,.028,5),gl=.4,fc=TEA);return r,s,dict(rim=('#3cf0b8',.5,.0026))
@S(6,3)
def _(w):
    r,t=tigers(w,5,'#e8820f','#ffae3a','#130d08',f=12.,deg=50,sh=.47)
    def d(a): a.fill('O .496 .130 .056','#130d08',.8,blur=.010);a.mat(.34,0,.04);tiger(a,.496,.130,.0415)
    r,s=pl(w,r,np.tile(V3f(.34,.12,0),(w.N,1)),d);return r,s,dict(wear=.16,rim=('#ffc05a',.3,.0024),rimg=0)
@S(6,4)
def _(w):
    n=nz(w,26,3);l=hx('#a4e01a')[None]*(.86+.24*n[:,None]);k=hx('#14170f')*(.8+.6*n[:,None]);b=eq(fbm(warp(w.p,14,.035,4),9,6,4));u,v=w.u,w.v;m=((u>.35)&(u<.70)&((b<.80)|(u<.44)&(v<.15)))|((u>.35)&(u<.52)&(v>.195))|(b<.05);r=np.where(m[:,None],k,l).astype(np.float32);s=np.tile(V3f(.34,.1,0),(w.N,1));rg=np.random.default_rng(3);C=dict(b='#7ab80c',l='#b8f02a',h='#f0ffb0')
    def d(a):
        a.mat(.32,0,.1)
        for i in range(60): x,y=rg.uniform(.34,.72),rg.uniform(.08,.36);on(w,x,y)>-.004 and splash(a,x,y,rg.uniform(.004,.016),'#14170f' if i%2 else '#a4e01a',i,int(i%4==0))
        for i,(x,y) in enumerate(((.450,.235),(.440,.275),(.430,.315),(.420,.350))): mane(a,x,y,.070,.026,-14,5,C,i)
        a.fill('O .498 .128 .048','#11140c');a.line('O .498 .128 .0455',.0030,'#b4ee2a');bio(a,.498,.131,.0385,'#b4ee2a')
    r,s=pl(w,r,s,d,3000);return r,s,dict(wear=.24,rim=('#d8ff7a',.3,.0024),rimg=0)
@S(6,5)
def _(w):
    r,s=flat2(w,'#2e1470','#5a30b0',10,3,.34,.1);rg=np.random.default_rng(5);P=pds(w,.0265,5,.0,avoid=((.498,.128,.040),))
    def d(a):
        a.mat(.32,0,.08)
        for i,(x,y) in enumerate(P):
            c=('#cdb4f8','#a47ee8','#e4d2ff')[i%3]
            if i%3==2: a.line(f'O {x} {y} {.011*rg.uniform(.8,1.2)}',.0036,c)
            else: paw(a,x,y,.0145*rg.uniform(.8,1.25),c,rg.uniform(-40,40))
        a.fill('O .498 .128 .056','#1d0a40',.7,blur=.010);a.mat(.32,.1,0);pug(a,.498,.129,.0415)
    r,s=pl(w,r,s,d,3000);return r,s,dict(rim=('#d0a8ff',.35,.0024),rimg=.1)
@S(6,6)
def _(w): r,s=cir(w,'#2a0808','#5a100e',[('#f0500e','#ffd08a',.036),('#f0a01c','#fff0b0',.046)],5,.0125,.0019,me=.3,hz=.55,gl=.8);return r,s,dict(rim=('#ff7a3a',.5,.0026))
@S(6,7)
def _(w): r,s=zap(w,'#04100a','#0c3018','#1ce85a','#ffffff','#a0ffb8',[(.14,.10,.33,.14),(.20,.155,.27,.20),(.36,.10,.47,.15),(.42,.12,.56,.095),(.50,.15,.62,.11),(.58,.09,.68,.16),(.46,.20,.43,.30),(.44,.29,.40,.37),(.73,.11,.83,.12),(.80,.17,.93,.22),(.945,.12,.955,.25)],3,.0030,1,cr=.3);return r,s,dict(rim=('#4aff8a',.55,.0026))
@S(6,8)
def _(w):
    r,s=suns(w,[(0,'#1c62d0'),(.24,'#2a92e4'),(.44,'#30bce0'),(.62,'#4adcc8'),(1,'#8af0cc')],(.08,.30),(.496,.120,.0315),((.300,.145,.055,.05),(.245,.165,.045,-.05),(.455,.205,.110,-.12),(.420,.285,.080,-.1),(.565,.125,.050,.05),(.655,.115,.055,-.05),(.80,.140,.030,.05),(.945,.190,.065,-.05),(.965,.120,.05,.05),(.17,.12,.035,.05)),'#0c2a44',3,sc=('#fff6c0','#ffe07a','#ffc45a'));return r,s,dict(wear=.06,edge=.55,grime=.03)
@S(6,9)
def _(w):
    r,s=flat2(w,'#140c26','#2a1c48',9,3,.36,.3);r,s=webs(w,r,s,'#cfc0e8',.105,5,(.500,.126,.080),wd=.0009,al=.72,small=.84);r,s=pl(w,r,s,lambda a:(a.mat(.22,0,.9),spider(a,.500,.126,.0205,'#8a2aff','#f0c8ff',.7,'#0c0418')));return r,s,dict(rim=('#9a7ae0',.4,.0025),rimg=.1)
def rhomb2(x,y):
    """gold rhombs in a red lattice"""
    X,Y=abs(x),abs(y);m=X+Y;n=24-m
    if m==11: return 'r'
    if m in (4,5): return 'y'
    if m==0: return 'r'
    if m==1: return 'y'
    if m==7 and min(X,Y)==0: return 'y'
    if n<=1: return 'y'
    if n==3 and min(X,Y)>0: return 'r'
    return None
@S(6,10)
def _(w): r,s=emb(w,'#15110f',dict(r='#d0241a',y='#f2b81e'),.0050,24,rhomb2,off=(5,2),ln=.22);return r,s,dict(wear=0,edge=.2,grime=.05)
@S(6,11)
def _(w): r,s=marb(w,[(0,'#0a4a38'),(.3,'#14785a'),(.6,'#27a47c'),(.85,'#62d0a6'),(1,'#a4ecd0')],'#d8fff0',7,5.,.045,vme=0);return r,s,dict(wear=.05,edge=.6,grime=.03)
@S(6,12)
def _(w): r,s=facet(w,12.5,7,['#7a26c8','#b86af0','#f4d0ec','#5a14a0','#e8a0e8','#9a40e0','#ffffff'],'#fff0ff',rot(w.p,24,1,1.3,1.1),gl=.22,cut=5,cl=.28,lw=.022);return r,s,dict(rim=('#f0c8ff',.35,.0025),rimg=.1,edge=.6)
# ================================================================ 7 Сарана
@S(7,1)
def _(w):
    r=camo(w,['#17586e','#101f4a','#2a8a94','#0a1230'],8,5,shares=(.44,.18,.16),wp=.05,o=4,g=.5)*(.78+.44*nz(w,34,5))[:,None]
    def d(a): a.fill('E .405 .10 .075 .06','#060c1e',.75,blur=.014);a.mat(.32,.05,.05);demon(a,.405,.1015,.0515)
    r,s=pl(w,r,np.tile(V3f(.38,.2,0),(w.N,1)),d);return r,s,dict(wear=.24,rim=('#5ac8d8',.3,.0035),rimg=0)
@S(7,2)
def _(w): r,s=scal(w,[(0,'#6a6a0c'),(.35,'#a4a018'),(.7,'#dcd030'),(1,'#fcf48a')],48,3,(.405,.093,.027),'#100f04',.6,md='#e8dc4a');return r,s,dict(rim=('#fff48a',.3,.003),rimg=0)
@S(7,3)
def _(w): r,s,o=goldorn(w,.062,5);o['rim']=('#ffeaa0',.35,.0035);return r,s,o
@S(7,4)
def _(w):
    C=dict(b='#4a10b0',l='#9a40ff',h='#f4d8ff');r,s=flat2(w,'#0a0614','#1c0e38',12,3,.32,.3);t=np.exp(-(((w.u-.555)/.06)**2+((w.v-.075)/.045)**2));r=mix(r,hx('#ecd0ff')[None],t*.85).astype(np.float32);s[:,2]=np.maximum(s[:,2],t*.6);rg=np.random.default_rng(7);P=pds(w,.052,7,.0)
    r,s=pl(w,r,s,lambda a:(a.mat(.28,0,.6),[mane(a,x,y,.080*rg.uniform(.8,1.2),.036*rg.uniform(.8,1.2),rg.uniform(-16,16)+(0 if rg.random()<.65 else 165),int(rg.integers(5,8)),C,i) for i,(x,y) in enumerate(P)]),3000);return r,s,dict(rim=('#c07aff',.6,.0036))
@S(7,5)
def _(w): r,s=flat2(w,'#efe6d2','#fdf8ea',18,3,.4,0);r,s=flow(w,r,s,[('#ff7a4a','#d0361a',('#ffd84a','#b8560e')),('#f8603a','#b8241a',('#ffe07a','#c8641a')),('#ff9a5a','#e0541a',('#ffe27a','#a8480e'))],.074,4,(('#2f8a3a','#8ad06a'),('#4a9a3a','#a8dc7a')),.50,out='#7a1a0c',buds=['#f06a4a']);return r,s,dict(wear=.06,edge=.4,grime=.04)
@S(7,6)
def _(w):
    r,s=flat2(w,'#17141f','#231d2c',20,3,.3,.0);C=['#8a4af0','#20d0c0','#ff9a1e','#f0307a','#17141f','#8a4af0','#ff9a1e','#20d0c0','#f0307a'];r,s=spls(w,r,s,C,.048,4,(.62,1.05),.0,(),dots=0);r,s=spls(w,r,s,C[::-1],.040,9,(.38,.80),.4,((.41,.092,.045),),dots=300);r,s=pl(w,r,s,lambda a:(a.fill('E .41 .094 .070 .052','#17101c',.75,blur=.010),a.mat(.24,.85,0),crown(a,.41,.0935,.0465)));return r,s,dict(edge=.4,wear=.08)
@S(7,7)
def _(w): r,s=baro(w,'#0d0d10','#1d1e23','#dfe2e8','#ffffff',.062,7,.60,sh='#000000',me=.75,ro=.24,bme=.3);return r,s,dict(rim=('#f0f2f8',.35,.0032),rimg=0,edge=.35)
@S(7,8)
def _(w): r,s=zap(w,'#0a0918','#1e1c40','#e8b030','#fffdf0','#ffe07a',[(.19,.06,.25,.145),(.36,.145,.46,.12),(.44,.12,.57,.145),(.51,.11,.575,.05),(.20,.18,.205,.30),(.39,.30,.42,.40),(.43,.37,.39,.50)],3,.0030,0,cr=.10,br=.6);return r,s,dict(rim=('#ffe07a',.5,.0036))
@S(7,9)
def _(w):
    r,s=suns(w,[(0,'#e832b0'),(.22,'#f44aa0'),(.38,'#ff6e84'),(.55,'#ff9450'),(.78,'#ffb03e'),(1,'#ffbe44')],(.04,.40),(.407,.088,.0400),((.200,.075,.075,.05),(.470,.080,.070,.05),(.565,.080,.070,-.05),(.200,.215,.075,-.05),(.205,.260,.045,.05),(.395,.330,.095,-.08),(.415,.420,.075,.06),(.26,.105,.04,-.05),(.525,.115,.035,.05)),'#3a0c4a',3);return r,s,dict(rim=('#ffd0f0',.25,.0034),rimg=0)
@S(7,10)
def _(w): r,s=zap(w,'#06182e','#0e3a5e','#28c0f8','#ffffff','#a8f0ff',[(.30,.045,.27,.15),(.33,.05,.46,.09),(.44,.08,.50,.15),(.575,.05,.52,.15),(.20,.18,.205,.30),(.38,.30,.42,.40),(.38,.44,.44,.42)],3,.0026,0,cr=.16);return r,s,dict(rim=('#6ae0ff',.55,.0036))
@S(7,11)
def _(w): r,s=digi(w,['#eceef1','#8a9099','#c6cad0','#4c525c'],6,9,(.28,.24,.12),.0145);return r,s,dict(wear=.18,edge=.6)
@S(7,12)
def _(w):
    r,s=bands(w,[(.000,.042,'#17171b'),(.048,.056,'#17171b'),(.066,.100,'#e8481a'),(.106,.114,'#17171b')],.170,-.62,'#f6cc1a',5);X,Y,q=.407,.0945,.0500
    def d(a,fx): a.mat(.24,0,0);a.fill(f'O {X} {Y} {q}','#17171b');a.fill(f'O {X} {Y} {q*.915}','#fbfbfc');txtc(a,'9',X,Y,.056,'#17171b',fx)
    r,s=twoside(w,r,s,d,3000);return r,s,dict(wear=.14,edge=.55)
# ================================================================ 8 Обріз
@S(8,1)
def _(w):
    r,s=flat2(w,'#130c08','#281a10',14,3,.32,.4);r,s=drag(w,r,s,[(.555,.080),(.515,.092),(.465,.078),(.41,.060),(.35,.066),(.29,.080),(.23,.070),(.17,.058),(.10,.072),(.05,.066)],.0170,.0080,GOLD,(.625,.090,.050,4,-1),auto=(.062,.052,.026,5),gl=.2,n=190,row=.6);return r,s,dict(rim=('#ffc83a',.5,.0036),rimg=.1)
@S(8,2)
def _(w): r,s,o=goldorn(w,.062,7);o['rim']=('#ffeaa0',.35,.0036);return r,s,o
@S(8,3)
def _(w):
    n=nz(w,8,3);r=mix(hx('#2a1d0e')[None],hx('#5c4122')[None],ss(.25,.75,n)).astype(np.float32);k=fbm(w.p,40,7,4);r*=(.8+.4*k)[:,None];s=np.stack([.34+.2*(k-.5),np.full(w.N,.7),np.zeros(w.N)],1).astype(np.float32);rg=np.random.default_rng(4);P=pds(w,.046,4,.0,avoid=((.635,.092,.055),))
    def d(a):
        a.mat(.3,.75,0)
        for x,y in P: q=.0085*rg.uniform(.6,1.25);a.fill(f'O {x} {y} {q*2.1}','#c89a58',.42,blur=q*.7);a.fill(f'O {x} {y} {q*.62}','#f0d09a',.95,blur=q*.12)
        a.fill('E .635 .092 .068 .052','#120a05',.85,blur=.010);a.mat(.4,0,0);skull(a,.635,.0905,.0425,'#fffaf0','#e8dcc2','#22130a')
    r,s=pl(w,r,s,d);return r,s,dict(wear=.4,rim=('#d8a860',.25,.0034),rimg=0)
@S(8,4)
def _(w): r,s=baro(w,'#5e0c14','#981824','#dca628','#fff2b8',.060,6,.60,sh='#2a0408');return r,s,dict(rim=('#ffd05a',.4,.0034),rimg=0,edge=.35)
@S(8,5)
def _(w): r,s,t=fire(w,9,'#140a06',5.,(('#6a1a06',.24),('#d8480c',.34),('#ff8a14',.48),('#ffc02e',.70),('#fff0a8',.95)),lift=1.12);return r,s,dict(rim=('#ffb03a',.4,.0036))
@S(8,6)
def _(w): r,s=flat2(w,'#161c36','#2a3458',11,3,.36,.1);r,s=saks(w,r,s,.054,4,[('#ffd0e2','#e8609a'),('#ffe4ee','#f07aa8'),('#ffb0cc','#d8427e')],.52,(),pet='#ff9ac0',small=.9);return r,s,dict(wear=.08,edge=.45,grime=.04)
@S(8,7)
def _(w): r,s=zap(w,'#040d06','#0c2c12','#3aff2a','#ffffff','#c8ffb0',[(.01,.055,.13,.095),(.08,.06,.20,.10),(.27,.06,.40,.10),(.30,.10,.42,.06),(.20,.12,.34,.135),(.47,.11,.60,.10),(.55,.06,.72,.10),(.74,.08,.82,.12),(.90,.23,.96,.27),(.93,.20,.93,.29)],3,.0040,1,cr=.3);return r,s,dict(rim=('#7aff5a',.55,.0036))
@S(8,8)
def _(w): r,s=zap(w,'#0a0716','#1c1238','#8a3aff','#ffffff','#d8b0ff',[(.10,.05,.20,.10),(.17,.10,.24,.14),(.31,.05,.36,.14),(.50,.05,.54,.13),(.48,.12,.60,.06),(.62,.06,.70,.12),(.76,.07,.80,.13),(.90,.22,.97,.27)],3,.0022,0,cr=.14,br=.6);return r,s,dict(rim=('#a86aff',.6,.0036))
def rhomb3(x,y):
    """white linen, red rhombs one inside the other and zigzags"""
    X,Y=abs(x),abs(y);m=X+Y;n=20-m
    if m in (9,10): return 'r'
    if m in (6,): return 'r'
    if m<=2 and m!=1: return 'r'
    if m==12: return 'r'
    if n<=1: return 'r'
    if n in (4,): return 'r'
    return None
@S(8,9)
def _(w): r,s=emb(w,'#f5f0e6',dict(r='#d01824'),.0056,20,rhomb3,off=(0,8));return r,s,dict(wear=0,edge=.25,grime=.05)
@S(8,10)
def _(w): r,s=facet(w,12,9,['#e08a14','#f8d02a','#a8480e','#fff0c0','#c8641a','#7a3410','#ffb838'],'#fff4d0',rot(w.p,24,1,1.3,1.1),gl=.1,cut=5,cl=.26,lw=.020);return r,s,dict(rim=('#ffe8a0',.3,.0034),rimg=0,edge=.6)
@S(8,11)
def _(w): r,s=marb(w,[(0,'#07080a'),(.4,'#101216'),(.75,'#1e2127'),(1,'#33373f')],'#d8a640',5,4.5,.060,vf=4.5,thin=1.15);return r,s,dict(wear=.05,edge=.5,grime=.03,rim=('#c89a4a',.2,.0034),rimg=0)
@S(8,12)
def _(w):
    r,s=suns(w,[(0,'#a820b0'),(.28,'#c42aa8'),(.45,'#ee4680'),(.62,'#ff7a5a'),(.80,'#ffac40'),(1,'#ffcc3a')],(.045,.24),(.634,.088,.0330),((.235,.098,.040,.05),(.385,.095,.045,-.05),(.31,.112,.028,.05),(.545,.090,.042,.05),(.50,.105,.030,-.05),(.70,.100,.036,.05),(.775,.095,.045,-.05),(.93,.235,.05,.05)),'#2a0c3e',3);return r,s,dict(rim=('#ffc0f0',.25,.0034),rimg=0)
# ================================================================ 9 Жало
@S(9,1)
def _(w): r,s=honey(w,.0335,('#1a0f06','#3a210a','#a86a0c','#eab030'),'#2a1808',4,.62,.10);return r,s,dict(rim=('#ffd86a',.35,.006),rimg=0)
@S(9,2)
def _(w): r,t=tigers(w,4,'#e8bc14','#ffd83a','#14130c',f=15.5,deg=58,sh=.48);return r,np.tile(V3f(.34,.1,0),(w.N,1)),dict(wear=.18,rim=('#ffe87a',.3,.006),rimg=0)
@S(9,3)
def _(w):
    r,s=flat2(w,'#140a08','#2c1410',14,3,.32,.35);r,s=drag(w,r,s,[(.585,.145),(.545,.100),(.50,.080),(.455,.110),(.44,.165),(.49,.200),(.50,.235)],.030,.014,RED,(.665,.135,.082,4,-1),auto=(.085,.085,.045,6),gl=.35,fc=FIREP,row=.6);return r,s,dict(rim=('#ff6a2a',.5,.006))
@S(9,4)
def _(w):
    r,s=flat2(w,'#17171c','#232329',20,3,.3,.0);C=['#18c8f0','#a8f01e','#f02ae0','#17171c','#18c8f0','#a8f01e','#f02ae0'];r,s=spls(w,r,s,C,.072,4,(.60,1.0),.0,(),dots=0);r,s=spls(w,r,s,C[::-1],.060,9,(.35,.75),.4,((.67,.145,.065),),dots=300);r,s=pl(w,r,s,lambda a:(a.mat(.28,0,.5),smile(a,.670,.148,.068,'#28d8ff','#0c1c30')));return r,s,dict(edge=.4,wear=.08)
@S(9,5)
def _(w):
    r=camo(w,['#125040','#08201c','#1f8064','#05120f'],6.,7,shares=(.42,.18,.14),wp=.07,o=5,g=.55)*(.70+.55*nz(w,12,5))[:,None]
    def d(a): a.fill('O .667 .145 .095','#030c0a',.75,blur=.018);a.fill('O .667 .145 .07','#5affc0',.25,blur=.02);a.mat(.34,0,.25);skull(a,.667,.142,.074,'#f4fff8','#a8e8cc','#06231c')
    r,s=pl(w,r,np.tile(V3f(.36,.2,0),(w.N,1)),d);return r,s,dict(rim=('#5ae0b0',.4,.006),rimg=.1)
@S(9,6)
def _(w): r,s=flat2(w,'#17133a','#2a2258',12,3,.38,.1);r,s=flow(w,r,s,[('#ff8ac0','#d83a80',('#ffe07a','#c8641a')),('#ffd84a','#e89a14',('#fff4c0','#b8560e')),('#ff9ad0','#e0508c',('#ffe27a','#a8480e')),('#ffe27a','#f0a81e',('#ffd0a0','#a8480e'))],.084,4,(('#2a9a6a','#8ae0b0'),('#1f7a5a','#6ac89a')),.48,out='#4a1030',buds=['#ff9ad0','#ffd84a']);return r,s,dict(wear=.08,edge=.45)
@S(9,7)
def _(w): r,s=cir(w,'#06120a','#0e2614',[('#2ae04a','#d0ffc8',.050),('#7af02a','#f0ffd0',.070)],5,.021,.0032,me=.3,hz=.6,gl=.85);return r,s,dict(rim=('#5aff7a',.5,.006))
@S(9,8)
def _(w):
    p=warp(w.p,5,.12,3);n=fbm(p,5.,4,5,.55);t=eq(n);r=ramp(t,[(0,'#1c0505'),(.36,'#5e0f0b'),(.66,'#b02614'),(.88,'#e84c1a'),(.97,'#ff8a34'),(1,'#ffc070')])*(.52+.78*fbm(p+3,9,8,4))[:,None];v=vor(w.p,60,9);st=(v[:,2]<.35)*np.clip(1-v[:,0]/(.05+.12*v[:,3]**4),0,1);r=mix(np.clip(r,0,1),V3f(1,.95,.9)[None],st);s=np.stack([np.full(w.N,.24),np.full(w.N,.25),np.clip(st*.8+ss(.8,1,t)*.4,0,1)],1);r,s=pl(w,r.astype(np.float32),s.astype(np.float32),lambda a:(a.fill('O .665 .145 .07','#3a0808',.55,blur=.02),a.mat(.25,0,.5),planet(a,.665,.145,.044,('#ffe0a0','#f0602a','#6a1210'),'#ffe8d0',-20,2.05,'#ff8a4a')));return r,s,dict(rim=('#ff9a5a',.45,.006),rimg=.1)
@S(9,9)
def _(w): n=nz(w,6,3,3);r=rainbow(.44+w.u*1.10+w.v*1.20+.05*(n-.5));return (r*.94+.03).astype(np.float32),np.tile(V3f(.17,.6,0),(w.N,1)),dict(wear=.05,edge=.7,grime=.02)
@S(9,10)
def _(w): r,s=baro(w,'#121a34','#232e54','#e4e8f0','#ffffff',.088,7,.60,sh='#060a18',me=.4,ro=.28,bme=.3,avoid=((.667,.140,.070),),extra=lambda a:(a.fill('O .667 .145 .095','#0c1228',.85,blur=.016),a.mat(.22,.9,0),emblem(a,.667,.145,.072)));return r,s,dict(rim=('#f0f4ff',.35,.006),rimg=0,edge=.35)
@S(9,11)
def _(w):
    n=nz(w,9,3);r=mix(hx('#3f8ad8')[None],hx('#b4dbf8')[None],ss(.25,.72,n)).astype(np.float32);rg=np.random.default_rng(4);P=pds(w,.050,4,.0);G=pds(w,.10,7,.0)
    def d(a):
        a.mat(.28,0,.05)
        for x,y in P: q=.022*rg.uniform(.5,1.2);a.fill(f'O {x} {y} {q}','#ffffff',rg.uniform(.35,.8));a.line(f'O {x} {y} {q}',.0022,'#ffffff',.8)
        a.mat(.25,0,.15)
        for x,y in G: a.push(.0016,.0022);snow(a,x,y,.032,'#3a7ac0',.6,0);a.pop();snow(a,x,y,.032*rg.uniform(.9,1.1),'#ffffff',1,0)
        for _ in range(220):
            x,y=rg.random(),rg.random()*w.h
            if on(w,x,y)>-.004: a.fill(f'O {x} {y} {rg.uniform(.0015,.0045)}','#ffffff',.95)
    r,s=pl(w,r,np.tile(V3f(.22,.15,0),(w.N,1)),d,3000);return r,s,dict(wear=.05,edge=.75,grime=.02)
@S(9,12)
def _(w):
    r,t=tigers(w,6,'#f0f0ee','#ffffff','#141416',f=15.5,deg=56,sh=.47)
    def d(a): a.fill('O .670 .145 .098','#141416',.8,blur=.014);a.mat(.34,0,.04);tiger(a,.670,.145,.078)
    r,s=pl(w,r,np.tile(V3f(.30,.05,0),(w.N,1)),d);return r,s,dict(wear=.14,edge=.5)
