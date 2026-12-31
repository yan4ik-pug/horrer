"""Тварини «Нульової милі»: тіло зліплене з м'яко злитих об'ємів, кістки, забарвлення. Усе власне.
python3 animals.py ../../an [назви]"""
import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H_+'/../assets')
import pack,numpy as np
from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
V=lambda *a:np.array(a,float)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
G=lambda x,s:np.exp(-(x/s)**2)
rng=np.random.default_rng(5);_N=gf(rng.normal(size=(64,64,64)),1.2,mode='wrap');_N/=_N.std()
def noise(p,f):return mc(_N,(p*f*64).T%64,order=1,mode='grid-wrap')
def nets(A):
    """поверхня рівня 0 сіткою чотирикутників (surface nets)"""
    n=np.array(A.shape);S=np.zeros(n-1);C=np.zeros((*(n-1),3));I=A<0;cs=[(i,j,k) for i in(0,1) for j in(0,1) for k in(0,1)];sl=lambda c:tuple(slice(o,n[a]-1+o) for a,o in enumerate(c))
    for c in cs:
        for a in range(3):
            if c[a]:continue
            e=list(c);e[a]=1;u,v=A[sl(c)],A[sl(e)];x=(u<0)!=(v<0);t=np.where(x,u/np.where(x,u-v,1),0);S+=x
            for q in range(3):C[...,q]+=x*(c[q]+(t if q==a else 0))
    K=S>0;id_=np.full(n-1,-1);id_[K]=np.arange(K.sum());P=np.argwhere(K)+C[K]/S[K][:,None];T=[]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3;sa=[slice(None)]*3;sb=list(sa);sa[a]=slice(0,-1);sb[a]=slice(1,None);x=I[tuple(sa)]!=I[tuple(sb)];E=np.argwhere(x);E=E[(E[:,b]>0)&(E[:,c]>0)&(E[:,b]<n[b]-1)&(E[:,c]<n[c]-1)];d=I[tuple(E.T)]
        g=lambda db,dc:id_[tuple((E-np.eye(3,dtype=int)[b]*db-np.eye(3,dtype=int)[c]*dc).T)];Q=np.stack([g(0,0),g(1,0),g(1,1),g(0,1)],1);Q[~d]=Q[~d][:,::-1];T+=[Q[:,[0,1,2]],Q[:,[0,2,3]]]
    return P,np.vstack(T)
class Beast:
    """prims: (кістка, a, b, ra, rb, стиск (x,y,z), k злиття, матеріал)"""
    def __init__(s,vox):s.P=[];s.B=[];s.vox=vox
    def bone(s,n,par,p):s.B.append((n,par,p));return n
    def c(s,bn,a,b,ra,rb=None,sq=(1,1,1),k=.02,m=0,both=False):
        s.P.append((bn,V(*a),V(*b),ra,ra if rb is None else rb,V(*sq),k,m))
        if both:s.P.append((bn.replace('L','R'),V(-a[0],*a[1:]),V(-b[0],*b[1:]),ra,ra if rb is None else rb,V(*sq),k,m))
    def d(s,q,X):
        bn,a,b,ra,rb,sq,k,m=q;c=(a+b)/2;p=(X-c)/sq;a=(a-c)/sq;b=(b-c)/sq;ab=b-a;t=np.clip(((p-a)@ab)/max(ab@ab,1e-9),0,1);return(np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t))*sq.min()
    def field(s,X):
        r=np.full(X.shape[:-1],1.)
        for q in s.P:
            d=s.d(q,X);k=q[6];h=np.clip(.5+.5*(r-d)/k,0,1);r=r*(1-h)+d*h-k*h*(1-h)
        return r
    def mesh(s,tris,disp=None):
        lo=np.min([np.minimum(q[1],q[2])-max(q[3],q[4])*q[5].max() for q in s.P],0)-s.vox*3;hi=np.max([np.maximum(q[1],q[2])+max(q[3],q[4])*q[5].max() for q in s.P],0)+s.vox*3
        n=np.ceil((hi-lo)/s.vox).astype(int);A=np.zeros(n)
        for i in range(0,n[0],24):
            I=np.stack(np.meshgrid(np.arange(i,min(i+24,n[0])),np.arange(n[1]),np.arange(n[2]),indexing='ij'),-1);X=lo+I*s.vox;f=s.field(X)
            A[i:i+24]=f if disp is None else f-disp(X)
        p,t=nets(A);p=lo+p*s.vox;m=dict(p=p,i=t);v=np.einsum('ij,ij->i',p[t[:,0]],np.cross(p[t[:,1]],p[t[:,2]])).sum()
        if v<0:m['i']=t[:,::-1]
        pack.normals(m);e=s.vox*.7;N=np.stack([s.field(p+V(*d)*e)-s.field(p-V(*d)*e) for d in((1,0,0),(0,1,0),(0,0,1))],-1)
        if disp is None:m['n']=N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
        return m if tris is None else pack.simp(m,tris,.05)
    def surf(s,c,d):
        """точка поверхні від c у напрямку d"""
        d=d/np.linalg.norm(d);t=np.linspace(-.05,.12,900);f=s.field(c+t[:,None]*d);k=np.where((f[:-1]<0)&(f[1:]>=0))[0];return c+d*t[k[0]] if len(k) else c
    def weights(s,p,soft):
        bi={b[0]:i for i,b in enumerate(s.B)};W=np.zeros((len(p),len(s.B)));D=np.full((len(p),len(s.B)),9.)
        for q in s.P:i=bi[q[0]];D[:,i]=np.minimum(D[:,i],s.d(q,p))
        W=np.exp(-(D-D.min(1,keepdims=True))/soft);o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w[w<.03]=0;return o,w/w.sum(1,keepdims=True)
