"""«Завод»: signs, windows without glass, roof frames, everything that stands round the works"""
from facx import *
from kit6 import *
from kitr import chimney,pylon
from kitz import steam
from kit3 import cable
import place
SOFT={'uniq','tree6','bus6','steam','skyl','winT','pipes6','cable','crane6','hook6','magn6','crab6','truss6','duct6','mosa','clock6','fdec','pbox','crail6','rail6','srail6','gcr6','monit'}
def arch_ax(b,y,h,M):
    """'z' when the opening goes through the wall along z, else 'x'"""
    x0,z0,x1,z1=b;ym=y+h*.4;zc,xc=(z0+z1)/2,(x0+x1)/2;f=lambda P:not solid_at(M,P);a=f((xc,ym,z0-.05))+f((xc,ym,z1+.05));c=f((x0-.05,ym,zc))+f((x1+.05,ym,zc));return 'z' if a>=c else 'x'
def pre(M):
    F=M.fix;sg=lambda k,w,h:(lambda s,p,u,v:(s.wput(p,u,v,('sgnP',k,w),lambda:sgnP(k,w,h),lm=0,li=1),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+h+.1))))
    dc=lambda k,w,h=None,t=None,r=0.:(lambda s,p,u,v:(s.decal(p,u,v,w,h or w,k,None,hx(t) if t else W,rot=r),p.det.append((u-w/2-.1,u+w/2+.1,v-.1,v+(h or w)+.1))))
    def mos(w,h):
        def f(s,p,u,v):
            strip(s,p,u-w/2-.12,u+w/2+.12,v-.12,v+h+.12,0,.05,'conc',hx('d8d0c0'),skip='k');z=chat(p,u,v+h/2);uv=atl('mosa');P=[(u-w/2,v),(u+w/2,v),(u+w/2,v+h),(u-w/2,v+h)];s.g.add([s.pt(p,a,b,.056) for a,b in P],np.tile(p.Nn,(4,1)),uv,[(0,1,2),(0,2,3)],'atl',W,c=z[4],q=[(a-z[0],b-z[2]) for a,b in P]);p.det.append((u-w/2-.2,u+w/2+.2,v-.2,v+h+.2))
        return f
    for x,z,y,sd,k,w,h in ((0.,48.6,4.7,'s','s_zavod',8.4,2.1),(-.0,48.6,3.05,'s','s_proh',3.,1.) if 0 else (.2,48.6,2.95,'s','s_proh',2.7,.9),(25.,14.8,3.05,'w','s_yid',2.7,.9),(34.,10.,2.8,'n','s_yid',2.4,.8),(-19.,-11.5,4.3,'e','s_lyv',4.4,1.1),(-43.5,6.,4.72,'s','s_lyv',3.4,.85),(19.,-3.5,4.3,'w','s_prok',4.4,1.1),(46.,6.,4.3,'s','s_prok',4.,1.),(-20.,-48.8,3.9,'e','s_turb',4.,1.),(20.,-48.8,3.9,'w','s_sklad',3.,1.),
        (6.4,-32.,3.1,'s','s_nas',3.4,.85),(2.9,-43.,3.,'n','s_nas',3.4,.85),(0.,25.,2.75,'s','s_dysp',2.8,.7),(-22.9,12.,3.75,'n','s_rem',3.4,.85),(-13.,26.,3.35,'e','s_rem',3.,.75),(12.6,17.9,2.65,'w','s_lab',2.4,.6),(21.4,24.9,2.65,'e','s_lab',2.4,.6),(-20.6,48.,3.85,'s','s_gar',3.,.75),(31.8,40.,3.,'s','s_roz',2.8,.7),(-49.6,38.4,1.5,'s','s_bruh',3.4,.85),(0.,-61.,3.5,'s','s_upr',4.4,1.1),
        (-19.,-7.4,1.6,'e','s_hot',2.1,.7),(-39.3,6.,2.,'s','s_kask',1.3,.98),(36.6,-32.,1.7,'n','s_kask',1.3,.98),(-12.,-33.2,1.7,'w','s_volt',1.1,.82),(-48.4,-39.6,2.,'n','s_volt',1.,.75) if 0 else (-41.6,-36.,1.7,'s','s_volt',1.1,.82),(20.,-45.6,1.7,'w','s_smoke',1.2,.6),(-16.6,48.,1.7,'s','s_smoke',1.2,.6),(20.,.8,1.7,'w','s_hot',2.1,.7) if 0 else (43.,6.,1.7,'s','s_kask',1.2,.9),(-14.,31.,1.6,'w','s_vkz',2.,.5) if 0 else (-27.,19.7,1.7,'e','s_vkz',2.,.5),(26.,19.4,2.2,'e','s_yid',2.1,.7)): F(x,z,y,sd,sg(k,w,h))
    F(25.,34.6,1.15,'w',mos(8.4,3.15));F(25.,12.2,1.2,'w',sg('menu',.84,1.12))
    F(19.,-17.,7.0,'w',dc('slog',12.6,3.78,'f0e4cc'));F(-19.,4.4,99.,'e',dc('slog',8.2,2.4,'e8dcc4')) if 0 else None
    for x,z,y,sd,k,w in ((-19.,-15.6,2.2,'e','A',1.8),(-39.2,6.,3.2,'s','A',1.7) if 0 else (-48.2,6.,2.3,'s','A',1.9),(-31.6,-32.,2.1,'n','A',1.7),(-28.4,11.,1.5,'e','A',1.2) if 0 else (-13.,22.6,2.1,'e','A',1.6),(-28.,13.9,2.1,'w','A',1.4),(-6.2,25.,99.,'s','A',1.),(19.,-7.8,2.2,'w','B',1.8),(36.,6.,2.2,'s','B',1.8) if 0 else (41.4,6.,2.2,'s','B',1.7),(43.6,-32.,2.1,'n','B',1.7),(25.,29.,99.,'w','B',1.),(12.6,20.6,2.,'w','B',1.4),(21.4,17.6,2.,'e','B',1.4),(28.4,40.,1.9,'s','B',1.6)): F(x,z,y,sd,dc(k,w))
    rv=lambda w,h:(lambda s,p,u,v:p.det.append((u-w/2,u+w/2,v-.1,v+h))) # nothing by chance behind these
    for x,z,y,sd,w,h in ((-28.,24.3,.1,'w',5.4,3.6),(-27.,24.3,.1,'e',5.4,3.6),(-55.,-52.6,.1,'e',4.6,2.4),(-55.,-47.4,.1,'e',4.6,2.4),(-37.,-37.,.1,'n',3.4,2.4),(-20.,-18.6,.1,'w',2.6,2.2),(-55.,-13.2,1.6,'e',3.4,2.6)): F(x,z,y,sd,rv(w,h))
    F(5.9,48.6,5.0,'s',lambda s,p,u,v:(s.wput(p,u,v,('clk6',),clk6,lm=0,li=1),p.det.append((u-1.,u+1.,v-.1,v+1.9))))
