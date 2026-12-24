# picture of all decals: python3 dsheet.py out.jpg [names]
import sys
from defs import *
from PIL import ImageDraw
C=260
T=[('eagle',lambda a:eagle(a,0,0,.9)),('tiger',lambda a:tiger(a,0,0,.8)),('demon',lambda a:demon(a,0,0,.8)),('beast',lambda a:beast(a,0,0,.8,0,1)),('dhead',lambda a:dhead(a,0,0,.7,RED)),('dhead g',lambda a:dhead(a,0,0,.7,GOLD)),('pug',lambda a:pug(a,0,0,.8)),('skull',lambda a:skull(a,0,0,.8)),
('smile',lambda a:smile(a,0,0,.8)),('emblem',lambda a:emblem(a,0,0,.6)),('crown',lambda a:crown(a,0,0,.7)),('tryzub',lambda a:tryzub(a,0,0,.8,'#ffd84a')),('eyeb',lambda a:eyeb(a,0,0,.8)),('bio',lambda a:bio(a,0,0,.8,'#d6f02a')),('radi',lambda a:radi(a,0,0,.8,'#d6f02a')),('sakura',lambda a:sakura(a,0,0,.8)),
('lotus',lambda a:lotus(a,0,.2,.7,'#ffffff','#e6c88a')),('paw',lambda a:paw(a,0,0,.8,'#ff8ae0')),('snow',lambda a:snow(a,0,0,.8)),('sun',lambda a:sun(a,0,0,.7)),('palm',lambda a:palm(a,0,-.4,1.3)),('scroll',lambda a:scroll(a,0,0,.7,0.,1.1,1,'#d9a020','#fff0b0',.11,7,1)),('acan',lambda a:acan(a,-.5,.2,1.,0,1,'#d9a020','#fff0b0')),('serp',lambda a:serp(a,[(-.9,0),(-.4,.4),(0,0),(.4,-.4),(.9,0)],.16,.05,BLUE,1,1,60))]
class A2(Art):
    pass
S_=len(T);cols=8;rows=-(-S_//cols);im=Image.new('RGB',(cols*C,rows*C),(90,94,104))
for i,(n,f) in enumerate(T):
    a=Art(2.,2.,C/2.04);a.push(1.,1.,1.);f(a);a.pop();a.sa.flushAndSubmit() if hasattr(a.sa,'flushAndSubmit') else None
    g=np.array(a.a[...,:4]).astype(np.float32)/255;q=np.ones(g.shape[:2]+(3,),np.float32)*np.array([.36,.38,.42],np.float32);q=q*(1-g[...,3:])+g[...,:3];q=(np.clip(q,0,1)*255).astype(np.uint8);I=Image.fromarray(q).crop((0,0,C,C)) if q.shape[0]>=C else Image.fromarray(q);d=ImageDraw.Draw(I);d.text((4,4),n,fill=(255,255,255));im.paste(I,(i%cols*C,i//cols*C))
im.save(sys.argv[1],quality=88);print(im.size)
