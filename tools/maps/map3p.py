"""«Оаза»: signs, things, garden, water, land around"""
from faco import *
from kitob import *
from kitw import VN,ss,fbm,ridge,rocky,rockwall,vnorm
from kit3 import *
from place import groundy
from fac import solid_at
import place,arch
P1=np.array([1.,1.,1.])
def R_(a): return math.radians(a)
def G_at(g,x,y,z,a=0.): g.fin();o=G();o.join(g,mv(x,y,z,ry=R_(a)));o.fin();return o
# ---------------------------------------------------------------- signs
def pre(M):
    F=M.fix;sg=lambda k,w,h:(lambda s,p,u,v:(s.wput(p,u,v,('sg3',k,w),lambda:sign3(k,w,h),lm=0,li=1),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+h+.1))))
    F(0.,-20.,7.85,'s',sg('s_pal',4.6,1.5));F(-46.3,7.,6.25,'s',sg('s_laz',3.6,1.2));F(18.,10.,3.13,'w',sg('s_chai',2.3,.76));F(-18.,9.,3.13,'e',sg('s_spec',2.3,.76));F(-5.4,45.,5.0,'s',sg('s_kar',4.2,1.4));F(42.,17.6,3.1,'e',sg('s_pry',2.7,.9));F(42.,8.9,3.13,'e',sg('s_bib',2.4,.8))
    dc=lambda k,w,h=None,t=None,r=0:(lambda s,p,u,v:(s.decal(p,u,v,w,h or w,k,None,hx(t) if t else W,rot=r),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+(h or w)+.1))))
    for x,z,y,sd,k,w in ((42.,31.,2.2,'e','A',1.8),(27.4,-40.,2.4,'n','A',1.8),(30.,-18.,2.3,'e','A',1.9),(18.,1.6 if 0 else -11.8,2.2,'w','A',1.6),(31.4,45.,2.3,'s','A',1.9),(41.6,-9.,2.4 if 0 else 1.6,'n','A',1.) if 0 else (18.,-46.,2.2,'e','A',1.8),
        (-33.,16.2,2.2,'w','B',1.8),(-43.4,-44.,2.4,'n','B',1.8),(-18.,-9.4,2.1,'e','B',1.6),(-20.,-41.,2.2,'w','B',1.5),(-49.6,41.,2.3,'s','B',1.8),(-18.,47.,2.2,'w','B',1.) if 0 else (-29.,45.,2.3,'s','B',1.8),(-51.4,7.,2.2,'s','B',1.7)): F(x,z,y,sd,dc(k,w))
# ---------------------------------------------------------------- more kinds
def campf(seed=0):
    """fire place: ring of stones, burning logs, kettle on three sticks"""
    g=G();r=rnd(seed)
    for i in range(9): a=i*.698;s=trimesh.creation.icosphere(subdivisions=1,radius=.15);v=s.vertices*[1.1,.8,.9]*(1+.25*(r.random(3)-.5));g.add(v+[.62*math.cos(a),.05,.62*math.sin(a)],s.vertices,s.vertices[:,:2],s.faces,'rock',hx('b8a68c')*(.8+.3*r.random()))
    for i in range(5): a=i*1.257+.3;g.tube([(.45*math.cos(a),.05,.45*math.sin(a)),(-.06*math.cos(a),.24,-.06*math.sin(a))],.045,'wood',hx('4a3a30'),6)
    g.lathe([(.36,.02),(.22,.10),(0,.13)][::1],'plain',hx('ff6a1a'),9,k=-1.);from map3q import flames,alive;g.join(flames(.24,.50,seed+5),mv(0,.10,0))
    for i in range(3): a=i*2.094+.5;g.tube([(.80*math.cos(a),0,.80*math.sin(a)),(0,1.45,0)],.02,'wood',WDD,5)
    g.tube([(0,1.45,0),(0,.86,0)],.007,'metal',IRON,3);g.lathe([(0,.52),(.12,.54),(.16,.64),(.13,.76),(.06,.82),(.05,.86),(0,.87)],'metal',hx('4a4038'),10);return alive(g)
