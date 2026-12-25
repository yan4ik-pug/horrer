"""«Завод»: where everything stands"""
from map6p import *
import map6p as _mp
from facx import _A
from kit7 import *
from kitb import atruck
from kitc import workb,toolcart,ctray,ibeam
import arch
HOTL=(1.,.46,.16);WARM=(1.,.80,.56);COOL=(.86,.95,1.)
_b=lambda *a:[a]
# ---------------------------------------------------------------- more kinds of things
add('arcf7',lambda q,s:arcf(s),[(0,0,2.75,1.5,0,7.),(0,0,1.5,2.75,0,7.),(0,0,2.2,2.2,0,7.),(0,-4.4,1.9,1.7,0,7.)],2)
add('rfurn',lambda q,s:rfurn(s),[(0,0,3.12,1.98,0,2.95),(-2.15,-1.,.42,.42,2.9,12.)],0)
add('lcar7',lambda q,s:lcar7(s),_b(0,0,1.95,1.18,0,.5),2);add('labt',lambda q,s:labt(s%2),_b(0,0,1.18,.38,0,.9),1);add('gazv',lambda q,s:gazv(s%2),_b(0,0,.44,.36,0,1.85),2);add('fridg7',lambda q,s:fridg7(),_b(0,0,.62,.38,0,2.),2)
add('ktab7',lambda q,s:ktab7(s%2),_b(0,0,1.,.4,.0,.88),2);add('chairs7',lambda q,s:chairs7(5,s%2),_b(0,0,1.32,.24,0,.80),1);add('dboard7',lambda q,s:dboard7(),_b(0,.05,.70,.30,0,1.65),1);add('table7',lambda q,s:table7(),_b(0,0,1.6,.42,0,.79),1);add('scale7',lambda q,s:scale7(),_b(0,0,.45,.40,0,.5),2)
add('tree7',lambda q,s:tree6(s%3,6.4,2.7),_b(0,0,.20,.20,0,3.),1);add('busst',lambda q,s:busst(),[(0,-.93,2.6,.08,0,2.35),(-2.53,.05,.08,.95,0,2.4),(2.53,.05,.08,.95,0,2.4),(0,-.5,2.0,.24,0,.46)],0);add('kiosk',lambda q,s:kiosk(),_b(0,0,1.22,1.05,0,2.9),2)
add('honorb',lambda q,s:honorb(),[(0,0,2.5,.14,0,3.),(0,0,2.3,.35,0,.36)],0);add('monum',lambda q,s:monum(),[(0,0,2.3,2.3,0,.35),(0,0,1.7,1.7,.35,1.35),(0,0,2.2,1.4,1.35,4.)],0);add('pbox6',lambda q,s:pbox6(s%3),_b(0,0,1.1,.45,0,.62),0)
add('workb',lambda q,s:workb(s%3),_b(0,0,1.2,.38,0,.9),1);add('toolc',lambda q,s:toolcart(s%2),'box',2);add('bedt',lambda q,s:atruck('bed',s%2,q or 'b8622a'),[(0,-2.75,1.15,.85,.35,2.65),(0,1.2,1.2,2.5,.45,1.9)],2)
add('trest6',lambda q,s:trest6(4.1,2.4),[(0,-1.42,.14,.26,0,4.1),(0,1.42,.14,.26,0,4.1)],2)
def T(M,L,y=0.):
    for q in L:
        o=dict(q[5]) if len(q)>5 else {};o.setdefault('y',y);M.prop(q[0],q[1],q[2],q[3] if len(q)>3 else 0,seed=q[4] if len(q)>4 else 0,**o)
_P=lambda M:lambda k,x,z,ry=0,**o:M.prop(k,x,z,ry,**{'y':0.,**o}) # on the ground, not on the floor of the tunnel below it
def rl(M,x0,z0,x1,z1,y,e=1,kick=1):
    """straight rail along x or z with a border for movement"""
    L=math.hypot(x1-x0,z1-z0);n=max(1,round(L/3.));l=round(L/n,2);ax=abs(x1-x0)>abs(z1-z0)
    for i in range(n): t=(i+.5)/n;M.put(('rl',l),lambda:railing(l,1.05,0,None,max(.9,min(1.5,l/2)),kick),mv(x0+(x1-x0)*t,y,z0+(z1-z0)*t,ry=0. if ax else R_(90)))
    a,b=sorted((x0,x1));c,d=sorted((z0,z1));e and (M.edge(a,c-.06,b,d+.06,y,y+1.05) if ax else M.edge(a-.06,c,b+.06,d,y,y+1.05))
def sr(M,x0,z0,x1,z1,y0,y1):
    """rail of a stair from the place 0 (height y0) to the place 1"""
    if y0<y1: x0,z0,x1,z1,y0,y1=x1,z1,x0,z0,y1,y0
    L=round(math.hypot(x1-x0,z1-z0),2);H=round(y0-y1,2);a=math.atan2(x1-x0,z1-z0);M.put(('srl',L,H),lambda:srl7(L,H),mv((x0+x1)/2,y1,(z0+z1)/2,ry=a));a,b=sorted((x0,x1));c,d=sorted((z0,z1));n=3
    for i in range(n):
        u,v=i/n,(i+1)/n;p,q=(x0+(x1-x0)*u,x0+(x1-x0)*v),(z0+(z1-z0)*u,z0+(z1-z0)*v);M.edge(min(p)-.05,min(q)-.05,max(p)+.05,max(q)+.05,y1 if i==n-1 else y0+(y1-y0)*v,y0+(y1-y0)*u+1.05)
def fr(M,L,pts,seed=5,**k):
    """furnish the rooms that hold these places (x,z,y)"""
    ok=[]
    for i,q in enumerate(M.ops):
        b=q['b']
        if q['a'] and q.get('tag') not in('door','can','shaft') and q['y1']<arch.SKY-1 and any(b[0]<p[0]<b[2] and b[1]<p[1]<b[3] and abs(q['y0']-(p[2] if len(p)>2 else 0))<.2 for p in pts): ok.append(i)
    assert len(ok)==len(pts),(pts,[M.ops[i]['b'] for i in ok]);old={i:M.ops[i]['k'] for i in ok}
    for i in ok: M.ops[i]['k']=dict(old[i],bare=0,fill=1)
    n=M.furnish(L,seed=seed,skip=tuple(i for i in range(len(M.ops)) if i not in ok),**k)
    for i in ok: M.ops[i]['k']=old[i]
    return n
def P_col(M,x,z,h,a=0.,y=0.): M.put(('hcol',h),lambda:hcol(h),mv(x,y,z,ry=R_(a)));M.col.append(dict(x=x,z=z,hx=.19,hz=.16,a=R_(a),y0=y,y1=y+h,m=2,f=3))
def crane_hall(M,xc,y,zs,z0,z1,d,tx,zc,H,ht):
    """trusses, beams of the crane with brackets, the crane: span 33.4"""
    for z in zs: M.put(('truss6',ht),lambda:truss(34.7,ht),mv(xc,H,z))
    n=max(1,round((z1-z0)/9.));l=round((z1-z0)/n,2)
    for s in (-1,1):
        for i in range(n): M.put(('crail6',l),lambda:crail(l),mv(xc+s*16.45,y,z0+(i+.5)*l))
        for z in np.arange(z0+1.6,z1-1,4.1): M.put(('cbrk',round(d,2)),lambda:cbrk(d),mv(xc+s*16.45,y-.66,z,ry=0. if s<0 else math.pi))
    M.put(('crane6',tx),lambda:crane2(33.4,tx),mv(xc,y,zc))
def lorry6(M,x,z,a,c,col,brand):
    """head at -z for a=0; the middle of the load at x,z"""
    A=_A(x,z,a);M.prop('trailer',*A(0,0),a);M.prop('tractor',*A(0,-6.9),a,col=c);M.put(('cont12',col,brand),lambda:container(12.19,col,1,brand,lod=1),mv(x,1.35,z,ry=R_(a+90)));M.col.append(dict(x=x,z=z,hx=6.1,hz=1.22,a=R_(a+90),y0=1.35,y1=3.94,m=2,f=3))
