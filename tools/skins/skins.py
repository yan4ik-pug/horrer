import sys,time;from decal import *
V3=lambda *a:np.array(a,np.float32)
def flat(w,c,ro=.42,me=0.,gl=0.): return np.tile(hx(c),(w.N,1)).astype(np.float32),np.tile(V3(ro,me,gl),(w.N,1))
def rot(p,deg,sx=1,sy=1,sz=1):
    t=math.radians(deg);c,s=math.cos(t),math.sin(t);return np.stack([(p[:,0]*c+p[:,1]*s)*sx,(-p[:,0]*s+p[:,1]*c)*sy,p[:,2]*sz],1).astype(np.float32)
def warp(p,f,a,s): return p+np.stack([fbm(p,f,s+i,3)-.5 for i in range(3)],1)*a*2
def eq(x):
    """spread noise evenly over 0..1, so that a threshold is a share of the surface"""
    q=np.quantile(x[::37],np.linspace(0,1,65));return np.interp(x,q,np.linspace(0,1,65)).astype(np.float32)
def pix(p,s): return (np.floor(p/s)+.5)*s
def mid(a,i): return a if i==0 else a
# ---------- camouflage
def camo(w,cols,f=7.,seed=0,st=(1,1.35,1.35),deg=0,shares=(.42,.3,.16),px=0,wp=.05,o=3,g=.45):
    p=rot(w.p,deg,*st);p=pix(p,px) if px else p;p=warp(p,f*.9,wp,seed+50) if wp else p;rgb=np.tile(hx(cols[0]),(w.N,1)).astype(np.float32)
    for i,(c,sh) in enumerate(zip(cols[1:],shares)): n=eq(fbm(p+i*7.7,f*(1+.18*i),seed+i*11,o,g));rgb[n<sh]=hx(c)
    return rgb
def torn(w,f=5.,seed=0,deg=-38,st=(1.,3.6,2.4),sh=.45,wp=.018):
    """slanting torn strokes"""
    p=rot(w.p,deg,*st);q=warp(p,f*5,wp,seed);v=vor(rot(w.p,deg,1,2.,2.),42,seed+3);q=q+(v[:,2:3]-.5)*V3(.05,.03,.0)*1.2;return eq(fbm(q,f,seed,4,.5))
# ---------- sets
SETS={}
def vice_bg(w,reg,seed=0,cy=.22,cyr=None):
    """sunset on every part: reg = [(ranks, v0, v1, stops)]"""
    u,v=w.u,w.v;rgb=np.tile(hx('#ee3fae'),(w.N,1)).astype(np.float32);nz=fbm(w.p*V3(1,2.6,1.5),16,seed,3)
    for rk,a,b,st in reg: m=np.isin(w.r,rk) if rk else np.ones(w.N,bool);t=(v[m]-a)/(b-a)+(nz[m]-.5)*.22;rgb[m]=ramp(np.round(t*9)/9*.35+t*.65,st)
    if cy>0:
        n=eq(fbm(warp(w.p*V3(1,1.7,1.5),12,.03,seed+5),8.5,seed+7,3,.42));m=n<cy
        if cyr is not None: m&=np.isin(w.r,cyr)
        rgb[m]=mix(hx('#35b3e6')[None],hx('#5fd0f0')[None],ss(.3,.7,nz[m]))
        m2=(n>=cy)&(n<cy+.035);rgb[m2]=hx('#6a2bb8') if cyr is None else np.where(np.isin(w.r[m2],cyr)[:,None],hx('#6a2bb8'),rgb[m2])
    return rgb
SKY=[(0,'#d533c4'),(.35,'#f447a4'),(.62,'#ff7f62'),(.85,'#ffa23e'),(1,'#ff8a3c')]
SKY2=[(0,'#f03cb0'),(.5,'#ee49b4'),(.8,'#b23bd0'),(1,'#5b33b8')]
SKYC=[(0,'#f23fb0'),(.45,'#f0489f'),(.7,'#58a8e6'),(1,'#2f9ad8')]
NIGHT=[(0,'#35208a'),(.5,'#5a2bb4'),(.8,'#a53ad0'),(1,'#e84fc0')]
INK='#1a0b36'
def birds(a,pts,s,c=INK):
    for x,y in pts: a.line(f'M {x-s} {y-s*.4} Q {x-s*.5} {y-s*.9} {x} {y} Q {x+s*.5} {y-s*.9} {x+s} {y-s*.4}',s*.22,c)
