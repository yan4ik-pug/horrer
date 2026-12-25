"""small pictures of the mountain fortress: autumn leaves, banners, tapestry, shields, coloured glass, signs"""
from atlo import *
from atlj import line_,blade,fern
import atlb
import json as json_
import math as math_
def lobed(c,x,y,a,l,cl,n=5):
    """leaf with points (maple, oak)"""
    P=[];c.save();c.translate(float(x),float(y));c.rotate(float(np.degrees(a)))
    for i in range(n*2+1):
        t=-2.35+4.7*i/(n*2);q=l*(.56 if i%2==0 else .27)*(1.05-.22*abs(t)/2.35);P.append((q*np.cos(t)+l*.02,q*np.sin(t)))
    P.append((-l*.30,0));p=path(P);c.drawPath(p,pt(cl));p=path([(-l*.30,0)]+[q for q in P[:n+1]]);c.drawPath(p,pt(cl*1.16));c.drawLine(-l*.46,0,l*.40,0,pt(cl*.62,1,max(.7,l*.045)));c.restore()
def crownl(w,h,s,n,cols,L=(14,25),k=5):
    """bunch of lobed leaves"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(n):
        while True:
            x,y=r.uniform(-1,1,2);d=np.hypot(x,y)
            if d<1 and r.random()<1.25-d*.9: break
        t=i/n;cl=ramp(np.array([np.clip(t*.75+r.normal()*.16+.06,0,1)]),cols)[0]*(.50+.55*t);lobed(c,w/2+x*w*.44,h/2+y*h*.44,r.uniform(0,6.283),r.uniform(*L),cl,k)
    return done(sf,w,h)
def fallen(w=224,h=160,s=5,n=150):
    """leaves lying on the ground"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(n):
        x,y=r.normal(size=2)*[.24,.24]+.5
        if .05<x<.95 and .07<y<.93: lobed(c,x*w,y*h,r.uniform(0,6.28),r.uniform(9,17),ramp(np.array([r.random()]),[(0,'6e3a1c'),(.3,'a8521e'),(.55,'c9782a'),(.8,'d9a23c'),(1,'7a6a34')])[0]*r.uniform(.7,1.05))
    return done(sf,w,h)
def creeper(w=192,h=240,s=7):
    """wild vine in autumn, hangs over the edge of a wall"""
    sf,c=cv(w,h);r=rng(s)
    for q in range(11):
        t_=(q+.5)/11;x=w*(.13+.74*t_)+r.normal()*4;L=h*r.uniform(.55,.96)*(1-.55*abs(2*t_-1)**2.4);top=h*(.05+.20*abs(2*t_-1)**2.+.05*r.random());P=[(x+6*np.sin(t*5+q)+r.normal()*1.2,top+t*(L-top)) for t in np.linspace(0,1,26)];line_(c,P,2.2,.8,col('4a3424'),col('6b4a30'))
        for i,(a,b) in enumerate(P):
            for k in range(int(5*(1-.45*i/26))+1):
                l=r.uniform(11,20)*(1-.35*i/26);lobed(c,a+r.normal()*w*.055,b+r.normal()*5,r.uniform(.6,2.5),l*.92,ramp(np.array([np.clip(r.normal()*.25+.45,0,1)]),[(0,'5a1c18'),(.35,'9c2c1e'),(.65,'c4482a'),(.85,'d98a3a'),(1,'7c7a34')])[0]*r.uniform(.62,1.08),3)
    return done(sf,w,h)
