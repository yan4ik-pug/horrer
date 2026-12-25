"""small pictures of the jungle: fern, lianas, hanging moss, net of roots, bamboo, painted wall, signs of the camp"""
from atlo import *
import json as json_
def line_(c,P,w0,w1,cl0,cl1):
    n=len(P)
    for k in range(n-1): t=k/max(1,n-2);c.drawLine(*map(float,P[k]),*map(float,P[k+1]),pt(mix(cl0,cl1,np.array(t)),1,float(w0+(w1-w0)*t)))
def blade(c,x,y,a,l,w,cl,bend=0.,rib=.0):
    """thin leaf from (x,y) in direction a"""
    c.save();c.translate(float(x),float(y));c.rotate(float(np.degrees(a)));p=skia.Path();p.moveTo(0,0);p.quadTo(l*.38,-w+bend*.5,l,bend);p.quadTo(l*.38,w+bend*.5,0,0);c.drawPath(p,pt(cl));p=skia.Path();p.moveTo(0,0);p.quadTo(l*.38,-w+bend*.5,l,bend);p.quadTo(l*.42,bend*.4,0,0);c.drawPath(p,pt(np.clip(cl*1.24,0,1)));c.restore()
def fern(w=352,h=144,s=41):
    """one frond, stem on the left"""
    sf,c=cv(w,h);r=rng(s);n=25;x=lambda t:6+t*(w-16);y=lambda t:h/2+6*np.sin(t*2.6)
    for i in range(n):
        t=(i+1.4)/(n+1.6);L=h*.50*np.sin(np.pi*min(1,t*.86+.12))**.62*(1-.55*t**4)
        for sd in (-1,1):
            a=sd*(1.22-.42*t)+r.normal()*.03;cl=ramp(np.array([np.clip(t*.55+.35*r.random(),0,1)]),[(0,'2f5626'),(.5,'4c7c30'),(1,'86ab48')])[0]*(1. if sd<0 else .84);X,Y=x(t),y(t);m=max(5,int(L/5.6));P=[(X+np.cos(a)*L*q+3*q*q,Y+np.sin(a)*L*q) for q in np.linspace(0,1,m)]
            for k,(px,py) in enumerate(P[1:]):
                q=(k+1)/m;l=(9.6*(1-q)**.55+1.8)*(L/(h*.5))**.4
                for e in (-1,1): blade(c,px,py,a+e*.95,l,3.3,cl*(1. if e<0 else .9))
            line_(c,P,1.8,.6,cl*.9,cl*1.1)
    line_(c,[(x(t),y(t)) for t in np.linspace(0,1,30)],4.2,.9,C_('7a7a3c'),C_('8fae52'));return done(sf,w,h)
def vine(w=96,h=384,s=43):
    """three lianas that hang, with leaves"""
    sf,c=cv(w,h);r=rng(s)
    for q in range(4):
        x0=w*(.2+.6*(q+.5)/4);L=h*(.98,.74,.88,.6)[q];ph=r.uniform(0,6);T=np.linspace(0,1,40);P=[(x0+np.sin(t*7+ph)*5+(np.sin(t*2.2+ph))*7,t*L) for t in T];line_(c,P,2.8,1.2,C_('4c4a2a'),C_('5f6a34'));k=0
        for t in np.arange(.03,1.,.042*(.9+.2*q%2)):
            i=min(39,int(t*39));X,Y=P[i];e=1 if k%2 else -1;k+=1;l=r.uniform(13,21)*(1-.35*t);cl=ramp(np.array([r.random()]),[(0,'2f5423'),(.5,'47752d'),(1,'7ba044')])[0];blade(c,X,Y,np.pi/2-e*r.uniform(.5,1.1),l,l*.42,cl,bend=e*2.)
    return done(sf,w,h)