MET=[('rackS',1.45,.58),('pal2',1.3,.54),('pal',.64,.54),('drums2',.62,.34),('crates2',.66,.66),('drum',.42,.64),('cyl',.64,.35),('bench2',1.12,.40),('swcab4',1.62,.42),('flasks',.95,.66),('crateL',.78,.78),('dumpster',1.1,.8)]
SHOP=[('workb',1.25,.42),('workb',1.25,.42),('lathe6',1.52,.52),('drill6',.52,.58),('press6',1.36,.64),('rackS',1.45,.58),('cyl',.64,.35),('locker',.82,.28),('drums2',.62,.34),('crates2',.66,.66),('shelfm',.82,.24)]
KIT=[('shelfm',.82,.24),('sack',.5,.4),('crates2',.66,.66),('crateS',.46,.46),('fridg7',.66,.42),('ktab7',1.02,.42)]
LAB=[('labt',1.2,.42),('labt',1.2,.42),('cabinet',.44,.26),('desk+',.78,.42),('shelfm',.82,.24),('cooler',.2,.2)]
CHG=[('locker',.82,.28),('locker',.82,.28),('bench',.82,.22),('locker',.82,.28)]
STO=[('rack',1.45,.58),('rack',1.45,.58),('pal2',1.3,.54),('billets',2.75,.72),('rebar',2.65,.9),('drum',.42,.64),('coilS',.92,.68),('crateL',.78,.78),('beams',2.85,.46),('ibc',.62,.52)]
def foundry(M):
    P=_P(M);big=lambda k,f,x,z,a=0.,y=0.,s=1.,t=None:M.put((k,),f,mv(x,y,z,ry=R_(a),s=s),t=t);L=lambda x,y,z,c,p:M.lamps.append(((x,y,z),c,p))
    crane_hall(M,-37.5,9.9,(-28.,-22.,-16.,-10.,-4.,2.),-31.,5.,1.05,7.9,-26.,14.2,1.6)
    P('arcf7',-47.5,-21.,180,y=1.5);P('lcar7',-42.25,-21.,0,y=0.);M.put(('ladle6',None,0),lambda:ladle(0,1),mv(-42.3,.52,-21.,ry=R_(90)));M.col.append(dict(x=-42.3,z=-21.,hx=1.35,hz=1.35,a=0.,y0=.5,y1=3.1,m=2,f=3));big('pourA',lambda:pour(.85,.085,3,0),-43.36,-21.,0,3.40)
    big('hook6',lambda:ladhook(3.7,6.),-29.6,-26.,0,5.25);M.put(('ladle6',None,0),lambda:ladle(0,1),mv(-29.6,3.60,-26.));big('pourB',lambda:pour(3.95,.07,5),-29.6,-26.,0,3.34)
    T(M,[(k,x,z,a,s) for k,x,z,a,s in (('mould6',-31.2,-26.,0,0),('mould6',-29.6,-26.,0,1),('mould6',-28.05,-26.,0,2),('mould6',-31.2,-28.2,0,3),('mould6',-29.6,-28.2,0,4),('mould6',-28.05,-28.2,0,5))],-2.5)
    rl(M,-33.06,-29.95,-33.06,-23.66,0);rl(M,-24.94,-29.95,-24.94,-21.95,0);rl(M,-32.9,-21.94,-25.,-21.94,0);rl(M,-32.9,-30.06,-25.,-30.06,0);sr(M,-32.95,-23.66,-28.6,-23.66,0.,-2.5)
    # platform of the furnace
    rl(M,-43.68,-23.42,-43.68,-22.62,1.5);rl(M,-43.68,-19.38,-43.68,-18.58,1.5);M.edge(-43.74,-22.62,-43.62,-19.38,1.5,2.55);rl(M,-43.5,-23.48,-38.1,-23.48,1.5);rl(M,-43.5,-18.52,-38.1,-18.52,1.5)
    sr(M,-42.9,-29.12,-38.,-29.12,1.5,4.4);rl(M,-37.95,-29.08,-22.1,-29.08,4.4);rl(M,-21.92,-29.,-21.92,-8.45,4.4);sr(M,-22.05,-8.4,-22.05,-1.,4.4,0.)
    T(M,[('swcab6',-53.6,-13.2,180,0),('pultl',-49.4,-14.2,180,0),('toolc',-39.4,-25.2,20,0),('ingotsC',-40.6,-27.2,0,1),('cyl',-44.6,-30.4,0,1),('crate',-39.3,-13.2,8,1),('crateS',-40.6,-13.,-12,2),('drum',-54.2,-19.4,90,0)],1.5)
    T(M,[('pultl',-51.8,-26.95,0,1),('ochair',-51.6,-28.1,170,0),('cabinet',-54.5,-30.6,0,1),('locker',-48.6,-30.6,0,1),('desk',-52.6,-30.4,0,0)],1.5)
    # floor of the hall: place A
    P('castcar',-28.6,-11.5,0);P('bstop',-37.4,-11.5,-90)
    for x in (-23.,-29.,-35.): M.put(('ftrack',),ftrack,mv(x,0,-11.5,ry=R_(90)))
    for z in (2.,-4.): M.put(('ftrack',),ftrack,mv(-43.5,0,z))
    P('bstop',-43.5,-7.3,180)
    T(M,[('slagp',-36.4,-27.4,20,0),('slagpC',-36.2,-24.6,-10,1),('ingots',-26.4,-17.2,12,0),('ingotsC',-33.4,-18.4,84,0),('flasks',-51.4,-4.6,0,0),('flasks',-49.4,-4.6,0,1),('flask2',-51.4,-2.4,0,2),('flasks',-49.4,-2.4,2,2),('flask2',-47.4,-4.6,-3,0),('sandh',-52.6,2.2,0,0),('coalh',-49.4,3.,40,1),('scrapb',-39.4,1.6,90,0),('scrapH',-36.2,.8,0,0),('crate2',-31.4,2.6,4,0),('crate',-29.8,3.2,-8,1),('pal2',-32.4,-4.4,0,0),('drum',-26.6,-6.6,20,0),('drum',-25.4,-6.2,84,1),('cblock',-38.6,-9.,90,0),('cblock',-38.6,-14.6 if 0 else -6.8,88,1),('ladleE',-34.6,-1.6,30,1),('gear6',-29.4,-1.4,0,0),('crate',-23.2,-24.,4,2),('crate2',-23.4,-25.6,-5,1),('pal1',-23.8,2.6,90,0),('barrel',-54.3,-10.6,0,0,dict(col='8a3a2a')),('barrel',-54.2,-9.9,0,0,dict(col='3a4a4a')) if 0 else ('cone',-46.,-8.2,0,0)])
    P('crate',-31.5,2.6,24,y=1.6,seed=2);P('slagpC',-46.8,-10.4,40,seed=0)
    print('A',M.furnish(MET,seed=11,dens=.42,lampd=1e3,skip=tuple(i for i,q in enumerate(M.ops) if q.get('tag')!='A')))
    for x,z in ((-49.,-28.6),(-33.,-19.),(-49.,-3.),(-30.,-2.),(-41.,-12.),(-26.,-14.)): M.lamp(x,12.5,z,kind='hall',p=5.2)
    L(-43.2,3.6,-21.,HOTL,4.4);L(-47.5,3.6,-25.4,HOTL,2.8);L(-29.6,.2,-25.2,HOTL,3.6);L(-29.6,3.9,-24.2,HOTL,2.6);L(-28.6,1.9,-10.,HOTL,2.4);L(-26.4,1.8,-17.2,HOTL,1.8);L(-36.4,2.2,-27.4,HOTL,2.)
    M.lamp(-51.2,4.4,-28.6,kind='tube',p=2.4);[M.lamp(x,4.05,-31.,'s',kind='wall',p=2.4) for x in (-35.2,-28.2)];M.lamp(-20.,3.7,-5.,'w',kind='wall',p=2.4);M.lamp(-54.98,4.4,-15.,'e',kind='wall',p=2.6)
