"""plants of the jungle: giant trees with wall roots, roots over walls, bamboo, ferns, lianas, moss; fire that moves"""
from kit3 import *
from kito import bunch,banan,monstp,reedp,lilyp,_arc
from kitw import triuv,vnorm
BRK=hx('cdbfa8');GRN_=np.array([.92,1.,.86])
def skin(g,V,F,l,t=W,flat=0.,N=None,sc=1.):
    """triangles with soft light and metres of the surface by the way they look"""
    V=np.asarray(V,float);F=np.asarray(F,int);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(n,axis=1);F=F[a>1e-8];n=n[a>1e-8]/a[a>1e-8][:,None];S=vnorm(V,F) if N is None else N;P=V[F].reshape(-1,3);fn=np.repeat(n,3,0);M=S[F].reshape(-1,3)*(1-flat)+fn*flat;M/=np.linalg.norm(M,axis=1)[:,None]+1e-9;T=np.asarray(t)
    # corners that share place, normal and texture stay one
    U=triuv(P,fn)*sc;key=np.round(np.c_[P*2000,M*60,U*500]).astype(np.int64);_,i,j=np.unique(key,axis=0,return_index=True,return_inverse=True);j=j.ravel();T=T if T.ndim==1 else T[F].reshape(-1,3)[i];g.add(P[i],M[i],U[i],j.reshape(-1,3),l,T);return g
def mossy(g,a=.9,lo=.35,hi=.85,seed=0,y0=-1e9,low=0.):
    """moss on what looks up (and at the foot): amount for every corner"""
    g.fin();n=g.N[:,1];r=np.random.default_rng(seed);ph=r.random(8)*6.28;V=g.V;q=.5+.5*np.sin(V[:,0]*2.1+ph[0]+1.6*np.sin(V[:,2]*1.7+ph[1]))*np.sin(V[:,1]*1.9+ph[2]+1.3*np.sin(V[:,0]*1.3+ph[3]));s=ss_(lo,hi,n)*a*(.45+.75*q)
    if low: s=np.maximum(s,ss_(low,0,V[:,1])*.8*(.3+.9*q))
    s[(g.K>1.5)|(g.K<0)|(g.V[:,1]<y0)]=0;g.Sn=np.clip(s,0,1);return g
