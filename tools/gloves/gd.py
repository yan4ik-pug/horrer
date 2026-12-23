"""Designs of the gloves after the picture: one function each."""
from gp import *
import gp
sys.path.insert(0,'../sk')
from decal2 import *
from decal2 import GOLD,RED,BLUE,VIO
HERE=gp.HERE;Art=gp.Art
P_=None
def rel():
    global P_
    if P_ is None: z=np.load(f'{HERE}/rel.npz');P_=dict(T=z['T'],gr=z['gr'],wr=z['wr'])
    return P_
def col(w,c): c=np.asarray(hx(c) if isinstance(c,str) else c,f32);return np.broadcast_to(c,(w.N,3)).copy() if c.ndim==1 else c
def lea(w,c,seed=0,k=1.):
    """leather: grain, larger spots, lighter on top of the grain"""
    r=rel();n=fbm(w.q,38,seed+1,4);b=fbm(w.q,11,seed+2,3);return col(w,c)*((.80+.26*r['gr']*k+.24*(n-.5)+.30*(b-.5)))[:,None]
def clo(w,c,seed=0):
    r=rel();n=fbm(w.q,60,seed+3,3);t=np.sin(w.f_s*2*np.pi/.0011)*np.sin(np.arctan2(w.f_x,w.f_y)*10.5e-3*2*np.pi/.0011);return col(w,c)*(.86+.12*t+.3*(n-.5))[:,None]
class Lay:
    """colour and surface put layer by layer"""
    def __init__(s,w,c,ro=.52,me=0.,gl=0.): s.w=w;s.c=col(w,c).astype(f32);s.s=np.stack([np.broadcast_to(np.asarray(v,f32),(w.N,)) for v in (ro,me,gl)],1).astype(f32)
    def put(s,m,c,ro=None,me=None,gl=None):
        m=np.asarray(m,f32);i=np.flatnonzero(m>.003);a=m[i][:,None]
        if c is not None: C=hx(c) if isinstance(c,str) else np.asarray(c,f32);C=C[i] if C.ndim==2 else C[None];s.c[i]=s.c[i]*(1-a)+C*a
        for k,v in enumerate((ro,me,gl)):
            if v is not None: v=np.asarray(v,f32);v=v[i] if v.ndim else v;s.s[i,k]=s.s[i,k]*(1-a[:,0])+v*a[:,0]
        return s
    def art(s,draw,mask=None,which=None,px=1300,al=1.):
        """vector picture on the back; draw(a,left) with the place of the hand"""
        w=s.w
        for L in (0,1):
            if which is not None and L!=which: continue
            i=np.flatnonzero((w.left==bool(L))&w.back);a=w.art(px);draw(a,L);A,B=a.get(w.u[i],w.v[i]);k=np.full(len(i),al,f32) if mask is None else np.asarray(mask,f32)[i]*al
            if a.trim: k=k*(1-np.clip(w.cordm[i]*.0,0,1))
            q=1-A[:,3:]*k[:,None];s.c[i]=s.c[i]*q+A[:,:3]*k[:,None];q=1-B[:,3:]*k[:,None];s.s[i]=s.s[i]*q+B[:,:3]*k[:,None]
        return s
