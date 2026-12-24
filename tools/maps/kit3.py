"""big things: cars, fountain, palms, roofs, towers"""
from kit2 import *
import trimesh
def wheel(R=.36,w=.24,rim='b9b9b4',seed=0):
    """lies along x: outer side at +x"""
    L=G();k=hx('34353a');c=hx(rim);L.lathe([(R*.62,0),(R*.90,0),(R*.99,.035),(R,w*.3),(R,w*.7),(R*.99,w-.035),(R*.90,w),(R*.64,w),(R*.62,w-.02)],'plain',k,16);L.lathe([(R*.62,w-.02),(R*.60,w-.06),(R*.40,w-.075),(R*.30,w-.045),(R*.20,w-.03),(R*.18,w),(0,w+.005)],'metal',c,16)
    for i in range(6): a=i*math.pi/3;q=G();q.quad((-.028,w-.066,R*.55),(.028,w-.066,R*.55),(.022,w-.052,R*.36),(-.022,w-.052,R*.36),'plain',k*.5,n=(0,1,0));L.join(q,mv(0,.004,0,ry=a))
    g=G();g.join(L,mv(0,0,0,rz=-math.pi/2));return g
def car(kind='pickup',c='c9c2b2',seed=0,wreck=0,load=1):
    """length along z, front at -z"""
    g=G();r=rnd(seed);c=hx(c);H=hx('2b2c2e');gl=hx('1c262c');R=.36;Ra=.455
    if kind=='pickup': zf,zr=-1.52,1.42;L0,L1=-2.42,2.42;hood,wb,ws0,ws1,rf0,rw0,rw1,ro=1.02,.90,-1.05,-.52,.42,.46,.50,1.70
    else: zf,zr=-1.36,1.36;L0,L1=-2.2,2.2;hood,wb,ws0,ws1,rf0,rw0,rw1,ro=.96,.86,-.80,-.22,.95,1.45,1.52,1.42
    belt=hood+.05;zs=sorted(set([L0,L0+.05,L0+.14,ws0-.001,ws0,(ws0+ws1)/2,ws1,rf0,rw0,rw1,L1-.10,L1-.03,L1]+[z0+Ra*t for z0 in (zf,zr) for t in (-1.02,-1,-.92,-.7,-.38,0,.38,.7,.92,1,1.02)]))
    st=[]
    for z in zs:
        f=np.interp(z,[L0,L0+.05,L0+.14,L0+.6,L1-.4,L1-.03,L1],[.90,.955,.985,1,1,.985,.96]);x0=wb*f;y0=.40+ (.08 if z<L0+.1 or z>L1-.05 else 0)
        for z0 in (zf,zr):
            if abs(z-z0)<Ra: y0=max(y0,R+math.sqrt(Ra*Ra-(z-z0)**2))
        nose=np.interp(z,[L0,L0+.05,L0+.14,L0+.5],[-.13,-.07,-.02,0]);h=hood-(.10*max(0,(ws0-z)/(ws0-L0))**1.5)+nose
        low=[(x0-.035,y0),(x0-.004,max(y0+.02,.55)),(x0,max(y0+.04,.74)),(x0-.012,max(y0+.06,h-.07))]
        def cab(top,xr): return low+[(x0-.045,belt),(x0-.05-(top-belt)*.13,belt+(top-belt)*.5),(xr,top-.05),(xr-.09,top-.004),(0,top+.02)]
        def flatp(): return low+[(x0-.045,h-.01),(x0-.10,h+.006),(x0*.7,h+.022),(x0*.35,h+.03),(0,h+.034)]
        def bed(): return low+[(x0-.015,belt),(x0-.075,belt),(x0-.08,.74),(x0*.4,.74),(0,.74)]
        P=[]
        if z<ws0: P=[flatp()]
        elif z==ws0: P=[flatp()]
        elif z<=rf0+1e-9: t=np.interp(z,[ws0,ws1],[0,1]);top=belt+(ro-belt)*t if z<ws1 else ro;P=[cab(max(top,belt+.02),wb-.05-(max(top,belt+.02)-belt)*.27)]
        elif z<=rw0+1e-9: P=[cab(ro-.05 if kind=='pickup' else ro-.06,wb-.05-(ro-.06-belt)*.27)]
        elif z<=rw1+1e-9: P=[cab(belt+.05,wb-.06)]+([bed()] if kind=='pickup' else [])
        else: P=[bed()] if kind=='pickup' else [flatp()]
        if kind!='pickup' and rf0<z<rw0: t=(z-rf0)/(rw0-rf0);top=ro-(ro-belt-.05)*t;P=[cab(top,wb-.05-(top-belt)*.27)]
        for q in P: st.append((z,q))
    if kind=='pickup':
        z,q=st[-1];st.append((z,[p if i<4 else (p[0],p[1]) for i,p in enumerate(q)]))
    m=len(st[0][1]);V=np.array([[(x,y,z) for x,y in q] for z,q in st]);n=len(st);S={}
    for sg in (1,-1):
        for i in range(n-1):
            for j in range(m-1):
                a,b,d,e=V[i,j],V[i,j+1],V[i+1,j+1],V[i+1,j];zc=(a[2]+d[2])/2;yc=(a[1]+b[1]+d[1]+e[1])/4;k='body'
                if j in (4,5) and ws0<zc<(rf0+.02 if kind=='pickup' else rw0-.1) and yc>belt+.03: k='glass'
                if j>=6 and ws0<zc<ws1: k='glass'
                if j>=4 and kind!='pickup' and rf0<zc<rw0: k='glass'
                if j>=4 and kind=='pickup' and rw0-.001<=zc<=rw1 and yc>belt+.03 and st[i+1][1][6][1]>.8: k='glass'
                if kind=='pickup' and zc>rw1 and j>=6: k='bed'
                Q=[a,b,d,e];Q=[p*np.array([sg,1,1]) for p in Q]
                if sg<0: Q=Q[::-1]
                S.setdefault(k,[]).append(Q)
    # tail and nose closed
    for z,q,s_ in ((st[0][0],st[0][1],-1),(st[-1][0],st[-1][1][:4 if kind!='pickup' else 5]+([(0,st[-1][1][4][1])] if kind=='pickup' else st[-1][1][4:]),1)):
        P=[(x,y,z) for x,y in q]
        for i in range(len(P)-1):
            for sg in (1,-1): A=[np.array([P[i][0]*sg,P[i][1],z]),np.array([P[i+1][0]*sg,P[i+1][1],z]),np.array([0,P[i+1][1],z]),np.array([0,P[i][1],z])];nn=np.cross(A[1]-A[0],A[2]-A[0]);A=A if nn[2]*s_>0 else A[::-1];S.setdefault('body',[]).append(A)
    for k,Q in S.items():
        VV=np.array(Q).reshape(-1,3);F=np.concatenate([np.stack([np.arange(len(Q))*4,np.arange(len(Q))*4+1,np.arange(len(Q))*4+2],1),np.stack([np.arange(len(Q))*4,np.arange(len(Q))*4+2,np.arange(len(Q))*4+3],1)]);ar=np.linalg.norm(np.cross(VV[F[:,1]]-VV[F[:,0]],VV[F[:,2]]-VV[F[:,0]]),axis=1);F=F[ar>1e-7];P,N,F2,_=crease(VV,F,32);uv=np.stack([P[:,2]+P[:,0]*.4,P[:,1]+P[:,0]*.3],1)
        if k=='glass': g.add(P,N,uv,F2,'plain',np.where((P[:,1:2]>(belt+ro)/2),gl*1.9,gl*.9),k=.95 if not wreck else .2)
        else: lo=np.clip((P[:,1]-.40)/.35,0,1)[:,None];t=c if k=='body' else c*.55;g.add(P,N,uv,F2,'metal' if (wreck or 1) else 'plain',t*(.80+.20*lo)+np.array([.10,.07,.03])*(1-lo),k=.0 if wreck else .28)
    x=wb
    # inner wells, floor
    g.box(-x+.10,x-.10,.34,.72,L0+.12,L1-.1,'plain',H*.45,skip='t')
    for z in (zf,zr):
        for s in (-1,1):
            if wreck and s*z>0: continue
            g.join(wheel(R,.24,seed=seed),mv(s*(x-.255),R,z,ry=0 if s>0 else math.pi))
        for s in (-1,1):   # lips
            a=np.linspace(.0,math.pi,9);P=[(s*(x+.004),R+math.sin(q)*(Ra+.012),z-math.cos(q)*(Ra+.012)) for q in a if R+math.sin(q)*(Ra+.012)>.42];g.tube(P,.018,'plain',H,4)
    # bumpers, grille, lamps
    for z0,z1,y0,y1 in ((L0-.10,L0+.10,.40,.60),(L1-.08,L1+.10,.42,.60)): g.box(-x+.01,x-.01,y0,y1,z0,z1,'plain',H*1.3 if kind=='pickup' else c*.7,.03)
    yh=hood-.17;g.box(-x*.52,x*.52,yh-.17,yh+.03,L0-.035,L0+.03,'plain',H*.8,.01,skip='f')
    for i in range(4): y=yh-.145+i*.045;g.box(-x*.50,x*.50,y,y+.014,L0-.045,L0-.03,'metal',hx('a9aaa8'),skip='f')
    for s in (-1,1):
        a,b=sorted((s*x*.56,s*x*.90));g.box(a,b,yh-.13,yh+.02,L0-.03,L0+.10,'plain',hx('d9dcd8') if not wreck else H,.02,k=.8);g.box(a+.02,b-.02,yh-.11,yh+.0,L0-.034,L0-.03,'plain',hx('f4f2e6') if not wreck else H,skip='f',k=.9)
        a,b=sorted((s*x*.80,s*x*.965));g.box(a,b,.66,.92,L1-.05,L1+.012,'plain',hx('8a1f1a'),.01,skip='k',k=.5)
        # mirrors, handles, seams of doors
        a,b=sorted((s*(x-.02),s*(x+.17)));g.box(a,b,belt+.02,belt+.17,ws0+.22,ws0+.28,'plain',H,.02)
        zd=[ws0+.10,(ws0+rf0)/2+.12,rf0+.02] if kind=='pickup' else [ws0+.06,.36,rf0+.10]
        for z in zd: g.quad(*[(s*(x+.0035),y,q) for y,q in ((.50,z-.006),(.50,z+.006),(belt-.03,z+.006),(belt-.03,z-.006))],'plain',H*.5,n=(s,0,0))
        for z in zd[1:]: a,b=sorted((s*x,s*(x+.025)));g.box(a,b,belt-.17,belt-.135,z-.24,z-.10,'plain',H)
        for z in zd[1:-1]: g.box(*sorted((s*(x-.075),s*(x-.045))),belt,ro-.06,z-.03,z+.03,'plain',c*.8,skip='tb')
        g.box(*sorted((s*(x-.03),s*(x+.012))),.40,.47,zf+Ra+.03,zr-Ra-.03,'plain',H)
    g.quad((.22,.46,L1+.102),(-.22,.46,L1+.102),(-.22,.56,L1+.102),(.22,.56,L1+.102)[:3],'plain',hx('e6e2d2'),n=(0,0,1));g.quad((-.22,.45,L0-.102),(.22,.45,L0-.102),(.22,.55,L0-.102),(-.22,.55,L0-.102),'plain',hx('e6e2d2'),n=(0,0,-1))
    g.tube([(-.25,ws0 and hood+.05,ws0-.03),(.30,hood+.17,ws0+.10)],.008,'plain',H,3);g.tube([(.25,hood+.05,ws0-.03),(.75,hood+.15,ws0+.09)],.008,'plain',H,3)
    if kind=='pickup' and load:
        g.join(crate(.72,.6,seed),mv(-.38,.75,1.0,ry=.06));g.join(crateM(1.0,.42,.5,seed),mv(.33,.75,.95,ry=1.52));g.join(sack(seed+2),mv(-.35,.75,1.75));g.join(sack(seed+3),mv(.2,.75,1.8,ry=2));g.join(tire(),mv(.45,.76,1.95,rx=1.2))
        for s in (-1,1): g.tube([(s*(x-.1),belt,rw1+.08),(s*(x-.1),ro+.12,rw1+.08),(0,ro+.12,rw1+.08)],.028,'plain',H,6)
    return g