def clk6():
    g=G();disc(g,0,.85,.06,.86,(0,0,1),'metal',GRF*1.3,.4,20,'z');g.quad((-.8,.05,.075),(.8,.05,.075),(.8,1.65,.075),(-.8,1.65,.075),'atl',W,uv=atl('clock'),k=2.);return g
def windows(M):
    import map6 as m
    for i,(x0,z0,x1,z1,y,h,gl,lit) in enumerate(m.WIN):
        if not gl: continue
        ex=arch_ax((x0,z0,x1,z1),y,h,M);w=round((x1-x0) if ex=='z' else (z1-z0),2);M.put(('winT',w,h,gl,i%3),lambda w=w,h=h,gl=gl,i=i:winT(w,h,('4c6a5c','3a4a52','8a8f8c')[0 if gl==2 else 1],i%3),mv((x0+x1)/2,y,(z0+z1)/2,ry=0. if ex=='z' else math.pi/2))
def roofs(M):
    import map6 as m
    for x,z,L,y in m.ROOF:
        if L>0: M.put(('skyl',3.2,L),lambda L=L:skyl(3.2,L),mv(x,y,z))
        elif L==-18.: M.put(('skyl',3.6,18.),lambda:skyl(3.6,18.),mv(x,y,z,ry=math.pi/2))
        else: M.put(('skyl',3.6,16.),lambda:skyl(3.6,16.),mv(x,y,z,ry=math.pi/2))