Art.trim=False
def finish(w,L,edge=.55,ec='#dfe6f0',wear=.25,wc=None,thr=None,ta=.55,grime=.12,sheen=0.,sd=3,ink=.55):
    """threads, lines of the seams, shade, light edges, little wear"""
    r=rel();c,s=L.c,L.s;T=r['T'];n1=fbm(w.q,95,sd+5,3);n2=fbm(w.q,28,sd+6,4);n3=fbm(w.q,9,sd+7,3)
    if ta>0: m=ss(.10,.55,T)*ta*(w.back|(w.cuffm>.5)|w.pal);L.put(m,hx(thr) if thr else np.clip(c*1.5+.07,0,1),.6,0.,None)
    cv=w.cv;up=np.clip((cv-160)/900,0,1)**.8;dn=np.clip((-cv-160)/1000,0,1)**.7
    # worn places: ridges of pads, knuckles
    if wear>0:
        t=np.clip(up*1.15+.35*(n1-.5)+.5*(n2-.5)-(1.02-wear*.9),0,1)*2.2;t=np.clip(t,0,1)*(~w.inn);W=hx(wc) if wc else None;c[:]=c*(1-.55*t[:,None])+((W[None] if W is not None else np.clip(c*1.7+.12,0,1)))*(.55*t[:,None]);s[:,0]+=.10*t
    e=up*edge*(.55+.9*n1)*(~w.inn);c[:]=c+(1-c)*hx(ec)[None]*(e*.42)[:,None]
    sh=(.34+.66*np.power(np.clip(w.ao,0,1),.85))*(.42+.58*np.power(np.clip(w.a2,0,1),1.1))*(1-ink*dn*(.7+.5*n1));g=1-s[:,2]*.75;c[:]=c*(1-(1-sh)*g)[:,None]
    c[:]=c*(1-grime*ss(.45,.8,n3)*(1-.6*w.ao)*g)[:,None];s[:,0]=np.clip(s[:,0]+.18*(1-w.a2)+.16*dn+.10*(n1-.5)-.06*r['gr'],.1,1)
    m=w.inn;c[m]=hx('#17171a')*(.55+.8*n1[m,None])*w.ao[m,None];s[m]=[.85,0,0];return np.clip(c,0,1),np.clip(s,0,1)
def save(w,c,s,name,q=86,sz=1024,sz2=512):
    save_one(w,c,f'{HERE}/o/{name}.jpg',sz,q,None,1);save_one(w,s,f'{HERE}/o/{name}_m.jpg',sz2,80,None,0)
G_={}
def D(i):
    def f(g): G_[i]=g;return g
    return f
def isfin(w,i): return (w.fk==i)&(w.fg|w.th)
def pads(w,L,f,ro=.40,me=.05,gl=0.):
    """f(finger 0..4, pad 0..2, left) -> colour or None"""
    for i in range(5):
        for n in range(3 if i<4 else 2):
            for h in (0,1):
                c=f(i,n,h)
                if c is None: continue
                o=c if isinstance(c,tuple) else (c,);m=w.padm*((w.fk==i)&(w.padi==n)&(w.left==bool(h)|~w.back));L.put(m,o[0],*(o[1:] if len(o)>1 else (ro,me,gl)))
BK='#1d1d20'
def base(w,c=BK,seed=0,ro=.5,side=None,dome=None,strap=None,palm=None,pad=None,guard=None,panel=None,rimc=None,cord=None,cg=0.,cro=.4,cme=0.,label=None,dro=.32,tone=1.):
    """the plain tactical glove all designs start from"""
    L=Lay(w,lea(w,c,seed),ro);cl=((w.fg&(w.f_y<.0021))|(w.pal&w.fg)).astype(f32);L.put(cl*(1-w.padm),clo(w,side or np.asarray(hx(c))*.82,seed),.78)
    if palm is not None: L.put(w.pal&(w.p[:,2]>0),lea(w,palm,seed+3),.62)
    L.put(w.palmm,lea(w,np.asarray(hx(palm or c))*.86,seed+5),.55)
    if guard is not None: L.put(w.guardm,lea(w,guard,seed+1),ro)
    if panel is not None: L.put(w.panelm,lea(w,panel,seed+2),ro)
    L.put(w.padm,lea(w,pad if pad is not None else np.asarray(hx(c))*1.12,seed+4,.6),ro-.10)
    n=fbm(w.q,70,seed+9,3);L.put(w.domem,col(w,dome if dome is not None else np.asarray(hx(c))*1.08)*(.9+.2*n[:,None]),dro,.0)
    L.put(w.strapm,lea(w,strap if strap is not None else np.asarray(hx(c))*.95,seed+6,.7),ro);L.put(w.rimm,rimc if rimc is not None else np.asarray(hx(c))*.8,.5)
    if cord is not None: L.put(w.cordm,cord,cro,cme,cg)
    if label is not None: L.put(w.labelm,label,.4)
    return L

