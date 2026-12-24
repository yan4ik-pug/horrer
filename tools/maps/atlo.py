"""small pictures of the oasis: big leaves, reeds, lilies, flowers, screens, coloured glass, signs"""
from atlp import *
from atl import board,carpet
from atlt import pack
import skia
def cv(w,h,k=3): sf=skia.Surface(w*k,h*k);c=sf.getCanvas();c.clear(0);c.scale(k,k);return sf,c
def done(sf,w,h):
    """colour without dark rims, alpha"""
    a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(float)/255.;H,W=a.shape[:2];k=W//w;p=a.copy();al=a[...,3];q=al>.02;rgb=np.where(q[...,None],a[...,:3],0)
    if k>1:
        w_=al.reshape(h,k,w,k).mean((1,3));c=(rgb*al[...,None]).reshape(h,k,w,k,3).sum((1,3))/np.maximum(al.reshape(h,k,w,k).sum((1,3)),1e-4)[...,None]
    else: w_,c=al,rgb
    m=w_>.35;i=ndi.distance_transform_edt(~m,return_distances=False,return_indices=True);c=c[i[0],i[1]];return c,ss(.25,.62,w_)
def pt(c,a=1.,st=None,sh=None):
    p=skia.Paint(AntiAlias=True);p.setColor(skia.Color4f(*[float(v) for v in np.clip(c,0,1)],a))
    if st: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap)
    if sh is not None: p.setShader(sh)
    return p
def path(P,close=True):
    q=skia.Path();q.moveTo(*map(float,P[0]));[q.lineTo(*map(float,z)) for z in P[1:]]
    if close: q.close()
    return q
def C_(h): return col(h)
def banana(w=448,h=144,s=3):
    """broad leaf with a rib and torn edge, stem on the left"""
    sf,c=cv(w,h);r=rng(s);n=120;t=np.linspace(0,1,n);x=8+t*(w-14);yc=h/2+7*np.sin(t*2.4);W=(h*.46)*np.clip(np.sin(np.pi*np.clip(t*.97+.03,0,1)**.62),0,1)**.62;W[t<.05]*=t[t<.05]/.05
    for sd in (-1,1):
        # strips along the side ribs; some gaps
        k=0;edges=[0]
        while k<n-1: k=min(n-1,k+int(r.integers(3,9)));edges.append(k)
        for a,b in zip(edges[:-1],edges[1:]):
            g=.0 if r.random()<.55 else r.uniform(1.,3.4);lean=11;sh=1+r.uniform(-.13,.13);i=np.arange(a,b+1);e=[(x[j]+lean*(W[j]/60)+(-g if j==b else g if j==a else 0),yc[j]+sd*W[j]*(1-.03*r.random())) for j in i];P=[(x[j],yc[j]) for j in i]+e[::-1];base=ramp(np.array([t[a]*.6+.2*r.random()]),[(0,'3f7030'),(.5,'5b8c3a'),(1,'83a84c')])[0]*sh*(1. if sd>0 else .84);c.drawPath(path(P),pt(base))
            for j in range(a,b): c.drawLine(float(x[j]),float(yc[j]),float(x[j]+lean*(W[j]/60)),float(yc[j]+sd*W[j]*.96),pt(base*(.86 if j%2 else 1.13),.55,.7))
            if r.random()<.22: j=(a+b)//2;c.drawPath(path([e[len(e)//2],(e[len(e)//2][0]-9,e[len(e)//2][1]),(x[j]+lean*.8*(W[j]/60),yc[j]+sd*W[j]*.80)]),pt(C_('a98a4a')))
    for j in range(n-1): c.drawLine(float(x[j]),float(yc[j]),float(x[j+1]),float(yc[j+1]),pt(C_('b9c47a'),1,max(1.2,6.*(1-t[j])**.7)));
    return done(sf,w,h)
