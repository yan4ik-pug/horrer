"""things that stand on the ground. origin: middle of the foot"""
from kit1 import *
def crate(s=1.2,h=None,seed=0,t=W,brace=1,l='wood'):
    """box of boards with frame and braces"""
    g=G();r=rnd(seed);h=h or s;t=np.asarray(t);a=s/2;fr=.10*min(1,s);d=.028
    def face(M,w,hh,br):
        L=G();n=max(3,round(hh/.19));b=hh/n
        for i in range(n): L.plank(-w/2+d,w/2-d,i*b+.003,(i+1)*b-.003,-.03,-.004*r.random(),r,t*(.86+.2*r.random()),l,0,skip='klrtb')
        for x0,x1,y0,y1 in ((-w/2,w/2,0,fr),(-w/2,w/2,hh-fr,hh)): L.plank(x0,x1,y0,y1,-.005,d,r,t*(.95+.1*r.random()),l,0,skip='k')
        for x0,x1 in ((-w/2,-w/2+fr),(w/2-fr,w/2)): L.plank(x0,x1,fr,hh-fr,-.005,d-.002,r,t*(.93+.1*r.random()),l,0,skip='ktb')
        if br:
            A=np.array([-w/2+fr,fr]);B=np.array([w/2-fr,hh-fr]);
            if br<0: A[0],B[0]=-A[0],-B[0]
            u=(B-A)/np.linalg.norm(B-A);v=np.array([-u[1],u[0]])*fr*.46;q=[A-v,B-v,B+v,A+v];z=d*.8;row=r.integers(8)*.2;ln=np.linalg.norm(B-A);L.quad(*[(p[0],p[1],z) for p in q],l,t*(.92+.1*r.random()),uv=[(0,row+.03),(ln,row+.03),(ln,row+.15),(0,row+.15)],n=(0,0,1))
            for i,j in ((1,0),(3,2)): L.quad((*q[i],z),(*q[j],z),(*q[j],0),(*q[i],0),l,t*.8,uv=[(0,0),(.4,0),(.4,.03),(0,.03)])
        for x in (-w/2+fr*.5,w/2-fr*.5):
            for y in (fr*.5,hh-fr*.5): L.quad((x-.012,y-.012,d+.001),(x+.012,y-.012,d+.001),(x+.012,y+.012,d+.001),(x-.012,y+.012,d+.001),'metal',IRON*1.6)
        g.join(L,M)
    e=a-d
    for k in range(4): face(mv(math.sin(k*math.pi/2)*e,0,math.cos(k*math.pi/2)*e,ry=k*math.pi/2),s,h,(1 if (k+seed)%2 else -1)*brace if (k+seed)%4!=3 else 0)
    face(np.stack([(1,0,0),(0,0,-1),(0,1,0),(0,h-d,a)],1).astype(float),s,s,0);return g
def crateM(w=1.4,h=.62,d=.75,seed=0,c='5d6446',txt=0):
    """army box: painted boards, metal corners, rope handles"""
    g=G();r=rnd(seed);c=hx(c);g.box(-w/2,w/2,.05,h-.12,-d/2,d/2,'pwood',c,.012,skip='b');g.box(-w/2-.015,w/2+.015,h-.12,h,-d/2-.015,d/2+.015,'pwood',c*1.08,.014)
    for x in (-w*.33,w*.33): g.box(x-.05,x+.05,0,.05,-d/2+.02,d/2-.02,'wood',WDK);g.box(x-.045,x+.045,.05,h+.006,-d/2-.022,d/2+.022,'pwood',c*.90,skip='b')
    for sx in (-1,1):
        for sz in (-1,1):
            for y0,y1 in ((.05,.17),(h-.27,h-.13)): x,z=sx*w/2,sz*d/2;g.box(x-.05 if sx>0 else x-.006,x+.006 if sx>0 else x+.05,y0,y1,z-.05 if sz>0 else z-.006,z+.006 if sz>0 else z+.05,'metal',IRON*1.5)
        a=[(sx*(w/2+.01),h*.5,-.12),(sx*(w/2+.05),h*.42,-.09),(sx*(w/2+.06),h*.38,0),(sx*(w/2+.05),h*.42,.09),(sx*(w/2+.01),h*.5,.12)];g.tube(a,.014,'cloth',hx('c9b48a'),5)
    for x in (-w*.16,w*.16): g.box(x-.035,x+.035,h-.2,h-.05,d/2,d/2+.03,'metal',IRON*1.7)
    return g
