"""snow on things and roofs, rock walls, mountains, forest, arched roofs"""
from kitc import *
from rt import RT
import kitq
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
class VN:
    """smooth noise by the place"""
    def __init__(s,seed=0,n=64): s.a=np.random.default_rng(seed).random((n,n));s.n=n
    def __call__(s,x,y):
        x=np.asarray(x,float);y=np.asarray(y,float);i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);n=s.n;A=s.a;return (A[i%n,j%n]*(1-u)*(1-v)+A[(i+1)%n,j%n]*u*(1-v)+A[i%n,(j+1)%n]*(1-u)*v+A[(i+1)%n,(j+1)%n]*u*v)*2-1
def fbm(N,x,y,o=4,g=.5):
    s=0.;a=1.;t=0.
    for k in range(o): s=s+a*N(x*2**k+7.3*k,y*2**k+3.1*k);t+=a;a*=g
    return s/t
def ridge(N,x,y,o=4,g=.55):
    s=0.;a=1.;t=0.
    for k in range(o): s=s+a*(1-np.abs(N(x*2**k+5.7*k,y*2**k+9.2*k)))**2;t+=a;a*=g
    return s/t
def snowy(g,a=1.,lo=.42,hi=.80,y0=-1e9,seed=0,occ=5.):
    """snow on what looks up to the open sky: amount for every corner"""
    g.fin();n=g.N[:,1];s=ss(lo,hi,n)*a;r=np.random.default_rng(seed);ph=r.random(6)*6.28;s=s*(.84+.16*np.sin(g.V[:,0]*2.3+ph[0]+1.7*np.sin(g.V[:,2]*1.9+ph[1])));s[(g.K>1.5)|(g.K<0)|(g.V[:,1]<y0)|(g.L==LI['snow'])]=0
    k=np.where(s>.02)[0]
    if occ and len(k):
        f=g.F[g.K[g.F[:,0]]<1.5];rt=RT(g.V.astype(np.float32),f);o=(g.V[k]+g.N[k]*.02+[0,.012,0]).astype(np.float32);q=np.zeros(len(k))
        for dx,dz in ((0,0),(.45,.1),(-.4,.25),(.1,-.5),(-.2,-.35)): d=np.array([dx,1.,dz]);d/=np.linalg.norm(d);q+=~rt.occ(o,np.tile(d,(len(k),1)).astype(np.float32),occ)
        s[k]*=ss(.25,.9,q/5)
    g.Sn=s;return g
# ---------------------------------------------------------------- roofs
def cap(s,p,u0,u1,v,n0,n1,h=.15,fine=1):
    """soft snow on the edge of a roof, a little over it; own light in the corners"""
    if u1-u0<.25: return
    r=np.random.default_rng(int(abs(u0*131+v*17+p.at*7+p.ax*3+p.O[0]*5+p.O[2]*11)*10)%99991);n=max(1,int((u1-u0)/(1.3 if fine else 6.)));U=np.linspace(u0-.03,u1+.03,n+1);m=(n0+n1)/2;Q=[(n1+.004,v-.11,.05),(n1+.055,v+.01,.02),(n1+.02,v+h*.72,.02),(n1-.07,v+h,.03),(m,v+h*1.12,.03),(n0,v+h*.7,.03),(n0-.38,v-.03,.0)] if fine else [(n1+.03,v-.08,.0),(n1-.02,v+h,.0),(n0-.3,v-.02,.0)]
    J=np.array([[(u,b+r.uniform(-1,1)*c+(-.05*r.random() if j==0 else 0),a+r.uniform(-1,1)*c*.8) for j,(a,b,c) in enumerate(Q)] for u in U]);L=G();L.sheet(J,'snow',W*1.02,uv=J[...,[0,2]]+J[...,[1]]*[0,1.]);L.fin()
    if (L.N@np.array([0,1.,.3])).mean()<0: L.N=-L.N;L.F=L.F[:,::-1]
    o=G();o.join(L)
    for i,sg in ((0,-1.),(n,1.)): V=J[i];k=len(V);o.add(np.vstack([V.mean(0)[None],V]),np.tile((sg,0,0),(k+1,1)),np.vstack([V.mean(0)[None],V])[:,[2,1]],[(0,j+1,j+2) for j in range(k-1)],'snow',W*.98)
    s.g.join(o,np.stack([p.R,p.Up,p.Nn,p.O],1))