def fountain(R=2.3,seed=0):
    g=G();n=8;a=np.linspace(0,2*np.pi,n+1)+np.pi/8;h=.52;st=STO*1.0
    for i in range(n):
        p,q=np.array([math.sin(a[i]),math.cos(a[i])]),np.array([math.sin(a[i+1]),math.cos(a[i+1])]);f=lambda v,r_,y:(v[0]*r_,y,v[1]*r_);ln=np.linalg.norm(q-p)*R
        g.quad(f(p,R+.14,0),f(q,R+.14,0),f(q,R+.14,.12),f(p,R+.14,.12),'ashlar',st*.9);g.quad(f(p,R+.14,.12),f(q,R+.14,.12),f(q,R,.14),f(p,R,.14),'ashlar',st)
        g.quad(f(p,R,.14),f(q,R,.14),f(q,R,h),f(p,R,h),'tiles',W,uv=[(0,.2),(ln,.2),(ln,.2+h-.14),(0,.2+h-.14)])
        g.quad(f(p,R+.10,h),f(q,R+.10,h),f(q,R+.10,h+.10),f(p,R+.10,h+.10),'ashlar',st);g.quad(f(p,R+.10,h+.10),f(q,R+.10,h+.10),f(q,R-.24,h+.10),f(p,R-.24,h+.10),'ashlar',st*1.06);g.quad(f(q,R+.10,h),f(p,R+.10,h),f(p,R,h-.02),f(q,R,h-.02),'ashlar',st*.7)
        g.quad(f(q,R-.24,h+.10),f(q,R-.24,.1),f(p,R-.24,.1),f(p,R-.24,h+.10),'tiles',hx('9fc4c8'));g.add([f(p,R-.24,.42),f(q,R-.24,.42),(0,.42,0)],np.tile((0,1.,0),(3,1)),[(p[0]*R,p[1]*R),(q[0]*R,q[1]*R),(0,0)],[(0,1,2)],'plain',np.array([hx('3f7f84'),hx('3f7f84'),hx('2a5f68')]),k=1.)
        # corner posts
        L=G();L.box(-.11,.11,0,h+.18,-.11,.11,'ashlar',st,.02,skip='b');g.join(L,mv(p[0]*(R+.0),0,p[1]*(R+.0),ry=a[i]))
    g.lathe([(.42,.1),(.42,.5),(.36,.54),(.26,.62),(.20,.80),(.24,.95),(.17,1.05),(.17,1.18),(.40,1.24),(.86,1.36),(1.02,1.50),(1.04,1.58),(.98,1.60),(.90,1.52)],'ashlar',st,16);g.lathe([(.92,1.535),(0,1.535)],'plain',hx('4a8f92'),16,k=1.)
    g.lathe([(.18,1.5),(.15,1.62),(.11,1.78),(.13,1.90),(.10,1.96),(.24,2.02),(.44,2.14),(.46,2.19),(.40,2.19),(.34,2.13)],'ashlar',st,14);g.lathe([(.38,2.145),(0,2.145)],'plain',hx('4a8f92'),14,k=1.);g.lathe([(.07,2.13),(.05,2.26),(.09,2.32),(.10,2.38),(.05,2.46),(.0,2.52)],'ashlar',st*1.05,10);return g
