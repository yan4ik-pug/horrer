"""winter base: flying machines, army cars, radars, a rocket, things of a barrack and of a command post. front of cars at -z"""
from kitr import *
OLV=hx('666d50');OLD=hx('4a503c');AGR=hx('8d969b');LGR=hx('b9c0c3');SNW=hx('ffffff');GLD=hx('18222a');RDD=hx('a8342a');CNV=hx('77785c')
def ears(P):
    """triangles of a flat outline given against the clock"""
    I=list(range(len(P)));F=[];P=np.asarray(P,float);X=lambda a,b,c:(P[b]-P[a])[0]*(P[c]-P[a])[1]-(P[b]-P[a])[1]*(P[c]-P[a])[0]
    for _ in range(999):
        if len(I)<=3: break
        for j in range(len(I)):
            a,b,c=I[j-1],I[j],I[(j+1)%len(I)]
            if X(a,b,c)<=1e-9: continue
            if any(X(a,b,t)>=-1e-9 and X(b,c,t)>=-1e-9 and X(c,a,t)>=-1e-9 for t in I if t not in(a,b,c)): continue
            F.append((a,b,c));I.pop(j);break
        else: break
    if len(I)==3: F.append(tuple(I))
    return F
def prism(g,P,w,l,t=W,w0=None,caps=True,tt=None,skip=(),k=0.,kk=None,ll=None,x=0.):
    """side outline P (z,y) drawn across; w = half width (or one per corner); w0 = other side when it is not a mirror; tt/ll/kk: paint of single sides"""
    P=[(float(a),float(b)) for a,b in P];n=len(P);A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n));w=np.full(n,w,float) if np.ndim(w)==0 else np.array(w,float)
    if A<0: P=P[::-1];w=w[::-1];R=lambda i:n-2-i if i<n-1 else n-1
    else: R=lambda i:i
    a=-w if w0 is None else np.full(n,w0,float);t=hx(t)
    for i in range(n):
        j=(i+1)%n;q=R(i)
        if q in skip: continue
        (z0,y0),(z1,y1)=P[i],P[j];L=math.hypot(z1-z0,y1-y0)
        if L<1e-6: continue
        nn=np.array([0,-(z1-z0),(y1-y0)])/L;g.quad((x+a[i],y0,z0),(x+w[i],y0,z0),(x+w[j],y1,z1),(x+a[j],y1,z1),(ll or {}).get(q,l),(tt or {}).get(q,t),n=nn,k=(kk or {}).get(q,k))
    if caps:
        F=ears(P);Q=np.array(P)
        for s,b in ((1,w),(-1,a)):
            V=np.stack([x+b,Q[:,1],Q[:,0]],1)
            for f in F: v=V[list(f)];m=np.cross(v[1]-v[0],v[2]-v[0]);m/=np.linalg.norm(m)+1e-12;m=m if m[0]*s>0 else -m;g.add(v,np.tile(m,(3,1)),np.stack([v[:,2]*-s,v[:,1]],1),[(0,1,2)],l,t*.96,k=k)
def loft(g,S,paint,n=20,l='metal',cap=1,x=0.):
    """body along z through rounded sections (z, middle height, half width, up, down, squareness); paint(z,angle in degrees,0 = right side,90 = top) -> (tint,gloss[,layer])"""
    S=np.array(S,float);a=np.linspace(-np.pi/2,1.5*np.pi,n+1);P=np.zeros((len(S),n+1,3))
    for i,(z,cy,rx,ru,rd,p) in enumerate(S): c,s=np.cos(a),np.sin(a);P[i,:,0]=x+rx*np.sign(c)*np.abs(c)**(2/p);P[i,:,1]=cy+np.where(s>0,ru,rd)*np.sign(s)*np.abs(s)**(2/p);P[i,:,2]=z
    du=np.zeros_like(P);du[:,1:-1]=P[:,2:]-P[:,:-2];du[:,0]=du[:,-1]=P[:,1]-P[:,-2];dv=np.gradient(P,axis=0);N=np.cross(du,dv);c=P.copy();c[...,0]-=x;c[...,1]-=S[:,1][:,None];c[...,2]=0;s=np.sign((N*c).sum(-1).sum());N*=s;N/=np.linalg.norm(N,axis=2)[...,None]+1e-9
    lu=np.concatenate([np.zeros((len(S),1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2),1)],1);C={}
    for i in range(len(S)-1):
        for j in range(n):
            q=paint((S[i,0]+S[i+1,0])/2,math.degrees((a[j]+a[j+1])/2));t,k=q[0],q[1];ly=q[2] if len(q)>2 else l;C.setdefault((ly,tuple(np.round(hx(t),4)),k),[]).append((i,j))
    for (ly,t,k),Q in C.items():
        ix={};V=[];M=[];U=[];F=[]
        for i,j in Q:
            f=[]
            for b,c_ in ((i,j),(i,j+1),(i+1,j+1),(i+1,j)):
                if (b,c_) not in ix: ix[(b,c_)]=len(V);V.append(P[b,c_]);M.append(N[b,c_]);U.append((lu[b,c_],S[b,0]))
                f.append(ix[(b,c_)])
            F+=[(f[0],f[1],f[2]),(f[0],f[2],f[3])]
        g.add(V,M,U,F,ly,np.array(t),k=k)
    if cap:
        for i,sg in ((0,-1),(len(S)-1,1)):
            if S[i,2]>.08: V=np.vstack([[x,S[i,1],S[i,0]],P[i,:-1]]);j=np.arange(n);g.add(V,np.tile((0,0,float(sg)),(n+1,1)),V[:,:2],np.stack([0*j,j+1,(j+1)%n+1],1),l,paint(S[i,0],0)[0])
def wing(g,R,T,th=(.16,.05),l='metal',t=W,k=.2,edge=None):
    """thin tapered plate: R = root (point of the front edge, point of the rear edge), T = tip; up = thickness way"""
    r0,r1,t0,t1=[np.array(q,float) for q in (*R,*T)];d=r1-r0;s=(t0+t1)/2-(r0+r1)/2;u=np.cross(d,s);u/=np.linalg.norm(u);u=u if u[1]>0 or abs(u[1])<.2 and u[0]>0 else -u;f=(0.,.28,.72,1.);h=(0.,1.,.8,.0);A=[r0+(r1-r0)*q for q in f];B=[t0+(t1-t0)*q for q in f]
    for sg in (1,-1):
        for i in range(3):
            a,b,c,e=A[i]+u*sg*h[i]*th[0]/2,A[i+1]+u*sg*h[i+1]*th[0]/2,B[i+1]+u*sg*h[i+1]*th[1]/2,B[i]+u*sg*h[i]*th[1]/2;n=np.cross(b-a,e-a);n/=np.linalg.norm(n)+1e-9;n=n if n@u*sg>0 else -n;P=np.array([a,b,c,e]);g.quad(a,b,c,e,l,hx(edge) if edge is not None and i==0 else hx(t)*(1 if sg>0 else .93),uv=np.stack([P@(d/np.linalg.norm(d)),P@(s/np.linalg.norm(s))],1),n=n,k=k)
    for i in range(3):
        P=[B[i]-u*h[i]*th[1]/2,B[i+1]-u*h[i+1]*th[1]/2,B[i+1]+u*h[i+1]*th[1]/2,B[i]+u*h[i]*th[1]/2];g.quad(*P,l,t,n=s/np.linalg.norm(s),k=k)
