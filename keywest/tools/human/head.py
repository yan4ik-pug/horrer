"""Голова з формул: форма r(кут, висота), шкіра, брови, щетина — усе своє. Метри, обличчя +z."""
import numpy as np
from scipy.interpolate import PchipInterpolator as Pc
from scipy.ndimage import gaussian_filter as gf, map_coordinates
Y0,Y1=1.485,1.7955
def G(d,s):return np.exp(-(d/s)**2)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
class Face:
    """параметри обличчя; f=0 чоловік, 1 жінка"""
    D=dict(f=0,jaw=1,chin=1,nose=1,nosew=1,noseh=0,lips=1,mouthw=1,cheek=1,brow=1,eye=1,eyey=0,slant=0,wide=1.03,long=.93,fat=0,age=.25,seed=1)
    def __init__(s,**k):
        s.__dict__.update({**s.D,**k});f=s.f;r=np.random.default_rng(s.seed);s.as_=r.normal(0,.0007,8)
        # плавний профіль для всього обличчя; рот, підборіддя й перенісся — лише посередині
        s.zf=Pc([1.485,1.52,1.548,1.560,1.572,1.585,1.610,1.65,1.69,1.72,1.74,1.76,1.775,1.787,1.7955],[.038-.003*f,.041-.003*f,.045-.002*f,.060,.0765+.001*s.chin-.002*f,.0815-.002*f,.0838-.001*f,.0832,.0850,.0893,.0880,.0800,.0655,.0415,.0005])
        s.zd=Pc([1.548,1.560,1.568,1.579,1.592,1.603,1.616,1.632,1.66,1.688,1.704,1.725],[0,.003,.0058*s.chin,.0072*s.chin-.001*f,.0010,.0035,.0030,.0015,0,0,.0026*(1-.6*f)*s.brow,0])
        s.zb=Pc([1.485,1.53,1.57,1.61,1.65,1.69,1.72,1.75,1.772,1.787,1.7955],[-.062+.006*f,-.058+.006*f,-.061+.005*f,-.074,-.092,-.102,-.104,-.097,-.076,-.047,-.0005])
        j=s.jaw*(1-.10*f)+s.fat*.12
        s.w=Pc([1.485,1.52,1.548,1.560,1.570,1.585,1.605,1.635,1.665,1.695,1.725,1.75,1.77,1.785,1.7955],np.array([.0570-.013*f,.0525-.011*f,.0512-.009*f,.0498-.007*f,.0520*j,.0562*j,.0612*j,.0685*(j*.4+.6),.0720*(.9+.1*s.cheek),.0745,.0765,.0735,.0615,.0405,.0005])*np.where(np.arange(15)>3,s.wide,1)*(1+s.fat*.04))
        s.ex=Pc([1.485,1.55,1.575,1.60,1.64,1.69,1.73,1.77,1.7955],[2.0,2.0,1.62,1.74,1.95,2.12,2.25,2.1,2.0])
    def base(s,th,y):
        a,z1,z2,e=s.w(y),s.zf(y),-s.zb(y),s.ex(y);S,C=np.abs(np.sin(th)),np.cos(th);zz=np.where(C>0,z1,z2);e=np.where(C>0,e,2.15);k=ss(-.25,.25,C);zz=z2*(1-k)+z1*k
        return ((S/np.maximum(a,1e-5))**e+(np.abs(C)/np.maximum(zz,1e-5))**e+1e-9)**(-1/e)
    def eyez(s):
        if not hasattr(s,'_ez'):P,_=s.pos(np.array([np.arcsin(.0315/.0815)]),np.array([1.6865+s.eyey]),False);s._ez=float(P[0,2])-.0122+.0036
        return s._ez
    def lidcurve(s,ux):
        t=np.clip(ux/.0150,-1,1);o=s.eye;sl=.0011*t+.0012*s.slant*t;up=.0040*o*(1+.12*s.f)*(1-np.abs(t+.10)**2.3/1.25).clip(0)**.9+sl;lo=.0036*o*(1-np.abs(t-.12)**2.5/1.32).clip(0)-sl*.9;e=ss(1.,.93,np.abs(ux/.0150));return up*e,lo*e
    def pos(s,th,y,det=True):
        """точка поверхні; деталі зсуваємо уздовж z та x"""
        r=s.base(th,y);x=r*np.sin(th);z=r*np.cos(th);f=s.f;fr=ss(.0,.5,np.cos(th));X=np.abs(x);sg=np.sign(x);dz=np.zeros_like(x);dy=np.zeros_like(x);dx=np.zeros_like(x);ey=1.6865+s.eyey
        yc=np.clip(y,1.548,1.725);dz+=s.zd(yc)*(y>1.548)*(y<1.725)*np.exp(-(X/np.interp(yc,[1.55,1.58,1.60,1.64,1.70,1.72],[.021,.019,.030,.034,.040,.045]))**2)
        # очниці, надбрівні дуги, вилиці
        ex=.0315
        dz-=.0066*np.exp(-(((X-ex+.001)/.0215)**2+((y-ey+.001)/.0155)**2));dz-=.0030*G(X-.0155,.007)*G(y-ey-.002,.009)
        dz+=.0042*(1-.72*f)*.6*s.brow*G(y-ey-.0195+.10*np.maximum(X-.03,0),.0075)*ss(.004,.014,X)*(1-ss(.036,.056,X));dz-=.0025*(1-f*.4)*G(X-.052,.014)*G(y-ey-.026,.018)
        dz+=.0030*s.cheek*G(X-.0425,.0185)*G(y-ey+.0275-.18*(X-.04),.0115);dx+=sg*.0028*s.cheek*G(X-.062,.016)*G(y-ey+.022,.013);dz-=(.0018-.0018*np.clip(s.fat,0,1)-.0006*f)*G(X-.045,.017)*G(y-1.620,.021)
        dz+=.004*s.fat*G(X-.03,.022)*G(y-1.62,.022)
        # ніс
        nb=1.6325-.001*s.nose+s.noseh;nt=ey+.005;t=np.clip((nt-y)/(nt-nb),0,1.0);L=.0212*s.nose*(1-.10*f)
        hp=np.interp(t,[0,.12,.3,.55,.78,.9,1.0],[.10,.13,.31,.58,.86,.93,.62]);wd=np.interp(t,[0,.25,.5,.75,.9,1],[.0088,.0086,.0096,.0108,.0116,.0112])*s.nosew
        up=ss(nt+.012,nt-.006,y);nbx=nb+.0028*np.clip(X/.013,0,1.4)**2;lo=ss(nbx-.0052,nbx+.0060,y);nz=L*hp*(.52*np.exp(-(X/(wd*.84))**2)+.48*np.exp(-(X/(wd*1.75))**2))*lo*up;dz+=nz;dz+=.0050*s.nose*np.exp(-((X/(.0088*s.nosew))**2+((y-nb-.0075)/.0082)**2)**1.2)
        dz+=.0104*s.nose*np.exp(-(((X-.0126*s.nosew)/.0056)**2+((y-nb-.0062)/.0064)**2)**1.25);dz-=.0016*G(X-.0200*s.nosew,.0030)*G(y-nb-.006,.0075)
        dz-=.0075*np.exp(-(((X-.0068*s.nosew)/.0036)**2+((y-nb+.0002)/.0026)**2)) # ніздрі
        # губи
        mw=.0238*s.mouthw*(1-.05*f);my=1.6080;q=np.clip(X/mw,0,1.3);line=my+.0009*np.cos(X/mw*7)*(1-q)+.0011*q**2;s.my=my;full=s.lips*(1+.18*f)
        ub=.0078*full*(1-np.clip(q,0,1)**1.9)**.9*(1-.18*G(X,.0035));lb=.0098*full*(1-np.clip(q,0,1)**2.3)
        U=(y-line)/np.maximum(ub,1e-4);Lw=(line-y)/np.maximum(lb,1e-4);in_=(q<1)
        dz+=in_*.0052*full*np.sqrt(np.clip(1-(2*np.clip(U,0,1)-.9)**2,0,1))*(U>0)*(U<1.3)*(1-q**4)*ss(1.02,.7,U);dz+=in_*.0060*full*np.sqrt(np.clip(1-(2*np.clip(Lw,0,1)-1)**2,0,1))*(Lw>0)*(1-q**4)
        dz+=.0030*G(X,mw*.95)*G(y-my,.0135);dz-=.0040*np.exp(-((y-line)/.00105)**2)*ss(1.12,.85,q);dz-=.0030*G(X-mw*1.06,.0045)*G(y-my+.0005,.0045)
        dz-=.0013*G(X,.0032)*ss(my+.007,my+.011,y)*ss(nb+.002,nb-.002,y);dz+=.0008*G(X-.0052,.0022)*ss(my+.007,my+.011,y)*ss(nb+.002,nb-.002,y)
        dz-=.0022*G(X,.017)*G(y-1.5925,.0050);dz+=.0036*s.chin*G(X,.0135)*G(y-1.5785,.0085);dz-=.0007*(1-f)*G(X,.0018)*G(y-1.578,.006)
        # носогубна складка, мішки
        nl=.0195+.55*np.clip(nb+.010-y,0,.05)*.85;dz-=(.0006+.0022*s.age)*G(X-nl,.0030)*ss(1.600,1.612,y)*ss(nb+.013,nb+.004,y);dz-=(.0004+.0014*s.age)*G(y-ey+.0135+3*(X-ex)**2*-6,.0022)*G(X-ex+.003,.013)
        # шия: кадик, м'язи
        dz+=.0045*(1-f)*G(X,.0085)*G(y-1.522,.0105);dz+=.0022*(1-.5*f)*G(X-.021-.35*np.clip(y-1.49,0,.07),.0065)*ss(1.555,1.53,y)
        x0=x;x=x+dx*fr;z=z+dz*fr
        # повіки лягають на очне яблуко
        if det:
            R=.0122;s.eR=R;s.ec=(ex,ey,s.eyez());ux,uy=X-ex,y-ey+.0002;d2=ux**2+uy**2;zl=s.ec[2]+np.sqrt(np.maximum((R+.0011)**2-d2,1e-9));k=ss(1.22,.70,np.sqrt((ux/.0168)**2+(uy/.0118)**2))*(fr>.2)
            al=s.lidcurve(ux);zl=zl+.0009*G(uy-al[0]-.0006,.0011)+.0007*G(uy+al[1]+.0006,.0010);z=z*(1-k)+zl*k;z=z-(.0024-.0008*s.age)*np.exp(-((uy-al[0]-.0036-.0004*(1-f))/.0012)**2)*ss(.0175,.012,np.abs(ux))*fr
        x=x+sum(a*np.sin(b*200*(y-1.6)+a*9e3) for a,b in zip(s.as_[:3],(.3,.6,.9)))*fr*.6
        # видовження обличчя
        y2=np.where(y<ey,ey+(y-ey)*(1+(s.long-1)*ss(1.54,1.6,y)),y)
        return np.stack([x,y2+dy,z],-1),dict(q=q,U=U,Lw=Lw,fr=fr,ey=ey,ex=ex,my=my,nb=nb,mw=mw)