def ropeP(L=2.6,seed=0):
    """posts with a hanging rope on the edge of the quay; along x"""
    g=G();x=L/2
    for s in (-x,): g.lathe([(.10,0),(.085,.70),(.12,.76),(.11,.86),(0,.92)],'wood',WDD*.95,8,c=(s,0))
    for y,q in ((.72,.16),(.42,.14)): t=np.linspace(-x,x,7);g.tube([(a,y-q*(1-(a/x)**2),0) for a in t],.017,'cloth',hx('b49a6a'),4)
    return g
def palmF(h=7.,seed=0,n=9):
    """palm seen from afar"""
    g=G();r=rnd(seed+7);d=r.random()*6.28;B=np.array([math.cos(d),0,math.sin(d)])*.9;P=[np.array([0,h*q-.3,0])+B*q**2.2 for q in (0,.35,.7,1.)];g.tube(P,[.24,.19,.16,.14],'cloth',hx('8a7452'),5);top=P[-1];u=atl('frond')
    for i in range(n):
        az=i*2.39996+r.random()*.3;el=1.0-1.5*i/(n-1);L=2.7+.6*r.random();D=np.array([math.cos(az),0,math.sin(az)]);S=np.array([-D[2],0,D[0]]);a=[el,el-.55,el-1.15];C=[top+[0,.1,0]];[C.append(C[-1]+(D*math.cos(q)+np.array([0,math.sin(q),0]))*L/2) for q in a[:2]];C=np.array(C);w=np.array([.5,1.,.35])*.62;s=np.array([0,.5,1.])
        for sg in (1,-1): Q=np.stack([C,C+(S*sg+np.array([0,-.40,0]))*w[:,None]]);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*q,(u[0,1]+u[3,1])/2) for q in s],[(u[0,0]+(u[1,0]-u[0,0])*q,(u[3,1] if sg>0 else u[0,1])) for q in s]]);g.sheet(Q,'atl',np.tile(np.array([.86,.94,.76]),(2,3,1))*.95,uv=uv,two=True,k=2.)
    return g
def curb(L,w=.14,h=.10): g=G();g.box(-L/2,L/2,-.04,h,-w/2,w/2,'ashlar',MAR,.02,skip='b');return g
add('palmO',lambda q,s:palmO(6.2+(s%3)*.7,s%3,17),b_(0,0,.19,.19,0,5.2),1);add('palmT',lambda q,s:palmO(8.6+(s%2)*.8,s%3+3,17,1.3,.21),b_(0,0,.22,.22,0,7.),1);add('palmL',lambda q,s:palmO(3.4+(s%2)*.4,s%2+6,15,.4,.20,0),b_(0,0,.21,.21,0,3.),1)
add('parasol',lambda q,s:parasol(s%3),b_(0,0,.07,.07,0,2.6),1);add('bedO',lambda q,s:bedO(s%3),b_(0,0,.54,1.04,0,.50),1);add('loom',lambda q,s:loom(s%2),[(0,0,1.04,.09,0,2.05),(0,.58,.9,.14,0,.42)],1);add('basO',lambda q,s:basO(s%3,0),b_(0,0,.36,.36,0,.46),1);add('basD',lambda q,s:basO(s%3,1),b_(0,0,.36,.36,0,.46),1);add('campf',lambda q,s:campf(s%2),b_(0,0,.62,.62,0,.22),0)
add('bigcol',lambda q,s:bigcol(bigys(),.42),[(0,0,.47,.47,0,4.9)],0);add('colT',lambda q,s:colm(4.9,.20,0,None,1,.60),b_(0,0,.21,.21,0,4.9),0)
place.GRP.update({
 'kurna+':lambda M,x,z,a,y,r:_p(M,'kurna',x,z,a,y,0,-.40),'bedO+':lambda M,x,z,a,y,r:(M.prop('bedO',x,z,a,y=y,seed=int(r.integers(3)))),
 'bas2':lambda M,x,z,a,y,r:[_p(M,('basO','basD')[int(r.integers(2))],x,z,a,y,d,0,seed=int(r.integers(3))) for d in (-.38,.38)],
 'loom+':lambda M,x,z,a,y,r:M.prop('loom',x,z,a,y=y,seed=int(r.integers(2))),'bread+':lambda M,x,z,a,y,r:M.prop('bread',x,z,a,y=y,seed=int(r.integers(2))),
 'urn1':lambda M,x,z,a,y,r:M.prop('urn',x,z,a,y=y,seed=int(r.integers(6))),'stb':lambda M,x,z,a,y,r:M.prop('stbench',x,z,a,y=y),
 'hay1':lambda M,x,z,a,y,r:(M.prop('hay',x,z,a+float(r.uniform(-4,4)),y=y),r.random()<.6 and M.prop('hay',x,z,a+float(r.uniform(-9,9)),y=y+.45)),'trou':lambda M,x,z,a,y,r:M.prop('trough',x,z,a,y=y),
 'sackO2':lambda M,x,z,a,y,r:[_p(M,'sackO' if int(r.integers(2)) else 'sack',x,z,a,y,d,0,float(r.uniform(-40,40)),seed=int(r.integers(6))) for d in (-.33,.33)]})
