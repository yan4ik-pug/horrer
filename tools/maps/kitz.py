"""steel works 3: what stands round the works and on its roofs"""
from kity import *
from kitj import flames,alive
from kitr import lattice as _lat
from kitq import lattice
CTW=hx('cfc8b8')
def steam(R=9.,H=34.,seed=0,sun=(-.58,.46,.52),hot='ffdcb4',cold='8f86a8',lean=(.55,.0,-.35),n=8,wd=.62,grow=(.72,.62),pf=1):
    """cloud over a cooling tower or a chimney: round heaps with painted evening light, darker where they meet"""
    import trimesh
    g=G();r=rnd(seed);S=np.array(sun)/np.linalg.norm(sun);a,b=hx(hot),hx(cold);E=[]
    for i in range(n):
        t=i/(n-1);q=R*(grow[0]+grow[1]*t)*(.92+.16*r.random());c=np.array([lean[0]*H*t**1.5,H*t,lean[2]*H*t**1.5]);e=0. if i==0 else (.10 if pf else .42)*q;c=c+r.normal(size=3)*e;q=q*(1. if pf or i==0 else .80+.55*r.random());E.append((c,q,2 if pf else 1));m=(6 if i>1 else 3) if pf else 2;o=r.random()*6.28
        for k in range(m): an=o+k*6.283/m+.7*r.random();d=q*(wd+.34*r.random());s=q*(.26+.42*r.random()**1.4);E.append((c+np.array([math.cos(an)*d,(r.random()-.32)*q*.9,math.sin(an)*d]),s,2 if s>.46*q and pf else 1))
    for i,(c,q,u) in enumerate(E):
        m=trimesh.creation.icosphere(subdivisions=u,radius=1.);v=np.asarray(m.vertices);w=1+.05*np.sin(v@np.array([3.1,2.3,4.1])+i)+.035*np.sin(v@np.array([-5.3,6.1,4.7])+2*i);V=v*w[:,None]*q*np.array([1.,.92,1.])+c
        D=np.min([np.linalg.norm((V-e)/np.array([1.,.92,1.]),axis=1)/p for j,(e,p,_) in enumerate(E) if j!=i],0);F=np.asarray(m.faces);F=F[(D[F]>.96).any(1)]
        if not len(F): continue
        k=np.clip((D-.96)/.50,0,1);k=k*k*(3-2*k);l=np.clip(v@S*.60+.48,0,1)**1.1*(.50+.50*k);h=np.clip(v[:,1]*.5+.5,0,1);T=(b[None]*(.70+.34*h[:,None])*(1-l[:,None])+a[None]*l[:,None])*(.80+.20*k[:,None]);g.add(V,v,V[:,:2]*.1,F,'plain',T,k=-1.)
    return g
def ctower(H=48.,R=19.,seed=0,st=1):
    """cooling tower: thin shell on slanted legs, rings of the shuttering, stripes, steam"""
    g=G();n=36;y0=5.;yt=H*.76;rt=R*.60;c_=(yt-y0)/math.sqrt((R/rt)**2-1);f=lambda y:rt*math.sqrt(1+((y-yt)/c_)**2);Y=np.linspace(y0,H,11);r=rnd(seed)
    for i in range(10):
        t=CTW*(.90+.10*r.random())*(1-.10*(i>7));t=t if i not in(9,) else hx('b8483a');g.lathe([(f(Y[i]),Y[i]),(f(Y[i+1]),Y[i+1])],'conc',t,n)
    g.lathe([(f(H),H),(f(H)-.5,H),(f(H*.84)-.5,H*.84)],'conc',CTW*.62,n);g.lathe([(f(y0)+.5,y0-.5),(f(y0)+.5,y0+.3),(f(y0),y0+.5)],'conc',CTW*.85,n);g.lathe([(R*1.10,0),(R*1.10,1.1),(R*1.05,1.1),(R*1.05,.4),(0,.4)],'conc',CTW*.7,n)
    for i in range(n):
        a0,a1=i*6.283/n,(i+1)*6.283/n;p=lambda a,y,q:(q*math.cos(a),y,q*math.sin(a));bar(g,p(a0,0,R*1.03),p(a1,y0,f(y0)),.42,.42,'conc',CTW*.85,cap=False);bar(g,p(a1,0,R*1.03),p(a0,y0,f(y0)),.42,.42,'conc',CTW*.85,cap=False)
    for i in range(0,14): y=y0+1.5+i*2.8;q=f(y)+.35;bar(g,(-.30,y,q),(-.30,y+2.8,f(y+2.8)+.35),.08,.08,'metal',GRF,cap=False);bar(g,(.30,y,q),(.30,y+2.8,f(y+2.8)+.35),.08,.08,'metal',GRF,cap=False) if y+2.8<H else None
    if st: g.join(steam(f(H)*.74,H*.74,seed+4),mv(0,H-2.,0))
    return g