def mill(M):
    P=_P(M);L=lambda x,y,z,c,p:M.lamps.append(((x,y,z),c,p))
    crane_hall(M,37.5,8.5,(-28.,-22.,-16.,-10.,-4.,2.),-31.,5.,1.05,-4.,-7.6,12.4,1.4);M.put(('crab6',),lambda:ladhook(3.7,6.),mv(33.5,4.6,-7.6)) if 0 else M.put(('magn6',),lambda:magn(0,4.2,1),mv(33.5,5.75,-7.6))
    # the line of rolls along z=-20
    P('rfurn',26.6,-20.,0);P('rolltb',32.1,-20.,0,seed=0);P('rstand',35.45,-20.,0,seed=0);M.put(('mouth7',),mouth7,mv(37.,0,-20.,ry=math.pi));M.put(('mouth7',),mouth7,mv(39.2,0,-20.))
    P('rstand',40.9,-20.,0,seed=1);P('rolltb',44.2,-20.,0,seed=1);P('shear6',47.2,-20.,0);P('coilH',49.3,-20.1,90,seed=0) if 0 else None
    for x in (37.06,39.14): rl(M,x,-21.8,x,-18.2,1.3);sr(M,x,-21.8,x,-24.6,1.3,0.);sr(M,x,-18.2,x,-15.4,1.3,0.)
    T(M,[('pultl',32.4,-16.9,180,0),('pultl',43.6,-16.8,180,1),('ochair',32.4,-15.8,10,0),('motorb',30.6,-22.8,0,0)])
    # gangways
    rl(M,22.12,-30.9,22.12,-17.65,4.4);sr(M,22.25,-17.6,22.25,-10.2,4.4,0.);rl(M,50.08,-30.9,50.08,-20.65,4.4);rl(M,52.45,-13.94,53.,-13.94,4.4);sr(M,50.15,-14.,50.15,-6.6,4.4,0.);sr(M,52.45,-14.,52.45,-6.6,4.4,0.);rl(M,53.08,-13.9,53.08,2.4,4.4);rl(M,49.45,2.48,53.,2.48,4.4);rl(M,49.48,2.5,49.48,4.95,4.4)
    rl(M,24.45,-29.66,28.65,-29.66,0);rl(M,24.45,-27.34,28.65,-27.34,0);rl(M,24.34,-29.6,24.34,-27.4,0)
    for z in (-27.6,-23.2,-18.6): P_col(M,22.0,z,4.2,90)
    for z in (-28.6,-24.4): P_col(M,50.25,z,4.2,90)
    for z in (-10.5,-5.6,-.8): P_col(M,53.2,z,4.2,90)
    P_col(M,49.65,2.65,4.2)
    # post 3
    T(M,[('pultl',51.05,-18.,-90,1),('ochair',52.2,-18.1,95,1),('cabinet',54.5,-19.9,-90,0),('locker',54.5,-17.9,-90,2)],4.4)
    # place B
    for x in (23.,29.): M.put(('ftrack',),ftrack,mv(x,0,-3.5,ry=R_(90)))
    P('bstop',32.3,-3.5,-90) if 0 else P('bstop',32.4,-3.5,90)
    T(M,[('slabsH',31.4,-10.8,0,0),('slabs',41.6,-9.4,90,0),('slabs',41.6,-12.2,90,1),('billets',35.6,1.4,0,0),('coil3',28.2,-7.6,90,0),('coilS',43.8,-3.4,20,0),('coilS',45.4,-2.2,30,1),('rebar',24.6,2.6,0,0),('beams',40.4,3.4,0,0),('coil3',52.6,-28.7,0,0),('coil3',52.6,-26.9,0,1),('coilH',51.6,-24.8,0,0),('coilH',53.6,-24.8,0,1),('coilS',52.6,-22.9,0,0),('crate2',47.6,-11.6,5,0),('crate',47.2,-9.9,-8,1),('drum',46.6,-13.4,30,0),('pal2',30.,-26.2,90,0) if 0 else ('billets',44.6,-28.4,0,1),('rebar',34.,-29.8,0,1),('pal1',30.8,-24.6,4,0),('crateL',48.,-24.6,90,1),('barrel',49.2,-30.3,0,0,dict(col='3a6a8a')),('barrel',48.5,-30.3,0,0,dict(col='8a3a2a')),('dumpster',23.8,-13.4,90,0),('cblock',37.4,-11.8,4,0) if 0 else ('crate2',37.6,-12.4,-4,2),('forklift',47.4,.6,-120,0),('scale7',30.4,-13.4,0,0),('toolc',34.4,-13.6,30,1)])
    print('B',M.furnish(MET,seed=12,dens=.42,lampd=1e3,skip=tuple(i for i,q in enumerate(M.ops) if q.get('tag')!='B')))
    for x,z in ((26.,-25.),(44.,-26.),(26.,-9.),(36.,-6.),(46.,-7.),(36.,-16.) if 0 else (34.,2.)): M.lamp(x,10.9,z,kind='hall',p=4.9)
    L(29.9,1.5,-20.,HOTL,2.6);L(33.2,1.9,-19.4,HOTL,2.4);L(42.6,1.9,-19.4,HOTL,2.4);L(45.8,1.9,-19.2,HOTL,2.);L(31.4,1.9,-10.2,HOTL,1.8);L(52.6,2.4,-24.8,HOTL,1.8)
    M.lamp(52.6,7.2,-18.,kind='tube',p=2.4);M.lamp(52.6,4.2,-28.,kind='tube',p=2.6);M.lamp(54.2,4.2,-9.,kind='tube',p=2.2);M.lamp(21.,4.2,-26.,kind='tube',p=2.4);M.lamp(51.2,4.2,3.7,kind='tube',p=2.2)
def machine(M):
    P=_P(M);crane_hall(M,-38.,7.7,(-54.,-47.,-41.5),-57.,-37.,.55,-8.,-46.6,11.6,1.4)
    T(M,[('turb6',-47.4,-49.6,90,0),('turb6',-38.4,-49.6,90,1),('turb6',-29.4,-49.6,90,2),('turbp',-43.,-44.4,0,0),('turbp',-34.,-44.4,0,1),('swcab6',-54.55,-52.6,90,0),('swcab6',-54.55,-47.4,90,1),('swcab6',-52.3,-37.36,180,2),('swcab4',-48.2,-37.36,180,0),('swcab6',-41.,-37.36,180,1),('swcab4',-37.,-37.36,180,1),('pump6',-50.6,-56.1,0,0),('pump6',-41.6,-56.1,0,1),('pump6',-32.,-55.9,0,2),('pval4',-46.2,-56.5,0,0),('pval4',-37.2,-56.5,0,1),('crate2',-24.4,-54.6,4,0),('crate',-22.6,-55.4,-8,1),('pal1',-24.8,-43.4,2,0),('toolc',-33.6,-54.,30,0),('coilS',-22.6,-42.4,80,1),('barrel',-54.4,-42.2,0,0,dict(col='3a6a8a')),('barrel',-54.3,-41.4,0,0,dict(col='8a3a2a')),('bench',-22.,-39.6,-90,0),('drum',-52.6,-56.2,30,0),('cone',-33.8,-46.2,0,0)])
    rl(M,-45.3,-39.52,-31.05,-39.52,4.4);sr(M,-31.,-39.34,-23.6,-39.34,4.4,0.)
    T(M,[('pultl',-52.4,-38.95,0,0),('pultl',-48.2,-38.95,0,1),('ochair',-52.2,-37.9,175,0),('ochair',-48.3,-37.95,190,1),('cabinet',-54.4,-37.5,90,0)],4.4);M.put(('mimic',4.),lambda:mimic(4.,1.7),mv(-50.4,5.2,-37.,ry=math.pi))
    for x in (-43.8,-38.2,-32.6): P_col(M,x,-39.35,4.2)
    for x,z in ((-50.,-54.),(-42.8,-46.),(-33.8,-52.),(-25.,-46.)): M.lamp(x,10.,z,kind='hall',p=4.6)
    M.lamp(-50.2,7.2,-38.2,kind='tube',p=2.6);[M.lamp(x,4.2,-38.3,kind='tube',p=2.3) for x in (-52.,-42.,-34.)]
