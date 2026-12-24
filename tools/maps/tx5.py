"""textures of the oasis: every function gives colour (sRGB) and height"""
from tn import *
from tx1 import stones
def _poly(u,v,n,ph=0.):
    """distance to the middle measured along the nearest side of a regular n-gon"""
    a=np.arctan2(v,u)-ph;k=2*np.pi/n;a=(a+k/2)%k-k/2;return np.hypot(u,v)*np.cos(a)
def _star8(u,v): return np.minimum(np.maximum(np.abs(u),np.abs(v)),(np.abs(u)+np.abs(v))/np.sqrt(2)) # eight points: two squares
def zel(s=610,n=4):
    """mosaic of cut tiles: stars and crosses, each piece on its own"""
    y,x=np.mgrid[0:N,0:N];p=N/n;u,v=(x%p)/p-.5,(y%p)/p-.5;ci,cj=(y//p).astype(int),(x//p).astype(int);r=rng(s)
    # big star in the middle of every cell, small ones at the corners, strips between
    st=_star8(u,v);uc,vc=((x+p/2)%p)/p-.5,((y+p/2)%p)/p-.5;sc=_star8(uc,vc);ic,jc=((y+p/2)//p).astype(int)%n,((x+p/2)//p).astype(int)%n
    pal=[col(c) for c in ('1f5f7e','2f8f92','e9e6da','23466e','c89a3e','54a7a2','173a52')];W=pal[2]
    ID=np.zeros((N,N),int);E=np.full((N,N),9.);rgb=np.ones((N,N,3))*W
    def piece(d,c,i,w=.0055):
        nonlocal rgb,ID,E
        m=ss(.004,-.004,d);rgb=mix(rgb,c,m);ID=np.where(d<0,i,ID);E=np.where(d<0,-d,np.minimum(E,np.abs(d)))
    base=np.arange(1,1+n*n).reshape(n,n)
    # field of small rhombs behind
    q=8;a,b=(u*q+v*q),(u*q-v*q);ra,rb=np.floor(a),np.floor(b);fa,fb=a-ra,b-rb;ed=np.minimum(np.minimum(fa,1-fa),np.minimum(fb,1-fb))/q*.7;chk=((ra+rb)%2==0);rgb=np.where(chk[...,None],pal[1],W);ID=(ra*31+rb*57+ci*7+cj*13).astype(int)%997+2000;E=ed.copy()
    piece(st-.395,W,3000);piece(st-.368,pal[0],0);ID=np.where(st<.368,3100+base[ci,cj],ID)
    # rays of the star
    th=np.arctan2(v,u);sec=np.floor((th+np.pi/8)/(np.pi/4)).astype(int)%8;R=np.hypot(u,v);al=np.abs((th+np.pi/8)%(np.pi/4)-np.pi/8)
    kite=np.maximum(R*np.cos(al)-.335,.0)+np.abs(R*np.sin(al))-.052*ss(.36,.20,R)*1.4+np.maximum(.15-R,0)*3;piece(np.where(R<.36,kite,1.),pal[5],0);ID=np.where((kite<0)&(R<.36),3300+sec*17+base[ci,cj],ID)
    piece(st-.165,W,3500);piece(st-.145,pal[4],3600);piece(st-.105,pal[3],3700);piece(R-.042,W,3800)
    piece(sc-.165,W,3900);piece(sc-.142,pal[3],4000);piece(sc-.088,pal[4],4100);piece(np.hypot(uc,vc)-.036,W,4200)
    e=E*p;g=nz(s+1,12,140,1.)*.35;k=ss(.5,2.2,e+g);cv=r.random(8192);t=(cv[(ID*7919+ci*131+cj*17)%8192]-.5);a=nz(s+2,2,40,1.2);b=nz(s+3,40,300,.6);chip=ss(1.55,1.85,nz(s+4,8,90,1.1)+1.1*np.exp(-e/5.)*(cv[(ID*104729)%8192]<.30))
    rgb=rgb*(.95+.16*t+.035*a+.02*b)[...,None];rgb=mix(rgb,col('b9a98c')*(1+.06*b)[...,None],chip);rgb=mix(col('8c8472')*np.ones(3),rgb,k);rgb*=(1-.10*ss(.4,1.9,nz(s+5,2,30,1.2)))[...,None]
    h=k*(.62+.10*t+.06*np.minimum(e/14,1)-.26*chip)+.10*(1-k);return rgb*cav(h,4,.45)[...,None],h
def carv(s=630):
    """panel of cut plaster: stems and leaves in deep relief between two mouldings"""
    y,x=np.mgrid[0:N,0:N]/N;n=4;u=(x*n)%1-.5;w_=.0;v=y
    def leaf(U,V,a,l,w): c,s_=np.cos(a),np.sin(a);p,q=U*c+V*s_,-U*s_+V*c;t=np.clip(p/l,0,1);return np.abs(q)-w*np.sin(np.pi*t**.75)*(1.)+np.maximum(-p,0)*4+np.maximum(p-l,0)*4
    d=np.full((N,N),1.);per=1/2.
    for k in range(2):
        V=(v*2)%1-.5;U=u if k==0 else ((x*n+.5)%1-.5);VV=V if k==0 else ((v*2+.5)%1-.5)
        R=np.hypot(U,VV);d=np.minimum(d,np.abs(R-.385)-.030)
        for a in np.arange(8)*np.pi/4: d=np.minimum(d,leaf(U,VV,a,.335,.052+.012*(int(round(a/np.pi*4))%2)))
        d=np.minimum(d,R-.062);d=np.maximum(d,-(np.abs(R-.034)-.008))
        for a in np.arange(4)*np.pi/2+np.pi/4: d=np.minimum(d,np.hypot(U-.47*np.cos(a),VV-.47*np.sin(a))-.045)
    e=ss(.012,-.030,d);ridge_=np.clip(-d/.05,0,1);a=nz(s,2,30,1.2);b=nz(s+1,30,300,.6);wear=ss(.7,1.7,nz(s+2,3,40,1.2));h=.12+.62*e+.16*ridge_**.7;h=h*(1-.35*wear)+.45*.35*wear+.03*b
    L=.60+.30*e+.03*a+.02*b;rgb=mix(col('d8c9a8'),col('f6efdf'),e)*(L/.86)[...,None];rgb=mix(rgb,rgb*np.array([.90,.84,.74]),ss(.2,1.8,nz(s+3,2,60,1.1,ax=(.6,4)))*.6);return rgb*cav(h,9,.95)[...,None],h
def roofg(s=650,n=12,m=8):
    """glazed round tiles, green"""
    y,x=np.mgrid[0:N,0:N]/N;r=rng(s);U=x*n;j=np.floor(U).astype(int);u=U-j-.5;up=np.abs(u)<.37;hump=np.where(up,np.cos(np.pi*u/.78),0.);val=np.where(up,0,np.cos(np.pi*(np.abs(u)-.5)/.26));Vv=(y*m-.13*hump+.10*val+1);i=np.floor(Vv).astype(int);v=Vv-i;cid=(i%m)*n+(j%n);cv=r.random(n*m);cw=r.random(n*m)
    h=np.where(up,.34+.50*hump,.30-.24*val)+.13*v;lip=ss(.93,.985,v);h=h-.20*lip
    a=nz(s+1,3,60,1.1);b=nz(s+2,40,300,.5);chip=ss(1.75,2.0,nz(s+3,10,90,1.1)+1.0*np.exp(-(1-v)*9)*(cv[cid]<.35))*(np.abs(u)<.34)
    c=ramp(cv[cid],[(0,'245c4a'),(.35,'2f7560'),(.65,'2a6c66'),(.9,'3f8a6c'),(1,'5f8f62')])*(.92+.16*cw[cid]+.05*a+.025*b)[...,None];c=c*np.where(up,.60+.52*hump,.62-.24*val)[...,None];run=ss(.3,1.9,nz(s+4,3,120,1.0,ax=(.5,6)));c=mix(c,col('6f7a58')*np.ones(3),run*.30);c=mix(c,col('a56e48')*(1+.06*b)[...,None],chip);c*=(1-.55*lip)[...,None];h=h-.08*chip;return c*cav(h,7,.8)[...,None],h
def grass(s=670):
    """short lawn with dry places"""
    r=rng(s);H=np.zeros((N,N));C=np.zeros((N,N,3));y,x=np.mgrid[0:N,0:N];a=nz(s+1,2,14,1.3);b=nz(s+2,10,90,1.0);dry=ss(.3,1.7,nz(s+3,2,12,1.3)*.8+.3*b);soil=mix(col('5e4c33'),col('7d6846'),ss(-1,1,b))*(1+.05*nz(s+4,60,400,.4))[...,None]
    # blades: many short strokes drawn in layers
    from PIL import Image,ImageDraw
    K=4;out=soil.copy();h=.12+.05*b
    for q in range(K):
        n=5200;L=9+15*r.random(n);A=r.random(n)*np.pi*2;X=r.random((n,2))*N;im=Image.new('F',(N*1,N*1),0.);idm=Image.new('I',(N,N),0);d=ImageDraw.Draw(idm)
        for k in range(n):
            dx,dy=np.cos(A[k])*L[k],np.sin(A[k])*L[k];px,py=-dy*.13,dx*.13
            for ox in (0,N,-N):
                for oy in (0,N,-N):
                    if -40<X[k,0]+ox<N+40 and -40<X[k,1]+oy<N+40: d.polygon([(X[k,0]+ox-px,X[k,1]+oy-py),(X[k,0]+ox+px,X[k,1]+oy+py),(X[k,0]+ox+dx,X[k,1]+oy+dy)],fill=k+1)
        I=np.asarray(idm);on=I>0;cv=r.random(n+1);cs=ramp(cv[I],[(0,'3f5a26'),(.3,'54712e'),(.6,'668338'),(.85,'7b9444'),(1,'93a052')]);dr=ramp(cv[I],[(0,'8a7a45'),(.5,'a8955a'),(1,'c2ad72')]);t=np.clip(dry*1.2+(cv[I]-.5)*.6,0,1);g=mix(cs,dr,ss(.45,.75,t))*(.62+.16*q)
        keep=on&(nz(s+20+q,4,40,1.)*.5+cv[I]*1.3>(-.10+.55*dry));out=np.where(keep[...,None],g,out);h=np.where(keep,.24+.16*q+.10*cv[I],h)
    h=blur(h,.8);return out*(1+.05*a)[...,None]*cav(h,5,.75)[...,None],h

def terra(s=690,n=10):
    """floor of hexagon clay tiles"""
    r=rng(s);m=12;y,x=np.mgrid[0:N,0:N]/N;P=[]
    for i in range(m):
        for j in range(n): P.append(((j+.5*(i%2)+.25)/n%1,(i+.5)/m))
    P=np.array(P);Q=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);ids=np.tile(np.arange(len(P)),9);S=np.array([1.,n/m*1.0*2/np.sqrt(3)*1.0]);t=cKDTree(Q*S);X=np.stack([(x.ravel()+.5/N),(y.ravel()+.5/N)],1)*S;d,k=t.query(X,k=2);a,b=Q[k[:,0]]*S,Q[k[:,1]]*S;v=b-a;l=np.linalg.norm(v,axis=1);E=((((a+b)/2-X)*v).sum(1)/l*N).reshape(N,N);ID=ids[k[:,0]].reshape(N,N)
    rgb,h,kk=stones(E,ID,len(P),s,[(0,'9a5236'),(.3,'b2643f'),(.6,'c07850'),(.85,'a85a3a'),(1,'cb8a60')],'8a7258',3.,9,2.6,.10,.10,.45,.6)
    gl=np.array([.0]);ins=(r.random(len(P))<.0)[ID];w=ss(-.2,1.5,nz(s+7,2,16,1.3));rgb=mix(rgb,rgb*np.array([1.06,1.03,1.0])+.02,w);return rgb*cav(h,5,.7)[...,None],h