def barrel(c='7a4a34',seed=0,r0=.29,h=.89,rust=0,open_=0):
    g=G();c=hx(c);k=c*.86;P=[(r0-.012,0,k),(r0,.012,k)]
    for y in (.30,.59): P+=[(r0,y-.032,c),(r0+.016,y-.012,c*1.08),(r0+.016,y+.012,c*1.08),(r0,y+.032,c)]
    P+=[(r0,h-.03,c),(r0+.008,h-.02,c*1.1),(r0+.008,h,c*1.1),(r0-.014,h,c*1.1),(r0-.016,h-.028,c*.8)]
    P+=[(r0-.03,h-.55,c*.4),(0,h-.55,hx('1d2022'))] if open_ else [(.0,h-.028,c*.92)]
    g.lathe(P,'metal',c,16)
    if not open_:
        for a,q in ((.17,.035),(-.18,.022)): g.lathe([(q,h-.028),(q,h-.006),(0,h-.004)],'metal',c*1.15,8,c=(a,0))
    return g
def wbarrel(seed=0,r0=.30,h=.9):
    g=G();r=rnd(seed);n=16;ys=np.linspace(0,h,7);R=lambda y:r0*(1+.17*(1-((y-h/2)/(h/2))**2))
    for i in range(n):
        a0,a1=2*np.pi*i/n,2*np.pi*(i+1)/n;t=WD*(.72+.22*r.random());row=r.integers(8)*.2;off=r.random()*1.6;P=np.array([[(R(y)*math.sin(a),y,R(y)*math.cos(a)) for a in (a0,a1)] for y in ys]);uv=np.array([[(y+off,row+.03+.14*k) for k in (0,1)] for y in ys]);m=(a0+a1)/2;N=np.array([[(math.sin(a)*.6+math.sin(m)*.4,0,math.cos(a)*.6+math.cos(m)*.4) for a in (a0,a1)] for y in ys]).reshape(-1,3);o=np.arange(6)*2;F=np.concatenate([np.stack([o,o+1,o+3],1),np.stack([o,o+3,o+2],1)]);g.add(P.reshape(-1,3),N,uv.reshape(-1,2),F,'wood',t)
    for y in (.07,.24,h-.24,h-.07): g.lathe([(R(y-.02)+.001,y-.024),(R(y-.02)+.008,y-.022),(R(y+.02)+.008,y+.022),(R(y+.02)+.001,y+.024)],'metal',IRON*1.35,16)
    g.lathe([(R(h),h),(R(h)-.03,h),(R(h)-.03,h-.04)],'wood',WD*.8,16);g.quad((-r0*.7,h-.04,r0*.7),(r0*.7,h-.04,r0*.7),(r0*.7,h-.04,-r0*.7),(-r0*.7,h-.04,-r0*.7),'wood',WD*.72);a=np.linspace(0,2*np.pi,17);V=[(0,h-.041,0)]+[((r0-.02)*math.sin(q),h-.041,(r0-.02)*math.cos(q)) for q in a];g.add(V,np.tile((0,1.,0),(18,1)),np.array(V)[:,[0,2]],[(0,i+1,i+2) for i in range(16)],'wood',WD*.72);return g
def blob(R,seed,n=2,amp=.18,sq=(1,.8,1),flat=.0):
    """lumpy stone"""
    import trimesh
    m=trimesh.creation.icosphere(subdivisions=n,radius=1.);V=m.vertices.copy();r=rnd(seed)
    for f in (1.3,2.7,5.1): K=r.normal(size=(3,3))*f;ph=r.random(3)*6.28;V=V*(1+amp/f*1.4*np.sin(V@K.T+ph).sum(1))[:,None]
    for _ in range(5): q=r.normal(size=3);q/=np.linalg.norm(q);d=.62+.25*r.random();k=V@q;V=V-np.outer(np.maximum(k-d,0),q)
    V=V*np.array(sq)*R;V[:,1]=np.maximum(V[:,1],-R*.35);return V,m.faces
def flat(V,F):
    """corners split by faces for hard edges"""
    P=V[F].reshape(-1,3);n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;return P,np.repeat(n,3,0),np.arange(len(P)).reshape(-1,3)
