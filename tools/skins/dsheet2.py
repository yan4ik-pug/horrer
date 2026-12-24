import sys
from defs import *
from PIL import ImageDraw
C=360
def many(a):
    rg=np.random.default_rng(3)
    orn(a,[(-.45,-.4,.4,200,1.1,1,7,1),(.4,-.45,.38,0,1.1,-1,7,2),(-.35,.45,.36,120,1.1,-1,6,3),(.45,.4,.4,300,1.1,1,7,4)],'#d9a020','#fff0b0')
T=[('scroll 1.1',lambda a:scroll(a,0,0,.7,0.,1.1,1,'#d9a020','#fff0b0',.11,7,1)),('scroll .8 6',lambda a:scroll(a,0,0,.7,1.,.8,1,'#d9a020','#fff0b0',.11,6,2)),('orn4',many),('serp+dhead',lambda a:(serp(a,[(-.2,-.1),(.1,.3),(.4,.0),(.7,-.3),(1.,-.1)],.14,.05,RED,1,1,60),dhead(a,-.45,-.2,.42,RED)))]
im=Image.new('RGB',(len(T)*C,C))
for i,(n,f) in enumerate(T):
    a=Art(2.4,2.4,C/2.44);a.push(1.2,1.2,1.);f(a);a.pop();g=np.array(a.a).astype(np.float32)/255;q=np.ones(g.shape[:2]+(3,),np.float32)*np.array([.16,.18,.22],np.float32);q=q*(1-g[...,3:])+g[...,:3];I=Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(I);d.text((4,4),n,fill=(255,255,255));im.paste(I,(i*C,0))
im.save(sys.argv[1],quality=88);print(im.size)