def hmoss(w=160,h=224,s=45):
    """beard of moss that hangs from branches and edges"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(330):
        t=i/330;x=w*(.06+.88*r.random());b=np.sin(np.pi*x/w)**.6;L=h*(.25+.72*r.random()**1.3)*b;cl=ramp(np.array([np.clip(t*.7+.3*r.random(),0,1)]),[(0,'46502c'),(.5,'6f7c42'),(1,'a2ab6c')])[0];p=skia.Path();p.moveTo(float(x),0);p.cubicTo(float(x+r.normal()*5),float(L*.35),float(x+r.normal()*7),float(L*.7),float(x+r.normal()*6),float(L));c.drawPath(p,pt(cl,1,1.7))
    for i in range(40): x=w*r.random();c.drawOval(skia.Rect.MakeXYWH(float(x-9),float(-6+3*r.random()),18,16),pt(ramp(np.array([r.random()]),[(0,'4e5c2c'),(1,'7f8e48')])[0]))
    return done(sf,w,h)
def rootn(w=256,h=352,s=47):
    """net of roots that grows down over a wall"""
    sf,c=cv(w,h);r=rng(s);Q=[(w*(.12+.76*(i+.5)/6),-4.,r.uniform(8,13),0.) for i in range(6)];S=[]
    while Q:
        x,y,q,a=Q.pop();P=[(x,y,q)]
        while y<h+6 and q>1.1:
            a=a*.82+r.normal()*.16;a-=.012*(x-w/2)/w*0;a+=.10*(1 if x<14 else -1 if x>w-14 else 0);y+=7*np.cos(a);x+=9*np.sin(a);q*=.988;P.append((x,y,q))
            if r.random()<.055 and q>2.2: e=r.choice([-1,1]);f=r.uniform(.45,.75);Q.append((x,y,q*f,a+e*r.uniform(.5,1.1)));q*=np.sqrt(1-f*f*.6)
        S.append(P)
    for P in sorted(S,key=lambda P:P[0][2]):
        cl=C_('7d6d55')*(.72+.4*r.random())
        for f,o,g in ((1.18,0,.50),(1.,0,.92),(.55,-.22,1.25)):
            for A,B in zip(P[:-1],P[1:]): c.drawLine(float(A[0]+o*A[2]),float(A[1]),float(B[0]+o*B[2]),float(B[1]),pt(np.clip(cl*g,0,1),1,float(A[2]*f)))
    c_,a_=done(sf,w,h);m=ss(.9,1.8,blur(r.normal(size=(h,w)),6)/.05*.5);c_=mix(c_,C_('5f6e34')*np.ones(3),np.clip(m,0,1)*.55);return c_,a_
def bambl(w=224,h=192,s=49):
    """twig of bamboo with narrow leaves"""
    sf,c=cv(w,h);r=rng(s)
    for q in range(9):
        a=-np.pi/2+(q/8-.5)*2.7+r.normal()*.1;L=h*.55*(.7+.4*r.random());x0,y0=w/2,h*.62;P=[(x0+np.cos(a)*L*t,y0+np.sin(a)*L*t*.86+18*t*t) for t in np.linspace(0,1,9)];line_(c,P,1.8,.8,C_('6d7a34'),C_('93a04a'))
        for k in range(2,9):
            for e in (-1,1): cl=ramp(np.array([r.random()]),[(0,'3c6428'),(.5,'5f8a34'),(.85,'8fb04e'),(1,'b6a85a')])[0];blade(c,*P[k],a+e*r.uniform(.35,.8)+.25*np.cos(a),r.uniform(26,42),3.6,cl*(1. if e<0 else .86),bend=r.uniform(2,6))
    return done(sf,w,h)
def canop(w=256,h=256,s=51): return leaves(w,h,s,1050,[(0,'1f3a18'),(.45,'345a24'),(.8,'54803a'),(1,'86a850')],(12,23),.34)
def helic(w=112,h=160,s=53):
    """red flower with a comb of cups"""
    sf,c=cv(w,h);r=rng(s);P=[(w*.5+6*np.sin(t*3),h-t*h*.93) for t in np.linspace(0,1,18)];line_(c,P,3.4,2.,C_('5a7a34'),C_('8a5a2c'))
    for k in range(7): t=.44+.075*k;x,y=w*.5+6*np.sin(t*3),h-t*h*.93;e=1 if k%2 else -1;blade(c,x,y,-np.pi/2+e*(1.05-.07*k),46-4*k,8-.6*k,C_(('c8301e','e0492a','d63a22')[k%3]),bend=-e*5);blade(c,x,y,-np.pi/2+e*(1.02-.07*k),(46-4*k)*.98,2.4,C_('e8c04a'),bend=-e*5)
    for a,l in ((-.9,60),(-2.2,54)): blade(c,w*.5,h*.92,a,l,13,C_('4f7f34'))
    return done(sf,w,h)
def mural(w=288,h=144,s=55):
    """what is left of a painting: people with feathers, a boat, sun, birds, border of steps"""
    sf,c=cv(w,h);r=rng(s);O,R_,K,T_,Y=C_('c98a3a'),C_('9c3524'),C_('2c2522'),C_('2f7c78'),C_('e2b85a');c.drawRect(skia.Rect.MakeWH(w,h),pt(C_('d9c49a')))
    for y0 in (0,h-15): c.drawRect(skia.Rect.MakeXYWH(0,y0,w,15),pt(R_))
    for i in range(18):
        for y0,f in ((3,1),(h-12,1)): c.drawPath(path([(i*16+2,y0+9),(i*16+2,y0+5),(i*16+6,y0+5),(i*16+6,y0+1),(i*16+10,y0+1),(i*16+10,y0+5),(i*16+14,y0+5),(i*16+14,y0+9)]),pt(Y if i%2 else T_))
    c.drawCircle(228,46,17,pt(Y));c.drawCircle(228,46,10,pt(R_))
    for a in np.arange(12)*np.pi/6: c.drawLine(228+20*np.cos(a),46+20*np.sin(a),228+27*np.cos(a),46+27*np.sin(a),pt(O,1,3))
    def man(x,y,k,cl,fl):
        c.save();c.translate(x,y);c.scale(k*fl,k);c.drawPath(path([(-7,0),(-9,-20),(-7,-36),(7,-36),(9,-20),(7,0),(2,0),(1,-14),(-1,-14),(-2,0)]),pt(cl));c.drawRect(skia.Rect.MakeXYWH(-10,-23,20,7),pt(Y));c.drawCircle(1,-43,7,pt(C_('8a5030')));c.drawLine(6,-33,18,-25,pt(C_('8a5030'),1,4));c.drawLine(18,-25,20,-40,pt(C_('8a5030'),1,4));c.drawLine(20,-60,20,-10,pt(K,1,1.8));c.drawPath(path([(20,-66),(24,-57),(16,-57)]),pt(T_));c.drawCircle(3,-44,1.4,pt(K))
        for q in range(6): a=-2.9+q*.36;blade(c,-1,-47,a,22,3.2,(T_,R_,Y)[q%3])
        c.restore()
    man(40,126,1.35,R_,1);man(88,126,1.2,T_,1);man(132,126,1.3,O,-1);c.drawPath(path([(160,108),(176,124),(262,124),(280,102),(256,113),(180,113)]),pt(R_));c.drawLine(214,113,214,72,pt(K,1,2.4))
    for q in range(3): man(190+q*26,113,.62,(T_,O,T_)[q],1)
    a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(float)/255.;k=a.shape[0]//h;a=a.reshape(h,k,w,k,4).mean((1,3));n=blur(r.normal(size=(h,w)),5);n/=n.std();m=blur(r.normal(size=(h,w)),1.1);m/=m.std();rgb=a[...,:3]*(1+.05*m)[...,None]*(1-.16*ss(-.5,1.5,n))[...,None];yy,xx=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));al=ss(-1.05,-.80,n+.22*m+.5-np.exp(-e/7.)*1.5);return rgb,al
def chart(w=160,h=112,s=57):
    """hand drawn map with a cross"""
    sf,c=cv(w,h);r=rng(s);c.drawRect(skia.Rect.MakeWH(w,h),pt(C_('d8c394')))
    for q in range(6): t=np.linspace(0,2*np.pi,40);P=[(52+(10+q*8)*np.cos(a)*(1+.12*np.sin(a*3)),52+(7+q*6)*np.sin(a)*(1+.10*np.cos(a*2))) for a in t];[c.drawLine(*map(float,P[i]),*map(float,P[i+1]),pt(C_('9a7c4c'),.8,1.)) for i in range(39)]
    P=[(8+4*i,96-3*i+8*np.sin(i*.6)) for i in range(26)];[c.drawLine(*map(float,P[i]),*map(float,P[i+1]),pt(C_('9c3524'),1,2.2)) for i in range(0,25,2)];x,y=P[-1];c.drawLine(x-7,y-7,x+7,y+7,pt(C_('b0281c'),1,3.4));c.drawLine(x-7,y+7,x+7,y-7,pt(C_('b0281c'),1,3.4));c.drawPath(path([(128,84),(136,72),(144,84),(152,96),(120,96)]),pt(C_('6a5c40')))
    P=[(110+2.2*i,8+3.4*i+5*np.sin(i*.5)) for i in range(18)];[c.drawLine(*map(float,P[i]),*map(float,P[i+1]),pt(C_('4a7c98'),1,3.)) for i in range(17)];rgb,a=done(sf,w,h);n=blur(r.normal(size=(h,w)),7);n/=n.std();return rgb*(1-.10*ss(-.5,1.5,n))[...,None],np.ones((h,w))
def fring(w=256,h=72,s=59):
    """lower edge of a roof of dry leaves: stalks of different length"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(620):
        t=i/620;x=w*r.random();L=h*(.42+.56*r.random()**1.5)*(1. if t<.6 else .8);cl=ramp(np.array([np.clip(.15+.75*t+.2*r.normal()*.5,0,1)]),[(0,'6a5432'),(.4,'9a7f4c'),(.75,'c3a566'),(1,'dcc48a')])[0];k=r.normal()*5;c.drawLine(float(x),-2.,float(x+k),float(L),pt(cl,1,float(r.uniform(1.2,2.6))))
    return done(sf,w,h)