def palm(h=7.,seed=0,n=17,bend=.9,R=.17):
    g=G();r=rnd(seed);k=11;t=np.linspace(0,1,k);d=r.random()*6.28;B=np.array([math.cos(d),0,math.sin(d)]);P=np.array([[0,h*q,0]+B*bend*q**2.2 for q in t]);rad=R*(1-.42*t);rad[0]*=1.45;a=np.linspace(0,2*np.pi,9);u=atl('bark')
    for i in range(k-1):
        for lo,hi,ra,rb in ((0,1,rad[i],rad[i]*1.10),):
            A=np.array([[P[i]+[math.cos(q)*ra*.93,0,math.sin(q)*ra*.93] for q in a],[P[i+1]+[math.cos(q)*rad[i+1]*1.14,0,math.sin(q)*rad[i+1]*1.14] for q in a]]);U=np.array([[(u[0,0]+(u[1,0]-u[0,0])*j/8,u[0,1]+(u[3,1]-u[0,1])*v) for j in range(9)] for v in (0,1)]);g.sheet(A,'atl',np.array([[W*.62]*9,[W*.98]*9])*np.array([.86,.74,.60]),uv=U,flip=True)
    top=P[-1];g.lathe([(rad[-1]*1.1,-.35),(rad[-1]*1.7,.0),(rad[-1]*1.5,.25),(0,.42)],'wood',WDK*.9,8);g.V[-1]=g.V[-1];m=len(g.V)
    for i in range(m-3,m): g.V[i]=g.V[i]+top
    u=atl('frond')
    for i in range(n):
        dead=i>=n-3;az=i*2.39996+r.random()*.3;el=(.95-1.05*(i/(n-1))) if not dead else -.75;L=(2.6+.7*r.random())*(h/7)**.35*(.75 if dead else 1);D=np.array([math.cos(az),0,math.sin(az)]);S=np.array([-D[2],0,D[0]]);m=6;s=np.linspace(0,1,m);an=el-s*(1.15+.35*r.random())*(1. if not dead else .5);dx=np.concatenate([[0],np.cumsum(np.cos(an[:-1]))])*L/(m-1);dy=np.concatenate([[0],np.cumsum(np.sin(an[:-1]))])*L/(m-1);C=top+[0,.18,0]+D*dx[:,None]+np.array([0,1,0])*dy[:,None];w=.46*np.array([.35,.85,1,.95,.75,.35])*(L/2.6);dn=np.array([0,-1,0])*.42;tw=(r.random()-.5)*.7;S2=S*math.cos(tw)+np.array([0,1,0])*math.sin(tw);tt=np.array([1.,.98,.92])*(.85+.3*r.random()) if not dead else np.array([1.35,1.0,.62])
        for sg in (1,-1):
            Q=np.stack([C,C+(S2*sg+dn)*w[:,None]]);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*q,(u[0,1]+u[3,1])/2) for q in s],[(u[0,0]+(u[1,0]-u[0,0])*q,(u[3,1] if sg>0 else u[0,1])) for q in s]]);g.sheet(Q,'atl',tt,uv=uv,two=True,k=2.)
    for i in range(3):
        az=r.random()*6.28;c=top+[math.cos(az)*.32,-.05,math.sin(az)*.32]
        for j in range(4): q=trimesh.creation.icosphere(subdivisions=0,radius=.085);g.add(q.vertices+c+[(r.random()-.5)*.22,-.1-j*.09,(r.random()-.5)*.22],q.vertices,q.vertices[:,:2],q.faces,'plain',hx('b5702e'))
    return g
