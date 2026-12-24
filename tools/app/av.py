# faces of the agents for the accounts: 7x2 cells of 128 px: python3 bt/av.py   (pictures ga_*, gb_* come from bt/art.js)
import numpy as np
from PIL import Image,ImageFilter
Q='/tmp/claude-0/s/820588600785/scratchpad/qk/';S=128
SIDE=[0,0,1,1,0,0,1,1,1,1,0,0,0,1];o=Image.new('RGB',(7*S,2*S))
yy,xx=np.mgrid[0:S,0:S].astype(np.float32)/S
for i in range(14):
    n=('ga_%d'%i) if i<7 else 'gb_%d'%(i-7);K,W=[np.asarray(Image.open(f'{Q}{n}_{m}.png').convert('RGB')).astype(np.float32)/255 for m in 'kw'];A=np.clip(1-(W-K).mean(2),0,1)
    r=[60,20,620,580] if i!=7 else [70,30,610,570]
    f=lambda a:np.asarray(Image.fromarray((a*255).clip(0,255).astype(np.uint8)).crop(r).resize((S,S),Image.LANCZOS)).astype(np.float32)/255
    a=f(A);k=f(K);c=(k/np.maximum(a[...,None],.04)).clip(0,1);c=((c**1.06-.45)*1.14+.47).clip(0,1);a=np.clip((a-.1)/.85,0,1)
    d=np.hypot(xx-.5,yy-.42);c0,c1=((16,38,66),(74,140,200)) if not SIDE[i] else ((82,32,10),(236,128,44));g=np.exp(-(d/.5)**2)[...,None];b=(np.array(c0)*(1-g)+np.array(c1)*g)/255
    im=b*(1-a[...,None])+c*a[...,None];im*=(1-np.clip((yy-.72)/.5,0,1)*.45)[...,None]
    o.paste(Image.fromarray((im.clip(0,1)*255).astype(np.uint8)),(i%7*S,i//7*S))
o.save('/home/user/horrer/d/av.jpg',quality=84,optimize=True);import os;print(os.path.getsize('/home/user/horrer/d/av.jpg'))
