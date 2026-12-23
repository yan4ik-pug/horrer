from skins2 import *
def bl(w): return w.cls('P')
def rimk(c,k=.55,rw=.0035): return dict(rim=(c,k,rw))
def shell(w,d=.0): return None
def grain(w,s=0): return fbm(w.p*V3(1,9,4),42,s,4)
def H_(w,rgb,sf,c='#1a1a1d',ro=.5,me=.12,t='K'):
    m=w.cls(t);rgb[m]=hx(c)*(.75+.5*fbm(w.p[m],50,3,3)[:,None]);sf[m]=[ro,me,0];return rgb,sf
def steelb(w,s=0):
    """brushed steel"""
    n=fbm(w.p*V3(1.2,16,6),40,s,4);k=fbm(w.p,10,s+1,3);return hx('#9ea4ac')[None]*(.72+.42*n[:,None])*(.88+.24*k[:,None]),np.stack([.2+.2*n,np.full(w.N,.95),np.zeros(w.N)],1).astype(np.float32)
def cam2(w,cols,f,s,sh,px=0,st=(1,1.2,1.2),deg=0,wp=.04): c=camo(w,cols,f,s,st,deg,sh,px,wp);n=fbm(w.p,60,s,3);return c*(.88+.24*n[:,None]),np.tile(V3(.4,.12,0),(w.N,1)).astype(np.float32)
def bo(pc='PQ',ac=None,rim=None,**k): 
    d=dict(pc=pc,ac=ac,wear=.12,edge=.75,grime=.05,acm=.75,acr=.28);d.update(k)
    if rim: d['rim']=(rim,d.pop('rk',.5),d.pop('rw',.0035));d['rimk']=True
    return d
def galaxy(w,c=('#0a0628','#2a1488','#6a2ad8','#3a5af0','#e070ff'),f=5.5,s=0,star=1.):
    p=warp(w.p,5,.1,s);n=fbm(p,f,s+3,5,.55);k=fbm(p+3.3,f*1.4,s+8,4);rgb=ramp(eq(n)*.95,[(0,c[0]),(.35,c[1]),(.62,c[2]),(.82,c[3]),(1,c[4])])*(.55+.8*k[:,None]);v=vor(w.p,60,s+5);st=(v[:,2]<.35)*np.clip(1-v[:,0]/(.05+.12*v[:,3]**4),0,1)*star;v2=vor(w.p,130,s+6);st=np.maximum(st,(v2[:,2]<.4)*np.clip(1-v2[:,0]/.12,0,1)*.8*star);rgb=mix(rgb,V3(1,1,1)[None],st);return rgb.astype(np.float32),np.stack([np.full(w.N,.22),np.full(w.N,.3),np.clip(st+ss(.6,1,n)*.4,0,1)],1).astype(np.float32)
def storm(w,c0,c1,bc,g2,seed=1,n=5,f=9,wd=.0045,core='#ffffff'):
    k=fbm(w.p*V3(1,1.6,1.6),f,seed,4);rgb=mix(hx(c0)[None],hx(c1)[None],ss(.3,.72,k));sf=np.tile(V3(.26,.45,0),(w.N,1)).astype(np.float32);c,g=crk(w,8,seed+4,.012,.06,.07);m=ss(.44,.6,fbm(w.p,7,seed+9,2));rgb=rgb+(g*m)[:,None]*hx(bc)[None]*.45;rgb,sf=glowto(rgb,sf,c*m,g2,.7);x1=.57 if w.k=='kn4' else .48;yc=(.15,.12) if w.k=='kn4' else (.1,.1)
    def d(a):
        a.mat(.25,0,1.);rg=np.random.default_rng(seed)
        for i in range(n): y0=yc[0]+rg.uniform(-.05,.05);y1=yc[1]+rg.uniform(-.05,.05);a_=i/n*x1;bolt(a,a_,y0,a_+rg.uniform(.16,.3),y1,bc,core,wd,seed*10+i,.9,.2,1,g2=g2)
    return lay(w,rgb,sf,d)
def hon(w,s,c0,c1,ln,seed=0,lw=.09):
    """honeycomb over the side view"""
    x=w.u/s;y=w.v/s/.8660254;r=np.floor(y).astype(int);best=np.full(w.N,9.,np.float32);sec=np.full(w.N,9.,np.float32);idc=np.zeros(w.N)
    for dr in (-1,0,1):
        q=r+dr
        for dc in (-1,0,1): cx=np.floor(x-.5*(q%2))+dc+.5*(q%2)+.5;cy=(q+.5);d=np.hypot(x-cx,(y-cy)*.8660254);k=d<best;sec=np.where(k,best,np.minimum(sec,d));h=np.sin(cx*2*127.1+q*311.7+seed)*43758.5;idc=np.where(k,h-np.floor(h),idc);best=np.where(k,d,best)
    e=sec-best;C=mix(hx(c0)[None],hx(c1)[None],idc);return mix(hx(ln)[None],C,ss(lw*.5,lw,e)),idc,e
