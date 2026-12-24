# the picture on the front of a case: python3 cfront.py (needs cs/*.png from gunpng.js)
import math,io,numpy as np,skia
from PIL import Image,ImageFilter
from fontTools.ttLib import TTFont
W,H=1350,770
f=TTFont('/home/user/horrer/fonts/russoone-cyrillic.woff2');f.flavor=None;b=io.BytesIO();f.save(b);TF=skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(b.getvalue()))
def col(h,a=1.): h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(a*255))
def front(out,title,guns,c0,c1,c2,hi,seed,mark):
    rg=np.random.default_rng(seed);S=skia.Surface(W,H);c=S.getCanvas();P=lambda **k:skia.Paint(AntiAlias=True,**k)
    c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0,0),(W,H)],[col(c0),col(c1),col(c0)],[0,.5,1])))
    c.drawPaint(P(Shader=skia.GradientShader.MakeRadial((W*.52,H*.40),W*.5,[col(c2,.85),col(c2,0)])))
    # slanted strokes
    for i in range(70):
        x,y,l,h=rg.uniform(-100,W),rg.uniform(0,H),rg.uniform(120,520),rg.uniform(2,26)*rg.uniform(.3,1);k=skia.Path();k.moveTo(x,y);k.lineTo(x+l,y-l*.42);k.lineTo(x+l*.92,y-l*.42+h);k.lineTo(x+l*.06,y+h*.6);k.close();c.drawPath(k,P(Color=col((c2,hi,'#000000','#000000')[i%4],rg.uniform(.10,.5))))
    # the round sign behind the weapons
    c.drawCircle(W*.5,H*.40,232,P(Style=skia.Paint.kStroke_Style,StrokeWidth=7,Color=col(hi,.42)));c.drawCircle(W*.5,H*.40,205,P(Style=skia.Paint.kStroke_Style,StrokeWidth=2.5,Color=col(hi,.35)))
    for t in range(0,360,90): c.save();c.rotate(t,W*.5,H*.40);c.drawRect(skia.Rect.MakeXYWH(W*.5-4,H*.40-262,8,62),P(Color=col(hi,.5)));c.restore()
    im=Image.fromarray(np.asarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).copy()).convert('RGBA')
    for g,x,y,w,a in guns:
        q=Image.open(f'cs/{g}.png').convert('RGBA');q=q.crop(q.getbbox());q=q.resize((w,round(q.height*w/q.width)),Image.LANCZOS).rotate(a,Image.BICUBIC,expand=True);z=Image.new('RGBA',im.size);z.paste(q,(round(x-q.width/2),round(y-q.height/2)))
        al=z.split()[3];sh=Image.new('RGBA',im.size,(0,0,0,0));sh.putalpha(al.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,int(v*1.0))));im.alpha_composite(sh)
        gl=Image.new('RGBA',im.size,tuple(int(hi[i:i+2],16) for i in (1,3,5))+(0,));gl.putalpha(al.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3)).point(lambda v:int(v*.75)));im.alpha_composite(gl);im.alpha_composite(z)
    S=skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeN32Premul(W,H),bytearray(W*H*4),W*4) if 0 else skia.Surface(W,H);c=S.getCanvas()
    F=skia.Font(TF,218);F.setSkewX(-.20);w=F.measureText(title);k=min(1.,(W*.80)/w);F.setSize(218*k);w=F.measureText(title);x,y=W*.5-w/2-8,H*.915
    c.rotate(-4.5,W/2,H*.86)
    # brush stroke under the title
    for i in range(16): yy=y+14+rg.uniform(-4,26);a,e=x-40+rg.uniform(0,120),x+w+30-rg.uniform(0,170);k_=skia.Path();k_.moveTo(a,yy);k_.quadTo((a+e)/2,yy-rg.uniform(4,14),e,yy-rg.uniform(0,8));c.drawPath(k_,P(Style=skia.Paint.kStroke_Style,StrokeWidth=rg.uniform(3,11),Color=col(hi,rg.uniform(.5,.95)),StrokeCap=skia.Paint.kRound_Cap))
    B=skia.TextBlob.MakeFromString(title,F)
    c.drawTextBlob(B,x,y,P(Style=skia.Paint.kStroke_Style,StrokeWidth=46,Color=col('#000000',.75),StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))
    c.drawTextBlob(B,x,y,P(Style=skia.Paint.kStroke_Style,StrokeWidth=28,Color=col('#07090d'),StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(B,x,y,P(Shader=skia.GradientShader.MakeLinear([(0,y-165*k),(0,y+6)],[col('#ffffff'),col('#e8eef6'),col('#9fb0c4') if mark else col('#e0b890')],[0,.55,1])))
    im.alpha_composite(Image.fromarray(np.asarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).copy(),'RGBA'))
    im.convert('RGB').save(out)

if __name__=='__main__':
    front('cs/f_a.png','ДРАКОНИ',[('316',800,170,930,6),('305',670,385,1240,5)],'#1a0508','#6a1012','#ff3a1c','#ffa24a',3,0)
    front('cs/f_b.png','ГРОЗА',[('382',560,175,960,6),('371',700,400,1260,5)],'#050c22','#0c2f80','#2a86ff','#7fe0ff',5,1)
    front('cs/f_c.png','ЗОЛОТО',[('356',670,150,1240,5),('308',690,395,1160,5)],'#1a1004','#6a440a','#f0ae24','#ffd870',7,0)
    front('cs/f_d.png','ЛІТО',[('383',560,185,960,6),('370',700,405,1260,5)],'#4a1048','#d83a72','#ffa63a','#ffe27a',9,0)
    front('cs/f_e.png','КОСМОС',[('363',670,150,1240,5),('313',690,395,1160,5)],'#0a0620','#36147c','#9a48ff','#a8d8ff',11,1)