def specks(w,rgb,cols,seed,d=.06,f=95):
    v=vor(w.p,f,seed);m=(v[:,2]<d)&(v[:,0]<.24);k=(v[:,3]*len(cols)).astype(int).clip(0,len(cols)-1);C=np.array([hx(c) for c in cols]);rgb[m]=C[k[m]];return rgb
def vice(w,reg,draw,seed=1,cy=.2,cyr=None,ac='#c030b0',ro=.3,wear=.12,fr=1):
    rgb=vice_bg(w,reg,seed,cy,cyr);sf=np.tile(V3(ro,.12,0),(w.N,1));a=w.art();a.mat(ro,.05,0);draw(a);rgb,sf=over(rgb,sf,a.get(w.u,w.v));specks(w,rgb,['#ffd9f2','#2a1259','#5fe0ff'],seed+3,.05)
    return rgb,sf,dict(ac=ac,acm=.35,wear=wear,edge=.75,grime=.04)
def combat(w,seed=0,f=5.5,sh=.47,extra=None):
    n=torn(w,f,seed,sh=sh);m=torn(w,f*1.7,seed+20,deg=-34);n2=fbm(w.p,40,seed+4,3);rgb=np.where((n<sh)[:,None],hx('#dc3420')*(.86+.28*n2[:,None]),hx('#25262a')*(.8+.5*n2[:,None]));k=(n>=sh)&(n<sh+.1);rgb[k]=hx('#6a1d16');k=(m>.93);rgb[k]=np.where((n[k]<sh)[:,None],hx('#1c1c20'),hx('#8f8b88'));k=(m<.045);rgb[k]=np.where((n[k]<sh)[:,None],hx('#f46a4a'),hx('#4a4a50'))
    sf=np.tile(V3(.42,.12,0),(w.N,1));rgb=specks(w,rgb.astype(np.float32),['#0f0f12','#b8b2ae','#101014'],seed+9,.09,70)
    if extra: a=w.art();extra(a);rgb,sf=over(rgb,sf,a.get(w.u,w.v))
    return rgb,sf,dict(ac='#c02a1a',acm=.3,wear=.5,edge=.6)
def power(w,seed=0,f=5.,sh=.3,extra=None,crowns=(),bolts=()):
    n=torn(w,f,seed,deg=-40,st=(1,3.,2.2));n2=fbm(w.p,30,seed+4,4);g=n<sh;gold=mix(hx('#d8940f')[None],hx('#ffd23c')[None],ss(.2,.8,n2*.6+.4*fbm(rot(w.p,-40,1,5,3),14,seed+8,3)));bk=hx('#1b1815')*(.75+.6*n2[:,None]);rgb=np.where(g[:,None],gold,bk).astype(np.float32);k=(n>=sh)&(n<sh+.045);rgb[k]=hx('#7a4d08')
    v=vor(warp(w.p,14,.03,seed+2),8.5,seed+5);d=(v[:,1]-v[:,0])*(.6+fbm(w.p,24,seed+6,2));c=np.clip(1-d/.045,0,1)*(1-g)*ss(.4,.62,fbm(w.p,6,seed+12,2));gl=np.exp(-d/.07)*(1-g)*ss(.4,.62,fbm(w.p,6,seed+12,2));rgb=rgb+gl[:,None]*V3(.55,.33,.03)*.55;rgb=mix(rgb,hx('#ffe35a')[None],c)
    sf=np.stack([np.where(g,.27,.4),np.where(g,.72,.18),c*.55],1).astype(np.float32);a=w.art();a.mat(.24,.75,.12)
    for i,(x0,y0,x1,y1) in enumerate(bolts): bolt(a,x0,y0,x1,y1,'#ffb81a','#fff6b0',.0035,seed+i,.6,.14,.7,g2='#ffd23a')
    for x,y,r in crowns: crown(a,x,y,r*1.16,0,'#14110d',True);crown(a,x,y,r,0,'#ffc72a',True)
    if extra: extra(a)
    rgb,sf=over(rgb,sf,a.get(w.u,w.v));return rgb,sf,dict(ac='#e0a016',acm=.85,acr=.25,wear=.35,edge=.7)