def plat(g,R,y,x=0.,z=0.,w=1.1,n=18,c=None):
    """round platform with a rail"""
    c=GRF*1.5 if c is None else c;g.lathe([(R,y-.14),(R+w,y-.14),(R+w,y),(R,y)],'metal',c,n,c=(x,z));a=np.linspace(0,6.283,n+1)
    for h in (.55,1.1): g.tube([(x+(R+w-.06)*math.cos(q),y+h,z+(R+w-.06)*math.sin(q)) for q in a],.035,'metal',YEL,3,cap=False)
    for q in a[:-1:2]: pp(g,[(x+(R+w-.06)*math.cos(q),y,z+(R+w-.06)*math.sin(q)),(x+(R+w-.06)*math.cos(q),y+1.1,z+(R+w-.06)*math.sin(q))],.035,'metal',YEL,3)
def bfurn(seed=0):
    """blast furnace with its pipes, dust catcher, skip bridge; tapping side at +z"""
    g=G();c=RIV*.95;T=hx('8a5a48');g.box(-9,9,0,5.2,-7,9,'conc',CON*.85);g.box(-9.2,9.2,5.2,5.5,-7.2,9.2,'metal',GRF)
    [g.box(x-.4,x+.4,.0,5.2,9.0,9.12,'conc',CON*.7) for x in (-8,-4,0,4,8)];g.lathe([(5.0,5.4),(5.0,9.2),(5.6,9.8),(5.7,12.),(4.9,17.),(4.0,24.),(3.5,29.),(3.5,31.),(2.4,33.4),(1.1,34.2),(1.1,37.)],'rivet',c,26);a=np.linspace(0,6.283,25);g.tube([(7.1*math.cos(q),9.6,7.1*math.sin(q)) for q in a],.62,'rivet',T*1.4,9,cap=False)
    for i in range(12): q=i*6.283/12+.2;pp(g,[(6.9*math.cos(q),9.2,6.9*math.sin(q)),(5.6*math.cos(q),7.6,5.6*math.sin(q)),(4.9*math.cos(q),7.4,4.9*math.sin(q))],.20,'metal',T,6)
    for y,q in ((12.4,5.5),(17.2,4.8),(22.,4.1),(29.4,3.4)): plat(g,q,y,w=1.5,n=22)
    for i in range(6): q=i*6.283/6+.5;bar(g,(7.6*math.cos(q),5.4,7.6*math.sin(q)),(5.2*math.cos(q),29.4,5.2*math.sin(q)),.55,.55,'metal',GRF*1.5,cap=False)
    # uptakes and the big slanted pipe
    for i in range(4): q=.785+i*1.571;ca,sa=math.cos(q),math.sin(q);g.tube([(2.6*ca,31.5,2.6*sa),(3.2*ca,34.5,3.2*sa),(3.2*ca,42.,3.2*sa),(1.4*ca,45.5,1.4*sa),(0,46.6,0)],.62,'rivet',c*.95,9)
    g.lathe([(.9,45.6),(.9,49.),(1.2,49.2),(0,49.6)],'rivet',c*.8,12);g.tube([(0,46.,0),(-4.,45.,0),(-15.,24.,0),(-16.,20.,0)],1.05,'rivet',c,12);g.lathe([(.8,9.),(1.4,10.),(3.4,13.6),(3.4,19.),(1.05,21.4)],'rivet',c*.95,18,c=(-16,0));[bar(g,(-16+sx*2.6,0,sz*2.6),(-16+sx*2.4,14,sz*2.4),.45,.45,'metal',GRF*1.4) for sx in (-1,1) for sz in (-1,1)];plat(g,3.4,16.,-16.,0.)
    # skip bridge
    A,B=np.array([4.,1.,-26.]),np.array([1.,38.,-1.]);lattice(g,A,B,2.4,2.4,12,GRF*1.6,.13,(0,1,0));bar(g,(-3,0,-15),(0,17.2,-15),.5,.5,'metal',GRF*1.4);bar(g,(7,0,-15),(4.4,17.2,-15),.5,.5,'metal',GRF*1.4);g.box(-2.2,3.,37.,41.,-3.,1.6,'corr',hx('9a8a78'))
    # glow under the roof of the casting floor, roof on posts
    g.box(-3.,3.,5.52,5.6,5.2,8.8,'plain',heat(.35),k=-1.);[g.box(x-.25,x+.25,5.4,11.,8.6,9.1,'metal',GRF*1.3) for x in (-8.6,0,8.6)];g.quad((-9.5,11.,9.8),(9.5,11.,9.8),(9.5,14.,4.6),(-9.5,14.,4.6),'corr',hx('8a7a70'));g.quad((9.5,10.9,9.8),(-9.5,10.9,9.8),(-9.5,13.9,4.6),(9.5,13.9,4.6),'corr',hx('5a4a44'));return g