def _p(M,k,x,z,a,y,dx,dz,da=0.,**kw): c,s=math.cos(R_(a)),math.sin(R_(a));return M.prop(k,x+dx*c+dz*s,z-dx*s+dz*c,a+da,y=y,**kw)
STORE=[('crate2',.84,.84),('crate+',.66,.66),('sacks',.62,.36),('sackO2',.62,.36),('amphs',.66,.36),('bas2',.72,.38),('shelf',.82,.24),('rugs',.80,.52),('chest+',.62,.36),('wbarrel2',.64,.36),('hay1',.50,.36)]
TEA=[('divan+',1.12,.46),('divan+',1.12,.46),('divanC',.78,.46),('chest+',.62,.36),('jugsT',.72,.44),('lampf',.36,.36),('books+',.94,.24),('jar2',.80,.34),('rugs',.80,.52)]
KIT=[('jugsT',.72,.44),('jugsT',.72,.44),('sacks',.62,.36),('spice',1.0,.50),('bread+',.86,.27),('amphs',.66,.36),('bas2',.72,.38),('shelf',.82,.24),('wbarrel2',.64,.36)]
SPICE=[('spice',1.0,.50),('spice',1.0,.50),('sackO2',.62,.36),('bas2',.72,.38),('shelf',.82,.24),('counter',1.62,.40),('amphs',.66,.36),('jugsT',.72,.44)]
BIB=[('books+',.94,.24),('books+',.94,.24),('books+',.94,.24),('divanC',.78,.46),('chest+',.62,.36),('lampf',.36,.36)]
SLEEP=[('bedO+',.56,1.05),('bedO+',.56,1.05),('chest+',.62,.36),('jar2',.80,.34),('rugs',.80,.52),('divanC',.78,.46),('lampf',.36,.36),('jugsT',.72,.44)]
WEAVE=[('loom+',1.08,.42),('loom+',1.08,.42),('rugs',.80,.52),('rugs',.80,.52),('chest+',.62,.36),('bas2',.72,.38),('shelf',.82,.24)]
VERA=[('urn1',.36,.36),('stb',.86,.29),('jar2',.80,.34),('stb',.86,.29),('urn1',.36,.36),('amphs',.66,.36),('bas2',.72,.38),('divanC',.78,.46)]
BATHL=[('kurna+',1.0,.42),('stb',.86,.29),('kurna+',1.0,.42),('urn1',.36,.36),('amphs',.66,.36)]
def fur(M,L,S=(),tags=(),seed=5,**k):
    """furnish only the rooms with these walls or tags"""
    import map3
    ok=[i for i,q in enumerate(M.ops) if q['a'] and (q['tag'] in tags if tags else q['w']>=0 and any(M.specs[q['w']] is s for s in S) and not q['k'].get('bare'))];old={}
    for i in ok: old[i]=M.ops[i]['k'];M.ops[i]['k']=dict(old[i],bare=0,fill=1)
    n=M.furnish(L,seed=seed,skip=tuple(i for i in range(len(M.ops)) if i not in ok),**k)
    for i in ok: M.ops[i]['k']=old[i]
    return n