def cards(cell,w,h,n=2,seed=0,y=0.,t=W,lean=0.):
    """crossed pictures of plants"""
    g=G();r=rnd(seed);u=atl(cell)
    for i in range(n):
        a=math.pi*i/n+r.random()*.3;c,s=math.cos(a)*w/2,math.sin(a)*w/2;q=(r.random()-.5)*lean;P=[(-c,y,-s),(c,y,s),(c-s*q,y+h,s+c*q),(-c-s*q,y+h,-s+c*q)];nn=np.array([-s,0,c])/(w/2)
        for sg in (1,-1): g.quad(*(P if sg>0 else [P[1],P[0],P[3],P[2]]),'atl',t,uv=u if sg>0 else u[[1,0,3,2]],n=nn*sg*.4+np.array([0,.9,0]),k=2.)
    return g
def tuft(seed=0,s=1.): return cards('grass',.8*s,.42*s,2,seed,t=hx('fff0c0'),lean=.3)
def bush(seed=0,s=1.,t='ffffff'):
    g=G();r=rnd(seed)
    for i in range(3): g.join(cards('crown',1.3*s,1.2*s,2,seed+i,t=hx(t)*(.8+.3*r.random()),lean=.5),mv((r.random()-.5)*.6*s,-.18*s+(r.random()-.5)*.1,(r.random()-.5)*.6*s,ry=r.random()*3))
    return g
def agave(seed=0,s=.8,c0='5a7a58',c1='8aa67a'):
    g=G();r=rnd(seed);n=17
    for i in range(n):
        a=i*2.39996;el=1.25-1.0*(i/n);l=s*(.55+.45*(i/n))*(.85+.3*r.random());D=np.array([math.cos(a),0,math.sin(a)]);S=np.array([-D[2],0,D[0]])*s*.075;p0=D*.03;p1=D*math.cos(el)*l*.5+[0,math.sin(el)*l*.5,0];p2=D*math.cos(el*.75)*l+[0,math.sin(el*.8)*l,0];t0,t1=hx(c0)*(.8+.2*r.random()),hx(c1)*(.85+.3*r.random());up=np.array([0,.03*s,0])
        for a_,b_,wa,wb,ta,tb in ((p0,p1,.8,1.,t0,t1),(p1,p2,1.,.0,t1,t1*1.1)):
            for sg in (1,-1): nn=np.cross(S*sg,b_-a_);nn/=np.linalg.norm(nn)+1e-9;nn=nn if nn[1]>0 else -nn;g.add([a_-up,a_+S*wa*sg,b_+S*wb*sg,b_-up*(wb>0)],np.tile(nn+S*sg*4,(4,1)),np.zeros((4,2)),[(0,1,2),(0,2,3)],'plain',np.array([ta*.85,ta,tb,tb*.85]));g.add([a_-up,a_+S*wa*sg,b_+S*wb*sg,b_-up*(wb>0)],np.tile(-nn,(4,1)),np.zeros((4,2)),[(0,1,2),(0,2,3)],'plain',np.array([ta*.85,ta,tb,tb*.85])*.8)
    return g