def cone(a,b,r0,r1,n=6,cap=True):
    a,b=V(*a),V(*b);t=b-a;t/=np.linalg.norm(t);u=np.cross(t,V(0,1,0) if abs(t[1])<.9 else V(1,0,0));u/=np.linalg.norm(u);w=np.cross(t,u);th=np.linspace(0,2*np.pi,n,endpoint=False);R=np.cos(th)[:,None]*u+np.sin(th)[:,None]*w
    p=np.vstack([a+R*r0,b+R*r1]);i=[]
    for k in range(n):q=(k+1)%n;i+=[(k,q,n+q),(k,n+q,n+k)]
    return dict(p=p,n=np.vstack([R,R]),i=np.array(i))
def ball(c,r,n=12,sq=(1,1,1)):
    p=[];i=[];m=n//2
    for a in range(m+1):
        for b in range(n):t=np.pi*a/m;f=2*np.pi*b/n;p.append((np.sin(t)*np.cos(f),np.cos(t),np.sin(t)*np.sin(f)))
    for a in range(m):
        for b in range(n):q=(b+1)%n;i+=[(a*n+b,a*n+q,(a+1)*n+q),(a*n+b,(a+1)*n+q,(a+1)*n+b)]
    p=np.array(p);return dict(p=V(*c)+p*r*V(*sq),n=p.copy(),i=np.array(i)[:,::-1])
def plate(pts,th=.0):
    """пір'їна або гребінь: плоска стрічка з двох країв"""
    A,B=np.array(pts[0],float),np.array(pts[1],float);n=len(A);p=np.vstack([A,B]);i=[]
    for k in range(n-1):i+=[(k,k+1,n+k+1),(k,n+k+1,n+k)]
    m=dict(p=p,i=np.array(i));pack.normals(m);return m
def fix(m,col,bone,fur=0,gloss=0):
    n=len(m['p']);col=np.broadcast_to(np.array(col,float)/255,(n,3)).copy();m=dict(p=m['p'],n=m['n'],i=m['i'],c=col);o=np.zeros((n,4),int);o[:,0]=bone;w=np.zeros((n,4));w[:,0]=1;m['j']=o;m['w']=w;m['uv']=np.tile([fur,gloss],(n,1)).astype(float);return m
def body(b,m,col,soft,fur,gloss):
    o,w=b.weights(m['p'],soft);r=dict(p=m['p'],n=m['n'],i=m['i'],j=o,w=w,c=np.clip(col,0,255)/255,uv=np.c_[np.broadcast_to(fur,len(m['p'])),np.broadcast_to(gloss,len(m['p']))]);return r
def out(name,b,near,far,meta,coats=None):
    d=sys.argv[1];os.makedirs(d,exist_ok=True);bi={x[0]:i for i,x in enumerate(b.B)};meshes=dict(m=near,lo=far)
    r=pack.write(f'{d}/{name}.bin',dict(b=[(n,bi[p] if p else -1,[round(float(x),4) for x in q]) for n,p,q in b.B],**meta),meshes);print(name,r,flush=True)
mix=lambda a,b,t:a+(np.array(b,float)-a)*np.asarray(t)[...,None]
def quad(b,hip,che,neck,head,tail,F,Bk):
    """кістки чотириногого: F і Bk: (стегно/плече, коліно, стопа)"""
    b.bone('hips',None,hip);b.bone('chest','hips',che);b.bone('neck','chest',neck);b.bone('head','neck',head);b.bone('jaw','head',(0,head[1]-.012,head[2]+.02))
    pr='hips'
    for i,t in enumerate(tail):b.bone(f't{i}',pr,t);pr=f't{i}'
    for S,sg in(('L',1),('R',-1)):
        for nm,par,L in(('f','chest',F),('b','hips',Bk)):
            pr=par
            for k,q in enumerate(L):b.bone(f'{nm}{k}{S}',pr,(sg*q[0],q[1],q[2]));pr=f'{nm}{k}{S}'