def digi(w,cols,s,f,sh,px): return cam2(w,cols,f,s,sh,px,wp=0)
def rainbow(t,a=1.): return ramp(t%1.,[(0,'#ff2a4a'),(.16,'#ff9a1e'),(.33,'#ffe62a'),(.5,'#3ae04a'),(.66,'#28c8f8'),(.82,'#5a4af8'),(.92,'#d02af0'),(1,'#ff2a4a')])
def facet(w,f,s,cols,ln,p=None,**k): rgb,d,v=shards(w,f,s,cols,p,ln,k.get('lw',.03),k.get('la',.75),k.get('vr',.2),k.get('cut',5),k.get('cl',.36));return rgb.astype(np.float32),np.stack([np.full(w.N,k.get('ro',.14)),np.full(w.N,k.get('me',.3)),np.clip(1-d/.03,0,1)*k.get('gl',.15)],1).astype(np.float32)
def filig(w,c,h,bg,seed=0,x1=.57):
    rgb,sf=base(w,bg,bg,20,3,.35,.6)
    def d(a):
        a.mat(.22,.95,0);rg=np.random.default_rng(seed);L=[]
        for i in range(17): L.append((.04+i*x1/17,.15+(-.035 if i%2 else .035)*(.4 if i<2 else 1),.036 if i>2 else .02,rg.uniform(0,360),1.1,1 if i%2 else -1,6,i))
        orn(a,L,c,h);a.line(f'M .02 .15 C .1 .2 .16 .1 .24 .15 C .32 .2 .4 .1 {x1} .15',.005,c)
    return lay(w,rgb,sf,d)
def fblade(w,seed=2,dk='#120a08',cols=('#5a1206','#d83a0c','#ff8a14','#ffc83a','#fff4b0'),up=.0,x1=.57,edge=None):
    """fire that rises from the cutting edge"""
    v=w.v;u=w.u;n=fbm(warp(w.p*V3(1,.55,1),9,.05,seed),13,seed+2,5,.55);lo=edge if edge is not None else .235;t=np.clip((v-(lo-.17))/.17,0,1)*1.15+(n-.5)*1.5-.12+up;rgb=ramp(t,[(0,dk),(.36,dk),(.44,cols[0]),(.56,cols[1]),(.7,cols[2]),(.86,cols[3]),(1.05,cols[4])]);g=ss(.45,.85,t);return rgb.astype(np.float32),np.stack([.36-.1*g,np.full(w.N,.2),g*.7],1).astype(np.float32)
KY=.15  # middle line of the bayonet's blade
def bay(w,rgb,sf,**k): return rgb,sf,bo(**k)
K_={}
def D(i,k):
    def f(g): K_[i]=(k,g);return g
    return f
@D(191,'kn2')
def _(w): r,s=galaxy(w,s=2);r,s=H_(w,r,s);return r,s,bo('PQK','#8a4af0','#a85aff',rk=.7)
@D(192,'kn4')
def _(w):
    n=torn(w,6,3,-30,(1,2.6,2));k=fbm(w.p,50,4,3);r=np.where((n<.5)[:,None],hx('#d42a18')*(.7+.6*k[:,None]),hx('#1a1718')*(.7+.6*k[:,None])).astype(np.float32);r[np.abs(n-.5)<.02]=hx('#5a0c08');return r,None,bo('PQ','#8a1a12','#ff4a2a',rk=.35)
def iri(w,a=.0,k=1.5): n=fbm(w.p,7,3,3);r=rainbow(w.u*k+w.v*1.6+.25*(n-.5)+a);return (r*.92+.05).astype(np.float32),np.tile(V3(.16,.85,0),(w.N,1)).astype(np.float32)
@D(193,'kn1')
def _(w): r,s=iri(w);return r,s,bo('PQ',None)
ICEC=['#1e6fd0','#5ab4f4','#a6e0ff','#1650a0','#dff5ff','#3a92e4','#7cc8fa']
@D(194,'kn4')
def _(w): r,s=facet(w,9,3,ICEC,'#f0fbff',rot(w.p,20,1,.62,1),gl=.35);m=w.cls('K');r[m]=mix(hx('#0d1826')[None],r[m]*.8,ss(.45,.6,fbm(w.p[m],16,4,3)));return r,s,bo('PQK','#4aa8ec','#8ad8ff',rk=.4)
GDR=dict(GOLD)
@D(195,'kn2')
def _(w):
    r,s=gold(w,3,'#7a4a08','#e0a026','#ffe9a0');n=fbm(w.p,12,4,4);r=mix(r,hx('#1c1408')[None],ss(.5,.7,n)*.8);
    def d(a): a.mat(.24,.9,0);serp(a,[(.40,.10),(.33,.055),(.27,.09),(.20,.11),(.13,.175),(.075,.25),(.03,.31)][::1],.034,.006,GOLD,spikes=-1,n=110);dhead(a,.385,.10,.062,GOLD,-12)
    r,s=lay(w,r,s,d);r,s=H_(w,r,s);return r,s,bo('PQK','#d9a026','#ffcf4a',rk=.6,rimg=0)