def tnoise(shape,s,rng):
    n=gf(rng.normal(size=shape),s,mode='wrap');return n/n.std()
SKINS=dict(light=(226,178,150),fair=(233,190,166),tan=(202,150,116),olive=(188,140,104),brown=(141,94,66),dark=(92,60,44))
def u2th(u):
    """u 0..1 -> кут; спереду вдвічі більше текселів"""
    t=(u-.5)*2;return np.pi*(.52*t+.48*np.sign(t)*np.abs(t)**2.6)
_U=np.linspace(0,1,4001);_T=u2th(_U)
th2u=lambda t:np.interp(t,_T,_U)
def skin(F,S=1024,tone='light',hair=(46,30,22),beard=0,brow=1,makeup=0,fre=0):
    """текстура шкіри й карта висот мікрорельєфу"""
    rng=np.random.default_rng(F.seed+99);v,u=np.mgrid[0:S,0:S];u=(u+.5)/S;v=(v+.5)/S;th=u2th(u);y=Y1-(Y1-Y0)*v;P,m=F.pos(th,y);x,yy,z=P[...,0],y,P[...,2];X=np.abs(x);fr=m['fr'];ey,ex=m['ey'],m['ex']
    c=np.ones((S,S,3))*np.array(SKINS.get(tone,tone),float);D=np.mean(c[0,0])/200
    mix=lambda c,col,k:c*(1-k[...,None])+np.array(col,float)*k[...,None]
    n1=tnoise((S,S),38,rng);n2=tnoise((S,S),9,rng);n3=tnoise((S,S),1.3,rng);n4=tnoise((S,S),.6,rng)
    red=np.array(SKINS.get(tone,tone),float)*[1.0,.74,.70]
    bl=.24*G(X-.040,.017)*G(yy-ey+.030,.016)+.55*np.exp(-((X/.013)**2+((yy-m['nb']-.008)/.009)**2))+.18*G(yy-1.578,.01)*G(X,.016)+.35*G(X-.076,.006)*fr;c=mix(c,red,np.clip(bl*fr*(1-.45*(D<.6))+.05*n1*fr,0,.6))
    yel=np.array(SKINS.get(tone,tone),float)*[1.0,.96,.84];c=mix(c,yel,np.clip(.35*ss(ey+.022,ey+.045,yy)*fr+.06*n1,0,.4))
    c*=(1+.022*n1+.018*n2+.022*n3+.016*n4)[...,None]
    # очниці темніші, тінь під носом і губою, шия
    sh=1-.10*np.exp(-(((X-ex)/.019)**2+((yy-ey+.003)/.0115)**2)**1.2)-.16*G(X-.0165,.006)*G(yy-ey,.010)-.22*np.exp(-((X/.013)**2+((yy-m['nb']+.004)/.0045)**2))-.55*np.exp(-(((X-.0068*F.nosew)/.0032)**2+((yy-m['nb']+.0004)/.0021)**2))-.14*G(X,.016)*G(yy-1.5925,.0045)-.07*ss(1.572,1.556,yy)*fr*ss(1.50,1.55,yy)-.10*F.age*G(X-.0195-.5*np.clip(m['nb']+.01-yy,0,.05),.0025)*ss(1.60,1.612,yy)*ss(m['nb']+.013,m['nb']+.004,yy)
    c*=np.where(fr>0,1-(1-sh)*fr,1)[...,None]*np.array([1,1,1]);c=c*(1-(1-sh)*fr*.0)[...,None]
    # губи
    lipk=np.clip(np.maximum(ss(1.10,.88,m['U'])*(m['U']>=0),ss(1.08,.88,m['Lw'])*(m['Lw']>=0))*ss(1.03,.9,m['q']),0,1)*(fr>.3);base=np.array(SKINS.get(tone,tone),float);lipc=base*([.86,.60,.57] if F.f else [.89,.73,.69]) if not makeup else np.array([168,48,56])*(.55+.45*D)*1.0;lipk=gf(lipk,1.2);lw=1+.05*np.sin(x*2600+n2)*1
    lc=np.array(lipc)[None,None]*(lw*(1-.18*(m['U']>=0)+.06*G(m['Lw']-.45,.3)))[...,None];c=c*(1-.85*lipk[...,None])+lc*.85*lipk[...,None]
    ln=np.exp(-((yy-(m['my']+.0009*np.cos(X/m['mw']*7)*(1-m['q'])+.0011*m['q']**2))/.0009)**2)*ss(1.10,.9,m['q'])*(fr>.3);c*=(1-.72*ln)[...,None]
    ux=X-ex;uy=yy-ey+.0002;U_,L_=F.lidcurve(ux);hole=(uy<U_)&(uy>-L_)&(np.abs(ux)<.0150)&(fr>.3);rim=np.minimum(np.abs(uy-U_),np.abs(uy+L_))
    pk=G(uy+L_+.0004,.0011)*(np.abs(ux)<.0145)*.55+G(np.hypot(ux+.0138,uy+.0004),.0022)*.8;c=mix(c,base*[.92,.62,.58],np.clip(pk,0,.8)*(fr>.3));lash=np.exp(-(np.maximum(uy-U_,0)/(.0010 if not F.f else .0015))**2)*(uy>U_-.0008)*(np.abs(ux)<.0158)*(fr>.3);c=mix(c,(26,17,14),lash*(.62+.28*F.f));c=mix(c,(40,26,22),np.exp(-(np.maximum(-L_-uy,0)/.0006)**2)*(uy<-L_+.0006)*(np.abs(ux)<.015)*(fr>.3)*(.25+.2*F.f))
    c*=(1-.26*np.exp(-((uy-U_-.0036)/.0011)**2)*ss(.0175,.012,np.abs(ux))*(fr>.3))[...,None]
    if makeup:c=mix(c,base*[.62,.46,.42],.5*ss(.0085,.001,uy-U_)*(uy>U_)*ss(.018,.013,np.abs(ux))*(fr>.3))
    m['hole']=hole
    h=.35*n4+.55*n3*.6+.25*n2;h-=1.4*np.clip(n3-1.5,0,2)
    # зморшки
    for k in range(3):h-=F.age*2.2*G(yy-(ey+.036+k*.010+.0018*np.sin(x*70+k)),.0009)*ss(.05,.03,X)*fr
    for k in range(4):h-=F.age*2.*G((yy-ey)-(k-1.5)*.0042-(X-.047)*(k-1.5)*.28,.0006)*G(X-.053,.006)*fr
    h+=lipk*1.1*np.sin(x*3300+2*n2)
    if fre:
        for _ in range(500):
            a,b=rng.normal(0,.03),ey-.02+rng.normal(0,.013);k=np.exp(-((x-a)**2+(yy-b)**2)/(rng.uniform(.0005,.0009))**2)*fr
            if k.max()>.1:c=mix(c,base*[.78,.62,.5],k*rng.uniform(.2,.55)*fre)
    from PIL import Image,ImageDraw
    # волосинки: малюємо відрізками у координатах текстури
    def strands(pts,dirs,lens,w,col,al):
        im=Image.new('L',(S*2,S*2),0);d=ImageDraw.Draw(im)
        for (px,py),(dx_,dy_),l in zip(pts,dirs,lens):
            q=[];
            for t in np.linspace(0,1,5):q.append(((px+dx_*l*t)*S*2,(py+dy_*l*t+ .25*l*t*t)*S*2))
            d.line(q,fill=255,width=w)
        return np.asarray(im.resize((S,S),Image.LANCZOS)).astype(float)/255*al
    toU=lambda xx:th2u(np.arcsin(np.clip(xx/.083,-1,1)));toV=lambda yv:(Y1-yv)/(Y1-Y0)
    pts=[];dr=[];ln_=[]
    for s_ in(-1,1):
        for _ in range(int((390 if F.f else 330)*brow)):
            t=rng.beta(1.15,1.25);xx=.0115+.037*t;yc=ey+.0165+.0085*np.sin(np.clip(t,0,1)*2.25)*(1 if F.f else .72)-.0055*max(0,t-.72)*4*.25;wv=(.0036 if not F.f else .0026)*(1-.72*t)*min(1,.5+t*3);yv=yc+rng.uniform(-1,1)*wv;pts.append((toU(s_*xx),toV(yv)));a=(1.15-1.25*t)+rng.normal(0,.16);dr.append((s_*np.cos(a),-np.sin(a)));ln_.append(rng.uniform(.013,.022))
    k=strands(pts,dr,ln_,2,0,1);c=mix(c,np.array(hair)*.8,np.clip(gf(k,.5)*.62+gf(k,4)*.42,0,.82))
    if beard:
        lm=np.maximum.reduce([ss(1.612,1.598,yy)*ss(.074,.066,X)*ss(1.542,1.56,yy),G(yy-(m['my']+.0125),.0062)*ss(.030,.024,X),ss(1.645,1.60,yy)*ss(.052,.064,X)*ss(1.545,1.56,yy)])*fr;lm*=1-np.clip(lipk*1.5,0,1);lm*=ss(.004,.010,np.abs(yy-1.5935)+.5*X) if beard<.7 else 1;d=np.clip(lm*(1+.15*n2),0,1)
        c=mix(c,np.array(hair)*.55+base*.28,d*.50*min(beard*1.4,1));N=int(26000*beard);U_,V_=rng.uniform(.1,.9,N),rng.uniform(.4,.85,N);I=(V_*S).astype(int),(U_*S).astype(int);keep=rng.uniform(size=N)<d[I];U_,V_=U_[keep],V_[keep];n=len(U_);L=.0028+.0075*max(0,beard-.35);k=strands(list(zip(U_,V_)),[(rng.normal(0,.35)+(a-.5)*.6,1) for a in U_],rng.uniform(.5,1.3,n)*L,1 if beard<.5 else 2,0,1);c=mix(c,np.array(hair)*.8,np.clip(k*(.30+.6*max(0,beard-.4)),0,.8));h+=k*1.5
    return np.clip(c,0,255),h,dict(P=P,lip=lipk,**m)
def normal_map(h,S,k=1.):
    gx=np.gradient(h,axis=1);gy=np.gradient(h,axis=0);n=np.stack([-gx*k,gy*k,np.ones_like(h)],-1);return (n/np.linalg.norm(n,axis=-1,keepdims=True)*.5+.5)*255
def mesh(F,nu=88,nv=96):
    """сітка голови; рядки густіші на обличчі"""
    d=np.interp(np.linspace(Y0,Y1,800),[Y0,1.54,1.57,1.70,1.73,1.77,Y1],[.35,.5,1.3,1.35,.7,.8,2.2]);cd=np.cumsum(d);cd=(cd-cd[0])/(cd[-1]-cd[0]);ys=np.interp(np.linspace(0,1,nv+1),cd,np.linspace(Y0,Y1,800));us=np.linspace(0,1,nu+1)
    u,y=np.meshgrid(us,ys);P,_=F.pos(u2th(u),y);P=P.reshape(-1,3);uv=np.stack([u,(Y1-y)/(Y1-Y0)],-1).reshape(-1,2);I=[]
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;b=a+1;c=a+nu+1;e=c+1;I+=[(a,b,e),(a,e,c)]
    return dict(p=P,uv=uv,i=np.array(I))