# ---------------------------------------------------------------- rails, arcades
def rl(M,kind,x0,z0,x1,z1,y,li=0):
    """rail between two places: w carved wood, b stone with stars, r posts with a rope"""
    L=math.hypot(x1-x0,z1-z0);n=max(1,round(L/(2.6 if kind=='r' else 3.)));l=round(L/n,3);a=math.atan2(-(z1-z0),x1-x0);h={'w':1.0,'b':.97,'r':.9}[kind]
    for i in range(n): t=(i+.5)/n;M.put(('rl'+kind,l),dict(w=lambda:wrail(l),b=lambda:balus(l),r=lambda:ropeP(l))[kind],mv(x0+(x1-x0)*t,y,z0+(z1-z0)*t,ry=a))
    e=.10 if kind=='b' else .05;M.col.append(dict(x=(x0+x1)/2,z=(z0+z1)/2,hx=abs(x1-x0)/2+e,hz=abs(z1-z0)/2+e,a=0.,y0=y,y1=y+h,m=0 if kind=='b' else 1,f=3 if kind=='b' else 1))
def stairrail(M,x,z,H,L,a,y=0.):
    """slanting rail of stairs: foot at local +z"""
    M.put(('srO',L,H),lambda:ststone(L,H),mv(x,y,z,ry=R_(a)))
def acap(d,ys,top,th=.42): g=G();g.box(-d/2,d/2,ys,top,-th/2,th/2,'carv',WHP,skip='t');return g
def arcade(M,x0,z0,x1,z1,n,y=0.,h=3.3,top=4.,col='one',end=0,lob=0,first=1,c0=0,c1=0):
    """row of arches; its first column stands at the start"""
    L=math.hypot(x1-x0,z1-z0);w=round(L/n,4);a=math.atan2(-(z1-z0),x1-x0);dx,dz=(x1-x0)/L,(z1-z0)/L;al=abs(dx)>.5
    for i in range(n):
        x,z=x0+dx*w*i,z0+dz*w*i;c=col if isinstance(col,str) else col[i%len(col)];M.put(('arcm',w,h,top,lob,c),lambda c=c:arcm(w,h,top,.42,0,lob,c),mv(x,y,z,ry=a))
        q=(.20,.32) if c=='twin' else (.18,.18);M.col.append(dict(x=x,z=z,hx=q[0] if al else q[1],hz=q[1] if al else q[0],a=0.,y0=y,y1=y+top,m=0,f=3))
        xm,zm=x+dx*w/2,z+dz*w/2;M.col.append(dict(x=xm,z=zm,hx=w/2 if al else .21,hz=.21 if al else w/2,a=0.,y0=y+h,y1=y+top,m=0,f=3))
    ys=round(hsys(w-.44,h),3)
    for d,x,z,s in ((c0,x0,z0,-1),(c1,x1,z1,1)): # the wall goes on to the wall of the house
        if d: M.put(('acap',d,ys,top),lambda:acap(d,ys,top),mv(x+s*dx*d/2,y,z+s*dz*d/2,ry=a))
    if end:
        M.put(('arce',w,h,col if isinstance(col,str) else col[0]),lambda:arcend(h,w,.42,0,col if isinstance(col,str) else col[0]),mv(x1,y,z1,ry=a));M.col.append(dict(x=x1,z=z1,hx=.18,hz=.18,a=0.,y0=y,y1=y+top,m=0,f=3))