def pumps(M):
    rl(M,-10.06,-40.8,-10.06,-36.6,0);rl(M,-7.74,-40.8,-7.74,-36.6,0);rl(M,-10.,-36.54,-7.8,-36.54,0)
    T(M,[('pump6',-5.2,-38.4,90,0),('pump6',-2.9,-38.4,90,1),('pump6',-.6,-38.4,90,2),('pvalL',-4.,-41.55,0,0),('pval4',-.6 if 0 else -5.4,-41.5,0,1) if 0 else ('pval4',7.4,-41.5,0,1),('pvalL',-3.6,-34.6,0,1) if 0 else ('crate',9.8,-33.9 if 0 else -39.0+1.4 if 0 else -34.6,6,1) if 0 else ('drum',4.2,-33.9,60,0),('swcab4',10.6,-36.6,-90,0),('bench2',.4,-33.55,180,0),('locker',-3.2,-33.4,180,1),('cyl',9.9,-41.5 if 0 else -38.4,-90,0) if 0 else ('toolc',2.6,-36.6,20,0)])
    T(M,[('pval4',-4.6,-33.85,180,0,dict(y=-2.5)),('pval4',-.4,-33.85,180,1,dict(y=-2.5)),('barrel',-9.4,-33.9,0,0,dict(col='4a5a4a',y=-2.5)),('crate',1.3,-36.0,5,0,dict(y=-2.5)) if 0 else ('barrel',-8.7,-33.8,0,0,dict(col='8a3a2a',y=-2.5))])
    for x,z in ((-6.,-39.6),(4.,-37.6)): M.lamp(x,4.7,z,kind='tube',p=3.)
    # tunnel
    for z in (-21.,-15.,-9.,-3.,3.,9.): M.put(('tpipe7',int(z)%2),lambda z=z:tpipe7(6.,int(z)%2),mv(1.5,-2.5,z,ry=R_(-90)))
    for x in (-21.6,-15.6,-9.6): M.put(('tpipe7',0),lambda:tpipe7(6.,0),mv(x,-2.5,-27.4,ry=0.))
    for x in (7.,13.,19.): M.put(('tpipe7',0),lambda:tpipe7(6.,0),mv(x,-2.5,-29.6,ry=0.))
    for x,z,s in ((-1.5,-20.6,'e'),(-1.5,-12.,'e'),(-1.5,-3.4,'e'),(-1.5,5.2,'e'),(-1.5,12.,'e'),(-8.,-25.,'n'),(-16.,-25.,'n'),(-23.,-25.,'n'),(8.,-27.4,'n'),(15.6,-27.4,'n'),(22.6,-27.4,'n'),(3.4,-25.4,'w'),(-6.,-36.6,'s'),(0.6,-36.6,'s')): M.lamp(x,-.62,z,s,kind='wall',p=2.1,c=(1.,.84,.62))
    T(M,[('barrel',-2.9,-29.7,0,0,dict(col='8a3a2a')),('crateS',2.9,-24.7,10,1),('crate',-2.8,-24.8,4,0)],-2.5)