@D(196,'kn4')
def _(w): r,s=storm(w,'#0a1a06','#4ab012','#7aff1a','#d0ff7a',3,6,9,.004,'#f4ffd0');return r,s,bo('PQ','#5ac81a','#8aff2a',rk=.6)
@D(197,'kn4')
def _(w): r,s=fblade(w,2);return r,s,bo('PQ','#c8480e','#ff7a1e',rk=.55)
@D(198,'kn2')
def _(w): r,s=facet(w,9,5,['#7cb8ea','#cfeaff','#f4fbff','#4a8ed0','#a6d6f8','#2f6cb4'],'#ffffff',rot(w.p,-30,1,.7,1),me=.2);return r,s,bo('PQK','#bfe4fb','#e0f6ff',rk=.4,acm=.9,acr=.18,rimg=.1)
@D(199,'kn4')
def _(w):
    r,s=base(w,'#141310','#26231c',20,3,.35,.5)
    def d(a): a.mat(.24,.9,0);c='#e8b024';a.line('M .57 .218 L .30 .226 C .18 .224 .09 .19 .02 .15 M .57 .083 L .53 .083 M .21 .085 C .14 .10 .08 .125 .02 .148',.009,c);crown(a,.36,.155,.05,0,c,True)
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#dca322','#ffc93a',rk=.5,rimg=0)
@D(200,'kn4')
def _(w):
    n=torn(w,5,7,-35,(1,2.2,2));m=torn(w,6.5,17,-28,(1,2.4,2));r=np.where((n<.4)[:,None],hx('#d8261c'),np.where((m<.4)[:,None],hx('#eceaea'),hx('#1b1a1d')));k=fbm(w.p,50,4,3);return (r*(.84+.3*k[:,None])).astype(np.float32),None,bo('PQK','#c42018',None)
FOR=['#6b7440','#28331f','#b09a5e','#3f2f1e']
@D(201,'kn2')
def _(w): r,s=cam2(w,FOR,8,3,(.42,.24,.14));return r,s,bo('PQK','#b8a26a',None,acm=.5)
@D(202,'kn4')
def _(w): r,s=storm(w,'#25085a','#7a2ae0','#a04aff','#d8a8ff',5,6);return r,s,bo('PQ','#7a2ae0','#b85aff',rk=.6)
@D(203,'kn4')
def _(w): r,s=cam2(w,['#e82ab8','#16141f','#28d0ea','#8a1a7a'],9,4,(.36,.3,.12),st=(1,1.6,1.4),deg=-20);return r,s,bo('PQK','#28c8e4',None)
@D(204,'kn4')
def _(w): r=rainbow(1.0-w.u*1.75+w.v*.5+.02)*.95;return r.astype(np.float32),np.tile(V3(.16,.8,0),(w.N,1)).astype(np.float32),bo('PQ','#e88a1e','#4a9aff',rk=.4)
@D(205,'kn4')
def _(w): r,s=filig(w,'#d4d8de','#ffffff','#17181b',3);return r,s,bo('PQ','#b8bcc4','#d8dce4',rk=.5,rimg=0,acm=.95)
@D(206,'kn4')
def _(w):
    n=torn(w,7,3,-15,(1,3,2));k=fbm(w.p,50,4,3);r=np.where((n<.42)[:,None],hx('#b81a14')*(.7+.6*k[:,None]),hx('#1a1214')*(.7+.6*k[:,None])).astype(np.float32);s=np.tile(V3(.36,.2,0),(w.N,1))
    def d(a): beast(a,.19,.152,.078,0,1)
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#9a1812','#ff3a2a',rk=.5)
@D(207,'kn2')
def _(w):
    r,s=gold(w,3,'#7a4a08','#e0a026','#ffe9a0')
    def d(a):
        engr(a,lambda a,c,h:[a.line(f'M .43 {.04+i*.03} C .3 {.03+i*.03} .16 {.08+i*.03} .05 {.26+i*.012}',.004,c) for i in range(5)]);a.mat(.24,.9,0)
        P=spl([(.50,.03),(.62,.07),(.75,.125),(.85,.19)],9)
        for i,(x,y) in enumerate(P[:9]):
            for sg in (-1,1): leaf(a,x,y,.06,.45+sg*.75,'#e2ac2a','#fff0b0',.32)
        a.line(poly(P,False),.006,'#e2ac2a')
    r0=r.copy();r,s=H_(w,r,s);r,s=lay(w,r,s,d);return r,s,bo('PQK','#d9a026','#ffcf4a',rk=.45,rimg=0)