def eyes(b,c,r,iris,look=(.35,.1,1),nb=3,slit=0,sink=.80):
    L=[];d=V(*look);d/=np.linalg.norm(d);c=b.surf(V(*c),d)-d*r*sink
    for s in(1,-1):
        q=V(s*c[0],c[1],c[2]);d=V(s*look[0],look[1],look[2]);d/=np.linalg.norm(d);m=ball(q,r,14);t=(m['n']@d);m['i']=m['i'];u=m['n']-t[:,None]*d;x=np.abs(u[:,0]);pu=(t>.86) if not slit else (t>.55)&(x<.16);co=np.where(pu[:,None],V(8,7,6),np.where((t>.35)[:,None],V(*iris),V(30,22,16)));e=fix(m,(0,0,0),nb,0,1);e['c']=co/255;L.append(e)
    return L
def dog(name,big=1):
    b=Beast(.0062);S=1
    if big:F=[(.085,.47,.19),(.088,.33,.155),(.080,.10,.19)];K=[(.078,.47,-.25),(.088,.31,-.195),(.082,.15,-.335)]
    else:F=[(.085,.36,.17),(.085,.24,.14),(.080,.075,.17)];K=[(.078,.36,-.20),(.086,.24,-.15),(.082,.12,-.27)]
    dy=0 if big else -.11;ln=0 if big else .055
    quad(b,(0,.50+dy,-.22+ln),(0,.50+dy,.10),(0,.56+dy,.29),(0,.735+dy,.455),[(0,.53+dy,-.345+ln),(0,.43+dy,-.46+ln),(0,.33+dy,-.51+ln)],F,K);y=dy
    b.c('chest',(0,.465+y,.21),(0,.475+y,.06),.128,.132,(.80,1.08,1),.03);b.c('hips',(0,.49+y,.02),(0,.525+y,-.24+ln),.112,.100,(.84,.95,1),.05);b.c('chest',(0,.565+y,.18),(0,.56+y,.05),.060,.062,k=.05)
    b.c('neck',(0,.52+y,.25),(0,.68+y,.40),.098,.072,(.86,1,1),.05);b.c('neck',(0,.45+y,.28),(0,.60+y,.38),.055,.05,k=.05)
    b.c('head',(0,.752+y,.445),(0,.738+y,.505),.064,.052,(.98,.94,1),.03);b.c('head',(.030,.722+y,.49),(.022,.712+y,.54),.030,.026,k=.02,both=True) # щоки
    mz=0 if big else -.035;b.c('head',(0,.722+y,.535),(0,.708+y,.655+mz),.034,.0265,(.92,.92,1),.022);b.c('head',(.013,.695+y,.60+mz*.5),(.012,.692+y,.645+mz),.017,.0155,k=.012,both=True);b.c('jaw',(0,.690+y,.53),(0,.677+y,.632+mz),.022,.0145,(1.05,.8,1),.010)
    b.c('head',(.026,.766+y,.505),(.031,.764+y,.500),.013,k=.016,both=True)
    if big:b.c('head',(.040,.785+y,.440),(.056,.868+y,.438),.028,.007,(1,1,.40),.012,both=True)
    else:b.c('head',(.052,.782+y,.440),(.088,.700+y,.470),.018,.026,(.42,1,1),.010,both=True)
    b.c('f0L',(.062,.50+y,.19),(F[1][0],F[1][1]+.01,F[1][2]),.068,.036,(.72,1,1),.03,both=True);b.c('f1L',F[1],F[2],.034,.0205,k=.02,both=True);b.c('f2L',F[2],(F[2][0],.040,F[2][2]+.006),.0205,.020,k=.012,both=True);b.c('f2L',(F[2][0],.024,F[2][2]+.006),(F[2][0],.019,F[2][2]+.044),.0255,.0195,(1.05,.95,1),.012,both=True)
    b.c('b0L',(.060,.49+y,-.235+ln),(K[1][0],K[1][1]+.01,K[1][2]),.092,.044,(.62,1,1),.035,both=True);b.c('b1L',K[1],K[2],.040,.0205,k=.025,both=True);b.c('b2L',K[2],(K[2][0],.045,K[2][2]+.022),.0205,.0185,k=.012,both=True);b.c('b2L',(K[2][0],.024,K[2][2]+.024),(K[2][0],.018,K[2][2]+.062),.0245,.019,(1.05,.95,1),.012,both=True)
    T=[(0,.545+y,-.32+ln),(0,.44+y,-.455+ln),(0,.33+y,-.51+ln),(0,.22+y,-.52+ln)]
    if big:b.c('t0',T[0],T[1],.030,.036,k=.03);b.c('t1',T[1],T[2],.036,.036,k=.03);b.c('t2',T[2],T[3],.036,.010,k=.03)
    else:b.c('t0',T[0],T[1],.026,.021,k=.03);b.c('t1',T[1],T[2],.021,.015,k=.03);b.c('t2',T[2],T[3],.015,.006,k=.03)
    def paint(p,n):
        z=p[:,2];yy=p[:,1]-y;q=noise(p,1.1)*.03;c=np.tile(V(152,104,62),(len(p),1)) if big else np.tile(V(196,170,132),(len(p),1))
        if big:
            c=mix(c,(204,170,124),ss(.03,-.05,yy-.44+q)*(z>-.4)*.8);sad=ss(-.02,.05,yy-.50+.10*np.abs(p[:,0])*3+q-.10*ss(.22,.40,z))*ss(.46,.36,z)*ss(-.62,-.40,z+.05*0);c=mix(c,(30,26,24),np.clip(sad,0,1)*.93);c=mix(c,(34,29,27),ss(.535,.60,z)*(yy>.60));c=mix(c,(40,33,29),ss(.80,.84,yy)*.7);c=mix(c,(40,33,30),ss(-.40,-.50,z)*(yy>.40)*.8)
        else:c=mix(c,(236,226,208),ss(.0,-.06,yy-.45+q)*.9);c=mix(c,(158,120,80),np.clip(noise(p,.35)*.8,0,1)*.6*(yy>.42));c=mix(c,(142,102,66),((np.abs(p[:,0])>.045)&(z>.41)&(yy>.66))*.9);c=mix(c,(240,232,216),G(p[:,0],.016)*(z>.47)*(yy>.7));c=mix(c,(244,238,226),ss(.10,.05,p[:,1]))
        c*=(.93+.07*np.clip(noise(p,3.2),-1.5,1.5))[:,None];tip=.655+mz;c=mix(c,(20,17,17),ss(.010,.004,np.linalg.norm((p-V(0,.713+y,tip+.024))/V(1.15,.85,1),axis=1)-.0125));L=np.linalg.norm(np.c_[np.abs(p[:,0]),p[:,1:]]-EP,axis=1);c=mix(c,(26,20,18),ss(.0165,.0115,L));c=mix(c,(40,26,24),G(yy-.686+.10*(.64-z),.0028)*ss(.55,.57,z)*(np.abs(p[:,0])>.006)*.8);return c
    def fur(p):yy=p[:,1]-y;f=.0105 if big else .0095;return f*(1-.85*ss(.49,.55,p[:,2]))*(1-.75*ss(.30,.15,p[:,1])*(p[:,2]>-.42))*(1-.6*ss(.79,.82,yy))*(.04+.96*ss(.012,.028,np.linalg.norm(np.c_[np.abs(p[:,0]),p[:,1:]]-EP,axis=1)))/.03
    tip=.655+mz;LK=(.62,.12,1);EP=b.surf(V(.027,.757+y,.49),V(*LK));ex=eyes(b,(.027,.757+y,.49),.0105,(84,50,22),LK)+[fix(ball((0,.7135+y,tip+.0235),.0145,12,(1.1,.82,.75)),(20,17,17),3,gloss=.8)]
    m0=b.mesh(None);L=[]
    for t in(6500,1500):
        m=pack.simp(dict(m0),t,.05);L.append(pack.cat([body(b,m,paint(m['p'],m['n']),.014,fur(m['p']),.0)]+ex))
    out(name,b,L[0],L[1],dict(sh=1))
