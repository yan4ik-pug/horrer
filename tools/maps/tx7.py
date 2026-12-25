"""surfaces of the mountain fortress"""
from tn import *
from tx1 import stones
import tx2
from PIL import Image,ImageDraw
def _lichen(rgb,h,k,s,c0='b9b08a',c1='c79a4a',a=.5):
    li=ss(1.15,1.75,nz(s,7,120,1.05))*k;rgb=mix(rgb,mix(col(c0),col(c1),ss(.2,1.4,nz(s+1,3,24,1.2)))*(1+.08*nz(s+2,60,400,.4))[...,None],li*a);return rgb,h+.03*li
def castle(s=810):
    """castle wall: hewn blocks of grey limestone in uneven courses, light mortar with small stones, runs of rain"""
    E,ID,U,V,W,H,m=blocks(10,s,.75,1.75,.30);E=rrect(U,V,W,H,10.);w1,w2=nz(s+31,3,24,1.3)*3.4,nz(s+32,3,24,1.3)*3.4;E=warp(E,w1,w2)
    rgb,h,k=stones(E,ID,m,s,[(0,'77736a'),(.2,'8b867a'),(.45,'9f998a'),(.65,'aca492'),(.8,'938c7e'),(.93,'b9ae97'),(1,'a08d74')],'877d69',5,17,3.2,.10,.20,.9,.62);rgb*=(1-.26*np.exp(-((E-3.6)/3.)**2))[...,None]
    # chips of the hammer, holes, cracks
    t=nz(s+41,24,140,.7,ax=(1.2,.8));h+=.045*t*k;rgb*=(1+.05*t*k)[...,None];pit=ss(1.6,2.5,nz(s+9,60,280,.5))*k;h-=.15*pit;rgb*=(1-.30*pit)[...,None];cr=cracks(s+3,(4,4),1.3,.28,26)*k;h-=.3*cr;rgb*=(1-.42*cr)[...,None]
    # small stones pressed into the joints
    e,i,o,n=vor((70,70),s+5,.95);j=(1-k)*ss(-.3,1.,nz(s+6,4,30,1.2));g=ss(2.,5.,e)*j;r=rng(s+7);h=h+.26*g;rgb=mix(rgb,ramp(r.random(n)[i],[(0,'77736a'),(1,'a59c88')])*np.ones(3),g*.85)
    run=ss(.2,1.8,nz(s+11,2,60,1.15,ax=(.55,4.5)));rgb=mix(rgb,rgb*np.array([.55,.56,.55]),run*.36);wm=ss(.5,2.,nz(s+13,1.5,10,1.3));rgb=mix(rgb,rgb*np.array([1.06,.99,.88]),wm*.7)
    rgb,h=_lichen(rgb,h,k,s+20);rgb=rgb*cav(h,10,.85)[...,None];return rgb*(np.array([.5722,.5407,.4716])/rgb.mean((0,1))),h
def cobble(s=830):
    """round-headed stones of a street, earth and grass between them"""
    E,ID,U,V,W,H,m=blocks(17,s,.85,1.45,.16);E=rrect(U,V,W,H,19.);w1,w2=nz(s+31,2,14,1.4)*9,nz(s+32,2,14,1.4)*9;y,x=np.mgrid[0:N,0:N];Y,X=((y+w2).round().astype(int))%N,((x+w1).round().astype(int))%N;ID=ID[Y,X];E=warp(E,w1,w2)
    rgb,h,k=stones(E,ID,m,s,[(0,'66635d'),(.25,'7b776e'),(.5,'8c867a'),(.75,'757168'),(.9,'9b9282'),(1,'83705c')],'4c4232',7,15,3.4,.11,.16,1.0,.75)
    h=h+.10*k*(1-np.exp(-np.maximum(E,0)/16.));pol=ss(.4,.8,h)*k;rgb=mix(rgb,rgb*1.10+.012,pol*.5);jo=1-k;f=ss(.1,1.3,nz(s+15,1.5,9,1.3));g=ss(.45,.9,jo*(.35+.9*f)+.12*nz(s+16,60,400,.5))
    rgb=mix(rgb,mix(col('4c5a2c'),col('7d8648'),ss(-1,1,nz(s+17,60,500,.5))),g);h=h+.10*g;dr=ss(1.0,2.0,nz(s+18,2,18,1.3));rgb=mix(rgb,col('6e5b42')*(1+.08*nz(s+19,60,400,.4))[...,None],dr*.45);h=h*(1-.35*dr)+.35*dr*.42
    return rgb*cav(h,8,.9)[...,None],h