def monst(w=192,h=192,s=5):
    """round leaf with deep cuts, stem at the bottom"""
    sf,c=cv(w,h);r=rng(s);cx,cy=w/2,h*.55;a=np.linspace(-np.pi*.97,np.pi*.97,260);R=(w*.47)*(1-.16*np.abs(a)/np.pi)*(1-.10*np.cos(a*1.));cut=np.ones_like(a)
    for q in np.linspace(-2.5,2.5,12): cut*=1-.62*np.exp(-((a-q)/.055)**2)
    P=[(cx+np.sin(b)*u*v,cy-np.cos(b)*u*v*1.05) for b,u,v in zip(a,R,cut)];c.save();c.clipPath(path(P),True);y,x=0,0
    for i in range(26): c.drawCircle(cx,cy,w*.5*(1-i/26),pt(mix(C_('355f2c'),C_('5f9440'),np.array(i/26))))
    for q in np.linspace(-2.75,2.75,13): c.drawLine(cx,cy+8,float(cx+np.sin(q)*w*.5),float(cy-np.cos(q)*w*.5),pt(C_('a9c878'),.75,1.5));[c.drawLine(float(cx+np.sin(q)*w*u),float(cy-np.cos(q)*w*u),float(cx+np.sin(q+.16)*w*(u+.09)),float(cy-np.cos(q+.16)*w*(u+.09)),pt(C_('8fb468'),.5,.8)) for u in (.16,.24,.32,.40)]
    c.restore();c.drawLine(cx,cy,cx,h-1,pt(C_('6a8a4a'),1,4));return done(sf,w,h)
def reeds(w=224,h=256,s=7):
    """papyrus: stems with umbrellas of thin leaves"""
    sf,c=cv(w,h);r=rng(s)
    for i in range(20):
        x0=w*(.28+.44*r.random());x1=w*(.10+.80*r.random());y1=h*(.16+.40*r.random());cl=mix(C_('4f7434'),C_('8aa650'),np.array(r.random()))*(.8+.3*r.random());t=np.linspace(0,1,14);X=x0+(x1-x0)*t**1.6;Y=h-(h-y1)*t;[c.drawLine(float(X[k]),float(Y[k]),float(X[k+1]),float(Y[k+1]),pt(cl,1,2.4-1.*t[k])) for k in range(13)]
        for q in range(34):
            a=-np.pi/2+r.normal()*1.05;l=r.uniform(16,38);bx,by=x1+np.cos(a)*l*.55,y1+np.sin(a)*l*.6;ex,ey=x1+np.cos(a)*l*1.05,y1+np.sin(a)*l*.55+l*.34;p=skia.Path();p.moveTo(float(x1),float(y1));p.quadTo(float(bx),float(by),float(ex),float(ey));c.drawPath(p,pt(cl*(.85+.5*r.random()),1,1.15))
    for i in range(26): x0=w*(.2+.6*r.random());a=r.normal()*.28;l=h*(.25+.45*r.random());p=skia.Path();p.moveTo(float(x0-2.2),h);p.quadTo(float(x0+np.sin(a)*l*.4),float(h-l*.6),float(x0+np.sin(a)*l*1.2),float(h-l));p.quadTo(float(x0+np.sin(a)*l*.4+3),float(h-l*.5),float(x0+2.2),h);p.close();c.drawPath(p,pt(mix(C_('54762f'),C_('a0a857'),np.array(r.random()))))
    return done(sf,w,h)
def lily(w=256,h=256,s=9):
    """pads and flowers from above"""
    sf,c=cv(w,h);r=rng(s);L=[]
    for _ in range(900):
        R=r.uniform(17,38);x,y=r.uniform(R+2,w-R-2),r.uniform(R+2,h-R-2)
        if all(np.hypot(x-a,y-b)>(R+q)*.86 for a,b,q in L): L.append((x,y,R))
        if len(L)>15: break
    for x,y,R in L:
        a0=r.uniform(0,6.28);cl=mix(C_('3f6e34'),C_('74994a'),np.array(r.random()));a=np.linspace(a0+.16,a0+2*np.pi-.16,48);P=[(x,y)]+[(x+np.cos(q)*R*(1+.02*np.sin(q*9)),y+np.sin(q)*R*(1+.02*np.sin(q*9))) for q in a];c.drawPath(path(P),pt(cl*.72));P=[(x,y)]+[(x+np.cos(q)*R*.94,y+np.sin(q)*R*.94) for q in a];c.drawPath(path(P),pt(cl))
        for q in np.linspace(a0+.3,a0+2*np.pi-.3,13): c.drawLine(float(x),float(y),float(x+np.cos(q)*R*.86),float(y+np.sin(q)*R*.86),pt(cl*1.35,.6,.9))
    for x,y,R in L[:4]:
        for k,(rr,cc) in enumerate(((15,'d98ab0'),(11,'eab4cc'),(7,'f6dde6'))):
            for q in range(9): a=q*6.283/9+k*.35;c.save();c.translate(float(x+5),float(y-4));c.rotate(float(np.degrees(a)));c.drawOval(skia.Rect.MakeLTRB(2,-rr*.24,rr,rr*.24),pt(C_(cc)*(1-.05*(q%2))));c.restore()
        c.drawCircle(float(x+5),float(y-4),3.2,pt(C_('e8b83a')))
    return done(sf,w,h)
