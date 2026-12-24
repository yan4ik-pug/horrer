"""industrial surfaces: asphalt, quay slabs, red brick, container walls, gravel, steel plates, water"""
from tn import *
from tx1 import stones
def asph(s=310):
    a=nz(s,1.5,8,1.4);b=nz(s+1,6,50,1.1);c=nz(s+2,140,520,.2);e,i,o,m=vor((190,190),s+3,.95);r=rng(s+4);v=r.random(m)[i];st=ss(.5,2.1,e)*(v>.35);h=.45+.05*a+.05*b+.03*c+.10*st*(.5+v*.5);rgb=ramp(v,[(0,'4b4c4d'),(.5,'58595a'),(.85,'676766'),(1,'807d77')])*(.90+.12*st)[...,None]*(1+.06*a+.05*b+.03*c)[...,None]
    cr=cracks(s+5,(4,4),1.6,.34,40);h-=.34*cr;rgb*=(1-.45*cr)[...,None];p=nz(s+6,1.5,9,1.6);pa=ss(.95,1.0,p);ed=np.exp(-((p-.97)/.035)**2);rgb=mix(rgb,rgb*.80,pa*.8);rgb*=(1-.28*ed)[...,None];h=h+.05*pa-.10*ed
    oil=ss(.9,2.0,nz(s+7,2,18,1.5));rgb=mix(rgb,rgb*np.array([.70,.68,.66]),oil*.7);du=ss(.0,1.8,nz(s+8,2,22,1.4));rgb=mix(rgb,col('8b8272')*(1+.05*c)[...,None],du*.34);return rgb*1.14*cav(h,4,.45)[...,None],h
