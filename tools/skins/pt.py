"""Paint kit: noise over the real surface, vector art projected from the side, materials, wear."""
import numpy as np,numba as nb,skia,cv2,math,os
from PIL import Image
S=2048
HERE=os.path.dirname(os.path.abspath(__file__))
@nb.njit(cache=True,fastmath=True)
def _h(x,y,z,s):
    n=(x*374761393+y*668265263+z*1274126177+s*974634777)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;n=((n^(n>>15))*2246822519)&0xffffffff;return ((n^(n>>16))&0xffffff)/16777215.
@nb.njit(cache=True,fastmath=True,parallel=False)
def _vn(P,f,s,o,g,rid):
    N=len(P);R=np.empty(N,np.float32)
    for i in range(N):
        a=1.;t=0.;w=0.;fr=f
        for k in range(o):
            x=P[i,0]*fr+k*17.3;y=P[i,1]*fr+k*9.1;z=P[i,2]*fr+k*5.7;X=int(math.floor(x));Y=int(math.floor(y));Z=int(math.floor(z));x-=X;y-=Y;z-=Z
            u=x*x*x*(x*(x*6-15)+10);v=y*y*y*(y*(y*6-15)+10);q=z*z*z*(z*(z*6-15)+10);ss=s+k*31
            a0=_h(X,Y,Z,ss)*(1-u)+_h(X+1,Y,Z,ss)*u;a1=_h(X,Y+1,Z,ss)*(1-u)+_h(X+1,Y+1,Z,ss)*u;b0=_h(X,Y,Z+1,ss)*(1-u)+_h(X+1,Y,Z+1,ss)*u;b1=_h(X,Y+1,Z+1,ss)*(1-u)+_h(X+1,Y+1,Z+1,ss)*u
            n=(a0*(1-v)+a1*v)*(1-q)+(b0*(1-v)+b1*v)*q
            if rid: n=1-abs(n*2-1)
            t+=n*a;w+=a;a*=g;fr*=2.03
        R[i]=t/w
    return R
def fbm(P,f,s=0,o=4,g=.5): return _vn(P.astype(np.float32),f,s,o,g,False)
def rid(P,f,s=0,o=4,g=.5): return _vn(P.astype(np.float32),f,s,o,g,True)
@nb.njit(cache=True,fastmath=True)
def _vor(P,f,s,jt):
    N=len(P);A=np.empty((N,7),np.float32)
    for i in range(N):
        x=P[i,0]*f;y=P[i,1]*f;z=P[i,2]*f;X=int(math.floor(x));Y=int(math.floor(y));Z=int(math.floor(z));d1=9e9;d2=9e9;bx=by=bz=0
        cx=cy=cz=0.
        for a in range(-1,2):
            for b in range(-1,2):
                for c in range(-1,2):
                    qx=X+a+.5+(_h(X+a,Y+b,Z+c,s)-.5)*jt;qy=Y+b+.5+(_h(X+a,Y+b,Z+c,s+1)-.5)*jt;qz=Z+c+.5+(_h(X+a,Y+b,Z+c,s+2)-.5)*jt;d=(qx-x)**2+(qy-y)**2+(qz-z)**2
                    if d<d1: d2=d1;d1=d;bx=X+a;by=Y+b;bz=Z+c;cx=qx;cy=qy;cz=qz
                    elif d<d2: d2=d
        A[i,0]=math.sqrt(d1);A[i,1]=math.sqrt(d2);A[i,2]=_h(bx,by,bz,s+7);A[i,3]=_h(bx,by,bz,s+8);A[i,4]=(cy-y);A[i,5]=(cx-x);A[i,6]=(cz-z)
    return A
def vor(P,f,s=0,j=1.): return _vor(P.astype(np.float32),f,s,j)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def hx(c):
    if isinstance(c,str): c=c.lstrip('#');c=''.join(q*2 for q in c) if len(c)==3 else c;return np.array([int(c[i:i+2],16)/255 for i in (0,2,4)],np.float32)
    return np.asarray(c,np.float32)
def mix(a,b,t): t=np.asarray(t,np.float32);t=t[...,None] if t.ndim==1 else t;return a*(1-t)+b*t
def ramp(t,stops):
    t=np.clip(t,0,1);xs=[s[0] for s in stops];cs=np.array([hx(s[1]) for s in stops]);return np.stack([np.interp(t,xs,cs[:,i]) for i in range(3)],1).astype(np.float32)
