"""surfaces of the mountain base and the ruins: snow, rock, white brick"""
from tn import *
from tx1 import stones
def snow(s=510):
    """packed snow: soft drifts, trodden places, crumbs"""
    a=nz(s,1.5,6,1.8);b=nz(s+1,4,26,1.5,ax=(.8,1.6));c=nz(s+2,30,160,.9);d=nz(s+3,150,500,.3)
    e,i,o,m=vor((26,26),s+4,.95);r=rng(s+5);on=(r.random(m)<.34)[i]*ss(-.1,1.1,nz(s+6,1.5,7,1.4));dx,dy=nz(s+7,8,60,1.1)*3,nz(s+8,8,60,1.1)*3;q=np.hypot(o[...,0]*.62,o[...,1])/15.;st=warp(ss(1.,.62,q)*on,dx,dy)
    lump=ss(1.1,2.2,nz(s+9,40,130,.7));h=.55+.10*a+.09*b+.035*c+.015*d-.20*st+.10*lump+.07*warp(np.exp(-((q-1.08)/.16)**2)*on,dx,dy)
    L=.86+.018*a+.022*b+.016*c+.012*d-.055*st+.02*lump;sh=blur(h,6)-h;rgb=mix([.985,1.,1.02],[.90,.955,1.045],ss(-.03,.07,sh))*L[...,None]
    g=ss(.8,2.3,nz(s+10,3,40,1.2)+.5*a);rgb=mix(rgb,rgb*np.array([.86,.83,.79]),g*.38);sp=rng(s+11).random((N,N));rgb=rgb+(sp>.9975)[...,None]*.10-(sp<.0012)[...,None]*.25;return rgb*cav(h,7,.5)[...,None],h
def rock(s=530):
    """grey rock: slanted layers, facets, cracks"""
    y,x=np.mgrid[0:N,0:N]/N;dx,dy=nz(s,1.5,10,1.6)*42,nz(s+1,1.5,10,1.6)*42;h=np.zeros((N,N));T=np.zeros((N,N))
    for k,(cl,w,asp) in enumerate((((5,3),1.,(1,1.7)),((11,7),.5,(1,1.6)),((24,16),.24,(1,1.5)))):
        e,i,o,m=vor(cl,s+3+k,.95,asp=asp);r=rng(s+13+k);v=r.random(m)[i];tl=(r.random((m,2))-.5)[i];p=N/cl[0];f=(tl[...,0]*o[...,0]*1.2+tl[...,1]*o[...,1]*1.9)/p*1.5+v*.8+.35*(1-np.exp(-e/(p*.10)));f=warp(f,dx/(k+1),dy/(k+1));h+=w*f;T+=w*warp(v,dx/(k+1),dy/(k+1))
    st=np.sin((y*2*np.pi*7)+nz(s+20,1.5,7,1.6)*2.1+x*2*np.pi*1);h+=.16*st+.10*nz(s+21,14,90,1.1)+.05*nz(s+22,90,420,.5);cr=cracks(s+23,(5,4),2.2,.52,60);cr2=cracks(s+27,(12,9),1.3,.45,34);h-=.55*cr+.25*cr2
    h=(h-h.mean())/h.std();T=(T-T.min())/(T.max()-T.min());rgb=ramp(T*.8+.1*nz(s+30,3,40,1.2)+.1,[(0,'4a4d50'),(.3,'63666a'),(.55,'7a7b7c'),(.75,'6d6a66'),(1,'918f8b')])*(1+.05*nz(s+31,60,420,.5)+.045*st)[...,None]
    rgb*=(1-.42*cr-.25*cr2)[...,None];li=ss(1.2,2.2,nz(s+32,5,70,1.1)+.3*h);rgb=mix(rgb,col('a3a391')*(1+.06*nz(s+33,60,300,.5))[...,None],li*.35);we=ss(.4,1.9,nz(s+34,2,40,1.2,ax=(.5,4)));rgb=mix(rgb,rgb*np.array([.72,.73,.77]),we*.45);return rgb*1.06*cav(h*.12,9,1.3)[...,None],h
def brickw(s=550):
    """white silicate brick, a few red ones"""
    E,ID,U,V,W,H,m=blocks(24,s,2.0,2.5,.03,widths=8);E=rrect(U,V,W,H,2.6);rgb,h,k=stones(E,ID,m,s,[(0,'b3aca0'),(.3,'c6c0b4'),(.6,'d1ccc1'),(.8,'bdb5a8'),(.95,'d9d4ca'),(1,'a89f92')],'8f8b84',2.4,5,2.2,.07,.12,.5,.25)
    so=ss(.3,2.,nz(s+7,2,40,1.2,ax=(.6,3.4)));rgb=mix(rgb,rgb*np.array([.72,.71,.70]),so*.55);g=ss(1.2,2.4,nz(s+8,3,60,1.2));rgb=mix(rgb,rgb*np.array([.62,.61,.60]),g*.4);return rgb*cav(h,5,.8)[...,None],h
