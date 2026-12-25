"""surfaces of the jungle ruins"""
from tn import *
from tx1 import stones
from PIL import Image,ImageDraw
def _moss(rgb,h,m,s,c0='3f4a28',c1='6f7a3c'):
    """soft cushions of moss where m>0..1"""
    a=nz(s,20,260,.9);b=nz(s+1,4,40,1.2);t=np.clip(m*1.25+.16*a*(m>.02),0,1);t=ss(.30,.72,t);g=mix(col(c0),col(c1),ss(-1.6,1.6,a+.7*b))*(.92+.10*nz(s+2,90,500,.3))[...,None]
    return mix(rgb,g,t),h*(1-t*.55)+t*(.40+.10*a+.05*b)
def moss(s=710):
    """temple wall: big weathered blocks, black runs of water, pale lichen, moss in the joints"""
    E,ID,U,V,W,H,m=blocks(8,s,.8,1.7,.14);E=rrect(U,V,W,H,13.);rgb,h,k=stones(E,ID,m,s,[(0,'6d6757'),(.25,'857c67'),(.5,'978d76'),(.75,'7c7564'),(1,'a69c84')],'3f3b30',7,18,3.6,.09,.18,1.35,.7)
    pit=ss(1.5,2.4,nz(s+9,50,260,.55))*k;h-=.18*pit;rgb*=(1-.34*pit)[...,None];er=ss(.6,1.7,nz(s+10,5,60,1.2))*k;h-=.10*er;rgb*=(1-.10*er)[...,None];cr=cracks(s+3,(4,4),1.4,.30,26)*k;h-=.3*cr;rgb*=(1-.4*cr)[...,None]
    run=ss(.2,1.8,nz(s+11,2,60,1.15,ax=(.55,4.5)));rgb=mix(rgb,rgb*np.array([.44,.45,.42]),run*.62)
    li=ss(1.05,1.6,nz(s+12,7,120,1.05))*k;rgb=mix(rgb,mix(col('b7b79a'),col('a8b08c'),ss(-1,1,nz(s+13,3,20,1.2)))*(1+.08*nz(s+14,60,400,.4))[...,None],li*.62);h=h+.03*li
    jo=np.exp(-np.maximum(E,0)/11.);low=ss(.55,1.,V/np.maximum(H,1));f=ss(-.9,1.2,nz(s+15,1.5,9,1.3));mm=jo*(.02+1.0*f)+.34*low*f+ss(1.1,2.1,nz(s+16,3,30,1.3))*.6
    rgb,h=_moss(rgb,h,mm*.92,s+20);return rgb*cav(h,10,.85)[...,None],h
def later(s=730):
    """red porous stone in regular courses"""
    E,ID,U,V,W,H,m=blocks(9,s,1.4,2.2,.07);E=rrect(U,V,W,H,7.);rgb,h,k=stones(E,ID,m,s,[(0,'7a4a34'),(.3,'8f5a3e'),(.6,'a06a48'),(.85,'87543a'),(1,'ad7a56')],'33261d',5,16,3.2,.12,.16,1.2,.6)
    for q,(c,r_,p) in enumerate((((70,70),6.,.55),((120,120),3.2,.6))):
        e,i,o,n=vor((c[0],c[1]),s+4+q,.98);r=rng(s+8+q);sz=r_*(.4+.7*r.random(n));kp=r.random(n)<p;d=np.hypot(o[...,0]*1.0,o[...,1]*1.25)+nz(s+30+q,40,200,1)*r_*.16;g=ss(1.3,-1.3,d-sz[i])*kp[i]*k;h-=.24*g;rgb*=(1-.46*g)[...,None]
    run=ss(.3,1.9,nz(s+11,2,60,1.15,ax=(.55,4.5)));rgb=mix(rgb,rgb*np.array([.50,.52,.50]),run*.55);f=ss(-.4,1.5,nz(s+15,1.5,9,1.3));jo=np.exp(-np.maximum(E,0)/8.);rgb,h=_moss(rgb,h,(jo*.9*f+ss(1.2,2.1,nz(s+16,3,30,1.3))*.6),s+20,'4a5328','76833c');return rgb*cav(h,8,.8)[...,None],h