def usesnow():
    """walls get snow on their roof edges, windows on their sills"""
    import fac,facp
    if getattr(fac,'_snow',0): return
    fac._snow=1;st0=fac.strip
    def strip(s,p,u0,u1,v0,v1,n0,n1,l,t=W,skip='k',c=0.,b=None,dep=True,**k):
        st0(s,p,u0,u1,v0,v1,n0,n1,l,t,skip,c,b,dep,**k)
        if getattr(s,'snow',0) and skip=='' and n1-n0>.2 and p.open and not p.s.nocap: cap(s,p,u0,u1,v1,n0,n1,.16,s.near(p)>0)
    fac.strip=strip;facp.strip=strip
    def sill(f,o0,o1,y,dz=.085):
        def w(w=2.4,h=2.4,d=.22,*a,**k):
            g=f(w,h,d,*a,**k);r=rnd(int(w*37+h*11));n=max(3,int(w/.4));X=np.linspace(-w/2-o0,w/2+o0,n+1);P=np.array([[(x,y+b*(.7+.5*math.sin(x*3+w)) if 0<j<3 else y-.01,z) for j,(z,b) in enumerate(((dz+.012,0),(dz-.01,.05),(-d*.45,.075),(-d+.03,.10)))] for x in X]);P[0,:,1]=y-.01;P[-1,:,1]=y-.01;L=G();L.sheet(P,'snow',W,uv=P[...,[0,2]]);L.fin()
            if L.N[:,1].mean()<0: L.N=-L.N;L.F=L.F[:,::-1]
            o=G();o.join(L);g.join(o);return g
        return w
    facp.winI=sill(kitq.winI,.06,0,.0);facp.winO=sill(kitq.winO,.05,0,.0,.09);cn=kitq.canopy
    def canopy(w=3.6,d=1.5,seed=0,c=None):
        g=cn(w,d,seed,c);n=max(3,int(w/.6));P=np.array([[(x,.22-.18*t+(.13*(1-abs(2*t-1)**4)*(.8+.3*math.sin(x*2.3)) if 0<i<n else -.01),d*t+(.03 if t==1 else 0)) for t in (0,.25,.6,.92,1.)] for i,x in enumerate(np.linspace(-w/2-.02,w/2+.02,n+1))]);L=G();L.sheet(P,'snow',W,uv=P[...,[0,2]]);L.fin()
        if L.N[:,1].mean()<0: L.N=-L.N;L.F=L.F[:,::-1]
        g.join(L);k=atl('ice');m=max(1,int(w/1.6));b=w/m
        for i in range(m): x=-w/2+b*i;g.add([(x,-.40,d+.035),(x+b,-.40,d+.035),(x+b,.0,d+.035),(x,.0,d+.035)],np.tile((0,.3,.95),(4,1)),k,[(0,1,2),(0,2,3)],'atl',W,k=2.)
        return g
    facp.canopy=canopy
def icicles(w=3.,seed=0,h=.38):
    g=G();u=atl('ice');m=max(1,round(w/1.6));b=w/m
    for i in range(m): x=-w/2+b*i;g.add([(x,-h,0),(x+b,-h,0),(x+b,0,0),(x,0,0)],np.tile((0,.3,.95),(4,1)),u if (i+seed)%2 else u[[1,0,3,2]],[(0,1,2),(0,2,3)],'atl',W,k=2.)
    return g