def disc(g,x,y,z,r,n,l='plain',t=GLD,k=.9,m=10,ax='x',rim=None):
    """round flat thing"""
    a=np.linspace(0,2*np.pi,m,endpoint=False);u=dict(x=((0,0,1.),(0,1.,0)),z=((1.,0,0),(0,1.,0)),y=((1.,0,0),(0,0,1.)))[ax];u=[np.array(q) for q in u];c=np.array([x,y,z],float);P=[c+(u[0]*math.cos(q)+u[1]*math.sin(q))*r for q in a];N_=np.array(n,float)
    if rim is not None: Q=[c-N_*.004+(u[0]*math.cos(q)+u[1]*math.sin(q))*r*1.18 for q in a];g.add([c-N_*.004]+Q,np.tile(N_,(m+1,1)),np.zeros((m+1,2)),[(0,i+1,(i+1)%m+1) for i in range(m)],'metal',rim)
    g.add([c]+P,np.tile(N_,(m+1,1)),np.zeros((m+1,2)),[(0,i+1,(i+1)%m+1) for i in range(m)],l,t,k=k)
def rcyl(g,a,b,r,l='metal',t=W,n=12,r2=None,cap=1,**k):
    """cylinder or cone between two places"""
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);r2=r if r2 is None else r2;K=G();K.lathe(([(0,0)] if cap else [])+[(r,0),(r2,L)]+([(0,L)] if cap else []),l,t,n,**k);d/=L;x=np.cross((0,1.,0),d);q=np.linalg.norm(x)
    if q<1e-6: M=np.eye(3) if d[1]>0 else np.diag([1.,-1,-1])
    else: x/=q;z=np.cross(x,d);M=np.stack([x,d,z],1)
    g.join(K,np.concatenate([M,a[:,None]],1))
def snowy(g,a=1.,lo=.45,hi=.85,y0=-1e9,seed=0):
    """snow on what looks up: amount for every corner"""
    g.fin();n=g.N[:,1];s=np.clip((n-lo)/(hi-lo),0,1);s=s*s*(3-2*s)*a;r=np.random.default_rng(seed);ph=r.random(6)*6.28;f=.86+.14*np.sin(g.V[:,0]*2.3+ph[0]+1.7*np.sin(g.V[:,2]*1.9+ph[1]));s=s*f;s[(g.K>1.5)|(g.K<0)|(g.V[:,1]<y0)]=0;s[(g.L==LI['snow'])]=0;g.Sn=s;return g
def lump(w,d,h,seed=0,n=12,l='snow',t=W,sq=2.6,edge=.0):
    """heap of snow: flat below, soft above"""
    g=G();r=rnd(seed);m=max(6,int(n*.7));ph=r.random(8)*6.28;P=np.zeros((m+1,n+1,3))
    for i in range(m+1):
        q=i/m
        for j in range(n+1): a=2*np.pi*(j%n)/n;R=(1-q**1.6) if 1 else 0;e=1+.10*math.sin(3*a+ph[0])+.07*math.sin(5*a+ph[1])+.05*math.sin(7*a+ph[2]);c,s=math.cos(a),math.sin(a);x=np.sign(c)*abs(c)**(2/sq)*w/2*R*e;z=np.sign(s)*abs(s)**(2/sq)*d/2*R*e;y=h*(1-(1-q)**2.2)*(1+.13*math.sin(x*2.1+ph[3])*math.cos(z*2.4+ph[4])*(q>.1))-(.04 if i==0 else 0);P[i,j]=(x,y,z)
    g.sheet(P,l,t,flip=True,uv=np.stack([P[...,0],-P[...,2]+P[...,1]*.8],-1));g.fin();c=(g.N[:,1]<0).mean()
    if c>.5: g.N=-g.N;g.F=g.F[:,::-1]
    return g
