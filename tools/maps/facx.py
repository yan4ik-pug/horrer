"""facades of the steel works: halls of concrete panels with glass blocks, old brick hall with tall windows, tiled canteen; kinds of things"""
from facp import *
from facp import _base,_foot,_flat,_lampw,_extra,_pipes,_A
from kity import *
from kitz import *
import fac,place
def gbw(w=3.,h=1.6,d=.2,c=None,wt=W,wl='conc',seed=0,lit=0):
    """window of glass blocks in a steel frame"""
    g=G();r=rnd(seed);c=GRN if c is None else np.asarray(c);a=w/2;z=-d+.05;reveal(g,w,h,d,wt,wl,True,False);g.box(-a-.08,a+.08,-.12,0,-d,.07,'conc',CON,skip='k');n=max(1,round(w/1.4));X=[-a+w*i/n for i in range(n+1)];hol=int(r.integers(n)) if seed%3==1 else -1
    for i in range(n):
        x0,x1=X[i],X[i+1];y1=h*.5 if i==hol else 0
        g.quad((x0,y1,z),(x1,y1,z),(x1,h,z),(x0,h,z),'gblk',(hx('ffd8a4')*(.80+.25*r.random())) if lit else W*(.92+.14*r.random()),k=-1. if lit else .5)
        if i==hol:
            q=.5;dy=y1*(1-math.cos(q));dz=y1*math.sin(q);g.quad((x0,0,z),(x1,0,z),(x1,y1,z),(x0,y1,z),'plain',hx('ffe0b0') if lit else hx('14181a'),k=-1. if lit else 0);g.quad((x0+.04,dy,z+dz),(x1-.04,dy,z+dz),(x1-.04,y1-.03,z+.03),(x0+.04,y1-.03,z+.03),'atl',W,uv=atl('glass'),k=.5)
    for i,x in enumerate(X): x=min(max(x,-a+.03),a-.03);g.box(x-.03,x+.03,0,h,z,z+.06,'metal',c,skip='ktb')
    for y in (.03,h-.03)+((h*.5,) if h>1.3 else ()): g.box(-a,a,y-.025,y+.025,z,z+.05,'metal',c,skip='klr')
    return g
def vitr(w=2.8,h=2.7,d=.2,c=None,wt=W,wl='glz',seed=0,lit=0):
    """shop window with curtains"""
    g=G();r=rnd(seed);c=hx('c8ccc8') if c is None else np.asarray(c);a=w/2;z=-d+.04;reveal(g,w,h,d,wt,wl,True,False);g.box(-a-.05,a+.05,-.08,0,-d,.08,'conc',CON,skip='k');yt=h-.62
    for x0,x1 in ((-a,0),(0,a)):
        g.quad((x0,0,z),(x1,0,z),(x1,h,z),(x0,h,z),'plain',hx('ffd9a0')*.9 if lit else GLS*.95,k=-1. if lit else .95)
        if seed%3!=2:
            n=7;X=np.linspace(x0+.04,x0+(x1-x0)*(.52 if (seed+(x0<0))%2 else .96),n);P=np.array([[(x,y,z+.012+.012*(i%2)) for i,x in enumerate(X)] for y in (.05,yt)]);g.sheet(P,'plain',hx(('d8d2be','c8d4cc','d8c4a0')[seed%3])*.62)
    for x in (-a+.03,0,a-.03): g.box(x-.03,x+.03,0,h,z,z+.07,'metal',c,skip='ktb')
    for y in (.03,yt,h-.03): g.box(-a,a,y-.028,y+.028,z,z+.06,'metal',c,skip='klr')
    return g
def _seams(s,p,yb,H,bw,n,dy=1.8,t=None):
    t=hx('6e6b64') if t is None else t;rows=np.arange(yb+dy,H-.4,dy)
    for i in range(n):
        a,b=p.us[0]+bw*i,p.us[0]+bw*(i+1)
        for y in rows: s.free(p,a+.02,b-.02,y-.02,y+.02) and strip(s,p,a+.01,b-.01,y-.018,y+.018,0,.012,'plain',t,skip='ktblr',dep=False)