def cat():
    b=Beast(.0040);F=[(.040,.235,.105),(.041,.155,.085),(.037,.045,.108)];K=[(.040,.235,-.125),(.045,.155,-.090),(.040,.080,-.165)]
    quad(b,(0,.250,-.12),(0,.245,.06),(0,.275,.145),(0,.335,.215),[(0,.262,-.175),(0,.255,-.265),(0,.285,-.345)],F,K)
    b.c('chest',(0,.232,.105),(0,.238,.02),.060,.066,(.82,1,1),.02);b.c('hips',(0,.236,.0),(0,.246,-.125),.064,.060,(.86,1,1),.03);b.c('neck',(0,.255,.125),(0,.318,.195),.046,.040,(.95,1,1),.025)
    b.c('head',(0,.345,.212),(0,.338,.232),.0445,.040,(1.08,.92,1),.012);b.c('head',(.017,.325,.250),(.010,.322,.262),.0165,.0135,(1,.9,1),.010,both=True);b.c('head',(0,.340,.250),(0,.331,.270),.015,.0085,k=.012);b.c('jaw',(0,.313,.238),(0,.311,.258),.014,.0095,k=.008);b.c('head',(.028,.324,.225),(.026,.322,.232),.023,k=.012,both=True)
    b.c('head',(.026,.372,.207),(.037,.408,.205),.0195,.0025,(1,1,.42),.006,both=True)
    b.c('f0L',(.032,.245,.105),F[1],.034,.0185,(.75,1,1),.015,both=True);b.c('f1L',F[1],F[2],.0180,.0120,k=.010,both=True);b.c('f2L',F[2],(.037,.020,.112),.0120,.0118,k=.006,both=True);b.c('f2L',(.037,.0125,.110),(.037,.0105,.128),.0145,.0112,(1.05,.95,1),.006,both=True)
    b.c('b0L',(.032,.235,-.115),K[1],.050,.024,(.66,1,1),.02,both=True);b.c('b1L',K[1],K[2],.022,.0120,k=.012,both=True);b.c('b2L',K[2],(.040,.020,-.140),.0120,.0112,k=.006,both=True);b.c('b2L',(.040,.0125,-.140),(.040,.0105,-.114),.0140,.0110,(1.05,.95,1),.006,both=True)
    T=[(0,.258,-.165),(0,.250,-.260),(0,.282,-.345),(0,.345,-.400)];b.c('t0',T[0],T[1],.0165,.0150,k=.015);b.c('t1',T[1],T[2],.0150,.0145,k=.02);b.c('t2',T[2],T[3],.0145,.0100,k=.02)
    def paint(k):
        def f(p):
            x,yy,z=p.T;q=noise(p,2.2)*.008;st=.5+.5*np.sin((z+q*1.4+.10*np.abs(yy-.24))*2*np.pi/.030);tl=.5+.5*np.sin((yy+q)*2*np.pi/.030)
            base,dark,belly=((176,116,66),(120,66,32),(226,196,160)) if k==0 else((128,116,98),(46,40,34),(186,174,152)) if k==1 else((34,31,31),(26,24,24),(46,42,42))
            c=np.tile(V(*base),(len(p),1));c=mix(c,belly,ss(.215,.190,yy)*(z<.22)*(z>-.2)*.8);c=mix(c,dark,(ss(.45,.85,st)*(yy>.175)+ss(.5,.85,tl)*(yy<=.175)*.7)*.75*(z<.20));c=mix(c,dark,ss(.55,.85,.5+.5*np.sin(x*2*np.pi/.017))*(yy>.357)*(z>.2)*.7);c=mix(c,belly,ss(.330,.318,yy)*(z>.225)*.85);c=mix(c,belly,ss(.045,.03,yy)*(0.8 if k==0 else .2))
            L=np.linalg.norm(np.c_[np.abs(x),yy,z]-EP,axis=1);c=mix(c,belly,ss(.020,.013,L)*(.5 if k<2 else .1));c=mix(c,(24,19,17),ss(.0128,.0098,L));c=mix(c,(168,104,98) if k<2 else(40,32,32),ss(.0065,.0035,np.linalg.norm((p-NP)*V(.8,1.1,1),axis=1)));c=mix(c,(60,36,34),G(yy-.3205+.12*np.abs(x),.0012)*(z>.258)*.7);c=mix(c,(190,140,126) if k<2 else (60,48,46),(z>.206)*(yy>.375)*ss(.013,.006,np.abs(np.abs(x)-.0315))*.7);return c*(.93+.07*np.clip(noise(p,6),-1.5,1.5))[:,None]
        return f
    LK=(.34,.10,1);EP=b.surf(V(.0205,.3475,.22),V(*LK));NP=b.surf(V(0,.336,.25),V(0,.15,1))
    fur=lambda p:.0065*(1-.93*ss(.228,.252,p[:,2]))*(.04+.96*ss(.012,.022,np.linalg.norm(np.c_[np.abs(p[:,0]),p[:,1:]]-EP,axis=1)))*(1-.7*ss(.10,.05,p[:,1]))*(1-.7*ss(.372,.385,p[:,1])*(p[:,2]>.1))/.03
    m0=b.mesh(None);wh=[]
    for s in(1,-1):
        for i in range(4):q=fix(cone((s*.015,.326-.003*i,.268),(s*(.060+.004*(i%2)),.332-.008*i,.262-.004*i),.00035,.0001,3),(225,220,212),3,0);wh.append(q)
    N=[pack.simp(dict(m0),t,.05) for t in(5200,1200)]
    for k in range(3):
        ex=eyes(b,(.0205,.3475,.22),.0108,[(150,140,44),(118,146,62),(196,150,40)][k],LK,slit=1,sink=.74);L=[pack.cat([body(b,m,paint(k)(m['p']),.008,fur(m['p']),0)]+ex+wh) for m in N];out(f'cat{k}',b,L[0],L[1],dict(sh=1))