def pugcamo(w,seed=0,f=6.,pugs=(),paws=(),extra=None,st=(1,1.5,1.5)):
    rgb=camo(w,['#7a2fe0','#2b1160','#c052f2','#150a30'],f,seed,st,-18,(.4,.3,.2),0,.05,4,.5);n=fbm(w.p,30,seed+3,3);rgb=rgb*(.82+.36*n[:,None]);sf=np.tile(V3(.32,.15,0),(w.N,1));a=w.art();a.mat(.34,.05,.12)
    for x,y,r,t in paws: paw(a,x,y,r*1.18,'#2a0f56',t,.55);paw(a,x,y,r,'#eab4ff',t)
    for x,y,r,t in pugs: pug(a,x,y,r,t)
    if extra: extra(a)
    rgb,sf=over(rgb,sf,a.get(w.u,w.v));return rgb,sf,dict(ac='#8a35e0',acm=.4,wear=.18,edge=.75,grime=.05)
def pk(w): 
    """little places for prints on each weapon: receiver, magazine, grip, stock"""
    return {}
def reg(*a): return a
def D120(w):
    def d(a):
        sun(a,.585,.07,.034);skyline(a,.5,.73,.1,.034,'#3a49b8','#ff9ad8',4,1,.008,.016);[palm(a,x,y,h,INK,l,1.35,i) for i,(x,y,h,l) in enumerate(((.335,.04,.06,.06),(.505,.042,.066,-.05),(.672,.04,.066,.07),(.69,.13,.085,.12)))]
        skyline(a,.76,.88,.128,.03,'#3b2aa0','#ff8ad0',5,1,.007,.014,False);palm(a,.915,.075,.1,INK,.12,1.45,7);palm(a,.968,.112,.05,INK,.1,1.3,8);birds(a,((.44,.03),(.79,.08),(.6,.03)),.006)
        for i in range(7): a.line(f'M {.455+i*.006} {.12+i*.022} L {.535+i*.005} {.1+i*.02}',.0045,('#ff9a4a','#f447a4','#3a1a7a')[i%3],.9)
    return vice(w,[(None,0,.1,SKY),([0],.05,.165,SKYC),([1],.06,.28,[(0,'#8a35c8'),(.4,'#3f8fdc'),(.7,'#e84fb0'),(1,'#35b3e6')]),([4],.1,.215,SKYC)],d,3,.14,[1,4,5,6,8,13,14])
def D121(w):
    def d(a):
        palm(a,.39,.085,.05,INK,.1,1.5,1);palm(a,.31,.09,.045,INK,-.1,1.4,2);palm(a,.715,.19,.08,INK,.1,1.2,3);palm(a,.9,.1,.07,INK,.1,1.3,4);paw(a,.52,.13,.022,'#2a1259',-15);paw(a,.545,.17,.016,'#ffd0f4',20);pug(a,.632,.126,.062,8,False)
        for i in range(6): a.line(f'M .495 {.205+i*.014} L .58 {.2+i*.014}',.004,('#ff7f62','#2f9ad8','#5b2ab0')[i%3],.95)
    return vice(w,[(None,.05,.2,[(0,'#ee3fae'),(.5,'#d63cc0'),(1,'#8a35c8')]),([1,4],.05,.24,SKYC),([5],.19,.28,SKY),([3],.15,.29,SKYC)],d,5,.3,[1,2,3,4,5,15,16,17,18])