def tri_uv(P,N):
    a=np.abs(N);u=np.where((a[:,1]>=a[:,0])&(a[:,1]>=a[:,2]),0,np.where(a[:,0]>=a[:,2],1,2));return np.where((u==0)[:,None],P[:,[0,2]],np.where((u==1)[:,None],P[:,[2,1]],P[:,[0,1]]))
def rock(R=.4,seed=0,l='conc',t=None,sq=(1,.72,.9),n=1):
    g=G();V,F=blob(R,seed,n,.2,sq);P,N,F=flat(V,F);o=V.min(1).min();g.add(P+[0,R*.22,0],N,tri_uv(P,N),F,l,hx('e2c79e') if t is None else t);return g
def rubble(w=1.8,seed=0,n=16,l='plaster',t='d9c39c',bricks=6):
    """heap of broken wall"""
    g=G();r=rnd(seed);m=9;x=np.linspace(-1,1,m);X,Z=np.meshgrid(x,x);R_=np.hypot(X,Z);H=np.clip(1-R_,0,1)**1.1*.42*w*.5*(1+.3*np.sin(X*7+r.random()*6)*np.cos(Z*6+r.random()*6));g.sheet(np.stack([X*w*.62,H+.004,-Z*w*.45],-1),'dirt',hx('e2cfae'))
    for i in range(n):
        a=r.random()*6.28;d=r.random()**.7*w*.5;s=.06+.17*r.random()**2*(1-d/w);V,F=blob(s,seed*31+i,1,.22,(1,.7,.9));P,N,F=flat(V,F);y=max(0,.42*w*.5*(1-d/(w*.55)))*.9;q=G();q.add(P,N,tri_uv(P,N),F,l if i%3 else 'ashlar',hx(t)*(.8+.3*r.random()));g.join(q,mv(math.cos(a)*d*1.1,y+s*.2,math.sin(a)*d*.8,ry=r.random()*6))
    for i in range(bricks): a=r.random()*6.28;d=(.2+.8*r.random())*w*.5;q=G();q.box(-.12,.12,0,.065,-.06,.06,'brick',W*(.8+.3*r.random()),.006,uo=r.random(2)*2);y=max(0,.42*w*.5*(1-d/(w*.55)));g.join(q,mv(math.cos(a)*d,y,math.sin(a)*d*.8,ry=r.random()*6,rx=(r.random()-.5)*.8,rz=(r.random()-.5)*.8))
    return g
def amph(k=0,seed=0,s=1.,t=None,lo=None):
    """clay pots"""
    g=G();r=rnd(seed+k*7);t=ramp_([(0,'8f5336'),(.5,'b57a52'),(1,'cfa27a')],r.random()) if t is None else hx(t);lo=s<.6 if lo is None else lo
    P=[[(0,0),(.11,0),(.13,.03),(.24,.22),(.27,.40),(.24,.56),(.12,.68),(.085,.74),(.09,.80),(.13,.84),(.13,.86),(.10,.86),(.07,.80),(.06,.7)],
       [(0,0),(.16,0),(.19,.03),(.30,.20),(.32,.34),(.27,.48),(.20,.55),(.23,.59),(.23,.62),(.18,.62),(.16,.55),(0,.45,hx('2a2018'))],
       [(0,0),(.07,0),(.06,.05),(.05,.09),(.15,.30),(.19,.52),(.17,.68),(.07,.80),(.055,.98),(.08,1.02),(.08,1.04),(.05,1.04),(.04,.95)]][k%3];g.lathe([(p[0],p[1],p[2]) if len(p)>2 else p for i,p in enumerate(P) if not lo or i%2==0 or i>len(P)-3],'plain',t,7 if lo else 12)
    for y in () if lo else ((.44,.47) if k%3==0 else (.38,) if k%3==1 else (.56,.60)):
        q=[p for p in P];R_=np.interp(y,[p[1] for p in P[:-3]],[p[0] for p in P[:-3]]);g.lathe([(R_+.003,y-.012),(R_+.006,y),(R_+.003,y+.012)],'plain',t*.6,12)
    if k%3!=1 and not lo:
        for sg in (-1,1): h=(.56,.76) if k%3==0 else (.68,.96);r0=.22 if k%3==0 else .16;g.tube([(sg*r0,h[0],0),(sg*(r0+.06),(h[0]+h[1])/2+.03,0),(sg*(.10 if k%3==0 else .07),h[1],0)],.018,'plain',t*.95,5)
    o=G();o.join(g,mv(0,0,0,s=s));return o