def hstove(H=30.,R=3.4,seed=0):
    """hot-blast stove: tall cylinder with a dome"""
    g=G();c=RIV*1.0;P=[(R*1.05,0),(R*1.05,.8),(R,.8),(R,H-R)]+[(R*math.cos(a),H-R+R*math.sin(a)) for a in np.linspace(.2,1.571,6)];g.lathe(P,'rivet',c,20)
    for y in (H*.33,H*.66,H-R): plat(g,R,y,w=1.0,n=18);ringf(g,R,y+.6,20,.3,SOO,.06,'rivet')
    g.lathe([(.5,H-.2),(.5,H+1.2),(.8,H+1.2),(.8,H+1.5),(0,H+1.7)],'metal',GRF*1.3,10);g.tube([(R-.2,4.,0),(R+2.,4.,0)],.7,'rivet',c*.8,10);g.tube([(0,6.5,R-.2),(0,6.5,R+1.8)],.45,'rivet',c*.8,8);return g
def flaret(H=38.,seed=0):
    """burning gas on a mast"""
    g=G();[lattice(g,(0,a,0),(0,b,0),w0,w1,n,GRF*1.6,.09,(0,0,1)) for a,b,w0,w1,n in ((0,H*.55,3.6,1.6,6),(H*.55,H-2,1.6,1.2,5))];g.tube([(0,0,0),(0,H,0)],.28,'metal',hx('b8483a'),8);g.lathe([(.28,H-1.4),(.55,H-1.0),(.55,H-.1),(.45,H)],'metal',GRF,10);F=flames(1.1,5.2,seed,8);K=G();K.join(F);g.join(K,mv(0,H-.3,0));return alive(g)