# ---- common pieces
def noi(w,f,s=0,o=4): return fbm(w.q,f,s,o)
def tornm(w,f=52,seed=0,deg=-38,st=(1.,1.,.42),sh=.45,wp=.006,e=.02):
    """rough strokes along one direction"""
    a=math.radians(deg);q=w.q;x=q[:,0]*np.where(w.left,1,-1);p=np.stack([x*math.cos(a)+q[:,2]*math.sin(a),q[:,1],-x*math.sin(a)+q[:,2]*math.cos(a)],1)*V3(*st);p=p+np.stack([fbm(q,f*1.7,seed+k,3)-.5 for k in range(3)],1)*wp*2;n=fbm(p,f,seed+9,4,.55);t=np.quantile(n[::37],1-sh);return ss(t-e,t+e*.6,n)
def camog(w,cols,f=40,seed=0,shares=(.42,.3,.16),st=(1,1,.75),px=0,wp=.006,e=.012,deg=20):
    a=math.radians(deg);q=w.q;p=np.stack([q[:,0]*math.cos(a)+q[:,2]*math.sin(a),q[:,1],-q[:,0]*math.sin(a)+q[:,2]*math.cos(a)],1)*V3(*st)
    if px: p=(np.floor(p/px)+.5)*px
    else: p=p+np.stack([fbm(q,f*2.2,seed+k,3)-.5 for k in range(3)],1)*wp*2
    c=np.tile(hx(cols[0]),(w.N,1)).astype(f32)
    for k,(cc,h) in enumerate(zip(cols[1:],shares)): n=fbm(p,f*(1+.13*k),seed+20*k+5,3,.5);t=np.quantile(n[::37],1-h);m=(n>t).astype(f32) if px else ss(t-e,t+e,n);c=mix(c,hx(cc)[None],m)
    return c.astype(f32)
def cloth(w,c,seed=0): n=fbm(w.q,90,seed,3);r=rel();return c*(.80+.22*r['gr']+.28*(n-.5))[:,None]
def ring(d,at,wd,e=.00022): return ss(wd+e,wd-e,np.abs(d-at))
def padring(w,at=-.0011,wd=.0005): return (ring(w.f_pad,at,wd)*((w.fg|w.th)&(w.f_y>0)&w.back)).astype(f32)
def stars(w,seed,f,d,sz=.22):
    v=vor(w.q,f,seed,1.);return ss(sz,sz*.25,v[:,0])*(v[:,2]>1-d),v[:,3]
def glow(L,m,c,g=1.,ro=.4): return L.put(m,c,ro,0.,g)
def cords(w,L,c,ro=.4,me=0.,gl=0.,k=1.): return L.put(w.cordm*k,c,ro,me,gl)
def rimc(w,L,c,ro=.4,me=0.,gl=0.): return L.put(w.rimm,c,ro,me,gl)
def fing(w,h=None):
    m=((w.fg|w.th)&w.back);return m if h is None else m&(w.left==bool(h))
@D(239)
def _(w):
    L=base(w,'#1e1e21',1,.46,strap='#1b1b1e',cord='#2e2e33',label='#8a8d92',dro=.26);return finish(w,L,edge=.95,wear=.35)
R_='#d3261c'
@D(240)
def _(w):
    L=base(w,'#212124',2,.5,strap='#1d1d20',dro=.3);t=tornm(w,60,3,-30,sh=.42);top=ss(1.62,1.42,w.v)
    L.put(t*w.padm,lea(w,R_,4),.42);L.put(w.guardm*(1-w.domem)*w.left*ss(.35,.6,noi(w,45,7)+.12),lea(w,R_,5),.45);L.put(w.domem*w.left*t*.9,lea(w,R_,6),.35)
    L.put(ring(w.guard,.0,.0007)*(w.back&~w.fg),R_,.4);L.put(ring(w.panel,.0006,.0007)*w.back,R_,.4)
    def d(a,h):
        a.mat(.42,0,.12)
        if h: paw(a,.71,1.78,.215,'#e2362a',-6)
        else: a.fill('M .30 1.60 L .44 1.62 L .36 1.70 Z M .92 1.94 L 1.05 1.86 L 1.02 2.0 Z M .55 1.52 L .63 1.53 L .58 1.60 Z','#c8241b')
    L.art(d);cords(w,L,'#dc2a1e',.4,0,.18);rimc(w,L,'#dc2a1e',.4,0,.2);L.put(w.labelm,'#e2362a',.4);return finish(w,L,edge=.7,wear=.3)