def sack(seed=0,fill=None,s=1.):
    """open sack with goods or tied one"""
    g=G();r=rnd(seed);t=hx('c6ad82')*(.9+.2*r.random());n=14;a=np.linspace(0,2*np.pi,n+1);w=1+.05*np.sin(a*3+r.random()*6)+.03*np.sin(a*7+r.random()*6);w[-1]=w[0]
    Y=[0,.03,.16,.32,.46,.54,.60,.58] if fill else [0,.03,.18,.36,.50,.58,.62,.68,.76];R=[.20,.25,.29,.28,.26,.25,.285,.245] if fill else [.20,.25,.29,.28,.20,.09,.05,.10,.13];P=np.array([[(R_*k*math.sin(q),y+(.012*math.sin(q*5) if 0<j<len(Y) else 0),R_*k*math.cos(q)) for q,k in zip(a,w)] for j,(y,R_) in enumerate(zip(Y,R))]);g.sheet(P,'cloth',t)
    if fill:
        f=hx(fill);m=6;Q=[(.245*(1-(j/m)),.565+.13*math.sin(j/m*1.57)) for j in range(m+1)];g.lathe([(q[0],q[1],f*(.8+.3*i/m)) for i,q in enumerate(Q)],'sand' if 0 else 'plain',f,12)
    else: g.lathe([(.055,.60),(.062,.62),(.055,.64)],'cloth',hx('6a5030'),8)
    o=G();o.join(g,mv(0,0,0,s=s));return o
def pallet(seed=0,w=1.2,d=1.,l='wood'):
    g=G();r=rnd(seed)
    for z in (-d/2+.05,0,d/2-.05): g.plank(-w/2,w/2,.0,.09,z-.045,z+.045,r,WD*.8,l,0,skip='b')
    n=7
    for i in range(n): x=-w/2+.06+(w-.12)*i/(n-1);g.plank(x-.05,x+.05,.09,.115,-d/2,d/2,r,WD*(.8+.22*r.random()),l,0,skip='b')
    return g
def fruit(kind,R,t,seed=0):
    """one fruit, its middle at the origin: 0 orange, 1 apple, 2 lemon, 3 pear"""
    g=G();r=rnd(seed);n=8 if kind==2 else 9;P={0:[(-.62,.74,.42),(-.10,1.,.74),(.45,.88,1.),(.82,.52,1.06),(.95,0,1.)],1:[(-.66,.62,.42),(-.12,.98,.74),(.40,.93,1.),(.76,.58,1.08),(.86,.26,.98),(.74,0,.60)],2:[(-1.16,.13,.92),(-.92,.36,.98),(-.50,.80,1.),(0,.94,1.),(.50,.80,1.),(.92,.36,.98),(1.16,.13,.92),(1.20,0,.85)],3:[(-.70,.66,.42),(-.20,1.,.74),(.30,.86,1.),(.72,.50,1.05),(1.10,.32,1.06),(1.28,0,.9)]}[kind]
    k=len(P)-1;V=[];N=[];C=[]
    for i,(y,q,c) in enumerate(P):
        d=(P[min(i+1,k)][0]-P[max(i-1,0)][0],P[min(i+1,k)][1]-P[max(i-1,0)][1]);l=math.hypot(*d) or 1.
        if i==k: V.append((0,y,0));N.append((0,1,0));C.append(t*c);break
        for j in range(n): a=j*2*math.pi/n+.35*i;V.append((q*math.sin(a),y,q*math.cos(a)));N.append((d[0]/l*math.sin(a),-d[1]/l,d[0]/l*math.cos(a)));C.append(t*c)
    F=[]
    for i in range(k-1):
        for j in range(n): p,q=i*n+j,i*n+(j+1)%n;F+=[(p,q,q+n),(p,q+n,p+n)]
    F+=[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)];V=np.array(V)*R;N=np.array(N);g.add(V,N/np.linalg.norm(N,axis=1)[:,None],V[:,:2],F,'plain',np.array(C),k=.10)
    if kind in(1,3):
        y=(.70 if kind==1 else 1.24)*R;x=.22*R
        for a in (0,1.57): c,s_=math.cos(a)*.075*R,math.sin(a)*.075*R;Q=np.array([(-c,y,-s_),(c,y,s_),(x+c,y+.48*R,s_),(x-c,y+.48*R,-s_)]);g.add(np.concatenate([Q,Q]),np.tile((0,1.,0),(8,1)),np.concatenate([Q,Q])[:,:2],[(0,1,2),(0,2,3),(6,5,4),(7,6,4)],'plain',hx('4a3420'),k=.02)
    elif kind==0: g.add(np.array([(-.10,.945,-.07),(.0,.975,.12),(.11,.945,-.06)])*R,np.tile((0,1.,0),(3,1)),[(0,0),(.01,0),(0,.01)],[(0,1,2)],'plain',hx('4f5a28'),k=.02)
    return g