def houses(M):
    P=_P(M)
    # ---- dispatcher
    rl(M,-1.26,14.5,-1.26,18.7,0);rl(M,1.26,14.5,1.26,18.7,0);rl(M,-1.2,14.34,1.2,14.34,0);rl(M,4.72,14.45,4.72,23.95,4.4);sr(M,4.74,14.4,4.74,21.8,4.4,0.);sr(M,-10.,21.2,-10.,13.8,4.4,0.);rl(M,-9.95,21.25,-9.95,23.6,4.4);rl(M,-9.95,23.55,-8.05,23.55,4.4)
    T(M,[('pultl',3.4,15.6,0,0) if 0 else ('pultl',1.4,14.3,0,0),('pultl',-.6 if 0 else 3.3 if 0 else -4.4,14.2,0,1),('ochair',1.4,15.4,175,0),('ochair',-4.3,15.3,190,1),('desk',-4.4,18.6,90,0),('ochair',-3.6,18.6,-80,1),('locker',-6.6,19.6,90,2),('cabinet',.6,23.6,180,1),('cooler',-1.6,23.3,90,0),('potL',4.1,23.4,0,0)],4.4);M.put(('mimic',2.6),lambda:mimic(2.6,1.7),mv(-1.86,5.3,19.6,ry=R_(90)))
    fr(M,OFFI,((-4.6,16.,0),),seed=21,dens=.8,lampd=5.5,lp=2.9,lamp='tube') if 0 else None
    T(M,[('desk',-6.4,18.2,90,0),('ochair',-5.6,18.2,-80,0),('desk',-4.4,13.5,0,1),('ochair',-4.4,14.3,170,1),('cabinet',-2.5,14.4,-90,0),('locker',-2.5,17.4,-90,1),('bench',-4.6,23.7,180,0),('potL',-6.5,23.5,0,1),('shelfm',3.3,13.3,0,0) if 0 else ('cooler',2.9,14.6,90,0),('locker',2.9,17.,90,2),('bench',6.4 if 0 else 3.2,23.7,180,1)])
    for x,z in ((-4.6,18.),(.1,21.),(3.7,17.)): M.lamp(x,4.,z,kind='tube',p=2.8)
    for x,z in ((-4.4,18.),(1.4,18.5),(6.,20.)): M.lamp(x,8.4,z,kind='tube',p=2.9)
    # ---- repair shop
    rl(M,-24.95,28.28,-14.05,28.28,4.4);sr(M,-24.95,28.2,-24.95,20.8,4.4,0.);M.put(('hoistR',),lambda:hoist7(12.6,0,2.,3.4),mv(-20.5,6.7,17.));[M.put(('ibR',),lambda:_ib(15.),mv(x,6.62,20.5)) for x in (-26.75,-14.25)]
    T(M,[('tractor',-17.2,18.2,180,0,dict(col='2f5a7a')),('lathe6',-26.3 if 0 else -18.6,34.9,180,0),('toolc',-19.8,16.4,20,0),('tires',-14.8,22.6,0,0),('press6',-15.2,31.6,-90,0),('drill6',-14.7,29.6,-90,0),('workb',-21.8,34.9,180,0) if 0 else ('workb',-23.2,35.1,180,0),('lathe6',-26.4,31.4 if 0 else 32.6,90,0),('crate2',-19.6,30.,4,1),('scale7',-22.8,29.6,0,0),('pal1',-24.6,16.4 if 0 else 14.6 if 0 else 19.2,2,0) if 0 else ('drum',-24.,25.4,40,0)])
    print('rep',fr(M,SHOP,((-20.,20.,0),),seed=22,dens=.62,lampd=1e3),fr(M,SHOP[:2]+SHOP[5:],((-20.,20.,0),),seed=23,dens=.3,lampd=1e3) if 0 else '')
    T(M,[('rackS',-21.6,35.0,0,0),('crate2',-15.2,29.6,5,0),('crateS',-15.,30.9,-8,1),('locker',-26.7,34.,90,0),('desk',-24.8,30.6,0,0),('ochair',-24.8,31.5,175,0),('crate',-17.4,34.6,3,2),('drum',-19.4,31.4,70,1)],4.4)
    for x,z in ((-22.6,16.),(-17.,24.)): M.lamp(x,7.6,z,kind='hall',p=3.8)
    for x,z in ((-24.,32.),(-17.,32.)): M.lamp(x,4.2,z,kind='tube',p=2.8);M.lamp(x,7.8,z,kind='tube',p=2.8)
    # ---- laboratory
    T(M,[('labt',15.,18.6,90,0) if 0 else ('labt',17.4,18.7,0,1),('labt',17.4,24.6,0,0),('dboard7',19.8 if 0 else 14.6,25.6,120,0)]);fr(M,LAB,((17.,18.6,0),),seed=24,dens=.85,lampd=5.,lp=2.9,lamp='tube')
    # ---- canteen, kitchen
    for i,x in enumerate((28.7,31.9,35.1,38.3)):
        for j,z in enumerate((18.,20.5,22.9)): not(i==1 and j==2 or i==3 and j==2 or i==0 and j==0 and 0) and P('ctable',x,z,(0,3,-3)[(i+j)%3],seed=(i*3+j)%2)
    T(M,[('ctable',30.2,14.6,90,0) if 0 else ('ctable',29.4,15.2 if 0 else 14.9 if 0 else 15.4,0,0) if 0 else ('ctable',37.6,14.2,0,1),('ctable',40.6,13.2 if 0 else 14.2 if 0 else 11.0+3.4,0,0) if 0 else ('gazv',28.7,11.5,0,0),('serv5',42.1,18.3,-90,0),('sinks4',26.,21.2,90,0),('gazv',27.7,11.5,0,1),('potL',26.6,11.7,0,0),('potL',42.4,24.4,0,1),('cooler',37.2,11.3,0,0),('bench',26.4,17.9 if 0 else 24.4 if 0 else 18.2,90,0) if 0 else ('trayc',0,0) if 0 else ('cabinet',42.6,22. if 0 else 21.7,-90,0)])
    T(M,[('krange',54.4,12.6,-90,0),('krange',54.4,14.7,-90,1),('krange',54.4,16.8,-90,0),('ktab7',50.4,14.2,90,0),('ktab7',50.4,16.8,90,1),('ktab7',46.6,17.6,90,0),('fridg7',51.6,20.55,180,0),('fridg7',53.,20.55,180,1),('sinks4',51.4,11.,0,1),('shelfm',44.,15.4 if 0 else 11.6,90,0) if 0 else ('ktab7',44.7,11.5,0,1)]);[M.put(('khood',),lambda:khood(2.0),mv(54.98,2.05,z,ry=R_(-90))) for z in (12.6,14.7,16.8)];M.put(('samov',),samovar,mv(42.1,.92,20.3)) if 0 else None
    fr(M,KIT,((49.,23.,0),),seed=26,dens=.9,lampd=5.,lp=2.6,lamp='tube')
    T(M,[('bench',28.6,25.9,0,0),('potL',26.6,28.,0,1) if 0 else ('bench',38.,27.75,180,1),('cooler',33.6,25.8,0,1)]);M.put(('hoseb7',),hoseb7,mv(37.4,1.0,25.6))
    for x,z in ((30.,14.4),(30.,21.4),(37.6,14.4),(37.6,21.4),(47.,14.),(52.,17.)): M.lamp(x,4.,z,kind='tube',p=3.1)
    for x in (30.,37.,43.6): M.lamp(x,4.,26.8,kind='tube',p=2.5)
    M.lamp(50.,8.,26.8,kind='tube',p=2.9)
    # changing rooms, showers
    T(M,[('locker',28.,31.3,180,0),('locker',29.62,31.3,180,1),('locker',28.,31.86,0,2),('locker',29.62,31.86,0,3),('locker',35.2,31.3,180,1),('locker',36.82,31.3,180,2),('locker',35.2,31.86,0,3),('locker',36.82,31.86,0,0),('locker',28.,35.5,180,1),('locker',29.62,35.5,180,3),('locker',28.,36.06,0,0),('locker',29.62,36.06,0,2),('locker',35.4,35.9,180,0),('locker',37.02,35.9,180,2),('locker',35.4,36.46,0,1),('locker',37.02,36.46,0,3),('bench',28.8,33.6,0,0),('bench',36.,33.6,0,1),('bench',36.2,38.6,180,0)])
    T(M,[('shower4',55.,31.2,-90,0),('shower4',55.,35.2,-90,1),('shower4',48.3,34.,90,1),('shower4',48.1,34.,-90,0),('sinks4',50.6,28.6,0,0),('bench',41.2,37.4,90,0),('bench',41.2,30.4,90,1)])
    for x,z in ((30.,30.2),(30.,37.),(36.4,33.8),(44.4,31.),(44.4,36.6),(51.6,33.8)): M.lamp(x,4.,z,kind='tube',p=2.8)
    # rooms above
    T(M,[('desk',28.6,14.,90,0),('ochair',29.4,14.,-85,0),('desk',28.6,17.4,90,1),('ochair',29.4,17.4,-95,1),('desk',28.6,21.,90,0),('ochair',29.4,21.,-80,0),('dboard7',33.2,14.6,20,0),('dboard7',35.6,14.4,-10,0),('dboard7',33.2,18.6,160,0),('desk',37.8,20.6,-90,1),('ochair',37.,20.6,80,1),('cabinet',41.2,12.2,-90,0),('cabinet',41.2,13.1,-90,1),('cabinet',41.2,14.,-90,2),('shelfm',39.4,24.6,180,0),('locker',34.6,24.7,180,0),('potL',26.6,24.4,0,0),('cooler',41.3,16.2,-90,0),('desk',32.8,21.8,90,1),('ochair',33.6,21.8,-85,0),('desk',36.6,17.4,-90,0),('ochair',35.8,17.4,95,1),('cabinet',30.9,24.7,180,1),('cabinet',31.8,24.7,180,2),('shelfm',28.6,11.4,0,1),('table7',38.4,13.2,90,0),('ochair',37.4,12.6,90,0),('ochair',37.4,13.9,90,1)],4.4)
    for j,z in enumerate((14.6,16.,17.4,18.8,20.2,21.6)):
        for x in (45.4,49.6): P('chairs7',x,z,180,y=4.4,seed=j%2)
    T(M,[('table7',47.4,12.4,0,0),('ochair',46.8,11.6,0,0),('ochair',48.2,11.6,0,1),('potL',54.4,11.7,0,1),('potL',42.4,11.7,0,0)],4.4)
    rl(M,46.12,25.65,46.12,27.95,4.4)
    T(M,[('desk',28.,37.4,90,0),('ochair',28.8,37.4,-90,0),('desk',28.,34.4,90,1),('ochair',28.8,34.4,-80,1),('table7',33.6,34.,90,0),('ochair',32.6,33.2,90,0),('ochair',32.6,34.6,90,1),('ochair',34.7,33.6,-90,0),('cabinet',38.,38.7,180,0),('cabinet',38.9,38.7,180,1),('shelfm',43.4,38.7,180,0),('desk',42.6,33.,-90,0),('ochair',41.8,33.,90,1),('dboard7',44.6,30.4,-60,0),('locker',45.7,35.4,-90,0),('locker',45.7,37.,-90,1),('crateS',26.7,29.4,8,0),('potL',26.6,38.4,0,1)],4.4)
    for x,z in ((31.,15.),(31.,21.4),(38.4,15.),(38.4,21.4),(45.4,16.),(51.6,16.),(48.4,22.6),(30.,33.8),(37.,33.8),(43.6,33.8),(30.,26.8),(39.,26.8)): M.lamp(x,8.,z,kind='tube',p=2.9)
    # ---- gate house, garage
    T(M,[('turnst',x,44.7,0,0) for x in (-5.6,-4.35,-3.1,3.1,4.35,5.6)]+[('booth',0.,44.7,0,0),('bench',-7.7,46.4 if 0 else 45.6,90,0) if 0 else ('gazv',7.5,46.4,-90,0),('potL',-7.5,47.1,0,0),('potL',7.5,42.6,0,1),('bench',-1.2 if 0 else 0.,42.4 if 0 else 47.2,180,0) if 0 else ('cooler',-7.8,42.4,90,0)]);M.put(('cardb',),cardb,mv(8.,0,44.4,ry=R_(-90)));M.put(('cardb',),cardb,mv(-8.,0,44.9,ry=R_(90)));rl(M,-3.1,44.7,-1.3,44.7,0,kick=0);rl(M,1.3,44.7,3.1,44.7,0,kick=0)
    for x in (-5.4,0.,5.4): M.lamp(x,4.,44.9 if x else 43.,kind='tube',p=2.8)
    T(M,[('pickup',-22.6,44.4 if 0 else 44.6,90 if 0 else 84,0,dict(col='8a5a3a')) if 0 else ('sedan',-16.6,44.9,92,0,dict(col='3a5a6a')),('workb',-12.,46.6,180,1) if 0 else ('workb',-24.4,45.,90,1),('tires',-10.7,42.8,0,0),('barrel',-10.5,44.4,0,0,dict(col='8a3a2a')),('barrel',-10.5,45.2,0,0,dict(col='3a6a8a')),('toolc',-22.6,43.,10,0),('cyl',-24.5,42.7 if 0 else 46.5,90,0),('jerry',-18.,46.4,0,0)])
    for x in (-21.6,-14.): M.lamp(x,4.7,44.4,kind='tube',p=2.8)