def reptile(name,croc=1):
    b=Beast(.0135 if croc else .0058);u=1 if croc else .42
    if croc:
        F=[(.17,.20,.42),(.31,.20,.36),(.335,.055,.42)];K=[(.17,.20,-.42),(.33,.21,-.36),(.345,.06,-.46)]
        quad(b,(0,.23,-.35),(0,.23,.25),(0,.24,.58),(0,.245,.80),[(0,.22,-.62),(0,.20,-1.08),(0,.17,-1.56)],F,K)
        b.c('chest',(0,.215,.45),(0,.215,.05),.150,.195,(1.18,.80,1),.06);b.c('hips',(0,.215,.0),(0,.215,-.50),.195,.150,(1.18,.80,1),.10);b.c('neck',(0,.22,.45),(0,.235,.76),.140,.125,(1.10,.85,1),.06)
        b.c('head',(0,.245,.80),(0,.235,1.00),.118,.092,(1.22,.60,1),.04);b.c('head',(0,.232,.98),(0,.222,1.36),.092,.062,(1.20,.42,1),.03);b.c('head',(0,.232,1.34),(0,.230,1.40),.056,.050,(1.18,.56,1),.02);b.c('jaw',(0,.185,.82),(0,.180,1.38),.095,.050,(1.18,.30,1),.008);b.c('head',(.072,.292,.905),(.072,.290,.935),.030,.024,k=.02,both=True);b.c('head',(.018,.262,1.395),(.018,.260,1.405),.014,k=.012,both=True)
        b.c('t0',(0,.215,-.50),(0,.20,-1.05),.150,.098,(1.0,1.0,1),.05);b.c('t1',(0,.20,-1.05),(0,.175,-1.55),.098,.058,(.72,1.15,1),.05);b.c('t2',(0,.175,-1.55),(0,.13,-2.10),.058,.012,(.6,1.25,1),.04)
        b.c('f0L',(.15,.20,.42),F[1],.070,.048,k=.04,both=True);b.c('f1L',F[1],F[2],.048,.034,k=.02,both=True);b.c('b0L',(.15,.20,-.42),K[1],.090,.058,k=.05,both=True);b.c('b1L',K[1],K[2],.056,.036,k=.02,both=True)
        for a in(-.7,-.2,.3,.8):b.c('f2L',(.335,.035,.42),(.335+np.sin(a)*.10,.016,.42+np.cos(a)*.10),.028,.011,k=.015,both=True);b.c('b2L',(.345,.038,-.46),(.345+np.sin(a)*.13,.017,-.46+np.cos(a)*.13),.032,.012,k=.015,both=True)
    else:
        F=[(.055,.095,.14),(.115,.105,.115),(.125,.028,.15)];K=[(.055,.09,-.13),(.120,.105,-.09),(.125,.03,-.15)]
        quad(b,(0,.105,-.11),(0,.11,.08),(0,.125,.19),(0,.158,.262),[(0,.10,-.20),(0,.075,-.42),(0,.045,-.68)],F,K)
        b.c('chest',(0,.108,.13),(0,.105,.0),.050,.066,(1.0,.95,1),.03);b.c('hips',(0,.105,.0),(0,.100,-.14),.066,.046,(1.0,.92,1),.04);b.c('neck',(0,.115,.14),(0,.150,.245),.046,.034,k=.03);b.c('head',(0,.162,.255),(0,.154,.300),.034,.028,(.95,.98,1),.015);b.c('head',(0,.154,.29),(0,.146,.342),.028,.016,(.95,.90,1),.012);b.c('jaw',(0,.136,.26),(0,.134,.332),.022,.012,(1.05,.6,1),.006);b.c('neck',(0,.128,.245),(0,.088,.225),.018,.016,(.22,1,1),.015)
        b.c('head',(.021,.168,.285),(.021,.168,.290),.0105,k=.008,both=True);b.c('head',(.024,.143,.262),(.024,.143,.264),.012,k=.006,both=True)
        b.c('t0',(0,.10,-.14),(0,.078,-.41),.045,.022,k=.03);b.c('t1',(0,.078,-.41),(0,.045,-.68),.022,.012,k=.02);b.c('t2',(0,.045,-.68),(0,.012,-1.0),.012,.004,k=.02)
        b.c('f0L',(.045,.10,.14),F[1],.026,.016,k=.02,both=True);b.c('f1L',F[1],F[2],.0155,.011,k=.01,both=True);b.c('b0L',(.045,.095,-.13),K[1],.034,.020,k=.02,both=True);b.c('b1L',K[1],K[2],.019,.012,k=.01,both=True)
        for a in(-.8,-.3,.2,.7):b.c('f2L',(.125,.016,.15),(.125+np.sin(a)*.045,.007,.15+np.cos(a)*.045),.0105,.0045,k=.006,both=True);b.c('b2L',(.125,.017,-.15),(.125+np.sin(a)*.06,.007,-.15+np.cos(a)*.06),.0115,.0045,k=.006,both=True)
    ex=[]
    if croc:
        for z in np.arange(-1.95,.62,.105): # щитки на спині й гребінь хвоста
            for x in((-.105,-.036,.036,.105) if z>-.60 else(-.045,.045) if z>-1.35 else(0,)):
                P=V(x,.60,z);t=.6
                for _ in range(60):
                    d=b.field(P[None])[0]
                    if d<.002:break
                    P[1]-=d*.8
                bn=[i for i,q in enumerate(b.B) if q[0]==('chest' if z>-.05 else 'hips' if z>-.55 else 't0' if z>-1.05 else 't1' if z>-1.55 else 't2')][0];h=.028 if z>-.60 else .042 if z>-1.5 else .05
                f=cone((x,P[1]-.008,z),(x*1.03,P[1]+h,z-.02),.034,.003,6);f['p'][:,0]=x+(f['p'][:,0]-x)*(.55);ex.append((fix(f,(62,62,46),bn,0,gloss=.25),1))
        for s in(1,-1):
            for i,z in enumerate(np.arange(.98,1.42,.034)):
                w=np.interp(z,[.98,1.36,1.42],[.108,.070,.045]);h=.024+.012*(i%3==1);ex.append((fix(cone((s*w,.215,z),(s*w*1.03,.215-h,z),.0065,.001,5),(226,216,188),3,gloss=.5),i%2==0));ex.append((fix(cone((s*w*.93,.190,z+.017),(s*w*.98,.190+h*.8,z+.017),.006,.001,5),(222,210,180),4,gloss=.5),0))
        E_=eyes(b,(.074,.297,.918),.0215,(168,146,52),(1,.15,.45),slit=1,sink=.45)
    else:
        for z in np.arange(-.50,.27,.018):
            P=V(0,.4,z)
            for _ in range(60):
                d=b.field(P[None])[0]
                if d<.001:break
                P[1]-=d*.8
            bn=[i for i,q in enumerate(b.B) if q[0]==('neck' if z>.17 else 'chest' if z>-.02 else 'hips' if z>-.17 else 't0' if z>-.42 else 't1')][0];h=np.interp(z,[-.5,-.15,.1,.2,.27],[.006,.013,.022,.026,.012]);f=cone((0,P[1]-.004,z),(0,P[1]+h,z-.012),.006,.0006,4);f['p'][:,0]*=.5;ex.append((fix(f,(148,132,92),bn,0),1))
        E_=eyes(b,(.020,.1690,.2875),.0078,(176,120,44),(1,.05,.35))
    def paint(p):
        x,yy,z=p.T
        if croc:c=np.tile(V(84,84,60),(len(p),1));c=mix(c,(186,176,136),ss(.175,.12,yy-.02*0)*ss(-1.3,-.9,z+.3)*.95);c=mix(c,(44,44,34),np.clip(noise(p,.16)*.9,0,1)*.75*(yy>.17));c=mix(c,(46,46,36),ss(.4,.9,.5+.5*np.sin(z*2*np.pi/.24+noise(p,.2)))*(z<-.5)*.6);c=mix(c,(198,182,148),ss(.206,.198,yy)*ss(.184,.19,yy)*(z>.84)*.5)
        else:c=np.tile(V(106,122,66),(len(p),1));c=mix(c,(150,146,104),ss(.10,.06,yy)*(z>-.2)*.7);c=mix(c,(54,58,40),ss(.45,.9,.5+.5*np.sin(z*2*np.pi/.095+noise(p,.5)*.7))*(z<.12)*.75);c=mix(c,(136,128,84),(z>.24)*.45);c=mix(c,(176,168,130),ss(.012,.008,np.linalg.norm((np.abs(x)-.032)[:,None]*V(1,0,0)+(p-V(0,.143,.262))*V(0,1,1),axis=1)))
        return c*(.90+.10*np.clip(noise(p,1.2 if croc else 3),-1.5,1.5))[:,None]
    m0=b.mesh(None);L=[]
    for t,k in((7000 if croc else 5000,0),(1500,1)):
        m=pack.simp(dict(m0),t,.05);L.append(pack.cat([body(b,m,paint(m['p']),.03*u,0,.3)]+[q for q,f in ex if f or not k]+E_))
    out(name,b,L[0],L[1],dict(sh=0,sc=22. if croc else 90.))