def shellroof(W_=28.,L=24.,y0=7.,rise=4.2,seed=0,over=.5,sky=((-.30,-.12),(.12,.30))):
    """arched roof over a hall: across = x, along = z; middle at 0; seen from outside and inside; sky = strips of glass (part of the half width)"""
    g=G();R=((W_/2)**2+rise**2)/(2*rise);yc=y0+rise-R;a1=math.asin((W_/2)/R);n=20;m=max(4,int(L/2.4));c=hx('aab4b6');A=np.linspace(-a1*1.03,a1*1.03,n+1);Z=np.linspace(-L/2-over,L/2+over,m+1);r=rnd(seed)
    P=lambda a,z,d=0.:np.array([(R+d)*math.sin(a),yc+(R+d)*math.cos(a),z])
    for i in range(n):
        a,b=A[i],A[i+1];mid=(a+b)/2/a1
        for j in range(m):
            z0,z1=Z[j],Z[j+1];gl=any(q[0]<mid<q[1] for q in sky) and j%2==1 and 0<j<m-1;na,nb=np.array([math.sin(a),math.cos(a),0]),np.array([math.sin(b),math.cos(b),0]);N_=np.array([na,nb,nb,na]);u0,u1=R*a,R*b
            if gl: g.add([P(a,z0,-.02),P(b,z0,-.02),P(b,z1,-.02),P(a,z1,-.02)],-N_,[(u0,z0),(u1,z0),(u1,z1),(u0,z1)],[(0,1,2),(0,2,3)],'plain',hx('d6e6f4')*.62,k=-1.)
            else: g.add([P(a,z0),P(b,z0),P(b,z1),P(a,z1)],-N_,[(z0,u0),(z0,u1),(z1,u1),(z1,u0)],[(0,1,2),(0,2,3)],'corr',c*.92)
            d=.10+.10*math.cos(mid*1.5);g.add([P(a,z0,d),P(b,z0,d),P(b,z1,d),P(a,z1,d)],N_,[(u0,z0),(u1,z0),(u1,z1),(u0,z1)],[(0,1,2),(0,2,3)],'snow' if abs(mid)<.90 else 'corr',W if abs(mid)<.90 else c)
    for a,sg in ((A[0],-1),(A[-1],1)):
        for j in range(m): z0,z1=Z[j],Z[j+1];q=[P(a,z0,-.10),P(a,z1,-.10),P(a,z1,.16),P(a,z0,.16)];g.quad(*(q[::-1] if sg>0 else q),'metal',STL,n=(float(sg),-.2,0));q=[P(a,z0,-.10),P(a*.985,z0,-.10),P(a*.985,z1,-.10),P(a,z1,-.10)];g.quad(*(q if sg>0 else q[::-1]),'metal',STL*.8,n=(0,-1.,0))
    for z,s in ((Z[0],-1),(Z[-1],1)):
        for i in range(n): a,b=A[i],A[i+1];g.quad(*[P(a,z,-.10),P(b,z,-.10),P(b,z,.20),P(a,z,.20)][::1 if s>0 else -1],'snow' if abs((a+b)/2/a1)<.9 else 'metal',W if abs((a+b)/2/a1)<.9 else STL,n=(0,0,float(s)))
    return g
def archrib(W_=28.,y0=7.,rise=4.2,seed=0,d=.75,c='5c6e78'):
    """bow of steel under the arched roof"""
    g=G();c=hx(c);R=((W_/2)**2+rise**2)/(2*rise);yc=y0+rise-R;a1=math.asin((W_/2)/R);n=16;A=np.linspace(-a1,a1,n+1);P=lambda a,e:np.array([(R-e)*math.sin(a),yc+(R-e)*math.cos(a),0.]);T=[P(a,.10) for a in A];B=[P(a,.10+d*(.35+.65*math.cos(a/a1*1.3))) for a in A]
    for i in range(n):
        for Q,w in ((T,.12),(B,.10)): bar(g,Q[i],Q[i+1],w,w,'metal',c,cap=False,up=(0,0,1))
        g.tube([T[i],B[i+1]] if i<n/2 else [B[i],T[i+1]],.026,'metal',c*.95,4);g.tube([T[i],B[i]],.026,'metal',c*.95,4) if i else None
    return g
def gable(W_=28.,y0=7.,rise=4.2,seed=0,l='corr',t='8fa0a6',win=1,d=.35):
    """end wall of an arched hall above the height y0; looks to +z, thick to -z"""
    g=G();t=hx(t);R=((W_/2)**2+rise**2)/(2*rise);yc=y0+rise-R;n=16;X=np.linspace(-W_/2,W_/2,n+1);Y=[yc+math.sqrt(max(R*R-x*x,0)) for x in X]
    for z,s in ((0.,1.),(-d,-1.)):
        for i in range(n): q=[(X[i],y0-.02,z),(X[i+1],y0-.02,z),(X[i+1],Y[i+1],z),(X[i],Y[i],z)];g.quad(*(q if s>0 else q[::-1]),l,t*(1. if s>0 else .8),n=(0,0,s),uv=[(a,b) for a,b,_ in (q if s>0 else q[::-1])])
    if win:
        k=5;w=1.9
        for i in range(k):
            x=(i-(k-1)/2)*(W_*.62/k);h=min(1.7,yc+math.sqrt(R*R-(abs(x)+w/2)**2)-y0-1.1)
            if h<.7: continue
            for z,s in ((.03,1.),(-d-.03,-1.)): u=atl('glass',rot=i%4);q=[(x-w/2,y0+.55,z),(x+w/2,y0+.55,z),(x+w/2,y0+.55+h,z),(x-w/2,y0+.55+h,z)];g.quad(*(q if s>0 else q[::-1]),'atl',W,uv=u,n=(0,0,s),k=.5);g.box(x-w/2-.06,x+w/2+.06,y0+.47,y0+.55,*sorted((z-.02*s,z+.07*s)),'metal',GRD);g.box(x-w/2-.06,x+w/2+.06,y0+.55+h,y0+.62+h,*sorted((z-.02*s,z+.05*s)),'metal',GRD);[g.box(x+e-.03,x+e+.03,y0+.55,y0+.55+h,*sorted((z-.02*s,z+.05*s)),'metal',GRD,skip='tb') for e in (-w/2,0,w/2)]
    return g