# ---------------------------------------------------------------- helicopter
def rwheel(R=.36,w=.22,c='8b9094'): return wheel(R,w,c)
def heli(seed=0,c='5f684e',c2='aab1b0',num='tb21'):
    g=G();c,c2=hx(c),hx(c2);Y=hx('d8a62a');r=rnd(seed)
    S=[(-6.55,1.42,.06,.05,.05,2),(-6.42,1.42,.42,.30,.36,2.1),(-6.05,1.47,.80,.56,.62,2.3),(-5.55,1.55,1.02,.88,.76,2.6),(-4.95,1.66,1.15,1.20,.90,2.9),(-4.35,1.75,1.21,1.36,1.0,3.3),(-3.4,1.78,1.24,1.40,1.04,3.8),(-1.9,1.78,1.25,1.40,1.05,3.8),(-.2,1.78,1.25,1.40,1.05,3.8),(1.5,1.78,1.24,1.40,1.05,3.8),(2.7,1.92,1.12,1.28,.98,3.3),(3.8,2.18,.84,1.02,.74,2.8),(4.9,2.42,.56,.76,.50,2.4),(5.9,2.52,.45,.60,.41,2.2),(6.5,2.58,.41,.54,.38,2.2),(7.9,2.70,.33,.44,.31,2),(9.3,2.82,.25,.34,.24,2),(9.7,2.84,.18,.26,.18,2)]
    def paint(z,a):
        a=(a+90)%360-90
        if -5.9<z<-4.6 and 20<a<160: return (GLD,.95,'plain')
        if -5.2<z<-4.5 and (-18<a<=20 or 160<=a<198): return (GLD,.95,'plain')
        if 5.9<z<6.5: return (Y,.25)
        if a<-28 or a>208: return (c2,.2)
        return (c,.22)
    loft(g,S,paint,24)
    # bars of the cockpit glass
    for a in (28,58,90,122,152):
        pts=[]
        for z,cy,rx,ru,rd,p in S[2:6]: q=math.radians(a);pts.append((rx*math.copysign(abs(math.cos(q))**(2/p),math.cos(q))*1.006,cy+ru*abs(math.sin(q))**(2/p)*1.006,z))
        g.tube(pts,.028,'metal',c*.8,4)
    # engines above the cabin with round mouths and side pipes
    for s in (-1,1):
        E=[(-4.1,3.34,.34,.32,.30,2.2),(-3.9,3.36,.40,.37,.34,2.4),(-3.,3.38,.44,.42,.36,2.6),(-1.2,3.38,.46,.46,.36,2.8),(.6,3.32,.44,.44,.36,2.8),(1.6,3.16,.36,.30,.34,2.4),(2.3,2.98,.22,.14,.24,2.2)];loft(g,E,lambda z,a:(c*.98,.22),14,x=s*.50);K=G();K.lathe([(.30,0),(.33,.0),(.35,.10)],'metal',AGR,14);K.lathe([(.30,.004),(.10,.30),(0,.30)],'plain',DRK*.5,14);g.join(K,mv(s*.50,3.34,-4.12,rx=math.pi/2));rcyl(g,(s*.82,3.34,.35),(s*1.24,3.42,.62),.19,'metal',hx('4a4038'),10,.22,0);disc(g,s*1.235,3.417,.616,.20,(s*.86,.16,.5),'plain',DRK*.4,0,10)
    g.box(-.22,.22,3.3,3.9,-2.3,-.5,'metal',c,.08)
    # rotor
    H=(0,4.22,-1.4);g.lathe([(.15,3.7),(.13,4.05),(.30,4.10),(.32,4.26),(.16,4.34),(0,4.36)],'metal',STL*.8,12,c=(0,-1.4))
    for i in range(5):
        a=.42+i*2*math.pi/5;D=np.array([math.cos(a),0,math.sin(a)]);bw=np.array([-D[2],0,D[0]]);o=np.array(H);L=[(.25,.06),(1.3,.03),(3.6,-.10),(5.8,-.36),(8.1,-.78)];P=[o+D*q+[0,h,0] for q,h in L];g.tube([o,P[1]],.055,'metal',STL*.7,5)
        for j in range(1,4):
            A,B=P[j],P[j+1];w0,w1=.23,.23;th=.022
            for sg in (1,-1): g.quad(A-bw*w0+[0,sg*th,0],A+bw*w0+[0,sg*th,0],B+bw*w1+[0,sg*th,0],B-bw*w1+[0,sg*th,0],'metal',(hx('3a3e42') if j<3 else hx('3a3e42')) if j<3 or sg<0 else hx('3a3e42'),n=(0,float(sg),0),k=.15)
            for sg in (1,-1): g.quad(A+bw*w0*sg-[0,th,0],B+bw*w1*sg-[0,th,0],B+bw*w1*sg+[0,th,0],A+bw*w0*sg+[0,th,0],'metal',DRK,n=bw*sg)
        A=P[4]-D*.42+[0,.075,0];g.quad(A-bw*.23,A+bw*.23,P[4]+bw*.23+[0,.026,0],P[4]-bw*.23+[0,.026,0],'metal',Y,n=(0,1.,0));g.quad(P[4]-bw*.23-[0,.022,0],P[4]+bw*.23-[0,.022,0],P[4]+bw*.23+[0,.022,0],P[4]-bw*.23+[0,.022,0],'metal',Y,n=D)
    # tail
    prism(g,[(8.4,2.95),(9.7,2.75),(10.9,5.0),(10.35,5.05),(9.5,4.2)],.07,'metal',c,k=.2);wing(g,((.2,2.9,8.2),(.2,2.9,9.2)),((2.2,2.95,8.6),(2.2,2.95,9.3)),(.09,.05),t=c);wing(g,((-.2,2.9,8.2),(-.2,2.9,9.2)),((-2.2,2.95,8.6),(-2.2,2.95,9.3)),(.09,.05),t=c)
    rcyl(g,(.05,4.75,10.45),(.40,4.75,10.45),.09,'metal',STL*.7,8)
    for i in range(4): a=.5+i*math.pi/2;d=np.array([0,math.sin(a),math.cos(a)]);e=np.array([0,-d[2],d[1]]);p=np.array([.36,4.75,10.45]);g.quad(p+d*.12-e*.09,p+d*.12+e*.09,p+d*1.45+e*.09,p+d*1.45-e*.09,'metal',hx('3a3e42'),n=(1.,0,0));g.quad(p+d*.12-e*.09-[.03,0,0],p+d*.12+e*.09-[.03,0,0],p+d*1.45+e*.09-[.03,0,0],p+d*1.45-e*.09-[.03,0,0],'metal',hx('3a3e42'),n=(-1.,0,0));g.quad(p+d*1.2-e*.092+[.004,0,0],p+d*1.2+e*.092+[.004,0,0],p+d*1.45+e*.092+[.004,0,0],p+d*1.45-e*.092+[.004,0,0],'metal',Y,n=(1.,0,0))
    for s in (-1,1):
        # tanks at the sides, wheels, windows, door
        loft(g,[(-1.9,1.05,.08,.08,.08,2),(-1.7,1.05,.26,.26,.26,2),(-1.2,1.05,.36,.36,.36,2),(1.4,1.05,.36,.36,.36,2),(1.9,1.05,.24,.24,.24,2),(2.1,1.05,.06,.06,.06,2)],lambda z,a:(c*1.02 if a>-28 and a<208 else c2,.25),12,x=s*1.50)
        for z in (-3.3,-2.25,-1.2,-.15,.9): disc(g,s*1.252,2.12,z,.21,(s,0,0),rim=c*.7)
        x0,x1=sorted((s*1.245,s*1.275));g.box(x0,x1,.95,2.95,-4.15,-3.95,'metal',c*.7);g.box(x0,x1,2.86,2.92,-4.2,-1.9,'metal',STL);g.box(x0,x1,1.02,1.06,-4.15,-2.7,'metal',c*.7)
        rcyl(g,(s*1.1,1.1,1.0),(s*1.72,.45,1.35),.06,'metal',STL,6);g.join(rwheel(.42,.24),mv(s*1.66,.42,1.4,ry=0 if s>0 else math.pi));rcyl(g,(s*1.2,1.9,1.45),(s*1.72,.6,1.42),.04,'metal',GAL,6)
        g.join(rwheel(.28,.15),mv(s*.10,.28,-4.75,ry=0 if s>0 else math.pi))
        dec(g,num,s*5.0 if 0 else 0,0,.1,.1,0) if 0 else None;g.box(*sorted((s*1.24,s*1.40)),1.0,1.06,-4.0,-3.2,'metal',GAL*.8)
    rcyl(g,(0,.95,-4.7),(0,.30,-4.75),.055,'metal',STL,6);dec(g,num,2.2,1.35,1.5,1.0,1.262,hx('e8e6da'),'x',1);dec(g,num,-2.2,1.35,1.5,1.0,-1.262,hx('e8e6da'),'x',-1)
    g.box(-.12,.12,.70,.80,-3.4,-3.1,'plain',hx('d8d4c4'),.02);g.tube([(0,3.2,3.2),(0,3.75,3.6)],.018,'metal',DRK,4);g.tube([(.7,1.3,-6.1),(.7,1.3,-7.1)],.02,'metal',STL,4);g.lathe([(.05,.55),(.17,.60),(.17,.72),(.05,.80)],'metal',DRK,10,c=(0,-5.6));g.box(-1.0,1.0,3.10,3.22,1.7,2.3,'metal',c*.9,.03);return g