def sk(c,a=1.): c=hx(c);return skia.Color4f(float(c[0]),float(c[1]),float(c[2]),float(a))
def pth(s,ev=False):
    p=skia.PathBuilder() if False else skia.Path();T=s.replace(',',' ').split();i=0;c='';cx=cy=0
    def n():
        nonlocal i;v=float(T[i]);i+=1;return v
    while i<len(T):
        if T[i].isalpha(): c=T[i];i+=1
        if c=='M': p.moveTo(n(),n());c='L'
        elif c=='L': p.lineTo(n(),n())
        elif c=='C': p.cubicTo(n(),n(),n(),n(),n(),n())
        elif c=='Q': p.quadTo(n(),n(),n(),n())
        elif c=='Z': p.close()
        elif c=='O': p.addCircle(n(),n(),n())
        elif c=='E': x,y,a,b=n(),n(),n(),n();p.addOval(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b))
        elif c=='R': x,y,a,b=n(),n(),n(),n();p.addRect(skia.Rect.MakeXYWH(x,y,a,b))
    if ev:p.setFillType(skia.PathFillType.kEvenOdd)
    return p
def poly(pts,close=True): 
    p=skia.Path();p.moveTo(float(pts[0][0]),float(pts[0][1]))
    for a in pts[1:]: p.lineTo(float(a[0]),float(a[1]))
    if close:p.close()
    return p
class Art:
    """Two pictures drawn at once: colour and surface (roughness, metal, glow). Units: weapon lengths, x from the muzzle to the butt, y down from the top."""
    def __init__(s,w=1.,h=.4,px=2100,mg=.03):
        s.px=px;s.mg=mg;s.W=int((w+2*mg)*px);s.H=int((h+2*mg)*px);s.a=np.zeros((s.H,s.W,4),np.uint8);s.b=np.zeros((s.H,s.W,4),np.uint8)
        i=skia.ImageInfo.Make(s.W,s.H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType);s.sa=skia.Surface.MakeRasterDirect(i,s.a);s.sb=skia.Surface.MakeRasterDirect(i,s.b);s.ca=s.sa.getCanvas();s.cb=s.sb.getCanvas()
        for c in (s.ca,s.cb): c.scale(px,px);c.translate(mg,mg)
        s.m=(.45,0,0)
    def push(s,x=0,y=0,k=1,r=0,fx=1,fy=1):
        for c in (s.ca,s.cb): c.save();c.translate(x,y);c.rotate(r);c.scale(k*fx,k*fy)
        return s
    def pop(s):
        for c in (s.ca,s.cb): c.restore()
    def clip(s,p):
        for c in (s.ca,s.cb): c.save();c.clipPath(p,True)
    def mat(s,ro=.45,me=0,gl=0): s.m=(ro,me,gl);return s
    def _p(s,col,al,w,blur,sh,cap,add):
        r=[]
        for i in (0,1):
            p=skia.Paint(AntiAlias=True)
            if i==0: 
                p.setColor4f(sk(col if col is not None else '#fff',al))
                if sh is not None: p.setShader(sh)
                if add: p.setBlendMode(skia.BlendMode.kPlus)
            else: p.setColor4f(skia.Color4f(*[float(v) for v in s.m],float(al)))
            if w: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap);p.setStrokeJoin(skia.Paint.kRound_Join if cap else skia.Paint.kMiter_Join)
            if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
            r.append(p)
        return r
    def fill(s,p,col,al=1,blur=0,sh=None,add=False,mat=True):
        p=pth(p) if isinstance(p,str) else p;a,b=s._p(col,al,0,blur,sh,1,add);s.ca.drawPath(p,a);mat and s.cb.drawPath(p,b)
    def line(s,p,w,col,al=1,blur=0,sh=None,cap=True,add=False,mat=True):
        p=pth(p) if isinstance(p,str) else p;a,b=s._p(col,al,w,blur,sh,cap,add);s.ca.drawPath(p,a);mat and s.cb.drawPath(p,b)
    def lin(s,x0,y0,x1,y1,st): return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[skia.Color4f(*[float(v) for v in hx(c[1])],float(c[2]) if len(c)>2 else 1.).toColor() for c in st],[c[0] for c in st])
    def rad(s,x,y,r,st): return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[skia.Color4f(*[float(v) for v in hx(c[1])],float(c[2]) if len(c)>2 else 1.).toColor() for c in st],[c[0] for c in st])
    def img(s,im,x,y,w,al=1.):
        h=w*im.height()/im.width();p=skia.Paint(AntiAlias=True,Alphaf=al);s.ca.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()),p);s.cb.saveLayer(None,None);s.cb.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.FilterMode.kLinear),p);q=skia.Paint(Color4f=skia.Color4f(*s.m,1),BlendMode=skia.BlendMode.kSrcIn);s.cb.drawPaint(q);s.cb.restore()
    def get(s,u,v):
        s.sa.flushAndSubmit() if hasattr(s.sa,'flushAndSubmit') else None
        x=((u+s.mg)*s.px-.5).astype(np.float32);y=((v+s.mg)*s.px-.5).astype(np.float32);n=len(x);R=[]
        pad=(-n)%4096;x=np.pad(x,(0,pad)).reshape(-1,4096);y=np.pad(y,(0,pad)).reshape(-1,4096)
        for q in (s.a,s.b): R.append(cv2.remap(q,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).reshape(-1,4)[:n].astype(np.float32)/255)
        return R