@D(208,'kn4')
def _(w): r,s=facet(w,8,3,['#d8dce2','#8a9099','#f4f6f9','#5c6169','#b4b9c2','#2e3137'],'#ffffff',rot(w.p,25,1,.62,1),me=.9,ro=.2,lw=.02,gl=0);m=w.cls('K');r[m]*=.55;return r,s,bo('PQK','#a8adb6',None,acm=.95)
@D(209,'kn4')
def _(w):
    r,s=storm(w,'#142a06','#6ac818','#a0ff2a','#e8ffa0',7,5,9,.0035,'#fbffe0')
    def d(a): a.mat(.35,0,.5);a.fill('O .33 .153 .054','#11180a');a.line('O .33 .153 .052',.005,'#d6f02a');radi(a,.33,.153,.045,'#d6f02a')
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#6ac81a','#a0ff2a',rk=.6)
@D(210,'kn4')
def _(w): r,s=storm(w,'#0c2c6a','#2a7ae0','#5ab8ff','#d0f0ff',4,6);m=w.cls('K');r[m]=mix(hx('#0c1626')[None],r[m],ss(.42,.62,fbm(w.p[m],14,4,3)));return r,s,bo('PQK','#3a8ae8','#7ac8ff',rk=.55)
@D(211,'kn4')
def _(w): r,s=facet(w,9,8,['#8a120e','#d8301e','#ff6a48','#4a0808','#f04a30','#b01e14'],'#ffc8b0',rot(w.p,20,1,.6,1),gl=.3);n=fbm(w.p,8,3,3);r=mix(r,hx('#180808')[None],ss(.5,.66,n)*.85);return r,s,bo('PQ','#a81e14','#ff5a3a',rk=.45)
@D(212,'kn4')
def _(w):
    n=fbm(w.p,9,3,5);r=mix(hx('#d9d5d0')[None],hx('#fbfaf8')[None],ss(.3,.6,n)).astype(np.float32);s=np.tile(V3(.2,.05,0),(w.N,1)).astype(np.float32);c,g=crk(w,6.5,5,.035,.07,.09);c2,_=crk(w,13,9,.016,.05,.06);t=np.maximum(c,c2*.7);r=mix(r,hx('#c99a4a')[None],np.clip(g*.35,0,1));r=mix(r,hx('#d9a126')[None],t);s[:,1]=np.maximum(s[:,1],t*.9);m=w.cls('K');q,_2=cam2(w,['#e6e4e0','#8c8a88','#2c2b2d'],9,4,(.4,.2));r[m]=q[m];s[m]=[.4,.1,0];return r,s,bo('PQK','#d0d2d6',None,acm=.9)
@D(213,'kn4')
def _(w): r,s=storm(w,'#1c0a5a','#8a2af0','#5a7aff','#e0b8ff',9,6);return r,s,bo('PQ','#6a2ae0','#9a6aff',rk=.6)
@D(214,'kn4')
def _(w): c,i,e=hon(w,.042,'#141210','#efb428','#0c0a08',3,.1);g=i>.52;c=np.where((g&(e>.09))[:,None],mix(hx('#d8941a')[None],hx('#ffd24a')[None],np.clip((i-.52)*2,0,1)),np.where((e>.09)[:,None],hx('#1d1a16')[None],hx('#0a0908')[None])).astype(np.float32);return c,np.stack([np.where(g,.24,.45),np.where(g,.85,.2),np.zeros(w.N)],1).astype(np.float32),bo('PQ','#e0a624','#ffc83a',rk=.45,rimg=0)
@D(215,'kn4')
def _(w):
    r,s=storm(w,'#23064a','#7a1ad0','#b04aff','#f0c0ff',6,3,9,.003)
    def d(a):
        a.mat(.25,0,1.)
        for x,q in ((.45,.036),(.30,.036),(.165,.03)):
            P=f'M {x-q} {KY-q} L {x+q} {KY+q} M {x+q} {KY-q} L {x-q} {KY+q}';a.line(P,.022,'#e04aff',.45,blur=.008);a.line(P,.0115,'#f07aff');a.line(P,.005,'#fff')
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#8a2ae0','#c85aff',rk=.6)
DES=['#d9b98a','#8f6c46','#4c3826','#efdcb6']
@D(216,'kn4')
def _(w): r,s=cam2(w,DES,9,4,(.34,.2,.14));return r,s,bo('PQK','#b89a6c',None,acm=.6)
@D(217,'kn2')
def _(w):
    r,s=base(w,'#16120c','#2c2316',14,3,.35,.5)
    def d(a): a.mat(.24,.9,0);serp(a,[(.44,.17),(.38,.13),(.33,.07),(.25,.075),(.20,.12),(.13,.16),(.08,.235),(.025,.32)],.036,.007,GOLD,spikes=-1,n=130);dhead(a,.375,.085,.062,GOLD,-14)
    r,s=lay(w,r,s,d);r,s=H_(w,r,s);return r,s,bo('PQK','#e0a624','#ffcf4a',rk=.65,rimg=0)