# ---------------------------------------------------------------- rock
def triuv(P,N):
    """metres of texture by the way a triangle looks"""
    a=np.abs(N);k=np.where(a[:,1]>np.maximum(a[:,0],a[:,2])*1.05,1,np.where(a[:,0]>a[:,2],0,2));U=np.zeros((len(P),2));m=k==1;U[m]=np.stack([P[m,0],-P[m,2]],1);m=k==0;U[m]=np.stack([P[m,2],P[m,1]],1);m=k==2;U[m]=np.stack([P[m,0],P[m,1]],1);return U
def rocky(V,F,sn,t='c6ccd6',l='rock',flat=.65,wide=0):
    """triangles with hard edges and with snow by the amount in the corners"""
    V=np.asarray(V,float);F=np.asarray(F,int);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);a=np.linalg.norm(n,axis=1);F=F[a>1e-6];n=n[a>1e-6]/a[a>1e-6][:,None];S=np.zeros_like(V);[np.add.at(S,F[:,j],n) for j in range(3)];S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;P=V[F].reshape(-1,3);N=np.repeat(n,3,0)*flat+S[F].reshape(-1,3)*(1-flat);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;g=G();g.add(P,N,triuv(P,np.repeat(n,3,0)),np.arange(len(P)).reshape(-1,3),l,hx(t));g.fin();g.Sn=np.asarray(sn)[F].ravel();g.U=g.U*(.36 if wide else 1.);return g
