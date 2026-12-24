"""small pictures of the industrial maps: names on containers, signs, stripes, nets"""
from atl import *
import atl as _a
def text(w,h,txt,s,wear=1.,size=.82):
    """painted letters, alpha only"""
    im=Image.new('L',(w*3,h*3),0);d=ImageDraw.Draw(im);z=h*3
    while True:
        f=font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(z*size));bb=d.textbbox((0,0),txt,font=f)
        if bb[2]-bb[0]<w*3-20: break
        z*=.95
    d.text(((w*3-(bb[2]-bb[0]))/2-bb[0],(h*3-(bb[3]-bb[1]))/2-bb[1]),txt,font=f,fill=255);a=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;r=rng(s);n=blur(r.normal(size=(h,w)),1.3);n/=n.std();m=blur(r.normal(size=(h,w)),9);m/=m.std();return a*(1-ss(1.2,1.8,(n*.75+m*.75)*wear))
def sgn(w,h,rows,bg,fg,s,rim=None):
    im=Image.new('RGB',(w*3,h*3),tuple(int(v*255) for v in col(bg)));d=ImageDraw.Draw(im);F=tuple(int(v*255) for v in col(fg));d.rectangle([9,9,w*3-10,h*3-10],outline=tuple(int(v*255) for v in col(rim or fg)),width=8);y=h*3*.10;tot=sum(q[1] for q in rows)
    for t,k in rows:
        hh=h*3*.80*k/tot;z=hh
        while True:
            f=font(['Inter*Display*Black*.ttf','InterDisplay-Black*','Inter-Black*','DejaVuSans-Bold.ttf'],int(z*.80));bb=d.textbbox((0,0),t,font=f)
            if bb[2]-bb[0]<w*3-50: break
            z*=.95
        d.text(((w*3-(bb[2]-bb[0]))/2-bb[0],y+(hh-(bb[3]-bb[1]))/2-bb[1]),t,font=f,fill=F);y+=hh
    A=np.asarray(im.resize((w,h),Image.LANCZOS))/255.;r=rng(s);n=blur(r.normal(size=(h,w)),1.6);n/=n.std();m=blur(r.normal(size=(h,w)),9);m/=m.std();A=mix(A,np.ones(3)*col('7a4e32'),ss(1.7,2.0,n*.8+m*.8));return A*(1+.03*r.normal(size=(h,w))-.07*ss(.2,1.8,m))[...,None]