def cart(seed=0,load=1):
    g=G();r=rnd(seed);y=.72
    for i in range(6): z=-.5+i*.2;g.plank(-.95,.95,y,y+.03,z-.095,z+.095,r,WD*(.8+.2*r.random()),'wood',0)
    for z in (-.55,.55): g.plank(-1.0,2.1,y-.09,y,z-.035,z+.035,r,WD*.75,'wood');g.plank(-.95,.95,y+.10,y+.24,z-.015,z+.015,r,WD*.85,'wood')
    for x in (-.95,.95): g.plank(x-.015,x+.015,y+.10,y+.24,-.55,.55,r,WD*.85,'wood')
    for x in (-.95,0,.95):
        for z in (-.55,.55): g.plank(x-.025,x+.025,y,y+.27,z-.025,z+.025,r,WD*.7,'wood')
    R=.55
    for z in (-.72,.72):
        L=G();L.lathe([(R-.07,-.03),(R,-.03),(R,.03),(R-.07,.03),(R-.07,-.03)],'wood',WD*.8,18);L.lathe([(R+.001,-.026),(R+.012,-.026),(R+.012,.026),(R+.001,.026)],'metal',IRON*1.3,18);L.lathe([(0,-.09),(.075,-.09),(.085,0),(.075,.09),(0,.09)],'wood',WD*.7,8)
        for i in range(10): a=i*math.pi/5;L.tube([(math.cos(a)*.06,0,math.sin(a)*.06),(math.cos(a)*(R-.05),0,math.sin(a)*(R-.05))],.02,'wood',WD*.85,4)
        g.join(L,mv(0,R+.01,z,rx=math.pi/2))
    g.tube([(0,R+.01,-.72),(0,R+.01,.72)],.035,'wood',WD*.7,6);g.plank(1.98,2.05,0,y-.08,-.03,.03,r,WD*.7,'wood')
    if load: g.join(sack(seed,'c8641e'),mv(-.6,y+.03,-.2));g.join(sack(seed+1),mv(-.1,y+.03,.2,ry=1));g.join(sack(seed+2,'6a8a34'),mv(.45,y+.03,-.15));g.join(amph(0,seed,.75),mv(.6,y+.03,.3))
    return g
def tank(seed=0,c='b8b4a6'):
    """water tank for roofs"""
    g=G();c=hx(c);R=.62
    for x in (-.5,.5):
        for z in (-.5,.5): g.box(x-.035,x+.035,0,.75,z-.035,z+.035,'metal',IRON*1.4,skip='b')
    for z in (-.5,.5): g.box(-.6,.6,.70,.77,z-.04,z+.04,'metal',IRON*1.4)
    P=[(0,.77),(R,.77),(R,.80)]
    for i in range(5): y=.95+i*.24;P+=[(R,y-.04),(R+.025,y),(R,y+.04)]
    P+=[(R,2.1),(R*.75,2.28),(.24,2.34),(.24,2.42),(0,2.44)];g.lathe(P,'metal',c,14);g.tube([(R*.8,.9,0),(R+.18,.9,0),(R+.18,-.05,0)],.03,'metal',IRON*2,6);return g
def dish(seed=0):
    g=G();c=hx('d0cec4');L=G();L.lathe([(.56,.19),(.55,.18),(.4,.09),(.2,.02),(0,0)],'metal',c,14);L.lathe([(0,-.012),(.2,.008),(.4,.08),(.55,.17),(.56,.19)],'metal',c*.8,14);L.tube([(0,.15 if 0 else .02,-.5),(0,.42,-.1),(0,.5,0)],.012,'metal',c*.7,4);L.box(-.04,.04,.46,.56,-.04,.04,'plain',c*.6);g.join(L,mv(0,1.0,0,rx=.85));g.tube([(0,0,-.06),(0,.95,-.06)],.03,'metal',IRON*1.8,6);g.box(-.16,.16,0,.02,-.22,.10,'metal',IRON*1.5);return g
def antenna(seed=0,h=3.4):
    g=G();g.tube([(0,0,0),(0,h,0)],.018,'metal',IRON*1.8,4)
    for i in range(6): y=h-.1-i*.14;l=.42-.03*i;g.tube([(-l,y,0),(l,y,0)],.008,'metal',IRON*2,3)
    g.tube([(0,h*.75,0),(0,h*.75,.5)],.01,'metal',IRON*2,3);return g
def sail(P,c='c9793a',sag=.5,c2=None,seed=0):
    """cloth between four hooks (world places), ropes included"""
    g=G();P=[np.array(p,float) for p in P];m,n=9,9;u,v=np.linspace(0,1,n),np.linspace(0,1,m);r=rnd(seed);A=np.zeros((m,n,3));c0=sum(P)/4;Q=[p+(c0-p)*.07 for p in P]
    for i,b in enumerate(v):
        for j,a in enumerate(u):
            p=(Q[0]*(1-a)+Q[1]*a)*(1-b)+(Q[3]*(1-a)+Q[2]*a)*b;k=16*a*(1-a)*b*(1-b);e=4*a*(1-a)*(1-abs(2*b-1)**0)+0;p=p+[0,-sag*(k*.8+.35*(4*a*(1-a)+4*b*(1-b))/2),0];w=.10*((4*a*(1-a))*(1-4*b*(1-b))*np.sign(b-.5));p=p+(c0-p)*(.10*(4*a*(1-a)*(1-4*b*(1-b))+4*b*(1-b)*(1-4*a*(1-a))));A[i,j]=p
    T=np.tile(hx(c),(m,n,1))
    if c2 is not None: T[:, ::2]=hx(c2)
    g.sheet(A,'cloth',T,two=True)
    for i,(p,q) in enumerate(zip(P,(A[0,0],A[0,-1],A[-1,-1],A[-1,0]))): g.tube([p,q],.012,'plain',hx('8a7454'),4)
    return g
