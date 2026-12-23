"""textures of the desert maps: every function gives colour (sRGB) and height"""
from tn import *
def plaster(s=1):
    a=nz(s,1.5,10,1.3);b=nz(s+1,8,60,1.1);c=nz(s+2,40,420,.6);t1=nz(s+3,3,90,1.2,ax=(1,3));t2=nz(s+4,3,90,1.2,ax=(3,1));m=ss(-.8,.8,nz(s+5,2,8,1.2));tr=t1*m+t2*(1-m)
    pits=ss(1.8,2.6,nz(s+6,60,300,.6))*ss(-.2,1.2,nz(s+7,2,10,1.2));cr=cracks(s+8,(4,4),.8,.36,30)*.8+cracks(s+20,(9,8),.6,.18,14)*.5
    p=nz(s+9,2,26,1.6);patch=ss(.55,.70,p*.6);rim=np.exp(-((p*.6-.62)/.045)**2);wx=ss(.7,1.6,nz(s+14,3,60,1.3)*.8+.35*b)
    h=.5+.08*a+.06*b+.07*tr+.045*c-.30*pits-.34*cr+.10*patch-.05*wx
    L=.80+.034*a+.020*b+.010*tr+.016*c-.13*pits-.20*cr-.040*patch-.05*rim;hue=ss(-1.5,1.5,nz(s+10,1.5,14,1.4))
    rgb=mix([1.,.968,.915],[1.,.945,.865],hue)*L[...,None]+grain(s+11,.010)[...,None];rgb=mix(rgb,rgb*np.array([.93,.925,.92]),wx);st=ss(.3,1.8,nz(s+12,3,120,1.0,ax=(.6,6)));rgb*=(1-.05*st)[...,None];return rgb*cav(h,5,.9)[...,None],h
def stones(E,ID,m,s,cols,mort,r0=3.,dome=10,joint=3.,var=.10,tilt=.12,rough=1.,edgewear=.5):
    r=rng(s);wob=nz(s+1,6,60,1.0)*2.6+nz(s+2,30,240,.8)*1.5;E=E+wob*rough;k=ss(joint,joint+r0,E);dm=1-np.exp(-np.maximum(E-joint,0)/dome);cv=r.random(m);cv2=r.random(m)
    b=nz(s+3,10,120,1.0);c=nz(s+4,60,480,.5);ch=nz(s+5,5,30,1.2);tl=(r.random((m,2))-.5)[ID];y,x=np.mgrid[0:N,0:N]/N
    chip=ss(.9,1.8,nz(s+6,14,90,1.0))*np.exp(-np.maximum(E-joint,0)/16)
    h=k*(.45+.42*dm+(cv[ID]-.5)*tilt+.045*b*rough+.035*c+.05*ch-.28*chip)+(1-k)*(.10+.02*c)
    base=ramp(cv[ID],cols);v=1+var*(cv2[ID]-.5)*2;L=v*(1+.045*b+.040*c+.05*ch);rgb=base*L[...,None];rgb=mix(rgb,rgb*1.13+.02,np.clip(np.exp(-np.maximum(E-joint,0)/5)*edgewear*ss(-.4,.9,b),0,1)*k);rgb=mix(rgb,rgb*.74,chip*.6)
    mo=np.array(col(mort))*(1+.09*c+.07*b)[...,None];return mix(mo,rgb,k),h,k
def ashlar(s=30):
    E,ID,U,V,W,H,m=blocks(9,s,.85,1.75,.16);E=rrect(U,V,W,H,9.);rgb,h,k=stones(E,ID,m,s,[(0,'b8996a'),(.3,'c9ab7c'),(.6,'d4b98e'),(.85,'bfa27a'),(1,'cdb596')],'8f7a58',5,16,2.6,.07,.14,1.1,.6)
    d=nz(s+7,3,200,.8,ax=(1,7));rgb*=(1+.035*d*k)[...,None];h=h+.02*d*k;st=ss(.4,2.,nz(s+8,2,60,1.2,ax=(.7,4)));rgb*=(1-.13*st)[...,None];pit=ss(1.8,2.5,nz(s+9,60,260,.5))*k;h-=.14*pit;rgb*=(1-.28*pit)[...,None];return rgb*cav(h,9,.75)[...,None],h
def brick(s=50):
    E,ID,U,V,W,H,m=blocks(26,s,2.0,2.5,.10,widths=11);E=rrect(U,V,W,H,4.);rgb,h,k=stones(E,ID,m,s,[(0,'8e5f3c'),(.35,'a87448'),(.65,'b98757'),(.85,'9c6a44'),(1,'c79a6b')],'a08c6c',2.5,8,2.4,.13,.18,.55,.5);return rgb*cav(h,5,.8)[...,None],h