def ss_(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def flames(R=.2,h=.6,seed=0,n=6,lo=0):
    """tongues of fire, the inner ones higher; the page moves them (k=-2, M = share of the height)"""
    g=G();r=np.random.default_rng(seed+3);C=[(0,'ffd070'),(.22,'ffb048'),(.5,'ff7a1e'),(.8,'e8480e'),(1.,'c0300a')]
    for i in range(n+(2 if lo else 3)):
        q=i>=n;a=6.283*i/n+r.random()*.5;d=R*(.66 if not q else .20);H=h*(.42+.24*r.random() if not q else .80+.20*r.random());w=R*(.30 if not q else .40);L=G();s,f=(np.array([0,.20,.48,.78,1.]),np.array([.60,1.,.78,.30,0])) if lo else (np.array([0,.10,.24,.42,.62,.82,1.]),np.array([.50,.86,1.,.80,.50,.22,0]))
        L.lathe([(w*b,H*y,sum((hx(C[k][1])*max(0,1-abs(y-C[k][0])/.3) for k in range(5)))/sum(max(0,1-abs(y-C[k][0])/.3) for k in range(5))) for y,b in zip(s,f)],'plain',W,5,k=-2.);L.fin();y=L.V[:,1]/H;b=-.8*d if not q else .3*R*(r.random()-.5);t=i*2.4;o=.09*np.sin(y*4.2+i)*h*y
        L.V[:,0]+=math.cos(a)*(d+b*y**1.4)+math.cos(t)*o;L.V[:,2]+=math.sin(a)*(d+b*y**1.4)+math.sin(t)*o;L.M=y*H/h;g.join(L)
    return g
def alive(g,sn=None):
    """tells the page how high a corner stands in the flame"""
    g.fin();g.Sn=np.where(g.K<-1.5,np.clip(g.M,0,1),0. if sn is None else sn);return g
# ---------------------------------------------------------------- trees
def trunk(h=15.,R=.80,seed=0,nb=7,B=1.7,br=1.25,lean=.5,top=.55,l='bark',t=BRK):
    """big trunk with wall roots that run out at the foot; gives mesh, places of the top, angles and lengths of the roots"""
    r=rnd(seed);A=[];fk=[]
    for k in range(nb): a=6.283*(k+.5*(r.random()-.5))/nb;fk.append((a,B*(.65+.7*r.random()),br*(.75+.5*r.random()),.5*(r.random()-.5)))
    fk.sort();th=[]
    for k,(a,*_) in enumerate(fk):
        b=fk[(k+1)%nb][0]+(6.283 if k==nb-1 else 0);th+=[a-.055,a+.055,a+.16,(a+b)/2,b-.16]
    th=np.array(th);n=len(th);ys=np.array([-.4,0,.18,.42,.75,1.15,1.7,2.4,3.4,5.,7.5,10.5,h]) if h>11 else np.array([-.4,0,.2,.5,.9,1.4,2.1,3.2,5.,h]);d=r.random()*6.28;V=[]
    for y in ys:
        yy=max(y,0);rb=R*(1-(1-top)*(yy/h)**.8);q=np.full(n,rb)
        for a,b,e,w in fk:
            dt=(th-a+np.pi)%(2*np.pi)-np.pi;q=q+b*np.exp(-yy/e)*np.exp(-(dt/(.085+.05*yy/e))**2)
        q=q*(1+.05*np.sin(th*3+yy*.7+seed));f=(yy/h)**1.5;V.append(np.stack([np.cos(th)*q+lean*f*math.cos(d),np.full(n,y),np.sin(th)*q+lean*f*math.sin(d)],1))
    V=np.concatenate(V);F=[]
    for i in range(len(ys)-1):
        for j in range(n): a,b,c,e=i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j;F+=[(a,c,b),(a,e,c)]
    g=G();skin(g,V,F,l,t);return g,np.array([lean*math.cos(d),h,lean*math.sin(d)]),fk
def limb(g,P,a,b,n=6,l='bark',t=BRK): P=np.asarray(P,float);g.tube(P,np.linspace(a,b,len(P)),l,t,n)
def crownj(E,seed=0,dens=2.6,cell='canop',sz=1.5,t=GRN_,dark=.52,free=.16,core=1):
    """crown out of several lumps [(place,(rx,ry,rz))]: pictures only where the outside is, some stand out and break the outline"""
    g=G();r=rnd(seed);u=atl(cell);ga=math.pi*(3-math.sqrt(5));E=[(np.asarray(c,float),np.asarray(q,float)) for c,q in E]
    for i,(c,q) in enumerate(E):
        if core: m=trimesh.creation.icosphere(subdivisions=1,radius=1.);v=m.vertices;f=.60+.12*r.random(len(v))[:,None];V=v*q*f+c;g.add(V,v,V[:,:2]*.5,m.faces,'grass',np.asarray(t)*dark)
        a=4*math.pi*((q[0]*q[1])**1.6/3+(q[0]*q[2])**1.6/3+(q[1]*q[2])**1.6/3)**(1/1.6);n=max(6,int(a*dens/(sz*sz)))
        for k in range(n):
            y=1-(k+.5)/n*1.86;ro=math.sqrt(max(0,1-y*y));d=np.array([math.cos(k*ga+i)*ro,y,math.sin(k*ga+i)*ro])+r.normal(size=3)*.12;d/=np.linalg.norm(d);p=c+d*q*(.76+.20*r.random())
            if any(j!=i and (((p-c2)/q2)**2).sum()<.62 for j,(c2,q2) in enumerate(E)): continue
            nn=d/q;nn/=np.linalg.norm(nn);fr=r.random()<free;w=sz*(.80+.45*r.random());h=np.cross(nn,[.05,1,.02]);h/=np.linalg.norm(h)+1e-9;b=np.cross(nn,h)
            if fr: A,B=(h,nn) if r.random()<.5 else (b,nn);o=p+nn*w*.12
            else: z=r.random()*6.28;A,B=h*math.cos(z)+b*math.sin(z),b*math.cos(z)-h*math.sin(z);j=r.normal(size=3)*.22;A=A+j-A*(A@j);A/=np.linalg.norm(A);B=B-A*(A@B);B/=np.linalg.norm(B);o=p
            P=[o-A*w/2-B*w/2,o+A*w/2-B*w/2,o+A*w/2+B*w/2,o-A*w/2+B*w/2];n_=nn*.9+np.array([0,.45,0]);n_/=np.linalg.norm(n_);tt=np.asarray(t)*(.64+.34*(y*.5+.5)+.22*r.random());N=np.cross(P[1]-P[0],P[2]-P[0])
            for F in ([(0,1,2),(0,2,3)],[(0,2,1),(0,3,2)]) if fr else ([(0,1,2),(0,2,3)] if N@nn>0 else [(0,2,1),(0,3,2)],): g.add(P,np.tile(n_,(4,1)),u,F,'atl',tt,k=2.)
    return g
def kapok(seed=0,h=14.,R=.85,B=1.8,crown=3.0,nc=8,nb=7):
    """giant of the forest"""
    g=G();r=rnd(seed+70);T,o,fk=trunk(h,R,seed,nb,B);g.join(T);n=nc-1;E=[]
    for i in range(n):
        a=6.283*i/n+r.random()*.5;L=crown*(1.0+.75*(i%2)*(.6+.4*r.random())+.2*r.random());y0=h*(.74+.24*r.random());s=y0/h;st=np.array([o[0]*s**1.5,y0,o[2]*s**1.5]);D=np.array([math.cos(a),0,math.sin(a)]);H=1.3+1.6*r.random();P=[st,st+D*L*.35+[0,H*.35,0],st+D*L*.72+[0,H*.62,0],st+D*L+[0,H,0]];limb(g,P,R*.36,.08,6);q=crown*(.62+.26*r.random());E.append((P[-1]+[0,.5,0],(q,q*.50,q)))
        if i%2: q=P[1]+(P[2]-P[1])*.4;e=q+np.array([math.cos(a+1.1),0,math.sin(a+1.1)])*L*.45+[0,.9,0];limb(g,[q,(q+e)/2+[0,.15,0],e],R*.16,.05,5)
        if i%2==0: q=P[2];ln=2.6+3.2*r.random();g.join(lian(ln,seed*7+i),mv(q[0],q[1],q[2],ry=r.random()*3))
    q=crown*.95;E+=[(o+[0,1.9,0],(q,q*.62,q))];g.join(crownj(E,seed*13,2.5,sz=2.1));return g
def jtree(seed=0,h=6.5,crown=1.9,cell='canop'):
    """middle tree"""
    g=G();r=rnd(seed+90);b=r.random()*6.28;k=.5+.6*r.random();P=[(0,-.2,0),(k*.10*math.cos(b),h*.3,k*.10*math.sin(b)),(k*.5*math.cos(b),h*.62,k*.5*math.sin(b)),(k*math.cos(b),h*.86,k*math.sin(b))];limb(g,P,.21,.10,7);o=np.array(P[-1]);E=[(o+[0,.7,0],(crown*.8,crown*.55,crown*.8))]
    for i in range(4):
        a=b+1.57*i+r.random()*.6;q=np.array(P[2])*(.6)+o*.4;e=q+[math.cos(a)*crown*(.7+.4*r.random()),h*(.08+.12*r.random()),math.sin(a)*crown*(.7+.4*r.random())];limb(g,[q,(q+e)/2+[0,.2,0],e],.08,.03,5);w=crown*(.55+.22*r.random());E.append((e+[0,.2,0],(w,w*.60,w)))
    g.join(crownj(E,seed*17,2.6,cell,1.35));return g
def lian(h=3.,seed=0,n=2):
    """lianas: hang down from y=0"""
    g=G();r=rnd(seed);u=atl('vine')
    for i in range(n):
        x,z=(r.random(2)-.5)*.5;L=h*(1-.35*r.random()*(i>0));P=[(x+.10*math.sin(t*5+i*2),-L*t,z+.10*math.cos(t*4+i)) for t in np.linspace(0,1,5)];g.tube(P,.016,'wood',hx('6a6a42'),3);w=.44;a=r.random()*3.14
        for q in range(2):
            c,s=math.cos(a+q*1.57)*w/2,math.sin(a+q*1.57)*w/2
            for sg in (1,-1): V=[(x-c*sg,-L,z-s*sg),(x+c*sg,-L,z+s*sg),(x+c*sg,0,z+s*sg),(x-c*sg,0,z-s*sg)];g.quad(*V,'atl',GRN_*(.8+.35*r.random()),uv=u,n=(-s*sg/w,.75,c*sg/w),k=2.)
    return g
def hmos(w=1.,h=.9,seed=0):
    """beard of moss on an edge: hangs from y=0, looks to +z"""
    g=G();r=rnd(seed);u=atl('hmoss');n=max(1,round(w/.7))
    for i in range(n):
        x=-w/2+w*(i+.5)/n;b=w/n*.62;H=h*(.6+.5*r.random());z=.03+.05*r.random()
        for sg in (1,-1): g.quad(*[(x-b*sg,-H,z+.02),(x+b*sg,-H,z+.02),(x+b*sg,.02,z),(x-b*sg,.02,z)],'atl',W*(.82+.3*r.random()),uv=u,n=(0,.5,.8*sg),k=2.)
    return g
def fernp(seed=0,s=1.,n=9):
    """fern: fronds in a ring"""
    g=G();r=rnd(seed);u=atl('fern')
    for i in range(n):
        az=i*2.39996+r.random()*.4;L=(.85+.45*r.random())*s;C,S,q=_arc(np.array([0,.02,0]),az,1.25-.5*(i%3)/2+.12*r.random(),L,5,1.35+.5*r.random(),r);w=.20*s*np.array([.55,1.,1.,.9,.6]);up=np.array([0,1.,0])*.16;tt=GRN_*(.80+.38*r.random());Q=np.stack([C-S*w[:,None]+up*w[:,None],C+S*w[:,None]+up*w[:,None]]);uv=np.array([[(u[0,0]+(u[1,0]-u[0,0])*v,u[3,1]) for v in q],[(u[0,0]+(u[1,0]-u[0,0])*v,u[0,1]) for v in q]]);g.sheet(Q,'atl',tt,uv=uv,two=True,k=2.)
    g.fin();k=g.K>1.5;g.N[k]=g.N[k]*.3+[0,.8,0];g.N/=np.linalg.norm(g.N,axis=1)[:,None];return g
def bambu(seed=0,h=6.2,n=11,R=.75):
    """clump of bamboo"""
    g=G();r=rnd(seed);u=atl('bambl')
    for i in range(n):
        a=i*2.4+r.random();d=R*math.sqrt((i+.5)/n);x,z=d*math.cos(a),d*math.sin(a);H=h*(.72+.36*r.random());k=.10+.16*r.random();P=[(x+math.cos(a)*H*k*t**2.1,H*t-.1,z+math.sin(a)*H*k*t**2.1) for t in np.linspace(0,1,6)];c=mix_(hx('7f8f45'),hx('b7a95c'),r.random());R_=.030+.020*r.random();g.tube(P,np.array([1,1,.95,.8,.55,.2])*R_,'plain',c*.92,5)
        for y in np.arange(.5,H*.8,.95): t=y/H;p=(x+math.cos(a)*H*k*t**2.1,y-.1,z+math.sin(a)*H*k*t**2.1);g.lathe([(R_*1.0,-.015),(R_*1.28,0),(R_*1.0,.015)],'plain',c*.62,5,c=(p[0],p[2]));L=0;g.V[-1][:,1]+=p[1]
        for t in (.52,.70,.86,1.):
            if r.random()<.18 and t<1: continue
            p=np.array([x+math.cos(a)*H*k*t**2.1,H*t-.15,z+math.sin(a)*H*k*t**2.1]);b=r.random()*6.28;w=1.0+.7*r.random();D=np.array([math.cos(b),0,math.sin(b)]);S=np.array([-D[2],0,D[0]]);hh=w*.86;V=[p-S*w/2+[0,-hh*.38,0]+D*.1,p+S*w/2+[0,-hh*.38,0]+D*.1,p+S*w/2+[0,hh*.62,0]-D*.05,p-S*w/2+[0,hh*.62,0]-D*.05]
            for sg in (1,-1): g.quad(*(V if sg>0 else [V[1],V[0],V[3],V[2]]),'atl',GRN_*(.82+.36*r.random()),uv=u if sg>0 else u[[1,0,3,2]],n=D*sg*.35+np.array([0,.85,0]),k=2.)
    return g
def mix_(a,b,t): return np.asarray(a)*(1-t)+np.asarray(b)*t
def helip(seed=0,s=1.):
    """red flowers between big leaves"""
    g=G();r=rnd(seed);g.join(monstp(seed+3,.9*s,6));u=atl('helic')
    for i in range(4+seed%2):
        a=r.random()*6.28;d=.12+.22*r.random();x,z=d*math.cos(a)*s,d*math.sin(a)*s;H=(.75+.35*r.random())*s;w=H*.66;b=r.random()*3.14;c,q=math.cos(b)*w/2,math.sin(b)*w/2
        for sg in (1,-1): g.quad((x-c*sg,0,z-q*sg),(x+c*sg,0,z+q*sg),(x+c*sg+.05,H,z+q*sg),(x-c*sg+.05,H,z-q*sg),'atl',W*(.9+.25*r.random()),uv=u if sg>0 else u,n=(-q*sg/w,.7,c*sg/w),k=2.)
    return g
def bushj(seed=0,s=1.,cell='crown'):
    """round bush, low"""
    r=rnd(seed);E=[]
    for i in range(3): a=i*2.1+r.random();d=.40*s*(i>0);w=(.50+.18*r.random())*s;E.append(((d*math.cos(a),w*.62,d*math.sin(a)),(w,w*.80,w)))
    return crownj(E,seed*5,3.0,cell,.62*s,GRN_*(.92+.16*r.random()),.55,.2)
def ivyw(w=2.,h=2.,seed=0,cell='ivy'):
    """ivy that hangs on a wall from y=0 down, looks to +z"""
    g=G();r=rnd(seed);u=atl(cell);n=max(2,round(w/.8))
    for j in range(2):
        for i in range(n):
            if j and r.random()<.35: continue
            b=w/n*(.72+.2*r.random());x=-w/2+w*(i+.5)/n+(r.random()-.5)*.2;H=min(h,b*2*1.25)*(.75+.4*r.random());y=.10-(h-H)*(j*(.5+.5*r.random()));z=.05+.05*r.random()+.03*j;g.quad((x-b,y-H,z+.03),(x+b,y-H,z+.03),(x+b,y,z),(x-b,y,z),'atl',np.array([.76,.73,.60])*(.78+.36*r.random()),uv=u,n=(0,.45,.9),k=2.)
    return g
def strang(w=2.6,h=3.4,seed=0,n=6,up=.9,card=1,cap=.5):
    """roots of a fig that flow over the edge of a wall and down its face (z=0, looks to +z), y=0 at the foot"""
    g=G();r=rnd(seed)
    if card and h>1.6:
        u=atl('rootn');H=min(h,w*1.35);k=max(1,round(w/2.2))
        for i in range(k): x=-w/2+w*(i+.5)/k;b=w/k*.54;g.quad((x-b,h-H,.05),(x+b,h-H,.05),(x+b,h+.03,.05),(x-b,h+.03,.05),'atl',W*.95,uv=u,n=(0,.15,.98),k=2.)
    for i in range(n):
        R=(.075+.10*r.random())*(1.25 if i%3==0 else .85);x=(-.42+.84*(i+.5)/n)*w;P=[(x*.35,h+up*.55+.2*r.random(),-cap),(x*.62,h+.16+R*.5,-cap*.42),(x*.82,h+.10+R*.4,.02+R*.3)];y=h-.18;rr=[R*1.15,R*1.1,R*1.05];a=0.
        while y>.12:
            a=a*.6+(r.random()-.5)*.34;x+=a*.5;x=min(max(x,-w*.56),w*.56);P.append((x,y,.03+R*.55+.03*r.random()));rr.append(R*(.62+.38*y/h));y-=.42+.22*r.random()
        b=(r.random()-.5)*.8;P+=[(x+b*.12,.04,.10+R*.8),(x+b*.45,-.05,.42+.35*r.random())];rr+=[R*.72,R*.30];g.tube(P,rr,'bark',BRK*(.80+.30*r.random()),6)
        if r.random()<.7 and h>1.4:
            k=3+int(r.random()*max(1,len(P)-7));q=P[min(k,len(P)-3)];e=r.choice([-1,1]);Q=[q];X,Y,Z=q
            while Y>.15: X+=e*(.10+.14*r.random());e*=.75;Y-=.38+.2*r.random();Q.append((X,max(Y,-.03),.04+R*.4))
            if len(Q)>2: g.tube(Q,np.linspace(R*.55,R*.22,len(Q)),'bark',BRK*(.78+.3*r.random()),5)
    return g
def figtop(seed=0,h=5.6,crown=1.9,R=.34):
    """tree that stands on a wall or roof (its roots are strang)"""
    g=G();r=rnd(seed+40);b=r.random()*6.28;P=[(0,-.25,0),(.15*math.cos(b),h*.25,.15*math.sin(b)),(.4*math.cos(b),h*.55,.4*math.sin(b))];g.tube(P,[R*1.25,R,R*.72],'bark',BRK,8)
    for i in range(6): a=i*1.05+r.random()*.4;g.tube([(0,.35,0),(math.cos(a)*.5,.10,math.sin(a)*.5),(math.cos(a)*1.15,-.10,math.sin(a)*1.15)],[R*.55,R*.36,R*.12],'bark',BRK*(.85+.25*r.random()),5)
    o=np.array(P[-1]);E=[(o+[0,h*.40,0],(crown*.8,crown*.55,crown*.8))]
    for i in range(5): a=b+i*1.257+r.random()*.4;L=crown*(.8+.5*r.random());e=o+[math.cos(a)*L,h*(.18+.16*r.random()),math.sin(a)*L];limb(g,[o,(o+e)/2+[0,.25,0],e],R*.42,.05,5);w=crown*(.58+.22*r.random());E.append((e+[0,.2,0],(w,w*.58,w)))
    g.join(crownj(E,seed*19,2.6,sz=1.45))
    for i in range(2): c=E[1+i*2][0];g.join(lian(1.8+1.4*r.random(),seed*3+i),mv(*c))
    return g
def logt(L=4.6,R=.40,seed=0):
    """fallen trunk along x, moss and mushrooms"""
    g=G();r=rnd(seed);n=11;s=np.linspace(0,1,6);V=[];F=[]
    for i,t in enumerate(s):
        q=R*(1-.16*t)*(1+.05*np.sin(np.arange(n)*2.1+i*1.3));a=np.arange(n)*6.283/n;V+=[(-L/2+L*t,R*.93+q[j]*math.sin(a[j]),q[j]*math.cos(a[j])) for j in range(n)]
    for i in range(5):
        for j in range(n): a,b,c,d=i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j;F+=[(a,b,c),(a,c,d)]
    V=np.array(V);K=G();skin(K,V,F,'bark',BRK);K.fin()
    if (K.N[:,1]*(K.V[:,1]-R*.93)).mean()<0: K.N=-K.N;K.F=K.F[:,::-1]
    g.join(K)
    for e,x in ((-1,-L/2),(1,L/2)):
        q=R*(1. if e<0 else .84);P=[(x,R*.93+q*.99*math.sin(a),q*.99*math.cos(a)) for a in np.arange(n)*6.283/n];c=(x-e*.05,R*.93,0);g.add([c]+P,np.tile((e,0,0),(n+1,1)),[(p[2],p[1]) for p in [c]+P],[(0,1+(j+1)%n,1+j) if e>0 else (0,1+j,1+(j+1)%n) for j in range(n)],'wood',np.concatenate([[hx('7a6244')],np.tile(hx('b99a6c'),(n,1))]))
    for i in range(3): x=(-.36+.3*i)*L;a=.6+1.9*r.random();limb(g,[(x,R*.93+R*.7*math.sin(a),R*.7*math.cos(a)),(x+.2,R*.93+(R+.45)*math.sin(a),(R+.45)*math.cos(a)),(x+.45,R*.93+(R+.8)*math.sin(a)+.1,(R+.75)*math.cos(a))],.07,.025,5)
    for i in range(9):
        x=(r.random()-.5)*L*.8;a=.15+.5*r.random();e=r.choice([-1,1]);y,z=R*.93+R*math.sin(a),e*R*math.cos(a);s_=.07+.07*r.random();q=G();q.lathe([(s_*.55,-.012),(s_,.0,hx('e8d8b8')),(s_*.8,s_*.30,hx('d08a4a')),(0,s_*.42,hx('b8602e'))],'plain',hx('d08a4a'),8);g.join(q,mv(x,y,z))
    return mossy(g,1.,.15,.75,seed)
def rootg(R=1.6,seed=0,n=6):
    """roots that lie on the ground"""
    g=G();r=rnd(seed)
    for i in range(n):
        a=6.283*i/n+r.random()*.5;P=[];x=z=0.;k=.06+.05*r.random()
        for j in range(6): t=j/5;P.append((x,.02+k*.5*(1-t)+.04*math.sin(j*1.9+i),z));a+=(r.random()-.5)*.6;x+=math.cos(a)*R/5;z+=math.sin(a)*R/5
        P[-1]=(P[-1][0],-.06,P[-1][2]);g.tube(P,np.linspace(k,.02,6),'bark',BRK*(.8+.3*r.random()),5)
    return g
def grassj(seed=0,s=1.): return cards('grass',.95*s,.58*s,2,seed,t=GRN_*.95,lean=.35)