def fruits(seed=0,c=('c8542a','e08a2e'),w=.62,d=.42):
    """heap of fruits in a box: two layers, the kind goes by the colour"""
    g=G();r=rnd(seed+40);A,B=hx(c[0]),hx(c[1]);kd=2 if A[0]>A[2]*3 and A[1]>.55*A[0] and A[0]>A[1] else 0 if A[0]>A[1]*1.8 and A[1]>A[2]*1.4 else 3 if A[1]>=A[0] else 1
    R0=(.062,.060,.058,.056)[kd];nx,nz=max(2,round((w-.05)/(2.02*R0))),max(2,round((d-.03)/(1.98*R0)));sx,sz=(w-.05)/nx,(d-.035)/nz;pt=[]
    for j in range(nz):
        for i in range(nx-(j%2)): pt.append(((i+.5+.5*(j%2))*sx-(w-.05)/2,.105+R0*.86,(j+.5)*sz-(d-.035)/2))
    for j in range(nz-1):
        for i in range(nx-1):
            x=(i+1.-.25*(1 if j%2 else 0))*sx-(w-.05)/2+.25*sx*(j%2);z=(j+1.)*sz-(d-.035)/2
            if abs(2*x/w)**2+abs(2*z/d)**2*.5<.62+.25*r.random(): pt.append((x,.105+R0*2.25,z))
    for x,y,z in pt:
        q=r.random();t=(A*(1-q)+B*q)*(.92+.2*r.random());R=R0*(.93+.12*r.random());o=fruit(kd,R,t);M_=mv(0,0,0,ry=r.random()*6.28,rx=(r.random()-.5)*.7,rz=(r.random()-.5)*.7 if kd!=2 else 1.35+.3*r.random());e=mv(x+(r.random()-.5)*.010,y+(r.random()-.5)*.008,z+(r.random()-.5)*.010)
        u=G();u.join(o,M_);u.fin();f=u.N[u.F].mean(1)[:,1]>-.45;F=u.F[f];vs,ix=np.unique(F.ravel(),return_inverse=True);v=G();v.add(u.V[vs],u.N[vs],u.U[vs],ix.reshape(-1,3),'plain',u.T[vs]*(np.clip(.80+.55*u.N[vs,1],.42,1.)[:,None] if kd==2 else 1.),k=.10);g.join(v,e)
    return g
def fruitbox(seed=0,c=('c8542a','e08a2e'),w=.62,d=.42,h=.24,n=None):
    g=G();r=rnd(seed)
    for z in (-d/2,d/2):
        for y in (.0,.125): g.plank(-w/2,w/2,y,y+.10,z-.009,z+.009,r,WD*(.95+.2*r.random()),'wood',0)
    for x in (-w/2,w/2):
        for y in (.0,.125): g.plank(x-.009,x+.009,y,y+.10,-d/2,d/2,r,WD*(.95+.2*r.random()),'wood',0)
    g.quad((-w/2,.10,d/2),(w/2,.10,d/2),(w/2,.10,-d/2),(-w/2,.10,-d/2),'plain',hx(c[0])*.45)
    if n!=0: g.join(fruits(seed,c,w,d))
    return g