def vnorm(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);S=np.zeros_like(V);[np.add.at(S,F[:,j],n) for j in range(3)];return S/(np.linalg.norm(S,axis=1)[:,None]+1e-9)
def blocks(S,Y,seed,w=2.7,h=2.3,amp=1.25,til=.34):
    """offsets of broken plates: every plate has its own depth and its own tilt"""
    r=np.random.default_rng(seed);S=np.asarray(S,float);Y=np.asarray(Y,float);n0=int(S.min()//w)-2;n1=int(S.max()//w)+3;m0=int(Y.min()//h)-2;m1=int(Y.max()//h)+3;C=[];
    for i in range(n0,n1):
        for j in range(m0,m1): C.append((w*(i+.5+.5*(j%2)+r.uniform(-.42,.42)),h*(j+.5+r.uniform(-.38,.38)),r.uniform(0,amp),r.uniform(-til,til),r.uniform(-til*.2,til*1.5)))
    C=np.array(C);sh=S.shape;q=np.stack([S.ravel(),Y.ravel()],1);D=((q[:,None,0]-C[None,:,0])/w)**2+((q[:,None,1]-C[None,:,1])/h)**2;k=D.argmin(1);c=C[k];return (c[:,2]+c[:,3]*(q[:,0]-c[:,0])+c[:,4]*(q[:,1]-c[:,1])).reshape(sh)
def rockwall(path,H=10.5,seed=0,step=1.25,piece=10,taper=(0,0),hole=(),back=5.,side=1,lean=.17,amp=1.25,thin=(),fh=None,line=1):
    """wall of rock along a line; the rock is to the left of the way for side=1; returns pieces"""
    P=np.array(path,float);d=np.diff(P,axis=0);L=np.hypot(d[:,0],d[:,1]);c=np.concatenate([[0],np.cumsum(L)]);T=c[-1];S=[]
    for i in range(len(L)): n=max(1,int(round(L[i]/step)));S+=list(c[i]+L[i]*np.arange(n)/n)
    S=np.array(S+[T]);X=np.interp(S,c,P[:,0]);Z=np.interp(S,c,P[:,1]);k=np.clip(np.searchsorted(c,S,side='right')-1,0,len(L)-1);nm=np.stack([d[k,1]/L[k],-d[k,0]/L[k]],1)*side
    # turned corners share their way out
    N_=nm.copy()
    for i in range(1,len(P)-1):
        a=nm[max(np.searchsorted(S,c[i]-1e-6)-1,0)];b=nm[min(np.searchsorted(S,c[i]+1e-6),len(S)-1)];q=a+b;q=q/(q@q)*2.;w=np.abs(S-c[i])<1e-6;N_[w]=q
    V1,V2,V3=VN(seed),VN(seed+1),VN(seed+2);h=[-.35];y=0.
    while y<H-.3: y+=.78+.05*y;h.append(min(y,H))
    h=np.array(h);m=len(h);f=np.ones(len(S))
    if taper[0]: f*=.12+.88*ss(0,taper[0],S)
    if taper[1]: f*=.12+.88*ss(0,taper[1],T-S)
    A=np.zeros((len(S),m+2,3));t=np.stack([-N_[:,1],N_[:,0]],1);t/=np.linalg.norm(t,axis=1)[:,None]
    Yy=h[None]*np.where(np.arange(m)[None]>0,f[:,None],1.)+(np.arange(m)[None]>0)*.30*V2(S[:,None]/1.6,np.arange(m)[None]*1.7)*np.clip(f*1.35,.12,1.)[:,None];tf=np.clip(f*1.35,.12,1.)[:,None];Ds=(np.arange(m)[None]>0)*.34*step*V3(S[:,None]/1.4,np.arange(m)[None]*2.3+4)*tf
    O=lean*np.maximum(Yy,0)+blocks(S[:,None]+Ds,Yy,seed,amp=amp)+.9*(V1(S[:,None]/7.,Yy/6.)+.5)*ss(1.,5.,Yy)+.35*np.floor(np.maximum(Yy+1.4*V3(S[:,None]/6.,S[:,None]*0+.5),0)/3.4);O=np.maximum(O,0.)*tf;lim=.12+.16*np.maximum(Yy,0)+.22*(V1(S[:,None]/1.7,Yy)+1);O=np.where(Yy<2.3,np.minimum(O,lim+np.maximum(Yy-1.6,0)*1.4),O)
    for s0,s1,mx in thin:
        w=(ss(s0-1.2,s0,S)*ss(s1+1.2,s1,S))[:,None];O2=mx*np.tanh((.62*blocks(S[:,None]+Ds,Yy,seed+9,amp=mx*1.3)+.35*(V1(S[:,None]/1.9,Yy/1.6)+.6)*mx)/mx);O2=np.maximum(O2,0)-.35*ss(2.2,4.,Yy);O=O*(1-w)+O2*w
    A[:,:m]=np.stack([X[:,None]+N_[:,:1]*O+t[:,:1]*Ds,Yy,Z[:,None]+N_[:,1:]*O+t[:,1:]*Ds],-1);top=A[:,m-1];bk=.8+.5*V1(S/3.,S*0+9);bk=bk+.35;A[:,m]=np.stack([top[:,0]+N_[:,0]*1.7,top[:,1]+bk*.6,top[:,2]+N_[:,1]*1.7],1);A[:,m+1]=np.stack([top[:,0]+N_[:,0]*back,top[:,1]+.1*f,top[:,2]+N_[:,1]*back],1)
    B=m+2;V=A.reshape(-1,3);F=[]
    # lining behind the broken surface: closes every crack; at the back it goes up to the ground of the mountain
    LN=[]
    if line:
        from scipy.ndimage import maximum_filter
        LO=maximum_filter(O,size=(5,5),mode='nearest')+.25;W=np.zeros(len(S))
        for s0,s1,mx in thin: W=np.maximum(W,ss(s0-1.2,s0,S)*ss(s1+1.2,s1,S))
        cs=sorted(set(list(range(0,len(S),2))+[len(S)-1]+[int(np.abs(S-c_).argmin()) for c_ in c]+[int(np.abs(S-u).argmin())+q for u0,u1,_ in hole for u,q in ((u0,-1),(u1,1))]));rw=sorted(set(list(range(1,m,2))+[m-1]));bt=A[:,m+1].copy()
        gt=fh(bt[:,0],bt[:,2]) if fh is not None else bt[:,1];gy=np.maximum(gt+.05,bt[:,1]);gl=np.minimum(gt-.4,bt[:,1]-.3)
        for i,j in zip(cs[:-1],cs[1:]):
            s_=(S[i]+S[j])/2;q=[]
            if W[i]<.05 and W[j]<.05:
                for a_,b_ in zip([0]+rw[:-1],rw):
                    ya=max(Yy[i,a_],Yy[j,a_]);
                    if any(S[i]<u1 and S[j]>u0 and ya<y1 for u0,u1,y1 in hole): continue
                    q.append([(X[k_]+N_[k_,0]*LO[k_,r_],Yy[k_,r_] if r_ else -.4,Z[k_]+N_[k_,1]*LO[k_,r_]) for k_,r_ in ((i,a_),(j,a_),(j,b_),(i,b_))])
            if max(gy[i]-gl[i],gy[j]-gl[j])>.36: q.append([(bt[i,0],gl[i],bt[i,2]),(bt[j,0],gl[j],bt[j,2]),(bt[j,0],gy[j],bt[j,2]),(bt[i,0],gy[i],bt[i,2])])
            LN+=[(i,x_) for x_ in q]
        # the open ends
        for i in (0,len(S)-1):
            pr=[A[i,r_] for r_ in range(m+1)]
            for a_,b_ in zip(pr[:-1],pr[1:]):
                q=[tuple(a_),tuple(b_),(bt[i,0],b_[1],bt[i,2]),(bt[i,0],a_[1],bt[i,2])];LN.append((min(i,len(S)-2),q));LN.append((min(i,len(S)-2),None))
    for i in range(len(S)-1):
        for j in range(B-1):
            a,b,c_,e=i*B+j,(i+1)*B+j,(i+1)*B+j+1,i*B+j+1;q=(V[a]+V[c_])/2;s_=(S[i]+S[i+1])/2
            if any(u0<s_<u1 and q[1]<y1 for u0,u1,y1 in hole): continue
            w=np.linalg.norm(V[a]-V[c_])<np.linalg.norm(V[b]-V[e]);F+=[(i,a,b,c_),(i,a,c_,e)] if w else [(i,a,b,e),(i,b,c_,e)]
    F=np.array(F);T_=F[:,1:];n=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]]);ref=np.stack([-N_[F[:,0],0],np.full(len(F),.4),-N_[F[:,0],1]],1);w=(n*ref).sum(1)<0;T_[w]=T_[w][:,::-1]
    # snow lies on every facet that looks up, a little on its neighbours
    n=np.cross(V[T_[:,1]]-V[T_[:,0]],V[T_[:,2]]-V[T_[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;fy=ss(.38,.66,n[:,1]);sn=np.zeros(len(V));ct=np.zeros(len(V));[(np.add.at(sn,T_[:,j],fy),np.add.at(ct,T_[:,j],1)) for j in range(3)];sn=sn/np.maximum(ct,1);foot=ss(.6,-.1,V[:,1])*.8
    out=[]
    for i0 in range(0,len(S)-1,piece):
        k=(F[:,0]>=i0)&(F[:,0]<i0+piece)
        if not k.any(): continue
        ln=[];nl=[]
        for i_,q in LN:
            if not i0<=i_<i0+piece: continue
            v_=np.array([N_[i_,0],0,N_[i_,1]])
            if q is None: ln.append(ln[-1]);u0_=np.cross(np.subtract(ln[-1][1],ln[-1][0]),np.subtract(ln[-1][2],ln[-1][0]));nl[-1]=u0_;nl.append(-u0_)
            else: ln.append(q);nl.append(v_)
        g=rocky(V,T_[k],sn*0);tt=T_[k];fc=np.repeat(fy[k],3);g.Sn=np.maximum(np.clip(fc*.34+sn[tt].ravel()*.95-.07,0,1),foot[tt].ravel())
        if ln:
            P_=np.array(ln).reshape(-1,3);Q_=np.arange(len(ln))[:,None]*4;f_=np.concatenate([Q_+[0,1,2],Q_+[0,2,3]]);u_=np.cross(P_[f_[:,1]]-P_[f_[:,0]],P_[f_[:,2]]-P_[f_[:,0]]);mid=P_[f_].mean(1);nr=np.array(nl);nr=np.concatenate([nr,nr]);w_=(u_*nr).sum(1)>0;f_[w_]=f_[w_][:,::-1];g2=rocky(P_,f_,np.zeros(len(P_)),'8a909c');s1,s2=g.Sn,g2.Sn;o_=G();o_.join(g);o_.join(g2);o_.fin();o_.Sn=np.concatenate([s1,s2]);g=o_
        out.append(g)
    return out
def hfield(fh,X,Z,keep,seed=0,tile=8,snow=(.52,.80),alt=None,skirt=6.,low=None):
    """ground of the mountains as height by place; returns tiles"""
    X=np.asarray(X,float);Z=np.asarray(Z,float);x,z=np.meshgrid(X,Z,indexing='ij');r=np.random.default_rng(seed);jx=np.zeros_like(x);jz=np.zeros_like(z);dx=np.minimum(np.diff(X,prepend=X[0]-9)[:,None],np.diff(X,append=X[-1]+9)[:,None]);dz=np.minimum(np.diff(Z,prepend=Z[0]-9)[None],np.diff(Z,append=Z[-1]+9)[None]);x=x+r.uniform(-.24,.24,x.shape)*dx;z=z+r.uniform(-.24,.24,x.shape)*dz;y=fh(x,z);V=np.stack([x,y,z],-1).reshape(-1,3);A,B=x.shape;ok=keep(x,z).reshape(A,B);F=[]
    c=ok[:-1,:-1]&ok[1:,:-1]&ok[1:,1:]&ok[:-1,1:];I,J=np.where(c);a,b,d,e=I*B+J,(I+1)*B+J,(I+1)*B+J+1,I*B+J+1;w=(np.abs(V[a,1]-V[d,1])<np.abs(V[b,1]-V[e,1]))[:,None];F=np.concatenate([np.where(w,np.stack([a,d,b],1),np.stack([a,e,b],1)),np.where(w,np.stack([a,e,d],1),np.stack([b,e,d],1))]);T=np.concatenate([I//tile*1000+J//tile]*2);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);q=n[:,1]<0;F[q]=F[q][:,::-1];vn=vnorm(V,F);N=VN(seed+5);s=ss(snow[0],snow[1],vn[:,1]+.12*N(V[:,0]/9,V[:,2]/9)+.06*N(V[:,0]/3,V[:,2]/3));R=[]
    # the edge cut for the game place goes down behind the rock, so that no sky shows between them
    e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);o3=np.concatenate([F[:,2],F[:,0],F[:,1]]);t3=np.concatenate([T]*3);k=e[:,0]*len(V)+e[:,1];u,i0,ct=np.unique(k,return_index=True,return_counts=True);i0=i0[ct==1];lim=max(abs(X[0]),abs(X[-1]))*.9;dn=lambda p:np.array([p[0],max(p[1]-skirt,low(p) if low else -99.),p[2]]);E={}
    for i in i0:
        a,b,c3=e[i,0],e[i,1],o3[i];m=(V[a]+V[b])/2
        if not skirt or max(abs(m[0]),abs(m[2]))>lim: continue
        P,S_,Q=E.setdefault(t3[i],([],[],[]));d=V[b]-V[a];nn=np.array([d[2],0,-d[0]]);nn=nn if nn@(V[c3]-m)<0 else -nn;A_=[V[a],V[b],dn(V[b]),dn(V[a])];w3=np.cross(A_[1]-A_[0],A_[2]-A_[0])@nn;q0=len(V)+len(P);P+=A_;S_+=[s[a]*.8,s[b]*.8,0,0];Q+=[(q0,q0+1,q0+2),(q0,q0+2,q0+3)] if w3>0 else [(q0,q0+2,q0+1),(q0,q0+3,q0+2)]
    for t in np.unique(T):
        f=F[T==t];c0=V[f].mean((0,1));fr=max(abs(c0[0]),abs(c0[2]))>84
        if t in E: P,S_,Q=E[t];R.append(rocky(np.concatenate([V,P]),np.concatenate([f,Q]),np.concatenate([s,S_]),wide=fr))
        else: R.append(rocky(V,f,s,wide=fr))
    return R,V,F
def cfence(w=3.,h=2.4,seed=0,barb=1):
    """fence of concrete plates with sharp wire"""
    g=G();r=rnd(seed);c=hx('c2c2bc')*(.94+.1*r.random());g.box(-w/2+.09,w/2-.09,.12,h,-.05,.05,'conc',c,skip='b');g.box(-w/2+.09,w/2-.09,-.1,.14,-.09,.09,'conc',c*.92);n=5
    for z,s in ((.05,1),(-.05,-1)):
        for i in range(n):
            x0,x1=-w/2+.22+(w-.44)*i/n+.05,-w/2+.22+(w-.44)*(i+1)/n-.05;xm=(x0+x1)/2;a,b=.36,h-.22;zz=z+s*.05
            for q in ([(x0,a,z),(xm,a+.05,zz),(xm,b-.05,zz),(x0,b,z)],[(xm,a+.05,zz),(x1,a,z),(x1,b,z),(xm,b-.05,zz)]): g.quad(*(q if s>0 else q[::-1]),'conc',c*1.03)
    g.box(-w/2-.10,-w/2+.10,-.2,h+.08,-.12,.12,'conc',c*.95,.015,skip='b')
    if barb:
        for x in (-w/2,): g.tube([(x,h+.05,0),(x,h+.55,-.25)],.02,'metal',STL,4)
        for q in (.15,.30,.45): g.tube([(-w/2,h+.05+q,-.5*q),(0,h+.03+q,-.5*q),(w/2,h+.05+q,-.5*q)],.008,'metal',GAL*.8,3)
        u=atl('wire');g.quad((-w/2,h+.02,-.10),(w/2,h+.02,-.10),(w/2,h+.56,-.10),(-w/2,h+.56,-.10),'atl',W,uv=u,n=(0,.6,.8),k=2.)
    return g
def berm(L=5.,w=1.9,h=1.15,seed=0):
    """long heap left by the plough, along x"""
    g=G();r=rnd(seed);V1,V2=VN(seed),VN(seed+9);n=max(6,int(L/.55));m=9;P=np.zeros((n+1,m+1,3))
    for i in range(n+1):
        u=-1+2*i/n;e=(1-abs(u)**3.)**.6 if abs(u)<1 else 0.
        for j in range(m+1): v=-1+2*j/m;q=(1-abs(v)**1.7);x=u*L/2;z=v*w/2*(.62+.38*e)*(1+.10*float(V1(x/1.1,v+3)));y=h*q**.85*e*(1+.24*float(V1(x/.9+5,v*1.2))+.10*float(V2(x/.35,v*2.5)))-(.03 if j in(0,m) or i in(0,n) else 0);P[i,j]=(x,max(y,-.03),z)
    g.sheet(P,'snow',W,uv=np.stack([P[...,0],P[...,2]*1.3],-1));g.fin()
    if g.N[:,1].mean()<0: g.N=-g.N;g.F=g.F[:,::-1]
    return g
def drift(L=4.,d=1.1,h=.55,seed=0):
    """snow blown against a wall: wall at z=0, along x, comes out to +z"""
    g=G();V1=VN(seed);n=max(5,int(L/.6));P=np.zeros((n+1,5,3))
    for i in range(n+1):
        u=-1+2*i/n;e=(1-abs(u)**2.6)**.7 if abs(u)<1 else 0.
        for j,(a,b) in enumerate(((0,1.),(.22,.80),(.5,.42),(.8,.10),(1.,-.03))): x=u*L/2;P[i,j]=(x,h*b*e*(1+.35*float(V1(x/1.2,a)))-(.02 if e==0 else 0),d*a*(.35+.65*e)*(1+.2*float(V1(x/1.4+4,a*2)))+(-.02 if j==0 else 0))
    g.sheet(P,'snow',W,uv=np.stack([P[...,0],P[...,2]],-1));g.fin()
    if g.N[:,1].mean()<0: g.N=-g.N;g.F=g.F[:,::-1]
    return g
# ---------------------------------------------------------------- small things shared by the maps
R_=math.radians
def srail(L=7.,H=2.6):
    """rail of stairs along z: high end at -z"""
    g=G();n=max(3,round(L/1.2));y=lambda t:H*(1-t)
    for i in range(n+1): t=i/n;z=-L/2+L*t;g.tube([(0,y(t),z),(0,y(t)+1.05,z)],.02,'metal',YEL,5)
    for h in (1.05,.55): g.tube([(0,y(0)+h,-L/2),(0,y(1)+h,L/2)],.021 if h>1 else .015,'metal',YEL,5)
    return g
def P_col(M,x,z,h): M.put(('hcol',h),lambda:hcol(h),mv(x,0,z));M.col.append(dict(x=x,z=z,hx=.19,hz=.16,a=0.,y0=0.,y1=h,m=2,f=3))
def bpost(h):
    g=G();g.box(-.05,.05,0,h,-.05,.05,'metal',hx('7a8886'),skip='tb');return g
def sgate(w=9.,h=2.4,k=None,c='4a5f4a'):
    """sliding gate of a yard"""
    g=G();c=hx(c)
    for y in (.12,h): g.box(-w/2,w/2,y-.05,y+.05,-.05,.05,'metal',c)
    n=int(w/.16)
    for i in range(n+1): x=-w/2+w*i/n;g.box(x-.016,x+.016,.12,h,-.016,.016,'metal',c,skip='tb')
    for x in np.linspace(-w/2,w/2,5): g.box(x-.05,x+.05,.05,h+.05,-.05,.05,'metal',c*.9)
    for x in (-w/2-.3,w/2+.3): g.box(x-.25,x+.25,0,h+.5,-.25,.25,'conc',CON,.03)
    if k: dec(g,k,0,.9,3.4,1.05,.06)
    return g