def D122(w):
    s=w.k=='m4s';k=(lambda x:x)
    def d(a):
        if s: sun(a,.105,.115,.022);palm(a,.16,.1,.04,INK,.1,1.6,1);skyline(a,.19,.25,.145,.03,'#3a1a8a','#ff8ad0',2,1,.006,.012)
        q=(lambda x:.178+x*.822) if s else (lambda x:x);z=.822 if s else 1.;o=getattr(w,'dy',0)
        palm(a,q(.545),o+.095*z,.08*z,INK,.08,1.5,3);sun(a,q(.63),o+.15*z,.028*z);palm(a,q(.36),o+.085*z,.05*z,INK,.1,1.5,4);palm(a,q(.92),o+.1*z,.06*z,INK,.1,1.3,5);birds(a,((q(.6),o+.1*z),),.006)
        for i in range(7): a.line(f'M {q(.55)+i*.003} {o+.2*z} L {q(.525)+i*.0105} {o+.29*z}',.0028,('#3a1a7a','#ff7f62')[i%2],.7)
    return vice(w,[(None,.03,.19,SKY),([0,1],.05,.2,SKY)] if not s else [(None,.0,.23,[(0,'#d533c4'),(.45,'#f447a4'),(.7,'#ff8a4a'),(1,'#7a35c8')])],d,8,.2)
def D123(w):
    def d(a): palm(a,.84,.19,.13,INK,.14,1.5,1);palm(a,.93,.24,.07,INK,.1,1.3,2);skyline(a,.62,.8,.235,.05,'#241254','#ff8ad0',3,1,.01,.02);palm(a,.56,.17,.05,INK,.1,1.5,4);palm(a,.7,.27,.07,INK,.1,1.3,5);birds(a,((.74,.14),(.66,.15)),.009)
    return vice(w,[(None,.1,.34,[(0,'#f23fb0'),(.35,'#ec49b8'),(.6,'#5aa6e8'),(1,'#2f9ad8')]),([1,15],.14,.4,[(0,'#38b0e4'),(.45,'#f050a0'),(1,'#ff9a3c')])],d,4,.3)
def D124(w):
    def d(a):
        a.fill('O .62 .098 .021','#ff6fd0',.35,blur=.008);a.fill('O .62 .098 .017',None,sh=a.lin(.62,.08,.62,.115,[(0,'#ff8fe0'),(1,'#c23bd8')]));skyline(a,.42,.8,.146,.05,'#22104e','#ff8ad8',6,1,.009,.018);skyline(a,.5,.78,.148,.036,'#7a2fc8','#8fe8ff',7,.85,.006,.011)
        rg=np.random.default_rng(3);[a.fill(f'O {rg.uniform(.41,.8)} {rg.uniform(.075,.11)} {rg.uniform(.0006,.0016)}','#ffe2ff') for _ in range(60)];palm(a,.885,.09,.06,INK,.1,1.4,2)
    return vice(w,[(None,.06,.16,NIGHT),([0],.06,.155,[(0,'#23156a'),(.4,'#4a29ac'),(.7,'#a33ad0'),(1,'#f04fb8')]),([1],.06,.09,[(0,'#f04fc0'),(1,'#7a2fc8')])],d,9,.13)
def D125(w):
    def d(a):
        c=.018
        for i in range(22):
            for j in range(8):
                x=.58+i*c;y=.2+j*c
                if (i+j)%2 and (y-.2)>(.86-x)*.18: a.fill(f'R {x} {y} {c} {c}','#1a0b3a',.92)
        palm(a,.5,.12,.07,INK,.1,1.4,1);sun(a,.46,.165,.03);pug(a,.86,.185,.105,8,False);paw(a,.33,.31,.025,'#ffd0f4',-10)
    return vice(w,[(None,0,.35,[(0,'#4a2fb8'),(.3,'#e43fb8'),(.5,'#ff7a70'),(.75,'#c93ac8'),(1,'#5a2ab8')])],d,6,.16)