# ---------------------------------------------------------------- land around
SITE=(-61.,-80.,54.,64.);ROCK=[(-38.,80.),(-65.,72.),(-65.,-72.),(-46.,-92.),(-14.,-100.)]
def lake(x,z): return 1-np.sqrt(((x-120.)/80.)**2+((z+4.)/100.)**2)
def _pd(x,z,P=ROCK):
    b=np.full(np.shape(x),1e9)
    for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]): dx,dz=x1-x0,z1-z0;t=np.clip(((x-x0)*dx+(z-z0)*dz)/(dx*dx+dz*dz),0,1);b=np.minimum(b,np.hypot(x-x0-t*dx,z-z0-t*dz))
    return b
def height(x,z,N=(VN(31),VN(32),VN(33),VN(34))):
    """dunes in the south, table land in the west, shore of the lake"""
    d=_pd(x,z);xb=-65.-1.3*np.maximum(z-72,0)+1.25*np.maximum(-72-z,0);mx=ss(xb+2.,xb-3.,x)*np.where(z>110,0,1)
    ds=np.hypot(np.maximum(np.maximum(SITE[0]-x,x-SITE[2]),0),np.maximum(np.maximum(SITE[1]-z,z-SITE[3]),0));L=lake(x,z)*88.
    m=13.6+np.minimum(d*.16,9.)+3.4*fbm(N[0],x/33,z/33,3)
    u=(x*.82+z*.57)/34.+.9*N[1](x/60,z/60);s=u-np.floor(u);w=np.where(s<.68,s/.68,(1-s)/.32);dn=(ss(0,1,w)*5.6+2.4*fbm(N[2],x/40,z/40,2)+1.2)*ss(2,34,ds)*(1+ds/150.)
    sh=np.maximum(-L,0);dn=dn*ss(4,46,sh)+np.minimum(sh*.09,2.2);dn=np.where(L>0,-.5-L*.10,dn-.36);v=np.where(ds<.5,-.3,dn)
    return m*mx+v*(1-mx)
def grid_(a,b,n0,n1,st,g=1.17,mx=16.):
    L=list(np.arange(n0,n1+.1,st));d=st
    while L[-1]<b: d=min(d*g,mx);L.append(L[-1]+d)
    d=st
    while L[0]>a: d=min(d*g,mx);L.insert(0,L[0]-d)
    return np.array(L)
