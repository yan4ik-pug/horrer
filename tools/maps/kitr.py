"""very big things of the harbour: cranes, ships, silos, tanks, lighthouse; boat"""
from kitq import *
def zig(g,x,z,y0,y1,w=2.2,d=.9,c=YEL,step=3.):
    """zigzag stairs on a crane leg"""
    n=max(1,round((y1-y0)/step));h=(y1-y0)/n
    for i in range(n):
        a,b=y0+i*h,y0+(i+1)*h;s=1 if i%2 else -1
        bar(g,(x-s*w/2,a,z),(x+s*w/2,b,z),.10,.16,'metal',c*.9,cap=False);bar(g,(x-s*w/2,a+1.,z+d/2),(x+s*w/2,b+1.,z+d/2),.04,.04,'metal',c,cap=False);g.box(x+s*w/2-.05*0-(.5 if s>0 else .5),x+s*w/2+.5,b-.05,b,z-d/2,z+d/2,'metal',c*.8);bar(g,(x+s*(w/2+.5),b+1,z-d/2),(x+s*(w/2+.5),b+1,z+d/2),.04,.04,'metal',c,cap=False)
        for q in (-1,1): bar(g,(x+s*(w/2+.45),b,z+q*d/2),(x+s*(w/2+.45),b+1.,z+q*d/2),.04,.04,'metal',c,cap=False)