def cable(a,b,sag=.6,rad=.016,n=10,t='1e1e20'):
    g=G();a,b=np.array(a,float),np.array(b,float);s=np.linspace(0,1,n);P=a+(b-a)*s[:,None];P[:,1]-=sag*4*s*(1-s);g.tube(P,rad,'plain',hx(t),3);return g
def flags(a,b,sag=.7,seed=0,cols=('b5452f','d8a838','2f6f7a','e8dcc0','6a7f42')):
    """rope with little flags"""
    g=cable(a,b,sag,.01,14,'6a5a44');a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);n=int(L/.42);d=(b-a)/L;r=rnd(seed);s=np.array([-d[2],0,d[0]])
    for i in range(n):
        t=(i+.5)/n;p=a+(b-a)*t;p[1]-=sag*4*t*(1-t);w=.13;h=.30;q=s*(r.random()-.5)*.16;c=hx(cols[i%len(cols)])
        for sg in (1,-1): A=[p-d*w,p+d*w,p+q+[0,-h,0]];nn=np.cross(A[1]-A[0],A[2]-A[0])*-sg;g.add(np.array(A)+s*.002*sg,np.tile(nn/np.linalg.norm(nn),(3,1)),[(0,0),(.26,0),(.13,.3)],[(0,1,2)],'cloth',c)
    return g
def laundry(L=3.4,seed=0):
    g=cable((-L/2,0,0),(L/2,0,0),.12,.008,8,'8a7a60');r=rnd(seed);x=-L/2+.35
    while x<L/2-.5:
        w=.45+.35*r.random();h=.6+.6*r.random();c=hx(['e8e2d2','b8564a','4a6f8a','d8b06a','8a9a6a','c8c2b8'][r.integers(6)]);n=5;q=np.linspace(0,w,n);y0=-.12*4*(x/L+.5)*(.5-x/L);P=np.array([[(x+a,y0-b*h,.035*math.sin(a*14+r.random()*.5)*(b)) for a in q] for b in (0,.5,1)]);g.sheet(P,'cloth',c,two=True,flip=True);x+=w+.12+.2*r.random()
    return g
def scaffold(w=5.,h=4.2,d=1.3,seed=0):
    g=G();r=rnd(seed);n=max(2,round(w/2.4))+1;lv=[2.05,4.05][:max(1,int(h/2))];P=hx('a8a49a')
    for i in range(n):
        x=-w/2+w*i/(n-1)
        for z in (-d/2,d/2): g.tube([(x,0,z),(x,h+.9,z)],.026,'metal',P,6);g.box(x-.07,x+.07,0,.015,z-.07,z+.07,'metal',IRON*1.6,skip='b')
        for y in lv: g.tube([(x,y,-d/2-.1),(x,y,d/2+.1)],.024,'metal',P,5)
    for y in lv:
        for z in (-d/2,d/2):
            for e in (0,.5,.95): g.tube([(-w/2-.15,y+e,z),(w/2+.15,y+e,z)],.022,'metal',P,5) if e==0 or z>0 else None
        m=5
        for i in range(m): z=-d/2+.05+(d-.1)*(i+.5)/m;g.plank(-w/2-.1+r.random()*.1,w/2+.1-r.random()*.1,y+.03,y+.07,z-.11,z+.11,r,WD*(.8+.2*r.random()),'wood',0)
    for i in range(n-1): x0,x1=-w/2+w*i/(n-1),-w/2+w*(i+1)/(n-1);g.tube([(x0,.1,d/2+.03),(x1,2.0,d/2+.03)] if i%2 else [(x1,.1,d/2+.03),(x0,2.0,d/2+.03)],.02,'metal',P,5)
    return g
def fromP(m,l='plain',k=0.):
    """old models with colours in the corners"""
    V,N,C,F=m.arr();g=G();V=np.asarray(V);N=np.asarray(N);N=N/(np.linalg.norm(N,axis=1)[:,None]+1e-9);g.add(V,N,tri_uv(V,N),F,l,np.clip(C*1.08,0,1.2),k=k);return g
def old(name):
    import sys;sys.path.insert(0,'../mapk');import pk0,pk1
    if name=='ac':
        src=open('../mapk/pk0.py').read().split("if __name__")[0].replace(',28)',',14)').replace(',28,',',14,').replace(',16)',',10)').replace('.018)\n','.0)\n');ns={};exec(compile(src,'pk0x','exec'),ns);return fromP(ns['ac']())
    if name=='mast': g=fromP(pk1.mast(5.6));L=G();L.join(fromP(pk1.lens(5.6,False),k=-1.));g.join(L);return g
    if name=='sandbags':
        src=open('../mapk/pk1.py').read().replace('nu,nv=15,18','nu,nv=9,10').split("if __name__")[0];ns={};exec(compile(src,'pk1x','exec'),ns);g=fromP(ns['drop'](ns['sandbags'](),lambda t:(t[:,:,1]<.012).all(1)),'cloth');return g

def onion(g,R,y,l,t,n=18,neck=.78,h=1.35,x=0,z=0):
    """onion dome with finial, y = foot"""
    q=np.linspace(0,1,13);P=[]
    for u in q: r=R*(neck+(1.06-neck)*math.sin(min(1,u/.38)*math.pi/2)) if u<.38 else R*1.06*math.cos((u-.38)/.62*math.pi/2)**.82;P.append((max(r,.0),y+R*h*(u**1.0)))
    P[-1]=(0.03*R,y+R*h*1.02);g.lathe(P,l,t,n,c=(x,z));g.lathe([(.035*R,y+R*h),(.02*R,y+R*(h+.10)),(.07*R,y+R*(h+.17)),(.02*R,y+R*(h+.24)),(.05*R,y+R*(h+.30)),(.012*R,y+R*(h+.36)),(0,y+R*(h+.62))],'metal',hx('caa04a'),8,c=(x,z),k=.5)