# ---------------------------------------------------------------- fighter
def jet(seed=0,c='7d909e',c2='b4bfc5',num='tb07'):
    g=G();c,c2=hx(c),hx(c2);r=rnd(seed);ph=r.random(6)*6.28;cam=lambda x,z:c if math.sin(x*1.3+ph[0]+1.6*math.sin(z*.9+ph[1]))+math.sin(z*1.15+ph[2]+x*.6)>.15 else c2*.93
    S=[(-8.1,1.86,.03,.03,.03,2),(-7.6,1.87,.19,.18,.18,2),(-6.9,1.89,.36,.34,.33,2),(-6.0,1.92,.52,.50,.46,2.1),(-5.0,1.97,.64,.64,.56,2.3),(-4.0,2.03,.74,.74,.62,2.5),(-3.0,2.08,.84,.80,.66,2.8),(-1.8,2.10,.94,.80,.68,3.2),(0,2.10,1.0,.74,.66,3.4),(2.,2.10,1.0,.66,.62,3.4),(4.,2.10,.92,.55,.55,3.),(5.6,2.10,.66,.40,.42,2.6),(6.9,2.10,.30,.18,.22,2.2)]
    loft(g,S,lambda z,a:(hx('4a5258'),.3) if z<-7.2 else (c2,.25) if ((a+90)%360-90<-24 or a>204) else (cam(math.cos(math.radians(a)),z),.25),20)
    # canopy
    loft(g,[(-5.55,2.44,.10,.06,.10,2),(-5.2,2.48,.30,.28,.14,2.2),(-4.6,2.54,.39,.46,.2,2.3),(-3.8,2.58,.42,.55,.25,2.3),(-3.1,2.60,.40,.48,.25,2.3),(-2.4,2.62,.32,.28,.22,2.2),(-1.9,2.64,.20,.12,.2,2)],lambda z,a:(hx('2a3a40'),1.,'plain') if z<-2.6 else (c,.25),14,cap=0)
    for z,rx,h in ((-4.95,.36,.40),(-3.0,.41,.48)): g.tube([(rx*math.cos(q)*1.03,2.55+h*math.sin(q)*1.03,z) for q in np.linspace(0,math.pi,9)],.028,'metal',c*.8,4)
    g.box(-.24,.24,2.35,2.95,-3.65,-3.45,'cloth',hx('3a4034'),.05)
    # air ducts and engines
    for s in (-1,1):
        P=[(-3.0,1.52),(-2.5,2.50),(3.6,2.52),(5.4,2.42),(5.4,1.64),(3.4,1.46),(-2.0,1.42)];x0,x1=sorted((s*.80,s*1.62));prism(g,P,x1,'metal',c2*.98,w0=x0,skip=(0,),k=.22,tt={1:c,2:c})
        g.quad((x0+.05,1.56,-3.02),(x1-.05,1.56,-3.02),(x1-.05,2.44,-2.57),(x0+.05,2.44,-2.57),'plain',hx('b8301f'),n=(0,.4,-1.),k=.1);g.quad((x0,1.52,-3.),(x1,1.52,-3.),(x1,2.5,-2.5),(x0,2.5,-2.5),'metal',c*.7,n=(0,.4,-1.))
        K=G();K.lathe([(.55,0),(.56,.5),(.50,1.0),(.42,1.35),(.38,1.35),(.43,.9),(.30,.5),(0,.5)],'metal',hx('5a5652'),16,k=.25);g.join(K,mv(s*.82,2.04,5.3,rx=math.pi/2));[g.tube([(s*.82+.505*math.cos(q),2.04+.505*math.sin(q),6.2),(s*.82+.425*math.cos(q),2.04+.425*math.sin(q),6.64)],.012,'metal',DRK*1.3,3) for q in np.linspace(0,2*np.pi,12,endpoint=False)]
        # wings, tails, fins
        wing(g,((s*1.55,2.22,-1.9),(s*1.55,2.22,4.2)),((s*5.3,2.12,2.5),(s*5.3,2.12,4.35)),(.24,.07),t=c,edge=c*.8);wing(g,((s*1.0,2.4,-4.2),(s*1.55,2.25,-1.6)),((s*1.6,2.2,-1.9),(s*1.62,2.2,-1.5)),(.08,.05),t=c) if 0 else None
        wing(g,((s*1.45,2.0,4.6),(s*1.45,2.0,6.9)),((s*3.7,1.96,6.4),(s*3.7,1.96,7.5)),(.12,.05),t=c2*.95);wing(g,((s*1.25,2.45,3.3),(s*1.25,2.45,6.3)),((s*1.95,5.05,5.6),(s*1.95,5.05,7.0)),(.14,.06),t=c,edge=c*.8)
        g.quad((s*2.6,2.16,4.02),(s*4.9,2.13,4.10),(s*4.9,2.13,4.13),(s*2.6,2.16,4.05),'plain',DRK,n=(0,1.,0))
        # rockets under the wings
        for x,y,L in ((3.0,1.72,3.0),(4.2,1.78,2.6),(5.36,2.12,2.7)):
            z0=1.6 if x<5 else 2.0;K=G();K.lathe([(0,0),(.05,.08),(.09,.30),(.09,L),(0,L)],'metal',hx('dcdcd4'),10,k=.2);g.join(K,mv(s*x,y,z0+L*.62,rx=-math.pi/2));g.box(s*x-.04,s*x+.04,y+.08,2.12,z0-.1,z0+1.1,'metal',c*.85) if x<5 else None
            for q in range(4):
                a=q*math.pi/2+math.pi/4;d=np.array([math.cos(a),math.sin(a),0.])
                for z,h in ((z0+L*.62-.5,.20),(z0-.38*L+.9,.15)):
                    p=np.array([s*x,y,z]);T=[p+d*.09,p+d*(.09+h)+[0,0,.12],p+d*(.09+h)+[0,0,.26],p+d*.09+[0,0,.30]];nn=np.array([-d[1],d[0],0]);g.quad(*T,'metal',hx('b8b8b0'),n=nn);g.quad(*[q_-nn*.004 for q_ in T],'metal',hx('b8b8b0'),n=-nn)
        # wheels
        rcyl(g,(s*1.25,1.5,1.7),(s*1.5,.45,1.9),.07,'metal',GAL,8);rcyl(g,(s*1.3,1.5,2.6),(s*1.48,.7,1.92),.035,'metal',GAL,5);g.join(rwheel(.40,.22,'c8ccce'),mv(s*1.50,.40,1.9,ry=0 if s>0 else math.pi));g.box(*sorted((s*1.62,s*1.66)),.75,1.45,1.3,2.5,'metal',c2,.02)
        g.join(rwheel(.27,.13,'c8ccce'),mv(s*.10,.27,-4.3,ry=0 if s>0 else math.pi));dec(g,num,s*0+(5.05 if s>0 else -5.05),3.1,.85,.62,1.60,hx('f0ece0'),'x',s) if 0 else None;dec(g,num,-(-2.4 if s<0 else 2.4) if 0 else (-1.0 if s>0 else 1.0),1.66,1.1,.72,s*1.628,hx('b8301f'),'x',s)
    rcyl(g,(0,1.45,-4.1),(0,.30,-4.3),.06,'metal',GAL,8);g.box(-.30,-.26,.85,1.45,-4.7,-3.9,'metal',c2,.02);g.box(.26,.30,.85,1.45,-4.7,-3.9,'metal',c2,.02);g.tube([(0,1.86,-8.05),(0,1.86,-9.0)],.022,'metal',STL,5);g.box(-.10,.10,.62,.76,-4.55,-4.45,'plain',hx('f0ece0'),.02,k=.8)
    g.box(-.07,.07,2.70,2.86,-.6,3.4,'metal',c,.03);return g