def fall(w=96,h=160,s=61):
    """falling water: threads and foam that go on from the lower edge at the upper one, thin at the sides"""
    sf,c=cv(w,h);r=rng(s)
    def ln(x,y,L,cl,a,b):
        for o in (-h,0,h): c.drawLine(float(x),float(y+o),float(x+r.normal()*.4),float(y+o+L),pt(cl,float(a),float(b)))
    for i in range(60): x=w*(.26+.48*r.random());ln(x,h*r.random(),h*1.05,ramp(np.array([r.random()]),[(0,'6f929c'),(1,'94b4bc')])[0],1.,9.)
    for i in range(330):
        q=np.clip(r.normal()*.62,-1.02,1.02);x=w*(.5+.46*q);L=h*(.12+.5*r.random())*(1-.45*abs(q));cl=ramp(np.array([r.random()]),[(0,'5f8490'),(.35,'8fb0ba'),(.7,'c2d8dd'),(1,'f4fafa')])[0];ln(x,h*r.random(),L,cl,r.uniform(.45,.95),r.uniform(.8,3.2))
    return done(sf,w,h)
def calm(q,s,v,t=(1.05,.985,.95)):
    """leaves less loud: s share of the colour, v light, t tint"""
    c,a=q;y=(c*[.2126,.7152,.0722]).sum(-1,keepdims=True);return np.clip((y+(c-y)*s)*v*np.array(t),0,1),a
