# the icon of the app: python3 bt/icon.py
import numpy as np
from PIL import Image,ImageFilter
Q='/tmp/claude-0/s/820588600785/scratchpad/qk/'
def cut(n):
    K,W=[np.asarray(Image.open(Q+n+'_'+m+'.png').convert('RGB')).astype(np.float32)/255 for m in 'kw'];A=np.clip(1-(W-K).mean(2),0,1);return K,A
def bl(a,r):
    if a.ndim==3: return np.stack([bl(a[...,i],r) for i in range(3)],-1)
    return np.asarray(Image.fromarray(a.astype(np.float32),'F').filter(ImageFilter.GaussianBlur(r))) if 0 else np.asarray(Image.fromarray((a.clip(0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
S=1024
def head(n,k,ox,oy):
    K,A=cut(n);w=round(K.shape[1]*k)
    c=np.asarray(Image.fromarray((K*255).astype(np.uint8)).resize((w,w),Image.LANCZOS)).astype(np.float32)/255;a=np.asarray(Image.fromarray((A*255).astype(np.uint8)).resize((w,w),Image.LANCZOS)).astype(np.float32)/255
    c=(c/np.maximum(a[...,None],.04)).clip(0,1);a=np.clip((a-.12)/.8,0,1)
    C=np.zeros((S,S,3),np.float32);F=np.zeros((S,S),np.float32);x0,y0=round(S/2-w/2+ox),round(S/2-w/2+oy)
    xa,xb,ya,yb=max(0,x0),min(S,x0+w),max(0,y0),min(S,y0+w);C[ya:yb,xa:xb]=c[ya-y0:yb-y0,xa-x0:xb-x0];F[ya:yb,xa:xb]=a[ya-y0:yb-y0,xa-x0:xb-x0];return C,F
yy,xx=np.mgrid[0:S,0:S].astype(np.float32)/S
def back(c0,c1,c2,cx=.5,cy=.42):
    d=np.hypot(xx-cx,(yy-cy));g=np.exp(-(d/.42)**2)[...,None];h=np.exp(-(d/.2)**2)[...,None]*.5;c0,c1,c2=[np.array(c,float)/255 for c in(c0,c1,c2)]
    b=c0*(1-g)+c1*g;b=b*(1-h)+c2*h
    a=np.arctan2(yy-cy,xx-cx);ray=(.5+.5*np.sin(a*14+.4))**3*np.clip(d*1.6,0,1)*np.exp(-(d/.6)**2);return b*(1+.22*ray[...,None])
def lit(C,F,rim,k=1.):
    C=C**1.18;C=((C-.42)*1.34+.42).clip(0,1);l=np.clip(1.12-1.05*np.abs(xx-.5)*1.5,.35,1.2)*np.clip(1.25-.75*yy,.3,1.2);C=C*l[...,None]
    e=np.clip(F-bl(F,5),0,1)*2.2+np.clip(F-bl(F,22),0,1)*.75;e=np.clip(e,0,1)*F*np.clip(1.25-yy,0,1);return 1-(1-C)*(1-e[...,None]*np.array(rim,float)/255*k)
def one(n,k,oy):
    C,F=head(n,k,0,oy);b=back((92,30,8),(255,122,24),(255,214,120));im=b*(1-F[...,None])+lit(C,F,(255,190,110))*F[...,None];return im
def two(n,m,k,oy,ox2=0,oy2=0):
    C,F=head(n,k,0,oy);a=back((6,22,44),(24,104,168),(150,215,255));a=a*(1-F[...,None])+lit(C,F,(150,215,255))*F[...,None]
    C,F=head(m,k,ox2,oy+oy2);b=back((92,30,8),(255,122,24),(255,214,120));b=b*(1-F[...,None])+lit(C,F,(255,190,110))*F[...,None]
    t=(xx-.5)+(yy-.5)*-.16;m_=np.clip(t*S/3+.5,0,1)[...,None];im=a*(1-m_)+b*m_;s=np.exp(-(t/.0085)**2)[...,None];g=np.exp(-(t/.03)**2)[...,None]*.35;return 1-(1-im*(1-g*0))*(1-s*np.array([1.,.96,.88]))*(1-g*np.array([1.,.8,.5]))
def fin(im):
    im=im+bl(np.clip(im-.75,0,1),26)*.45;v=np.clip(np.hypot(xx-.5,yy-.5)*1.55-.5,0,1);im=im*(1-v*.55)[...,None];return Image.fromarray((im.clip(0,1)*255).astype(np.uint8))
if __name__=='__main__':
    L=[fin(one('ih_0',1.13,40)),fin(one('ih_1',1.13,40)),fin(two('ih_0','ih_1',1.13,40)),fin(two('ih_1','ih_0',1.13,40))]
    o=Image.new('RGB',(4*400,560),(30,30,34))
    for i,a in enumerate(L):
        o.paste(a.resize((390,390),Image.LANCZOS),(i*400+5,5));o.paste(a.resize((120,120),Image.LANCZOS),(i*400+20,420));o.paste(a.resize((60,60),Image.LANCZOS),(i*400+170,440));a.save(Q+f'icon{i}.png')
    o.save(Q+'_x.jpg',quality=90)