def make():
    n=1024;rgb=np.full((n,n,3),.5);al=np.ones((n,n));C={}
    def put(k,x,y,A,a=None):
        h,w=A.shape[:2] if A is not None else a.shape;assert x+w<=n and y+h<=n,(k,x,y,w,h);rgb[y:y+h,x:x+w]=1. if A is None else A;al[y:y+h,x:x+w]=1 if a is None else a;C[k]=(x,y,w,h)
    for i,(k,t) in enumerate((('n_kyt','КИТ'),('n_chai','ЧАЙКА'),('n_pivd','ПІВДЕНЬ'),('n_shto','ШТОРМ'),('n_atl','АТЛАС'),('n_yak','ЯКІР'),('n_mor','МОРЕ'),('n_ves','ВЕСНА'))): put(k,(i%2)*384,(i//2)*96,None,text(384,96,t,20+i))
    x=768
    red=np.tile(col('c03a24'),(128,128,1));put('A',768,0,red,stencil(128,128,'A',7));put('B',896,0,red,stencil(128,128,'B',8))
    for i in range(10): put('d%d'%i,(i%5)*64,384+(i//5)*96,None,text(64,96,str(i),40+i,1.1,.95))
    # stripes, line, arrow
    y,x=np.mgrid[0:64,0:256];q=((x+y)//32)%2;r=rng(5);k=blur(r.normal(size=(64,256)),1.4);k/=k.std();S=mix(col('26262a')*np.ones(3),col('d8a624'),q*1.);S=mix(S,col('6a6258')*np.ones(3),ss(1.3,1.7,k));put('haz',320,384,S)
    k=blur(rng(6).normal(size=(48,256)),1.8);k/=k.std();m=blur(rng(7).normal(size=(48,256)),12);m/=m.std();yy=np.abs(np.mgrid[0:48,0:256][0]-23.5);put('line',320,448,np.tile(col('d9d6cc'),(48,256,1)),ss(21,19,yy)*(1-ss(.8,1.3,k*.7+m*.7)));put('liney',320,496,np.tile(col('d8a624'),(48,256,1)),ss(21,19,yy)*(1-ss(.8,1.3,np.roll(k*.7+m*.7,77,1))))
    ar=Image.new('L',(384,288),0);d=ImageDraw.Draw(ar);d.polygon([(20,104),(210,104),(210,30),(364,144),(210,258),(210,184),(20,184)],fill=255);a=np.asarray(ar.resize((128,96),Image.LANCZOS))/255.;nn=blur(rng(9).normal(size=(96,128)),1.5);nn/=nn.std();put('arrow',576,384,np.tile(col('d9d6cc'),(96,128,1)),a*(1-ss(1.1,1.7,nn)))
    put('stop',576,480,None,text(192,72,'СТОП',61,1.1))
    # codes on containers
    im=Image.new('L',(576,288),0);d=ImageDraw.Draw(im);f=font(['Inter-Bold*','DejaVuSans-Bold.ttf'],62);g=font(['Inter-Regular*','DejaVuSans.ttf'],30);d.text((10,6),'КТЮ 284 117 5',font=f,fill=255);d.text((10,80),'22Г1',font=f,fill=255)
    for i,t in enumerate(('МАКС. МАСА   30 480 КГ','ТАРА              2 230 КГ','ВАНТАЖ      28 250 КГ','ОБʼЄМ            33,2 М³')): d.text((10,150+i*33),t,font=g,fill=255)
    a=np.asarray(im.resize((192,96),Image.LANCZOS))/255.;put('code',768,128,None,a);a2=np.concatenate([a[:48],a[:48]*0],0)
    # nets: chain fence and floor grating
    y,x=np.mgrid[0:192,0:192];u,v=(x+y)%24,(x-y)%24;w=np.minimum(np.minimum(u,24-u),np.minimum(v,24-v));put('mesh',768,224,mix(col('4a4d50')*np.ones(3),col('b9bdc0'),ss(2.4,.2,w)),ss(2.6,1.6,w))
    y,x=np.mgrid[0:128,0:128];w=np.minimum(np.minimum(x%16,16-x%16)*1.,np.minimum(y%32,32-y%32)*1.+1);put('grate',896,416,mix(col('3a3c3e')*np.ones(3),col('9a9ea0'),ss(3.,.5,w)),ss(4.0,3.0,w))
    # boards
    put('s_port',0,576,sgn(320,96,[('МОРСЬКИЙ ПОРТ',1.5),('ТЕРМІНАЛ № 3',1.)],'1f3f63','e8ecec',11));put('s_sklad',320,576,sgn(192,64,[('СКЛАД 4',1)],'2f5a48','e8e4d2',12));put('s_mit',512,576,sgn(192,64,[('МИТНИЦЯ',1)],'1f3f63','f0e9d0',13));put('s_doc',704,576,sgn(192,64,[('ЕЛІНГ',1)],'8a3324','f0e6d0',14))
    put('s_smoke',896,544,sgn(128,64,[('НЕ',1),('ПАЛИТИ',1)],'e8e4da','b8301f',15));put('s_off',320,640,sgn(256,64,[('УПРАВЛІННЯ ПОРТУ',1)],'e6e6e0','1f3f63',16));put('s_dang',576,640,sgn(192,64,[('НЕБЕЗПЕЧНО',1),('ПІД СТРІЛОЮ НЕ СТІЙ',.6)],'d8a624','201f1c',17));put('s_cold',768,640,sgn(192,64,[('ХОЛОДИЛЬНИК',1)],'dfe6ea','2f5f86',18))
    put('s_name',0,672,None,text(320,80,'БРИЗ',19,.8));put('s_home',320,704,None,text(256,56,'ПРИБІЙ',23,.9));
    # safety posters
    for j,(bg,c2,sd) in enumerate((('d9d2be','2f5f86',31),('dcd4c0','b8402a',32))):
        P=np.tile(col(bg),(128,96,1));yy,xx=np.mgrid[0:128,0:96];P=mix(P,np.ones(3)*col(c2),((yy<34)&(yy>6)&(xx>7)&(xx<89))*1.);P=mix(P,np.ones(3)*col('e9b64a') if j==0 else np.ones(3)*col('2a2a2a'),ss(1,-1,np.hypot(xx-48,yy-62)-16));P=mix(P,np.tile(col(bg),(128,96,1)),((np.abs(xx-48)<4)&(yy>50)&(yy<68)|(np.hypot(xx-48,yy-73)<3.4))*1.)
        for i in range(4): P=mix(P,np.ones(3)*col('3a3a3a'),((yy>86+i*9)&(yy<89+i*9)&(xx>12)&(xx<84-i*9))*1.)
        k=blur(rng(sd).normal(size=(128,96)),6);k/=k.std();put('post%d'%(j+1),576+j*96,704,P*(1+.05*k)[...,None],ss(-1.9,-1.5,k))
    # old industrial glass 4 x 4 panes, office window
    r=rng(77);G=np.zeros((192,192,3));yy,xx=np.mgrid[0:192,0:192];c0=[col(c) for c in ('2c3a40','3d4f55','56686a','25323a','6d7c78','31444c')];nz_=nz(78,2,60,1.2)[:192,:192]
    for i in range(4):
        for j in range(4):
            c=c0[r.integers(6)];m=((yy//48)==i)&((xx//48)==j);G=mix(G,c*(1+.10*nz_)[...,None],m*1.)
            if r.random()<.16: cx,cy=(j+.3+.4*r.random())*48,(i+.3+.4*r.random())*48;an=np.arctan2(yy-cy,xx-cx);ph=r.random(5)*6;rr=9+2.4*np.sign(np.sin(an*4+ph[0]))+1.8*np.sin(an*9+ph[1]);G=mix(G,np.ones(3)*col('0c1013'),m*ss(1,-1,np.hypot(xx-cx,yy-cy)-rr))
    b=np.minimum(np.minimum(xx%48,47-xx%48),np.minimum(yy%48,47-yy%48));G=mix(np.ones(3)*col('6f7a74')*(1+.08*nz_)[...,None],G,ss(1.5,3.2,b));put('glass',0,768,G)
    G=mix(col('3a4d5c')*np.ones(3),col('7f98a6'),ss(0,192,yy*1.+xx*.3))*(1+.05*nz_)[...,None];bl=((yy%9)<5)&(yy<90)&(xx>66)&(xx<128);G=mix(G,np.ones(3)*col('c9c6ba'),bl*.8);b=np.minimum(np.minimum(xx%64,63-xx%64),np.minimum(yy,191-yy));G=mix(np.ones(3)*col('d9dad6'),G,ss(2.5,4.,b));put('glassO',192,768,G)
    F=np.asarray(Image.open('/home/user/horrer/tx/fol.jpg').convert('RGB'))/255.;rs=lambda A,w,h:np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS))/255.;put('grass',384,768,rs(F[704:864,256:512],192,96),rs(np.clip(F[704:864,768:1024,0]*1.6-.3,0,1),192,96));al_=np.clip(F[0:512,512:1024,0]*1.6-.3,0,1);D=F[0:512,0:512].copy();q_=al_>.5;D[~q_]=D[q_].mean(0);put('crown',384,864,rs(D,160,160),np.clip((rs(al_,160,160)-.5)*1.4+.5,0,1))
    put('n_ms',768,704,None,text(256,80,'ПІВНІЧ',88));put('n_ln',768,784,None,text(256,80,'ЛАНЦЮГ',89));put('kg',640,832,None,text(128,64,'25 т',90));put('num12',768,864,None,text(192,128,'12',91,1.2,.95));put('num07',640,896,None,text(128,128,'7',92,1.2,.95))
    # label of goods
    P=np.tile(col('b58a58'),(96,96,1));yy,xx=np.mgrid[0:96,0:96];P=P*(1+.05*nz(93,2,60,1.)[:96,:96])[...,None];P=mix(P,np.ones(3)*col('c9a878'),(np.abs(yy-48)<7)*1.);P=mix(P,np.ones(3)*col('e8e4da'),((xx>54)&(xx<86)&(yy>60)&(yy<86))*1.);put('box',0,960-0-0 if 0 else 0+0,None,None) if 0 else None;put('carton',0+0,960-0 if 0 else 928-0,P) if 0 else None
    return rgb,al,C
if __name__=='__main__':
    rgb,al,C=make();json_=__import__('json');json_.dump(C,open('cellp.json','w'));c=(np.clip(rgb,0,1)*255+.5).astype(np.uint8);h=(np.clip(al,0,1)*255+.5).astype(np.uint8);np.savez_compressed('tex/atlp.npz',c=c,h=h);from mktex import sv;sv('atlp',c,h,88)
    v=rgb*al[...,None]+np.array([.2,.25,.4])*(1-al[...,None]);Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save('../qk/_x.jpg',quality=92)