def panelh(nx=10,fl=9,d=12.,seed=0,c=None):
    """house of concrete panels, along x, front +z; some windows are lit"""
    g=G();r=rnd(seed);c=(hx('d8d0c0'),hx('c4c8c8'),hx('d0bca4'),hx('b8c0b4'))[seed%4] if c is None else hx(c);bw,fh=3.2,2.8;w=nx*bw;H=fl*fh+1.;g.box(-w/2,w/2,0,H,-d/2,d/2,'conc',c,skip='b');g.box(-w/2-.15,w/2+.15,H,H+.5,-d/2-.15,d/2+.15,'conc',c*.8,skip='b');[g.box(x-1.4,x+1.4,H+.5,H+2.6,-1.8,1.8,'brick',hx('c8a898'),skip='b') for x in np.linspace(-w/2+bw*1.5,w/2-bw*1.5,max(1,nx//5))]
    lit=lambda:r.random()<.30;wa=hx('ffd48c');gl=GLS*1.25;st=[int(q) for q in np.linspace(1,nx-2,max(1,nx//4))]
    for s in (-1,1):
        z=s*d/2;Q=lambda x0,x1,y0,y1,t,k,o=.03:g.quad(*([(x0,y0,z+s*o),(x1,y0,z+s*o),(x1,y1,z+s*o),(x0,y1,z+s*o)] if s>0 else [(x1,y0,z+s*o),(x0,y0,z+s*o),(x0,y1,z+s*o),(x1,y1,z+s*o)]),'plain',t,n=(0,0,float(s)),k=k)
        for i in range(nx):
            x=-w/2+(i+.5)*bw
            for j in range(fl):
                y=1.+j*fh+.9;L=lit();t=wa*(.75+.35*r.random()) if L else gl;Q(x-.95,x+.95,y,y+1.4,t,-1. if L else .8)
            if i%3==1 and s>0 and i not in st: g.box(x-1.35,x+1.35,3.7,1.+fl*fh-.3,z,z+1.0,'conc',c*.93,skip='k');[Q(x-1.2,x+1.2,1.+j*fh+1.1,1.+j*fh+2.3,wa*(.7+.4*r.random()) if r.random()<.25 else gl,-1. if r.random()<.25 else .8,1.03) for j in range(1,fl)]
        for j in range(1,fl): y=1.+j*fh;Q(-w/2,w/2,y-.06,y+.06,c*.62,0,.02)
    for s in (-1,1):
        x=s*w/2
        for j in range(fl):
            y=1.+j*fh+.9;L=lit();P=[(x+s*.03,y,-s*-.7),(x+s*.03,y,-s*.7),(x+s*.03,y+1.4,-s*.7),(x+s*.03,y+1.4,-s*-.7)];g.quad(*P,'plain',wa*.9 if L else gl,n=(float(s),0,0),k=-1. if L else .8)
    return g
def headfr(H=40.,seed=0):
    """tower over a shaft with two wheels"""
    g=G();c=hx('8a4a38');[bar(g,(sx*4,0,sz*3),(sx*1.4,H,sz*1.4),.7,.7,'metal',c) for sx in (-1,1) for sz in (-1,1)];n=7
    for i in range(n):
        y0,y1=H*i/n,H*(i+1)/n;q=lambda y,a,b:a+(b-a)*y/H
        for s in (-1,1): bar(g,(-q(y0,4,1.4),y0,s*q(y0,3,1.4)),(q(y1,4,1.4),y1,s*q(y1,3,1.4)),.22,.22,'metal',c,cap=False);bar(g,(q(y0,4,1.4),y0,s*q(y0,3,1.4)),(-q(y1,4,1.4),y1,s*q(y1,3,1.4)),.22,.22,'metal',c,cap=False);bar(g,(-q(y1,4,1.4),y1,s*q(y1,3,1.4)),(q(y1,4,1.4),y1,s*q(y1,3,1.4)),.26,.26,'metal',c,cap=False)
    for s in (-1,1): bar(g,(18,0,s*2.4),(1.4,H-.5,s*1.4),.8,.8,'metal',c);
    for i in range(6): t=(i+.5)/6;x=18+(1.4-18)*t;y=(H-.5)*t;bar(g,(x,y,-2.4+t),(x,y,2.4-t),.3,.3,'metal',c)
    g.box(-2.4,3.4,H,H+.4,-2.2,2.2,'metal',GRF)
    for s in (-1,1):
        K=G();a=np.linspace(0,6.283,25);K.tube([(2.6*math.cos(q),2.6*math.sin(q),0) for q in a],.18,'metal',GRF*1.4,5,cap=False);[K.tube([(0,0,0),(2.6*math.cos(q),2.6*math.sin(q),0)],.07,'metal',GRF*1.4,4,cap=False) for q in a[:-1:3]];g.join(K,mv(.4,H+3.2,s*1.0));pp(g,[(-2.2,H+3.2,s),(-2.2,2,s)],.05,'metal',INK,4);pp(g,[(.9,H+5.7,s),(26,2,s*1.2)],.05,'metal',INK,4)
    g.box(-1.6,2.6,H+.4,H+.8,-1.9,1.9,'metal',c);[bar(g,(sx*2.2+.4,H+.4,z),(.4,H+3.2,z),.24,.24,'metal',c) for sx in (-1,1) for z in (-1.7,1.7)];g.box(5,22,0,8,-7,7,'brick',hx('c8a090'),skip='b') if 0 else None;return g
def gasho(R=13.,H=24.,seed=0,c='8fa39c'):
    """gas holder: bell in a ring of posts"""
    g=G();c=hx(c);g.lathe([(R,0),(R,H*.72)]+[(R*math.cos(a),H*.72+R*.24*math.sin(a)) for a in np.linspace(.15,1.571,6)],'rivet',c*1.25,30)
    for i in range(12): a=i*6.283/12;x,z=(R+1.1)*math.cos(a),(R+1.1)*math.sin(a);bar(g,(x,0,z),(x,H,z),.5,.5,'metal',hx('a8503c'))
    A=np.linspace(0,6.283,13)
    for y in (H*.34,H*.67,H-.2): g.tube([((R+1.1)*math.cos(q),y,(R+1.1)*math.sin(q)) for q in A],.2,'metal',hx('a8503c'),4,cap=False)
    return g
def slagh(R=40.,h=16.,seed=0):
    """hill of slag"""
    g=G();r=rnd(seed);n=26;m=7;ph=r.random(6)*6.28;V=[(0,h,0)];U=[(0,0)];T=[hx('6a5a54')]
    for j in range(1,m+1):
        s=j/m
        for i in range(n): a=i*6.283/n;q=R*(.32+.68*s if j>1 else .30)*(1+.10*math.sin(3*a+ph[0])+.06*math.sin(7*a+ph[1]));y=h*(1-max(0,(s-.2)/.8))**.9*(1+.04*math.sin(5*a+ph[2]+j));V.append((q*math.cos(a),y if j<m else -.5,q*math.sin(a)));U.append((q*math.cos(a)*.15,q*math.sin(a)*.15));T.append((hx('5e504c'),hx('74635a'),hx('4c4446'))[int(r.integers(3))]*(.9+.2*r.random()))
    F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[t for j in range(m-1) for i in range(n) for t in ((1+j*n+i,1+j*n+(i+1)%n,1+j*n+(i+1)%n+n),(1+j*n+i,1+j*n+(i+1)%n+n,1+j*n+i+n))];V=np.array(V);N_=vnorm(V,np.array(F));N_=N_ if N_[0][1]>0 else -N_;g.add(V,N_,U,F,'gravel',np.array(T));return g
def gcrane(span=24.,H=9.,seed=0,tx=2.,c=None):
    """gantry crane along x: A-shaped legs, two lattice girders, trolley, cab"""
    g=G();c=hx('c8862a') if c is None else hx(c);L=span+7
    for z in (-1.3,1.3): lattice(g,(-L/2,H+.9,z),(L/2,H+.9,z),1.3,1.3,14,c,.09,(0,1,0))
    for s in (-1,1):
        x=s*span/2
        for z in (-1,1): bar(g,(x,.75,z*3.2),(x,H+.3,z*1.3),.42,.42,'metal',c);bar(g,(x,.75,z*3.2),(x-s*0,.75,z*3.2+.01),.1) if 0 else None;g.box(x-.30,x+.30,.12,.72,z*3.2-1.,z*3.2+1.,'metal',GRF*1.3,.04);[rcyl(g,(x-.12,.28,z*3.2+q),(x+.12,.28,z*3.2+q),.28,'metal',STL,12) for q in (-.6,.6)]
        bar(g,(x,1.0,-3.0),(x,1.0,3.0),.30,.30,'metal',c);bar(g,(x,H*.55,-2.15),(x,H*.55,2.15),.26,.26,'metal',c);g.box(x-.3,x+.3,H-.1,H+.28,-1.7,1.7,'metal',c*.9)
    g.box(tx-1.2,tx+1.2,H+1.62,H+1.9,-1.8,1.8,'metal',STL,.02);rcyl(g,(tx,H+2.4,-1.),(tx,H+2.4,1.),.45,'metal',GRF*1.5,16);g.join(motorb(.26,.8),mv(tx+.9,H+1.9,.4,ry=math.pi/2));g.box(-span/2+1.2,-span/2+3.,H-1.9,H+.2,1.5,3.1,'metal',c,.04);g.box(-span/2+1.18,-span/2+3.02,H-1.2,H-.3,1.62,3.112,'plain',GLS,skip='tb',k=.9);dec(g,'num07',0,H+.55,1.5,1.2,1.3+.72) if 0 else None;return g
def monit(L=9.,w=3.2,h=1.5,seed=0):
    """lantern on a roof over a slit, along z, y=0 the roof"""
    g=G();c=GRE*.9;n=max(2,round(L/1.5));r=rnd(seed);g.box(-w/2-.10,w/2+.10,-.02,.30,-L/2-.1,-L/2,'corr',GAL);g.box(-w/2-.10,w/2+.10,-.02,.30,L/2,L/2+.1,'corr',GAL)
    for s in (-1,1):
        x=s*w/2;g.box(*sorted((x,x+s*.10)),-.02,.30,-L/2,L/2,'corr',GAL)
        for i in range(n+1): z=-L/2+L*i/n;g.box(x-.05,x+.05,.30,h,z-.05,z+.05,'metal',c)
        for y in (.32,h*.62,h-.03): g.box(x-.03,x+.03,y-.03,y+.03,-L/2,L/2,'metal',c)
        for i in range(n):
            z0,z1=-L/2+L*i/n+.05,-L/2+L*(i+1)/n-.05
            if r.random()<.45: P=[(x+s*.02,.34,z0),(x+s*.02,.34,z1),(x+s*.26,h*.60,z1),(x+s*.26,h*.60,z0)] if 0 else None
    for q in (-1,1): a,b=(q*(w/2+.35),h-.02),(0,h+.55);P=[(a[0],a[1],L/2+.3),(a[0],a[1],-L/2-.3),(b[0],b[1],-L/2-.3),(b[0],b[1],L/2+.3)];P=P if q>0 else P[::-1];g.quad(*P,'corr',hx('a8aeb0'));P=[(p[0],p[1]-.05,p[2]) for p in P[::-1]];g.quad(*P,'corr',hx('8a9092'))
    for z,s in ((-L/2,-1),(L/2,1)): V=[(-w/2-.1,.3,z),(w/2+.1,.3,z),(w/2+.1,h,z),(0,h+.5,z),(-w/2-.1,h,z)];F=[(0,1,2),(0,2,3),(0,3,4)];F=F if s>0 else [f[::-1] for f in F];g.add(V,np.tile((0,0,float(s)),(5,1)),[(v[0],v[1]) for v in V],F,'corr',GAL);g.add([(a,b,c_-s*.03) for a,b,c_ in V],np.tile((0,0,-float(s)),(5,1)),[(v[0],v[1]) for v in V],[f[::-1] for f in F],'corr',GAL*.8)
    return g
def cyclon(n=2,seed=0,H=9.):
    """dust cyclones on a frame with a fan and a pipe"""
    g=G();c=hx('9aa39c');w=n*2.2;[g.box(x-.12,x+.12,0,4.6,z-.12,z+.12,'metal',GRF*1.5) for x in (-w/2,w/2) for z in (-1.1,1.1)];g.box(-w/2-.1,w/2+.1,4.5,4.7,-1.2,1.2,'metal',GRF*1.5)
    for i in range(n): x=-w/2+(i+.5)*2.2;g.lathe([(.18,1.7),(.18,2.2),(.95,5.0),(.95,7.4),(.34,7.4),(.34,8.4)],'metal',c,16,c=(x,0));g.lathe([(.9,1.0),(.9,1.6),(.2,1.7)][::1],'rivet',ORN*.8,12,c=(x,0)) if 0 else None
    g.tube([(-w/2+1.1,8.2,0),(-w/2+1.1,H-.2,0),(w/2-1.1,H-.2,0),(w/2+1.2,H-.6,0),(w/2+1.4,1.6,0)],.36,'metal',c*.95,10);g.box(w/2+.8,w/2+2.,0,1.7,-.6,.6,'metal',BLU,.06);[bar(g,(-w/2,.6,z),(w/2,4.2,z),.10,.10,'metal',GRF*1.4) for z in (-1.1,1.1)];return g
def busm(seed=0,c='c8482c'):
    """town bus, front at +z, 8.4 m"""
    g=G();c=hx(c);cr=hx('ece2c8');L=8.4;Y=[(-4.2,1.45,1.12,1.25,.95,5),(-4.05,1.5,1.24,1.42,1.05,6),(4.0,1.5,1.24,1.42,1.05,6),(4.2,1.42,1.14,1.26,.92,5)]
    def paint(z,a):
        q=abs((a+180)%360-180);up=a>18 and a<162
        return (cr,.5) if up else (c,.5)
    loft(g,Y,paint,28,'metal');g.box(-1.245,1.245,1.42,1.52,-4.0,4.0,'metal',cr*.9,skip='tb') if 0 else None
    for s in (-1,1):
        for i in range(7):
            z0=-3.85+i*1.08;g.box(*sorted((s*1.20,s*1.252)),1.72,2.46,z0+.05,z0+1.02,'plain',GLS*1.1,.03,k=.95)
        for z in (-2.5,2.55): rcyl(g,(s*.95,.47,z),(s*1.23,.47,z),.47,'plain',INK,18);rcyl(g,(s*1.2,.47,z),(s*1.255,.47,z),.25,'metal',hx('d8d2c0'),12);K=G();K.tube([(0,.47+.56*math.sin(q),z+.56*math.cos(q)) for q in np.linspace(-.1,3.24,9)],.05,'metal',c*.7,5);g.join(K,mv(s*1.235,0,0))
        g.box(*sorted((s*1.235,s*1.262)),.62,.70,-4.0,4.0,'metal',STL) if 0 else None
    for z in (3.35,-.55): g.box(1.225,1.268,.62,2.5,z-.42,z+.42,'metal',c*.9,.02);g.box(1.262,1.276,1.3,2.38,z-.36,z-.03,'plain',GLS,k=.95);g.box(1.262,1.276,1.3,2.38,z+.03,z+.36,'plain',GLS,k=.95)
    g.box(-1.05,1.05,1.55,2.55,4.10,4.215,'plain',GLS*1.05,.04,k=.95);g.box(-.95,.95,1.75,2.45,-4.215,-4.1,'plain',GLS*1.05,.04,k=.95);[g.box(x-.03,x+.03,1.55,2.55,4.2,4.23,'metal',cr) for x in (0,)];[disc(g,s*.82,.95,4.23,.15,(0,0,1),'plain',hx('fff2cc'),0,12,'z',STL*1.4) for s in (-1,1)];[g.box(s*.85-.12,s*.85+.12,.85,1.05,-4.23,-4.2,'plain',hx('c03020')) for s in (-1,1)];g.box(-1.15,1.15,.50,.68,4.16,4.32,'metal',STL*1.3,.03);g.box(-1.15,1.15,.50,.68,-4.32,-4.16,'metal',STL*1.3,.03);dec(g,'s_zup',.0,2.56,.40,.26,4.19) if 0 else None;g.box(-.75,.75,2.90,3.02,-2.8,-1.4,'metal',cr*.9,.03);g.box(-1.1,1.1,.45,.9,-3.9,3.9,'metal',INK,skip='tb');return g
