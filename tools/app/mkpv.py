from PIL import Image;import numpy as np
a=np.asarray(Image.open('txn/fx.jpg').convert('RGB')).astype(float)/255
def bg(n):
    im=Image.open(f'/home/user/horrer/t2/{n}.webp').convert('RGB');w,h=im.size;return np.asarray(im.crop((0,0,h,h))).astype(float)/255
r=[]
for cell,t,tint,tile in (((768,768),'plaster',(1.,.93,.8),4),((768,768),'castle',(.8,.76,.68),4),((768,768),'conc',(.8,.8,.8),4),((768,896),'wood',(.66,.45,.28),1.6),((896,768),'metalp',(.62,.64,.66),2)):
    g=bg(t);px=1024/tile;S=int(.5*px);p=g[100:100+S,100:100+S];p=np.asarray(Image.fromarray((p*255).astype(np.uint8)).resize((400,400),Image.BICUBIC)).astype(float)/255*np.array(tint);y,x=cell[1],cell[0];c=a[y+1:y+127,x+1:x+127];sz=int(400/.5*(.18 if t in('plaster','castle','conc') else .15 if t=='wood' else .135));c=np.asarray(Image.fromarray((c*255).astype(np.uint8)).resize((sz,sz),Image.BICUBIC)).astype(float)/255;col=p.mean((0,1))*1.32
    for k,(cx,cy) in enumerate(((120,130),(150,170),(290,250),(300,120))):
        q=np.asarray(Image.fromarray(((c*255).astype(np.uint8))).rotate([0,70,160,230][k] if t!='wood' else 180*k,Image.BICUBIC)).astype(float)/255;y0,x0=cy-sz//2,cx-sz//2;w=p[y0:y0+sz,x0:x0+sz];q=q[:w.shape[0],:w.shape[1]];al=q[...,:1];w[:]=w*(1-al)+np.clip(col*q[...,1:2],0,1)*al
    r.append(p)
Image.fromarray((np.clip(np.concatenate(r,1),0,1)*255).astype(np.uint8)).save('qk/_mk.jpg',quality=90)