def _ib(L):
    g=G();ibeam(g,(0,0,-L/2),(0,0,L/2),.30,.18,hx('6a767a'));return g
def store2(M):
    P=_P(M);[M.put(('truss6',1.2),lambda:truss(34.,1.2),mv(38.,9.4,z)) for z in (-54.,-44.5,-40.)];M.put(('hoist2',),lambda:hoist7(33.4,0,6.,4.2),mv(38.,7.9,-51.));[M.put(('crail6',10.),lambda:crail(10.),mv(x,7.55,z)) for x in (21.3,54.7) for z in (-52.,-42.)]
    rl(M,50.08,-45.9,50.08,-37.05,4.4);rl(M,50.1,-45.92,52.75,-45.92,4.4);sr(M,52.74,-46.,52.74,-53.4,4.4,0.)
    T(M,[('coil3',26.6,-46.,90,0),('coil3',29.8,-46.,90,1),('coilS',33.,-46.,90,0),('coilS',26.6,-41.6,90,1),('coil3',29.8,-41.6,90,0),('billets',40.4,-49.2,0,0),('billets',40.4,-46.8,0,1),('beams',46.4,-49.4,90,0),('beams',47.6,-49.2,90,1),('rebar',36.4,-42.,90,0),('slabs',40.8,-42.4,0,0),('slabs',45.,-42.2,90,1),('forklift',34.4,-49.8,60,0),('crate2',53.6,-55.6,4,0),('crate2',51.8,-55.8,-3,1),('crate',47.2,-55.4,8,2),('pal2',44.6,-55.6,0,0),('rack',23.2,-37.7,180,0) if 0 else ('drum',22.4,-44.,20,0),('ibc',53.8,-43.6 if 0 else -42.,0,0),('drum',52.,-39.4,60,1),('scale7',45.4,-53.4,30,0)])
    T(M,[('rackS',26.,-56.3,0,0),('rackS',29.,-56.3,0,1),('rackS',33.6,-56.3,0,2),('crate2',22.2,-53.2,5,0),('crate',22.1,-55.6,-4,1),('pal1',31.4,-53.,4,0),('drum',36.6,-55.8,90,0),('crateL',37.8,-52.6,0,0)],1.1);P('crate',22.3,-53.1,30,y=2.7,seed=2)
    T(M,[('crate2',53.9,-38.2,4,0),('crate2',52.1,-38.1,-3,2),('rackS',54.3,-41.6,-90,0),('desk',51.2,-44.6 if 0 else -43.8,90,0),('ochair',52.,-43.8,-90,0)],4.4);P('crate',53.8,-38.1,20,y=6.,seed=1)
    print('sto2',M.furnish(STO[:3]+STO[5:],seed=31,dens=.5,lampd=1e3,skip=tuple(i for i,q in enumerate(M.ops) if q.get('tag')!='sto2')))
    for x,z in ((28.,-46.),(38.,-42.),(47.,-46.),(33.,-54.),(47.,-55.)): M.lamp(x,8.1,z,kind='hall',p=4.2)
    M.lamp(52.5,4.2,-41.,kind='tube',p=2.6)