def rooster():
    b=Beast(.0045);F=[(.04,.27,.02),(.04,.27,.02),(.04,.27,.02)];b.bone('hips',None,(0,.30,0));b.bone('chest','hips',(0,.32,.05));b.bone('neck','chest',(0,.36,.10));b.bone('head','neck',(0,.50,.155));b.bone('jaw','head',(0,.495,.175));b.bone('t0','hips',(0,.36,-.10));b.bone('t1','t0',(0,.45,-.18));b.bone('t2','t1',(0,.5,-.24))
    for S,s in(('L',1),('R',-1)):b.bone('f0'+S,'chest',(s*.07,.34,.05));b.bone('f1'+S,'f0'+S,(s*.08,.32,-.02));b.bone('f2'+S,'f1'+S,(s*.08,.30,-.08));b.bone('b0'+S,'hips',(s*.042,.27,-.005));b.bone('b1'+S,'b0'+S,(s*.045,.165,.012));b.bone('b2'+S,'b1'+S,(s*.045,.03,.0))
    b.c('chest',(0,.300,.075),(0,.310,.0),.074,.082,(.88,1,1),.03);b.c('hips',(0,.310,.0),(0,.345,-.105),.080,.045,(.88,1,1),.04);b.c('neck',(0,.335,.085),(0,.475,.145),.064,.026,k=.04);b.c('head',(0,.500,.155),(0,.500,.168),.0245,.021,(.9,1,1),.012)
    b.c('f0L',(.066,.335,.055),(.073,.315,-.075),.040,.020,(.32,1,1),.010,both=True);b.c('b0L',(.042,.275,-.004),(.045,.180,.010),.042,.013,(.85,1,1),.02,both=True)
    ex=[];leg=(196,160,64)
    for S,s in(('L',1),('R',-1)):
        bi=[i for i,q in enumerate(b.B) if q[0]=='b1'+S][0];ex+=[(fix(cone((s*.045,.185,.012),(s*.045,.022,.0),.0075,.0062,7),leg,bi,gloss=.2),1),(fix(cone((s*.045,.06,-.004),(s*.040,.052,-.032),.004,.0008,5),(150,130,96),bi),0)]
        for a,l in((-.5,.052),(0,.062),(.5,.052),(np.pi,.032)):ex.append((fix(cone((s*.045,.014,.0),(s*.045+np.sin(a)*l,.005,np.cos(a)*l),.0062,.0025,6),leg,bi+1),1))
    red=(168,26,22);z=np.linspace(.135,.192,13);top=np.array([.006,.026,.014,.036,.020,.043,.024,.042,.022,.034,.014,.020,.004])
    for x in(-.0022,.0022):ex.append((fix(plate((np.c_[np.full(13,x*1.6),np.full(13,.514)-.35*np.maximum(z-.170,0),z],np.c_[np.full(13,x*.3),.518+top,z-.006])),red,3,gloss=.2),1))
    for s in(1,-1):ex+=[(fix(ball((s*.0085,.472,.176),.0105,8,(.5,1.45,.8)),red,3,gloss=.2),1),(fix(ball((s*.0195,.500,.165),.0125,8,(.35,1,1)),(178,40,32),3,gloss=.1),1)]
    ex+=[(fix(cone((0,.499,.184),(0,.491,.215),.0095,.0012,8),(200,166,84),3,gloss=.4),1),(fix(cone((0,.491,.183),(0,.487,.205),.006,.001,7),(180,146,72),4,gloss=.4),1)]
    r=np.random.default_rng(3)
    def feather(P,w,col,bn,n=8):
        P=np.array(P,float);t=np.linspace(0,1,n);Q=(1-t)[:,None]**2*P[0]+2*(t*(1-t))[:,None]*P[1]+t[:,None]**2*P[2];d=np.gradient(Q,axis=0);sd=np.cross(d,V(1,0,0));sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;ww=w*np.sin(np.pi*np.clip(t*.86+.10,0,1))**.7;A,B_=Q+sd*ww[:,None],Q-sd*ww[:,None];A[:,0]+=w*.25;m=plate((A,B_));f=fix(m,col,bn,gloss=.55);f['c']*=(.75+.5*np.tile(t,2)*r.uniform(.6,1.1))[:,None].clip(0,1.3);return f
    for i in range(17):
        s=(i%2)*2-1;k=i/16;x=s*.006*(1+i%5);ex.append((feather([(x,.365,-.105),(x*1.8,.56+.05*r.random()-.12*k,-.13-.06*k),(x*2.6,.50-.24*k+.04*r.random(),-.27-.05*r.random())],.0125,(20,58,48) if i%3 else(26,34,60),[q[0] for q in b.B].index('t0')),i%2==0))
    for i in range(40):
        a=r.uniform(-2.5,2.5);y0=r.uniform(.40,.47);R=np.interp(y0,[.40,.47],[.050,.030]);zc=np.interp(y0,[.33,.475],[.085,.145]);p0=V(np.sin(a)*R,y0,zc+np.cos(a)*R);p2=V(np.sin(a)*(R+.030),y0-.085,zc-.035+np.cos(a)*(R+.018));f=feather([p0,(p0+p2)/2+V(np.sin(a),0,np.cos(a))*.012,p2],.0065,(196,110,34) if i%3 else(160,66,22),2,5);ex.append((f,0))
    for s in(1,-1):
        for i in range(9):f=feather([(s*.080,.345-.006*i,.02),(s*.090,.335-.008*i,-.04),(s*.070,.318-.009*i,-.125+.006*i)],.011,(112,42,20) if i<4 else(22,48,44) if i<6 else(150,84,34),[q[0] for q in b.B].index('f0L' if s>0 else 'f0R'),6);ex.append((f,i%2==0))
    def paint(p):
        x,yy,z=p.T;c=np.tile(V(26,28,26),(len(p),1));c=mix(c,(190,106,34),ss(.35,.40,yy)*ss(.02,.07,z));c=mix(c,(146,58,20),ss(.345,.365,yy)*ss(.07,.0,z)*.9);c=mix(c,(174,40,30),ss(.478,.490,yy)*ss(.145,.155,z)*.9);return c*(.85+.18*np.clip(noise(p,4.5),-1.2,1.2))[:,None]
    m0=b.mesh(None);L=[]
    for t,k in((3200,0),(800,1)):m=pack.simp(dict(m0),t,.05);L.append(pack.cat([body(b,m,paint(m['p']),.010,.0,.15)]+[q for q,f in ex if f or not k]+eyes(b,(.010,.504,.168),.0056,(196,96,22),(1,.05,.3))))
    out('rooster',b,L[0],L[1],dict(sh=0,sc=60.))
JOB=dict(dog=lambda:dog('dog',1),pup=lambda:dog('pup',0),cat=cat,croc=lambda:reptile('croc',1),iguana=lambda:reptile('iguana',0),rooster=rooster)
for j in(sys.argv[2:] or JOB):JOB[j]()
