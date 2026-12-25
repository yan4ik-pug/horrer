"""surfaces of the steel works"""
from tn import *
from tx3 import _rust
def rivet(s=910,nx=2,ny=4):
    """old steel plates on rivets: furnaces, ladles, tanks, waggons. 2 m"""
    y,x=np.mgrid[0:N,0:N].astype(float);ph=N/ny;j=(y//ph).astype(int);pw=N/nx;X=(x+(j%2)*pw*.5)%N;i=(X//pw).astype(int);u,v=X%pw,y%ph;ID=j*nx+i;r=rng(s);tn_=.90+.20*r.random(nx*ny)[ID]
    a,b,c=nz(s,2,14,1.3),nz(s+1,20,220,.8),nz(s+2,3,60,1.2);seam=np.minimum(np.minimum(u,pw-u),np.minimum(v,ph-v));sm=ss(5.,1.5,seam);lap=ss(44.,41.,np.minimum(v,ph-v))*.0
    P=[];d=np.full((N,N),1e9)
    for q in (22.,):
        for (t,L,k) in ((u,pw,v),(v,ph,u)):
            m=round((ph if L==pw else pw)/42.);st=(ph if L==pw else pw)/m;w=(k%st)-st/2
            for e in (q,L-q): d=np.minimum(d,np.hypot(t-e,w))
    rv=ss(8.6,6.2,d);dome=np.sqrt(np.clip(1-(d/8.6)**2,0,1));sh=ss(16.,8.,d)*(1-rv)
    pc=np.array([.40,.385,.375])*(1+.06*a+.035*b)[...,None]*tn_[...,None];ru=ss(-.1,1.5,c+.55*nz(s+3,30,300,.7)+.9*sm+.35*sh);rgb=mix(pc,_rust(s+4)*1.02,ru*.82)
    run=ss(.3,1.8,nz(s+5,3,90,1.0,ax=(.35,9)));rgb=mix(rgb,col('4a2c1c')*np.ones(3),run*.42);w=ss(.9,1.9,nz(s+6,6,120,1.0))*(1-ru);rgb=mix(rgb,np.array([.60,.59,.57]),w*.35)
    rgb*=(1-.62*sm)[...,None]*(1-.30*sh)[...,None];rgb=mix(rgb,rgb*1.22,rv*dome*.55);h=.44+.014*a+.02*b*(.4+.8*ru)-.30*sm+.34*rv*dome-.03*w;return rgb*cav(h,6,.7)[...,None],h
def glz(s=930,n=10):
    """glazed wall tiles 15 cm, grout, crazing, a few chipped or gone. 1.5 m"""
    y,x=np.mgrid[0:N,0:N].astype(float);p=N/n;i,j=(x//p).astype(int),(y//p).astype(int);u,v=x%p,y%p;ID=j*n+i;r=rng(s);e=rrect(u,v,p,p,7.)-1.6;k=ss(0,2.2,e);ed=1-np.exp(-np.maximum(e,0)/3.2);tv=r.random(n*n)[ID];tx,ty=(r.random(n*n)-.5)[ID],(r.random(n*n)-.5)[ID]
    a,b=nz(s+1,2,16,1.3),nz(s+2,20,200,.9);rgb=np.array([.90,.905,.88])*(.95+.07*tv+.018*a)[...,None];cz=cracks(s+3,(22,22),.7,.22,10);rgb*=(1-.20*cz*k)[...,None]
    run=ss(.5,2.,nz(s+4,3,70,1.1,ax=(.5,6)));rgb=mix(rgb,col('a89874')*np.ones(3),run*.36);gr=col('8b867a')*(1+.07*b)[...,None];gr=mix(gr,col('4e4a42')*np.ones(3),ss(-.4,1.4,a)*.6);rgb=mix(gr,rgb*(.86+.14*ed)[...,None],k)
    q=nz(s+6,4,40,1.2);out_=(r.random(n*n)<.035)[ID];ch=ss(.0,-6.,e-7-6*q)*(r.random(n*n)<.10)[ID]*k*0+out_*k;cem=col('9d968a')*(1+.09*b+.06*a)[...,None];rgb=mix(rgb,cem,ch)
    h=.30+.46*k*(.80+.20*ed)+.030*(tx*(u/p-.5)+ty*(v/p-.5))*k*4-.05*cz*k;h=h*(1-ch)+ch*(.24+.03*b);return rgb*cav(h,4,.6)[...,None],h
def gblk(s=950,n=5):
    """wall of glass blocks 20 cm. 1 m"""
    y,x=np.mgrid[0:N,0:N].astype(float);p=N/n;i,j=(x//p).astype(int),(y//p).astype(int);u,v=x%p,y%p;ID=j*n+i;r=rng(s);e=rrect(u,v,p,p,16.)-7.;k=ss(0,3.,e);inn=rrect(u,v,p,p,30.)-26.;ri=ss(0,5.,inn);tv=r.random(n*n)[ID]
    a,b=nz(s+1,2,14,1.3),nz(s+2,20,240,.8);w=.5+.5*np.sin((u/p)*2*np.pi*9);w2=.5+.5*np.sin((v/p)*2*np.pi*9);lens=np.clip(1-np.hypot(u-p/2,v-p/2)/(p*.42),0,1)
    g=ramp(np.clip(.30+.36*tv+.10*a+.22*(w-.5)*ri+.12*(w2-.5)*ri+.20*lens,0,1),[(0,'4d6a68'),(.35,'7fa19c'),(.65,'a9c6be'),(1,'dfeee4')]);g=mix(g,g*.62,(1-ri)*k*.75);hl=ss(.25,.0,np.hypot(u/p-.26,v/p-.22))*ri;g=mix(g,np.ones(3),hl*.35)
    dirt=ss(.2,1.8,nz(s+3,2,30,1.2));g=mix(g,col('8a8468')*np.ones(3),dirt*.28);dk=(r.random(n*n)<.06)[ID];g=mix(g,g*.42,dk*1.);mo=col('b4afa2')*(1+.07*b+.05*a)[...,None];mo=mix(mo,mo*.6,ss(.2,1.6,a));rgb=mix(mo,g,k);h=.30+.30*k+.10*ri*(1-.35*w*.6-.35*w2*.4)+.08*lens*ri+.02*b*(1-k);return rgb*cav(h,7,.6)[...,None],h
def clink(s=970):
    """floor of hard bricks laid on edge, soot, spilled metal. 2.4 m"""
    n=24;y,x=np.mgrid[0:N,0:N].astype(float);p=N/n;a_,b_=(x/p).astype(int),(y/p).astype(int)
    # herring-bone: bricks 1 x 3 cells
    m=6;g=(a_-b_)%m;hor=g<3;ox=np.where(hor,a_-g,a_);oy=np.where(hor,b_,b_-(5-g));u=np.where(hor,(x/p-ox),(y/p-oy))/3.;v=np.where(hor,(y/p-oy),(x/p-ox));e=np.minimum(np.minimum(u,1-u)*3,np.minimum(v,1-v))*p;ID=((oy%n)*n+(ox%n)).astype(int)%(n*n);r=rng(s);tv=r.random(n*n)[ID];tl=(r.random(n*n)-.5)[ID];q=nz(s+7,3,40,1.2)*2.2;k=ss(1.2,5.,e+q);dm=1-np.exp(-np.maximum(e,0)/7.)
    a,b,c=nz(s,2,14,1.3),nz(s+1,30,300,.7),nz(s+2,1.5,10,1.4);rgb=ramp(tv,[(0,'4a332c'),(.3,'63443a'),(.6,'75503f'),(.85,'86604a'),(1,'3a3231')])*(1+.07*a+.06*b)[...,None];mo=col('3b3631')*(1+.10*b)[...,None];rgb=mix(mo,rgb,k)
    so=ss(-.5,1.5,c+.25*a);rgb=mix(rgb,rgb*np.array([.55,.54,.55]),so*.75);wr=ss(.5,1.6,nz(s+4,2,12,1.4))*k;rgb=mix(rgb,rgb*1.25+.015,wr*.6)
    sp=ss(1.75,2.05,nz(s+5,6,60,1.2));rgb=mix(rgb,np.array([.33,.33,.35])*(1+.12*b)[...,None],sp*.9);sd=ss(1.0,2.2,nz(s+6,2,24,1.2));rgb=mix(rgb,col('6d6357')*(1+.08*b)[...,None],sd*.4);h=.26+.38*k*(.82+.18*dm)+.05*tl*k+.035*b*k;h=h*(1-.4*sd)+.4*sd*.42;h=np.where(sp>0,h*(1-sp)+sp*(.72+.03*a),h);return rgb*cav(h,5,.75)[...,None],h