def bogies(g,x,z,c,n=4,L=5.2,ax='z'):
    """feet of a crane on its rail, along z"""
    g.box(x-.42,x+.42,1.05,1.75,z-L*.36,z+L*.36,'metal',c,.05);D=DRK*1.5
    for i in range(n//2): q=z+(i-(n//2-1)/2)*L*.52;g.box(x-.38,x+.38,.55,1.05,q-L*.22,q+L*.22,'metal',c*.9,.04)
    for i in range(n):
        q=z+(i-(n-1)/2)*L*.27
        for s in (-1,1): W_=G();W_.lathe([(0,0),(.33,0),(.33,.10),(.28,.11),(.10,.13),(0,.13)],'metal',D,12);g.join(W_,mv(x+s*.12,.36,q,rz=-math.pi/2*s))
        g.box(x-.30,x+.30,.30,.62,q-.16,q+.16,'metal',D)
    for e in (-1,1): g.box(x-.3,x+.3,.40,.75,z+e*L*.60-.12,z+e*L*.60+.12,'metal',YEL,.02);g.box(x-.2,x+.2,.45,.7,min(z+e*L*.5,z+e*L*.6),max(z+e*L*.5,z+e*L*.6),'metal',DRK)
def sts(seed=0,up=0.,c='b8472a',gauge=15.,base=16.,out=34.,back=11.,H=25.,box=None,num='n_ves',tr=8.,drop=11.):
    """gantry crane that loads ships: rails along z at x=-gauge/2 and x=+gauge/2, boom over +x; up = angle of the boom"""
    g=G();c=hx(c);a=gauge/2;b=base/2;w=1.15;P=12.2
    for x in (-a,a):
        for z in (-b,b):
            bogies(g,x,z,c)
            for i in range(9): y0,y1=1.75+(H-1.75)*i/9,1.75+(H-1.75)*(i+1)/9;g.box(x-w*.5,x+w*.5,y0,y1,z-w*.62,z+w*.62,'metal',c*(.98+.04*(i%2)),skip='tb')
            g.box(x-w*.5-.04,x+w*.5+.04,2.6,3.6,z-w*.62-.04,z+w*.62+.04,'atl',W,skip='tb') if 0 else None
            for s in (-1,1): dec(g,'haz',z*(-s),2.2,w*1.2,.5,x+s*w*.5,W,'x',s);dec(g,'haz',x*s,2.2,w,.5,z+s*w*.62,W,'z',s)
        for y in (P,H-.7): bar(g,(x,y,-b),(x,y,b),.9,1.5,'metal',c,6)
        bar(g,(x,4.1,-b),(x,4.1,b),.7,.9,'metal',c*.95,6)
        for s in (-1,1): bar(g,(x,P+.6,s*b*.98),(x,H-1.2,s*.6),.42,.42,'metal',c,3,cap=False)
    for z in (-b,b): bar(g,(-a,P,z),(a,P,z),1.,1.6,'metal',c,6);bar(g,(-a,P+.8,z),(a,H-1.4,z),.55,.55,'metal',c,3,cap=False);bar(g,(-a,H-.7,z),(a,H-.7,z),.8,1.2,'metal',c,5)
    # girders and boom
    hx_=a+1.6
    for z in (-3.1,3.1): bar(g,(-a-back,H+.6,z),(hx_,H+.6,z),.8,1.7,'metal',c,8);g.box(-a-back,hx_,H+1.47,H+1.52,z-.75 if z<0 else z-.4,z+.4 if z<0 else z+.75,'metal',GAL);zz=z+(-.72 if z<0 else .72);bar(g,(-a-back,H+2.5,zz),(hx_,H+2.5,zz),.05,.05,'metal',YEL,cap=False);[bar(g,(x,H+1.5,zz),(x,H+2.5,zz),.04,.04,'metal',YEL,cap=False) for x in np.linspace(-a-back,hx_,12)]
    for x in (-a-back+.2,-a-3.5,-1.,hx_-.3): bar(g,(x,H+.5,-3.1),(x,H+.5,3.1),.6,1.,'metal',c,2)
    B=G();L=out
    for z in (-3.1,3.1): bar(B,(0,0,z),(L,0,z),.75,1.5,'metal',c,10);zz=z+(-.65 if z<0 else .65);bar(B,(0,1.75,zz),(L,1.75,zz),.05,.05,'metal',YEL,cap=False);[bar(B,(x,.75,zz),(x,1.75,zz),.04,.04,'metal',YEL,cap=False) for x in np.linspace(.3,L-.2,13)];B.box(0,L,.75,.80,z-.7 if z<0 else z-.35,z+.35 if z<0 else z+.7,'metal',GAL)
    for x in np.linspace(1.,L-.4,6): bar(B,(x,.1,-3.1),(x,.1,3.1),.4,.6,'metal',c)
    B.box(L-.2,L+.4,-.7,.8,-3.5,3.5,'metal',YEL);g.join(B,mv(hx_,H+.6,0,rz=up))
    # frame over the hinge, stays
    top=np.array([a-.6,H+15.,0]);ca,sa=math.cos(up),math.sin(up);bt=lambda d,z:(hx_+d*ca,H+.6+d*sa+.6,z)
    for z in (-1,1): bar(g,(a,H+.2,z*3.),(top[0],top[1],z*1.4),.7,.7,'metal',c,4);bar(g,(-a,H+.2,z*3.),(top[0],top[1]-.5,z*1.4),.45,.45,'metal',c,4,cap=False);[g.tube([(top[0],top[1],z*1.4),bt(d,z*3.1)],.11,'metal',c*.9,5) for d in ((L*.42,L*.84) if up<.3 else (L*.42,))];g.tube([(top[0],top[1],z*1.4),(-a-back+1.,H+1.4,z*3.1)],.11,'metal',c*.9,5)
    bar(g,(top[0],top[1],-1.6),(top[0],top[1],1.6),.8,.8,'metal',c);g.box(top[0]-1.,top[0]+1.,top[1]+.4,top[1]+.5,-1.8,1.8,'metal',GAL)
    # house of the machines, stairs
    g.box(-a-back+1.2,-a-2.4,H+1.5,H+5.,-3.6,3.6,'metal',WHT,.05);dec(g,num,-a-back/2-.6,H+2.4,6.,1.5,3.6,hx('2a3a4a'));dec(g,num,a+back/2+.6,H+2.4,6.,1.5,-3.6,hx('2a3a4a'),'z',-1);g.box(-a-back+1.,-a-2.2,H+5.,H+5.2,-3.8,3.8,'metal',GAL);zig(g,-a,b+1.5,1.75,H,2.2)
    dec(g,num,0,P-.62,8.4,1.24,b+.5,W);dec(g,num,0,P-.62,8.4,1.24,-b-.5,W,'z',-1)
    # trolley with cabin and load
    if up<.3:
        x=hx_+tr;y=H+.6;g.box(x-2.4,x+2.4,y+.85,y+1.5,-3.4,3.4,'metal',DRK*1.8,.03);g.box(x-1.2,x+1.2,y+1.5,y+2.6,-1.6,1.6,'metal',YEL,.05);g.box(x+2.6,x+4.6,y-3.,y-.7,1.,3.,'metal',WHT,.05);g.quad((x+2.7,y-2.6,3.01),(x+4.5,y-2.6,3.01),(x+4.5,y-1.,3.01),(x+2.7,y-1.,3.01),'plain',np.array([GLS*.8,GLS*.8,GLS*1.9,GLS*1.9]),k=.95);g.quad((x+4.61,y-2.8,2.9),(x+4.61,y-2.8,1.1),(x+4.61,y-1.,1.1),(x+4.61,y-1.,2.9),'plain',np.array([GLS*.8,GLS*.8,GLS*1.9,GLS*1.9]),k=.95);bar(g,(x+3.6,y-.7,2.),(x+2.,y+1.,2.),.2,.2,'metal',c)
        yb=y-drop
        for sx in (-1.6,1.6):
            for sz in (-1.,1.): g.tube([(x+sx,y+.9,sz),(x+sx*.8,yb+.5,sz*.8)],.03,'metal',DRK,4)
        g.box(x-1.05,x+1.05,yb,yb+.45,-3.,3.,'metal',YEL,.03);[g.box(x-1.2,x+1.2,yb-.12,yb+.12,z-.14,z+.14,'metal',YEL) for z in (-3.,3.)]
        if box: K=container(6.06,box[0],3,box[1],lod=0);g.join(K,mv(x,yb-.12-2.59,0,ry=math.pi/2))
    return g
def portal(seed=0,c='d8a62a',ang=.0,lf=.9,L=30.,H=11.,house='c9cbc4'):
    """harbour crane that turns: portal on rails along z, jib"""
    g=G();c=hx(c);r=5.2
    for x in (-r,r):
        for z in (-r,r): bogies(g,x,z,c,2,3.4);bar(g,(x,1.6,z),(x*.42,H-1.2,z*.42),.8,.8,'metal',c,4,cap=False)
        bar(g,(x,1.4,-r),(x,1.4,r),.45,.6,'metal',c,3)
    g.box(-2.7,2.7,H-1.4,H-.3,-2.7,2.7,'metal',c,.08);g.lathe([(1.7,H-.3),(1.7,H+.5),(0,H+.5)],'metal',DRK*1.6,16);T=G();y=H+.5
    T.box(-5.4,2.6,y,y+.5,-1.9,1.9,'metal',c);T.box(-5.2,1.2,y+.5,y+3.6,-1.8,1.8,'metal',hx(house),.06);T.box(-6.6,-4.6,y+.3,y+2.4,-2.,2.,'conc',CON*.8,.05);T.box(1.3,3.1,y+.6,y+3.1,.3,2.,'metal',hx(house),.05)
    for q in ([(1.4,y+1.4,2.01),(3.,y+1.4,2.01),(3.,y+2.9,2.01),(1.4,y+2.9,2.01)],[(3.11,y+1.2,1.9),(3.11,y+1.2,.4),(3.11,y+2.9,.4),(3.11,y+2.9,1.9)]): T.quad(*q,'plain',np.array([GLS*.8,GLS*.8,GLS*1.9,GLS*1.9]),k=.95)
    top=(-1.6,y+10.5,0)
    for z in (-1.3,1.3): bar(T,(1.2,y+3.6,z),(top[0],top[1],z*.4),.35,.35,'metal',c,2,cap=False);bar(T,(-4.6,y+3.6,z),(top[0],top[1],z*.4),.30,.30,'metal',c,2,cap=False)
    p0=np.array([2.2,y+1.6,-.4]);p1=p0+np.array([math.cos(lf)*L,math.sin(lf)*L,0]);lattice(T,p0,p1,1.7,.55,12,c,.055);T.box(p1[0]-.3,p1[0]+.5,p1[1]-.4,p1[1]+.4,-.75,-.05,'metal',DRK*1.4)
    for z in (-.6,-.2): T.tube([top,p1+[0,.4,z+.4]],.035,'metal',DRK,4)
    hy=max(3.,H-4.);T.tube([p1+[.4,0,0],(p1[0]+.4,hy+.6,-.4)],.03,'metal',DRK,4);T.box(p1[0]+.1,p1[0]+.7,hy-.3,hy+.6,-.65,-.15,'metal',YEL,.04);a=np.linspace(-1.2,3.4,8);T.tube([(p1[0]+.4+.26*math.cos(q),hy-.62+.26*math.sin(q),-.4) for q in a],.06,'metal',STL,5);g.join(T,mv(0,0,0,ry=ang));return g
# ---------------------------------------------------------------- ships
def hull(L=104.,B=15.6,D=5.6,wl=1.05,fc=2.4,c='22324a',c2='7a2f26',seed=0,nz=40,stern=.62,name='s_name',bul=1.05,port='s_home',f0=.80,bmid=None):
    """shell of a ship along z, bow at -z; y=0 is the bottom, D the deck, wl the water; bulwark on top; f0: share of the length where the forecastle begins (from the stern)"""
    g=G();c,c2=hx(c),hx(c2);S=np.unique(np.concatenate([np.linspace(0,1,nz+1),[f0-.004,f0+.004,.985]]));ys=[0,.08,.2,.36,wl/D+.02,.52,.72,1.]
    def half(f,h):
        """half width at the share f from the stern and the height h (0..1)"""
        b=1.
        if f<.12: b=stern+(1-stern)*math.sin(min(1,f/.12)*math.pi/2);b=b*(1-(1-h)**2*.55*(1-f/.12))
        if f>.74: q=(f-.74)/.26;b=max(0.,(1-q**(2.1+1.1*h)))*(1-.45*q*(1-h));
        return b*B/2*(1-(1-min(h/.10,1))**2*.12)
    for s in (-1,1):
        P=[];T=[]
        for h in ys:
            row=[];tr=[]
            for f in S:
                rk=max(0,(f-.86)/.14)*h*3.4;d=D+(fc if f>f0 else 0);y=h*d;row.append((s*half(f,h),y,-(f-.5)*L-rk));tr.append(c2 if y<wl+.1 else c)
            P.append(row);T.append(tr)
        row=[];tr=[]
        for f in S: rk=max(0,(f-.86)/.14)*3.6;d=D+(fc if f>f0 else 0);row.append((s*half(f,1.),d+((bul if bmid is None else bmid) if f<=f0 else bul if f>.9 else .25),-(f-.5)*L-rk));tr.append(c)
        P.append(row);T.append(tr);P=np.array(P,float);T=np.array(T,float)
        # hard edge at the water line: rows are drawn one by one
        for i in range(len(P)-1):
            m=(P[i,:,1].mean()+P[i+1,:,1].mean())/2;t=c2 if m<wl+.12 else c
            for j in range(len(S)-1):
                a,b,d,e=P[i,j],P[i,j+1],P[i+1,j+1],P[i+1,j];q=[a,b,d,e][::1 if s>0 else -1]
                if abs(b[0])<1e-6 and abs(d[0])<1e-6 and abs(a[0])<1e-3: continue
                g.quad(*q,'metal',t,k=.10)
        g.tube([p for p in P[-1]][::2],.07,'metal',WHT,4)
        zz=-(f0+.07-.5)*L;dec(g,name,s*(-zz) if 0 else 0,0,.01,.01,0) if 0 else None
    # transom
    Q=[];f=0
    for i in range(len(ys)-1): a,b=half(0,ys[i]),half(0,ys[i+1]);g.quad((-a,ys[i]*D,L/2),(a,ys[i]*D,L/2),(b,ys[i+1]*D,L/2),(-b,ys[i+1]*D,L/2),'metal',c2 if ys[i]*D<wl else c,k=.1)
    a=half(0,1);g.quad((-a,D,L/2),(a,D,L/2),(a,D+bul,L/2),(-a,D+bul,L/2),'metal',c,k=.1);dec(g,name,0,D-1.1,min(a*1.3,6.),1.2,L/2+.01);dec(g,port,0,D-2.,min(a*.9,4.),.7,L/2+.01);g._half=half;g._S=S;return g
def deckplate(g,L,B,D,half,f0,f1,l='plate',t=W,n=24,y=None):
    F=np.linspace(f0,f1,n+1)
    for a,b in zip(F[:-1],F[1:]):
        p,q=half(a,1.),half(b,1.);z0,z1=-(a-.5)*L-max(0,(a-.86)/.14)*3.4,-(b-.5)*L-max(0,(b-.86)/.14)*3.4;P=[(-p,D,z0),(p,D,z0),(q,D,z1),(-q,D,z1)];g.quad(*P,l,t,n=(0,1.,0),uv=[(x[0],-x[2]) for x in P])
def cargo(seed=0,L=118.,c='7a2a24',far=1,stacks=1,sup='dcdcd4',B=17.):
    """whole ship for the distance"""
    r=rnd(seed);D=7.;g=hull(L,B,D,2.6,2.2,c,'5a2a22',seed,22,name='n_ms' if seed%2 else 'n_mor');deckplate(g,L,B,D,g._half,0.,.80,'metal',hx('6a4038'),8);deckplate(g,L,B,D+2.2,g._half,.80,.995,'metal',hx('6a4038'),5);s=hx(sup);z=L/2-14
    for i,(w,d,h) in enumerate(((B*.86,12.,3.),(B*.82,11,2.8),(B*.78,10,2.8),(B*.74,9.,2.8),(B*.70,8,2.8))):
        y=D+sum((3.,2.8,2.8,2.8,2.8)[:i]);g.box(-w/2,w/2,y,y+h,z-d/2,z+d/2,'metal',s,0)
        for x in np.arange(-w/2+1,w/2-.6,1.5): [g.box(x,x+.7,y+1.2,y+2.,z+q*(d/2)-.02,z+q*(d/2)+.02,'plain',GLS,skip='tblr') for q in (-1,1)]
        for q in (-1,1): [g.box(q*w/2-.02,q*w/2+.02,y+1.2,y+2.,z0,z0+.7,'plain',GLS,skip='tbkf') for z0 in np.arange(z-d/2+1,z+d/2-1,1.8)]
    y=D+14.2;g.box(-B*.54,B*.54,y,y+2.8,z-5.,z+1.,'metal',s);g.box(-B*.53,B*.53,y+1.1,y+2.1,z-5.04,z-4.9,'plain',GLS,skip='klr');g.box(-B*.53,B*.53,y+1.1,y+2.1,z-5.06,z-5.0,'plain',GLS,skip='flr');g.box(-2.,2.,y-3,y+5.5,z+5.,z+9.,'metal',hx(('2f5d86','b8472a')[seed%2]),.2);g.tube([(0,y+2.8,z-3),(0,y+9.,z-3)],.16,'metal',s,5);bar(g,(-1.8,y+6.6,z-3),(1.8,y+6.6,z-3),.2,.2,'metal',s)
    cs=list(CC);n=int((L*.62)/6.3)
    if stacks:
        for i in range(n):
            z0=L/2-26-i*6.3
            for j in range(6):
                x=-B/2+1.9+j*2.55
                if abs(x)+1.2>g._half(.5-z0/L,1.): continue
                for k in range(int(r.integers(1,5))): q=hx(CC[cs[int(r.integers(len(cs)))]]);g.box(x-1.2,x+1.2,D+1+k*2.6,D+3.55+k*2.6,z0-3.02,z0+3.02,'cont',q,skip='b')
    else:
        for i in range(4): z0=L/2-32-i*16.;g.box(-B*.36,B*.36,D,D+1.6,z0-6,z0+6,'metal',hx('4a6a5a'),.1);g.tube([(0,D,z0+8),(0,D+14,z0+8)],.35,'metal',hx('d8b060'),6);bar(g,(0,D+4,z0+8),(6.,D+13,z0),.3,.3,'metal',hx('d8b060'))
    return g
def tug(seed=0,c='b8472a'):
    g=hull(24.,7.4,3.4,1.4,.9,('1f2d3a','2f4a3a')[seed%2],'7a2f26',seed,18,name='n_ln',bul=.8,port='n_ln');deckplate(g,24.,7.4,3.4,g._half,0.,.80,'metal',hx('5a4a40'),6);deckplate(g,24.,7.4,4.3,g._half,.80,.99,'metal',hx('5a4a40'),4);g.box(-2.4,2.4,3.4,6.,-5.,4.,'metal',WHT,.06);g.box(-1.9,1.9,6.,8.5,-4.4,-.4,'metal',WHT,.06)
    for q in ((-1.8,1.8,7.,8.1,-4.42,-4.41),(-1.8,1.8,7.,8.1,-.39,-.38)): g.box(*q,'plain',GLS,skip='tblr',k=.9)
    for s in (-1,1): g.box(s*1.9-.012,s*1.9+.012,7.,8.1,-4.2,-.6,'plain',GLS,skip='tbkf',k=.9);[g.box(s*2.4-.012,s*2.4+.012,4.4,5.1,z,z+.8,'plain',GLS,skip='tbkf',k=.9) for z in (-4,-2,0,2)]
    g.lathe([(.7,6.),(.7,9.4),(.55,9.5),(0,9.5)],'metal',hx(c),12,c=(0,1.4));g.tube([(0,8.5,-2),(0,13.,-2)],.09,'metal',WHT,5);bar(g,(-.9,11.4,-2),(.9,11.4,-2),.10,.10,'metal',WHT);[g.join(tire(0,.42,.24),mv(s*3.75,2.9,z,rz=math.pi/2)) for s in (-1,1) for z in (-4,-1.5,1,3.5,6)];return g
def boat(seed=0,cradle=1,c='2f6a8a',c2='a8382a'):
    """fishing boat, 12.4 m, bow at -z; stands on beams"""
    y0=1.05 if cradle else 0.;H_=hull(12.4,4.0,2.5,.95,.55,c,c2,seed,26,.72,'s_name',.42,'n_ln',.74);g=G();g.join(H_,mv(0,y0,0));D=G();deckplate(D,12.4,4.0,2.5,H_._half,0.,.74,'wood',WD*.75,12);deckplate(D,12.4,4.0,3.05,H_._half,.74,.985,'wood',WD*.75,6);D.box(-1.9,1.9,2.5,3.05,-3.02,-2.96,'pwood',WHT)
    # keel, wheel house, mast, winch
    D.box(-.09,.09,-.32,.10,-4.4,5.6,'wood',hx(c2)*.7);D.box(-1.15,1.15,2.5,4.75,-.6,2.6,'pwood',WHT,.03);D.box(-1.35,1.35,4.75,4.85,-.95,2.8,'pwood',hx(c),.02)
    for z,s in ((-.61,-1),(2.61,1)):
        for x in (-.74,0,.74): q=[(x-.30,3.55,z),(x+.30,3.55,z),(x+.30,4.45,z),(x-.30,4.45,z)];D.quad(*q[::s],'plain',np.array([GLS*.8,GLS*.8,GLS*1.8,GLS*1.8])[::s],k=.9)
    for s in (-1,1):
        for z in (0.,1.2): q=[(s*1.16,3.55,z+.75),(s*1.16,3.55,z),(s*1.16,4.45,z),(s*1.16,4.45,z+.75)];D.quad(*q[::s],'plain',np.array([GLS*.8,GLS*.8,GLS*1.8,GLS*1.8])[::s],k=.9)
    D.tube([(0,4.8,1.9),(0,8.6,1.9)],.07,'wood',WD*.9,6);D.tube([(0,5.4,1.95),(0,7.2,5.2)],.05,'wood',WD*.9,5);[D.tube([(0,8.4,1.9),(s*1.8,2.95,q)],.012,'metal',DRK,3) for s in (-1,1) for q in (.8,3.6)];D.tube([(0,8.4,1.9),(0,3.6,-5.9)],.012,'metal',DRK,3);W_=G();W_.lathe([(0,-.45),(.30,-.45),(.30,-.39),(.13,-.38),(.13,.38),(.30,.39),(.30,.45),(0,.45)],'metal',hx('4a5a52'),12);D.join(W_,mv(0,2.98,4.1,rz=math.pi/2));D.box(-.55,.55,2.5,2.66,3.8,4.4,'metal',DRK*1.5);D.box(-.7,.7,2.5,2.95,-2.5,-1.3,'pwood',hx(c)*.9,.02);D.join(coil(1,.34),mv(1.1,2.5,-1.9));D.join(ring(),mv(1.17,3.2,2.35,ry=math.pi/2,s=.8));D.join(ring(),mv(-1.17,3.2,2.35,ry=-math.pi/2,s=.8));g.join(D,mv(0,y0,0))
    if cradle:
        r=rnd(seed)
        for z in (-3.,0.6,4.2):
            g.box(-1.9,1.9,0,.34,z-.16,z+.16,'wood',WD*.62);g.box(-.24,.24,.34,y0-.27,z-.16,z+.16,'wood',WD*.55)
            for s in (-1,1): b_=H_._half(.5-z/12.4,.42);bar(g,(s*1.75,.3,z),(s*(b_+.02),y0+1.15,z),.16,.16,'wood',WD*.7);g.box(min(s*(b_-.3),s*(b_+.06)),max(s*(b_-.3),s*(b_+.06)),y0+.95,y0+1.2,z-.22,z+.22,'cloth',DRK)
        for s in (-1,1): bar(g,(s*1.5,.17,-3.4),(s*1.5,.17,4.6),.20,.20,'wood',WD*.6)
    return g
def ring(seed=0,R=.36):
    """life ring, looks to z"""
    g=G();a=np.linspace(0,2*np.pi,17)
    for i in range(16): t=hx('c8381f') if (i//2)%2 else WHT;g.tube([(R*math.cos(a[i]),R*math.sin(a[i]),0),(R*math.cos(a[i+1]),R*math.sin(a[i+1]),0)],.075,'plain',t,6)
    return g
def lifeboat(seed=0):
    g=G();c=hx('d8601f');pr=[(0,-3.),(.55,-2.8),(1.0,-2.1),(1.15,-1.),(1.15,1.2),(.95,2.3),(.5,2.9),(0,3.05)];L=G();L.lathe(pr,'plain',c,14,k=.25);g.join(L,mv(0,0,0,rx=math.pi/2,s=(1,1,1)));g.box(-.5,.5,.8,1.45,.6,2.,'plain',c,.08);[g.box(s*1.16-.02,s*1.16+.02,-.1,.05,-2,2,'plain',DRK,skip='') for s in (-1,1)]
    for z in (-2.4,2.2): g.tube([(-1.8,-1.4,z),(-1.9,1.2,z),(-1.2,2.1,z),(0,2.3,z)],.10,'metal',WHT,5);g.tube([(0,2.3,z),(0,.9,z)],.03,'metal',DRK,3)
    return g
def radar(seed=0,h=7.):
    g=G();g.tube([(0,0,0),(0,h,0)],[.18,.09],'metal',WHT,8);bar(g,(-1.5,h*.55,0),(1.5,h*.55,0),.12,.12,'metal',WHT);bar(g,(-1.,h*.8,0),(1.,h*.8,0),.09,.09,'metal',WHT);g.box(-1.1,1.1,h*.55+.35,h*.55+.55,-.10,.10,'plain',WHT,.03);g.box(-.15,.15,h*.55+.05,h*.55+.35,-.12,.12,'metal',STL);g.lathe([(0,h*.8+.05),(.3,h*.8+.1),(.32,h*.8+.35),(.15,h*.8+.55),(0,h*.8+.58)],'plain',WHT,10,c=(.7,0));[g.tube([(x,h*.55,0),(x,h*.55+1.8,0)],.015,'metal',WHT,3) for x in (-1.4,1.4)];return g
# ---------------------------------------------------------------- land in the distance
def silo(n=4,m=2,R=4.2,H=24.,seed=0):
    g=G();c=hx('cfcabb')
    for i in range(n):
        for j in range(m): g.lathe([(R,0),(R,H),(R*.96,H+.3),(0,H+.3)],'conc',c*(.95+.08*((i+j)%2)),18,c=((i-(n-1)/2)*R*1.97,(j-(m-1)/2)*R*1.97))
    g.box(-n*R*.98,n*R*.98,H+.3,H+4.2,-R*.8,R*.8,'conc',c*.95);[g.box(x,x+1.2,H+1.4,H+2.8,s*R*.8-.03,s*R*.8+.03,'plain',GLS,skip='tblr') for s in (-1,1) for x in np.arange(-n*R*.9,n*R*.9,3.)];g.box(n*R*.98,n*R*.98+7.,0,H+11.,-4.,4.,'conc',c*.97);[g.box(n*R*.98+1.2+k*2.2,n*R*.98+2.4+k*2.2,y,y+1.5,s*4.-.03,s*4.+.03,'plain',GLS,skip='tblr') for s in (-1,1) for k in range(2) for y in np.arange(5,H+9,4.)];return g
def otank(R=9.,H=11.,c='dcdcd4',seed=0):
    g=G();c=hx(c);g.lathe([(R,0),(R,H*.33),(R*1.006,H*.33),(R*1.006,H*.345),(R,H*.345),(R,H*.66),(R*1.006,H*.66),(R*1.006,H*.675),(R,H*.675),(R,H),(R*.98,H+.1),(0,H+R*.12)],'metal',c,28);n=16
    for i in range(n): a0,a1=i*.13,(i+1)*.13;y0,y1=H*i/n,H*(i+1)/n;P=lambda a,y,q:((R+q)*math.sin(a),y,(R+q)*math.cos(a));g.quad(P(a0,y0,.05),P(a1,y1,.05),P(a1,y1,.9),P(a0,y0,.9),'metal',STL,n=(0,1.,0));g.quad(P(a0,y0,.9),P(a1,y1,.9),P(a1,y1+1,.9),P(a0,y0+1,.9),'metal',YEL*.8) if i%1==0 and 0 else None;bar(g,P(a0,y0+1,.9),P(a1,y1+1,.9),.06,.06,'metal',YEL,cap=False)
    a=np.linspace(0,2*np.pi,25);g.tube([(R*.97*math.sin(q),H+1.1,R*.97*math.cos(q)) for q in a],.04,'metal',YEL,3);dec(g,'num07' if seed%2 else 'num12',0,H*.5,3.6,3.2,R+.02,hx('2f5d86'));return g
def chimney(H=46.,R=2.1,seed=0,c='a8584a'):
    g=G();pr=[];n=12
    for i in range(n): y0,y1=H*i/n,H*(i+1)/n;t=(hx('c23a2a') if i%2 else WHT) if i>=n-5 else hx(c);g.lathe([(R*(1-.42*i/n),y0),(R*(1-.42*(i+1)/n),y1)],'brick' if i<n-5 else 'plain',t,16)
    for y in (H*.55,H*.9): r_=R*(1-.42*y/H);g.lathe([(r_,y),(r_+.9,y),(r_+.9,y+.12),(r_,y+.12)],'metal',STL,14)
    return g
def lighthouse(H=17.,seed=0):
    g=G();g.lathe([(3.4,0),(3.4,1.2),(2.4,1.3)],'conc',CON,16);n=6
    for i in range(n): r=lambda q:2.2-.75*q;g.lathe([(r(i/n),1.2+(H-1.2)*i/n),(r((i+1)/n),1.2+(H-1.2)*(i+1)/n)],'plain',WHT if i%2 else hx('b8301f'),18)
    g.lathe([(1.45,H),(2.3,H+.25),(2.3,H+.4),(1.4,H+.4)],'conc',WHT,18);a=np.linspace(0,2*np.pi,19);g.tube([(2.2*math.sin(q),H+1.3,2.2*math.cos(q)) for q in a],.05,'metal',DRK,4);[g.tube([(2.2*math.sin(q),H+.4,2.2*math.cos(q)),(2.2*math.sin(q),H+1.3,2.2*math.cos(q))],.03,'metal',DRK,3) for q in a[::2]];g.lathe([(1.15,H+.4),(1.15,H+2.7)],'plain',hx('bcd2d8'),12,k=.8);g.lathe([(.4,H+.6),(.55,H+1.5),(.4,H+2.4)],'plain',hx('ffe9b0'),8,k=-1.);g.lathe([(1.5,H+2.7),(1.3,H+3.1),(.5,H+3.9),(.12,H+4.1),(.10,H+5.),(0,H+5.)],'metal',hx('b8301f'),14);return g
def mole(L=70.,w=9.,h=2.6,seed=0,step=3.2):
    """breakwater of blocks along x, y=0 at the water"""
    g=G();r=rnd(seed);g.box(-L/2,L/2,-1.5,h,-w*.22,w*.22,'conc',CON*.95,.06)
    for i in range(int(L/step)*3): x=r.uniform(-L/2,L/2);s=(-1)**i;z=s*(w*.24+r.random()*w*.28);q=1.+r.random()*.7;k=G();k.box(-q,q,-q*.7,q*.7,-q*.7,q*.7,'conc',CON*(.75+.3*r.random()),.1);g.join(k,mv(x,h*.55-abs(z)*.32+.3,z,ry=r.random()*3,rx=r.uniform(-.5,.5),rz=r.uniform(-.4,.4)))
    return g
def stackfar(nx=6,nz=3,ny=4,seed=0,L=12.19):
    """many containers, along x"""
    g=G();r=rnd(seed);cs=list(CC)
    for i in range(nx):
        for j in range(nz):
            for k in range(int(r.integers(max(1,ny-2),ny+1))): t=hx(CC[cs[int(r.integers(len(cs)))]])*(.9+.2*r.random());x,z=(i-(nx-1)/2)*(L+.5),(j-(nz-1)/2)*2.7;g.box(x-L/2,x+L/2,k*2.6+.04,k*2.6+2.56,z-1.22,z+1.22,'cont',t,skip='b' if k==0 else 'b')
    return g
def pylon(H=30.,seed=0):
    g=G();c=GAL
    for a,b,w0,w1,n in ((0,H*.62,4.4,1.5,6),(H*.62,H,1.5,.7,4)): lattice(g,(0,a,0),(0,b,0),w0,w1,n,c,.06,(0,0,1))
    for y,w in ((H*.66,5.),(H*.80,4.),(H*.94,3.)): bar(g,(-w,y,0),(w,y,0),.16,.25,'metal',c);[bar(g,(s*w,y,0),(0,y+1.6,0),.07,.07,'metal',c,cap=False) for s in (-1,1)]
    return g