@D(218,'kn4')
def _(w): r,s=digi(w,['#2f7ad8','#132a5c','#8ed0ff','#0a1630'],4,12,(.34,.22,.16),.0125);return r,s,bo('PQK','#4a98e4',None)
@D(219,'kn4')
def _(w): n=torn(w,6,13,-42,(1,2.4,2));k=fbm(w.p,50,4,3);r=np.where((n<.46)[:,None],hx('#d8281e')*(.75+.5*k[:,None]),hx('#1c1517')*(.75+.5*k[:,None])).astype(np.float32);v=vor(w.p,34,5);r=r*(.8+.4*v[:,3:4]);return r.astype(np.float32),None,bo('PQK','#a81e16','#ff4a3a',rk=.3)
@D(220,'kn4')
def _(w):
    r,s=base(w,'#0a1c3a','#144a8a',14,3,.3,.4)
    def d(a): a.mat(.25,0,1.);circ(a,3,(.03,.085,.57,.225),34,'#2aa8ff','#b8ecff',.0028,.016)
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#2a8ae0','#5ac0ff',rk=.6)
@D(221,'kn4')
def _(w): r,s=facet(w,8,6,['#1fa06a','#5fe0a8','#0f6a48','#a8ffd8','#2ec888','#0a4430'],'#d8fff0',rot(w.p,22,1,.6,1),gl=.2);m=w.cls('K');r[m]*=.55;return r,s,bo('PQK','#2ab07a','#8affd0',rk=.35)
@D(222,'kn4')
def _(w): r,t=tigers(w,5,'#f09a18','#ffc64a',f=8.5,deg=62,sh=.46);return r,np.tile(V3(.34,.2,0),(w.N,1)).astype(np.float32),bo('PQK','#c8861a',None)
@D(223,'kn4')
def _(w):
    r,s=galaxy(w,('#0c0524','#3a1290','#8a2ae8','#4a6af8','#f0b0ff'),6.5,7)
    def d(a): a.mat(.25,0,1.);bolt(a,.05,.15,.55,.14,'#a05aff','#ffffff',.0035,4,.9,.16,1,g2='#d8b0ff');bolt(a,.2,.19,.5,.1,'#6a7aff','#ffffff',.0028,5,.9,.2,1,g2='#b8c8ff')
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#5a3ae0','#8a7aff',rk=.6)
@D(224,'kn4')
def _(w): r,s=steelb(w,3);q=warp(w.p*V3(1,2.2,1),9,.06,5);l=np.abs(((fbm(q,6,8,3)*14)%1)-.5)*2;r=r*(.72+.4*ss(.2,.8,l))[:,None];m=w.cls('K');r[m]=r[m]*.62;return r.astype(np.float32),s,bo('PQK','#8d939c',None,acm=.95,edge=.9)
@D(225,'kn4')
def _(w):
    n=fbm(w.p,20,3,4);r=(hx('#dcd8d6')[None]*(.86+.24*n[:,None])).astype(np.float32);s=np.tile(V3(.32,.25,0),(w.N,1)).astype(np.float32)
    def d(a):
        a.mat(.12,0,0);rg=np.random.default_rng(5)
        for x,y,q,i,k in ((.12,.16,.03,1,0),(.27,.12,.036,2,2),(.42,.17,.04,3,2),(.52,.10,.03,4,3),(.34,.2,.022,5,0),(.2,.19,.02,6,0),(.66,.13,.024,7,2),(.78,.18,.028,8,1),(.9,.15,.024,9,1)): splash(a,x,y,q,'#a30d10',i,k);splash(a,x+.004,y+.003,q*.6,'#d8201e',i+20,0)
        for _ in range(90): a.fill(f'O {rg.random()} {rg.uniform(.06,.25)} {rg.uniform(.0008,.004)}','#b01014')
    r,s=lay(w,r,s,d);return r,s,bo('PQK','#b0b2b8',None,acm=.9)