def fac_pan(s,p):
    """hall of concrete panels: seams, ribbons of glass blocks, gates"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=hx((st.acc or ['4c6a5c'])[H_(p.o,s.seed_)%len(st.acc or [1])]);_foot(s,p,gr,H,.5,.06,'conc',CON*.78);n=max(1,round(w/(st.bay or 5.)));bw=w/n;far=s.near(p)<=0
    for u0,u1 in top:
        e0,e1=(.08 if outer(s,p,u0,-1) else 0),(.08 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.04,H+.10,-.34,.10,'metal',acc*.9,skip='')
        if H-p.vs[0]>3. and not far: strip(s,p,u0,u1,H-.62,H-.04,0,.035,l,t*1.03)
    hr=[y for y in (yb+3.7,yb+8.9) if y+1.7<H-.7]
    if far:
        if s.faces_play(p) or s.near(p)>-6:
            for i in range(n):
                a,b=p.us[0]+bw*i+.3,p.us[0]+bw*(i+1)-.3
                for y in hr: s.free(p,a,b,y,y+1.6) and strip(s,p,a,b,y,y+1.6,0,.03,'gblk',W*.9,skip='ktblr',dep=False)
        return
    marks(s,p);[s.free(p,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)-.07,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)+.07,v0,v1) and strip(s,p,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)-.07,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)+.07,v0,v1,0,.030,'conc',CON*.93,skip='ktb',dep=False) for i in range(n+1) for v0,v1 in ((yb+.5,min(yb+3.6,H-.62)),(yb+3.6,min(yb+8.8,H-.62)),(yb+8.8,H-.62)) if v1-v0>.4]
    for i in range(n):
        u=round((p.us[0]+bw*(i+.5))*20)/20;q=r.random();yy=_flat(gr,u,min(2.2,bw-.8),yb);pg,pd=st.pgate if st.pgate is not None else .2,st.pdoor if st.pdoor is not None else .16;gw=round(min(3.6,bw-1.1),1);ww=round(bw-.7,1)
        for y in hr:
            if ww>1. and s.free(p,u-ww/2-.1,u+ww/2+.1,y-.15,y+1.7): e=int(r.integers(6));wput(s,p,u,y,('gbw',ww,1.6,e,l),lambda a,b:gbw(ww,1.6,.2,a,b,l,e),ww,1.6,.2,pt=(acc,t));p.det.append((u-ww/2-.1,u+ww/2+.1,y-.15,y+1.7))
        if yy is None: continue
        if q<pg and gw>=2.2 and H-yy>4.1 and s.free(p,u-gw/2-.2,u+gw/2+.2,yy,yy+3.45) and s.frontfree(p,u,yy,gw): c=int(r.integers(3));m=int(r.integers(1,10));wput(s,p,u,yy,('rollC',gw,m,c,l),lambda a,b:rollC(gw,3.3,.25,a,b,l,0,'d%d'%m),gw,3.3,.25,pt=((hx('6f7f86'),hx('8a5a3a'),acc)[c],t));p.det.append((u-gw/2-.2,u+gw/2+.2,yy,yy+3.6));continue
        if q<pg+pd and s.free(p,u-.85,u+.85,yy,yy+2.7) and s.frontfree(p,u,yy,1.1):
            two=int(r.random()<.3);dw=1.6 if two else 1.;wput(s,p,u,yy,('doorS',dw,two,l),lambda a,b:doorS(dw,2.15,a,b,l,0,.16,two),dw,2.15,.16,pt=(acc,t));p.det.append((u-.95,u+.95,yy,yy+2.6));H-yy>3.4 and _lampw(s,p,u,yy+2.7);continue
        _extra(s,p,u,yy,r,H)
    _seams(s,p,yb,H,bw,n)
    if w>7: _pipes(s,p,[p.us[0]+.35]+([p.us[-1]-.35] if w>16 else []),gr,H)
def fac_hal(s,p):
    """old brick hall with pillars and tall windows"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=hx((st.acc or ['4c6a5c'])[H_(p.o,s.seed_)%len(st.acc or [1])]);_foot(s,p,gr,H,.7,.08,'conc',CON*.9);n=max(1,round(w/(st.bay or 4.8)));bw=w/n
    for u0,u1 in top:
        e0,e1=(.16 if outer(s,p,u0,-1) else 0),(.16 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.05,H+.16,-.36,.20,'conc',CON*.95,skip='')
        if H-p.vs[0]>3.: strip(s,p,u0-e0*.6,u1+e1*.6,H-.26,H-.05,0,.13,l,t*1.02);strip(s,p,u0,u1,H-.46,H-.26,0,.07,l,t*.96)
    wh=min(6.,round((H-yb-4.2)*2)/2);yw=yb+2.7
    if s.near(p)<=0:
        if s.faces_play(p):
            for i in range(n):
                u=p.us[0]+bw*(i+.5);ww=bw-1.7
                if ww>.8 and wh>1.5 and s.free(p,u-ww/2,u+ww/2,yw,yw+wh): strip(s,p,u-ww/2,u+ww/2,yw,yw+wh,0,.03,'plain',GLS*1.1,skip='ktblr',dep=False)
        return
    marks(s,p)
    for i in range(n+1):
        u=min(max(p.us[0]+bw*i,p.us[0]+.3),p.us[-1]-.3);yy=_flat(gr,u,.6,yb);v0=yb if yy is None else yy
        for dv in (0,3.6,4.8,6.):
            if H-.5-(v0+dv)>.8 and s.free(p,u-.3,u+.3,v0+dv,H-.46): strip(s,p,u-.29,u+.29,v0+dv,H-.46,0,.14,l,t*1.02);strip(s,p,u-.34,u+.34,H-.78,H-.62,0,.18,'conc',CON*.95) if H-v0-dv>2. else None;p.det.append((u-.35,u+.35,v0+dv,H-.4));break
    for i in range(n):
        u=round((p.us[0]+bw*(i+.5))*20)/20;q=r.random();ww=round(bw-1.7,1);yy=_flat(gr,u,min(2.2,bw-1.),yb)
        if ww>=1.2 and wh>=2. and s.free(p,u-ww/2-.2,u+ww/2+.2,yw-.15,yw+wh+.3): e=int(r.integers(5));wput(s,p,u,yw,('winI',ww,wh,e,l),lambda a,b:winI(ww,wh,.24,a,b,l,e),ww,wh,.24,pt=(acc,t));p.det.append((u-ww/2-.2,u+ww/2+.2,yw-.15,yw+wh+.3))
        if yy is None: continue
        if q<(st.pdoor if st.pdoor is not None else .16) and s.free(p,u-.85,u+.85,yy,yy+2.5) and s.frontfree(p,u,yy,1.1): wput(s,p,u,yy,('doorS',1.,0,l),lambda a,b:doorS(1.,2.15,a,b,l,0,.16,0),1.,2.15,.16,pt=(acc,t));p.det.append((u-.95,u+.95,yy,yy+2.5));continue
        _extra(s,p,u,yy,r,yy+3.5)
    if w>7: _pipes(s,p,[p.us[0]+.75],gr,H)