def D126(w):
    def d(a): sun(a,.45,.09,.055);palm(a,.8,.22,.32,INK,.05,1.25,1);palm(a,.12,.1,.09,INK,.1,1.2,2);palm(a,.27,.095,.09,INK,-.05,1.2,3);palm(a,.88,.05,.12,INK,.1,1.2,5);skyline(a,.7,1.,.655,.09,'#4a2a9a','#ffb0e0',4,1,.02,.04);birds(a,((.6,.05),(.2,.05)),.012)
    return vice(w,[([1],0,.19,[(0,'#5a9ae0'),(.25,'#e94fb4'),(1,'#ff7f62')]),([0],.12,.6,[(0,'#e84ab0'),(.3,'#f0508f'),(.6,'#ff8a48'),(1,'#5b33b8')])],d,2,.16)
def D127(w):
    def d(a): sun(a,.45,.12,.05);palm(a,.62,.09,.13,INK,.1,1.3,1);palm(a,.8,.24,.28,INK,.04,1.25,2);palm(a,.2,.1,.09,INK,.1,1.3,3);skyline(a,.68,.95,.56,.08,'#4a2a9a','#ffb0e0',4,1,.02,.04);birds(a,((.33,.06),(.72,.25)),.012)
    return vice(w,[(None,0,.22,[(0,'#7a35c8'),(.3,'#ee48b0'),(.7,'#ff7a58'),(1,'#ffa23e')]),([1,3],.18,.56,[(0,'#ee48b0'),(.45,'#ff7a58'),(.75,'#ffa23e'),(1,'#6a35c0')])],d,7,.1)
def D128(w):
    def d(a): palm(a,.13,.125,.05,INK,.1,1.6,1);palm(a,.32,.125,.05,INK,.1,1.6,2);skyline(a,.6,.98,.2,.08,'#1d0f48','#ff8ad8',3,1,.012,.024);skyline(a,.76,1.,.57,.14,'#1d0f48','#ff8ad8',4,1,.014,.03);palm(a,.9,.28,.2,INK,.05,1.2,5)
    return vice(w,[(None,.1,.57,NIGHT),([3],.1,.2,[(0,'#b43ad8'),(.6,'#f04fb0'),(1,'#5a2ab0')])],d,5,.2)
def D129(w):
    def d(a): sun(a,.585,.052,.022);palm(a,.655,.035,.05,INK,.1,1.5,1);palm(a,.88,.09,.06,INK,.1,1.2,2);skyline(a,.47,.66,.082,.022,'#4a2a9a','#ffb0e0',4,1,.006,.012);birds(a,((.52,.04),),.006)
    return vice(w,[(None,0,.09,SKY),([0,5],.03,.2,SKY)],d,3,.12,[2,3,4])
def D130(w):
    def d(a): sun(a,.575,.05,.02);palm(a,.63,.035,.045,INK,.1,1.6,1);palm(a,.42,.045,.035,INK,.1,1.6,2);palm(a,.33,.045,.035,INK,.1,1.6,3);palm(a,.7,.09,.06,INK,.1,1.2,4);skyline(a,.46,.67,.078,.018,'#4a2a9a','#ffb0e0',4,1,.006,.012)
    return vice(w,[(None,0,.085,SKY),([3],.03,.19,SKYC),([4,7],.03,.19,SKY)],d,6,.12,[2,3])
def D131(w):
    def d(a): sun(a,.27,.1,.034);palm(a,.21,.06,.07,INK,.1,1.5,1);palm(a,.4,.06,.07,INK,.1,1.5,2);palm(a,.355,.17,.11,INK,.02,1.1,3);skyline(a,.05,.55,.135,.035,'#4a2a9a','#ffb0e0',4,1,.009,.018);skyline(a,.31,.42,.29,.05,'#3a1a8a','#ff8ad8',5,1,.009,.018);palm(a,.94,.12,.1,INK,.05,1.1,6)
    return vice(w,[(None,.02,.14,SKY),([0],.02,.3,[(0,'#e23cba'),(.25,'#f4507a'),(.45,'#ffa23e'),(.6,'#e84ab0'),(1,'#5b33b8')]),([1],.26,.46,SKYC),([2],.08,.3,[(0,'#e23cba'),(.5,'#38b0e4'),(1,'#f05060')])],d,4,.12)