@D(226,'kn4')
def _(w):
    x=np.floor(w.u/.0075).astype(int);y=np.floor(w.v/.0075).astype(int);t=((x+y)%4<2);f=np.where(t,(w.u/.0075)%1,(w.v/.0075)%1);r=(hx('#2a2b30')[None]*(np.where(t,.7,1.25)*(.75+.5*np.sin(f*np.pi)))[:,None]).astype(np.float32);s=np.tile(V3(.22,.4,0),(w.N,1)).astype(np.float32);e=ss(.205,.212,w.v+.10*np.clip(.2-w.u,0,1)**1.*1.9+ .012*np.sin(w.u*26))
    r=mix(r,(hx('#d2201a')[None]*(.8+.4*fbm(w.p,30,3,3)[:,None])),e*w.cls('P')).astype(np.float32);return r,s,bo('PQ','#a81a14','#ff3a2a',rk=.35)
@D(227,'kn2')
def _(w): r,s=fblade(w,4,edge=.16+.34*np.clip(.36-w.u,0,1)**1.5*2.1);r,s=H_(w,r,s);return r,s,bo('PQK','#e8480e','#ff7a1e',rk=.7)
@D(228,'kn4')
def _(w):
    t=np.clip(1.15-w.u*1.9+(w.v-.15)*1.5,0,1);r=ramp(t,[(0,'#4a1ab0'),(.45,'#8a2ae8'),(.7,'#2a7ae8'),(1,'#28e0f0')])*(.6+.6*fbm(w.p,10,3,3)[:,None]);s=np.tile(V3(.26,.4,0),(w.N,1)).astype(np.float32)
    def d(a): a.mat(.25,0,1.);circ(a,5,(.04,.09,.56,.22),20,'#ff4af0','#ffd0ff',.0026,.018);circ(a,8,(.04,.09,.4,.22),12,'#28e0ff','#d8fbff',.0026,.018)
    r,s=lay(w,r.astype(np.float32),s,d);return r,s,bo('PQ','#a82ae8','#d86aff',rk=.6)
@D(229,'kn2')
def _(w):
    n=fbm(w.p,10,3,4);r=mix(hx('#0a2a5a')[None],hx('#3aa0e8')[None],ss(.3,.75,n)).astype(np.float32);s=np.tile(V3(.26,.3,.15),(w.N,1)).astype(np.float32);c,g=crk(w,9,5,.02,.06,.07);r,s=glowto(r,s,c*.8,'#a8e8ff',.8)
    def d(a): a.mat(.26,.2,.5);serp(a,[(.40,.10),(.33,.055),(.27,.09),(.20,.11),(.13,.175),(.075,.25),(.03,.31)],.034,.006,BLUE,spikes=-1,n=110);dhead(a,.385,.10,.062,BLUE,-12)
    r,s=lay(w,r,s,d);return r,s,bo('PQK','#6ad0ff','#a8ecff',rk=.6,acg=.35)
@D(230,'kn4')
def _(w): r,s=lava(w,7,5,wd=.05,gl=.14);return r,s,bo('PQK','#8a3a1a',None,wear=.05,acm=.5)
@D(231,'kn4')
def _(w): r,s=cam2(w,['#3a6ad0','#16265c','#a8c4f4','#0c1430'],9,5,(.36,.22,.16));return r,s,bo('PQK','#4a7ad8',None)
@D(232,'kn1')
def _(w): r,s=gold(w,3,'#8a560a','#e6aa2a','#ffeaa0');n=fbm(w.p*V3(1,3,2),12,4,3);r=mix(r,hx('#2a1c08')[None],ss(.56,.7,n)*.6);return r,s,bo('PQ',None,'#ffe08a',rk=.4,rimg=0)
@D(233,'kn4')
def _(w):
    n=fbm(w.p*V3(1,1.6,1.6),9,3,4);r=mix(hx('#1c4aa8')[None],hx('#5aa2ec')[None],ss(.3,.72,n)).astype(np.float32);s=np.tile(V3(.22,.3,0),(w.N,1)).astype(np.float32)
    def d(a):
        a.mat(.25,0,.2);rg=np.random.default_rng(4)
        for x,y,q in ((.46,.13,.04),(.34,.16,.05),(.22,.14,.036),(.12,.155,.024),(.53,.19,.026),(.27,.2,.018),(.41,.2,.02),(.66,.13,.03),(.75,.17,.034),(.85,.15,.028),(.92,.2,.02)): snow(a,x,y,q,'#fff',1,rg.uniform(0,60))
        for _ in range(60): a.fill(f'O {rg.random()} {rg.uniform(.08,.24)} {rg.uniform(.0012,.003)}','#fff',.9)
    r,s=lay(w,r,s,d);return r,s,bo('PQK','#5aa0f0','#bfe0ff',rk=.35,rimg=.1)
