"""steel works 4: small things of the yards: trees, bus stop, kiosk, board of honour, monument, roof frames, bridges, trestles"""
from kitz import *
from kitf import autt
from kitp import dec
def tree6(seed=0,h=6.,crown=2.1):
    import kitf;L=kitf.LEA;kitf.LEA=L[:2]+((L[2][0],np.array([1.30,1.38,.62]),L[2][2]),)+L[3:]
    try: return autt(2,seed,h,crown)
    finally: kitf.LEA=L
def skyl(w=3.2,L=26.,seed=0):
    """frame of a glass roof over a slit, along z, y=0 the roof; some panes are left"""
    g=G();r=rnd(seed);c=GRE*.9;n=round(L/2.);h=.95
    for s in (-1,1): x=s*w/2;g.box(*sorted((x,x+s*.12)),-.02,.34,-L/2-.12,L/2+.12,'metal',GAL)
    for z in (-L/2-.06,L/2+.06): g.box(-w/2,w/2,-.02,.34,z-.06,z+.06,'metal',GAL)
    for i in range(n+1):
        z=-L/2+L*i/n
        for s in (-1,1): bar(g,(s*w/2,.32,z),(0,h,z),.06,.09,'metal',c,cap=False)
        if i%4==0: g.box(-w/2,w/2,.30,.38,z-.04,z+.04,'metal',c)
    g.box(-.05,.05,h-.05,h+.05,-L/2,L/2,'metal',c)
    for s in (-1,1): bar(g,(s*w*.25,.32+(h-.32)*.5,-L/2),(s*w*.25,.32+(h-.32)*.5,L/2),.04,.05,'metal',c,cap=False)
    return g
def busst(seed=0):
    """bus stop: concrete wings with a mosaic at the back, bench, sign; open to +z, 5.2 m"""
    g=G();c=hx('e6dcc4');bl=hx('2f7f86');g.box(-2.6,2.6,0,2.35,-1.0,-.86,'conc',c);g.quad((-2.3,.62,-.852),(2.3,.62,-.852),(2.3,2.2,-.852),(-2.3,2.2,-.852),'atl',W,uv=atl('mosa'))
    for s in (-1,1): x0,x1=sorted((s*2.6,s*2.46));g.add([(x,y,z) for x in (x1,x0) for y,z in ((0,-.86),(0,.55),(2.35,1.05),(2.35,-.86))],np.concatenate([np.tile((1.,0,0),(4,1)),np.tile((-1.,0,0),(4,1))]),[(z,y) for _ in (0,1) for y,z in ((0,-.86),(0,.55),(2.35,1.05),(2.35,-.86))],[(0,2,1),(0,3,2),(4,5,6),(4,6,7)],'conc',bl);g.quad((x0,0,.55),(x1,0,.55),(x1,2.35,1.05),(x0,2.35,1.05),'conc',bl*.9)
    P=[(-1.35,2.75),(1.5,2.35)];g.box(-3.0,3.0,2.35,2.52,-1.35,1.55,'conc',hx('d8962e'),.03);g.box(-2.95,2.95,2.52,2.60,-1.30,1.50,'metal',GRF*2.);
    for i in range(3): g.box(-2.0,2.0,.43,.47,-.72+i*.14,-.60+i*.14,'wood',hx('9a6a3a'))
    for x in (-1.7,0,1.7): g.box(x-.06,x+.06,0,.43,-.72,-.34,'conc',c*.8)
    g.tube([(3.4,0,1.3),(3.4,2.9,1.3)],.04,'metal',GRE,6);dec(g,'s_zup',3.4,2.25,.78,.52,1.345);dec(g,'s_zup',3.4,2.25,.78,.52,1.255,W,'z',-1);g.box(3.0,3.8,2.23,2.79,1.262,1.338,'metal',GRE,skip='');dec(g,'code',1.9,1.1,.0,.0,0) if 0 else None;return g
def kiosk(seed=0):
    """newspaper kiosk 2.4 x 2 m, window at +z"""
    g=G();c=hx('3f7f86');g.box(-1.2,1.2,0,.9,-1.,1.,'metal',c,.02,skip='b');g.box(-1.22,1.22,.86,.94,-1.02,1.14,'metal',STL*1.2);[g.box(x-.05,x+.05,.9,2.35,z-.05,z+.05,'metal',c*.9) for x in (-1.15,1.15) for z in (-.95,.95)]
    g.quad((-1.1,.94,.95),(-.05,.94,.95),(-.05,2.3,.95),(-1.1,2.3,.95),'atl',W,uv=atl('post1'),k=.6);g.quad((.05,1.5,.95),(1.1,1.5,.95),(1.1,2.3,.95),(.05,2.3,.95),'atl',W,uv=atl('post2'),k=.6);g.quad((.05,.94,.93),(1.1,.94,.93),(1.1,1.5,.93),(.05,1.5,.93),'plain',hx('ffd9a0')*.6,k=-1.);g.box(-.05,.05,.9,2.35,.90,.98,'metal',c*.9);g.box(-1.1,1.1,.94,2.3,-.98,-.92,'metal',c*1.05);[g.quad(*([(s*1.16,.94,s*.9),(s*1.16,.94,-s*.9),(s*1.16,2.3,-s*.9),(s*1.16,2.3,s*.9)]),'plain',GLS*1.2,n=(float(s),0,0),k=.8) for s in (-1,1)]
    g.box(-1.45,1.45,2.35,2.50,-1.2,1.45,'metal',hx('d8962e'),.03);g.box(-1.1,1.1,2.5,2.95,.9,.98,'metal',hx('b8482c'));dec(g,'s_zup',-.0,2.52,.60,.40,.985);return g