def make():
    d=np.load('tex/atl.npz');A0=d['c']/255.;a0=d['h']/255.;C0=json_.load(open('cell.json'));I={}
    def rs(k,w,h): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    for k in 'frond ivy grass A B arrow post2 stain'.split(): x,y,w,h=C0[k];I[k]=(A0[y:y+h,x:x+w],a0[y:y+h,x:x+w])
    rs('ivy',192,240);rs('A',128,128);rs('B',128,128);rs('frond',448,168);rs('grass',224,140);rs('stain',128,104)
    I['canop']=canop();I['crown']=leaves(192,192,61,520,[(0,'2a4a1e'),(.5,'487430'),(1,'8aa84e')],(15,30),.42);I['fern']=fern();I['vine']=vine();I['hmoss']=hmoss();I['rootn']=rootn();I['bambl']=bambl();I['helic']=helic();I['mural']=mural();I['chart']=chart();I['fring']=fring();I['fall']=fall();I['banana']=banana(384,128);I['monst']=monst(160,160);I['reed']=reeds(176,208);I['lily']=lily(192,192)
    for k,t,bg,fg,s in (('s_tab','ТАБІР','5a4a30','efe0b8',411),('s_neb','НЕБЕЗПЕЧНО','c8a028','241c14',412),('s_roz','РОЗКОПКИ №7','3a4a2a','efe0b8',413),('s_ric','РІЧКА','2a4a5e','efe0b8',414)): I[k]=(board(192,56,t,bg,fg,s),np.ones((56,192)))
    for k,s,v in (('canop',.80,.94),('crown',.78,.92),('fern',.80,.92),('vine',.80,.92),('ivy',.84,.92),('bambl',.70,.78),('banana',.80,.92),('monst',.80,.95),('reed',.74,.84),('lily',.80,.80),('hmoss',.80,.86),('frond',.86,.95),('grass',.86,.95)): I[k]=calm(I[k],s,v)
    return I
if __name__=='__main__': pack(make(),'atlj','cellj.json')