def minaret(h=26.,R=1.7,seed=0,t='ecd9b4',dome='3f8f92'):
    g=G();r=rnd(seed);t=hx(t);b=h*.26;g.box(-R*1.15,R*1.15,0,b,-R*1.15,R*1.15,'ashlar',t,.12,skip='b')
    for s in range(4):
        L=G();L.join(niche(R*1.1,b*.62,R*.45,.22,'plaster',t*.82,frame=0,wt=t,wl='ashlar',pointed=.4),mv(0,b*.16,0));g.join(L,mv(math.sin(s*math.pi/2)*(R*1.15+.02),0,math.cos(s*math.pi/2)*(R*1.15+.02),ry=s*math.pi/2))
    g.lathe([(R*1.5,b),(R*1.55,b+.25),(R*1.2,b+.55),(R*1.05,b+1.0)],'ashlar',t*1.04,8)
    y1=h*.66;g.lathe([(R*1.05,b+1.0),(R*.92,y1)],'plaster',t,16)
    for i in range(4): y=b+1.6+(y1-b-2.4)*i/3.3;g.lathe([(R*1.05,y),(R*1.06,y+.05),(R*1.05,y+.55),(R*1.02,y+.6)],'tiles' if i%2 else 'ashlar',W if i%2 else t*1.05,16)
    for i in range(3): a=i*2.1+.4;y=b+2.6+i*(y1-b)*.25;g.box(math.sin(a)*R*.98-.12,math.sin(a)*R*.98+.12,y,y+.8,math.cos(a)*R*.98-.12,math.cos(a)*R*.98+.12,'plain',GLS)
    P=[(R*.92,y1-1.2)]
    for i in range(4): P+=[(R*(.95+.16*i),y1-1.2+i*.26),(R*(1.06+.16*i),y1-1.2+i*.26+.03),(R*(1.06+.16*i),y1-1.2+i*.26+.22)]
    P+=[(R*1.62,y1-.1),(R*1.62,y1+.12),(R*1.55,y1+.12)];g.lathe(P,'plaster',t*1.03,16)
    for i in range(16):
        a,c=2*math.pi*i/16,2*math.pi*(i+1)/16;p=lambda q,y,f=1.56:(math.sin(q)*R*f,y,math.cos(q)*R*f);g.quad(p(a,y1+.12),p(c,y1+.12),p(c,y1+1.0),p(a,y1+1.0),'plaster',t*1.02);g.quad(p(c,y1+.12,1.48),p(a,y1+.12,1.48),p(a,y1+1.0,1.48),p(c,y1+1.0,1.48),'plaster',t*.9);g.quad(p(a,y1+1.0),p(c,y1+1.0),p(c,y1+1.0,1.48),p(a,y1+1.0,1.48),'plaster',t*1.05)
    g.lathe([(R*1.5,y1+.13),(R*.6,y1+.14)],'plaster',t*.9,16);y2=h*.80;g.lathe([(R*.62,y1+.1),(R*.60,y2)],'plaster',t,12)
    for i in range(6): a=i*math.pi/3;g.box(math.sin(a)*R*.95-.09,math.sin(a)*R*.95+.09,y1+.1,y2,math.cos(a)*R*.95-.09,math.cos(a)*R*.95+.09,'ashlar',t,skip='tb')
    g.lathe([(R*.6,y2-.1),(R*1.15,y2),(R*1.2,y2+.12),(R*1.2,y2+.3),(R*.85,y2+.36),(R*.80,y2+.8)],'ashlar',t*1.03,16);onion(g,R*.86,y2+.8,'plain' if dome else 'plaster',hx(dome) if dome else t,16,.86,1.5);return g