def honorb(seed=0):
    """board of honour in a yard, 4.6 m, front +z"""
    g=G();[g.box(x-.12,x+.12,0,2.95,-.12,.12,'conc',hx('d8ccb4'),.01) for x in (-2.4,2.4)];g.box(-2.3,2.3,.85,2.62,-.06,.06,'metal',RED_*.7);g.quad((-2.2,.92,.065),(2.2,.92,.065),(2.2,2.56,.065),(-2.2,2.56,.065),'atl',W,uv=atl('honor'));g.box(-2.7,2.7,2.86,3.06,-.35,.5,'metal',hx('d8962e'),.03);dec(g,'post1',-1.15,1.0,1.05,1.5,-.066,W,'z',-1);dec(g,'post2',.25,1.0,1.05,1.5,-.066,W,'z',-1);dec(g,'s_kask',1.55,1.25,1.1,.83,-.066,W,'z',-1);g.box(-2.3,2.3,0,.36,-.35,.35,'conc',hx('b8ae9c'),.02);return g
def monum(seed=0):
    """ladle of the first melt on a base of stone"""
    g=G();g.box(-2.3,2.3,0,.35,-2.3,2.3,'conc',hx('b8a898'),.04,skip='b');g.box(-1.7,1.7,.35,1.35,-1.7,1.7,'conc',hx('8a4a40'),.05,skip='b');[g.box(s*2.0-.22,s*2.0+.22,1.3,3.1,-.35,.35,'conc',hx('8a4a40'),.03) for s in (-1,1)];L=ladle(3,0).fin();g.join(L,mv(0,1.4,0));dec(g,'num07',0,.45,.9,.9,1.705,hx('f0d8a0'));dec(g,'num12',0,.45,1.2,.8,-1.705,hx('f0d8a0'),'z',-1);return g
def trest6(h=4.1,w=2.4,seed=0):
    """legs under the pipe bridge, across z"""
    g=G();c=GRE*.95
    for s in (-1,1): bar(g,(0,0,s*(w/2+.35)),(0,h,s*w/2),.20,.20,'metal',c,cap=False);g.box(-.28,.28,0,.10,s*(w/2+.35)-.28,s*(w/2+.35)+.28,'conc',CON*.9)
    g.box(-.11,.11,h-.18,h,-w/2-.35,w/2+.35,'metal',c);bar(g,(0,.5,-w/2-.3),(0,h-.4,w/2),.08,.08,'metal',c,cap=False);bar(g,(0,.5,w/2+.3),(0,h-.4,-w/2),.08,.08,'metal',c,cap=False);return g
def pipes6(L=12.6,seed=0):
    """pipes on brackets beside a bridge, along x, top at y=0"""
    g=G()
    for y,z,R,c in ((-.32,0,.30,'c9b89a'),(-.18,.52,.17,'8f9ea2'),(-.14,.88,.12,'c8862a'),(-.62,.62,.10,'a8503c')):
        n=max(1,round(L/6.3));g.tube([(-L/2+L*i/n,y,z) for i in range(n+1)],R,'metal' if R<.25 else 'rivet',hx(c),10 if R>.2 else 7,cap=False)
        for i in range(n): x=-L/2+L*(i+.5)/n;K=G();K.lathe([(R+.05,-.05),(R+.05,.05)],'metal',hx(c)*.8,10);g.join(K,mv(x,y,z,rz=math.pi/2)) if R>.15 else None
    for i in range(round(L/3.15)): x=-L/2+3.15*(i+.5);g.box(x-.05,x+.05,-.82,-.74,-.30,1.05,'metal',GRE);bar(g,(x,-1.2,-.30),(x,-.78,.8),.06,.06,'metal',GRE,cap=False)
    return g
def pbox6(seed=0):
    """flower box of concrete with a bush"""
    from kit3 import bush
    g=G();g.box(-1.1,1.1,0,.55,-.45,.45,'conc',hx('cfc6b4'),.04,skip='b');g.box(-.95,.95,.50,.53,-.32,.32,'gravel',hx('5a4a3c'));[g.join(bush(seed+i,.62),mv(-.55+i*.55,.50,0)) for i in range(3)];return g
def curb6(L=4.):
    g=G();g.box(-L/2,L/2,0,.16,-.09,.09,'conc',hx('c4bcae'),.015,skip='b');return g