def fac_til(s,p):
    """canteen: white tiles, coloured bands, big windows below, a ribbon of windows above"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=[hx(c) for c in (st.acc or ['2f7f86','d8962e','b8482c'])];_foot(s,p,gr,H,.42,.05,'conc',CON*.6);n=max(1,round(w/(st.bay or 3.4)));bw=w/n;fh=st.fh or 4.4;far=s.near(p)<=0
    for u0,u1 in top: e0,e1=(.34 if outer(s,p,u0,-1) else 0),(.34 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.16,H+.10,-.3,.38,'conc',CON*1.05,skip='')
    if far:
        for i in range(n):
            u=p.us[0]+bw*(i+.5);ww=bw-.8
            for y in (yb+.7,yb+5.5): ww>.6 and y+1.8<H-.4 and s.free(p,u-ww/2,u+ww/2,y,y+1.8) and strip(s,p,u-ww/2,u+ww/2,y,y+1.8,0,.03,'plain',GLS*1.2,skip='ktblr',dep=False)
        return
    marks(s,p);nf=max(1,int((H-yb+.2)/fh))
    for k in range(nf):
        y0=yb+k*fh
        for i in range(n):
            u=round((p.us[0]+bw*(i+.5))*20)/20;q=r.random();yy=_flat(gr,u,1.7,yb) if k==0 else None;ww=round(bw-.8,1)
            if k==0 and yy is not None and q<(st.pdoor if st.pdoor is not None else .12) and s.free(p,u-.95,u+.95,yy,yy+2.9) and s.frontfree(p,u,yy,1.6): wput(s,p,u,yy,('doorS',1.6,1,l),lambda a,b:doorS(1.6,2.25,a,b,l,0,.16,1),1.6,2.25,.16,pt=(acc[0],t));wput(s,p,u,yy+2.6,('canopy',2.4),lambda:canopy(2.4,1.3),lm=0);p.det.append((u-1.1,u+1.1,yy,yy+3.));continue
            y,h=(y0+.62,min(2.5,H-y0-1.4)) if k==0 else (y0+.95,min(1.9,H-.45-y0-.95));h=round(h,2)
            if ww>.9 and h>.9 and s.free(p,u-ww/2-.08,u+ww/2+.08,y-.1,y+h+.06): e=int(r.integers(6));wput(s,p,u,y,('vitr',ww,h,e,l),lambda a,b:vitr(ww,h,.2,a,b,l,e),ww,h,.2,pt=(hx('b8c0bc'),t));p.det.append((u-ww/2-.08,u+ww/2+.08,y-.1,y+h+.06))
            elif k==0 and yy is not None: _extra(s,p,u,yy,r,yy+3.4)
            if k and s.free(p,p.us[0]+bw*i+.04,p.us[0]+bw*(i+1)-.04,y0-.72,y0+.72): c=acc[(i*2+H_(p.o,3)%3)%3 if i%2 else 0];strip(s,p,p.us[0]+bw*i+.05,p.us[0]+bw*(i+1)-.05,y0-.70,y0+.70,0,.03,'glz',c*1.15,skip='ktblr',dep=False)
fac.STY.update(pan=fac_pan,hal=fac_hal,til=fac_til)