@D(241)
def _(w):
    c=camog(w,['#4a5530','#b09a68','#1d2117','#6a5a38'],40,3,(.34,.34,.2));L=Lay(w,cloth(w,c,3),.62);L.put(w.pal&(w.f_y<0),lea(w,'#23251c',3),.6);L.put(w.palmm,lea(w,'#1c1e17',4),.55);L.put(w.domem*.0,'#000');cords(w,L,'#1f2219',.6);rimc(w,L,'#c0ab78',.5);L.put(w.labelm,'#171a12',.5);L.s[:,0]-=.16*w.domem+.08*w.padm;return finish(w,L,edge=.45,wear=.25,thr='#8a8058',ta=.5)
@D(242)
def _(w):
    G='#dca02a';L=base(w,'#232120',5,.46,strap='#29241f',guard='#2c2722',dro=.28);n=noi(w,34,6)
    for h in (0,1): m=w.padm*(w.left==bool(h))*ss(.50,.60,n+.10*(w.padi==2)-.04*(w.padi==1));L.put(m,mix(hx('#9a6a14')[None],hx('#f0c050')[None],ss(.3,.7,noi(w,120,3))),.3,.75)
    L.put(padring(w,-.0009,.00045),G,.3,.9)
    dm=np.zeros(w.N,f32)
    for f in range(4): dm+=np.exp(-((w.dome+.0045)/.0016)**2)*(w.fk==f)*0
    def d(a,h):
        a.mat(.24,.9,.05)
        if h: a.push(.71,1.79,.29,-3);b='M -.92 -.52 L -.50 .02 L -.40 -.66 L -.12 -.06 L 0 -1.0 L .12 -.06 L .40 -.66 L .50 .02 L .92 -.52 L .72 .56 L -.72 .56 Z';a.line(b,.07,'#4a3006');a.fill(b,None,sh=a.lin(0,-1,0,.6,[(0,'#ffe89a'),(.45,'#f2bd36'),(1,'#c98a14')]));[a.fill(f'O {x} {y} .085','#ffe084') for x,y in ((-.92,-.58),(-.40,-.74),(0,-1.08),(.40,-.74),(.92,-.58))];a.pop()
        else:
            for x,y in ((.345,1.30),(.565,1.21),(.80,1.165),(1.03,1.225)): a.fill(f'E {1.4-x} {y} .024 .05',G)
            for x in (.45,.58,.72,.86,.97): a.line(f'M {x} 1.62 L {x-.01} 1.67',.02,G)
            a.line('M .40 1.80 L .52 1.80 L .56 1.86 L .66 1.86 M .74 1.78 L .84 1.78 L .84 1.86 L .96 1.86',.014,G)
        for x in (.36,.50,.64): a.line(f'M {x if h else 1.4-x} 2.29 L {x if h else 1.4-x} 2.44',.026,G)
    L.art(d);L.put(ring(w.panel,.0004,.0006)*w.back,G,.28,.9);L.put(ring(w.guard,.0,.0005)*(w.back&~w.fg),G,.28,.9,.05);cords(w,L,'#e8ac30',.26,.85,.22);rimc(w,L,'#f0b838',.26,.8,.35);L.put(w.labelm,'#e8b03a',.3,.8);return finish(w,L,edge=.5,ec='#ffdf9a',wear=.2,thr='#a87a26',ta=.8)
