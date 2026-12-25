# FX atlas 1024x1024. R = alpha/density, G = tone/light, B = heat. cells described in CELL (px)
import numpy as np, math
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
SS=2
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def fbm(seed,n,exp=1.6,lo=2,hi=99):
    r=np.random.RandomState(seed);f=np.fft.fftfreq(n)*n;fx,fy=np.meshgrid(f,f);k=np.hypot(fx,fy);a=np.where((k>=lo)&(k<=hi),1/np.maximum(k,1)**exp,0)
    s=np.fft.ifft2(a*np.exp(2j*np.pi*r.rand(n,n))).real;s=(s-s.mean())/s.std();return s
def grid(n): 
    c=(np.arange(n)+.5)/n*2-1;return np.meshgrid(c,c)
def fbm3(seed,n,exp=2.3,lo=1.5,hi=70,stretch=1):
    r=np.random.RandomState(seed);f=np.fft.fftfreq(n)*n;fz=np.fft.rfftfreq(n)*n;fx,fy,fz=np.meshgrid(f,f,fz,indexing='ij');k=np.sqrt(fx*fx+fy*fy+fz*fz);a=np.where((k>=lo)&(k<=hi),1/np.maximum(k,1)**exp,0).astype(np.float32)
    s=np.fft.irfftn(a*np.exp(2j*np.pi*r.rand(*a.shape).astype(np.float32)),s=(n,n,n)).astype(np.float32);return (s-s.mean())/s.std()
def puff(seed,n=256,balls=0,spread=.5,wisp=.5,N=144,rad=.74,rough=.30,dens=9.,ld=5.5):
    # small volumetric cloud: axis 0 = y (0 top), 1 = x, 2 = depth; light from above-left
    c=((np.arange(N)+.5)/N*2-1).astype(np.float32);Y,X,Z=np.meshgrid(c,c,c,indexing='ij');R=np.sqrt(X*X+Y*Y+(Z*1.1)**2);F=fbm3(seed,N);F=np.sign(F)*np.abs(F)**.9
    b=1-R/rad+rough*F-.04;b=b*ss(.99,.80,R);rho=np.clip(b*2.2,0,1)**1.15*(dens/N*2)
    tau=np.zeros_like(rho);acc=np.zeros((N,N),np.float32)
    for y in range(N):   # light marches down and slightly to the right
        acc=np.roll(acc,1,0) if y%3==0 else acc;tau[y]=acc+rho[y]*.5;acc=acc+rho[y]
    L=np.exp(-tau*ld/ dens*3.2)*.72+np.exp(-tau*.9)*.28;T=np.exp(-np.cumsum(rho*1.35,2)+rho*1.35);w=T*(1-np.exp(-rho*1.35));A=w.sum(2);t=(w*(.30+.78*L)).sum(2)/np.maximum(A,1e-4)
    g=np.stack([A,t],-1);im=[np.asarray(Image.fromarray(g[...,k].astype(np.float32)).resize((n,n),Image.BICUBIC)) for k in (0,1)];X,Y=grid(n);rr=np.hypot(X,Y);a=np.clip(im[0],0,1)*ss(1.,.86,rr);return np.stack([a,np.clip(im[1],0,1),a*0],-1)