def leaves(w,h,s,n,cols,L=(9,17),wd=.36,shape='round',fl=None,fr=None,nf=0):
    """bunch of leaves with flowers or fruit"""
    sf,c=cv(w,h);r=rng(s)
    def place():
        while True:
            x,y=r.uniform(0,1,2)*2-1;d=np.hypot(x,y) if shape=='round' else abs(x)
            if d<1 and (shape!='round' or r.random()<1.25-d*.9): return w/2+x*w*.455,h/2+y*h*.455,d
    for i in range(n):
        x,y,d=place();t=i/n;a=r.uniform(0,6.283) if shape=='round' else r.normal()*.5+np.pi/2;l=r.uniform(*L);cl=ramp(np.array([np.clip(t*.8+r.normal()*.14,0,1)]),cols)[0]*(.55+.5*t);c.save();c.translate(float(x),float(y));c.rotate(float(np.degrees(a)));p=skia.Path();p.moveTo(-l/2,0);p.quadTo(0,-l*wd,l/2,0);p.quadTo(0,l*wd,-l/2,0);c.drawPath(p,pt(cl));p=skia.Path();p.moveTo(-l/2,0);p.quadTo(0,-l*wd,l/2,0);p.close();c.drawPath(p,pt(cl*1.22));c.restore()
        if fl and i%max(1,n//nf)==0 and t>.25:
            x,y,d=place();k=r.uniform(5.,8.5);cc=C_(fl[int(r.integers(len(fl)))])*(.75+.35*r.random());a0=r.uniform(0,6.28)
            for q in range(3): a=a0+q*2.09;c.save();c.translate(float(x),float(y));c.rotate(float(np.degrees(a)));p=skia.Path();p.moveTo(0,0);p.cubicTo(k*.4,-k*.7,k*1.1,-k*.5,k*1.15,0);p.cubicTo(k*1.1,k*.5,k*.4,k*.7,0,0);c.drawPath(p,pt(cc*(1-.10*q)));c.restore()
            c.drawCircle(float(x),float(y),1.1,pt(C_('f4ecc8')))
        if fr and i%max(1,n//nf)==0 and t>.45:
            x,y,d=place();k=r.uniform(8.5,11.);cc=C_(fr)
            for q in range(8): c.drawCircle(float(x-q*.33),float(y-q*.38),float(k*(1-q/8.5)),pt(cc*(.70+.055*q)))
    return done(sf,w,h)
def screen(w=192,h=192,s=11):
    """turned wood lattice, holes are open"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;p=24.;u,v=(x%p)-p/2,(y%p)-p/2;R=np.hypot(u,v);d=np.minimum(np.minimum(np.abs(u)-2.0,np.abs(v)-2.0),R-6.2);u2,v2=((x+p/2)%p)-p/2,((y+p/2)%p)-p/2;d=np.minimum(d,np.hypot(u2,v2)-3.4);dg=np.minimum(np.abs(u-v),np.abs(u+v))/1.414-1.1;d=np.minimum(d,dg);k=np.clip(-d/2.2,0,1);C=mix(C_('4a2f1c'),C_('a47a4c'),k)*(.92+.10*np.sin(y*.9)[...,None]*.5+.05*rng(s).normal(size=x.shape)[...,None]);A=ss(.35,-.35,d);b=np.minimum(np.minimum(x,w-.5-x),np.minimum(y,h-.5-y));e=ss(8.2,7.6,b);C=mix(C,C_('7a5232')*np.ones(3)*(1+.10*np.sin(x*.5+y*.5))[...,None],e);A=np.maximum(A,e)
    q=lambda a:a.reshape(h,2,w,2,-1).mean((1,3));return q(C[...,None].reshape(h*2,w*2,3)),q(A)[...,0]
def glassc(w=160,h=256,s=13):
    """window of coloured glass in plaster; the round top is cut by alpha"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;P=['c8402e','2f6fae','e2a83a','3f9a6a','e8dcb8','7a4a9a'];X,Y=x-w/2,y-w/2;top=np.where(y<w/2,np.hypot(X,Y),np.abs(X))-(w/2-1);A=ss(.5,-.5,top);R=np.hypot(X,Y);th=np.arctan2(Y,X);C=np.ones((h*2,w*2,3))*C_('d8c8a4');led=np.full(x.shape,9.)
    def put(m,c): C[m]=C_(c)
    ring=(R<w/2-9);sec=(np.floor((th+np.pi)/(np.pi/8)).astype(int))%2;put(ring,'2f6fae');put(ring&(sec==1),'e2a83a');put(R<w*.30,'c8402e');put(R<w*.22,'e8dcb8');put(R<w*.13,'3f9a6a');led=np.minimum(led,np.where(ring,np.minimum(np.abs(R-w*.30),np.minimum(np.abs(R-w*.22),np.abs(R-w*.13))),9.));led=np.minimum(led,np.where(ring&(R>w*.30),np.abs((th%(np.pi/8))-0.)*R,9.));led=np.minimum(led,np.abs(R-(w/2-9))+np.where(y>w/2+6,9,0))
    k=26.;yy=y-w/2;low=(y>w/2+4)&(np.abs(X)<w/2-10)&(y<h-9);a=np.floor((X+yy)/k),np.floor((X-yy)/k);idx=((a[0]*2+a[1]*3)%6).astype(int);q=np.array([C_(c) for c in P])[idx];C=np.where((low&(R>w/2-9))[...,None],q,C);f1,f2=((X+yy)%k),((X-yy)%k);e=np.minimum(np.minimum(f1,k-f1),np.minimum(f2,k-f2))/1.414;led=np.minimum(led,np.where(low&(R>w/2-9),e,9.));led=np.minimum(led,np.where(y>w/2+4,np.abs(np.abs(X)-(w/2-10)),9.));g=nz(s,3,40,1.2)[:h*2,:w*2];C=C*(1+.10*g)[...,None];C=mix(C_('4a4034')*np.ones(3),C,ss(.9,1.9,led));fr=(top>-8)|((y>h-9));C=np.where(fr[...,None],C_('e2d6b8')*(1+.03*g)[...,None],C)
    q=lambda a:a.reshape(h,2,w,2,-1).mean((1,3));return q(C[...,None].reshape(h*2,w*2,3)),q(A)[...,0]
def band(w=512,h=64,s=15):
    """painted ornament: running stem"""
    y,x=np.mgrid[0:h*2,0:w*2]/2.;p=64.;X=x/p*2*np.pi;yy=(y-h/2);c=np.ones((h*2,w*2,3))*C_('1f4f72');st=np.abs(yy-13*np.sin(X))/np.sqrt(1+(13*2*np.pi/p*np.cos(X))**2)-1.7;L=ss(.6,-.6,st)
    for k,(ox,oy) in enumerate(((p*.25,-4),(p*.75,4))):
        u=(x-ox+p/2)%p-p/2;v=yy-oy;R=np.hypot(u,v);t=np.arctan2(v,u);c=mix(c,C_('e6dcc0')*np.ones(3),ss(.6,-.6,R-(8.4+2.8*np.cos(t*6))));c=mix(c,C_('c8963c')*np.ones(3),ss(.6,-.6,R-3.6))
    c=mix(c,C_('5fb0a8')*np.ones(3),L);b=np.minimum(y,h-.5-y);c=mix(c,C_('e6dcc0')*np.ones(3),ss(5.5,5.,b));c=mix(c,C_('c8963c')*np.ones(3),ss(2.6,2.1,b));n=nz(s,3,60,1.1);n=np.tile(n,(1,2))[:h*2,:w*2] if w*2>N else n[:h*2,:w*2];c=c*(1+.05*n)[...,None];q=c[...,None].reshape(h*2,w*2,3).reshape(h,2,w,2,3).mean((1,3));return q,np.ones((h,w))
def lantern(w=128,h=128,s=17):
    y,x=np.mgrid[0:h*2,0:w*2]/2.;p=16.;u,v=(x+(np.floor(y/p)%2)*p/2)%p-p/2,(y%p)-p/2;t=np.arctan2(v,u);d=np.hypot(u,v)-(4.4+1.3*np.cos(t*6));m=ss(.5,-.5,d);C=mix(C_('8a6424')*(1+.08*nz(s,3,60,1.)[:h*2,:w*2])[...,None],C_('ffe2a0')*np.ones(3),m);q=C.reshape(h,2,w,2,3).mean((1,3));return q,np.ones((h,w))
def dates(w=128,h=160,s=19):
    sf,c=cv(w,h);r=rng(s)
    for i in range(16): x=w/2+r.normal()*20;p=skia.Path();p.moveTo(w/2,2);p.quadTo(float((w/2+x)/2+r.normal()*6),h*.3,float(x),h*.86);c.drawPath(p,pt(C_('b98a3a'),1,1.8))
    for i in range(150): t=r.random()**.6;x=w/2+r.normal()*(8+16*t);y=h*(.22+.72*t);cl=mix(C_('6a2f16'),C_('b8642a'),np.array(r.random()));c.save();c.translate(float(x),float(y));c.rotate(float(r.normal()*22));c.drawOval(skia.Rect.MakeLTRB(-3.6,-6.4,3.6,6.4),pt(cl*.8));c.drawOval(skia.Rect.MakeLTRB(-2.4,-5.2,1.2,2.5),pt(cl*1.25));c.restore()
    return done(sf,w,h)
def make():
    d=np.load('tex/atl.npz');A0=d['c']/255.;a0=d['h']/255.;import kit1;C0=json_.load(open('cell.json'));I={}
    for k in 'crown frond ivy grass carp1 carp2 A B arrow latt post2 stain'.split(): x,y,w,h=C0[k];I[k]=(A0[y:y+h,x:x+w],a0[y:y+h,x:x+w])
    for k in ('crown',): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((288,288),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    for k in ('carp1','carp2'): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((144,288),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    for k in ('ivy',): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((192,240),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    for k in ('A','B'): c,a=I[k];q=lambda z:np.asarray(Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).resize((128,128),Image.LANCZOS))/255.;I[k]=(q(c),q(a))
    I['banana']=banana(384,128);I['monst']=monst(160,160);I['reed']=reeds(192,224);I['lily']=lily(208,208);I['boug']=leaves(224,224,21,560,[(0,'2f5626'),(.6,'4f7a34'),(1,'7a9c4c')],fl=('c42a78','d8488e','b01e6a','e06aa4'),nf=330);I['citr']=leaves(224,224,23,900,[(0,'1f4420'),(.5,'35642a'),(1,'5c8a3c')],(11,20),.30,fr='e08a22',nf=26);I['cypr']=leaves(112,224,25,1500,[(0,'1c3420'),(.5,'2f5230'),(1,'4c7040')],(9,16),.16,'col');I['hedge']=leaves(160,160,27,2600,[(0,'24401e'),(.5,'3f6a2c'),(1,'6a9244')],(9,15),.42,'all')
    c,a=I['hedge'];I['hedge']=(c[14:142,14:142],np.ones((128,128)))
    I['mash']=screen();I['glassc']=glassc(128,208);I['band']=band();I['lant']=lantern(96,96);I['date']=dates(112,144)
    for k,t,bg,fg,s in (('s_pal','ПАЛАЦ','1f4f72','efe0b8',311),('s_laz','ЛАЗНЯ','1f5a56','efe0b8',312),('s_pry','ПРИСТАНЬ','2a3f6e','ecd9a8',313),('s_chai','ЧАЙНИЙ ДІМ','6a2a1e','f0e0b8',314),('s_spec','СПЕЦІЇ','a8642a','f2e3bd',315),('s_kar','КАРАВАН-САРАЙ','e6d8b6','7a2a20',316),('s_bib','БІБЛІОТЕКА','3a4a2a','efe0b8',317)): I[k]=(board(192,64,t,bg,fg,s),np.ones((64,192)))
    return I
import json as json_
if __name__=='__main__': pack(make(),'atlo','cello.json')