@D(234,'kn4')
def _(w): r,s=lava(w,6,9,'#f08a1a','#ffd070',ss(.4,.6,fbm(w.p,5,4,2)),.04,('#2c2a2a','#5c5856'),.08);return r,s,bo('PQK','#8a7a5a','#ffb03a',rk=.3,acm=.8)
@D(235,'kn4')
def _(w):
    t=np.clip((w.v-.08)/.15,0,1);r=ramp(t,[(0,'#4a1ab8'),(.35,'#a82ad8'),(.65,'#f04aa8'),(1,'#ff9a4a')]);s=np.tile(V3(.24,.35,.05),(w.N,1)).astype(np.float32)
    def d(a): a.mat(.26,0,.5);sun(a,.24,.15,.052);a.mat(.35,0,.1);skyline(a,.04,.57,.24,.085,'#1d0a4a','#ff8ae0',4,1,.014,.03)
    r,s=lay(w,r.astype(np.float32),s,d);return r,s,bo('PQ','#a82ad8','#e06aff',rk=.6)
@D(236,'kn4')
def _(w): r,s=cam2(w,['#7ee01e','#12180c','#c0ff4a','#2c5a10'],9.5,6,(.42,.14,.14));return r,s,bo('PQK','#5ac01a',None)
@D(237,'kn4')
def _(w):
    n=torn(w,8,5,-25,(1,2.6,2));k=fbm(w.p,50,4,3);r=np.where((n<.45)[:,None],hx('#b01812')*(.7+.6*k[:,None]),hx('#1a0c0e')*(.7+.6*k[:,None])).astype(np.float32);s=np.tile(V3(.36,.2,0),(w.N,1))
    def d(a): demon(a,.33,.148,.066,0)
    r,s=lay(w,r,s,d);return r,s,bo('PQ','#a01812','#ff3a2a',rk=.5)
@D(238,'kn4')
def _(w):
    e=.155+.012*np.sin(w.u*17+1)+.006*np.sin(w.u*41);t=ss(-.002,.002,w.v-e);f=.82+.22*np.sin(w.u*46+w.v*60+3*fbm(w.p,9,3,3));r=mix(hx('#1b62d8')[None],hx('#ffd21a')[None],t)*f[:,None];s=np.tile(V3(.3,.2,0),(w.N,1)).astype(np.float32);m=w.cls('K');r[m]=(hx('#1a4aa8')*(.7+.5*fbm(w.p[m],20,3,3)[:,None]))
    def d(a): a.mat(.24,.9,0);a.push(.30,.15,.055);a.pop();tryzub(a,.3015,.1515,.058,'#7a4a06');tryzub(a,.30,.15,.058,'#ffd84a')
    r,s=lay(w,r.astype(np.float32),s,d);return r,s,bo('PQK','#e8b81e',None,acm=.8)
# the knives of the sets
@D(132,'kn0')
def _(w):
    def d(a): sun(a,.40,.105,.042);palm(a,.28,.07,.095,INK,.05,1.3,1);palm(a,.52,.075,.09,INK,-.06,1.3,2);skyline(a,.05,.6,.16,.03,'#4a2a9a','#ffb0e0',4,1,.008,.018);birds(a,((.33,.06),(.46,.055),(.2,.09)),.007)
    r,s,o=vice(w,[(None,.03,.16,[(0,'#d533c4'),(.35,'#f447a4'),(.65,'#ff7f62'),(1,'#ffb03e')])],d,3,.0);m=w.cls('Q');r[m]=hx('#17171a');s[m]=[.5,.1,0];o.update(ac='#c23ad0',acm=.6);return r,s,o
@D(133,'kn2')
def _(w):
    def d(a): sun(a,.27,.115,.04);palm(a,.37,.075,.1,INK,.03,1.2,1);palm(a,.17,.15,.07,INK,.1,1.2,2);skyline(a,.2,.46,.21,.03,'#4a2a9a','#ffb0e0',4,1,.008,.018)
    r,s,o=vice(w,[(None,.0,.3,[(0,'#c02ad0'),(.3,'#f447a4'),(.6,'#ff7f52'),(1,'#ffb03e')])],d,3,.0);m=w.cls('K');r[m]=(mix(hx('#4a1a9a')[None],hx('#a83ae0')[None],fbm(w.p[m],9,3,3)));s[m]=[.35,.2,0];o.update(pc='PQK',ac='#4a5af0',acm=.6);return r,s,o