SK={120:('ak',D120),121:('m4',D121),122:('m4s',D122),123:('aug',D123),124:('awp',D124),125:('p90',D125),126:('g17',D126),127:('de',D127),128:('usp',D128),129:('r870',D129),130:('xm',D130),131:('tpm',D131),
139:('ak',lambda w:pugcamo(w,1,6.5,[(.655,.075,.046,0)],[(.545,.065,.024,-10),(.49,.15,.02,15),(.52,.25,.02,20),(.69,.165,.02,-10),(.86,.09,.022,10),(.93,.115,.018,-20),(.35,.07,.018,0)])),
140:('m4',lambda w:pugcamo(w,2,6.5,[(.625,.12,.06,0)],[(.54,.15,.02,-10),(.535,.24,.024,0),(.7,.22,.022,15),(.88,.1,.02,0),(.94,.17,.018,20),(.37,.095,.018,0)])),
141:('m4s',lambda w:pugcamo(w,3,6.5,[(.7,.115,.05,0)],[(.06,.115,.016,0),(.15,.115,.016,20),(.63,.21,.02,0),(.765,.19,.018,15),(.9,.1,.018,0),(.48,.095,.014,0)])),
142:('awp',lambda w:pugcamo(w,4,8.,[(.655,.115,.034,0)],[(.56,.11,.016,0),(.48,.1,.014,10),(.78,.09,.014,0),(.93,.1,.016,-10),(.84,.15,.013,10)])),
143:('de',lambda w:pugcamo(w,5,3.4,[(.64,.15,.12,0)],[(.45,.12,.045,-10),(.18,.1,.045,10),(.78,.4,.05,0),(.32,.09,.03,0),(.86,.12,.03,0)])),
144:('g17',lambda w:pugcamo(w,6,3.4,[(.62,.14,.125,0)],[(.43,.09,.05,-8),(.2,.09,.05,10),(.83,.4,.055,0),(.9,.09,.04,0)])),
145:('usp',lambda w:pugcamo(w,7,4.2,[],[(.08,.145,.03,0),(.2,.145,.03,10),(.32,.145,.028,-8),(.7,.14,.032,0),(.83,.14,.032,12),(.94,.14,.03,0),(.88,.33,.045,0),(.92,.47,.035,15)])),
150:('ak',lambda w:combat(w,1,5.5)),151:('m4',lambda w:combat(w,2,6)),152:('m4s',lambda w:combat(w,3,6)),153:('awp',lambda w:combat(w,4,8,.42)),154:('de',lambda w:combat(w,5,3.1)),155:('g17',lambda w:combat(w,6,3.)),156:('usp',lambda w:combat(w,7,3.6,.42)),
161:('ak',lambda w:(camo(w,['#c9a864','#35502a','#1c2417','#5c6b36'],7.5,1,shares=(.5,.24,.12)),None,dict(wear=.25,edge=.45))),
162:('m4',lambda w:(camo(w,['#dcb878','#8a6540','#f0dba8','#5e4430'],8,2,shares=(.36,.2,.12)),None,dict(ac='#c9a56a',acm=.1,wear=.25,edge=.45))),
163:('m4s',lambda w:(camo(w,['#d9dbe0','#7d828c','#26282d','#f4f5f8'],9,3,shares=(.38,.3,.12),px=.0065,wp=0),None,dict(ac='#8a8e96',wear=.2,edge=.5))),
164:('awp',lambda w:(camo(w,['#5a6b32','#26301b','#b99a5a','#4a3b24'],10,4,(1,2.2,1.6),-14,(.4,.26,.14)),None,dict(wear=.25,edge=.45))),
165:('de',lambda w:(camo(w,['#d9b376','#8f683e','#efd9a6','#5e4430'],4,5,shares=(.36,.2,.1)),None,dict(ac='#c9a56a',acm=.1,wear=.3,edge=.45))),
166:('g17',lambda w:(camo(w,['#6c7a48','#2c3a24','#c2b27a','#161c12'],4.5,6,shares=(.42,.26,.14),px=.016,wp=0),None,dict(wear=.2,edge=.45))),
167:('usp',lambda w:(camo(w,['#c9ccd3','#70757f','#25272c','#eef0f4'],5.5,7,shares=(.38,.28,.14),px=.0125,wp=0),None,dict(ac='#8a8e96',wear=.2,edge=.5))),
168:('tpm',lambda w:(camo(w,['#d2b274','#2a3320','#5d6b3a'],7,8,(.55,2.6,2),-52,(.44,.16),wp=.05),None,dict(wear=.25,edge=.45))),
169:('p90',lambda w:(camo(w,['#5d6f3c','#2a3a24','#c7b880','#161c12'],7,9,shares=(.42,.28,.14),px=.0095,wp=0),None,dict(ac='#3a4a2c',wear=.2,edge=.45))),
170:('r870',lambda w:(camo(w,['#b99a5c','#35502a','#1c2417','#5c6b36'],8,10,(1,1.6,1.4),-10,(.5,.24,.14)),None,dict(ac='#3a4a2c',wear=.25,edge=.45))),
171:('xm',lambda w:(camo(w,['#dbb87a','#8a6238','#f0dba8','#54402c'],8,11,shares=(.38,.18,.12)),None,dict(ac='#c9a56a',acm=.1,wear=.25,edge=.45))),
176:('ak',lambda w:power(w,1,5.2,.27,None,[(.57,.07,.024),(.665,.07,.024)],[(.45,.12,.52,.27),(.77,.08,.97,.13),(.28,.07,.43,.09)])),
177:('m4',lambda w:power(w,2,5.6,.25,None,[(.61,.135,.04),(.915,.095,.022)],[(.3,.08,.46,.12),(.68,.18,.73,.28)])),
178:('m4s',lambda w:power(w,3,6.5,.24,None,[(.655,.12,.022),(.72,.12,.022),(.93,.1,.018)],[(.36,.085,.57,.11)])),
179:('awp',lambda w:power(w,4,7.5,.27,None,[(.68,.108,.02)],[(.42,.08,.62,.13),(.75,.08,.95,.14)])),
180:('de',lambda w:power(w,5,2.6,.38,None,[(.78,.3,.075)],[(.05,.14,.5,.08),(.72,.42,.86,.55)])),
181:('g17',lambda w:power(w,6,2.7,.27,None,[(.82,.42,.06)],[(.05,.05,.6,.16),(.75,.22,.9,.6)])),
182:('usp',lambda w:power(w,7,3.4,.26,None,[(.8,.155,.032),(.9,.29,.042)],[(.02,.16,.36,.12),(.86,.36,.95,.55)])),
183:('tpm',lambda w:power(w,8,5.,.3,None,[(.34,.09,.026),(.36,.2,.03)],[(.08,.04,.5,.13),(.8,.1,.97,.25)])),
184:('p90',lambda w:power(w,9,4.6,.3,None,[(.87,.17,.055)],[(.3,.2,.75,.3),(.5,.09,.8,.12)])),
185:('r870',lambda w:power(w,10,6.5,.27,None,[(.585,.055,.02)],[(.17,.06,.37,.08),(.7,.07,.95,.16)])),
186:('xm',lambda w:power(w,11,6.5,.27,None,[(.575,.05,.018)],[(.27,.05,.46,.075),(.78,.05,.96,.14)]))}
WC={}
def make(i,out,sz=1024,q=84):
    k,f=SK[i]
    if k not in WC: WC.clear();WC[k]=Wp(k)
    w=WC[k];r=f(w);rgb,sf,o=r;sf=np.tile(V3(.5,.06,0),(w.N,1)) if sf is None else sf;o.setdefault('seed',i);rgb,sf=finish(w,rgb,sf,o);save(w,rgb,sf,out,q,sz)
if __name__=='__main__':
    os.makedirs('o',exist_ok=True);ids=[int(a) for a in sys.argv[1:]];ids.sort(key=lambda i:SK[i][0])
    for i in ids: t=time.time();make(i,f'o/{i}');print(i,SK[i][0],round(time.time()-t,1),'s',os.path.getsize(f'o/{i}.jpg')//1024,'+',os.path.getsize(f'o/{i}_m.jpg')//1024,'KB',flush=True)