def land(M):
    big=lambda k,f,x,z,a=0.,y=0.,s=1.: M.put(('uniq',)+k,f,mv(x,y,z,ry=R_(a),s=s))
    big(('hills6',),lambda:hills(196.,244.,13.,17,72,('8a7a78','6c6474')),0,0,0,-1.)
    # ---- towers with steam north of the works, one more in the west
    big(('ctw',0),lambda:ctower(50.,20.,1),-34.,-128.);big(('ctw',1),lambda:ctower(50.,20.,2),26.,-138.);big(('ctw',2),lambda:ctower(46.,18.,3),-134.,-86.)
    # ---- blast furnace, stoves, conveyor
    big(('bfur',),lambda:bfurn(0),-114.,34.,90);[big(('hsto',),lambda:hstove(30.,3.4),x,z,a) for x,z,a in ((-122.,58.,90),(-113.,60.,90),(-104.,62.,90))]
    big(('cvg',0),lambda:convg(64.,2.6,2.6,3.,30.,0),-140.,2.,-62.);[big(('tre',h),lambda h=h:trest(h,2.6),x,z,28.) for x,z,h in ((-133.,-11.,9.) if 0 else (-147.2,15.6,9.),(-140.,2.,16.),(-132.6,-12.,23.))] if 0 else None
    big(('flr',),lambda:flaret(40.,0),-84.,-52.);big(('gash',),lambda:gasho(13.,24.,0),-150.,-34.) if 0 else big(('gash',),lambda:gasho(13.,24.,0),-88.,98.)
    for i,(x,z,H,R,c) in enumerate(((-80.,-24.,58.,2.3,'a8584a'),(-92.,2.,50.,2.1,'b89a86'),(84.,-26.,54.,2.2,'a8584a'),(108.,-10.,46.,2.,'b0a090'),(-50.,-84.,44.,1.9,'a8584a'),(52.,-86.,40.,1.8,'b0a090'),(112.,28.,62.,2.5,'a8584a'))): (big(('chim',i),lambda H=H,R=R,i=i,c=c:chimney(H,R,i,c),x,z),i in (0,2,5,6) and big(('chst',i),lambda R=R,i=i:steam(R*.62,20.+2*i,40+i,(-.58,.46,.52),'eec4a2','7c7490',(.9,0.,-.5),13,.5,(.8,2.1),0),x,z,0.,H+.6))
    big(('cyc',),lambda:cyclon(),-66.,-20.,90,0.) if 0 else None;big(('headf',),lambda:headfr(42.),156.,-60.,200);big(('slag',0),lambda:slagh(44.,26.,1),-166.,128.);big(('slag',1),lambda:slagh(52.,34.,2),172.,-128.);big(('slag',2),lambda:slagh(40.,22.,3),160.,96.);big(('slag',3),lambda:slagh(38.,18.,4),-176.,-150.)
    for x,z,y in ((-88.,-20.,13.),(-88.,-4.,13.),(80.,-30.,12.),(96.,-16.,12.)): big(('mon',),lambda:monit(14.,4.,1.8),x,z,0.,y)
    # ---- town behind the road
    for i,(x,z,a,nx,fl) in enumerate(((-58.,122.,178,12,9),(-12.,128.,182,14,9),(38.,120.,180,10,12),(76.,112.,190,12,9),(116.,92.,208,10,9),(-100.,132.,170,10,12),(10.,162.,180,16,9),(66.,158.,184,12,12),(-54.,166.,176,14,9),(124.,140.,200,12,9))): big(('pnl',i),lambda nx=nx,fl=fl,i=i:panelh(nx,fl,12.,i),x,z,a)
    for i,(x,z) in enumerate(((66.,74.),(104.,68.),(142.,60.),(180.,50.))): big(('pyl',),lambda:pylon(30.),x,z,78.)
    # ---- trees between the fence and the houses
    r=np.random.default_rng(12);n=0
    for i in range(60):
        x,z=r.uniform(-120,120),r.uniform(70,108)
        if (-64<x<-38 and z<88) or (62<x<96 and z<70) or any(math.hypot(x-a,z-b)<9 for a,b in ((66,74),(104,68),(-88,98))): continue
        M.put(('uniq','ftr',i%3),lambda i=i:tree6(i%3,6.5,2.8),mv(x,0,z,ry=r.uniform(0,6.28),s=r.uniform(.95,1.4)));n+=1
    for i,(x,z) in enumerate(((-24.,68.),(-12.,67.),(-1.,69.),(11.,67.),(23.,68.),(34.,66.),(46.,65.),(60.,52.),(61.,44.),(-60.,48.),(-61.,56.),(-46.,65.),(-34.,66.))): M.put(('uniq','ftr',i%3),lambda i=i:tree6(i%3,6.5,2.8),mv(x,0,z,ry=i*1.3,s=1.05+.06*(i%4)))
    # ---- low roofs that peep over the fences: tanks, pipe bridge along the west wall
    from kitr import otank
    for x,z,k in ((-70.,-4.,0),(-70.,-18.,1)) if 0 else (): big(('ot',k),lambda k=k:otank(5.6,8.,('dcdcd4','c4a890')[k],k),x,z)