def domeh(R=6.,h=4.,seed=0,t='e6cfa4',dome='3f8f92',n=20):
    """drum with windows and a dome"""
    g=G();t=hx(t);g.lathe([(R*1.04,0),(R*1.04,.5),(R,.6),(R,h-.5),(R*1.05,h-.4),(R*1.07,h),(R*.98,h+.05)],'plaster',t,n)
    for i in range(n//2): a=(i+.5)*4*math.pi/n;L=G();L.join(niche(R*.36,h*.62,R*.16,.12,'plain',GLS*1.2,frame=0,wt=t,pointed=.4),mv(0,h*.18,0));g.join(L,mv(math.sin(a)*(R*math.cos(math.pi/n)+.02),0,math.cos(a)*(R*math.cos(math.pi/n)+.02),ry=a))
    onion(g,R*.95,h,'plain',hx(dome),n+4,.97,1.02);return g
def badgir(w=3.,h=7.,seed=0,t='d9bd8c'):
    """wind tower"""
    g=G();t=hx(t);a=w/2;g.box(-a,a,0,h*.55,-a,a,'plaster',t,.05,skip='b');g.box(-a-.1,a+.1,h*.55,h*.58,-a-.1,a+.1,'ashlar',t*1.05,.03)
    for s in range(4):
        L=G();n=4
        for i in range(n+1): x=-a+.12+(w-.24)*i/n;L.box(x-.12,x+.12,h*.58,h*.92,-.32,0,'plaster',t*1.02,skip='tbk')
        L.quad((-a,h*.58,-.3),(a,h*.58,-.3),(a,h*.92,-.3),(-a,h*.92,-.3),'plain',GLS*.8)
        for i in range(n): x0=-a+.24+(w-.24)*i/n;x1=-a+(w-.24)*(i+1)/n;m=(x0+x1)/2;L.quad((x0,h*.85,-.02),(m,h*.92,-.02),(m,h*.92,-.02),(x0,h*.92,-.02),'plaster',t);L.quad((m,h*.92,-.02),(x1,h*.85,-.02),(x1,h*.92,-.02),(m,h*.92,-.02),'plaster',t)
        g.join(L,mv(math.sin(s*math.pi/2)*a,0,math.cos(s*math.pi/2)*a,ry=s*math.pi/2))
    g.box(-a-.12,a+.12,h*.92,h*.95,-a-.12,a+.12,'ashlar',t*1.05,.03);g.box(-a,a,h*.95,h,-a,a,'plaster',t,.04,skip='b')
    for i in range(3):
        for z in (-a-.35,): g.tube([(-a+.5+i*(w-1)/2,h*.5,-a-.4),(-a+.5+i*(w-1)/2,h*.5,a+.4)],.06,'wood',WDK,5)
    return g
def well(seed=0):
    g=G();g.lathe([(.98,0),(.98,.12),(.90,.14),(.90,.72),(.98,.74),(.98,.86),(.66,.86),(.66,.2),(0,.2,hx('10181a'))],'rubble',STO,14);r=rnd(seed)
    for x in (-.82,.82): g.plank(x-.06,x+.06,.8,2.3,-.06,.06,r,WD*.75,'wood')
    g.tube([(-.95,2.05,0),(.95,2.05,0)],.07,'wood',WD*.8,8);g.tube([(0,2.0,.06),(0,1.05,.02)],.014,'cloth',hx('b59a6a'),4);g.lathe([(0,.78),(.13,.78),(.16,1.06),(.14,1.06),(.12,.84)],'wood',WD*.8,9)
    for s in (-1,1):
        for d,t in ((.0,.8),(-.05,.62)):
            P=[(-1.15,2.25+d,s*.85),(1.15,2.25+d,s*.85),(1.15,2.85+d,0),(-1.15,2.85+d,0)];q=1 if (s>0)==(d==0) else -1;g.quad(*P[::q],'wood',WD*t,uv=[(0,0),(2.3,0),(2.3,1),(0,1)][::q])
        for x in (-1.15,1.15): P=[(x,2.20,s*.85),(x,2.80,0),(x,2.85,0),(x,2.25,s*.85)];q=1 if (s*x>0) else -1;g.quad(*P[::q],'wood',WD*.7)
        g.quad(*[(-1.15,2.20,s*.85),(1.15,2.20,s*.85),(1.15,2.25,s*.85),(-1.15,2.25,s*.85)][::s],'wood',WD*.7)
    return g
def gate(w=4.,h=4.2,arch=1.6,seed=0,col='6f4a30',wt=PL):
    """big closed gate with studs and a small door"""
    return door(w,h,.45,hx(col),2,arch,1,0,2,seed,.35,'pwood',wt)
def generator(seed=0):
    g=G();c=hx('b5872e');g.box(-.75,.75,.16,.95,-.42,.42,'metal',c,.03);g.box(-.80,.80,.08,.16,-.45,.45,'metal',IRON,.01);[g.box(-.80,.80,0,.08,z-.05,z+.05,'metal',IRON*.8,skip='t') for z in (-.36,.36)]
    for i in range(9): g.box(-.55+i*.075,-.52+i*.075,.35,.80,.42,.428,'plain',hx('26272a'),skip='k')
    g.box(.25,.62,.45,.80,.42,.435,'metal',IRON*1.5,skip='k')
    for i in range(3): g.box(.30+i*.1,.36+i*.1,.68,.74,.435,.45,'plain',hx(('c03a2a','4a9a4a','d8b23a')[i]),skip='k')
    g.tube([(-.45,.95,-.2),(-.45,1.25,-.2),(-.30,1.32,-.2)],.045,'metal',IRON*1.6,7);g.tube([(-.6,.95,0),(-.6,1.04,0),(.6,1.04,0),(.6,.95,0)],.02,'metal',IRON*1.4,5);return g
def gas(seed=0,c='b8402e'):
    g=G();c=hx(c);g.lathe([(.12,0),(.14,.01),(.145,.05),(.15,.08),(.15,.5),(.13,.58),(.07,.62),(.04,.63),(.04,.69),(0,.69)],'metal',c,12)
    for a in (0,2.09,4.19): g.tube([(math.sin(a)*.10,.58,math.cos(a)*.10),(math.sin(a)*.10,.74,math.cos(a)*.10)],.012,'metal',c*.9,4)
    g.tube([(math.sin(a)*.10,.74,math.cos(a)*.10) for a in np.linspace(0,2*np.pi,9)],.014,'metal',c*.9,4);return g
def jerry(seed=0,c='4a5a3a'):
    g=G();c=hx(c);g.box(-.17,.17,0,.44,-.08,.08,'metal',c,.025);g.tube([(-.10,.44,0),(-.10,.50,0),(.06,.50,0),(.06,.44,0)],.016,'metal',c*.9,5);g.lathe([(.03,.43),(.035,.50),(0,.505)],'metal',IRON*1.5,7,c=(.12,0));return g
def hay(seed=0):
    g=G();g.box(-.5,.5,0,.45,-.28,.28,'cloth',hx('d3b25a'),.05)
    for x in (-.22,.22): g.box(x-.012,x+.012,-.0,.455,-.285,.285,'plain',hx('8a5a34'),skip='b')
    return g