def jladder(seed=0):
    """steps to the cockpit"""
    g=G();c=hx('d8a62a')
    for x in (-.28,.28): g.tube([(x,0,.95),(x,1.95,0),(x,2.35,0)],.022,'metal',c,5);g.tube([(x,0,-.1),(x,1.6,.17)],.016,'metal',c,4)
    for i in range(7): y=.22+i*.27;g.box(-.28,.28,y-.02,y+.02,.95-.95*y/1.95-.07,.95-.95*y/1.95+.07,'metal',c*.9)
    g.box(-.34,.34,1.93,1.97,-.35,.06,'plate',GAL);return g
# ---------------------------------------------------------------- rocket in the bunker
def rocket(H=9.8,seed=0,R=.66):
    """stands on its tail, y=0 at the table"""
    g=G();w=hx('e4e4de');d=hx('3a4034');rd=hx('b8362a');b=hx('26282a');P=[(0,.10,DRK),(.30,.10,DRK),(.44,-.42 if 0 else .0,STL*.7),(.40,.42,STL*.7)];g.lathe([(.18,.62,DRK),(.46,.02,STL*.8),(.50,.02,STL*.8),(.30,.70,STL*.7)],'metal',STL,18,k=.3)
    L=[(R*.86,.55,d),(R*1.02,.62,d),(R*1.02,1.60,d)];g.lathe(L,'metal',d,24,k=.2);z=1.60
    for h,c in ((.10,rd),(1.55,w),(.08,b),(1.75,w),(.55,d),(1.10,w),(.10,rd)): g.lathe([(R,z),(R,z+h)],'metal',c,24,k=.25);z+=h
    T=H-z;N_=[(R*(1-(q**1.9)),z+T*q) for q in (0,.12,.26,.42,.58,.74,.88,.97,1)];g.lathe(N_,'metal',d*1.15,24,k=.25);g.tube([(0,H-.05,0),(0,H+.45,0)],.022,'metal',STL,5)
    for y in (1.62,3.28,4.90,6.0): g.lathe([(R,y-.03),(R+.022,y-.025),(R+.022,y+.025),(R,y+.03)],'metal',STL,24)
    for i in range(4):
        a=math.pi/4+i*math.pi/2;L_=G();prism(L_,[(.60,.30),(1.45,.05),(1.45,.85),(.62,2.05)],.035,'metal',d);g.join(L_,mv(0,0,0,ry=a));L_=G();L_.box(-.05,.05,1.7,6.6,R-.01,R+.07,'metal',w*.9,skip='kb');g.join(L_,mv(0,0,0,ry=a+.42 if i%2 else a-.42))
    for i in range(8): a=i*math.pi/4;L_=G();L_.quad((-.258*R/.66,3.36,R*.934),(.258*R/.66,3.36,R*.934),(.258*R/.66,3.36+.5,R*.934),(-.258*R/.66,3.36+.5,R*.934),'metal',b if i%2 else w,n=(0,0,1.));g.join(L_,mv(0,0,0,ry=a)) if 0 else None
    for a in (0.,math.pi): L_=G();dec(L_,'num07',0,4.05,.62,.78,R*1.012,hx('b8301f'));g.join(L_,mv(0,0,0,ry=a))
    return g
def ltable(seed=0,h=1.1):
    """launch table: ring on legs over a fire cone"""
    g=G();c=hx('7a8288');g.lathe([(.62,h-.16),(1.35,h-.16),(1.35,h),(.62,h),(.62,h-.16)],'metal',c,20)
    for i in range(4): a=math.pi/4+i*math.pi/2;x,z=1.12*math.cos(a),1.12*math.sin(a);bar(g,(x*1.35,0,z*1.35),(x,h-.12,z),.20,.20,'metal',c*.9);g.box(x*1.35-.2,x*1.35+.2,0,.05,z*1.35-.2,z*1.35+.2,'metal',STL);bar(g,(x*.8,h,z*.8),(x*.62,h+.55,z*.62),.10,.16,'metal',hx('d8a62a'))
    g.lathe([(1.15,0),(.60,.22),(.20,.62),(0,.72)],'metal',hx('4a4642'),16)
    for i in range(12): a=i*math.pi/6;rcyl(g,(1.24*math.cos(a),h,1.24*math.sin(a)),(1.24*math.cos(a),h+.05,1.24*math.sin(a)),.035,'metal',STL,5)
    return g
