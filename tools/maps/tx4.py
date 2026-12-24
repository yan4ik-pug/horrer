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
    """grey cliff: layers of stone that lie one on another, broken across, with ledges and small faces"""
    wx,wy=nz(s,1,9,1.9)*16,nz(s+1,1,7,2.0)*30;h=np.zeros((N,N));T=np.zeros((N,N));V=np.zeros((N,N))
    for k,(cl,w,asp,a) in enumerate((((6,3),1.,(1,1.25),.9),((13,8),.55,(1,1.2),1.),((27,19),.27,(1,1.2),1.),((58,46),.11,(1,1.1),1.))):
        e,i,o,m=vor(cl,s+3+k,1.,asp=asp);r=rng(s+13+k);v=r.random(m)[i];p=N/cl[0];tx=(r.normal(size=m)*.55)[i];ty=(-.35-.75*r.random(m))[i];q=1/(k*.6+1);f=(tx*o[...,0]+ty*o[...,1])/p*a+v*.85;f=warp(f,wx*q+nz(s+50+k,9,90,1.3)*2.2,wy*q+nz(s+60+k,9,90,1.3)*2.2);h+=w*f;T+=w*warp(v,wx*q,wy*q)
        g=warp(np.exp(-(np.maximum(e,0)/(p*.03+1.))**2),wx*q+nz(s+50+k,9,90,1.3)*2.2,wy*q+nz(s+60+k,9,90,1.3)*2.2);V+=w*g*ss(-.6,1.3,nz(s+70+k,2,9,1.2))
    fi=nz(s+21,12,120,1.15);fg=nz(s+22,120,500,.35);st=warp(nz(s+23,3,120,1.1,ax=(3.2,.55)),wx*.6,wy*.9);h=h+.085*fi+.03*fg+.085*st-.11*V;hn=(h-h.mean())/h.std();T=(T-T.min())/(T.max()-T.min());gy=np.roll(h,3,0)-np.roll(h,-3,0);up=np.clip(gy*2.4,-1,1)
    rgb=ramp(np.clip(.5+(T-.5)*.62+.05*nz(s+30,2,30,1.3)+.035*st+.05*hn,0,1),[(0,'4f5257'),(.3,'686b70'),(.5,'7b7d81'),(.72,'8b8a88'),(1,'a3a19d')])*(1+.05*fg+.06*fi)[...,None]
    dr=h-blur(h,7);rgb=rgb*(1+np.clip(dr*.75,-.30,.24)+.15*up)[...,None];rgb*=(1-.22*np.clip(V,0,1))[...,None]
    we=ss(.3,2.,nz(s+34,2,40,1.2,ax=(.4,4)));rgb=mix(rgb,rgb*np.array([.72,.73,.77]),we*.45);ru=ss(.9,2.2,nz(s+35,2,40,1.2));rgb=mix(rgb,rgb*np.array([1.08,.98,.84]),ru*.5)
    li=ss(1.3,2.3,nz(s+32,5,70,1.1)+.35*hn);rgb=mix(rgb,col('a5a596')*(1+.06*fg)[...,None],li*.26);return rgb*cav(h,8,.75)[...,None],h
def brickw(s=550):
    """white silicate brick, a few red ones"""
    E,ID,U,V,W,H,m=blocks(24,s,2.0,2.5,.03,widths=8);E=rrect(U,V,W,H,2.6);rgb,h,k=stones(E,ID,m,s,[(0,'b3aca0'),(.3,'c6c0b4'),(.6,'d1ccc1'),(.8,'bdb5a8'),(.95,'d9d4ca'),(1,'a89f92')],'8f8b84',2.4,5,2.2,.07,.12,.5,.25)
    so=ss(.3,2.,nz(s+7,2,40,1.2,ax=(.6,3.4)));rgb=mix(rgb,rgb*np.array([.72,.71,.70]),so*.55);g=ss(1.2,2.4,nz(s+8,3,60,1.2));rgb=mix(rgb,rgb*np.array([.62,.61,.60]),g*.4);return rgb*cav(h,5,.8)[...,None],h