def stall(w=2.8,d=1.7,c1='b5452f',c2='efe3c6',goods=0,seed=0):
    """market stall: frame, striped roof, counter with goods. The seller side is -z"""
    g=G();r=rnd(seed)
    for sx in (-1,1):
        for z,h in ((-d/2,2.55),(d/2,2.15)): g.plank(sx*w/2-.04,sx*w/2+.04,0,h,z-.04,z+.04,r,WD*.8,'wood',0,skip='b')
        for h0,h1 in ((2.5,2.1),): g.plank(sx*w/2-.03,sx*w/2+.03,1.0,1.06,-d/2,d/2,r,WD*.8,'wood')
    A=awning(w+.4,d+.5,.52,c1,c2,seed,post=(w/2+.03,-.95,.12));q=G();q.join(A,mv(0,2.665,-d/2-.12));g.join(q)
    g.plank(-w/2,w/2,2.50,2.57,-d/2-.03,-d/2+.03,r,WD*.8,'wood');g.plank(-w/2,w/2,2.08,2.14,d/2-.03,d/2+.03,r,WD*.8,'wood')
    # counter: boards, cloth in front
    for i in range(5): z=-.05+i*.165;g.plank(-w/2-.05,w/2+.05,.86,.895,z,z+.16,r,WD*(.85+.2*r.random()),'wood',0)
    n=17;x=np.linspace(-w/2-.02,w/2+.02,n);P=np.array([[(a,y,d/2-.02+.03*math.sin(a*11+y*1.5)*(1-y/.86)) for a in x] for y in (.86,.55,.25,.06)]);T=hx(c1)*.9 if goods%2 else hx('7a8a6a');g.sheet(P,'cloth',T,two=True,flip=True)
    for sx in (-1,1): g.sheet(np.array([[(sx*(w/2+.02),y,z) for z in (np.linspace(d/2-.02,-.05,4))] for y in (.86,.06)]),'cloth',T*.9,two=True)
    if goods==0:
        for i,c in enumerate((('c8542a','e08a2e'),('8a2a20','c03a2a'),('6a8a34','9ab84a'),('d8a838','ecd06a'))): g.join(fruitbox(seed+i,c),mv(-w/2+.42+i*.66,.93,.42,rx=.16));
        for i in range(3): g.join(fruitbox(seed+9+i,(('c8542a','e08a2e'),('6a8a34','9ab84a'),('8a2a20','c03a2a'))[i]),mv(-w/2+.75+i*.7,.90,.02))
    elif goods==1:
        for i in range(7): g.join(amph(i%3,seed+i,.42+.2*r.random()),mv(-w/2+.25+i*(w-.5)/6,.895,.15+.45*r.random(),ry=r.random()*6))
    elif goods==2:
        for i in range(6): c=('8e2a22','2c4a6a','b88a3a','5a6a4a','7a3a5a','c8b48a')[i];q=G();q.lathe([(0,0),(.09,0),(.095,.02),(.095,.98),(.09,1.),(0,1.)],'cloth',hx(c),10);g.join(q,mv(-w/2+.35+i*.40,.99+(.0 if i%2 else .02),-.05,rx=math.pi/2))
        g.join(carp('carp2',1.1,1.5),mv(-.3,.98,-d/2-.02))
    else:
        for i,c in enumerate(('c8641e','8a2418','d8a92a','6a7a34','5a3a24','e8d8b8')): g.join(sack(seed+i,c,.55),mv(-w/2+.28+i*(w-.56)/5,.895,.25+.2*(i%2)))
    for i in range(3): L=G();c=('c8542a','6a8a34','e8d8b8')[i];g.join(sack(seed+20+i,c,.85),mv(-w/2+.3+i*.62,0,d/2+.32,ry=i))
    return g
def carpfl(k='carp1',w=1.5,h=3.):
    g=G();u=atl(k);g.quad((-w/2,.012,h/2),(w/2,.012,h/2),(w/2,.012,-h/2),(-w/2,.012,-h/2),'atl',W,uv=u,n=(0,1,0));return g
def bench(w=1.6,seed=0):
    g=G();r=rnd(seed)
    for z in (-.13,0,.13): g.plank(-w/2,w/2,.42,.46,z-.06,z+.06,r,WD*.85,'wood',.004)
    for x in (-w/2+.15,w/2-.15): g.plank(x-.035,x+.035,0,.42,-.17,-.10,r,WD*.75,'wood');g.plank(x-.035,x+.035,0,.42,.10,.17,r,WD*.75,'wood');g.plank(x-.025,x+.025,.30,.37,-.17,.17,r,WD*.75,'wood')
    return g