@D(134,'kn1')
def _(w):
    def d(a): palm(a,.2,.045,.07,INK,.1,1.4,1);palm(a,.31,.06,.055,INK,-.05,1.3,2);palm(a,.7,.05,.05,INK,.1,1.2,3);birds(a,((.12,.05),(.26,.07)),.006)
    u=w.u;r,s,o=vice(w,[(None,0,.27,SKY)],lambda a:None,3,.0);t=np.clip(u*1.0+.15*(fbm(w.p,8,4,3)-.5),0,1);r=ramp(t,[(0,'#28c8f0'),(.2,'#8a6af0'),(.36,'#f04ab8'),(.8,'#f04ab8'),(.9,'#8a6af0'),(1,'#28c8f0')]);r,s=lay(w,r.astype(np.float32),s,d);o['acm']=.6;return r,s,o
@D(135,'kn4')
def _(w):
    def d(a): sun(a,.42,.16,.036);skyline(a,.02,.57,.225,.085,'#2a1259','#ff8ad8',6,1,.014,.03);palm(a,.52,.12,.1,INK,-.05,1.2,3)
    r,s,o=vice(w,[(None,.08,.23,[(0,'#5a22c0'),(.35,'#c02ad0'),(.65,'#f4508a'),(1,'#ff9a3c')])],d,3,.0);o['ac']='#b02ad0';o['acm']=.7;return r,s,o
def pk_(w,seed,paws,pugs=(),pc='PQK',f=8,**k):
    r,s,o=pugcamo(w,seed,f,pugs,paws);o['pc']=pc;o.update(k);return r,s,o
@D(146,'kn2')
def _(w): return pk_(w,3,[(.4,.12,.03,0),(.18,.13,.026,-30),(.58,.1,.026,10),(.7,.17,.024,15),(.08,.25,.018,-40)],[(.30,.095,.058,-14)],ac='#5a4af0')
@D(147,'kn1')
def _(w): return pk_(w,4,[(.22,.075,.022,0),(.1,.065,.018,10),(.33,.09,.02,-10),(.7,.05,.012,0),(.85,.09,.012,0),(.6,.1,.012,0)],pc='PQ')
@D(148,'kn4')
def _(w): return pk_(w,5,[(.47,.15,.03,-8),(.2,.155,.026,10),(.1,.155,.018,0)],[(.335,.153,.056,0)],pc='PQ',ac='#7a3ae0')
def cb_(w,seed,pc,**k): r,s,o=combat(w,seed,7);o['pc']=pc;o.update(k);return r,s,o
@D(157,'kn2')
def _(w): r,s,o=cb_(w,3,'PQK',ac='#b8261a');m=w.cls('K')&(w.v>-1);return r,s,o
@D(158,'kn1')
def _(w): return cb_(w,4,'PQ')
@D(159,'kn4')
def _(w): return cb_(w,5,'PQ',ac='#a82418')
@D(172,'kn2')
def _(w): r,s=cam2(w,['#5c6b36','#28331f','#b99a5a','#3f2f1e'],8,7,(.4,.26,.12));return r,s,bo('PQKA',None,None)
@D(173,'kn1')
def _(w): r,s=cam2(w,['#5c6b36','#28331f','#b99a5a','#1c2417'],10,8,(.4,.26,.12));return r,s,bo('PQ',None,None)
@D(174,'kn4')
def _(w): r,s=cam2(w,['#d9b376','#8f683e','#5e4430','#efd9a6'],9,9,(.34,.2,.14));return r,s,bo('PQ','#a88a5a',None,acm=.6)
def pw_(w,seed,pc,cr=(),bo_=(),**k): r,s,o=power(w,seed,6,.34,None,cr,bo_);o['pc']=pc;o.update(k);return r,s,o
@D(187,'kn2')
def _(w): r,s=fblade(w,4,'#17120a',('#5a3a06','#c8860e','#f0b41e','#ffd84a','#fff6c0'),edge=.16+.34*np.clip(.36-w.u,0,1)**1.5*2.1);s[:,1]=np.maximum(s[:,1],s[:,2]);s[:,2]*=.35;r,s=H_(w,r,s);return r,s,bo('PQK','#e8ae22','#ffd04a',rk=.6,rimg=0)
@D(188,'kn1')
def _(w): return pw_(w,5,'PQ',(),[(.05,.07,.38,.09)])
@D(189,'kn4')
def _(w): return pw_(w,6,'PQ',[(.42,.15,.034)],[(.05,.15,.55,.13),(.1,.19,.45,.2)],ac='#e0a624',acm=.9)
SK.update(K_)
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[1:]];ids.sort(key=lambda i:SK[i][0])
    for i in ids: t=time.time();make(i,f'o/{i}',512 if SK[i][0]!='kn2' else 512);print(i,SK[i][0],round(time.time()-t,1),'s',os.path.getsize(f'o/{i}.jpg')//1024,'+',os.path.getsize(f'o/{i}_m.jpg')//1024,'KB',flush=True)
