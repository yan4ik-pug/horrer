"""small pictures of the factory: signs, stripes, panels, gauges, screens"""
from atlp import *
import atlp,atlb,json,math
from atlt import pack
def gauges(w=160,h=128,s=5):
    """panel with round dials, lamps and switches"""
    k=4;im=Image.new('RGB',(w*k,h*k),(92,104,98));d=ImageDraw.Draw(im);r=rng(s)
    for j in range(2):
        for i in range(4):
            cx,cy=(20+i*40)*k,(24+j*38)*k;R=15*k;d.ellipse([cx-R-2*k,cy-R-2*k,cx+R+2*k,cy+R+2*k],fill=(38,42,42));d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=(226,222,206))
            for a in np.linspace(-2.2,2.2,9): d.line([cx+math.sin(a)*R*.72,cy-math.cos(a)*R*.72,cx+math.sin(a)*R*.92,cy-math.cos(a)*R*.92],fill=(40,40,40),width=k//2+1)
            a=r.uniform(-1.8,1.9);d.arc([cx-R*.8,cy-R*.8,cx+R*.8,cy+R*.8],-20,40,fill=(190,50,34),width=k+1);d.line([cx,cy,cx+math.sin(a)*R*.74,cy-math.cos(a)*R*.74],fill=(170,40,26),width=k)
    for i in range(10):
        cx,cy=(12+i*15)*k,96*k;c=[(196,60,40),(70,150,80),(214,170,60),(230,226,214)][int(r.integers(4))];d.ellipse([cx-4*k,cy-4*k,cx+4*k,cy+4*k],fill=(30,32,32));d.ellipse([cx-3*k,cy-3*k,cx+3*k,cy+3*k],fill=c)
    for i in range(8): x=(10+i*18)*k;d.rectangle([x,108*k,x+11*k,122*k],fill=(44,48,48));d.rectangle([x+3*k,(110+5*(i%2))*k,x+8*k,(115+5*(i%2))*k],fill=(200,198,186))
    A=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;n=blur(rng(s+1).normal(size=(h,w)),3);n/=n.std();return A*(1+.05*n)[...,None]
def plan(w=192,h=128,s=9):
    """scheme of the works on a lit board"""
    k=3;im=Image.new('RGB',(w*k,h*k),(30,44,48));d=ImageDraw.Draw(im);r=rng(s);P=[]
    for x,y,a,b,t in ((14,18,34,26,0),(62,14,30,40,1),(108,20,40,22,0),(160,16,20,46,1),(18,74,44,30,0),(80,78,30,34,1),(126,70,46,34,0)): d.rectangle([x*k,y*k,(x+a)*k,(y+b)*k],outline=(120,190,170),width=k);P.append((x+a/2,y+b/2));[d.ellipse([(x+6+q*9)*k,(y+6)*k,(x+10+q*9)*k,(y+10)*k],fill=((90,220,120),(236,180,60),(230,80,50))[int(r.integers(3))]) for q in range(int(a//10))]
    for a,b in ((0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(6,3),(1,5)):
        (x0,y0),(x1,y1)=P[a],P[b];d.line([x0*k,y0*k,x1*k,y0*k,x1*k,y1*k],fill=((210,140,50),(90,160,210))[a%2],width=k)
    return np.asarray(im.resize((w,h),Image.LANCZOS))/255.
def slogan(w=320,h=96):
    """faded words painted on the bricks"""
    return text(w,h,'ПРАЦЯ І СТАЛЬ',133,.92,.8)
def make():
    B,al,C0=atlp.make();I={};keep='A B haz line liney arrow stop code mesh grate glass glassO post1 post2 num07 num12 grass s_smoke crown'.split()+['d%d'%i for i in range(10)]
    for k in keep: x,y,w,h=C0[k];I[k]=(B[y:y+h,x:x+w],al[y:y+h,x:x+w])
    one=lambda A:(A,np.ones(A.shape[:2]));S=lambda k,w,h,*a:I.__setitem__(k,one(sgn(w,h,*a)))
    I['gaug']=one(gauges());I['plan']=one(plan());I['scr2']=one(atlb.graph());I['keys']=one(atlb.keys());I['wire']=atlb.wire();sl=slogan();I['slog']=(np.full(sl.shape+(3,),1.),sl)
    S('s_zavod',384,96,[('МЕТАЛУРГІЙНИЙ ЗАВОД',1.),('«ІСКРА»',1.4)],'6a2a1e','f0e2c2',211);S('s_lyv',256,64,[('ЛИВАРНИЙ ЦЕХ',1)],'2f3f4a','f0e2c2',212);S('s_turb',256,64,[('МАШИННИЙ ЗАЛ',1)],'2f3f4a','f0e2c2',213);S('s_sklad',192,64,[('СКЛАД 2',1)],'3f5a3a','f0e2c2',214);S('s_proh',192,64,[('ПРОХІДНА',1)],'6a2a1e','f0e2c2',215);S('s_upr',256,64,[('УПРАВЛІННЯ',1)],'2f3f4a','f0e2c2',216);S('s_yid',192,64,[('ЇДАЛЬНЯ',1)],'3f5a3a','f0e2c2',217)
    S('s_volt',128,96,[('СТІЙ!',1.3),('НАПРУГА',.9)],'d8a624','201f1c',218);S('s_hot',192,64,[('ГАРЯЧИЙ МЕТАЛ',1),('НЕ СТІЙ ПІД КОВШЕМ',.62)],'b8301f','f4efe2',219);S('s_prok',256,64,[('ПРОКАТНИЙ ЦЕХ',1)],'2f3f4a','f0e2c2',220);S('s_kask',128,96,[('ОДЯГНИ',1),('КАСКУ!',1.3)],'2a5a86','f4efe2',221)
    # ---- second sheet of ideas: mosaic of the canteen, boards, more signs, leaves
    I['mosa']=one(np.asarray(Image.fromarray((np.clip(mosaic(),0,1)*255).astype(np.uint8)).resize((448,168),Image.LANCZOS))/255.);I['clock']=clock();I['menu']=one(menu());I['honor']=one(honor())
    for k,t,q in (('s_lab','ЛАБОРАТОРІЯ',221),('s_rem','РЕМОНТНИЙ ЦЕХ',222),('s_nas','НАСОСНА СТАНЦІЯ',223),('s_dysp','ДИСПЕТЧЕРСЬКА',224),('s_gar','ГАРАЖ',225),('s_roz','РОЗДЯГАЛЬНЯ',226),('s_bruh','МЕТАЛОБРУХТ',227)): S(k,192,48,[(t,1)],('2f3f4a','4a5a3a','6a2a1e')[q%3],'f0e2c2',q)
    S('s_zup',96,64,[('А',1.5),('ЗАВОД',.8)],'d8a624','201f1c',231);S('s_vag',128,48,[('ВАГОВА',1)],'2f3f4a','f0e2c2',232);S('s_vkz',192,48,[('БЕРЕЖИ ПАЛЬЦІ!',1)],'d8a624','201f1c',233)
    z=np.load('tex/atlc.npz');c5=json.load(open('cellc.json'));x,y,w,h=c5['oakg'];q=lambda A,m:np.asarray(Image.fromarray(A).resize((160,160),Image.LANCZOS)).astype(float)/255.;I['oakg']=(q(z['c'][y:y+h,x:x+w],0),q(z['h'][y:y+h,x:x+w],0))
    return I
def mosaic(w=512,h=192,s=40):
    """wall picture of small stones: sun as a wheel, ladle, river of steel, chimneys"""
    import skia
    from atlo import pt,path
    k=2;sf=skia.Surface(w*k,h*k);c=sf.getCanvas();c.scale(k,k);H=lambda q:col(q)
    for i in range(24):
        a0,a1=i*6.283/24,(i+.5)*6.283/24;R=700;c.drawPath(path([(352,84),(352+R*math.cos(a0),84+R*math.sin(a0)),(352+R*math.cos(a1),84+R*math.sin(a1))]),pt(H('2c7f8c'))) if i==0 else None
    c.clear(skia.Color4f(*[float(v) for v in H('1f6672')],1.))
    for i in range(26): a0,a1=i*6.283/26,(i+.5)*6.283/26;R=700;c.drawPath(path([(352,84),(352+R*math.cos(a0),84+R*math.sin(a0)),(352+R*math.cos(a1),84+R*math.sin(a1))]),pt(H('2f8b94')))
    # chimneys, towers and halls
    for x,y,a,b,t in ((20,96,20,60,'8c3b2a'),(46,60,9,96,'b2543a'),(62,72,9,84,'b2543a'),(78,104,56,52,'7a3226'),(140,90,16,66,'8c3b2a')): c.drawRect(skia.Rect.MakeXYWH(x,y,a,b),pt(H(t)))
    for x in (46,62): [c.drawRect(skia.Rect.MakeXYWH(x,(60,72)[x>50]+6+q*14,9,6),pt(H('efe2c0'))) for q in range(2)]
    for q in range(4): c.drawPath(path([(78+q*14,104),(78+q*14,92),(92+q*14,104)]),pt(H('a8482f')))
    P=skia.Path();P.moveTo(160,156);P.cubicTo(172,120,172,100,166,66);P.lineTo(204,66);P.cubicTo(198,100,198,120,210,156);P.close();c.drawPath(P,pt(H('d9c9a4')));[c.drawRect(skia.Rect.MakeXYWH(166,70+q*3,38,1.6),pt(H('b8a47e'))) for q in range(1)]
    for x,y,R in ((176,52,12),(192,44,15),(212,34,18),(236,24,16),(52,46,9),(64,36,11),(80,26,12)): c.drawCircle(x,y,R,pt(H('e9e2cc')));c.drawCircle(x+3,y+3,R*.7,pt(H('d2cbb4')))
    # sun and wheel
    cx,cy=352,84
    for i in range(16): a=i*6.283/16;c.drawPath(path([(cx+58*math.cos(a-.13),cy+58*math.sin(a-.13)),(cx+76*math.cos(a-.09),cy+76*math.sin(a-.09)),(cx+76*math.cos(a+.09),cy+76*math.sin(a+.09)),(cx+58*math.cos(a+.13),cy+58*math.sin(a+.13))]),pt(H('d98a2a')))
    for R,t in ((62,'d98a2a'),(52,'8c3b2a'),(47,'efb23c'),(36,'f6d468'),(20,'fbeeb4')): c.drawCircle(cx,cy,R,pt(H(t)))
    # ladle with a stream that turns into a river
    c.drawPath(path([(424,26),(486,40),(474,86),(430,76)]),pt(H('4a3a38')));c.drawPath(path([(424,26),(486,40),(484,48),(422,34)]),pt(H('6a5450')));c.drawCircle(458,54,7,pt(H('d9c9a4')));c.drawLine(458,54,470,4,pt(H('d9c9a4'),1.,4))
    P=skia.Path();P.moveTo(424,30);P.cubicTo(404,40,410,90,404,122);P.lineTo(414,122);P.cubicTo(420,90,416,58,430,40);P.close();c.drawPath(P,pt(H('ffd25a')))
    for d,t in ((0,'c8401e'),(9,'ee7a24'),(17,'ffc04a'),(26,'ffe890')):
        P=skia.Path();P.moveTo(-4,170+d*.7);P.cubicTo(110,146+d,190,190+d*.5,300,150+d);P.cubicTo(360,128+d,430,126+d,516,150+d);P.lineTo(516,200);P.lineTo(-4,200);P.close();c.drawPath(P,pt(H(t)))
    r=rng(s)
    for i in range(34):
        x,y=400+80*r.random()-34,100+44*r.random()-r.random()*60;q=2.+4.5*r.random();c.drawPath(path([(x,y-q),(x+q*.25,y-q*.25),(x+q,y),(x+q*.25,y+q*.25),(x,y+q),(x-q*.25,y+q*.25),(x-q,y),(x-q*.25,y-q*.25)]),pt(H(('fff0b4','ffc84a','f6923a')[i%3])))
    # worker in a helmet
    c.drawPath(path([(238,156),(246,112),(262,102),(284,102),(300,112),(308,152)]),pt(H('5a6a48')));c.drawPath(path([(262,102),(273,118),(284,102)]),pt(H('efe2c0')));c.drawRoundRect(skia.Rect.MakeXYWH(263,70,20,34),8,8,pt(H('d99a6a')));c.drawPath(path([(256,80),(260,64),(273,57),(286,64),(290,80)]),pt(H('d8a624')));c.drawRect(skia.Rect.MakeXYWH(253,79,40,4),pt(H('b8841c')));c.drawLine(300,150,322,60,pt(H('3a2c2a'),1.,4))
    A=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(float)/255.;A=A.reshape(h,k,w,k,3).mean((1,3))
    n=5;gh,gw=h//n+1,w//n+1;y,x=np.mgrid[0:h,0:w];q=nz_(s,w,h);j,i=((y+q[0])//n).astype(int),((x+q[1])//n).astype(int);j=np.clip(j,0,gh);i=np.clip(i,0,gw);ID=j*(gw+1)+i;m=(gh+1)*(gw+1);cnt=np.bincount(ID.ravel(),minlength=m)+1e-6;T=np.stack([np.bincount(ID.ravel(),A[...,q].ravel(),minlength=m)/cnt for q in range(3)],1);T*=(.84+.30*r.random(m))[:,None];gone=r.random(m)<.018;T[gone]=col('8a8272');B=T[ID];u,v=(x+q[1])%n,(y+q[0])%n;e=np.minimum(np.minimum(u,n-u),np.minimum(v,n-v));return B*(.58+.42*ss(.1,1.0,e))[...,None]
def nz_(s,w,h):
    r=rng(s+5);return [blur(r.normal(size=(h,w)),22)*40 for _ in range(2)]
def clock(R=48):
    k=4;n=R*2*k;im=Image.new('RGBA',(n,n),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse([2,2,n-3,n-3],fill=(52,56,58,255));d.ellipse([18,18,n-19,n-19],fill=(236,230,212,255));c=n/2
    for i in range(12): a=i*math.pi/6;r0=.80 if i%3 else .74;d.line([c+math.sin(a)*c*r0,c-math.cos(a)*c*r0,c+math.sin(a)*c*.88,c-math.cos(a)*c*.88],fill=(34,34,34,255),width=9 if i%3==0 else 5)
    for a,L,w in ((math.pi*(6+48/60)/6,.46,14),(2*math.pi*48/60,.70,8)): d.line([c-math.sin(a)*c*.1,c+math.cos(a)*c*.1,c+math.sin(a)*c*L,c-math.cos(a)*c*L],fill=(28,28,28,255),width=w)
    d.ellipse([c-10,c-10,c+10,c+10],fill=(170,40,26,255));A=np.asarray(im.resize((R*2,R*2),Image.LANCZOS)).astype(float)/255.;m=A[...,3:]>.02;rgb=np.where(m,A[...,:3],.2);return rgb,A[...,3]
def menu(w=96,h=128):
    k=4;im=Image.new('RGB',(w*k,h*k),(38,62,52));d=ImageDraw.Draw(im);f=lambda z:font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(z*k));d.rectangle([3*k,3*k,(w-3)*k,(h-3)*k],outline=(214,196,150),width=k)
    d.text((22*k,8*k),'МЕНЮ',font=f(16),fill=(240,226,190))
    for i,(t,p) in enumerate((('Борщ','18'),('Каша','9'),('Котлета','24'),('Вареники','22'),('Пиріжок','7'),('Компот','5'))): y=(32+i*15)*k;d.text((9*k,y),t,font=f(9.5),fill=(232,230,218));d.text((76*k,y),p,font=f(9.5),fill=(244,206,110))
    A=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;n=blur(rng(77).normal(size=(h,w)),5);n/=n.std();return A*(1+.05*n)[...,None]
def honor(w=256,h=96):
    k=4;im=Image.new('RGB',(w*k,h*k),(122,34,28));d=ImageDraw.Draw(im);f=lambda z:font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(z*k));r=rng(61);t='НАЙКРАЩІ МАЙСТРИ ЗАВОДУ';b=d.textbbox((0,0),t,font=f(13));d.text(((w*k-(b[2]-b[0]))/2,5*k),t,font=f(13),fill=(240,206,120))
    for i in range(7):
        x=(9+i*35)*k;y=27*k;d.rectangle([x-k,y-k,x+29*k,y+39*k],fill=(214,178,96));d.rectangle([x,y,x+28*k,y+38*k],fill=[(176,190,190),(196,186,160),(160,176,184)][i%3]);c=x+14*k;sk=[(222,180,146),(206,160,124),(232,196,164)][int(r.integers(3))];co=[(60,76,92),(96,70,52),(70,88,64)][int(r.integers(3))];d.pieslice([c-13*k,y+25*k,c+13*k,y+55*k],180,360,fill=co);d.rectangle([c-3*k,y+20*k,c+3*k,y+27*k],fill=sk);d.ellipse([c-6.5*k,y+7*k,c+6.5*k,y+24*k],fill=sk);h_=[(216,150,40),(226,220,206),(60,40,30)][int(r.integers(3))];d.pieslice([c-8*k,y+3*k,c+8*k,y+19*k],180,360,fill=h_);d.rectangle([x,y+38*k,x+28*k,y+39*k],fill=(214,178,96));d.rectangle([x+3*k,y+43*k,x+25*k,y+45*k],fill=(236,214,160));d.rectangle([x+7*k,y+48*k,x+21*k,y+50*k],fill=(210,180,130))
    A=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;n=blur(rng(78).normal(size=(h,w)),6);n/=n.std();return A*(1+.04*n)[...,None]
if __name__=='__main__': pack(make(),'atlf','cellf.json')
