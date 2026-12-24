"""small pictures of the winter base: signs, stripes, pine branch, net, screens, map"""
from atlp import *
from scipy import ndimage as ndi
import atlp
def pine(n=512,s=3):
    """branch of a spruce with snow on it, grows to the right from the left edge"""
    k=3;L=Image.new('L',(n*k,n*k//2),0);S=Image.new('L',(n*k,n*k//2),0);C=Image.new('RGB',(n*k,n*k//2),(44,62,46));d=ImageDraw.Draw(L);c=ImageDraw.Draw(C);e=ImageDraw.Draw(S);r=rng(s);W_,H_=n*k,n*k//2;m=H_/2
    def twig(x0,y0,a,l,w,dep):
        N_=max(5,int(l/14/k*1.6));pts=[]
        for i in range(N_+1): t=i/N_;pts.append((x0+math.cos(a)*l*t,y0+math.sin(a)*l*t*(1-(.24*t if dep else 0))))
        d.line(pts,fill=255,width=int(w));c.line(pts,fill=(74,54,38),width=int(w))
        q=int(l/(3.0*k))
        for i in range(q):
            t=(i+.5)/q;x=x0+math.cos(a)*l*t;y=y0+math.sin(a)*l*t*(1-(.24*t if dep else 0));nl=(27+11*r.random())*k*(1-.45*t)*(.80 if dep else 1)
            for sg in (-1,1):
                b=a+sg*(.62+.35*r.random());g=r.random();cc=(int(26+38*g),int(52+54*g),int(38+30*g));z=(x+math.cos(b)*nl,y+math.sin(b)*nl);d.line([(x,y),z],fill=255,width=int(2.6*k));c.line([(x,y),z],fill=cc,width=int(3.4*k))
        return pts
    M_=twig(6,m,0,W_*.93,9*k,0);tw=[]
    for i in range(12):
        t=.05+.88*i/12;x=6+W_*.93*t;l=W_*.33*(1-t)**.8+18*k
        for sg in (-1,1): tw.append((t,twig(x+r.random()*9*k,m,sg*(.80-.22*t),l*(.86+.28*r.random()),5*k,1)))
    # snow lies on the twigs in lumps
    for t,p in tw+[(0,M_)]*2:
        for i in range(len(p)-1):
            for j in range(3):
                f=(j+r.random())/3;x=p[i][0]+(p[i+1][0]-p[i][0])*f;y=p[i][1]+(p[i+1][1]-p[i][1])*f;R=(3.2+5.2*r.random())*k*(1.15-.6*i/len(p))
                if r.random()<.50: e.ellipse([x-R*1.35,y-R*.8,x+R*1.35,y+R*.8],fill=255)
    f=lambda I:np.asarray(I.resize((n,n//2),Image.LANCZOS))/255.
    A,S_,C_=f(L),f(S),f(C);S_=blur(S_,1.1);nn=blur(rng(s+1).normal(size=S_.shape),1.6);nn/=nn.std();sn=ss(.42,.60,S_+.10*nn);sh=blur(S_,4);w=mix(col('b9c9dc')*np.ones(3),col('fbfdff'),np.clip(.25+1.6*(sn-sh)+.35+.12*nn,0,1));rgb=mix(C_,w,sn);A=np.maximum(ss(.18,.55,A),sn);bg=rgb[A>.5].mean(0);rgb=mix(np.tile(bg,(n//2,n,1)),rgb,ss(.05,.4,A));return rgb,A
def net(n=192,s=5):
    """camouflage net of the winter: rags of cloth on a mesh"""
    r=rng(s);e,i,o,m=vor((13,13),s,1.,n=n*2);v=r.random(m);k=(v<.80)[i];cc=np.array([col(q) for q in ('e6ebee','c3ccd0','8d9690','6d7565')])[(r.integers(0,4,m))[i]];w=nz(s+1,6,60,1.,n=n*2);a=ss(1.2,2.8,e+w*1.4)*k;y,x=np.mgrid[0:n*2,0:n*2];g=np.minimum(np.minimum(x%28,28-x%28),np.minimum(y%28,28-y%28));a=np.maximum(a,ss(2.4,1.2,g));rgb=mix(col('5a6054')*np.ones(3),cc*(1+.10*w)[...,None],ss(1.2,2.8,e+w*1.4)*k)
    f=lambda A:np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((n,n),Image.LANCZOS))/255.;return f(rgb),f(a)
def radar(n=128):
    """round green screen"""
    y,x=np.mgrid[0:n,0:n];u,v=(x-n/2+.5)/(n/2),(y-n/2+.5)/(n/2);R=np.hypot(u,v);a=np.arctan2(v,u);q=np.tile(col('0b2a1c'),(n,n,1));sw=((a-.8)%(2*np.pi))/(2*np.pi);q=q+np.array([.10,.55,.26])*(np.clip(sw*1.6-.6,0,1)**2)[...,None]*.9
    for z in (.3,.6,.9): q=q+np.array([.12,.55,.28])*(np.exp(-((R-z)/.014)**2))[...,None]*.8
    q=q+np.array([.12,.5,.26])*(np.exp(-(u/.012)**2)+np.exp(-(v/.012)**2))[...,None]*.5
    for z,b,w in ((.5,.4,.05),(.72,-.9,.04),(.34,2.4,.045),(.8,.9,.035)): q=q+np.array([.55,1.,.6])*np.exp(-((u-z*math.cos(b))**2+(v-z*math.sin(b))**2)/w**2)[...,None]
    return mix(q,np.ones(3)*col('2a2e2c'),ss(.95,.99,R))
def graph(w=128,h=96,s=3):
    y,x=np.mgrid[0:h,0:w];q=np.tile(col('10202c'),(h,w,1));q=q+np.array([.10,.22,.28])*((x%16==0)|(y%16==0))[...,None];r=rng(s)
    for c,k in (((.4,.95,.6),1),((.95,.75,.3),2),((.35,.7,1.),3)): f=h*(.28*k-.04)+h*.12*np.sin(x*.05*k+r.random()*6)+h*.06*np.sin(x*.19+r.random()*6);q=q+np.array(c)*np.exp(-((y-f)/1.0)**2)[...,None]*.9
    return q
def keys(w=192,h=64,s=4):
    """panel with buttons, small lamps and dials"""
    r=rng(s);q=np.tile(col('8a938f'),(h,w,1))*(1+.03*r.normal(size=(h,w)))[...,None];y,x=np.mgrid[0:h,0:w]
    for i in range(12):
        for j in range(3):
            X,Y=6+i*9,8+j*11;c=('d8d4c4','c43a2a','3a8a4a','d8a624','2f5f86','d8d4c4','d8d4c4')[int(r.integers(7))];q[Y:Y+7,X:X+6]=col(c);q[Y+6:Y+7,X:X+6]*=.6
    for i in range(3): R=np.hypot(x-(130+i*22),y-20);q=mix(q,np.ones(3)*col('e8e6da'),ss(9.5,8.5,R));q=mix(q,np.ones(3)*col('20201e'),ss(1.6,.8,np.abs(R-9)));a=.6+i*.9;q=mix(q,np.ones(3)*col('b8301f'),ss(1.4,.6,np.abs((x-(130+i*22))*math.sin(a)-(y-20)*math.cos(a)))*(R<7)*(((x-(130+i*22))*math.cos(a)+(y-20)*math.sin(a))>0))
    for i in range(14): X=8+i*13;q[46:58,X:X+2]=col('2a2c2e');q[(48+int(r.integers(6))):,X-2:X+4][:4]=col('d8d4c4')
    return q
def wmap(w=256,h=160,s=8):
    """map of the mountains with contour lines, roads and marks"""
    a=np.asarray(Image.fromarray(nz(s,1.2,9,2.)[:512,:820].astype(np.float32)).resize((w*2,h*2),Image.BICUBIC));a=(a-a.min())/(a.max()-a.min());q=ramp(a,[(0,'9fc0c8'),(.22,'bfcf9f'),(.45,'d8d6a8'),(.7,'d9b98a'),(1,'f0ece4')]);f=np.abs(((a*22)%1)-.5);g=np.hypot(*np.gradient(a*22))+1e-4;q=mix(q,q*.62,ss(1.2,.4,(.5-f)/g)*.8);y,x=np.mgrid[0:h*2,0:w*2];q=mix(q,np.ones(3)*col('7a8aa0'),((x%64<1.5)|(y%64<1.5))*.45)
    im=Image.fromarray((np.clip(q,0,1)*255).astype(np.uint8));d=ImageDraw.Draw(im);d.line([(20,260),(120,220),(190,150),(300,170),(400,90),(490,60)],fill=(168,52,40),width=5);d.line([(190,150),(170,60),(230,10)],fill=(168,52,40),width=4);d.ellipse([282,152,318,188],outline=(32,60,130),width=5);d.ellipse([382,72,418,108],outline=(184,48,31),width=5);d.polygon([(110,205),(130,205),(120,186)],fill=(32,60,130));d.rectangle([3,3,w*2-4,h*2-4],outline=(60,60,60),width=4);return np.asarray(im.resize((w,h),Image.LANCZOS))/255.
def heli(n=192):
    """H in a ring"""
    im=Image.new('L',(n*3,n*3),0);d=ImageDraw.Draw(im);z=n*3;d.ellipse([10,10,z-11,z-11],outline=255,width=34);d.rectangle([z*.28,z*.22,z*.38,z*.78],fill=255);d.rectangle([z*.62,z*.22,z*.72,z*.78],fill=255);d.rectangle([z*.3,z*.45,z*.7,z*.55],fill=255);a=np.asarray(im.resize((n,n),Image.LANCZOS))/255.;r=rng(4);k=blur(r.normal(size=(n,n)),1.8);k/=k.std();m=blur(r.normal(size=(n,n)),11);m/=m.std();return np.tile(col('e8c23a'),(n,n,1)),a*(1-ss(.9,1.5,k*.7+m*.75))
def ice(w=256,h=64,s=6):
    """icicles under an eave"""
    r=rng(s);y,x=np.mgrid[0:h*3,0:w*3];a=np.zeros((h*3,w*3));L=np.zeros((h*3,w*3));p=6
    while p<w*3-10: l=(12+44*r.random()**1.7)*3;b=(3+3.2*r.random())*3*(.6+l/170);t=np.clip(1-y/l,0,1);k=ss(1.,-1.,(np.abs(x-p)-b*t*.55)/1.2)*(y<l);a=np.maximum(a,k);L=np.where(k>.4,.72+.28*np.clip((x-p)/(b*.5+1e-3),-1,1)*-.6+.2*(y/l),L);p+=b*(1.1+1.2*r.random())
    a=np.maximum(a,(y<9+4*np.sin(x*.03))*1.);L=np.where(L==0,.95,L);f=lambda A:np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS))/255.;return mix(col('8fb0c8')*np.ones(3),col('f6fbff'),f(L)),f(a)
def wire(w=320,h=64):
    """coil of sharp wire seen from the side"""
    k=4;L=Image.new('L',(w*k,h*k),0);d=ImageDraw.Draw(L);r=rng(9);R=h*k/2-6;n=11;st=w*k/n
    for i in range(-2,n+2):
        cx=(i+.5)*st+r.uniform(-4,4)*k*.5;q=[]
        for a in np.linspace(0,2*np.pi,60): q.append((cx+math.cos(a)*R*.86,h*k/2+math.sin(a)*R*(.95+.02*math.sin(i))))
        d.line(q,fill=255,width=int(1.5*k))
        for a in np.linspace(0,2*np.pi,13)[:-1]+r.random(): x,y=cx+math.cos(a)*R*.86,h*k/2+math.sin(a)*R*.95;b=r.random()*3;[d.line([(x-math.cos(b+u)*3.4*k,y-math.sin(b+u)*3.4*k),(x+math.cos(b+u)*3.4*k,y+math.sin(b+u)*3.4*k)],fill=255,width=int(1.0*k)) for u in (0,1.4)]
    a=np.asarray(L.resize((w,h),Image.LANCZOS))/255.;a=ss(.12,.42,a);n_=blur(rng(3).normal(size=(h,w)),1.2);n_/=n_.std();return mix(col('8a9096'),col('c4c9cc'),np.clip(.45+.3*n_,0,1)),a
def tread(w=192,h=64):
    """one rut of a wheel pressed into the snow, along x"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;f=lambda A:np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS))/255.
    def N_(s,sx,sy): n=ndi.gaussian_filter(rng(s).normal(size=(h*2,w*2)),(sy*2,sx*2),mode='wrap');return n/n.std()
    d=np.abs(y-h/2)+1.6*N_(6,7,2);u=(x+np.abs(y-h/2)*.7)%12;b=ss(0,1.4,u-2.4)*ss(0,1.4,10.4-u)*ss(0,1.4,np.abs(y-h/2)-1.6);a=ss(28.5,25.5,d);rim=ss(20.5,24.,d);c=np.clip(.30+.34*b+.08*N_(7,2,2)+.10*N_(8,16,5),0,1);c=c*(1-rim)+(.92+.05*N_(9,2,2))*rim
    return mix(col('8e9eb2'),col('dbe5ee'),f(c)),f(a)
def make():
    """boxes are laid in rows by their height"""
    B,al,C0=atlp.make();I={}
    keep='A B haz line liney arrow stop code mesh grate glass glassO post1 post2 num07 grass s_smoke n_atl'.split()+['d%d'%i for i in range(10)]
    for k in keep: x,y,w,h=C0[k];I[k]=(B[y:y+h,x:x+w],al[y:y+h,x:x+w])
    one=lambda A:(A,np.ones(A.shape[:2]))
    I['pine']=pine(512,3);I['net']=net(176);I['scr']=one(radar());I['scr2']=one(graph());I['keys']=one(keys());I['map']=one(wmap());I['heli']=heli(160);I['ice']=ice();I['wire']=wire();I['tread']=tread()
    S=lambda k,w,h,*a:I.__setitem__(k,one(sgn(w,h,*a)))
    S('s_base',320,96,[('ВІЙСЬКОВА БАЗА',1.5),('«ВЕРШИНА»',1.)],'3a4a3a','e8e6da',111);S('s_kpp',128,64,[('КПП',1)],'b8301f','f4efe2',112);S('s_ang',192,64,[('АНГАР 1',1)],'2f4a5f','e8e6da',113);S('s_bun',192,64,[('БУНКЕР',1)],'8a2f22','f0e6d0',114);S('s_fuel',192,64,[('ПАЛЬНЕ',1.2),('НЕ ПАЛИТИ',.8)],'d8a624','201f1c',115);S('s_zone',256,96,[('ЗАБОРОНЕНА ЗОНА',1.2),('ПРОХІД ЗА ПЕРЕПУСТКАМИ',.62)],'f0ede2','b8301f',116)
    S('s_kaz',192,64,[('КАЗАРМА',1)],'3a4a3a','e8e6da',117);S('s_shtab',160,64,[('ШТАБ',1)],'2f4a5f','e8e6da',118);S('s_mast',256,64,[('МАЙСТЕРНЯ',1)],'3a4a3a','e8e6da',119);S('s_garg',192,64,[('ГАРАЖ',1)],'3a4a3a','e8e6da',120);S('s_ice',128,64,[('ОБЕРЕЖНО',1),('ОЖЕЛЕДИЦЯ',1)],'d8a624','201f1c',121)
    I['tpusk']=(np.full((64,192,3),1.),text(192,64,'ПУСК',61,1.));I['tb07']=(np.full((96,128,3),1.),text(128,96,'07',62,1.));I['tb21']=(np.full((96,128,3),1.),text(128,96,'21',63,1.))
    n=1024;rgb=np.full((n,n,3),.5);A_=np.zeros((n,n));C={};sky=[(0,0,n)]
    for k in sorted(I,key=lambda k:(-I[k][1].shape[0],-I[k][1].shape[1])):
        h,w=I[k][1].shape;best=None
        for i in range(len(sky)):
            x=sky[i][0]
            if x+w>n: break
            y=0;j=i;r_=w
            while r_>0: y=max(y,sky[j][1]);r_-=sky[j][2];j+=1
            if y+h<=n and (best is None or (y+h,x)<best): best=(y+h,x)
        assert best,(k,w,h);y,x=best[0]-h,best[1];N_=[]
        for a,b,l in sky:
            if a+l<=x or a>=x+w: N_.append((a,b,l));continue
            if a<x: N_.append((a,b,x-a))
            if a+l>x+w: N_.append((x+w,b,a+l-x-w))
        N_.append((x,y+h,w));N_.sort();sky=[]
        for q in N_:
            if sky and sky[-1][1]==q[1]: sky[-1]=(sky[-1][0],q[1],sky[-1][2]+q[2])
            else: sky.append(q)
        rgb[y:y+h,x:x+w]=I[k][0];A_[y:y+h,x:x+w]=I[k][1];C[k]=(int(x),int(y),int(w),int(h))
    print('height',max(q[1] for q in sky));return rgb,A_,C
if __name__=='__main__':
    rgb,al,C=make();json_=__import__('json');json_.dump(C,open('cellb.json','w'));c=(np.clip(rgb,0,1)*255+.5).astype(np.uint8);h=(np.clip(al,0,1)*255+.5).astype(np.uint8);np.savez_compressed('tex/atlb.npz',c=c,h=h);from mktex import sv;sv('atlb',c,h,88)
    v=rgb*al[...,None]+np.array([.2,.25,.4])*(1-al[...,None]);Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save('../qk/_x.jpg',quality=92)