def yards(M):
    P=_P(M);big=lambda k,f,x,z,a=0.,y=0.,s=1.,t=None:M.put((k,),f,mv(x,y,z,ry=R_(a),s=s),t=t)
    # ---- rails, wagons of the middle yard
    for x in (-12.,0.,12.): M.put(('track6',int(x)%3),lambda x=x:track(12.,int(x)%3,1),mv(x,-.10,-11.5,ry=R_(90)))
    for x in (-9.,3.,): M.put(('track6',int(x)%3),lambda x=x:track(12.,int(x)%3,1),mv(x,-.10,-3.5,ry=R_(90)))
    for x in (12.,16.): M.put(('track8',),lambda:track(4.,1,1),mv(x-1.+0.,-.10,-3.5,ry=R_(90)))
    P('bstop',-15.2,-3.5,-90) if 0 else P('bstop',-15.1,-3.5,-90+180 if 0 else 90+180 if 0 else -90)
    P('torp6',-11.6,-11.5,90,seed=0);P('loco6',4.4,-11.5,90,seed=0);P('hopw6',12.4,-3.5,90,seed=0);P('ingw6',-7.4,-3.5,90,seed=0)
    # ---- pipe bridge
    for x in (-15.8,-9.5,-3.2,3.1 if 0 else 1.2,13.,17.6): P('trest6',x,-20.1,0)
    for x in (-12.6,0.,12.6): M.put(('pipes6',),lambda:pipes6(12.6),mv(x,4.28,-18.42))
    rl(M,-18.95,-21.32,1.95,-21.32,4.4);rl(M,4.05,-21.32,18.95,-21.32,4.4);rl(M,-18.95,-18.88,18.95,-18.88,4.4);rl(M,2.08,-23.55,2.08,-21.45,4.4);rl(M,2.1,-23.52,3.95,-23.52,4.4);sr(M,4.,-23.66,11.4,-23.66,4.4,0.);sr(M,4.,-21.3,11.4,-21.3,4.4,0.) if 0 else sr(M,4.,-21.42,11.4,-21.42,4.4,0.)
    P('cyclon',-13.8,-28.6,0);M.put(('duct6',),lambda:duct6(),mv(-19.,0,-28.6))
    T(M,[('coilS',14.8,-28.4,20,0),('coilS',16.4,-27.2,40,1),('coil3',10.6,-28.8,0,0) if 0 else ('coil3',9.4,-27.4,0,0),('slabs',14.8,-15.8,0,0),('slabs',-14.6,-15.8,4,1),('cblock',-2.2,-15.6,4,0),('cblock',-.4,-15.4,-3,1),('crate2',-5.6,-24.4,3,0),('crate',-7.2,-24.,-8,1),('scrapb',-15.4,1.8,90,1),('billets',14.6,1.6,0,0),('dumpster',-17.6,4.6 if 0 else -23.4 if 0 else 4.4,0,0),('pal2',1.6,-7.6,0,0),('pal1',3.4,-7.5,3,0),('drum',-2.6,-7.4,30,0),('barrel',-3.6,-7.5,0,0,dict(col='8a3a2a')),('crate2',-5.2,-7.6,6,2),('crate',-5.1,-7.5,22,1,dict(y=1.6)),('crateL',-6.9,-7.4,-5,1),('cont6',1.6,1.4,0,0,dict(col='green')),('crate2',5.7,2.,4,1),('ibc',-7.4,2.2,4,0),('ibc',-6.1,2.1,-3,1),('cone',-17.4,-7.6,0,0),('cone',16.8,-8.2,0,0),('rebar',-9.2,-15.6,0,0),('barrier',8.4,-15.6,4,0),('trafo6',-16.8,-24.6 if 0 else -33.2,0,0) if 0 else ('lmast',-1.6,3.6,0,0),('forklift',11.6,-24.6 if 0 else -31. if 0 else 4.2,100,0)])
    # ---- strip south of the halls, lane east
    T(M,[('pal0',-22.4,7.,3,0),('pal2',-19.6,7.,0,0),('barrel',-26.6,6.7,0,0,dict(col='3a6a8a')),('bench',-10.4,11.6 if 0 else 6.6,0,0) if 0 else ('crate2',-12.4,7.4,4,2),('crate',-10.9,7.,-6,1),('gazv',10.4,12.6 if 0 else 11.4,180,0) if 0 else ('barrier',2.4,8.6,0,0),('barrier',5.,8.7,3,1),('dumpster',22.4,7.,0,1),('drum',34.,6.8,80,0),('crate2',38.6,9.1,3,0),('crate',40.2,9.3,-6,1),('pal1',53.4,8.,90,0),('cyl',31.4,6.4,0,0),('barrel',42.4,6.7,0,0,dict(col='4a5a4a')),('barrel',43.1,6.8,0,0,dict(col='8a3a2a'))])
    # ---- lanes west and east of the dispatcher
    T(M,[('crate2',-9.2,28.4,4,0),('crate',-9.1,30.,-7,1),('pal2',-12.4,31.4,90,0),('drum',-12.4,22.6,90,0),('barrel',-12.6,15.,0,0,dict(col='8a3a2a')),('barrel',-12.6,15.8,0,0,dict(col='3a6a8a')),('bench',-8.5,11. if 0 else 26.4,-90,0) if 0 else ('cblock',-10.4,18.6 if 0 else 33.8,86,0),('pbox6',-3.6,26.,0,0),('pbox6',4.4,26.,0,1),('bench',-6.6,25.5,0,0) if 0 else ('bench',6.9,25.5,0,0),('tree7',-5.4,31.,0,0),('tree7',5.,31.6,60,1),('bench',-2.6,29.4,0,1),('bench',2.6,33.6,180,0),('honorb',0.,35.4,180,0),('gazv',8.5,15.4,90,1),('bedt',10.6,31.8,0,0),('crate2',11.0,21.4,2,1),('dumpster',24.2 if 0 else 23.9,31.4 if 0 else 11.,90,0) if 0 else ('dumpster',24.2,31.2,-90,0),('bench',24.6,19.4,-90,0),('sedan',17.,32.6 if 0 else 33.4,86,1,dict(col='c8b48a')),('ibc',22.4,14.,0,1),('cblock',22.2,22.4 if 0 else 21.4,90,1) if 0 else ('pal1',22.2,20.2,90,0),('cyl',14.3,28.45,0,1),('barrel',20.6,28.5,0,0,dict(col='3a6a8a')),('lmast',11.2,13.,30,0)])
    # ---- road inside the gates
    T(M,[('barrier',-20.8,38.8 if 0 else 37.8,90,0) if 0 else ('crate2',-22.4,37.5,3,0),('crate',-24.,37.3,-8,1),('barrel',-12.4,40.4,0,0,dict(col='8a3a2a')),('barrel',-11.7,40.3,0,0,dict(col='4a5a4a')),('pbox6',0.,40.2,0,2),('barrier',11.6,40.6 if 0 else 38.4,80,1),('cone',14.,42.6,0,0),('cone',17.6,42.4,0,0),('booth',10.4,46.4,0,0),('pal2',22.8,39.4,4,0),('drum',24.3,40.2 if 0 else 37.4,90,1),('cblock',20.6,46.9,3,0),('cblock',22.4,46.8,-4,1)])
    M.put(('bargate6',),lambda:bargate(6.2,0,1.2),mv(12.2,0,47.2));M.col.append(dict(x=12.2,z=47.2,hx=.2,hz=.2,a=0.,y0=0.,y1=1.05,m=2,f=3))
    # ---- scrap yard
    for z in (12.,24.,32.): M.put(('track6',int(z)%3),lambda z=z:track(12.,int(z)%3,1),mv(-43.5,-.10,z)) if z<30 else M.put(('track8',),lambda:track(4.,1,1),mv(-43.5,-.10,32.))
    M.put(('track8',),lambda:track(4.,1,1),mv(-43.5,-.10,36.));[M.put(('track6',int(z)%3),lambda z=z:track(12.,int(z)%3,1),mv(-43.5,-.10,z)) for z in (44.,)];M.put(('track8',),lambda:track(4.,1,1),mv(-43.5,-.10,52.));P('bstop',-43.5,55.2,0)
    P('hopw6',-43.5,20.6,0,seed=1);P('ingw6',-43.5,46.6,0,seed=1)
    big('gcr6',lambda:gcrane(24.,9.,0,-2.),-41.5,24.3);[M.col.append(dict(x=-41.5+sx*12,z=24.3+sz*3.2,hx=.32,hz=1.05,a=0.,y0=0.,y1=2.4 if 1 else 9.,m=2,f=3)) for sx in (-1,1) for sz in (-1,1)];M.put(('magn6',),lambda:magn(0,4.2,1),mv(-43.5,7.0,26.)) if 0 else M.put(('magn7',),lambda:magn(1,5.,1),mv(-43.5,5.6,24.3))
    T(M,[('scrapH',-51.8,12.6,0,0),('scrapH',-48.8,15.6 if 0 else 10.2,70,1),('scrapH',-52.,18.6,40,1),('scraph',-48.6,14.6,0,0),('scrapH',-51.4,31.6,120,0),('scrapH',-48.2,34.4,10,1),('scraph',-52.6,35.6,50,1),('scrapH',-36.,29.8,0,0),('scrapH',-32.6,32.4,200,1),('scraph',-36.6,33.4,20,0),('bale6',-33.6,9.4,0,0),('bale6',-32.3,9.5,3,1),('bale6',-31.,9.4,-2,0),('bale6',-33.,10.7,0,1),('bale6',-31.7,10.7,2,0),('bale6',-37.6,14.6,90,0),('bale6',-37.6,15.9,86,1),('scrapb',-37.4,20.8,0,0),('scrapb',-49.,23.6,90,1),('press6',-30.6,22. if 0 else 13.4,-90,0) if 0 else ('dumpster',-29.4,24.3,90,0),('drum',-53.6,25.6,30,0),('tires',-53.8,8.,0,0),('barrel',-29.2,35.6,0,0,dict(col='8a3a2a')),('barrel',-29.3,34.8,0,0,dict(col='3a4a4a')),('crate2',-38.8,9.6 if 0 else 8.,4,1),('gear6',-46.8,28.6,0,0),('lmast',-29.4,8.4 if 0 else 37.,-60,0)])
    P('bale6',-32.9,9.8,40,y=.82,seed=0);P('bale6',-31.6,10.1,10,y=.82,seed=1)
    # ---- yard behind the garages
    T(M,[('coil3',-51.4,42.4,90,0),('coil3',-51.4,46.6,90,1),('slabs',-38.4,42.6,90,0),('slabs',-36.4,42.6,90,1),('beams',-38.6,47.6,0,0),('billets',-51.4,51.4,90,0) if 0 else ('billets',-50.6,51.6,0,0),('bedt',-33.6,47.6 if 0 else 46.8,180,0,dict(col='5a7a6a')),('crate2',-28.4,49.8 if 0 else 50.4,3,0),('crate',-28.2,48.7,-8,2),('drum',-28.,43.8 if 0 else 42.,90,0),('pal2',-48.4,56.6,0,0),('pal1',-38.6,56.6,3,0),('crateL',-35.6,56.4,0,1),('barrel',-54.2,56.,0,0,dict(col='3a6a8a')),('dumpster',-45.9,57.1,180,0),('cont6',-31.4,53.1,90,0,dict(col='blue')),('cblock',-46.6,41.6 if 0 else 40.6,88,0),('lmast',-54.2,39.4,60,0),('tires',-29.4,53.6 if 0 else 57.,0,0) if 0 else ('ibc',-54.,49.4,90,0)])
    # ---- square of the attackers
    P('busst',17.4,60.7,180);P('bus6',17.8,56.6,-90,seed=0);P('kiosk',-14.4,60.9,180);P('monum',-20.,53.7,90);P('honorb',-7.4 if 0 else 11.4,61.5 if 0 else 49.0,0) if 0 else None
    T(M,[('pbox6',-23.4,49.2,0,0),('pbox6',-14.2,50.4 if 0 else 49.2,0,1),('pbox6',-11.2,49.2,0,2),('bench',-20.6,61.5,180,0),('bench',-23.4,61.5,180,1),('bench',-10.6,61.5,180,0),('sedan',-23.6,57.6 if 0 else 58.4,90,0,dict(col='7a3a2f')),('pickup',9.2,60. if 0 else 60.6,96,1,dict(col='5a7a80')) if 0 else ('pbox6',9.8,49.4,0,1),('barrier',12.,50.4,8,0),('barrier',19.4,50.3,-6,1),('cone',13.6,51.6,0,0),('cone',17.4,51.8,0,0),('dumpster',24.6,49.6,0,0),('lmast',10.6,61.2,180,0),('lmast',-24.8,53.6 if 0 else 50.8,60,0),('tree7',-24.6,61. if 0 else 60.6,0,2),('tree7',24.6,60.8,30,0),('sedan',-2.6,61. if 0 else 60.8,88,1,dict(col='3f5f6a')) if 0 else ('gazv',-16.4,60.9 if 0 else 61.4,180,0)])
    # ---- green yard
    T(M,[('tree7',31.6,45.4,0,0),('tree7',38.8,44.6,80,1),('tree7',42.4,48.4,160,2),('tree7',36.8,54.8,30,1),('tree7',45.2,55.2,100,0),('tree7',51.4,53.8,220,2),('tree7',52.2,45.2,10,1),('tree7',30.6,54.6 if 0 else 54.9,140,2),('bench',34.8,51.2 if 0 else 42.,0,0) if 0 else ('bench',35.8,51.4,0,0),('bench',40.6,51.4,0,1),('bench',46.4,50.4,90,0) if 0 else ('bench',47.2,44.6,90,0),('pbox6',28.4,42.,0,0),('pbox6',44.6,41.,0,1),('honorb',41.,57.2,180,0),('sedan',29.2,49.6 if 0 else 50.2,4,1,dict(col='5f7f5a')),('crate2',53.6,41.4,4,0),('crate',52.,41.2,-8,1),('gen',54.,49.6 if 0 else 49.4,90,0),('cblock',27.4,56.6,4,0),('table',49.4 if 0 else 41.6,54.4 if 0 else 54.0,0,0)])
    for x0,z0,x1,z1,s in ((36.,43.,44.,50.,1),(35.,53.,53.4,56.6,2),(49.4,43.6,54.,48.,3),(28.6,53.4,33.,57.,4),(29.8,43.6,33.6,47.4,5)):
        r=np.random.default_rng(s)
        for i in range(int((x1-x0)*(z1-z0)*.42)): P('tuft',r.uniform(x0+.3,x1-.3),r.uniform(z0+.3,z1-.3),r.uniform(0,360),seed=i%4,s=r.uniform(.7,1.1),y=.16)
    # ---- north: lanes, yard of the defenders
    T(M,[('dumpster',-54.9,-33.6,90,0),('drum',-49.4,-33.,30,0),('pal2',-41.,-35.2,180,0) if 0 else ('cyl',-40.6,-32.5,0,0),('barrel',-39.4,-32.6,0,0,dict(col='8a3a2a')),('crate2',-28.4,-33.1,4,0),('crate',-26.9,-32.9,-7,1),('cblock',-51.4,-35.3,4,0),('pipes',34.,-33.,0,0),('crate2',45.4,-33.2,3,0),('crate',46.9,-33.,-8,1),('drum',54.4,-33.4,90,0),('dumpster',49.6 if 0 else 54.4,-35.2 if 0 else -35.,0,1),('barrel',36.8,-35.3,0,0,dict(col='3a6a8a')),('pal1',22. if 0 else 30.6,-35.2,3,0),('ibc',-14.6,-37.6,4,0),('ibc',-14.6,-39.,-3,1),('crate2',14.2,-36.4 if 0 else -37.6,4,2),('crate',14.4,-39.2,-6,0),('barrel',18.8,-33.2,0,0,dict(col='4a5a4a')),('trafo6',-17.6,-41.2,90,0)])
    T(M,[('bedt',-15.6,-49.6,90 if 0 else 84,0,dict(col='4f6f86')) if 0 else ('bedt',-16.4,-57.4,90,0,dict(col='4f6f86')) if 0 else ('bedt',16.6,-55.6,0,0,dict(col='4f6f86')),('sedan',-16.6,-57.4 if 0 else -57.,2,1,dict(col='8a5a3a')),('sedan',-13.4,-57.,-3,0,dict(col='4a5a66')),('pbox6',-6.4,-60. if 0 else -59.6,0,0),('pbox6',6.4,-59.6,0,1),('pbox6',-3.4,-44.,0,2),('pbox6',-6.6,-44.,0,0),('bench',-9.8,-60.4,0,0),('bench',9.8,-60.4,0,1),('honorb',-8. if 0 else 7.8,-43.8 if 0 else -44.,180,0),('barrier',-12.6,-46.,20,0),('barrier',12.6,-46.4,-16,1),('cblock',-17.8,-46.2,88,0),('cblock',18.,-45.8,86,1),('lmast',-11.6,-60.,0,0) if 0 else ('lmast',-19.,-52.6 if 0 else -44.6,60,0),('lmast',13.2,-60.,0,0),('dumpster',18.6,-51.8 if 0 else -60.,0,0),('tree7',-10.8,-58.4 if 0 else -57.2,0,0) if 0 else ('tree7',3.6,-57.6,40,1),('gen',-18.6,-60.2 if 0 else -60.,0,0)])