def rooft(s=850,n=10,m=14):
    """red clay tiles with round tails, some dark, some with moss; down the slope = down in the picture"""
    y,x=np.mgrid[0:N,0:N]/N;r=rng(s);q=y*m;i=np.floor(q).astype(int);v=q-i
    def cell(i,x):
        U=x*n+(i%2)*.5;j=np.floor(U).astype(int);return U-j-.5,(i%m)*n+(j%n)
    dl=(r.random(n*m)-.5)*.10;u,c0=cell(i,x);end=1-.36*(2*np.abs(u))**2.6+dl[c0];low=v>end;u2,c1=cell(i+1,x);u=np.where(low,u2,u);c=np.where(low,c1,c0);v=np.where(low,v-1,v)
    e0=1-.36*(2*np.abs(u))**2.6+dl[c];gap=ss(.012,.05,.5-np.abs(u));lip=ss(.10,.0,e0-v)*(~low);tl=(r.random(n*m)-.5)*.10;h=.30+.36*(v+.4)+tl[c]*u*2-.10*(1-gap)-.10*lip+.05*(1-(2*u)**2)
    sh=np.where(low,ss(.16,0.,(v+1)-(1-.36*(2*np.abs(cell(i,x)[0]))**2.6+dl[c0])),0);cv=r.random(n*m);cw=r.random(n*m);a=nz(s+1,4,60,1.1);b=nz(s+2,40,400,.5)
    rgb=ramp(cv[c],[(0,'6e3527'),(.25,'8c4530'),(.5,'a2543a'),(.72,'94492f'),(.9,'b5684a'),(1,'5b3a30')])*(.92+.16*cw[c]+.06*a+.045*b)[...,None];rgb=mix(rgb,rgb*1.25+.02,lip*.35);rgb*=(1-.50*sh)[...,None]*(.66+.34*gap)[...,None]
    run=ss(.4,1.9,nz(s+4,3,120,1.0,ax=(.5,6)));rgb=mix(rgb,col('55493c')*np.ones(3),run*.30);mo=ss(.75,1.6,nz(s+5,3,40,1.2)+.8*sh);rgb=mix(rgb,mix(col('59602f'),col('8a8b50'),ss(-1,1,b)),mo*.62);h=h+.06*mo+.03*b
    li=ss(1.5,2.1,nz(s+6,14,160,.9));rgb=mix(rgb,col('c2b79a')*np.ones(3),li*.4);return rgb*cav(h,7,.8)[...,None],h
def oak(s=870):
    """dark old boards with iron nails"""
    rgb,h=tx2.wood(s,6);y=(rgb*[.3,.59,.11]).sum(-1,keepdims=True);rgb=mix(y*np.array([1.02,.96,.86]),rgb,.55)*np.array([.60,.54,.47])
    dk=ss(.3,1.8,nz(s+1,2,80,1.1,ax=(5,1.)));rgb*=(1-.28*dk)[...,None];P=N/6;yy,xx=np.mgrid[0:N,0:N]
    for q in range(6):
        for t in (.12,.62):
            for d in (.27,.73):
                cx,cy=(t+.07*((q*7)%5)/5)*N%N,(q+d)*P;r=np.hypot(((xx-cx+N/2)%N)-N/2,yy-cy);k=ss(11.,8.5,r);rgb=mix(rgb,col('3a3835')*(1.25-.03*r)[...,None],k);h=h*(1-k)+k*(.92-.002*r*r);rgb*=(1-.45*ss(16.,11.,r)*(1-k))[...,None]
    return rgb,h
