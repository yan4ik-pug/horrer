"""wood, metal, cloth, tiles, concrete and the neutral layer"""
from tn import *
def wood(s=150,rows=8,paint=0):
    r=rng(s);y,x=np.mgrid[0:N,0:N];ph=N/rows;row=(y//ph).astype(int);v=(y%ph)
    off=(r.random(rows)*N).astype(int);cut=(r.random((rows,2))*N).astype(int);cut[:,1]=(cut[:,0]+N*(.38+.24*r.random(rows)))%N
    e=np.minimum(v,ph-v);dx=np.full((N,N),1e3)
    for k in range(2): q=np.abs(((x-cut[row,k]+N/2)%N)-N/2);dx=np.minimum(dx,q)
    seg=(((x-cut[row,0])%N)>=((cut[row,1]-cut[row,0])%N)).astype(int);pid=row*2+seg;e2=np.minimum(e,dx+0.)
    # a clean seam between the boards; where two boards meet end to end only a thin dark line
    gap=ss(.9,2.9,e+nz(s+1,4,60,1.2,ax=(1,3))*.55);jn=1-ss(.5,1.7,dx+nz(s+11,20,200,1.)*.18)
    g=np.zeros((N,N));kn=np.zeros((N,N));W=nz(s+2,1,20,1.5,ax=(2.4,.6))*9
    base=nz(s+3,2,900,.75,ax=(20,1.));fine=nz(s+4,20,3000,.35,ax=(30,1.));sh=np.stack([np.arange(N)]*rows)
    Y=(y+pid*137+W)%N;X=(x+off[row])%N;g=ndi.map_coordinates(base,[Y,X],order=1,mode='grid-wrap');f=ndi.map_coordinates(fine,[(y+pid*61)%N,X],order=1,mode='grid-wrap')
    for i in range(rows*2):
        cx,cy=r.random()*N,(i%rows+.25+.5*r.random())*ph;d=np.hypot(((x-cx+N/2)%N-N/2)*.55,(y-cy));q=np.exp(-(d/11.)**2);kn=np.maximum(kn,q*(r.random()<.8));g+=np.sin(d*.55)*np.exp(-(d/34.)**2)*1.2
    a=nz(s+5,2,30,1.2,ax=(1.6,.6));crk=ss(1.35,2.2,nz(s+6,3,900,.8,ax=(16,1.)))*ss(-.4,1.,a)
    tone=r.random(rows*2)[pid];L=1+.085*g+.05*f+.05*a-.33*crk-.42*kn
    c=ramp(tone,[(0,'8b6b4a'),(.35,'9d7d5a'),(.7,'ac8d69'),(1,'957a5d')]);grey=ss(-.2,1.7,nz(s+7,2,14,1.2)+.3*g);c=mix(c,col('a79c8a'),grey*.55);rgb=c*L[...,None]
    h=gap*(.62+.05*g+.04*f-.20*crk+.06*(tone-.5)+.05*np.minimum(e2/12,1)-.17*jn)+(1-gap)*.05
    for i in range(rows):
        for k in range(2):
            for sx in(-11,11):
                for fy in(.24,.76):
                    d=np.hypot((x-(cut[i,k]+sx)+N/2)%N-N/2,y-(i+fy)*ph);q=ss(4.4,2.8,d);rgb=mix(rgb,col('4a4038'),q);h=h+q*.06;rs=np.exp(-(d/9.)**2)*.35*(1-q);rgb=mix(rgb,rgb*np.array([.62,.5,.42]),rs)
    if paint:
        p=nz(s+8,3,160,1.1,ax=(1.7,.6))+.35*g+.8*np.exp(-e2/7.)-.25;chip=ss(.92,1.10,p);pc=(np.array([.80,.80,.785])*(1+.03*a+.02*f)[...,None])*(1-.10*ss(.3,1.6,nz(s+9,2,60,1.2)))[...,None];rgb=mix(pc,rgb*.92,chip);h=h+.05*(1-chip)*gap
    rgb=rgb*(1-.52*jn)[...,None];rgb=mix(np.array(col('33271c')),rgb,gap);return rgb*cav(h,4,.7)[...,None],h
def pwood(): return wood(170,8,1)
def metal(s=190):
    a=nz(s,2,14,1.3);b=nz(s+1,20,200,.8);sc=np.zeros((N,N));r=rng(s+2)
    from PIL import Image,ImageDraw
    im=Image.new('L',(N*2,N*2),0);d=ImageDraw.Draw(im)
    for i in range(150):
        x,y=r.random(2)*N*2;l=r.random()**2*150+12;t=r.normal()*.5+(np.pi/2 if r.random()<.3 else 0);d.line([x,y,x+np.cos(t)*l,y+np.sin(t)*l],fill=int(60+150*r.random()),width=2 if r.random()<.8 else 4)
    q=np.asarray(im).astype(float)/255;q=np.maximum(np.maximum(q[:N,:N],q[N:,:N]),np.maximum(q[:N,N:],q[N:,N:]));sc=blur(q,.7)
    p=nz(s+3,3,90,1.25);rust=ss(1.75,2.05,p+.12*b);rim=ss(1.3,1.8,p+.12*b)*(1-rust);dent=nz(s+4,3,18,1.5)
    pc=np.array([.70,.70,.69])*(1+.035*a+.018*b)[...,None];pc=mix(pc,np.array([.86,.86,.85]),sc*.5);rc=ramp(ss(-1.8,1.8,nz(s+5,10,200,.8)),[(0,'46301f'),(.45,'6a4228'),(.8,'875333'),(1,'9c6b45')]);rgb=mix(pc,rc,rust);rgb=mix(rgb,rgb*np.array([.90,.80,.70]),rim*.8);st=ss(.5,2.1,nz(s+6,3,120,1.,ax=(.5,6)));rgb*=(1-.13*st)[...,None]
    h=.5+.05*dent+.02*b-.10*sc-.22*rust+.06*rust*b;return rgb*cav(h,5,.6)[...,None],h
def corr(s=210,n=14):
    y,x=np.mgrid[0:N,0:N];w=(np.sin(x/N*2*np.pi*n)*.5+.5);w=w**.8;a=nz(s,2,14,1.3);b=nz(s+1,20,200,.8);p=nz(s+2,3,110,1.3,ax=(.8,2.2));lap=np.minimum(y%(N//2),0+N//2-y%(N//2));edge_=np.exp(-lap/14.)
    rust=ss(1.45,1.95,p+.18*b+.9*edge_);st=ss(.5,1.9,nz(s+3,2,90,1.,ax=(.45,7)));pc=np.array([.70,.705,.70])*(1+.04*a+.02*b)[...,None]*(.80+.22*w)[...,None];rc=ramp(ss(-1.8,1.8,nz(s+4,10,200,.8)),[(0,'46301f'),(.45,'6a4228'),(.8,'875333'),(1,'9c6b45')])*(.75+.3*w)[...,None];rgb=mix(pc,rc,rust);rgb=mix(rgb,rgb*np.array([.86,.74,.62]),st*.7*(1-rust))
    seam=ss(3.4,1.4,lap);h=.12+.72*w+.015*b-.05*rust;h=h-.25*seam;rgb*=(1-.5*seam)[...,None]
    for i in range(n):
        for yy in (30,N//2+30):
            if i%2==0: d=np.hypot((x-((i+.25)*N/n)+N/2)%N-N/2,y-yy);q=ss(6.,4.2,d);h=h+q*.09;rgb=mix(rgb,rgb*.74,q)
    return rgb*cav(h,12,.35)[...,None],h
def cloth(s=230):
    y,x=np.mgrid[0:N,0:N];t=170;u=np.sin(x/N*np.pi*2*t),np.sin(y/N*np.pi*2*t);ck=np.sign(np.sin(x/N*np.pi*2*t/2)*np.sin(y/N*np.pi*2*t/2));w=np.where(ck>0,np.abs(u[0]),np.abs(u[1]));a=nz(s,2,12,1.4);b=nz(s+1,60,400,.4);sl=nz(s+2,3,300,.6,ax=(.05,1.))*.5+nz(s+3,3,300,.6,ax=(1.,.05))*.5;st=ss(.4,1.9,nz(s+4,2,24,1.3))
    L=.80+.030*a+.055*(w-.6)+.02*b+.035*sl;rgb=np.array([1.,.985,.955])*L[...,None];rgb=mix(rgb,rgb*np.array([.86,.80,.70]),st*.6);h=.5+.12*w+.05*sl+.10*a;return rgb,h
def tiles(s=250,n=8):
    y,x=np.mgrid[0:N,0:N];p=N/n;u,v=(x%p)/p-.5,(y%p)/p-.5;ti=(y//p).astype(int)*n+(x//p).astype(int);r=rng(s);R_=np.hypot(u,v);th=np.arctan2(v,u);cu,cv=np.abs(u),np.abs(v)
    W,B,D,T,Y=col('e6e1d2'),col('2f5f9a'),col('1d3d6e'),col('3c8f94'),col('c99a45');c=np.ones((N,N,3))*W
    star=R_-(.30+.065*np.cos(8*th));c=mix(c,B,ss(.012,-.012,star));ring=np.abs(R_-.215)-.012;c=mix(c,W,ss(.008,-.008,ring));pet=R_-(.155+.05*np.cos(4*th));c=mix(c,T,ss(.01,-.01,pet));c=mix(c,Y,ss(.01,-.01,R_-.062));cr=np.hypot(cu-.5,cv-.5)-(.175+.03*np.cos(4*np.arctan2(cv-.5,cu-.5)));c=mix(c,D,ss(.012,-.012,cr));c=mix(c,Y,ss(.01,-.01,np.hypot(cu-.5,cv-.5)-.085));ln=np.abs(np.maximum(cu,cv)-.455)-.008;c=mix(c,B,ss(.006,-.006,ln)*(cr>.0))
    e=np.minimum(np.minimum(x%p,p-x%p),np.minimum(y%p,p-y%p));k=ss(1.2,3.6,e+nz(s+1,10,120,1.)*.5);a=nz(s+2,3,60,1.1);tn_=(r.random(n*n)-.5)[ti];chip=ss(1.5,1.8,nz(s+3,8,80,1.1)+1.2*np.exp(-e/6.)*(r.random(n*n)<.45)[ti]);rgb=c*(.93+.035*a+.12*tn_)[...,None];rgb=mix(rgb,col('b79f7c')*(1+.05*nz(s+4,30,300,.6))[...,None],chip);rgb=mix(np.ones(3)*col('8d7f68'),rgb,k);rgb*=(1-.12*ss(.4,1.8,nz(s+5,2,30,1.2)))[...,None];h=k*(.6+.12*tn_+.05*np.minimum(e/16,1)-.28*chip)+.1*(1-k);return rgb*cav(h,5,.5)[...,None],h
def conc(s=270):
    a=nz(s,1.5,8,1.4);b=nz(s+1,8,70,1.1);c=nz(s+2,60,500,.4);pit=ss(1.9,2.5,nz(s+3,40,300,.6));cr=cracks(s+4,(3,3),1.2,.32,34);st=ss(.4,1.9,nz(s+5,2,80,1.1,ax=(.6,5)));agg=ss(1.1,1.7,nz(s+6,70,300,.5))*.5
    L=.64+.035*a+.022*b+.016*c-.13*pit-.20*cr;rgb=mix([1.,.985,.955],[.965,.975,.98],ss(-1.3,1.3,a))*L[...,None];rgb=mix(rgb,rgb*np.array([.80,.76,.70]),st*.55);rgb=mix(rgb,rgb*1.08,agg);h=.5+.05*a+.04*b+.03*c-.32*pit-.30*cr;return rgb*cav(h,5,.8)[...,None],h
def plain(s=290):
    a=nz(s,2,12,1.3);b=nz(s+1,10,90,1.);c=nz(s+2,80,500,.4);L=.86+.022*a+.016*b+.010*c;return np.array([1.,1.,1.])*L[...,None],.5+.05*b+.03*c