def slab(s=330,n=3):
    y,x=np.mgrid[0:N,0:N];p=N/n;u,v=x%p,y%p;wob=nz(s,4,40,1.2)*.9;e=np.minimum(np.minimum(u,p-u),np.minimum(v,p-v))+wob;ti=(y//p).astype(int)*n+(x//p).astype(int);r=rng(s+1);tv=r.random(n*n)[ti];tl=(r.random((n*n,2))-.5)[ti];j=ss(1.6,4.2,e);a=nz(s+2,2,12,1.4);b=nz(s+3,8,80,1.1);c=nz(s+4,60,500,.4);ag=ss(1.0,1.7,nz(s+5,80,320,.5))*ss(-.2,1.2,nz(s+6,2,9,1.3))
    chip=ss(1.3,1.9,nz(s+7,10,80,1.1))*np.exp(-np.maximum(e-4,0)/14);cr=cracks(s+8,(3,3),1.4,.40,40)*j;pit=ss(1.9,2.6,nz(s+9,50,300,.6));h=j*(.62+.05*(tv-.5)+tl[...,0]*(u/p-.5)*.08+tl[...,1]*(v/p-.5)*.08+.035*b+.02*c+.03*a-.20*chip-.22*cr-.14*pit)+(1-j)*.26
    L=.555*(1+.16*(tv-.5)+.06*a+.04*b+.02*c-.14*pit-.08*chip);rgb=mix([1.,.975,.93],[.95,.96,.96],ss(-1.2,1.2,nz(s+10,1.5,10,1.4)))*L[...,None];rgb=mix(rgb,col('857f74')*(1+.08*c)[...,None],ag*.45);rgb*=(1-.30*cr)[...,None]
    st=ss(.2,1.8,nz(s+11,2,30,1.4));rgb=mix(rgb,rgb*np.array([.74,.71,.67]),st*.6);ty=ss(.8,1.9,nz(s+14,2,40,1.2,ax=(.25,3.)));rgb=mix(rgb,rgb*.70,ty*.45);ru=ss(1.5,2.4,nz(s+12,3,40,1.4));rgb=mix(rgb,rgb*np.array([.95,.82,.68]),ru*.6);rgb=mix(np.ones(3)*col('4a463f'),rgb,j);we=ss(.7,2.1,nz(s+13,8,60,1.2))*np.exp(-np.maximum(e-3,0)/8);rgb=mix(rgb,col('66694a'),np.clip(we,0,1)*.30);return rgb*cav(h,8,.45)[...,None],h
def brickr(s=350):
    E,ID,U,V,W,H,m=blocks(26,s,2.0,2.5,.04,widths=10);E=rrect(U,V,W,H,3.);rgb,h,k=stones(E,ID,m,s,[(0,'5d3428'),(.25,'784236'),(.5,'8c4b3a'),(.72,'6e3d30'),(.9,'9a5a44'),(1,'4a3029')],'8d8478',2.4,6,2.2,.13,.16,.55,.35)
    so=ss(.2,1.9,nz(s+7,2,40,1.2,ax=(.7,3)));rgb=mix(rgb,rgb*np.array([.70,.68,.70]),so*.55);ef=ss(1.0,2.2,nz(s+8,3,60,1.2));rgb=mix(rgb,col('b9aea2')*(1+.05*nz(s+9,30,300,.5))[...,None],ef*.42);return rgb*cav(h,5,.8)[...,None],h
def _rust(s): return ramp(ss(-1.8,1.8,nz(s,10,200,.8)),[(0,'3d291c'),(.45,'66402a'),(.8,'8a5433'),(1,'a06e46')])
def cont(s=370,n=7):
    """pressed steel wall of a container: flat ribs with slanted sides"""
    y,x=np.mgrid[0:N,0:N];p=N/n;t=(x%p)/p;w=ss(.06,.20,t)*(1-ss(.56,.70,t));a=nz(s,2,14,1.3);b=nz(s+1,20,200,.8);dent=nz(s+2,2,12,1.6);p_=nz(s+3,6,170,1.05,ax=(.8,1.6));edge_=np.exp(-((t-.20)/.04)**2)+np.exp(-((t-.56)/.04)**2)
    rust=ss(2.55,2.95,p_+.14*b+.5*edge_);rim=ss(2.0,2.6,p_+.14*b+.5*edge_)*(1-rust);st=ss(.5,2.0,nz(s+4,2,90,1.,ax=(.4,9)));pc=np.array([.70,.70,.69])*(1+.05*a+.018*b)[...,None]*(.86+.14*w)[...,None];pc=mix(pc,pc*1.12,np.clip(edge_,0,1)*.30)
    fade=ss(-.4,1.9,nz(s+7,1.5,7,1.5));pc=mix(pc,pc*.90+.05,fade*.5);rgb=mix(pc,_rust(s+5)*(.8+.25*w)[...,None],rust*.85);rgb=mix(rgb,rgb*np.array([.90,.80,.70]),rim*.7);dr=ss(1.5,2.6,nz(s+8,4,140,.9,ax=(.18,14)));rgb=mix(rgb,rgb*np.array([.86,.72,.58]),dr*.45);rgb=mix(rgb,rgb*np.array([.84,.79,.74]),st*.42*(1-rust))
    sc=ss(2.1,2.6,nz(s+6,3,400,.7,ax=(.2,9)));rgb=mix(rgb,np.array([.56,.55,.53]),sc*.4);h=.12+.70*w+.03*dent+.012*b-.05*rust-.03*sc;return rgb*cav(h,14,.30)[...,None],h
def metalp(s=450):
    """old painted steel: even paint, thin drips, few small chips"""
    a=nz(s,1.5,9,1.5);b=nz(s+1,20,220,.7);c=nz(s+2,3,30,1.3);p=nz(s+3,10,200,.95);pt=nz(s+9,2,8,1.3);rust=ss(3.0,3.4,p+.35*pt+.12*b);rim=ss(2.4,3.0,p+.35*pt+.12*b)*(1-rust);dr=ss(1.7,2.9,nz(s+4,5,170,.9,ax=(.16,15))+.35*pt);st=ss(.4,2.2,nz(s+5,2,90,1.,ax=(.4,8)));pc=np.array([.70,.70,.695])*(1+.045*a+.012*b+.02*c)[...,None]
    pc=mix(pc,pc*.93+.05,ss(-.2,1.8,nz(s+6,2,16,1.4))*.5);rgb=mix(pc,_rust(s+7),rust*.8);rgb=mix(rgb,rgb*np.array([.90,.79,.68]),rim*.6);rgb=mix(rgb,rgb*np.array([.86,.74,.62]),dr*.40);rgb*=(1-.11*st)[...,None];sc=ss(2.5,3.,nz(s+8,4,400,.7,ax=(9,.2)));rgb=mix(rgb,np.array([.80,.80,.79]),sc*.35);h=.5+.04*c+.012*b-.12*rust-.05*sc;return rgb*cav(h,5,.4)[...,None],h
def corrp(s=470,n=8):
    """profiled sheets of a hall: wide ribs, laps, screws, thin drips"""
    y,x=np.mgrid[0:N,0:N];p=N/n;t=(x%p)/p;w=ss(.04,.16,t)*(1-ss(.50,.62,t));a=nz(s,1.5,9,1.5);b=nz(s+1,20,200,.8);q=N//2;lap=(y%q)*1.;seam=ss(3.6,1.4,np.minimum(lap,q-lap));dr=ss(1.2,2.6,nz(s+3,4,150,.9,ax=(.16,14)));low=np.exp(-(q-lap)/60.);rust=ss(2.7,3.2,nz(s+2,6,170,1.05,ax=(.8,1.8))+1.2*low+.1*b);st=ss(.3,2.0,nz(s+4,2,80,1.,ax=(.4,9)))
    pc=np.array([.70,.705,.70])*(1+.045*a+.015*b)[...,None]*(.84+.18*w)[...,None];pc=mix(pc,pc*1.10,np.exp(-((t-.16)/.03)**2)*.4);rgb=mix(pc,_rust(s+5)*(.8+.25*w)[...,None],rust*.75);rgb=mix(rgb,rgb*np.array([.88,.77,.65]),dr*.36);rgb=mix(rgb,rgb*np.array([.84,.80,.76]),st*.40);h=.14+.66*w+.012*b-.04*rust-.22*seam;rgb*=(1-.42*seam)[...,None]
    for i in range(n):
        d=np.hypot((x-(i+.33)*p+N/2)%N-N/2,(y%q)-26);k=ss(5.6,4.,d);h=h+k*.08;rgb=mix(rgb,rgb*.78,k)
    return rgb*cav(h,14,.30)[...,None],h
def gravel(s=390):
    h=np.full((N,N),.12);rgb=np.ones((N,N,3))*col('3c3834')
    for q,(cl,k) in enumerate([((34,34),1.),((46,46),.85),((30,30),1.1)]):
        e,i,o,m=vor(cl,s+q,.95);r=rng(s+10+q);v=r.random(m);on=r.random(m)<(.8 if q<2 else .55);tl=(r.random((m,2))-.5)[i];E=e+nz(s+20+q,12,90,1.)*2.2;p=ss(1.2,3.2,E)*on[i];d=1-np.exp(-np.maximum(E,0)/7.);top=.25+.30*q/2+.38*d+(tl[...,0]*o[...,0]+tl[...,1]*o[...,1])*.012+.03*nz(s+30+q,20,200,.8);u=p*(top>h);c=ramp(v[i],[(0,'57524c'),(.3,'757069'),(.6,'8c867c'),(.8,'6b5f52'),(1,'a59d90')])*(.70+.42*d+.04*nz(s+40+q,30,300,.6))[...,None];rgb=mix(rgb,c,u);h=h*(1-u)+top*u
    ru=ss(.4,1.8,nz(s+50,2,14,1.4));rgb=mix(rgb,rgb*np.array([.92,.76,.60]),ru*.6);return rgb*cav(h,8,1.0)[...,None],h
def plate(s=410,n=16):
    """steel floor with raised bars"""
    y,x=np.mgrid[0:N,0:N];p=N/n;i,j=(x//p).astype(int),(y//p).astype(int);u,v=(x%p)-p/2,(y%p)-p/2;sg=np.where((i+j)%2==0,1.,-1.);a_=(u+sg*v)*.7071;b_=(u-sg*v)*.7071;d=np.hypot(np.maximum(np.abs(a_)-p*.36,0),b_*1.0)-p*.075;bar=ss(2.4,-2.4,d);a=nz(s,2,14,1.3);b=nz(s+1,20,200,.8);ru=nz(s+2,3,90,1.3);wear=ss(-.2,1.4,nz(s+3,1.5,10,1.4));rust=ss(1.2,1.9,ru+.16*b-.5*wear)
    pc=np.array([.50,.51,.52])*(1+.05*a+.03*b)[...,None];pc=mix(pc,np.array([.78,.78,.77]),bar*wear*.75);rgb=mix(pc,_rust(s+4)*1.05,rust);rgb=mix(rgb,rgb*.72,ss(.3,1.9,nz(s+5,2,30,1.4))*.6);h=.35+.40*bar+.02*b-.06*rust
    for q in (0,N//2):
        l=np.minimum(np.abs(x-q),N-np.abs(x-q));k=np.minimum(np.abs(y-q),N-np.abs(y-q));g=ss(3.6,1.6,np.minimum(l,k));h=h*(1-g)+.05*g;rgb*=(1-.6*g)[...,None]
    return rgb*cav(h,5,.5)[...,None],h
def water(s=430):
    """colour = slope of the waves, height = waves"""
    f=lambda k,lo,hi,be,ax:nz(s+k,lo,hi,be,ax=ax);h=f(0,2,9,1.6,(1.,1.5))*.9+f(1,6,30,1.3,(1.,1.4))*.45+f(2,20,110,1.2,(1.,1.2))*.16;h=h-np.abs(f(3,3,16,1.4,(1.,1.3)))*.5;h=(h-h.min())/(h.max()-h.min());gx=(np.roll(h,-2,1)-np.roll(h,2,1));gy=(np.roll(h,-2,0)-np.roll(h,2,0));k=np.percentile(np.hypot(gx,gy),99.5);return np.stack([.5+.5*np.clip(-gx/k,-1,1),.5+.5*np.clip(gy/k,-1,1),np.ones_like(h)],-1),h