def dn(a):
    h,w=a.shape[:2];return a.reshape(h//SS,SS,w//SS,SS,-1).mean((1,3))
def star(seed,n=256,rays=5):
    m=n*SS;X,Y=grid(m);r=np.random.RandomState(seed);R=np.hypot(X,Y);T=np.arctan2(Y,X);a0=r.rand()*6.28;I=np.exp(-(R/.17)**2)*1.5+np.exp(-(R/.34)**2)*.5
    for k in range(rays):
        a=a0+k*6.2832/rays+(r.rand()-.5)*.55;l=.55+.42*r.rand();d=np.abs((T-a+math.pi)%(2*math.pi)-math.pi);w=.16+.10*r.rand();I+=np.exp(-(d/(w*(1.05-R*.6)))**2)*np.clip(1-R/l,0,1)**1.15*1.2
    I*=1+.28*fbm(seed+5,m,1.4,4,60)*ss(.08,.5,R);I=np.clip(I,0,None)*ss(1,.82,R);A=1-np.exp(-I*2.1);return dn(np.stack([A,np.clip(.35+I*.9,0,1),ss(.45,1.35,I)],-1))
def flameside(seed,n=256):  # flame along +x, starts at the left edge
    m=n*SS;X,Y=grid(m);u=(X+1)/2;Y=Y+.07*fbm(seed,m,1.7,2,30)*u;w=.05+.30*np.sin(np.clip(u*1.12,0,1)**.62*math.pi)**.9;I=np.exp(-(Y/w)**2*1.5)*np.clip(1-u,0,1)**.65*1.7
    I+=.7*np.exp(-((u-.16)/.09)**2-(Y/.13)**2)+.45*np.exp(-((u-.4)/.07)**2-(Y/.10)**2);I*=1+.3*fbm(seed+3,m,1.4,3,60)*u;I=np.clip(I,0,None)*ss(0,.03,u)*ss(1,.9,u);A=1-np.exp(-I*1.9);return dn(np.stack([A,np.clip(.3+I*.8,0,1),ss(.55,1.5,I)],-1))
def fire(seed,n=256):       # rising flame tongue
    m=n*SS;X,Y=grid(m);v=(1-Y)/2;N1=fbm(seed,m,1.8,2,26);N2=fbm(seed+1,m,1.5,5,70);Xw=X+.16*N1*v;w=(.62*np.sin(np.clip(v*1.05+.10,0,1)*math.pi)**.75)*(1-v*.55);I=ss(1.1,.15,np.abs(Xw)/np.maximum(w,.02))*(1.25-v*.9)-.22*v
    I=np.clip(I,0,None);I*=np.clip(1+.5*N2*ss(.05,.6,v),0,2);I*=ss(0,.12,v)*ss(1,.8,v);A=np.clip(1-np.exp(-I*2.3),0,1);return dn(np.stack([A,np.clip(.22+I*.8,0,1),ss(.55,1.25,I)],-1))
def fireball(seed,n=256):
    p=puff(seed,n,rad=.86,rough=.34,dens=14.);X,Y=grid(n);R=np.hypot(X,Y);N=fbm(seed+9,n,1.5,3,50);A=p[...,0];t=p[...,1];heat=np.clip(.95-R*1.05+.26*N+(t-.5)*.7,0,1);return np.stack([A,np.clip(.25+.9*t*(.4+heat),0,1),heat**1.4*A],-1)
def mist(seed,n=256):
    p=puff(seed,n,rad=.62,rough=.42,dens=6.);r=np.random.RandomState(seed);im=Image.new('L',(n*2,n*2),0);d=ImageDraw.Draw(im)
    for k in range(70):
        a=r.rand()*6.28;q=(.25+.68*r.rand()**.8)*n;s=1.5+r.rand()**3*9;x,y=n+math.cos(a)*q,n+math.sin(a)*q;l=s*(1+r.rand()*1.8);dx,dy=math.cos(a)*l,math.sin(a)*l;[d.ellipse([x+dx*q_-s*.5*(1-q_*.6),y+dy*q_-s*.5*(1-q_*.6),x+dx*q_+s*.5*(1-q_*.6),y+dy*q_+s*.5*(1-q_*.6)],fill=int(150+105*r.rand())) for q_ in (0,.2,.4,.6,.8,1)]
    D=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(float)/255;A=np.clip(p[...,0]*.8+D,0,1);return np.stack([A,np.clip(p[...,1]*.8+.2*D,0,1),A*0],-1)
def ring(seed,n=256):
    X,Y=grid(n);R=np.hypot(X,Y);N=fbm(seed,n,1.5,3,40);I=np.exp(-((R-.8)/.05)**2)*(.7+.3*N)+.35*np.exp(-((R-.68)/.12)**2);I*=ss(1,.93,R);return np.stack([np.clip(I,0,1),I*0+1,I*.3],-1)
def glow(n=128):
    X,Y=grid(n);R=np.hypot(X,Y);I=np.clip((np.exp(-(R/.36)**2)-np.exp(-(1/.36)**2)),0,1);return np.stack([I,I*0+1,I**3],-1)
def streak(w=256,h=32):
    u=(np.arange(w)+.5)/w;v=(np.arange(h)+.5)/h*2-1;U,V=np.meshgrid(u,v);W=.75*np.sqrt(np.clip(U,0,1))+.08;I=np.exp(-(V/W)**2*3.2)*ss(0,.55,U)*ss(1,.94,U);return np.stack([np.clip(I*1.15,0,1),I*0+1,I**2],-1)
def hole(kind,seed,n=128):
    # everything lies within .7 of the half size: the square is cut there, so that it may be turned
    M=4;m=n*M;c=(np.arange(m)+.5)/m*2-1;X,Y=np.meshgrid(c,c);R=np.hypot(X,Y);T=np.arctan2(Y,X);r=np.random.RandomState(seed);lt=lambda h:(lambda gy,gx:np.clip(-(gx*.5+gy*.86)*1.,-1,1))(*np.gradient(h,c,c))
    out=lambda A,t:np.stack([A.reshape(n,M,n,M).mean((1,3)),(np.clip(t,0,1)*A).reshape(n,M,n,M).mean((1,3))/np.maximum(A.reshape(n,M,n,M).mean((1,3)),1e-3),np.zeros((n,n))],-1)
    def poly(k,r0,dr,sd):   # broken edge: corners at uneven places, straight between them
        q=np.random.RandomState(sd);an=np.sort((np.arange(k)+q.rand(k)*.75)/k*2*math.pi);ra=r0*(1-dr+2*dr*q.rand(k));t=np.mod(T,2*math.pi);e=np.zeros_like(R)+1e9
        for i in range(k):
            a0,a1=an[i],an[(i+1)%k]+(2*math.pi if i==k-1 else 0);p0=(math.cos(a0)*ra[i],math.sin(a0)*ra[i]);p1=(math.cos(a1)*ra[(i+1)%k],math.sin(a1)*ra[(i+1)%k]);tt=np.where(t<an[0],t+2*math.pi,t) if i==k-1 else t;k_=(tt>=a0)&(tt<a1);nx,ny=p1[1]-p0[1],p0[0]-p1[0];l=math.hypot(nx,ny);nx/=l;ny/=l;dd=nx*p0[0]+ny*p0[1];den=nx*np.cos(T)+ny*np.sin(T);e=np.where(k_,dd/np.where(np.abs(den)<1e-3,1e-3,den),e)
        return e
    N=fbm(seed,m//2,1.4,4,90).repeat(2,0).repeat(2,1) if m//2>=256 else fbm(seed,m,1.4,4,90)
    if kind=='stone':
        Q=fbm(seed+3,512,2.0,3,20).repeat(m//512,0).repeat(m//512,1) if m>=512 else fbm(seed+3,m,2.0,3,20);Q=gaussian_filter(Q,2.5)
        e1=poly(13,.36,.24,seed+1)+.022*Q;e2=poly(8,.235,.2,seed+2)+.018*Q;h=-.030*ss(e1+.01,e1-.05,R)-.050*ss(e2+.01,e2-.06,R)-.10*ss(.17,.08,R)+.0045*Q*ss(e1,e1-.03,R);L=np.clip(lt(gaussian_filter(h,1.6))*.85,-.8,.8);chip=ss(e1+.012,e1-.012,R);hol=ss(.128,.100,R+.012*N)
        cx=np.zeros_like(R)
        for k in range(5):
            a=r.rand()*6.28;w=.05*np.sin(R*22+r.rand()*6)*r.rand();d=np.abs((T-a-w+math.pi)%(2*math.pi)-math.pi)*R;l=.48+.2*r.rand();cx=np.maximum(cx,np.exp(-(d/.0085)**2)*ss(l,l-.2,R)*ss(.1,.2,R))
        for k in range(9):  # small flakes beside the hole
            a=r.rand()*6.28;q=.44+.2*r.rand();s_=.012+.022*r.rand();chip=np.maximum(chip,ss(s_+.008,s_-.008,np.hypot((X-math.cos(a)*q)*(1+r.rand()),Y-math.sin(a)*q)))
        t=(.80+.50*L+.035*Q)*(1-.93*hol)*(1-.75*cx);A=np.clip(chip*.9+cx*.8+hol,0,1)
    elif kind=='metal':
        h=.10*np.exp(-((R-.20)/.05)**2)-.22*ss(.17,.10,R)-.05*np.exp(-(R/.36)**2);L=lt(h);hol=ss(.150,.128,R+.006*N);bare=ss(.255,.225,R+.012*N);dent=ss(.52,.24,R);t=np.where(bare>.02,(.74+.55*L)*bare+(.38+.6*L)*(1-bare),.42+.75*L)*(1-.95*hol);A=np.clip(bare+dent*np.clip(np.abs(L)*1.5,0,.62),0,1)
    else:
        hol=ss(.165,.13,np.hypot(X*1.12,Y*.95)+.012*N);t=np.zeros_like(R)+.3;A=np.zeros_like(R)
        for k in range(17):  # splinters along the grain
            x=(r.rand()-.5)*.44;l=(.62-abs(x)*1.1)*(.45+.55*r.rand());y0=-l*(.4+.6*r.rand());y1=l*(.4+.6*r.rand());w=.012+.022*r.rand();u=np.clip((Y-y0)/(y1-y0),0,1);wd=w*np.sin(np.clip(u,0,1)*math.pi)**.6;xx=x+(.05*x/.22)*np.abs(Y)*r.rand();q=ss(wd+.006,wd-.006,np.abs(X-xx))*(Y>y0)*(Y<y1);sh=.70+.42*np.clip((xx-X)/np.maximum(wd,.004),-1,1)*.5+.18*(r.rand()-.5);t=np.where(q>.4,sh,t);A=np.maximum(A,q*.95)
        rim=ss(.215,.17,np.hypot(X*1.12,Y*.95)+.02*N);A=np.maximum(A,rim*.9);t=np.where(rim>.5,np.minimum(t,.5),t)*(1-.95*hol);A=np.maximum(A,hol)
    return out(A,t)
def scorch(seed,n=256):
    X,Y=grid(n);R=np.hypot(X,Y);T=np.arctan2(Y,X);r=np.random.RandomState(seed);ry=sum(np.cos(T*k+r.rand()*6.28)*a for k,a in ((5,.3),(9,.3),(14,.25),(23,.2),(37,.12)));N=fbm(seed,n,1.5,3,60);A=ss(.98,.12,R+.13*ry*ss(.1,.8,R)+.07*N);return np.stack([np.clip(A*.95,0,1),np.clip(.05+.10*N*.5+.25*ss(.3,.9,R),0,1),A*0],-1)
def splat(seed,n=256):
    m=n*2;im=Image.new('L',(m,m),0);d=ImageDraw.Draw(im);r=np.random.RandomState(seed);c=m/2
    for k in range(16):
        a=r.rand()*6.28;q=r.rand()*.16*m;s=(.05+.09*r.rand())*m;x,y=c+math.cos(a)*q,c+math.sin(a)*q;d.ellipse([x-s,y-s*.9,x+s,y+s*.9],fill=255)
    for k in range(60):
        a=r.rand()*6.28;q=(.18+.29*r.rand()**.8)*m;s=(.003+.017*r.rand()**2.6)*m;x,y=c+math.cos(a)*q,c+math.sin(a)*q;l=s*(1+3*r.rand());[d.ellipse([x+math.cos(a)*l*q_-s*(1-q_*.7),y+math.sin(a)*l*q_-s*(1-q_*.7),x+math.cos(a)*l*q_+s*(1-q_*.7),y+math.sin(a)*l*q_+s*(1-q_*.7)],fill=255) for q_ in np.linspace(0,1,9)]
        if r.rand()<.12: d.line([(c+math.cos(a)*.1*m,c+math.sin(a)*.1*m),(x,y)],fill=255,width=int(max(2,s*.7)))
    A=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(float)/255;A=ss(.35,.65,gaussian_filter(A,1.3));e=gaussian_filter(A,5);t=.55+.5*(A-e)+.06*fbm(seed,n,1.5,4,50);return np.stack([A,np.clip(t,0,1),A*0],-1)
A=np.zeros((1024,1024,3))
def put(x,y,c): h,w=c.shape[:2];A[y:y+h,x:x+w]=c
for k in range(4): put(k*256,0,puff(100+k*7))
put(0,256,star(3,rays=5));put(256,256,star(8,rays=6));put(512,256,flameside(21));put(768,256,fire(31))
put(0,512,fire(47));put(256,512,fireball(61));put(512,512,mist(71));put(768,512,scorch(81))
put(0,768,splat(91));put(256,768,splat(97));put(512,768,ring(5));put(768,768,hole('stone',11));put(896,768,hole('metal',13));put(768,896,hole('wood',15));put(896,896,glow())
B=np.clip(A*255,0,255).astype(np.uint8);sk=(np.clip(streak(),0,1)*255).astype(np.uint8)
# the streak shares the free strip under the ring cell: ring uses 256x224
B[768+224:768+256,512:768]=sk
Image.fromarray(B).save('txn/fx.jpg',quality=93,subsampling=0)
import os;print(os.path.getsize('txn/fx.jpg')//1024,'KB')
# preview over a mid grey, smoke tinted, fire additive
pv=np.zeros((1024,1024,3))+np.array([.42,.45,.5]);a=A[...,0:1];tone=A[...,1:2];heat=A[...,2:3];col=np.zeros_like(A)+.8*tone;fr=np.zeros((1024,1024,1));fr[256:512]=1;fr[512:768,:512]=1;fr[896:,896:]=1
fc=np.array([1,.45,.12])*(.35+.65*tone)+heat*np.array([.5,.55,.4]);bl=np.zeros((1024,1024,1));bl[512:768,512:768]=1;bl[768:,:512]=1
out=pv*(1-a*(1-fr))+a*np.where(fr>0,fc,np.where(bl>0,np.array([.5,.03,.03])*tone*1.5,col));Image.fromarray(np.clip(out*255,0,255).astype(np.uint8)).save('qk_fx.jpg',quality=88)