def rubble(s=70):
    e,i,o,m=vor((12,9),s,.92,asp=(1,1.45));w1,w2=nz(s+1,3,40,1.2)*7,nz(s+2,3,40,1.2)*7;e=warp(e,w1,w2);y,x=np.mgrid[0:N,0:N];i=i[((y+w2).round().astype(int))%N,((x+w1).round().astype(int))%N]
    rgb,h,k=stones(e,i,m,s,[(0,'8a775c'),(.25,'a8906c'),(.5,'bda683'),(.75,'9b8a70'),(1,'c8b799')],'7d6b4f',6,20,4.5,.13,.22,.9,.5);return rgb*cav(h,11,.7)[...,None],h
def pave(s=90):
    E,ID,U,V,W,H,m=blocks(7,s,.8,1.75,.2);w1,w2=nz(s+31,2,16,1.4)*9,nz(s+32,2,16,1.4)*9;y,x=np.mgrid[0:N,0:N];Y,X=((y+w2).round().astype(int))%N,((x+w1).round().astype(int))%N;E=rrect(U,V,W,H,16.);E=warp(E,w1,w2);ID=ID[Y,X]
    rgb,h,k=stones(E,ID,m,s,[(0,'b7a282'),(.3,'c9b697'),(.6,'d6c5a8'),(.85,'bca98b'),(1,'cdbda3')],'9c845f',8,14,4.,.075,.10,.8,.45)
    cr=cracks(s+9,(4,4),1.1,.30,24)*k;h-=.25*cr;rgb*=(1-.33*cr)[...,None];wear=ss(-.3,1.4,nz(s+10,2,14,1.3));rgb=mix(rgb,rgb*np.array([1.05,1.04,1.02]),wear)
    pit=ss(1.7,2.6,nz(s+11,50,300,.5))*k;h-=.10*pit;rgb*=(1-.18*pit)[...,None];return rgb*cav(h,9,.75)[...,None],h
def sand(s=110):
    a=nz(s,1.5,8,1.4);b=nz(s+1,6,50,1.2);c=nz(s+2,80,500,.3);y,x=np.mgrid[0:N,0:N]/N*2*np.pi;ph=1.7*nz(s+3,1.5,7,1.6)+.5*nz(s+4,5,16,1.4);rp=np.sin(11*y+3*x+ph*2.2);rp=np.sign(rp)*np.abs(rp)**.8;am=ss(-.9,1.0,nz(s+5,1.5,6,1.3));e,i,o,m=vor((44,44),s+6,.98);r=rng(s+7);sz=r.random(m)**4*9;kp=(r.random(m)<.26);d=np.hypot(o[...,0],o[...,1]);pb=ss(1.,-1.,d-sz[i])*kp[i]*(sz[i]>1.6);do=np.sqrt(np.clip(1-(d/np.maximum(sz[i],.1))**2,0,1))*pb
    h=.4+.07*a+.06*b+.11*rp*am+.02*c+.34*do;L=1+.045*a+.035*b+.040*rp*am+.045*c;rgb=mix(col('cfae7c'),col('dcc092'),ss(-1.4,1.4,b*.5+a))*L[...,None];rgb=mix(rgb,ramp(r.random(m)[i],[(0,'9a8462'),(.5,'bda988'),(1,'d9cbb2')])*(.72+.5*do)[...,None],pb);return rgb*cav(h,6,.8)[...,None],h
def dirt(s=130):
    a=nz(s,1.5,8,1.3);b=nz(s+1,6,60,1.0);c=nz(s+2,60,500,.4);E=[];h=.35+.10*a+.10*b+.05*c;rgb=mix(col('8a7050'),col('a98d66'),ss(-1.5,1.5,a*.7+b*.6))*(1+.05*c+.03*b)[...,None];cr=cracks(s+3,(7,7),1.4,.4,16);h-=.2*cr;rgb*=(1-.28*cr)[...,None]
    for q,(cl,mx,p) in enumerate([((26,26),15,.24),((60,60),7,.34)]):
        e,i,o,m=vor((cl[0],cl[1]),s+10+q,.95);r=rng(s+20+q);sz=mx*(.35+.65*r.random(m)**2);kp=r.random(m)<p*(1);d=np.hypot(o[...,0]*(1+.3*np.sin(i)),o[...,1])+nz(s+30+q,20,120,1)*mx*.10;pb=ss(1.2,-1.2,d-sz[i])*kp[i];do=np.sqrt(np.clip(1-(d/sz[i])**2,0,1))*pb;rgb=mix(rgb,ramp(r.random(m)[i],[(0,'7d6a50'),(.5,'a39173'),(1,'c9bca2')])*(.66+.52*do+.05*c)[...,None],pb);h=h*(1-pb*.4)+pb*(.32+.34*do)
    return rgb*cav(h,7,.8)[...,None],h
