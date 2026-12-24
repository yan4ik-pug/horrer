# the picture of the first screen: agents and the street are drawn apart by the game and put together here: python3 bt/key.py
import numpy as np
from PIL import Image,ImageFilter
import sys
Q='/tmp/claude-0/s/820588600785/scratchpad/qk/';OUT=sys.argv[2] if len(sys.argv)>2 else '/home/user/horrer/d/';GRP=sys.argv[1] if len(sys.argv)>1 else 'ka'
f=lambda n:np.asarray(Image.open(Q+n).convert('RGB')).astype(np.float32)/255
rng=np.random.default_rng(5)
K,W=f(GRP+'_0_k.png'),f(GRP+'_0_w.png')
A=np.clip(1-(W-K).mean(2),0,1);C=K
ys,xs=np.where(A>.5);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();print('group',x0,x1,y0,y1)
m=12;y0=max(0,y0-m);x0=max(0,x0-m);A=A[y0:y1+m,x0:x1+m];C=C[y0:y1+m,x0:x1+m]
bl=lambda a,r:np.asarray(Image.fromarray((a*255).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
lum=lambda a:(a*[.3,.59,.11]).sum(-1)
def ramp(l,P):
    t=np.array([p[0] for p in P]);c=np.array([p[1] for p in P],float)/255
    return np.stack([np.interp(l,t,c[:,i]) for i in range(3)],-1)
def make(bg,w,h,gh,gy,cx,name,q,sun,dark,lg):
    B=Image.open(Q+bg).convert('RGB');s=max(w/B.width,h/B.height);B=B.resize((round(B.width*s),round(B.height*s)),Image.LANCZOS);ox,oy=(B.width-w)//2,(B.height-h)//2;B=B.crop((ox,oy,ox+w,oy+h)).filter(ImageFilter.GaussianBlur(w/420))
    b=np.asarray(B).astype(np.float32)/255;l=lum(b)
    g=ramp(l,[(0,(8,10,14)),(.3,(46,33,30)),(.55,(132,74,38)),(.78,(226,142,66)),(1,(255,214,150))])
    b=b*.25*np.array([1.05,.8,.62])+g*.72
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);sx,sy=sun[0]*w,sun[1]*h;d=np.hypot(xx-sx,(yy-sy)*1.05)/h
    b+=np.exp(-(d/.34)**2)[...,None]*np.array([1.,.62,.28])*.5+np.exp(-(d/.8)**1.6)[...,None]*np.array([.9,.42,.14])*.2
    # haze at the ground line
    # the group
    k=gh/A.shape[0];gw=round(A.shape[1]*k);a=np.asarray(Image.fromarray((A*255).astype(np.uint8)).resize((gw,gh),Image.LANCZOS)).astype(np.float32)/255;c=np.asarray(Image.fromarray((C*255).astype(np.uint8)).resize((gw,gh),Image.LANCZOS)).astype(np.float32)/255
    c=(c/np.maximum(a[...,None],.04)).clip(0,1);a=np.clip((a-.12)/.8,0,1)
    X=round(cx*w-gw/2);Y=round(gy*h)
    fa=np.zeros((h,w),np.float32);fc=np.zeros((h,w,3),np.float32);ya,yb=max(0,Y),min(h,Y+gh);xa,xb=max(0,X),min(w,X+gw)
    fa[ya:yb,xa:xb]=a[ya-Y:yb-Y,xa-X:xb-X];fc[ya:yb,xa:xb]=c[ya-Y:yb-Y,xa-X:xb-X]
    # light from behind: the inner edge of the figures glows, their faces stay darker
    r=max(1.2,h/330);ed=np.clip(fa-bl(fa,r),0,1)*2.3;ed=np.clip(ed+np.clip(fa-bl(fa,r*4),0,1)*.35,0,1)*fa*np.exp(-(d/.7)**2)
    fc=fc**1.12*np.array([.92,.9,.92])*.9;fc=(fc-.5)*1.12+.5;fc=fc.clip(0,1)
    fc=1-(1-fc)*(1-(ed**1.15)[...,None]*np.array([1.,.66,.34])*.8)
    im=b*(1-fa[...,None])+fc*fa[...,None]
    # bloom over everything, dust in the light
    im+=bl(np.clip(im-.72,0,1),h/22)*.5
    for i in range(90 if w>h else 110):
        px,py=rng.random()*w,rng.random()**.8*h*.82;rr=(rng.random()**3*3.2+.7)*h/640;al=rng.random()*.5*np.exp(-(np.hypot(px-sx,py-sy)/h/.8)**2)
        x_a,x_b,y_a,y_b=[int(v) for v in(max(0,px-rr*3),min(w,px+rr*3+1),max(0,py-rr*3),min(h,py+rr*3+1))]
        if x_b<=x_a or y_b<=y_a: continue
        im[y_a:y_b,x_a:x_b]+=np.exp(-(((xx[y_a:y_b,x_a:x_b]-px)**2+(yy[y_a:y_b,x_a:x_b]-py)**2)/rr**2))[...,None]*np.array([1.,.72,.4])*al
    # dark foot for the words, dark corners
    t=np.clip((yy/h-dark[0])/(dark[1]-dark[0]),0,1);t=t*t*(3-2*t);im=im*(1-t[...,None]*.93)+np.array([.028,.034,.045])*t[...,None]*.9
    v=np.clip(np.hypot((xx/w-.5)*1.02,(yy/h-.45)*.86)*1.5-.42,0,1)**1.4;im*=(1-v*.72)[...,None]
    im+=rng.normal(0,.006,(h,w,1))
    o=Image.fromarray((im.clip(0,1)*255).astype(np.uint8));o.save(OUT+name,quality=q,optimize=True,progressive=True,subsampling=2);import os;print(name,o.size,os.path.getsize(OUT+name));return o
import os;os.makedirs(OUT,exist_ok=True)
a=make('kl_0_bg.png',1280,640,900,.045,.5,'k.jpg',78,(.5,.34),(.44,.93),0)
b=make('kp_0_bg.png',720,1280,840,.17,.5,'kp.jpg',76,(.5,.33),(.50,.80),0)
o=Image.new('RGB',(1280+360,640));o.paste(a,(0,0));o.paste(b.resize((360,640)),(1280,0));o.save(Q+'_x'+GRP+'.jpg',quality=90)