def gantry(H=8.4,seed=0,w=1.5,arm=1.4):
    """service mast beside a rocket; arms go to +x"""
    g=G();c=hx('c0452f');y0=.0
    for sx in (-1,1):
        for sz in (-1,1): g.box(sx*w/2-.06,sx*w/2+.06,0,H,sz*w/2-.06,sz*w/2+.06,'metal',c,skip='b');g.box(sx*w/2-.18,sx*w/2+.18,0,.04,sz*w/2-.18,sz*w/2+.18,'metal',STL)
    n=int(H/1.4)
    for i in range(n):
        a,b=.1+i*(H-.2)/n,.1+(i+1)*(H-.2)/n
        for s in (-1,1): p,q=((-w/2,w/2) if i%2 else (w/2,-w/2));g.tube([(p,a,s*w/2),(q,b,s*w/2)],.028,'metal',c*.95,4);g.tube([(s*w/2,a,p),(s*w/2,b,q)],.028,'metal',c*.95,4) if s<0 else None;bar(g,(-w/2,b,s*w/2),(w/2,b,s*w/2),.06,.08,'metal',c)
    for y in (2.9,5.4,7.7):
        if y>H: continue
        g.box(-w/2,w/2+arm*.55,y-.05,y,-w/2,w/2,'plate',GAL*.9)
        for s in (-1,1): g.tube([(-w/2,y+1.,s*w/2),(w/2+arm*.55,y+1.,s*w/2)],.02,'metal',YEL,5);[g.tube([(x,y,s*w/2),(x,y+1.,s*w/2)],.016,'metal',YEL,4) for x in np.linspace(w/2,w/2+arm*.55,3)]
        rcyl(g,(w/2,y+.45,0),(w/2+arm,y+.45,0),.05,'metal',DRK,6);rcyl(g,(w/2+arm-.12,y+.45,0),(w/2+arm,y+.45,0),.11,'metal',YEL,8);g.tube([(w/2,y+.2,.3),(w/2+arm*.5,y-.25,.34),(w/2+arm,y+.40,.12)],.032,'plain',DRK,5)
    for z in (-.22,.22): g.box(-w/2-.12,-w/2-.08,0,H+.9,z-.02,z+.02,'metal',YEL)
    for i in range(int(H/.32)): g.box(-w/2-.115,-w/2-.085,.3+i*.32-.012,.3+i*.32+.012,-.22,.22,'metal',YEL,skip='lr')
    return g

# ---------------------------------------------------------------- army cars
def box8(g,x0,x1,z0,z1,y0,y1,in_,l,t,k=0.,skip=''):
    """box whose top is smaller by in_ = (x, front, rear)"""
    a,f,r=in_;B=[(x0,y0,z1),(x1,y0,z1),(x1,y0,z0),(x0,y0,z0)];T=[(x0+a,y1,z1-r),(x1-a,y1,z1-r),(x1-a,y1,z0+f),(x0+a,y1,z0+f)]
    for i,q in enumerate('frkl'): j=(i+1)%4;q in skip or g.quad(B[i],B[j],T[j],T[i],l,t,k=k)
    't' in skip or g.quad(T[0],T[1],T[2],T[3],l,np.minimum(1.2,hx(t)*1.05),k=k)
def apc(seed=0,c='6a7156',num='tb07'):
    """eight wheels, front at -z, 7.4 m"""
    g=G();c=hx(c);D=DRK;q=c*.9;P=[(-3.45,.62),(-3.78,1.22),(-2.55,1.98),(3.25,2.06),(3.62,1.45),(3.40,.68)];w=[1.02,1.22,1.16,1.18,1.26,1.08];prism(g,P,w,'metal',c,tt={5:c*.6},k=.12)
    for s in (-1,1):
        # shelf over the wheels
        prism(g,[(-3.30,1.12),(-3.1,1.42),(3.45,1.46),(3.5,1.20)],1.44,'metal',c*1.04,w0=.95) if s>0 else prism(g,[(-3.30,1.12),(-3.1,1.42),(3.45,1.46),(3.5,1.20)],-.95,'metal',c*1.04,w0=-1.44)
        for i,z in enumerate((-2.55,-.98,.86,2.42)): g.join(twheel(.56,.34,rim='66705a'),mv(s*1.06,.56,z,ry=0 if s>0 else math.pi));g.box(*sorted((s*.8,s*1.2)),.50,.66,z-.10,z+.10,'metal',D)
        for z,l in ((-1.8,.7),(-.1,.62),(1.62,.7)): g.box(*sorted((s*1.27,s*1.45)),1.46,1.80,z-l/2,z+l/2,'metal',q,.02)
        g.box(*sorted((s*.72,s*1.02)),1.16,1.38,-3.80,-3.70,'metal',D,.02);disc(g,s*.80,1.27,-3.812,.075,(0,0,-1.),t=hx('f0ece0'),ax='z',m=8);g.box(*sorted((s*.5,s*.62)),.76,.92,-3.75,-3.55,'metal',STL)
        g.tube([(s*1.0,1.9,3.0),(s*1.02,3.6,3.1)],.013,'metal',D,3);dec(g,num,-s*1.9,1.58 if 0 else 1.50,.55,.42,s*1.30 if 0 else s*1.462,hx('e8e6da'),'x',s) if 0 else None
        for z in (.35,1.25): g.box(*sorted((s*1.165,s*1.20)),1.66,1.86,z-.12,z+.12,'plain',GLD,k=.8)
        g.box(*sorted((s*.62,s*.98)),2.06,2.12,1.5,2.4,'metal',q,.02)
    g.quad((-.62,1.50,-3.40),(.62,1.50,-3.40),(.62,1.72,-3.04),(-.62,1.72,-3.04),'metal',D*1.3,n=(0,.85,-.53))
    for x in (-.36,.36): g.box(x-.24,x+.24,1.98,2.12,-2.50,-2.02,'metal',c*1.05,.03);g.quad((x+.18,2.0,-2.507),(x-.18,2.0,-2.507),(x-.18,2.10,-2.507),(x+.18,2.10,-2.507),'plain',GLD,n=(0,0,-1.),k=.9)
    # turret and gun
    T=G();box8(T,-.82,.82,-.95,1.05,0,.52,(.20,.30,.16),'metal',c*1.02,.12);T.box(-.16,.16,.10,.34,-1.30,-.70,'metal',c*.9,.03);rcyl(T,(0,.22,-1.2),(0,.24,-3.25),.045,'metal',D*1.4,8);rcyl(T,(0,.24,-3.25),(0,.243,-3.55),.075,'metal',D,8);rcyl(T,(.20,.20,-1.1),(.20,.21,-1.9),.025,'metal',D,6)
    T.lathe([(.30,.52),(.30,.60),(0,.62)],'metal',c*.92,12,c=(-.30,.25));T.box(.22,.52,.52,.78,-.35,.02,'metal',c*.95,.03);T.quad((.50,.58,-.357),(.24,.58,-.357),(.24,.74,-.357),(.50,.74,-.357),'plain',GLD,n=(0,0,-1.),k=.9)
    for s in (-1,1):
        for i in range(3): rcyl(T,(s*(.74+.02*i),.22,-.45+.17*i),(s*(1.02+.02*i),.40,-.62+.17*i),.045,'metal',D*1.3,6)
    g.join(T,mv(0,2.08,-.35,ry=.22));g.box(-.85,.85,1.10,1.55,3.52,3.75,'metal',q,.03);g.tube([(-.6,1.5,3.8),(.6,1.5,3.8)],.05,'cloth',hx('5a6050'),6);g.join(twheel(.56,.26,rim='66705a'),mv(0,1.1,3.86,ry=-math.pi/2)) if 0 else None
    for x in (-.5,.5): g.join(jcan(),mv(x*1.4,1.56,3.62,ry=.0))
    dec(g,num,0,1.10,.62,.46,-3.80,hx('e8e6da'),'z',-1) if 0 else None;return g