class Wp:
    def __init__(s,k):
        z=np.load(f'{HERE}/bk_{k}.npz');s.k=k;s.M=z['M'];s.p=z['p'];s.n=z['n'];s.c=z['c'];s.r=z['r'];s.ao=z['ao'];s.ao2=z['ao2'];s.ed=z['ed'];s.cv=z['cv'];s.size=z['size'];s.N=len(s.p);s.h=float(s.size[1])
        s.left=s.p[:,2]<0;nx=np.abs(s.n[:,1]);w=ss(.72,.97,nx)*np.sign(s.n[:,1]);s.u=1-s.p[:,0];s.v=s.h-(s.p[:,1]-np.abs(s.p[:,2])*w)
    def cls(s,t): return np.isin(s.c,[ord(q) for q in t])
    def art(s,px=2100): return Art(1.,s.h,px)
def over(rgb,sf,L,al=1.):
    a,b=L;k=1-a[:,3:]*al;rgb=rgb*k+a[:,:3]*al;q=1-b[:,3:]*al;return rgb,sf*q+b[:,:3]*al
def finish(w,rgb,sf,o):
    """rgb and surface of the painted parts -> the whole weapon. o: ac accent colour, wear 0..1, dark tone of bare parts, grime"""
    p=w.p;N=w.N;n1=fbm(p,90,5,3);n2=fbm(p*np.array([1,3.2,3.2],np.float32),34,9,4);n3=fbm(p,14,3,3);C=w.c;pc=o.get('pc','PQ');P=w.cls(pc)
    k=float(o.get('dark',1.));met=np.stack([.165+.05*(n3-.5)+.05*(n2-.5)]*3,1)*np.array([.97,1.,1.05])*k;out=np.where(P[:,None],rgb,met).astype(np.float32);S_=np.where(P[:,None],sf,np.stack([.36+.2*(n1-.5)+.12*(n3-.5),np.full(N,.88),np.zeros(N)],1)).astype(np.float32)
    def put(t,col,ro,me,va=.05,gl=0):
        m=w.cls(t)&~P
        if m.any(): out[m]=hx(col)*(1+va*4*(n2[m,None]-.5));S_[m]=np.stack([ro+.14*(n1[m]-.5),np.full(m.sum(),me),np.full(m.sum(),gl)],1)
    put('B','#8d9197',.3,.95);put('K','#1b1c1f',.52,.05,.08);put('R','#141416',.82,0,.06)
    ac=o.get('ac')
    if ac is not None: put('A',ac,o.get('acr',.34),o.get('acm',.55),.05,o.get('acg',0))
    m=w.cls('G')
    if m.any(): out[m]=hx('#20304a');S_[m]=[.08,.9,0]
    if o.get('fin'): out,S_=o['fin'](w,out,S_)
    # wear: bare metal on sharp edges and a few scratches, more on parts that rub
    wr=o.get('wear',.35);P2=w.cls('A'+pc+('K' if o.get('rimk') else ''));nz=fbm(p,60,21,4);big=fbm(p,9,22,3);e=w.ed
    wm=o.get('wm',1.)
    if wr>0:
        t=ss(.0,1.,(wr*(.0042+.006*ss(.45,.75,big)))*(.25+1.6*nz)-e*1.0+.0004);t=np.clip((wr*(.0030+.0052*ss(.42,.75,big))*(.2+1.7*nz)-e)/.0006,0,1)*P2*wm
        sc=scr(w,o.get('seed',1));t=np.maximum(t,sc*ss(.62-.35*wr,.9-.3*wr,big+.25*nz)*P2*np.clip(wm*1.6,0,1))
        out=mix(out,np.array([.56,.57,.6],np.float32)*(.8+.4*n2[:,None]),t*.9);S_=mix(S_,np.array([.3,1.,0],np.float32),t)
    # a light line along the edges, as in the pictures of the cases
    hl=o.get('edge',.5);t=np.clip(1-e/.0022,0,1)**1.5*hl*(.6+.8*n1)*wm;out=out+(1-out)*np.array([.75,.8,.9])*t[:,None]*np.where(P,.42,.34)[:,None]
    if o.get('rim') is not None:
        rc,rk,rw=o['rim'];t=np.clip(1-e/rw,0,1)*rk*(.55+.9*n1)*P2;out=mix(out,hx(rc)[None],np.clip(t,0,1));S_[:,2]=np.maximum(S_[:,2],t*o.get('rimg',.35))
    # dirt in the corners and shade
    d=np.clip(1-w.cv/.0045,0,1)**1.5;a=np.clip(w.ao,0,1);a2=np.clip(w.ao2,0,1);sh=(.28+.72*np.power(a,.8))*(.5+.5*np.power(a2,.8))*(1-.42*d*(.6+.6*n1));out=out*sh[:,None]
    g=o.get('grime',.12);out=out*(1-g*ss(.45,.8,n3)*(1-a*.5))[:,None];S_[:,0]=np.clip(S_[:,0]+.3*(1-a2)+.25*d+.1*(nz-.5),.1,1);return np.clip(out,0,1),np.clip(S_,0,1)
