"""Очі, повіки, вії, вуха"""
import numpy as np
from head import *
def eye_tex(S=256,iris=(92,120,132),seed=0):
    r=np.random.default_rng(seed);v,u=np.mgrid[0:S,0:S];x=(u+.5)/S*2-1;y=(v+.5)/S*2-1;R=np.hypot(x,y);a=np.arctan2(y,x);c=np.ones((S,S,3))*np.array([204,193,184.]);n=gf(r.normal(size=(S,S)),3);n/=n.std();c+=n[...,None]*[2,3,3];c=c*(1-.55*ss(.42,.95,R))[...,None]*[1,.985,.97]
    for _ in range(26):
        A=r.uniform(0,6.28);w=np.abs(((a-A+.10*np.sin(R*14+A*5)+np.pi)%(2*np.pi))-np.pi)*R;k=G(w,.008)*ss(.42,.9,R)*.35;c=c*(1-k[...,None])+np.array([176,70,60])*k[...,None]
    Ri=.425;fib=np.zeros((S,S))
    for k in range(5):fib+=np.sin(a*(17+k*13)+r.uniform(0,6)+R*r.uniform(-9,9))*r.uniform(.4,1)
    ic=np.array(iris,float)[None,None]*.72*(1+.13*fib/1.6+.45*G(R-.23,.07))[...,None]*(1-.62*ss(.35,.425,R))[...,None];ic=ic*(1-.25*G(R-.15,.02))[...,None];k=ss(Ri+.022,Ri-.018,R)[...,None];c=c*(1-k)+ic*k;k=ss(.175,.155,R)[...,None];c=c*(1-k)+9*k;c=c*(1-.62*ss(-.05,-.34,y))[...,None];gl=ss(.062,.040,np.hypot(x+.13,y+.13))[...,None];c=c*(1-gl)+235*gl;return np.clip(c,0,255)
def eyeballs(F,uvr):
    """дві півкулі; uvr=(x,y,w,h) у атласі"""
    M=[];ex,ey,ez=F.ec;R=F.eR
    for s in(1,-1):
        P=[];T=[];I=[];n,k=16,7
        for j in range(k+1):
            a=1.35*j/k
            for i in range(n):
                b=2*np.pi*i/n;d=np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)]);cor=.0008*max(0,1-(a/.42)**2);P.append(np.array([s*ex,ey,ez])+d*(R+cor));q=a/1.35*.97;T.append((uvr[0]+uvr[2]*(.5+.5*q*np.cos(b)),uvr[1]+uvr[3]*(.5-.5*q*np.sin(b))))
        for j in range(k):
            for i in range(n):a,b=j*n+i,j*n+(i+1)%n;c,e=a+n,b+n;I+=[(a,c,e),(a,e,b)]
        P=np.array(P);M.append(dict(p=P,n=(P-[s*ex,ey,ez])/R,uv=np.array(T),i=np.array(I)))
    return M
def ears(F,uvf):
    """вухо: рельєфний диск"""
    M=[];nr,na=11,30
    for s in(1,-1):
        P=[];I=[]
        for j in range(nr+1):
            r=j/nr
            for i in range(na):
                a=2*np.pi*i/na;c,q=np.cos(a),np.sin(a);  # c: назад, q: вгору
                w=.0175*(1+.10*q) if q>0 else .0175*(1-.42*(-q)**1.2);h=.0310 if q>0 else .0300;X=c*w*r+(-.0035*max(0,-q)*r);Y=q*h*r
                back=ss(-.55,-.1,c) if q<.75 else 1;hel=.0052*G(r-.90,.085)*back;ah=.0042*G(r-.60,.10)*ss(-.2,.35,c)*ss(-.85,-.3,q);con=-.0065*G(np.hypot(r*c+.12,r*q*1.1+.12),.38);tr=.0038*G(np.hypot(r*c+.78,r*q+.10),.17);lob=.0028*G(np.hypot(r*c+.1,r*q+.82),.2);edge=-.0045*ss(.93,1,r)*back
                P.append((X,Y,hel+ah+con+tr+lob+edge+.0035*r*max(0,c)))
        for j in range(nr):
            for i in range(na):a,b=j*na+i,j*na+(i+1)%na;c,e=a+na,b+na;I+=[(a,c,e),(a,e,b)]
        P=np.array(P);y=1.6805+F.eyey*.5
        # осі: назад(-z) з відведенням, вгору, назовні
        t=.42;bk=np.array([s*np.sin(t),0,-np.cos(t)]);ou=np.array([s*np.cos(t),0,np.sin(t)]);up=np.array([0,1,0.])+bk*.16;xw=float(np.linalg.norm(F.pos(np.array([np.pi/2]),np.array([y]))[0][0,[0]]));Q=np.array([s*(xw+.0035),y,-.012])+P[:,:1]*bk+P[:,1:2]*up+P[:,2:]*ou
        I=np.array(I);I=I if s<0 else I[:,::-1];uv=np.stack([uvf[0]+uvf[2]*(th2u(np.full(len(P),s*1.45))+P[:,0]*1.2),uvf[1]+uvf[3]*(Y1-Q[:,1])/(Y1-Y0)],-1);M.append(dict(p=Q,uv=uv,i=I,relief=P))
    return M
