import sys;from pt import *
from PIL import ImageDraw
ks=sys.argv[2:];rows=[]
for k in ks:
    w=Wp(k);W=900;h=int(w.h*W)+20;im=np.zeros((h,W+20,3),np.uint8);m=w.left;u=(w.u[m]*W).astype(int).clip(0,W+19);v=(w.v[m]*W).astype(int).clip(0,h-1);o=np.argsort(-w.p[m][:,2]);col={'P':(120,170,230),'Q':(230,170,90),'A':(230,90,90),'M':(90,90,95),'B':(180,180,185),'K':(60,60,60),'R':(40,40,45),'G':(60,120,60)}
    c=np.array([col[chr(x)] for x in w.c[m]]);sh=(.45+.55*np.clip(-w.n[m][:,2],0,1))*(.4+.6*w.ao[m]);c=(c*sh[:,None]).astype(np.uint8);im[v[o],u[o]]=c[o];I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for i in range(0,21):
        x=int(i*.05*W);d.line([(x,0),(x,h)],fill=(255,255,0) if i%2==0 else (90,90,30));i%2==0 and d.text((x+2,1),f'{i*.05:.1f}',fill=(255,255,255))
    for j in range(0,20):
        y=int(j*.05*W)
        if y<h: d.line([(0,y),(W+20,y)],fill=(0,255,255) if j%2==0 else (30,90,90));d.text((W-6,y+1),f'{j*.05:.2f}',fill=(255,255,255))
    d.text((40,h-14),k,fill=(255,120,255));rows.append(I)
H=sum(r.height for r in rows);o=Image.new('RGB',(max(r.width for r in rows),H+4*len(rows)));y=0
for r in rows: o.paste(r,(0,y));y+=r.height+4
o.save(sys.argv[1]);print(o.size)