@nb.njit(cache=True,fastmath=True)
def _scr(X,Y,sg,A,out):
    for j in range(len(sg)):
        x0,y0,x1,y1,wd=sg[j];dx=x1-x0;dy=y1-y0;q=dx*dx+dy*dy
        for i in range(len(X)):
            t=((X[i]-x0)*dx+(Y[i]-y0)*dy)/q
            if t<0 or t>1: continue
            d=abs((X[i]-x0)*dy-(Y[i]-y0)*dx)/math.sqrt(q)
            if d<wd: out[i]=max(out[i],(1-d/wd)*(1-abs(2*t-1)**4))
_SC={}
def scr(w,seed):
    """thin random scratches, drawn once per weapon"""
    if w.k in _SC: return _SC[w.k]
    rg=np.random.default_rng(7);a=Art(1.,w.h,2100)
    for i in range(150):
        x,y=rg.random(),rg.random()*w.h;t=rg.normal(.25,.5);L=rg.uniform(.01,.06);a.line(poly([(x,y),(x+L*math.cos(t),y+L*math.sin(t))],False),rg.uniform(.0004,.0011),'#fff',rg.uniform(.35,1))
    _SC[w.k]=a.get(w.u,w.v)[0][:,3];return _SC[w.k]
def save(w,rgb,sf,path,q=84,sz=1024,sz2=512,wq=None):
    """fill the gaps between the islands and write both pictures"""
    M=w.M;A=np.zeros((S,S,3),np.float32);B=np.zeros((S,S,3),np.float32);A[M]=rgb;B[M]=sf;m=M.astype(np.float32)
    def pyr(X,m,out):
        X=X*m[...,None];lv=[];x,q_=X,m
        f=S//out
        x=x.reshape(out,f,out,f,3).sum((1,3));q_=q_.reshape(out,f,out,f).sum((1,3));base=x/np.maximum(q_,1e-6)[...,None];ok=q_>0
        lv=[(x,q_)]
        while lv[-1][0].shape[0]>4:
            x,q_=lv[-1];n=x.shape[0]//2;lv.append((x.reshape(n,2,n,2,3).sum((1,3)),q_.reshape(n,2,n,2).sum((1,3))))
        x,q_=lv[-1];r=x/np.maximum(q_,1e-6)[...,None]
        for x,q_ in lv[-2::-1]:
            r=cv2.resize(r,(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR);k=q_>0;r=np.where(k[...,None],x/np.maximum(q_,1e-6)[...,None],r)
        return r
    a=(np.clip(pyr(A,m,sz),0,1)*255+.5).astype(np.uint8);b=(np.clip(pyr(B,m,sz2),0,1)*255+.5).astype(np.uint8)
    Image.fromarray(a).save(path+'.jpg',quality=q,subsampling=1,optimize=True);Image.fromarray(b).save(path+'_m.jpg',quality=80,subsampling=0,optimize=True)
    if wq: Image.fromarray(a).save(path+'.webp',quality=wq[0],method=6);Image.fromarray(b).save(path+'_m.webp',quality=wq[1],method=6)
