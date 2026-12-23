"""picture with single things: leaves, carpets, signs, letters; alpha = what is there"""
from tn import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob,math
FT=lambda n,s:ImageFont.truetype(n,s)
def font(names,s):
    for q in names:
        g=glob.glob('/usr/share/fonts/**/'+q,recursive=True)
        if g: return FT(g[0],s)
    raise SystemExit('no font')
CELL={}   # name -> x,y,w,h in pixels
def carpet(w,h,cols,s):
    """carpet with border, medallion and small figures; drawn at 4 px per knot"""
    a,b=w//2,h//2;r=rng(s);bg,bd,ac,li,dk=[col(c) for c in cols];im=np.tile(bg,(b,a,1)).astype(float);y,x=np.mgrid[0:b,0:a];mx=np.minimum(x,a-1-x);my=np.minimum(y,b-1-y);e=np.minimum(mx,my)
    def put(m,c): im[m]=c
    put(e<22,bd);put((e>=2)&(e<4),li);put((e>=18)&(e<20),li);put((e>=20)&(e<22),dk)
    t=np.where(mx<my,y,x);u=(t%12);v=e-11;put((np.abs(u-6)+np.abs(v)<5.2)&(e>4)&(e<18),ac);put((np.abs(u-6)+np.abs(v)<2.5)&(e>4)&(e<18),li);put((np.abs(u)+np.abs(v)<1.5)&(e>4)&(e<18),li)
    cx,cy=(a-1)/2,(b-1)/2;dx,dy=np.abs(x-cx),np.abs(y-cy);d=dx/ (a*.30)+dy/(b*.27);ins=e>=22
    fig=((np.abs((x+ (y//14%2)*9)%18-9)+np.abs(y%14-7))<3.2);put(fig&ins,ac);put(((np.abs((x+(y//14%2)*9)%18-9)+np.abs(y%14-7))<1.4)&ins,li)
    st=np.round(d*14)/14;put((st<1.)&ins,dk);put((st<.92)&ins,ac);put((st<.78)&ins,li);put((st<.72)&ins,bd);put((st<.45)&ins,ac);put((st<.36)&ins,bg);put((st<.18)&ins,li)
    for qx in(-1,1):
        for qy in(-1,1):
            q=np.abs(x-(cx+qx*a*.30))/(a*.13)+np.abs(y-(cy+qy*b*.36))/(b*.06);q=np.round(q*8)/8;put((q<1)&ins,li);put((q<.75)&ins,bd);put((q<.35)&ins,ac)
    A=np.repeat(np.repeat(im,2,0),2,1)[:h,:w];n=r.normal(size=(h,w));yy=np.arange(h)[:,None];A=A*(1+.05*n+.05*np.sin(yy*np.pi)+.03*np.sin(yy*.35))[...,None];wv=blur(r.normal(size=(h,w)),14);wv/=wv.std();A=mix(A,A*.72+.10,ss(.4,2.2,wv)*.7);f=blur(r.normal(size=(h,w)),40);f/=f.std();A*=(1+.05*f)[...,None];return A
def board(w,h,txt,bg,fg,s,rim='3a2a1c'):
    im=Image.new('RGB',(w*3,h*3),tuple(int(v*255) for v in col(bg)));d=ImageDraw.Draw(im);d.rectangle([0,0,w*3-1,h*3-1],outline=tuple(int(v*255) for v in col(rim)),width=15);d.rectangle([24,24,w*3-25,h*3-25],outline=tuple(int(v*255) for v in col(fg)),width=6);z=h*3
    while True:
        f=font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(z*.62));bb=d.textbbox((0,0),txt,font=f)
        if bb[2]-bb[0]<w*3-90: break
        z*=.93
    d.text(((w*3-(bb[2]-bb[0]))/2-bb[0],(h*3-(bb[3]-bb[1]))/2-bb[1]),txt,font=f,fill=tuple(int(v*255) for v in col(fg)));A=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;r=rng(s);n=blur(r.normal(size=(h,w)),1.6);n/=n.std();m=blur(r.normal(size=(h,w)),9);m/=m.std();A=mix(A,np.ones(3)*col('8a6a48'),ss(1.5,1.9,n*.8+m*.8));A*=(1+.03*r.normal(size=(h,w))-.08*ss(.2,1.8,m))[...,None];return A
def stencil(w,h,txt,s,ring=True):
    im=Image.new('L',(w*3,h*3),0);d=ImageDraw.Draw(im)
    if ring: d.ellipse([12,12,w*3-13,h*3-13],outline=255,width=26)
    f=font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(h*3*(.60 if ring else .8)));bb=d.textbbox((0,0),txt,font=f);d.text(((w*3-(bb[2]-bb[0]))/2-bb[0],(h*3-(bb[3]-bb[1]))/2-bb[1]),txt,font=f,fill=255)
    a=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;r=rng(s);n=blur(r.normal(size=(h,w)),1.5);n/=n.std();m=blur(r.normal(size=(h,w)),10);m/=m.std();a=a*(1-ss(1.0,1.6,n*.75+m*.75));return a
def make():
    n=1024;rgb=np.full((n,n,3),.5);al=np.ones((n,n))
    def put(k,x,y,A,a=None): h,w=A.shape[:2];rgb[y:y+h,x:x+w]=A;al[y:y+h,x:x+w]=1 if a is None else a;CELL[k]=(x,y,w,h)
    F=np.asarray(Image.open('/home/user/horrer/tx/fol.jpg').convert('RGB'))/255.
    for k,(x,y,w,h) in dict(crown=(0,0,512,512),frond=(0,512,512,192),ivy=(0,704,256,320),grass=(256,704,256,160),bark=(256,864,256,160)).items(): put(k,x,y,F[y:y+h,x:x+w],np.clip(F[y:y+h,512+x:512+x+w,0]*1.6-.3,0,1) if k!='bark' else None)
    put('carp1',512,0,carpet(256,512,('8e2a22','5a1a1c','c8923a','e9d9b4','2a2438'),5));put('carp2',768,0,carpet(256,512,('2c4a6a','1f2f4c','b8523a','e4d6b6','14202e'),6))
    red=np.tile(col('a02a1c'),(192,192,1));put('A',512,512,red,stencil(192,192,'A',7));put('B',704,512,red,stencil(192,192,'B',8))
    ar=Image.new('L',(384,288),0);d=ImageDraw.Draw(ar);d.polygon([(20,104),(210,104),(210,30),(364,144),(210,258),(210,184),(20,184)],fill=255);a=np.asarray(ar.resize((128,96),Image.LANCZOS))/255.;r=rng(9);nn=blur(r.normal(size=(96,128)),1.5);nn/=nn.std();put('arrow',896,512,np.tile(col('a02a1c'),(96,128,1)),a*(1-ss(1.1,1.7,nn)))
    # wooden lattice
    y,x=np.mgrid[0:96,0:128];u,v=(x+y)%16,(x-y)%16;L=np.maximum(ss(5.5,7,np.abs(u-8)),ss(5.5,7,np.abs(v-8)));q=mix(col('17110c')*np.ones(3),col('7a5636'),L)*(1+.06*rng(3).normal(size=(96,128)))[...,None];put('latt',896,608,q)
    put('s_tea',512,704,board(256,96,'ЧАЙНА','1f5a56','efe0b8',11));put('s_bread',768,704,board(256,96,'ХЛІБ','a8482a','f2e3bd',12));put('s_carp',512,800,board(256,96,'КИЛИМИ','2a3f6e','ecd9a8',13));put('s_hotel',768,800,board(256,96,'ГОТЕЛЬ','e6d8b6','7a2a20',14))
    # posters
    P=np.tile(col('d9c9a2'),(128,96,1));yy,xx=np.mgrid[0:128,0:96];P=mix(P,np.ones(3)*col('b8432e'),ss(1,-1,np.hypot(xx-48,yy-46)-26));P=mix(P,np.ones(3)*col('1f3a44'),((yy>84)&(yy<96)&(xx>10)&(xx<86))*1.);P=mix(P,np.ones(3)*col('1f3a44'),((yy>102)&(yy<108)&(xx>16)&(xx<80))*1.);r=rng(15);k=blur(r.normal(size=(128,96)),6);k/=k.std();put('post1',512,896,P*(1+.05*k)[...,None],ss(-1.9,-1.5,k))
    P=np.tile(col('e4dcc4'),(128,96,1));P=mix(P,np.ones(3)*col('2f6f8a'),((yy>8)&(yy<70)&(xx>8)&(xx<88))*1.);P=mix(P,np.ones(3)*col('e9b64a'),ss(1,-1,np.hypot(xx-60,yy-30)-11));P=mix(P,np.ones(3)*col('c98a4a'),((yy<70)&(yy>70-(18+10*np.sin(xx*.09)))&(xx>8)&(xx<88))*1.)
    for j in range(4): P=mix(P,np.ones(3)*col('3a3a3a'),((yy>80+j*10)&(yy<84+j*10)&(xx>12)&(xx<84-j*9))*1.)
    k=blur(rng(16).normal(size=(128,96)),6);k/=k.std();put('post2',608,896,P*(1+.05*k)[...,None],ss(-1.9,-1.5,k))
    # cracks and splashes
    h,w=128,160;e=cracks(31,(6,6),3.2,.62,30)[:h,:w];y,x=np.mgrid[0:h,0:w];f=ss(1.,.55,np.hypot((x-w/2)/(w/2),(y-h/2)/(h/2)));put('crack',704,896,np.tile(col('4a3a2a'),(h,w,1)),np.clip(e*f*1.2,0,1))
    k=nz(41,2,60,1.2)[:h,:w];f=1-np.hypot((x-w/2)/(w/2),(y-h/2)/(h/2));put('stain',864,896,np.tile(col('3a2c20'),(h,w,1)),ss(.15,.75,f+.22*k)*.8)
    return rgb,al
def crop(P,t):
    """rows t..1-t"""
    return P
if __name__=='__main__':
    rgb,al=make();import json;json.dump(CELL,open('cell.json','w'));np.savez_compressed('atl.npz',rgb=(np.clip(rgb,0,1)*255).astype(np.uint8),a=(np.clip(al,0,1)*255).astype(np.uint8))
    c=rgb*al[...,None]+np.array([.2,.25,.4])*(1-al[...,None]);Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('../qk/_x.jpg',quality=92)