def bracken(w=256,h=104,s=41):
    """frond of bracken in autumn, stem on the left: narrow at the tip, slim leaflets, green to rust"""
    sf,c=cv(w,h,4);r=rng(s);n=19;X=lambda t:5+t*(w-12);Y=lambda t:h/2+5*np.sin(t*2.4)
    for i in range(n):
        t=.06+.92*i/(n-1);L=h*.47*(1-t)**.62*min(1,.55+t*4)+3
        for sd in (-1,1):
            a=sd*(1.28-.55*t)+r.normal()*.04;cl=ramp(np.array([np.clip(.15+.75*r.random()*(.4+.8*t),0,1)]),[(0,'6a6a2e'),(.35,'94822f'),(.7,'b8892f'),(1,'a8602a')])[0]*(1.05 if sd<0 else .86);x0,y0=X(t),Y(t);m=max(4,int(L/3.6))
            for k in range(1,m+1):
                q=k/m;px,py=x0+np.cos(a)*L*q+4*q*q,y0+np.sin(a)*L*q;l=(9.4*(1-q)**.7+2.4)*(L/(h*.47))**.35
                for e in (-1,1):
                    b=a+e*1.05;P=[(px,py),(px+np.cos(b-.5)*l*.55,py+np.sin(b-.5)*l*.55),(px+np.cos(b)*l,py+np.sin(b)*l),(px+np.cos(b+.5)*l*.55,py+np.sin(b+.5)*l*.55)];c.drawPath(path(P),pt(cl*(1.06 if e<0 else .90)*r.uniform(.9,1.06)))
            line_(c,[(x0,y0),(x0+np.cos(a)*L+4,y0+np.sin(a)*L)],1.5,.5,cl*.7,cl*.8)
    line_(c,[(X(t),Y(t)) for t in np.linspace(0,1,30)],3.4,.8,col('5e4a24'),col('a88a3c'));return done(sf,w,h)
def straw(w=224,h=96,s=9):
    sf,c=cv(w,h);r=rng(s)
    for i in range(900):
        x,y=w*np.clip(r.normal()*.22+.5,.04,.96),h*np.clip(r.normal()*.22+.5,.06,.94);a=r.uniform(0,3.14);l=r.uniform(8,26);cl=ramp(np.array([r.random()]),[(0,'8a6a34'),(.5,'c49c52'),(1,'ecd08c')])[0]*r.uniform(.7,1.05);c.drawLine(float(x-l*np.cos(a)/2),float(y-l*np.sin(a)/2),float(x+l*np.cos(a)/2),float(y+l*np.sin(a)/2),pt(cl,1,float(r.uniform(.8,1.7))))
    return done(sf,w,h)