def relief(s=750,n=4):
    """squares with cut signs of our own: spiral, sun, steps, eye, leaf, wave, hand of dots and bars"""
    K=2;S=N*K;c=S/n;im=Image.new('F',(S,S),0.);d=ImageDraw.Draw(im);r=rng(s);W_=int(c*.060)
    def ln(P,w=W_,v=1.):
        P=[tuple(p) for p in P];d.line(P,fill=v,width=int(w),joint='curve')
        for p in (P[0],P[-1]): d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=v)
    def disc(x,y,q,v=1.): d.ellipse((x-q,y-q,x+q,y+q),fill=v)
    kinds=[0,3,1,5, 2,4,6,0, 5,1,3,2, 6,0,4,1]
    for i in range(n):
        for j in range(n):
            x0,y0=j*c,i*c;cx,cy=x0+c/2,y0+c/2;g=c*.045;d.rounded_rectangle((x0+g,y0+g,x0+c-g,y0+c-g),radius=c*.14,fill=1.);d.rounded_rectangle((x0+g+W_*.75,y0+g+W_*.75,x0+c-g-W_*.75,y0+c-g-W_*.75),radius=c*.10,fill=.30);k=kinds[(i*n+j)%16];f=1 if (i+j)%2 else -1
            if k==0:
                t=np.linspace(0,2*np.pi*2.15,90);q=c*(.045+.27*t/t[-1]);ln([(cx+f*a*np.cos(b),cy+a*np.sin(b)) for a,b in zip(q,t)],W_*1.25);disc(cx,cy,c*.055)
            elif k==1:
                disc(cx,cy,c*.17);disc(cx,cy,c*.115,.3);disc(cx,cy,c*.06)
                for a in np.arange(8)*np.pi/4+.39: ln([(cx+c*.22*np.cos(a),cy+c*.22*np.sin(a)),(cx+c*.32*np.cos(a),cy+c*.32*np.sin(a))],W_*1.3)
            elif k==2:
                for q in range(4): w=c*(.34-.08*q);y=cy+c*(.27-.13*q);d.rectangle((cx-w,y-c*.10,cx+w,y),fill=1.);d.line((cx-w,y-c*.006,cx+w,y-c*.006),fill=.3,width=int(W_*.45))
                disc(cx,cy-c*.27,c*.055)
            elif k==3:
                for y in (-.12,): 
                    for e in (-1,1): disc(cx+e*c*.15,cy+y*c,c*.115);disc(cx+e*c*.15,cy+y*c,c*.075,.3);disc(cx+e*c*.15,cy+y*c,c*.042)
                ln([(cx,cy-c*.06),(cx-c*.055,cy+c*.07),(cx+c*.055,cy+c*.07)],W_);d.rounded_rectangle((cx-c*.24,cy+c*.14,cx+c*.24,cy+c*.30),radius=c*.05,fill=1.)
                for q in range(5): X=cx-c*.18+q*c*.09;d.line((X,cy+c*.16,X,cy+c*.28),fill=.3,width=int(W_*.5))
            elif k==4:
                for a in (-.9,-.45,0,.45,.9): ln([(cx,cy+c*.28),(cx+c*.32*np.sin(a)*.6,cy+c*.02),(cx+c*.36*np.sin(a),cy-c*.28*np.cos(a))],W_*1.15);disc(cx+c*.36*np.sin(a),cy-c*.28*np.cos(a),c*.045)
            elif k==5:
                for q in range(3): Y=cy+c*(-.2+.2*q);t=np.linspace(-1,1,40);ln([(cx+c*.32*a,Y+f*c*.06*np.sin(a*np.pi*2)) for a in t],W_*1.35)
            else:
                for q in range(3): Y=cy+c*(.06+.12*q);d.rounded_rectangle((cx-c*.30,Y-c*.04,cx+c*.30,Y+c*.04),radius=c*.03,fill=1.)
                for q in range(3): disc(cx+c*.20*(q-1),cy-c*.17,c*.062)
    a=np.asarray(im.resize((N,N),Image.BOX),float);wx,wy=nz(s+1,3,40,1.2)*2.2,nz(s+2,3,40,1.2)*2.2;a=warp(a,wx,wy);e=blur(a,1.6)*.55+blur(a,5)*.45;w=ss(.4,1.9,nz(s+3,3,40,1.2));h=.16+.70*e;h=h*(1-.45*w)+.45*w*.52;b=nz(s+4,30,300,.7);h+=.035*b;pit=ss(1.5,2.4,nz(s+9,50,260,.55));h-=.12*pit;T=ramp(ss(-1.8,1.8,nz(s+5,2,30,1.2)+.3*b),[(0,'6f6958'),(.5,'928871'),(1,'aba189')])
    y,x=np.mgrid[0:N,0:N];jx=np.minimum(x%(N//n),N//n-x%(N//n));jy=np.minimum(y%(N//n),N//n-y%(N//n));j=np.minimum(jx,jy);jo=ss(5.,1.2,j);h-=.35*jo;rgb=T*(.62+.46*e+.03*b)[...,None];rgb*=(1-.30*pit)[...,None]*(1-.45*jo)[...,None];run=ss(.2,1.8,nz(s+11,2,60,1.15,ax=(.55,4.5)));rgb=mix(rgb,rgb*np.array([.48,.50,.46]),run*.5);li=ss(1.2,1.8,nz(s+12,7,120,1.05));rgb=mix(rgb,col('b4b598')*np.ones(3),li*.45)
    f=ss(-.6,1.4,nz(s+15,1.5,9,1.3));lowm=np.clip(1-e*1.35,0,1);rgb,h=_moss(rgb,h,lowm*f*.85+np.exp(-j/7.)*f*.6+ss(1.3,2.2,nz(s+16,3,30,1.3))*.5,s+20);return rgb*cav(h,9,.95)[...,None],h
def pavem(s=770):
    """old slabs, sunk and broken, grass and moss between them"""
    E,ID,U,V,W,H,m=blocks(5,s,.75,1.5,.2);w1,w2=nz(s+31,2,16,1.4)*12,nz(s+32,2,16,1.4)*12;y,x=np.mgrid[0:N,0:N];Y,X=((y+w2).round().astype(int))%N,((x+w1).round().astype(int))%N;E=rrect(U,V,W,H,26.);E=warp(E,w1,w2);ID=ID[Y,X]
    rgb,h,k=stones(E,ID,m,s,[(0,'776f5d'),(.3,'8d846e'),(.6,'9d947d'),(.85,'817966'),(1,'aba28b')],'4a4330',12,18,4.5,.10,.22,1.1,.5);cr=cracks(s+9,(4,4),2.0,.42,30)*k;h-=.4*cr;rgb*=(1-.45*cr)[...,None];pit=ss(1.6,2.5,nz(s+11,50,300,.5))*k;h-=.12*pit;rgb*=(1-.25*pit)[...,None]
    li=ss(1.1,1.7,nz(s+12,7,120,1.05))*k;rgb=mix(rgb,col('b2b397')*np.ones(3),li*.5);f=ss(-1.1,1.0,nz(s+15,1.5,8,1.3));jo=np.exp(-np.maximum(E,0)/15.);rgb,h=_moss(rgb,h,jo*(.45+.85*f)+cr*.5+ss(.9,1.9,nz(s+16,2.5,24,1.3))*.75,s+20,'3f4a26','6c7a38')
    # blades in the joints
    r=rng(s+40);gm=(np.exp(-np.maximum(E,0)/12.)*(.3+f))>.62;P=np.argwhere(gm);P=P[r.choice(len(P),min(3600,len(P)),False)];idm=Image.new('I',(N,N),0);d=ImageDraw.Draw(idm)
    for k_,(a,b) in enumerate(P):
        L=8+13*r.random();t=r.random()*6.283;dx,dy=np.cos(t)*L,np.sin(t)*L;px,py=-dy*.12,dx*.12
        for ox in (0,N,-N):
            for oy in (0,N,-N):
                if -30<b+ox<N+30 and -30<a+oy<N+30: d.polygon([(b+ox-px,a+oy-py),(b+ox+px,a+oy+py),(b+ox+dx,a+oy+dy)],fill=k_+1)
    I=np.asarray(idm);cv=r.random(len(P)+1);rgb=np.where((I>0)[...,None],ramp(cv[I],[(0,'41532a'),(.5,'5d7238'),(1,'83904c')]),rgb);h=np.where(I>0,.56+.12*cv[I],h);return rgb*cav(h,10,.8)[...,None],h
def mud(s=790):
    """floor of the forest: dark soil, fallen leaves, twigs, a little moss"""
    a=nz(s,1.5,10,1.3);b=nz(s+1,6,60,1.0);c=nz(s+2,60,500,.4);r=rng(s+3);h=.30+.09*a+.08*b+.04*c;rgb=mix(col('4c3d2a'),col('705a3d'),ss(-1.6,1.6,a*.7+b*.6))*(1+.06*c)[...,None];rgb,h=_moss(rgb,h,ss(.5,1.7,nz(s+4,2,24,1.3))*.8,s+20,'3d4825','626f34')
    for q in range(3):
        n=(900,1100,800)[q];idm=Image.new('I',(N,N),0);d=ImageDraw.Draw(idm);X=r.random((n,2))*N;L=(10+20*r.random(n)**1.6);A=r.random(n)*6.283
        for k in range(n):
            t=np.linspace(0,1,7);w=np.sin(np.pi*t**.8)*L[k]*(.20+.12*r.random());co,si=np.cos(A[k]),np.sin(A[k]);u=(t-.5)*L[k]*2*.62;bend=(r.random()-.5)*L[k]*.35*np.sin(np.pi*t);R=[(p,e+g) for p,e,g in zip(u,w,bend)]+[(p,-e+g) for p,e,g in zip(u[::-1],w[::-1],bend[::-1])];Q=[(X[k,0]+p*co-e*si,X[k,1]+p*si+e*co) for p,e in R]
            for ox in (0,N,-N):
                for oy in (0,N,-N):
                    if -40<X[k,0]+ox<N+40 and -40<X[k,1]+oy<N+40: d.polygon([(p+ox,e+oy) for p,e in Q],fill=k+1)
        I=np.asarray(idm);on=I>0;cv=r.random(n+1);sh=blur(on.astype(float),2.5);rgb=rgb*(1-.30*np.clip(np.roll(sh,(3,3),(0,1))-on,0,1))[...,None];g=ramp(cv[I],[(0,'4a3420'),(.25,'6e4c2a'),(.5,'8f6a3a'),(.72,'a98848'),(.86,'73793a'),(1,'5d7034')])*(.72+.14*q+.05*b)[...,None];rgb=np.where(on[...,None],g,rgb);h=np.where(on,.42+.12*q+.10*cv[I],h)
    idm=Image.new('I',(N,N),0);d=ImageDraw.Draw(idm);n=90
    for k in range(n):
        x,y=r.random(2)*N;t=r.random()*6.283;P=[(x,y)]
        for z in range(5): t+=(r.random()-.5)*.7;x+=np.cos(t)*18;y+=np.sin(t)*18;P.append((x,y))
        for ox in (0,N,-N):
            for oy in (0,N,-N): d.line([(p+ox,e+oy) for p,e in P],fill=k+1,width=int(2+r.random()*4))
    I=np.asarray(idm);on=I>0;cv=r.random(n+1);rgb=np.where(on[...,None],ramp(cv[I],[(0,'3f3020'),(1,'836a48')]),rgb);h=np.where(on,.72,h);h=blur(h,.9);return rgb*cav(h,7,.85)[...,None],h
def bark(s=810):
    """trunk of a big tree: long soft ridges, cracks across, moss and pale lichen"""
    y,x=np.mgrid[0:N,0:N]/N;w=nz(s,1.5,8,1.5)*.030+nz(s+1,6,30,1.3)*.008;f=nz(s+2,4,60,1.0,ax=(1.,6.));g=nz(s+3,20,200,.9,ax=(1.,5.));u=(x+w)*11;rd=1-np.abs(((u+.35*f)%1)-.5)*2;h=.32+.36*ss(.05,.8,rd)+.10*f+.06*g;cr=ss(1.0,1.9,nz(s+4,8,90,.9,ax=(2.4,.5)));h-=.16*cr;b=nz(s+5,60,500,.4)
    rgb=ramp(np.clip(.5+.9*(h-.5)+.10*nz(s+6,2,20,1.3),0,1),[(0,'3c3226'),(.35,'5d4f3d'),(.65,'7c6d57'),(1,'a19280')])*(1+.05*b)[...,None];rgb*=(1-.30*cr)[...,None];li=ss(1.05,1.6,nz(s+7,6,90,1.1));rgb=mix(rgb,col('a5ab90')*np.ones(3),li*.5);f2=nz(s+8,1.5,10,1.3);rgb,h=_moss(rgb,h,ss(.2,1.7,f2)*.95+.15*(1-rd)*ss(-.5,1,f2),s+20,'414e2a','6c783c');return rgb*cav(h,8,.9)[...,None],h
def thatch(s=830,m=5):
    """roof of palm leaves: five layers, strands hang down"""
    y,x=np.mgrid[0:N,0:N]/N;r=rng(s);out=np.zeros((N,N,3));h=np.zeros((N,N));P=N/m
    for q in range(m*2): # from the lowest row up; rows wrap round
        idm=Image.new('I',(N,N),0);d=ImageDraw.Draw(idm);n=620;Y0=(m-1-(q%m))*P;X=r.random(n)*N;L=P*(1.10+.42*r.random(n));wd=3.+4.5*r.random(n);sl=(r.random(n)-.5)*.26
        for k in range(n):
            for ox in (0,N,-N):
                for oy in (0,N,-N):
                    a,b=X[k]+ox,Y0+oy
                    if b>N or b+L[k]<0 or a<-60 or a>N+60: continue
                    d.polygon([(a-wd[k],b),(a+wd[k],b),(a+wd[k]*.7+sl[k]*L[k]*.7,b+L[k]*.7),(a+sl[k]*L[k],b+L[k]),(a-wd[k]*.7+sl[k]*L[k]*.7,b+L[k]*.7)],fill=k+1)
        I=np.asarray(idm);on=I>0;cv=r.random(n+1);t=((y*N-Y0)%N)/P;c=ramp(cv[I],[(0,'6d5836'),(.3,'8d7448'),(.6,'a88e5c'),(.85,'bfa876'),(1,'7f7a5e')])*(.52+.52*ss(0.,.9,t))[...,None];sh=blur(on.astype(float),6);sh=np.roll(sh,9,0);out=out*(1-.55*np.clip(sh-on,0,1))[...,None];out=np.where(on[...,None],c,out);h=np.where(on,.25+.45*t+.18*cv[I],h)
    a=nz(s+5,2,20,1.3);out=mix(out,out*np.array([.62,.62,.58]),ss(.2,1.8,a)*.6);out,h=_moss(out,h,ss(1.0,2.2,nz(s+6,2,24,1.3))*.8,s+20);h=blur(h,.8);return out*cav(h,6,.8)[...,None],h