def jcan(c='4a5a3a'):
    g=G();g.box(-.17,.17,0,.44,-.08,.08,'metal',hx(c),.03);g.box(-.08,.08,.44,.50,-.02,.02,'metal',hx(c)*.9);return g
def atruck(kind='tent',seed=0,c='666d50'):
    """six wheels, front at -z, 7.2 m; kind: tent, fuel, plow, box, bed"""
    g=G();c=hx(c);D=DRK;r=rnd(seed);g.box(-.42,.42,.72,.98,-3.2,3.6,'metal',D*1.2,skip='f')
    # cab: flat front, slanted windscreen
    P=[(-3.55,.80),(-3.62,1.62),(-3.40,2.52),(-3.22,2.66),(-1.90,2.68),(-1.82,2.58),(-1.82,.86)];w=[1.16,1.20,1.08,1.02,1.02,1.08,1.18];prism(g,P,w,'metal',c,k=.2)
    q=.045;n0=np.array([0,.24,-1.]);g.quad((1.06,1.70,-3.612),(-1.06,1.70,-3.612),(-.98,2.44,-3.432),(.98,2.44,-3.432),'plain',GLD,n=(0,.24,-.97),k=.95);g.box(-.03,.03,1.68,2.46,-3.63,-3.42,'metal',c*.8) if 0 else bar(g,(0,1.68,-3.625),(0,2.46,-3.435),.05,.03,'metal',c*.85)
    for s in (-1,1):
        X=lambda y:1.20-(y-1.62)*.133;f=.008;Q=[(s*(X(1.72)+f),1.72,-2.06),(s*(X(1.72)+f),1.72,-3.42),(s*(X(2.42)+f),2.42,-3.24),(s*(X(2.42)+f),2.42,-2.06)];g.quad(*Q[::s],'plain',GLD,k=.95);bar(g,(s*(X(1.7)+.012),1.7,-2.62),(s*(X(2.44)+.012),2.44,-2.62),.04,.03,'metal',c*.85)
        g.box(*sorted((s*1.19,s*1.225)),.95,1.60,-2.66,-2.62,'metal',c*.7);g.box(*sorted((s*1.2,s*1.24)),1.48,1.53,-2.2,-2.05,'plain',D);g.tube([(s*1.16,2.40,-3.40),(s*1.48,2.30,-3.50),(s*1.48,1.70,-3.50),(s*1.18,1.62,-3.56)],.014,'metal',D,4);g.box(*sorted((s*1.36,s*1.56)),1.78,2.20,-3.54,-3.50,'plain',D,.01)
        for z,dd in ((-2.70,0),(1.35,1),(2.62,1)): g.join(twheel(.53,.30,0,dd,'66705a'),mv(s*.92,.53,z,ry=0 if s>0 else math.pi))
        a=np.linspace(-.05,math.pi+.05,7);A=[(-2.70-.70*math.cos(u),.56+.70*math.sin(u)) for u in a]
        for i in range(6): (z0,y0),(z1,y1)=A[i],A[i+1];g.quad((s*.62,y0,z0),(s*1.26,y0,z0),(s*1.26,y1,z1),(s*.62,y1,z1),'plain',D*.8,n=np.array([0,math.sin((a[i]+a[i+1])/2),-math.cos((a[i]+a[i+1])/2)])*1.)
        g.box(*sorted((s*.72,s*1.10)),1.02,1.22,-3.70,-3.58,'metal',D,.02);disc(g,s*.91,1.12,-3.712,.085,(0,0,-1.),t=hx('f0ece0'),ax='z',m=8);g.box(*sorted((s*.5,s*1.12)),.62,1.02,-1.4,-.35,'metal',c*.8,.04) if s>0 else rcyl(g,(s*.82,.82,-1.45),(s*.82,.82,-.40),.27,'metal',c*.8,12)
        g.box(*sorted((s*.55,s*1.2)),1.05,1.10,.65,3.4,'metal',D*1.2)
    g.box(-1.2,1.2,.62,.92,-3.86,-3.62,'metal',D*1.3,.03);g.box(-.7,.7,1.28,1.56,-3.665,-3.60,'metal',D);[g.box(-.66,.66,1.30+i*.065,1.335+i*.065,-3.685,-3.66,'metal',c*.7) for i in range(4)];g.join(twheel(.53,.28),mv(-.14,1.72,-1.62)) if kind in('fuel','bed') else rcyl(g,(-.95,.9,-1.70),(-.95,2.95,-1.70),.06,'metal',STL,6)
    L=G()
    if kind in('tent','bed'):
        for s in (-1,1): L.box(*sorted((s*1.16,s*1.22)),1.18,1.78,-1.42,3.55,'pwood',c*1.05);[L.box(*sorted((s*1.21,s*1.25)),1.10,1.80,z-.04,z+.04,'metal',c*.7) for z in np.linspace(-1.38,3.5,6)]
        L.box(-1.22,1.22,1.12,1.20,-1.45,3.58,'pwood',c*.8);L.box(-1.22,1.22,1.18,1.78,3.52,3.58,'pwood',c*1.05);L.box(-1.22,1.22,1.18,1.90,-1.45,-1.40,'pwood',c*1.05)
    if kind=='tent':
        A=[(-1.24,1.70),(-1.24,2.72),(-1.16,2.94),(-.92,3.10),(-.4,3.18),(.4,3.18),(.92,3.10),(1.16,2.94),(1.24,2.72),(1.24,1.70)];Z=np.linspace(-1.46,3.6,11);T=np.array([[(x*(1-.012*(i%2)),y-.035*(i%2)*(y>2),z) for x,y in A] for i,z in enumerate(Z)]);k=CNV;L.sheet(T,'cloth',k,flip=True)
        for z,sg in ((-1.46,-1),(3.6,1)): V=np.array([(x,y,z) for x,y in A]);m=len(V);L.add(V,np.tile((0,0,float(sg)),(m,1)),V[:,:2],[(0,i,i+1) for i in range(1,m-1)],'cloth',k*(.92 if sg<0 else .55) if sg<0 else k*.9)
        L.quad((-.62,1.78,3.612),(.62,1.78,3.612),(.62,2.86,3.612),(-.62,2.86,3.612),'cloth',hx('22251e'),n=(0,0,1.));[L.tube([(s*1.25,1.62,z),(s*1.25,1.9,z)],.01,'cloth',hx('c8c0a0'),3) for s in (-1,1) for z in np.linspace(-1.2,3.4,8)]
    if kind=='fuel':
        S=[(-1.40,1.98,1.02,.72,.72,2.6),(-1.30,1.98,1.12,.82,.80,2.6),(3.45,1.98,1.12,.82,.80,2.6),(3.55,1.98,1.02,.72,.72,2.6)];loft(L,S,lambda z,a:(hx('d2a63a') if -.05<z and (abs((a+90)%360-90)<13 or abs((a+90)%360-90-180)<13) else c,.25),20);[L.lathe([(.30,0),(.30,.12),(.24,.16),(0,.16)],'metal',c*.9,12,c=(0,z)) for z in ()]
        for z in (-.2,1.1,2.4): K=G();K.lathe([(.30,0),(.30,.12),(.24,.16),(0,.16)],'metal',c*.9,12);L.join(K,mv(0,2.78,z))
        for z in (-1.0,1.1,3.1): L.box(-1.05,1.05,1.05,1.32,z-.09,z+.09,'metal',D*1.2)
        L.box(-.35,.35,2.80,2.83,-1.2,3.3,'plate',GAL*.8);[L.tube([(s*.42,2.76,-1.2),(s*.42,3.02,-1.1),(s*.42,3.02,3.2),(s*.42,2.76,3.3)],.018,'metal',YEL,4) for s in (-1,1)]
        [L.tube([(x,1.0,3.62),(x,2.95,3.62)],.018,'metal',GAL,4) for x in (.5,.9)];[L.box(.5,.9,1.15+i*.3,1.18+i*.3,3.60,3.64,'metal',GAL,skip='lr') for i in range(6)];dec(L,'s_fuel',-.8,1.70,1.2,.40,1.128,W,'x',1) if 0 else None;L.box(-1.0,-.3,1.1,1.65,3.52,3.80,'metal',hx('a8342a'),.02)
    if kind=='box':
        L.box(-1.24,1.24,1.12,3.12,-1.45,3.6,'metal',c,.04,k=.1);[L.box(*sorted((s*1.235,s*1.262)),1.2,3.05,z-.03,z+.03,'metal',c*.85) for s in (-1,1) for z in np.linspace(-1.2,3.4,5)];L.box(-.5,.5,1.25,2.95,3.59,3.63,'metal',c*.92,.01);L.box(-.8,.8,3.12,3.40,.2,1.8,'metal',c*.9,.04)
        for s in (-1,1): L.quad(*[(s*1.266,2.2,b) for b in (0,)][:0] or [(s*1.268,2.15,1.6),(s*1.268,2.15,.9),(s*1.268,2.6,.9),(s*1.268,2.6,1.6)],'plain',GLD,n=(float(s),0,0),k=.9)
    if kind=='plow':
        L.box(-1.2,1.2,1.12,1.95,-1.3,3.4,'metal',hx('c7742a'),.05);prism(L,[(-1.1,1.95),(-.9,2.45),(3.0,2.45),(3.3,1.95)],1.1,'metal',hx('c7742a'));bl=G();a=np.linspace(-1.05,.95,7);Q=np.array([[(x,.72+.62*math.sin(u),.62-.62*math.cos(u)) for u in a] for x in np.linspace(-1.75,1.75,5)]);bl.sheet(Q,'metal',hx('d08a2c'),two=True);[bl.box(x-.03,x+.03,.2,1.25,.02,.34,'metal',D*1.3) for x in (-1.2,-.4,.4,1.2)];bl.box(-1.75,1.75,.06,.20,.20,.28,'metal',STL);g.join(bl,mv(0,0,-5.0,ry=.42));[bar(g,(s*.5,.75,-3.7),(s*.45,.6,-4.7),.12,.12,'metal',D*1.3) for s in (-1,1)]
        K=G();K.lathe([(.07,0),(.07,.12),(0,.15)],'plain',hx('e08a2a'),8,k=.6);g.join(K,mv(.6,2.68,-2.4))
    g.join(L);return g