@D(243)
def _(w):
    V='#9a3cff';L=base(w,'#231436',7,.4,strap='#38186a',pad='#2f1a4c',dome='#241238',dro=.24);n=noi(w,40,5);L.put(w.padm*ss(.50,.66,n),lea(w,'#6a2ac8',5),.34,0,.2);hz=ss(1.05,2.6,w.v)*w.back;L.put(hz*.45*(~w.fg),'#4a1a96',None,None,.10)
    def d(a,h):
        a.mat(.3,0,1);C='#a24aff';K='#f6e6ff'
        P=[(.36,1.02,.47,1.62,1),(.47,1.62,.36,2.14,2),(.47,1.62,.98,1.98,3),(.92,1.00,.84,1.46,4),(.84,1.46,1.02,1.98,5),(.36,2.14,.66,2.58,6),(1.02,1.98,.92,2.58,7),(1.0,1.98,.50,2.40,8)]
        for x0,y0,x1,y1,s in P: x0,x1=(x0,x1) if h else (1.36-x0,1.36-x1);bolt(a,x0,y0,x1,y1,C,K,.0165,s+(0 if h else 20),.45,.16,.8,1)
        for i,(x,y) in enumerate(((1.10,.70),(.84,.60),(.50,.72),(.24,.86))): x=x if h else 1.4-x;bolt(a,x,y+.28,x+.02,y-.25,C,K,.009,40+i,.3,.2,.6,1)
    L.art(d);cords(w,L,V,.35,0,.85);rimc(w,L,'#b45aff',.35,0,1.);L.put(ring(w.p[:,2],-.0415,.0010)*(~w.inn),V,.3,0,.8);L.put(w.labelm,'#c890ff',.4,0,.5);return finish(w,L,edge=.6,ec='#c89aff',wear=.08,thr='#7a4ac8')