def flowers(w=160,h=112,s=11):
    """grass with late flowers"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(170): x=w*r.uniform(.06,.94);blade(c,x,h,-np.pi/2+r.normal()*.30,h*r.uniform(.35,.85),r.uniform(1.6,3.),ramp(np.array([r.random()]),[(0,'4a5a2a'),(.5,'75823c'),(1,'a89a52')])[0],r.normal()*.25)
    for i in range(26):
        x,y=w*r.uniform(.1,.9),h*r.uniform(.12,.55);k=r.uniform(3.,5.);cl=col(['d8c23a','c65a8a','e8e2cc','8a5ab0'][i%4])
        c.drawLine(float(x),float(y),float(x+r.normal()*5),float(h),pt(col('5a6a30'),1,1.1))
        for q in range(6): a=q*1.047+i;c.drawCircle(float(x+k*.8*np.cos(a)),float(y+k*.8*np.sin(a)),float(k*.50),pt(cl*r.uniform(.8,1.05)))
        c.drawCircle(float(x),float(y),float(k*.42),pt(col('7a5a22')))
    return done(sf,w,h)
def geran(w=168,h=84,s=23):
    """geraniums for the boxes under the windows: round leaves, red balls of flowers"""
    sf,c=cv(w,h,4);r=rng(s)
    for i in range(95):
        x,y=w*r.uniform(.05,.95),h*(1-abs(r.normal())*.26-.04);k=r.uniform(5,9.5);cl=ramp(np.array([np.clip(r.random()*.7+.3*(1-y/h),0,1)]),[(0,'26401e'),(.5,'44692c'),(1,'7a9a48')])[0]
        for q in range(7): a=q*.8976+i;c.drawCircle(float(x+k*.52*np.cos(a)),float(y+k*.52*np.sin(a)),float(k*.42),pt(cl*r.uniform(.88,1.05)))
        c.drawCircle(float(x),float(y),float(k*.6),pt(cl*.92))
    for i in range(13):
        x,y=w*(.06+.88*(i+.5)/13)+r.normal()*3,h*r.uniform(.13,.46);k=r.uniform(5.5,8.5);c.drawLine(float(x),float(y),float(x+r.normal()*5),float(h*.95),pt(col('5a7034'),1,1.3));b=col(['c8281e','d8442e','b81e24','e0685a'][i%4])
        for q in range(20):
            a,d=r.uniform(0,6.283),k*np.sqrt(r.random());c.drawCircle(float(x+d*np.cos(a)),float(y+d*np.sin(a)*.86),float(r.uniform(1.5,2.5)),pt(b*r.uniform(.68,1.10)*(1.1-.35*(np.sin(a)*d/k>0))))
    return done(sf,w,h)
def _wear(sf,w,h,s,a=.10):
    c,al=done(sf,w,h);r=rng(s);n=blur(r.normal(size=(h,w)),1.2);n/=n.std();m=blur(r.normal(size=(h,w)),10);m/=m.std();y,x=np.mgrid[0:h,0:w];return np.clip(c*(1+.035*n+a*m*.5+.06*np.sin(x*.42+1.3*np.sin(y*.02)))[...,None],0,1),al
def _stag(c,x,y,k,cl):
    """head of a stag with horns, front"""
    p=pt(cl);P=[(-.16,-.10),(-.40,-.20),(-.42,-.08),(-.20,.02),(-.13,.34),(-.08,.46),(.08,.46),(.13,.34),(.20,.02),(.42,-.08),(.40,-.20),(.16,-.10)];c.drawPath(path([(x+a*k,y+b*k) for a,b in P]),p)
    for sg in (-1,1):
        q=[(.07,-.10),(.16,-.34),(.34,-.54),(.40,-.80)];w=k*.075
        for i in range(3): c.drawLine(*[float(v) for v in (x+sg*q[i][0]*k,y+q[i][1]*k,x+sg*q[i+1][0]*k,y+q[i+1][1]*k)],pt(cl,1,float(w*(1-.18*i))))
        for (a,b),(e,f) in (((.16,-.34),(.04,-.58)),((.25,-.44),(.50,-.44)),((.34,-.54),(.20,-.78)),((.36,-.64),(.56,-.70))): c.drawLine(float(x+sg*a*k),float(y+b*k),float(x+sg*e*k),float(y+f*k),pt(cl,1,float(w*.72)))
def _tower(c,x,y,k,cl,bg):
    p=pt(cl);b=pt(bg);R=lambda x0,y0,x1,y1,q:c.drawRect(skia.Rect.MakeLTRB(*[float(v) for v in (x+x0*k,y+y0*k,x+x1*k,y+y1*k)]),q);R(-.26,-.30,.26,.52,p);R(-.36,-.50,.36,-.28,p)
    for i in (-1,0,1): R(-.07+i*.27-.02,-.66,.07+i*.27+.02,-.48,p)
    R(-.40,.44,.40,.56,p);R(-.10,.16,.10,.56,b);c.drawCircle(float(x),float(y+.16*k),float(.10*k),b)
    for i in (-1,1): R(i*.13-.03,-.16,i*.13+.03,.02,b)
def banner(w=112,h=256,s=13,bg='8c1f1c',fg='d9a93c',kind=0,rim='e2c06a'):
    """long flag with two tails"""
    sf,c=cv(w,h);b,f,q=col(bg),col(fg),col(rim);c.drawPath(path([(2,2),(w-2,2),(w-2,h-3),(w/2,h*.83),(2,h-3)]),pt(b))
    for x in (7,w-7): c.drawLine(x,4,x,float(h-14 if x<w/2 else h-14),pt(q,1,3.))
    c.drawLine(4,9,w-4,9,pt(q,1,4.));c.drawLine(7,h-14,float(w/2),float(h*.83-10),pt(q,1,3.));c.drawLine(w-7,h-14,float(w/2),float(h*.83-10),pt(q,1,3.))
    for y in (.34,): (_stag if kind==0 else _tower)(c,w/2,h*y+(8 if kind==0 else 0),w*.72,f,*(() if kind==0 else (b,)))
    for i in range(5): y=h*(.58+.045*i);W_=w*(.30-.05*i);c.drawPath(path([(w/2-W_,y),(w/2,y+7),(w/2+W_,y),(w/2+W_,y+4),(w/2,y+11),(w/2-W_,y+4)]),pt(f*.92))
    return _wear(sf,w,h,s)
def shield(w=96,h=112,s=17,bg='8c1f1c',fg='d9a93c',kind=0):
    sf,c=cv(w,h);T=np.linspace(0,1,24);R=[(w/2+(w/2-3)*np.cos(t*np.pi/2)**.62,h*.40+(h*.57)*np.sin(t*np.pi/2)) for t in T];P=[(3,4),(w-3,4),(w-3,h*.40)]+R+[(w-x,y) for x,y in R[::-1]]+[(3,h*.40)];c.drawPath(path(P),pt(col('8d8a82')));m=lambda k:[(w/2+(x-w/2)*k,h*.46+(y-h*.46)*k) for x,y in P];c.drawPath(path(m(.88)),pt(col(bg)));q=path(m(.88));c.save();c.clipPath(q)
    if kind==0: c.drawRect(skia.Rect.MakeLTRB(0,0,w/2,h),pt(col(bg)*.72));_stag(c,w/2,h*.50,w*.60,col(fg))
    elif kind==1: _tower(c,w/2,h*.44,w*.62,col(fg),col(bg))
    else:
        for i in range(-3,6): c.drawPath(path([(i*w*.36,0),(i*w*.36+w*.18,0),(i*w*.36+w*.18+h*.6,h),(i*w*.36+h*.6,h)]),pt(col(fg)))
    c.restore();return _wear(sf,w,h,s,.16)
def tapestry(w=256,h=160,s=19):
    """woven picture: forest, two stags, a tower on the hill"""
    sf,c=cv(w,h);r=rng(s);c.drawRect(skia.Rect.MakeLTRB(0,0,w,h),pt(col('5a1f1c')));c.drawRect(skia.Rect.MakeLTRB(9,9,w-9,h-9),pt(col('d2ae5a')));c.drawRect(skia.Rect.MakeLTRB(12,12,w-12,h-12),pt(col('2f3f44')))
    for i in range(30): c.drawCircle(float(4.5 if i%2 else w-4.5),float(8+i*5),2.2,pt(col('d2ae5a')))
    for i in range(24): c.drawCircle(float(12+i*10.4),4.5,2.2,pt(col('d2ae5a')));c.drawCircle(float(12+i*10.4),float(h-4.5),2.2,pt(col('d2ae5a')))
    c.drawPath(path([(12,96),(52,74),(96,84),(140,58),(188,72),(w-12,60),(w-12,h-12),(12,h-12)]),pt(col('3f5a3a')));_tower(c,140,40,40,col('c9b58a'),col('2f3f44'))
    for i in range(16):
        x=22+i*14.4+r.normal()*3;y=100+r.normal()*7+(12 if i%2 else 0);cl=col(['7a8a3c','b06a2c','59702f','c4923a'][i%4])
        c.drawLine(float(x),float(y),float(x),float(y+22),pt(col('6b4a2c'),1,3.))
        for q in range(4): c.drawCircle(float(x+r.normal()*4),float(y-4+r.normal()*4),float(r.uniform(5,8)),pt(cl*r.uniform(.8,1.1)))
    for x,sg in ((92,1),(172,-1)):
        y=122;q=pt(col('d8b888'));c.drawOval(skia.Rect.MakeLTRB(x-17,y-9,x+17,y+7),q)
        for a in (-13,-8,9,14): c.drawLine(float(x+a),float(y+3),float(x+a),float(y+22),pt(col('d8b888'),1,3.2))
        c.drawPath(path([(x+sg*12,y-5),(x+sg*20,y-24),(x+sg*26,y-22),(x+sg*20,y+2)]),q);c.drawOval(skia.Rect.MakeLTRB(min(x+sg*18,x+sg*33),y-29,max(x+sg*18,x+sg*33),y-20),q)
        for t in (-.5,-.1,.35): c.drawLine(float(x+sg*22),float(y-28),float(x+sg*22+18*np.sin(t)),float(y-28-18*np.cos(t)),pt(col('f0deb0'),1,1.8))
    for i in range(60): x,y=r.uniform(16,w-16),r.uniform(116,h-16);c.drawCircle(float(x),float(y),1.6,pt(col(['e2c06a','c65a5a','e8e2cc'][i%3])))
    a,al=_wear(sf,w,h,s,.12);y,x=np.mgrid[0:h,0:w];a=a*(1+.05*np.where((x+y)%2,1,-1))[...,None];return a,al
def rose(w=160,s=21):
    """round window of coloured glass, stone tracery"""
    y,x=np.mgrid[0:w*2,0:w*2]/2.-w/2+.25;R=np.hypot(x,y);T=np.arctan2(y,x);q=w/2;C=np.ones((w*2,w*2,3))*col('24405e');led=np.full(R.shape,9.);P=['c23a2c','2f62a8','e0a636','3f8f62','d8cfae','7a3f8f']
    for (r0,r1,n,o) in ((.30,.58,8,0),(.58,.88,16,.5)):
        k=np.floor((T+np.pi)/(2*np.pi)*n+o).astype(int);m=(R>r0*q)&(R<r1*q);C[m]=np.array([col(P[(i*5+int(n/8))%6]) for i in range(64)])[k[m]%64];f=((T+np.pi)/(2*np.pi)*n+o)%1;led=np.where(m,np.minimum(led,np.minimum(f,1-f)*2*np.pi/n*R-1.6),led)
        a=((k+.5-o)/n*2*np.pi)-np.pi;cx,cy=np.cos(a)*(r0*.42+r1*.58)*q,np.sin(a)*(r0*.42+r1*.58)*q;d=np.hypot(x-cx,y-cy);z=(r1-r0)*q*.27;C=np.where((m&(d<z))[...,None],C*.45+col('f0d890')*.55,C);led=np.where(m,np.minimum(led,np.abs(d-z)),led)
    m=R<.30*q;C[m]=col('e0a636');k=np.floor((T+np.pi)/(2*np.pi)*6).astype(int)%2;C[m&(k==1)]=col('c23a2c');C[R<.12*q]=col('f0e2b0')
    for r0 in (.12,.30,.58,.88): led=np.minimum(led,np.abs(R-r0*q)-(1.4 if r0>.2 else .4))
    C=C*(1+.10*nz(s,3,40,1.2)[:w*2,:w*2])[...,None];C=mix(col('8a8272')*np.ones(3),C,ss(.6,1.7,led));C[R>.89*q]=col('9a917e');A=ss(q-.5,q-1.5,R);f=lambda a:a.reshape(w,2,w,2,-1).mean((1,3));return f(C),f(A)[...,0]
def leaded(w=112,h=208,s=23):
    """window of small panes in lead, round top"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;X,Y=x-w/2,y-w/2;top=np.where(y<w/2,np.hypot(X,Y),np.abs(X))-(w/2-1);A=ss(.5,-.5,top);k=17.;f1,f2=((X+Y*.72)%k),((X-Y*.72)%k);i=np.floor((X+Y*.72)/k).astype(int)*31+np.floor((X-Y*.72)/k).astype(int)*17;r=rng(s);cv_=r.random(997)[i%997];C=ramp(cv_,[(0,'3a4f4c'),(.4,'5d7468'),(.7,'8a9474'),(.9,'c9b46a'),(1,'e6c878')]);e=np.minimum(np.minimum(f1,k-f1),np.minimum(f2,k-f2))*.81;e=np.minimum(e,np.where(np.abs(X)<2.2,0,9.));e=np.minimum(e,-top-3.);C=mix(col('2c2a28')*np.ones(3),C*(1+.09*nz(s,3,40,1.2)[:h*2,:w*2])[...,None],ss(.7,1.5,e));q=lambda a:a.reshape(h,2,w,2,-1).mean((1,3));return q(C),q(A)[...,0]