def sandf(X,Z,keep,tile=8,seed=3):
    """smooth sand by the height of the land; tiles"""
    x,z=np.meshgrid(X,Z,indexing='ij');r=np.random.default_rng(seed);jx=np.minimum(np.diff(X,prepend=X[0]-9)[:,None],np.diff(X,append=X[-1]+9)[:,None]);jz=np.minimum(np.diff(Z,prepend=Z[0]-9)[None],np.diff(Z,append=Z[-1]+9)[None]);x=x+r.uniform(-.2,.2,x.shape)*jx;z=z+r.uniform(-.2,.2,x.shape)*jz;y=height(x,z);V=np.stack([x,y,z],-1).reshape(-1,3);A,B=x.shape;ok=keep(x,z);c=ok[:-1,:-1]&ok[1:,:-1]&ok[1:,1:]&ok[:-1,1:];I,J=np.where(c);a,b,d,e=I*B+J,(I+1)*B+J,(I+1)*B+J+1,I*B+J+1;w=(np.abs(V[a,1]-V[d,1])<np.abs(V[b,1]-V[e,1]))[:,None]
    F=np.concatenate([np.where(w,np.stack([a,d,b],1),np.stack([a,e,b],1)),np.where(w,np.stack([a,e,d],1),np.stack([b,e,d],1))]);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);q=n[:,1]<0;F[q]=F[q][:,::-1];vn=vnorm(V,F);N=VN(9);t=.93+.10*N(V[:,0]/23,V[:,2]/23)+.10*ss(.86,1.,vn[:,1])-.05;T=np.concatenate([I//tile*1000+J//tile]*2);o=[]
    gr=ss(9,1,np.maximum(-lake(V[:,0],V[:,2])*88,0))*ss(-3,0,-lake(V[:,0],V[:,2])*88);tc=np.stack([t,t*.985,t*.95],1)*(1-gr[:,None]*np.array([.42,.22,.55]))
    for k in np.unique(T): f=F[T==k];u,j=np.unique(f,return_inverse=True);g=G();c0=V[u].mean(0);far=max(abs(c0[0]),abs(c0[2]))>95;g.add(V[u],vn[u],V[u][:,[0,2]]*(.30 if far else .7),j.reshape(-1,3),'sand',tc[u]);o.append(g)
    return o,len(F)
def mesas(seed=0,R0=228.,R1=276.,H=52.,n=132):
    """table mountains on the horizon"""
    N1,N2=VN(seed+50),VN(seed+51);a=np.linspace(0,2*np.pi,n+1);c,s_=np.cos(a),np.sin(a);q=[(0,-.12),(.18,.10),(.34,.30),(.40,.62),(.44,.94),(.52,1.),(1.,1.02)];k=len(q);V=np.zeros((n+1,k,3));e=ss(.42,.60,.5+.62*N1(c*2.6+5,s_*2.6+5));e=.10+.90*e*(.62+.38*np.floor(3*(.5+.5*N1(c*1.7+15,s_*1.7+9)))/2.)
    for j,(t,h) in enumerate(q): R=R0+(R1-R0)*t+7*N2(c*9+9,s_*9+j*.5+9)+16*N2(c*3+1,s_*3+2);V[:,j]=np.stack([s_*R,H*e*h*(1+.05*N2(c*30+j,s_*30))-2.,c*R],1)
    A,B=n+1,k;I,J=np.meshgrid(np.arange(n),np.arange(k-1),indexing='ij');I,J=I.ravel(),J.ravel();a_,b,d,f=I*B+J,(I+1)*B+J,(I+1)*B+J+1,I*B+J+1;F=np.concatenate([np.stack([a_,b,d],1),np.stack([a_,d,f],1)]);P=V.reshape(-1,3);nn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);w=(nn*(P[F].mean(1)*[1,0,1]*-1+[0,60,0])).sum(1)<0;F[w]=F[w][:,::-1];g=rocky(P,F,ss(.75,.95,vnorm(P,F)[:,1]),'dca878',flat=.8);g.U*=.12;return g
def land(M):
    pcs=rockwall(ROCK,15.,8,step=2.5,piece=16,taper=(16,18),back=7.,lean=.20,amp=2.6,line=0)
    for i,g in enumerate(pcs):
        g.fin();g.T=g.T/hx('c6ccd6')*hx('e2b184')*1.04;g.U=g.U*.42
        M.put(('uniq','rockw',i),lambda g=g:g,mv())
    keep=lambda x,z:(~((x>SITE[0]+1.5)&(x<SITE[2]-1.5)&(z>SITE[1]+1.5)&(z<SITE[3]-1.5)))&(lake(x,z)*88<5.)&~((_pd(x,z)<4.5)&(x>-64)&(z<70)&(z>-72))
    T,n=sandf(grid_(-190,232,-68,60,6.4),grid_(-196,190,-84,70,6.4),keep)
    for i,g in enumerate(T): M.put(('uniq','field',i),lambda g=g:g,mv())
    pk=mesas(3).fin();m_=np.abs(pk.V[:,[0,2]]).max(1);pk.V[:,[0,2]]*=np.minimum(1,248./m_)[:,None] # places are kept in 1/128 m, up to 256 m
    c=pk.V[pk.F].mean(1);an=np.arctan2(c[:,0],c[:,2])
    for i in range(8):
        k=(an>=-np.pi+i*np.pi/4)&(an<-np.pi+(i+1)*np.pi/4)
        if k.any(): f=pk.F[k];u,j=np.unique(f,return_inverse=True);o=G();o.add(pk.V[u],pk.N[u],pk.U[u],j.reshape(-1,3),'rock',pk.T[u]);o.fin();o.Sn=pk.Sn[u];M.put(('uniq','peaks',i),lambda o=o:o,mv())
    # palms on the shores and behind the walls
    r=np.random.default_rng(6);C={};lib=[palmF(6.+i*.9,i,9).fin() for i in range(5)];Pn=[];m=0;N=VN(71)
    for _ in range(6000):
        x,z=r.uniform(-120,226),r.uniform(-150,130);L=float(lake(np.array(x),np.array(z))*88);ds=math.hypot(max(SITE[0]-x,x-SITE[2],0),max(SITE[1]-z,z-SITE[3],0))
        if ds<2.5 or L>-1.5 or float(_pd(np.array(x),np.array(z)))<8 or (x<-60 and z<80): continue
        y=float(height(np.array(x),np.array(z)));p=.9*ss(26,4,-L)+.55*ss(30,4,ds)*(z>60 or z<-76)
        if r.random()>p or N(x/19.,z/19.)<-.25 or any(math.hypot(x-a,z-b)<3.1 for a,b in Pn): continue
        Pn.append((x,z));k=(int((x+400)//44),int((z+400)//44));g=C.setdefault(k,G());g.join(lib[int(r.integers(5))],mv(x,y-.2,z,ry=float(r.uniform(0,6.28)),s=float(r.uniform(.8,1.25))),t=np.ones(3)*float(r.uniform(.84,1.06)));m+=1
        if m>=230: break
    for k,g in C.items(): M.put(('uniq','forest')+k,lambda g=g:g,mv())
    print('palms',m,'field',n,'rocks',sum(len(g.F) for g in pcs),'mesas',len(pk.F))
# ---------------------------------------------------------------- water
def _sea():
    import map3 as m
    cut=lambda S,st:sorted(set(round(float(v),3) for a,b in zip(sorted(S)[:-1],sorted(S)[1:]) for v in np.linspace(a,b,max(1,int(math.ceil((b-a)/st)))+1)))
    X=cut({q[i] for q in m.WAT for i in (0,2)}|{54.},2.2);Z=cut({q[i] for q in m.WAT for i in (1,3)}|{-25.,-20.5,-36.,-40.,-58.,56.},2.2);X+=[55.2,57,59.5,63,67,71,76,83,92,104,118,135,155,178,204];Z=[-110,-96,-84,-74,-66]+Z+[60,66,74,84,96]
    W_=np.array(m.WAT)
    def on(x,z):
        k=np.zeros(x.shape,bool)
        for a,b,c,d in W_: k|=(x>a)&(x<c)&(z>b)&(z<d)
        k&=~((np.abs(x)<4.4)&(np.abs(z-2.)<4.4));return k|((x>54.)&(lake(x,z)*88>-7)&~((x<67)&(z>-25)&(z<-20.5)))
    return dict(y=-.35,X=X,Z=Z,on=on,clear=lambda x,z:np.where(x<54.01,.60,np.clip(.34*(1-(x-54.)/3.),0,1)))
class _L(dict):
    """made when it is asked for the first time"""
    def _f(s):
        if not len(s.keys()): dict.update(s,_sea())
        return s
    def __getitem__(s,k):
        if not dict.__len__(s): dict.update(s,_sea())
        return dict.__getitem__(s,k)
SEA=_L()
SOFT={'girdO','big','tentB','acap','arck','LlampO','LlampO2','LlampO3','LlampM','LlampL','Lchand','LchandB','boug','lily','reed','carpA','carpB','carpS','cush','monst','bougt','curb','rlr','rlw','rlb','srO','arcm','arce','garl','fest','barch','sdome','squin','palmO','palmT','palmL','hedge2','hedge3','hedgeL','banan','citrus','citrbig','cypr','cyprS','kiosk','parasol','perg'}
from map3q import props