ICE_=['#2f8ae2','#5cb2f2','#8cd2fc','#1a62c0','#459ee8','#b6e8ff']
def facets(w,f,seed,cols,ln,lw=.05,la=.8,vr=.2,cut=5,cl=.34,st=(1,1,.8)): import types,skins2;return skins2.shards(types.SimpleNamespace(p=w.q*V3(*st)),f,seed,cols,None,ln,lw,la,vr,cut,cl)
@D(244)
def _(w):
    c,d,v=facets(w,42,6,ICE_,'#f4fcff',.035,.75,.18,5,.36);c2,_,_=facets(w,80,9,ICE_,'#f4fcff',.05,.7,.16,0,.2);m=w.fg|w.th;c[m]=c2[m]*.9;t=ss(1.0,2.2,w.v);c=c*(1.04-.16*(1-t))[:,None];L=Lay(w,np.clip(c*.94,0,1),.2,.05,.10);L.put(w.pal&(w.f_y<0),lea(w,'#3a8ad4',3),.35,0,.05);L.put(w.strapm,None,.2,None,.2);cords(w,L,'#e4f8ff',.25,0,.55);rimc(w,L,'#f0fbff',.25,0,.7);L.put(w.labelm,'#1c5aa8',.3)
    def d(a,h):
        a.mat(.16,.05,.12)
        for x,y,r,s in ((.70,1.52,.46,3),(.52,2.02,.26,5),(.92,1.98,.24,7)):
            x=x if h else 1.4-x;rg=np.random.default_rng(s+h);n=9;P=[(x+r*rg.uniform(.75,1.1)*math.cos(i/n*6.283+.3),y+r*rg.uniform(.75,1.1)*math.sin(i/n*6.283+.3)) for i in range(n)]
            for i in range(n): q=[(x,y),P[i],P[(i+1)%n]];a.fill(poly(q),ICE_[(i*2+s+(i//3))%6 if i%4 else 5],.86);a.line(poly(q),.010,'#eefaff',.9)
    L.art(d);return finish(w,L,edge=.8,ec='#ffffff',wear=0,thr='#cfeeff',ta=.35,grime=0,ink=.4)
def flames(w,L,seed,cols,f=30,y0=2.50,y1=1.10,amp=1.,gl=.9,lo=.10,st=.36,wp=.010,mask=None):
    """tongues of fire from the band up"""
    q=w.q;h=np.clip((y0-w.v)/(y0-y1),0,1.2);p=q+np.stack([fbm(q*V3(1,1,.6),55,seed+k,3)-.5 for k in range(3)],1)*wp*2*(.4+h)[:,None];n=rid(p*V3(1,1,st),f,seed+5,2,.4);n2=fbm(p*V3(1,1,.5),f*2.6,seed+8,3);x=n+.20*(n2-.5)-(lo+(1-lo)*h**.8*1.02);x=x*amp*w.back
    t=np.clip(x/.42,0,1);c=ramp(t,[(0,cols[0]),(.10,cols[1]),(.35,cols[2]),(.70,cols[3]),(1,cols[4])]);m=ss(0,.035,x)*(1 if mask is None else mask);L.put(m,c,.4,0,np.clip(.25+t*1.2,0,1)*gl);return m,t
@D(245)
def _(w):
    L=base(w,'#1f1815',9,.48,strap='#231a14',dome='#2a201b',dro=.3);L.put(ss(1.2,2.4,w.v)*w.back*.6,'#4a1c08',None,None,.08);flames(w,L,4,('#7a1e04','#d8480a','#ff8212','#ffbe38','#fff0a8'),46,2.75,.95,1.,.9,.50,.30);flames(w,L,14,('#7a1e04','#d8480a','#ff8212','#ffbe38','#fff0a8'),34,2.9,1.5,1.,.9,.42,.34)
    n=noi(w,60,3);L.put(w.padm*ss(.56,.70,n+.10*(w.padi==2)),mix(hx('#b8440a')[None],hx('#ff9a26')[None],ss(.55,.75,n)),.4,0,.35);L.put(padring(w,-.0006,.0005),'#ff8a1e',.4,0,.5);cords(w,L,'#ff8418',.4,0,.8);rimc(w,L,'#ff9a2a',.4,0,.9);L.put(w.labelm,'#ffb040',.4,0,.4);return finish(w,L,edge=.5,ec='#ffc890',wear=.12,thr='#9a5a26')
@D(246)
def _(w):
    W='#d9dbdf';K='#1c1d20';L=base(w,W,3,.46,side=K,palm='#1b1c1f',pad='#e4e6ea',strap='#e0e2e6',dome='#cfd2d7',dro=.34);n=noi(w,55,4)
    for i,k,h in ((0,1,1),(1,0,1),(2,2,1),(3,0,1),(1,2,1),(4,0,1),(0,0,0),(1,1,0),(2,0,0),(3,1,0),(0,2,0),(4,1,0)): L.put(w.padm*((w.fk==i)&(w.padi==k)&(w.left==bool(h)|(w.L==9))),lea(w,'#26282c',3),.40)
    L.put((w.fg|w.th)*(w.f_y>.002)*(1-w.padm)*w.back,lea(w,'#c9ccd2',3),.5)
    def d(a,h):
        a.mat(.42)
        if h:
            for i in range(3): y=1.60+i*.135;a.fill(f'M .47 {y} L .94 {y-.035} L .98 {y+.03} L .47 {y+.066} Z','#e2321f')
            a.fill('M 1.13 1.86 L 1.24 1.80 L 1.24 1.95 L 1.13 2.02 Z','#e2321f');a.line('M .30 1.50 C .5 1.42 .9 1.40 1.08 1.52',.014,'#8d9198')
        else:
            for s in (-1,1): a.fill(f'M {.7+s*.31} 1.10 L {.7+s*.62} 1.16 L {.7+s*.60} 2.18 L {.7+s*.27} 2.18 Z','#202226')
            for i,x in enumerate((.545,.685,.825)): a.fill(f'M {x} 1.16 L {x+.075} 1.14 L {x+.06} 2.17 L {x-.012} 2.17 Z','#e2321f')
    L.art(d,1-w.strapm);cords(w,L,'#17181b',.5);rimc(w,L,'#8b8f96',.4);L.put(w.labelm,'#e2321f',.4);return finish(w,L,edge=.35,wear=.12,wc='#8a8d92',thr='#8b8f96',ta=.6)
@D(247)
def _(w):
    g='#7be31c';L=base(w,'#202225',6,.44,strap='#1c1e20',dro=.25);n=noi(w,42,3)
    for i in range(5):
        m=w.padm*((w.fk==i)&((w.padi==0)|(w.padi==1)&(i%2==0)|(w.padi==2)&(i in (1,2))));L.put(m*ss(.36,.44,n+.06),lea(w,g,3),.38,0,.18)
    def d(a,h):
        a.mat(.36,0,.22)
        if h: a.fill('M .50 1.36 L .66 1.36 L .75 1.47 L .87 1.34 L 1.02 1.32 L .78 1.60 L .70 1.60 Z',g);a.fill('M .10 1.62 C .32 1.74 .62 1.72 1.10 1.98 L 1.06 2.16 C .72 1.98 .42 1.94 .30 1.95 L .16 2.18 L .08 2.18 L .19 1.86 Z',g);a.fill('M 1.00 1.96 L 1.10 1.98 L 1.12 2.60 L 1.02 2.60 L 1.04 2.10 Z',g)
        else: a.fill('M .18 1.66 C .55 1.62 .80 1.74 .95 1.80 L 1.32 1.62 L 1.30 1.76 L 1.02 1.98 L 1.06 2.62 L .90 2.62 L .90 2.0 C .70 1.92 .5 1.86 .20 1.88 Z',g)
    L.art(d);cords(w,L,'#6ad018',.4,0,.3);rimc(w,L,g,.4,0,.35);L.put(w.labelm,g,.4,0,.2);return finish(w,L,edge=.6,wear=.18,thr='#5a8a2a',ta=.6)
@D(248)
def _(w):
    q=w.q;p=q+np.stack([fbm(q,30,k,3)-.5 for k in range(3)],1)*.03;n=fbm(p,24,5,5,.55);m=fbm(p,17,9,4);k=fbm(p,48,13,4);t=np.clip((n-.28)*2.3,0,1);bl=ss(1.25,2.1,w.v+.5*(m-.5));A=ramp(t,[(0,'#0c0830'),(.35,'#2a1490'),(.6,'#5a22d8'),(.8,'#a03cf0'),(1,'#ff7af4')]);B=ramp(t,[(0,'#071040'),(.35,'#123ab4'),(.6,'#1e6cf0'),(.8,'#4ab4ff'),(1,'#d8f6ff')]);c=mix(A,B,bl);L=Lay(w,c,.34,0,.30+.35*t);f=(w.fg|w.th);L.put(f*(1-w.padm)*.55,'#0e1040',.45,0,.1);L.put(w.padm*.35,'#1c2a9a',.35)
    L.put(w.pal&(w.f_y<0),lea(w,'#141634',3),.55,0,0)
    def d(a,h):
        rg=np.random.default_rng(3+h)
        for x,y,r,cc in ((.42,1.22,.17,'#ff5cf0'),(.62,1.42,.30,'#ff8af6'),(.92,1.24,.18,'#e85cff'),(.72,1.98,.26,'#7fe0ff'),(.44,1.86,.2,'#4aa8ff')):
            x=x if h else 1.38-x;a.mat(.3,0,1);a.fill(f'O {x} {y} {r}',None,.85,sh=a.rad(x,y,r,[(0,'#ffffff',1),(.10,cc,.95),(.45,cc,.38),(1,cc,0)]))
            for t in (0,90,45,135): R=r*(1. if t%90==0 else .5);dx,dy=R*math.cos(math.radians(t+8)),R*math.sin(math.radians(t+8));a.line(f'M {x-dx} {y-dy} L {x+dx} {y+dy}',.008,'#ffffff',.8)
        for i in range(230): x,y,r=rg.uniform(-.1,1.5),rg.uniform(.05,2.65),rg.choice([.005,.007,.010,.015],p=[.45,.3,.18,.07]);a.fill(f'O {x} {y} {r}','#ffffff',rg.uniform(.6,1))
    L.art(d);cords(w,L,'#5a78ff',.35,0,.5);rimc(w,L,'#6aa0ff',.35,0,.7);L.put(w.labelm,'#bfe4ff',.4,0,.3);return finish(w,L,edge=.5,ec='#b8c8ff',wear=0,thr='#8aa0ff',ta=.35,grime=.05)
if __name__=='__main__':
    import importlib
    sys.modules["gd"]=sys.modules["__main__"]
    try: import gd2,gd3,gd4
    except ImportError: pass
    G=sys.modules['gd'].G_ if 'gd' in sys.modules else G_;G={**G_,**G};w=load();ids=[int(a) for a in sys.argv[1:]] or sorted(G)
    for i in ids: t=time.time();c,s=G[i](w);save(w,c,s,str(i));print(i,'%.1f s'%(time.time()-t),os.path.getsize(f'{HERE}/o/{i}.jpg')//1024,os.path.getsize(f'{HERE}/o/{i}_m.jpg')//1024,flush=True)