def wattle(w=192,h=96,s=25):
    """woven fence of hazel rods"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;r=rng(s);n=12;p=h/n;i=np.floor(y/p).astype(int);v=(y/p)%1-.5;ph=(x/24.+i%2)*np.pi;b=np.cos(ph);jt=r.normal(size=n)[np.clip(i,0,n-1)]*.05;d=np.abs(v+jt)-(.40+.05*b);A=ss(.10,-.06,d);cl=ramp(r.random(n)[np.clip(i,0,n-1)],[(0,'5c4430'),(.5,'86694a'),(1,'a88a62')]);C=cl*(.62+.42*np.sqrt(np.clip(1-(v*2.2)**2,0,1))+.20*b)[...,None]*(1+.10*nz(s,2,200,.9,ax=(8,1))[:h*2,:w*2])[...,None]
    st=np.abs(((x+12)%24)-12)-2.6;front=((np.floor((x+12)/24)+i)%2==0);m=(st<0)&(front|(A<.5));C=np.where(m[...,None],col('6b5038')*(1.1-.25*np.abs(st/2.6+1))[...,None],C);A=np.maximum(A,m*1.);q=lambda a:a.reshape(h,2,w,2,-1).mean((1,3));return q(C),q(A)[...,0]
def broad(w=112,h=136,s=61,cols=None,slim=0.):
    """whole tree with leaves for the far forest, light from the upper left"""
    sf,c=cv(w,h);r=rng(s);c.drawPath(path([(w*.46,h),(w*.485,h*.55),(w*.515,h*.55),(w*.55,h)]),pt(col('4a3a2a')))
    for a in (-.5,-.2,.25,.55): c.drawLine(float(w*.5),float(h*.70),float(w*(.5+a*.55)),float(h*(.42+abs(a)*.12)),pt(col('4a3a2a'),1,2.2))
    L=[];n=28
    for i in range(n):
        t=i/(n-1);y=.80-.66*t+r.normal()*.02;wd=(.40-.06*slim)*math_.sqrt(max(.05,1-((y-.46)/.40)**2));x=.5+(-1)**i*r.uniform(.05,1)*wd*.86;L.append((x*w,y*h,w*r.uniform(.13,.19)*(1-.25*slim),h*r.uniform(.085,.125)))
    for i,(x,y,a,b) in enumerate(L):
        for k in range(110):
            an=r.uniform(0,6.283);q=math_.sqrt(r.random());px,py=x+a*q*np.cos(an),y+b*q*np.sin(an)
            if not(3<px<w-3 and 3<py<h-3): continue
            li=np.clip(.46-.34*(py-y)/b-.20*(px-x)/a+.22*(1-py/h)+r.normal()*.12-.18*(1-i/n),0,1);c.drawOval(skia.Rect.MakeLTRB(float(px-r.uniform(1.3,2.6)),float(py-r.uniform(1.,2.)),float(px+r.uniform(1.3,2.6)),float(py+r.uniform(1.,2.))),pt(ramp(np.array([li]),cols)[0]))
    return done(sf,w,h)
def firp(w=88,h=136,s=71,cols=None):
    """whole fir for the far forest"""
    sf,c=cv(w,h);r=rng(s);c.drawPath(path([(w*.47,h),(w*.49,h*.1),(w*.51,h*.1),(w*.53,h)]),pt(col('3c3026')));n=15
    for i in range(n):
        t=i/(n-1);y0=h*(.95-.86*t);R=w*.46*(1-t)**.86+2.;m=int(9+R*1.0)
        for k in range(m*3):
            u=r.uniform(-1,1);x=w/2+u*R;dy=abs(u)*h*.030+r.uniform(0,h*.045);l=r.uniform(4,9)*(1-.4*t);li=np.clip(.30+.30*(-u*.6)+.25*r.random()+.20*t+(.16 if k%3==0 else -.12),0,1);c.drawLine(float(x),float(y0-h*.05+dy),float(x+u*l*.9+r.normal()),float(y0-h*.05+dy+l*.55),pt(ramp(np.array([li]),cols)[0],1,float(r.uniform(1.4,2.6))))
    return done(sf,w,h)
def make():
    d=np.load('tex/atl.npz');A0=d['c']/255.;a0=d['h']/255.;C0=json_.load(open('cell.json'));I={}
    def rs(k,w,h): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((w,h),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    for k in 'ivy grass A B arrow post2 stain post1'.split(): x,y,w,h=C0[k];I[k]=(A0[y:y+h,x:x+w],a0[y:y+h,x:x+w])
    rs('ivy',144,180);rs('A',128,128);rs('B',128,128);rs('grass',208,130);rs('stain',112,90);rs('post1',84,112);rs('post2',84,112);rs('arrow',112,84)
    I['maple']=crownl(224,224,31,620,[(0,'6a2a14'),(.3,'a8441c'),(.55,'cc6a24'),(.8,'e09a38'),(1,'ecc25a')]);I['birch']=leaves(224,224,33,1500,[(0,'6e5a1c'),(.4,'a8862a'),(.75,'cda83c'),(1,'e6ca6a')],(11,19),.42);I['oakg']=crownl(224,224,35,640,[(0,'3a4420'),(.4,'5f6a2c'),(.75,'8c8a3a'),(1,'b89c48')],(15,26),4)
    p=atlb.pine(512,3);I['pine']=(p[0],p[1]);rs('pine',320,160);c,a=I['pine'];y=(c*[.3,.59,.11]).sum(-1);gr=ramp(np.clip((y-.12)*1.2,0,1),[(0,'1d2c1c'),(.4,'33482a'),(1,'5c7040')]);I['pine']=(gr,a)
    I['creep']=creeper();I['fallen']=fallen();I['straw']=straw();I['flow']=flowers();I['gera']=geran();I['fern']=bracken()
    I['ban0']=banner();I['ban1']=banner(112,256,14,'24464a','e6dcc0',1,'c9a24a');I['ban2']=banner(112,256,15,'d8c8a0','7a1f1c',0,'7a1f1c');I['tap']=tapestry();I['shi0']=shield();I['shi1']=shield(96,112,18,'24464a','e6dcc0',1);I['shi2']=shield(96,112,19,'c9a24a','5a1f1c',2)
    I['rose']=rose();I['lead']=leaded();I['glassc']=glassc(112,208);I['wattle']=wattle()
    I['trM']=broad(112,136,61,[(0,'4a1f10'),(.35,'9a4218'),(.65,'cf7428'),(1,'eeb452')]);I['trB']=broad(96,136,62,[(0,'5a4a1a'),(.4,'a08430'),(.75,'d0ac40'),(1,'eed67a')],1.);I['trO']=broad(112,136,63,[(0,'2a3018'),(.4,'566028'),(.75,'8a8a3a'),(1,'bcae58')]);I['trR']=broad(112,136,64,[(0,'3c120e'),(.4,'86281a'),(.75,'b84a26'),(1,'de8840')])
    I['fir1']=firp(88,136,71,[(0,'16241a'),(.45,'2c4630'),(1,'5e7a4c')]);I['fir2']=firp(76,136,72,[(0,'141f1a'),(.45,'28402e'),(1,'587048')])
    for k,t,bg,fg,s in (('s_kor','КОРЧМА','4a2c1c','efd9a0',511),('s_kuz','КУЗНЯ','2e3236','e6d3a4',512),('s_zbr','ЗБРОЯРНЯ','5a1f1c','efd9a0',513),('s_sta','СТАЙНЯ','3c4a2c','efe0b8',514),('s_pek','ПЕКАРНЯ','6b4a22','f4e4bc',515),('s_mly','МЛИН','2c4650','efe0b8',516)): I[k]=(board(176,52,t,bg,fg,s),np.ones((52,176)))
    return I
if __name__=='__main__': pack(make(),'atlc','cellc.json')