def bowser(seed=0): return atruck('fuel',seed)
def tugc(seed=0,c='d8a62a'):
    """low airfield tug"""
    g=G();c=hx(c);prism(g,[(-1.7,.38),(-1.75,.80),(-1.6,.98),(.1,1.02),(.2,.86),(.95,.86),(1.05,1.05),(1.6,1.05),(1.68,.9),(1.62,.38)],.86,'metal',c,k=.25)
    for s in (-1,1):
        for z in (-1.05,1.0): g.join(twheel(.36,.24),mv(s*.72,.36,z,ry=0 if s>0 else math.pi))
        g.box(*sorted((s*.45,s*.7)),.64,.78,-1.80,-1.74,'plain',hx('f0ece0'),.02,k=.8)
    g.box(-.62,.62,.95,1.45,.62,.78,'cloth',DRK*1.2,.05);g.box(-.62,.62,.90,1.02,.22,.72,'cloth',DRK*1.2,.05);g.tube([(-.3,1.0,.05),(-.3,1.28,.18)],.02,'metal',DRK,5);[g.tube([(s*.8,1.0,.9),(s*.8,2.0,.8),(s*.76,2.02,-.3)],.03,'metal',DRK,5) for s in (-1,1)];g.box(-.86,.86,2.0,2.06,-.4,.95,'metal',c,.02);g.box(-.9,.9,.42,.60,-1.86,-1.72,'metal',DRK,.02);dec(g,'haz',0,.42,1.7,.18,-1.865,W,'z',-1);return g
def mtrol(seed=0):
    """trolley with rockets for a plane"""
    g=G();c=hx('8a9296');[g.box(x-.04,x+.04,.42,.50,-1.4,1.4,'metal',c) for x in (-.5,.5)];[g.box(-.6,.6,.40,.46,z-.05,z+.05,'metal',c*.9) for z in (-1.,1.)]
    for s in (-1,1):
        for z in (-1.05,1.05): g.join(rwheel(.22,.12),mv(s*.58,.22,z,ry=0 if s>0 else math.pi))
        for z in (-.7,.7): g.box(*sorted((s*.12,s*.52)),.50,.62,z-.05,z+.05,'metal',hx('d8a62a'))
        K=G();K.lathe([(0,0),(.06,.10),(.11,.36),(.11,2.7),(0,2.7)],'metal',hx('dfe0da'),12,k=.2);K.lathe([(.112,.62),(.112,.72)],'metal',hx('b8362a'),12);K.lathe([(.112,2.2),(.112,2.25)],'metal',DRK,12);g.join(K,mv(s*.32,.74,-1.45,rx=math.pi/2))
        for q in range(4):
            a=q*math.pi/2+math.pi/4;d=np.array([math.cos(a),math.sin(a),0]);nn=np.array([-d[1],d[0],0])
            for z,h in ((.85,.18),(-.55,.13)): p=np.array([s*.32,.74,z]);T=[p+d*.11,p+d*(.11+h)+[0,0,.14],p+d*(.11+h)+[0,0,.30],p+d*.11+[0,0,.34]];g.quad(*T,'metal',hx('b0b4b0'),n=nn);g.quad(*[t_-nn*.004 for t_ in T],'metal',hx('b0b4b0'),n=-nn)
    g.tube([(0,.45,-1.4),(0,.30,-2.1),(0,.62,-2.4)],.028,'metal',c*.8,5);return g