def table(w=1.3,d=.8,h=.76,seed=0):
    g=G();r=rnd(seed);n=5
    for i in range(n): z=-d/2+d*i/n;g.plank(-w/2,w/2,h-.04,h,z+.003,z+d/n-.003,r,WD*(.78+.15*r.random()),'wood',0)
    for x in (-w/2+.09,w/2-.09):
        for z in (-d/2+.08,d/2-.08): g.plank(x-.035,x+.035,0,h-.04,z-.035,z+.035,r,WD*.7,'wood')
    for z in (-d/2+.08,d/2-.08): g.plank(-w/2+.09,w/2-.09,h-.13,h-.04,z-.015,z+.015,r,WD*.7,'wood')
    return g
def shelf(w=1.6,h=2.,d=.42,seed=0,goods=1):
    g=G();r=rnd(seed)
    for x in (-w/2,w/2): g.plank(x-.025,x+.025,0,h,-d/2,d/2,r,WD*.72,'wood')
    for y in np.linspace(.12,h-.05,5):
        g.plank(-w/2,w/2,y-.02,y+.02,-d/2,d/2,r,WD*.78,'wood')
        if goods and y<h-.2:
            x=-w/2+.16
            while x<w/2-.12:
                if r.random()<.75: k=r.integers(5);L=amph(k%3,r.integers(99),.30+.08*r.random()) if k<3 else crb(.22,.2,.24,r);g.join(L,mv(x,y+.02,0,ry=(r.random()-.5)*.6))
                x+=.26+.1*r.random()
    return g
def crb(w,h,d,r,t=None):
    """cardboard box"""
    g=G();t=hx('b08d62')*(.85+.25*r.random()) if t is None else hx(t);g.box(-w/2,w/2,0,h,-d/2,d/2,'plain',t,skip='b');g.quad((-w*.08,h+.001,d/2),(w*.08,h+.001,d/2),(w*.08,h+.001,-d/2),(-w*.08,h+.001,-d/2),'plain',t*1.18);g.quad((-w*.08,h*.72,d/2+.001),(w*.08,h*.72,d/2+.001),(w*.08,h,d/2+.001),(-w*.08,h,d/2+.001),'plain',t*1.18);return g
def tire(seed=0,R=.33,w=.2):
    g=G();k=hx('34353a');g.lathe([(R*.58,0),(R*.86,0),(R,.03),(R*1.02,.06),(R*1.02,w-.06),(R,w-.03),(R*.86,w),(R*.58,w),(R*.55,w*.6),(R*.55,w*.4),(R*.58,0)],'plain',k,14)
    for i in range(14): a=i*2*np.pi/14;q=G();q.box(-.012,.012,.05,w-.05,R*1.015,R*1.035,'plain',k*.7,skip='k');g.join(q,mv(0,0,0,ry=a))
    return g
def tires(n=3,seed=0):
    g=G();r=rnd(seed)
    for i in range(n): g.join(tire(),mv((r.random()-.5)*.08,i*.2,(r.random()-.5)*.08,ry=r.random()*6))
    return g
def ladder(h=3.2,seed=0):
    g=G();r=rnd(seed)
    for x in (-.22,.22): g.plank(x-.025,x+.025,0,h,-.03,.03,r,WD*.9,'wood')
    for i in range(int(h/.3)): y=.25+i*.3;g.tube([(-.24,y,0),(.24,y,0)],.018,'wood',WD*.8,5)
    o=G();o.join(g,mv(0,0,.55,rx=-.17));return o
def planks(seed=0,n=9,l=2.6):
    g=G();r=rnd(seed);y=0
    for i in range(n): x=(i%3-1)*.24+(r.random()-.5)*.05;y=(i//3)*.055;q=G();q.plank(-l/2,l/2,0,.05,-.11,.11,r,WD*(.8+.3*r.random()),'wood',.004);g.join(q,mv((r.random()-.5)*.3,y,x,ry=(r.random()-.5)*.08))
    return g
def bricks(seed=0,nx=6,ny=6,nz=3):
    g=G();r=rnd(seed)
    for j in range(ny):
        for i in range(nx):
            for k in range(nz):
                if j==ny-1 and r.random()<.45: continue
                if 0<i<nx-1 and 0<k<nz-1 and j<ny-2: continue
                q=G();q.box(-.12,.12,0,.066,-.058,.058,'brick',W*(.8+.3*r.random()),0,uo=(.24*r.integers(8)+.01,.077*r.integers(20)),skip='b');g.join(q,mv((k-(nz-1)/2)*.255+(r.random()-.5)*.012,j*.07,(i-(nx-1)/2)*.125+(r.random()-.5)*.012,ry=(r.random()-.5)*.06))
    return g
