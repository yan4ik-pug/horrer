"""small pictures of the factory: signs, stripes, panels, gauges, screens"""
from atlp import *
import atlp,atlb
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
    return text(w,h,'ПРАЦЯ І СТАЛЬ',133,1.5,.8)
def make():
    B,al,C0=atlp.make();I={};keep='A B haz line liney arrow stop code mesh grate glass glassO post1 post2 num07 num12 grass s_smoke crown'.split()+['d%d'%i for i in range(10)]
    for k in keep: x,y,w,h=C0[k];I[k]=(B[y:y+h,x:x+w],al[y:y+h,x:x+w])
    one=lambda A:(A,np.ones(A.shape[:2]));S=lambda k,w,h,*a:I.__setitem__(k,one(sgn(w,h,*a)))
    I['gaug']=one(gauges());I['plan']=one(plan());I['scr2']=one(atlb.graph());I['keys']=one(atlb.keys());I['wire']=atlb.wire();sl=slogan();I['slog']=(np.full(sl.shape+(3,),1.),sl)
    S('s_zavod',384,96,[('МЕТАЛУРГІЙНИЙ ЗАВОД',1.),('«ІСКРА»',1.4)],'6a2a1e','f0e2c2',211);S('s_lyv',256,64,[('ЛИВАРНИЙ ЦЕХ',1)],'2f3f4a','f0e2c2',212);S('s_turb',256,64,[('МАШИННИЙ ЗАЛ',1)],'2f3f4a','f0e2c2',213);S('s_sklad',192,64,[('СКЛАД 2',1)],'3f5a3a','f0e2c2',214);S('s_proh',192,64,[('ПРОХІДНА',1)],'6a2a1e','f0e2c2',215);S('s_upr',256,64,[('УПРАВЛІННЯ',1)],'2f3f4a','f0e2c2',216);S('s_yid',192,64,[('ЇДАЛЬНЯ',1)],'3f5a3a','f0e2c2',217)
    S('s_volt',128,96,[('СТІЙ!',1.3),('НАПРУГА',.9)],'d8a624','201f1c',218);S('s_hot',192,64,[('ГАРЯЧИЙ МЕТАЛ',1),('НЕ СТІЙ ПІД КОВШЕМ',.62)],'b8301f','f4efe2',219);S('s_prok',256,64,[('ПРОКАТНИЙ ЦЕХ',1)],'2f3f4a','f0e2c2',220);S('s_kask',128,96,[('ОДЯГНИ',1),('КАСКУ!',1.3)],'2a5a86','f4efe2',221)
    return I
if __name__=='__main__': pack(make(),'atlf','cellf.json')
