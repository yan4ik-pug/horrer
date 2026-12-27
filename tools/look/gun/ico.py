# white signs of the weapons out of the pictures of q6/ico.js: python3 q6/ico.py -> q6/ic.webp + q6/ic.jpg (to look at)
import numpy as np,sys
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/820588600785/scratchpad/q6/'
K=['ak','m4','m4s','awp','aug','p90','tpm','xm','r870','g17','usp','de','plz','gdk','srn','obr','jlo','sps','srj','trn','isk','rys','kn0','kn1','kn2','kn3','kn4','kn5','kn6','kuk','nhe','nsm','nfl','nmo','c4']
FL=set('m4 m4s tpm xm'.split());W,H,C=192,72,6   # cell, columns
SS=4
def icon(k):
    a=np.asarray(Image.open(D+'ico/%s.png'%k).convert('RGBA')).astype(np.float32)/255
    al=a[...,3];ys,xs=np.where(al>.5);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=a.shape[:2]
    # the same scale for all long ones, small ones fill the height
    s=min((W-6)*SS/w,(H-6)*SS/h);nw,nh=max(1,round(w*s)),max(1,round(h*s))
    A=Image.fromarray((a*255).astype(np.uint8),'RGBA')
    m=np.asarray(A.getchannel('A').resize((nw,nh),Image.LANCZOS)).astype(np.float32)/255
    q=np.asarray(A.resize((nw,nh),Image.BOX)).astype(np.float32)/255
    n=np.stack([q[...,0]*2-1,q[...,1]*2-1],-1);d=q[...,2]*q[...,3]
    in_=m>.6
    def df(x,r):
        g=np.zeros(x.shape[:2],np.float32)
        for dx,dy in((r,0),(0,r)):
            y=np.abs(np.roll(x,(dy,dx),(0,1))-np.roll(x,(-dy,-dx),(0,1)));y=y.sum(-1) if y.ndim==3 else y
            ok=np.roll(in_,(dy,dx),(0,1))&np.roll(in_,(-dy,-dx),(0,1));g=np.maximum(g,y*ok)
        return g
    e=np.clip((df(n,2)-.55)/.5,0,1);e2=np.clip((df(d,2)-.05)/.06,0,1);e=np.maximum(e*.75,e2)
    # shade: what looks up is white, what looks down a bit darker
    sh=.80+.20*np.clip(n[...,1]*1.1+.55,0,1)
    im=Image.fromarray((np.clip(e,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(SS*.36));e=np.clip(np.asarray(im).astype(np.float32)/255*1.35,0,1)
    o=m*(1-.62*e)*sh
    c=Image.new('L',(W*SS,H*SS),0);c.paste(Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)),((W*SS-nw)//2,(H*SS-nh)//2));c=c.resize((W,H),Image.LANCZOS)
    if k in FL:c=c.transpose(Image.FLIP_LEFT_RIGHT)
    return c
R=(len(K)+C-1)//C;L=Image.new('L',(W*C,H*R),0)
for i,k in enumerate(K):L.paste(icon(k),(i%C*W,i//C*H))
o=Image.merge('RGBA',[Image.new('L',L.size,255)]*3+[L]);o.save(D+'ic.webp','WEBP',lossless=False,quality=80,alpha_quality=92,method=6)
b=Image.new('RGBA',o.size,(38,44,54,255));b.alpha_composite(o);b.convert('RGB').save(D+'ic.jpg',quality=90)
import os;print(len(K),R,L.size,os.path.getsize(D+'ic.webp'))