def duct6():
    """pipe from the cyclones into the wall of the foundry, along x from 0"""
    g=G();g.tube([(0,6.4,0),(3.1,6.4,0),(3.3,6.4,0)],.42,'metal',hx('9aa39c'),12);ringf_(g);return g
def ringf_(g):
    for x in (.05,1.6): L=G();L.lathe([(.42,-.05),(.50,-.05),(.50,.05),(.42,.05)],'metal',GRF*1.5,12);g.join(L,mv(x,6.4,0,rz=math.pi/2))
def marks6(M):
    f=M.fdec;f(-33.,-12.-0.,3.8,3.8,'A',0);f(36.,-6.,3.8,3.8,'B',0)
    for x,z,a in ((15.2,44.6,0),(10.4,26.,0),(-10.6,24.4,180) if 0 else (23.4,34.,0)): f(x,z,1.5,2.4,'arrow',a)
    for x in np.arange(-22,22,4.4): f(x,39.0,2.2,.14,'line',0)
    for z in np.arange(-14,24,4.4): pass
    for x in np.arange(-24.6,-13.8,2.7): f(x,55.6 if 0 else 52.6,.12,4.2,'line',0) if 0 else None
    f(15.3,49.6,5.6,.5,'stop',0) if 0 else f(15.3,49.8,3.4,1.2,'stop',180)
    for x0,z0,x1,z1 in ((-37.6,-12.9,-22.4,-12.9),(-37.6,-10.1,-22.4,-10.1),(20.6,-4.9,31.8,-4.9),(20.6,-2.1,31.8,-2.1)):
        n=int((x1-x0)/2.4)
        for i in range(n): f(x0+(i+.5)*2.4,z0,2.4,.13,'liney',0)
    for x,z,w,h in ((-35.,-9.0,3.,.5) if 0 else (-19.5+1.8,-14.6,2.6,.42),(17.6,-6.8,2.6,.42),(-43.5,7.2,4.6,.5),(46.,7.2,3.8,.45)): f(x,z,w,h,'haz',0)
def props(M):
    _mp.land(M);_mp.windows(M);_mp.roofs(M);foundry(M);mill(M);machine(M);pumps(M);houses(M);store2(M);yards(M);marks6(M)
    M.lamps=[(q[0],q[1],q[2]*(1.30 if q[0][1]>5. else 1.16))+tuple(q[3:]) for q in M.lamps] # nobody likes dark halls
    # glass of the cabins stops people, bars stop nobody's bullets
    import map6 as m
    for x0,z0,x1,z1,y,h,gl,lit in m.WIN:
        if gl!=2: M.col.append(dict(x=(x0+x1)/2,z=(z0+z1)/2,hx=(x1-x0)/2,hz=(z1-z0)/2,a=0.,y0=y,y1=y+h,m=0,f=1))
