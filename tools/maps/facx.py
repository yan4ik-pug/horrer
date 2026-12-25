"""facades of the steel works: halls of concrete panels with glass blocks, old brick hall with tall windows, tiled canteen; kinds of things"""
from facp import *
from facp import _base,_foot,_flat,_lampw,_extra,_pipes,_A
from kity import *
from kitz import *
import fac,place
LIT_={1:hx("ffcb8c"),2:hx("9fb2c4")*.62}
def gbw(w=3.,h=1.6,d=.2,c=None,wt=W,wl='conc',seed=0,lit=0):
    """window of glass blocks in a steel frame"""
    g=G();r=rnd(seed);c=GRN if c is None else np.asarray(c);a=w/2;z=-d+.05;reveal(g,w,h,d,wt,wl,True,False);g.box(-a-.08,a+.08,-.12,0,-d,.07,'conc',CON,skip='k');n=max(1,round(w/1.4));X=[-a+w*i/n for i in range(n+1)];hol=int(r.integers(n)) if seed%3==1 else -1
    for i in range(n):
        x0,x1=X[i],X[i+1];y1=h*.5 if i==hol else 0
        g.quad((x0,y1,z),(x1,y1,z),(x1,h,z),(x0,h,z),'gblk',(LIT_[lit]*(.82+.28*r.random())) if lit else W*(.92+.14*r.random()),k=-1. if lit else .5)
        if i==hol:
            q=.5;dy=y1*(1-math.cos(q));dz=y1*math.sin(q);g.quad((x0,0,z),(x1,0,z),(x1,y1,z),(x0,y1,z),'plain',LIT_[lit]*1.1 if lit else hx('14181a'),k=-1. if lit else 0);g.quad((x0+.04,dy,z+dz),(x1-.04,dy,z+dz),(x1-.04,y1-.03,z+.03),(x0+.04,y1-.03,z+.03),'atl',W,uv=atl('glass'),k=.5)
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
HR=(5.7,10.1)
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
    hr=[y for y in (yb+HR[0],yb+HR[1]) if y+1.7<H-.7]
    if far:
        if s.faces_play(p) or s.near(p)>-6:
            for i in range(n):
                a,b=p.us[0]+bw*i+.3,p.us[0]+bw*(i+1)-.3
                for y in hr: s.free(p,a,b,y,y+1.6) and strip(s,p,a,b,y,y+1.6,0,.03,'gblk',W*.9,skip='ktblr',dep=False)
        return
    marks(s,p);[s.free(p,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)-.07,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)+.07,v0,v1) and strip(s,p,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)-.07,min(max(p.us[0]+bw*i,p.us[0]+.08),p.us[-1]-.08)+.07,v0,v1,0,.030,'conc',CON*.93,skip='ktb',dep=False) for i in range(n+1) for v0,v1 in ((yb+.5,min(yb+3.6,H-.62)),(yb+3.6,min(yb+9.9,H-.62)),(yb+9.9,H-.62)) if v1-v0>.4]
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
def winL(w=3.,h=5.,d=.14,c=None,wt=W,wl='glz',seed=0,lit=1):
    """tall steel window seen from inside: light panes"""
    g=G();r=rnd(seed);c=GRN if c is None else np.asarray(c);a=w/2;z=-d+.03;reveal(g,w,h,d,wt,wl,True,False);nx,ny=max(2,round(w/.85)),max(2,round(h/.95));g.box(-a-.08,a+.08,-.1,0,-d,.10,'conc',CON,skip='k')
    for i in range(nx):
        for j in range(ny): x0,x1,y0,y1=-a+w*i/nx,-a+w*(i+1)/nx,h*j/ny,h*(j+1)/ny;q=r.random();g.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),'plain',LIT_[lit]*(.80+.30*q)*(1. if q>.06 else .3),k=-1.)
    for i in range(nx+1): x=min(max(-a+w*i/nx,-a+.03),a-.03);q=.045 if i%2==0 else .022;g.box(x-q,x+q,0,h,z,z+.06,'metal',c,skip='ktb')
    for j in range(ny+1): y=min(max(h*j/ny,.03),h-.03);g.box(-a,a,y-.022,y+.022,z,z+.045,'metal',c,skip='klr')
    return g
def fac_inn(s,p):
    """inner wall of a hall: posts, windows with the light of the evening"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;w=p.w;l=st.l;acc=hx((st.acc or ['4c6a5c'])[0]);yb=0.;H=float(p.vs[-1])
    if H<7. or w<2.5: return
    n=max(1,round(w/(st.bay or 5.2)));bw=w/n;lit=1 if p.Nn[0]>.5 or p.Nn[2]<-.5 else 2;ww=round(min(3.8,bw-1.2),1)
    for i in range(n+1):
        u=min(max(p.us[0]+bw*i,p.us[0]+.16),p.us[-1]-.16)
        for v0,v1 in ((yb+.02,yb+4.1),(yb+4.45,yb+9.),(yb+9.,H-.25)):
            if v1-v0>.6 and s.free(p,u-.15,u+.15,v0,v1): strip(s,p,u-.13,u+.13,v0,v1,0,.10,'metal',hx('7c8884'),skip='ktb')
    Y=[(yb+HR[0],1.6),(yb+HR[1],1.6)] if not st.tall else [(yb+4.9 if H-yb>10 else yb+3.2,min(5.2,H-yb-6.))]
    for i in range(n):
        u=round((p.us[0]+bw*(i+.5))*20)/20
        for y,h in Y:
            y=round(y,2);h=round(h,1)
            if ww<1.2 or y+h>H-.5 or not s.free(p,u-ww/2-.1,u+ww/2+.1,y-.15,y+h+.1): continue
            e=int(r.integers(5));p.det.append((u-ww/2-.1,u+ww/2+.1,y-.15,y+h+.1));P=s.pt(p,u,y+h*.45,.55)
            if st.tall: wput(s,p,u,y,('winL',ww,h,e,l,lit),lambda a,b:winL(ww,h,.14,a,b,l,e,lit),ww,h,.14,pt=(acc,st.t))
            else: wput(s,p,u,y,('gbL',ww,h,e,l,lit),lambda a,b:gbw(ww,h,.14,a,b,l,e,lit),ww,h,.14,pt=(acc,st.t))
            if lit==1: s.lamps.append(((float(P[0]),float(P[1]),float(P[2])),(1.,.74,.44),2.7 if st.tall else 2.1))
        yy=_flat(gr,u,1.6,yb)
        if yy is not None and yy<2.: _extra(s,p,u,yy,r,yy+3.6)
def winT(w=1.8,h=1.5,c='4c6a5c',seed=0):
    """steel frame of an open window, bits of glass in the corners"""
    g=G();c=hx(c);a=w/2;r=rnd(seed);X=[-a+.03,a-.03]+([0.] if w>1.5 else [])
    for x in X: g.box(x-.03,x+.03,0,h,-.035,.035,'metal',c,skip='tb')
    for y in (.03,h-.03): g.box(-a,a,y-.03,y+.03,-.035,.035,'metal',c,skip='lr')
    g.box(-a,a,h*.70-.02,h*.70+.02,-.028,.028,'metal',c,skip='lr')
    for i in range(4):
        x=(-a+.06,a-.06)[i%2];s_=1 if i%2==0 else -1;y=(.06,h-.06)[i//2];t=1 if i<2 else -1;q=.10+.16*r.random();m=.10+.2*r.random();P=[(x,y,0),(x+s_*q,y,0),(x,y+t*m,0)]
        for n in (1,-1): F=(0,1,2) if s_*t*n>0 else (0,2,1);g.add([(b[0],b[1],n*.004) for b in P],np.tile((0,0,float(n)),(3,1)),[(b[0],b[1]) for b in P],[F],'plain',hx('8fa6a8'),k=.9)
    return g
fac.STY.update(pan=fac_pan,hal=fac_hal,til=fac_til,inn=fac_inn)
# ---------------------------------------------------------------- kinds of things of the works
def mir(g):
    """the same model, left and right changed over"""
    o=G();A=mv();A[0,0]=-1.;o.join(g.fin(),A);return o
B_=lambda *a:[a]
add('arcf6',lambda q,s:mir(arcf(s)),[(0,0,2.75,1.5,0,7.),(0,0,1.5,2.75,0,7.),(0,0,2.2,2.2,0,7.),(0,-4.4,1.9,1.7,0,7.)],2)
add('ladle6',lambda q,s:ladle(s,1),[(0,0,1.45,1.0,0,2.6),(0,0,1.0,1.42,0,2.6)],2);add('ladleE',lambda q,s:ladle(s,0),[(0,0,1.45,1.0,0,2.6),(0,0,1.0,1.42,0,2.6)],2)
add('slagp',lambda q,s:slagpot(s,1),[(0,0,1.25,1.05,0,1.72)],2);add('slagpC',lambda q,s:slagpot(s,0),[(0,0,1.25,1.05,0,1.72)],2)
add('mould6',lambda q,s:mould(s,1),B_(0,0,.6,.5,0,1.9),2);add('castcar',lambda q,s:castcar(4,s,1,7.),[(0,0,3.8,1.1,0,2.8)],2);add('ingots',lambda q,s:ingotst(s,1,5),B_(0,0,2.05,.95,0,1.25),2);add('ingotsC',lambda q,s:ingotst(s,0,5),B_(0,0,2.05,.95,0,1.25),2)
add('flasks',lambda q,s:flaskst(s%3,3),B_(0,0,.9,.62,0,1.46),2);add('flask2',lambda q,s:flaskst(s%3,2),B_(0,0,.9,.62,0,1.0),2);add('sandh',lambda q,s:sandh(1.8,1.05,s%2),[(0,0,1.1,1.1,0,.6),(0,0,.6,.6,.6,.95)],3);add('coalh',lambda q,s:sandh(1.9,1.1,s%2,'gravel','3a3634'),[(0,0,1.1,1.1,0,.6),(0,0,.6,.6,.6,1.)],3)
add('rolltb',lambda q,s:rolltab(4.6,s,1),[(0,0,2.3,.72,0,.95)],2);add('rolltbC',lambda q,s:rolltab(4.6,s,0),[(0,0,2.3,.72,0,.95)],2);add('rstand',lambda q,s:rstand(s,1),[(0,0,1.,1.3,0,4.2),(0,-3.4,.55,2.1,0,1.5),(0,-5.8,.75,.6,0,1.6)],2);add('shear6',lambda q,s:shearm(s),B_(.1,0,.66,1.35,0,3.6),2)
add('motorb',lambda q,s:motorb(),B_(.1,0,.85,.44,0,1.1),2);add('coilS',lambda q,s:coilb(s%2,0),B_(0,0,.88,.64,0,1.86),2);add('coilH',lambda q,s:coilb(s%2,1),B_(0,0,.88,.64,0,1.86),2);add('coil3',lambda q,s:coil3(s%2),[(0,0,1.8,.64,0,1.86),(0,0,.9,.64,1.86,3.4)],2)
add('slabs',lambda q,s:slabst(4,0,s%2),B_(0,0,1.7,.63,0,1.1),2);add('slabsH',lambda q,s:slabst(4,1,s%2),B_(0,0,1.7,.63,0,1.1),2);add('billets',lambda q,s:billst(s%2),B_(0,0,2.72,.68,0,.95),2);add('beams',lambda q,s:beamst(s%2),B_(0,0,2.8,.42,0,1.1),2);add('rebar',lambda q,s:rebar(s%2),B_(0,0,2.6,.85,0,1.),2)
add('loco6',lambda q,s:loco(s,q),[(0,0,1.5,5.,.35,1.6),(0,0,1.45,4.8,1.6,4.0),(0,3.,1.,1.4,0,.5),(0,-3.,1.,1.4,0,.5)],2) if 0 else add('loco6',lambda q,s:loco(s) if q is None else loco(s,q),[(0,0,1.5,5.,.35,4.0),(0,3.,1.,1.4,0,.5),(0,-3.,1.,1.4,0,.5)],2)
add('torp6',lambda q,s:torp(s),[(0,0,1.45,5.4,.9,3.9),(0,3.6,1.,1.6,0,.95),(0,-3.6,1.,1.6,0,.95)],2);add('hopw6',lambda q,s:hopw(s) if q is None else hopw(s,q),[(0,0,1.5,4.8,1.0,3.5),(0,2.9,1.,1.4,0,1.05),(0,-2.9,1.,1.4,0,1.05)],2);add('ingw6',lambda q,s:ingw(s,1),[(0,0,1.33,4.6,.9,3.1),(0,2.6,1.,1.4,0,.95),(0,-2.6,1.,1.4,0,.95)],2)
add('turb6',lambda q,s:turb(s),[(0,0,4.7,1.6,0,2.9),(0,0,1.6,1.9,0,3.9)],2);add('turbp',lambda q,s:turbp(),B_(0,0,.5,.17,0,1.6),2);add('pump6',lambda q,s:pumpm(s),B_(0,0,1.12,.42,0,1.3),2);add('pval4',lambda q,s:pvalve(4.,s),[(0,0,2.,.26,.7,1.3),(0,0,.3,.28,0,1.7)],2);add('pvalL',lambda q,s:pvalve(4.,s,.2,.45,None or '7d8f94',2,1),[(0,0,2.,.26,0,.75)],2)
add('swcab4',lambda q,s:swcab(4,s),B_(0,.03,1.6,.33,0,2.18),2);add('swcab6',lambda q,s:swcab(6,s),B_(0,.03,2.4,.33,0,2.18),2);add('pultl',lambda q,s:pultl(s),B_(0,0,1.6,.4,0,1.05),2);add('trafo6',lambda q,s:trafo(),B_(0,0,1.65,1.15,0,3.),2)
add('lathe6',lambda q,s:lathem(),B_(0,.06,1.48,.42,0,1.5),2);add('drill6',lambda q,s:drillm(),B_(0,0,.42,.5,0,2.7),2);add('press6',lambda q,s:pressm(),B_(0,0,1.15,.6,0,3.7),2);add('weld6',lambda q,s:weldset(),B_(0,-.1,.5,.48,0,1.4),2)
add('shower4',lambda q,s:showw(4,s),[(0,.5,1.94,.56,0,2.1)] if 0 else [(x,.52,.05,.54,0,1.95) for x in (-1.92,-.96,0,.96,1.92)],0);add('sinks4',lambda q,s:sinkr(4,s),B_(0,.24,1.34,.24,.3,1.0),0);add('ctable',lambda q,s:ctable(s),B_(0,0,.85,.42,0,.80),1);add('serv5',lambda q,s:serv(5.,s),B_(0,0,2.5,.42,0,1.35),2);add('krange',lambda q,s:krange(),B_(0,0,.97,.44,0,.95),2)
add('turnst',lambda q,s:turnst(),[(0,0,.18,.46,0,1.02)],2);add('scrapb',lambda q,s:scrapb(s),B_(0,0,1.95,1.18,0,1.5),2);add('scrapH',lambda q,s:scraph(2.8,1.9,s%2),[(0,0,1.7,1.7,0,.85),(0,0,1.,1.,.85,1.5)],2);add('scraph',lambda q,s:scraph(1.9,1.2,s%2,26),[(0,0,1.1,1.1,0,.75)],2);add('bale6',lambda q,s:balew(s%2),B_(0,0,.58,.48,0,.82),2)
add('bus6',lambda q,s:busm(s) if q is None else busm(s,q),[(0,0,1.25,4.25,.3,2.95)],2);add('cyclon',lambda q,s:cyclon(),[(0,0,2.35,1.2,0,.1),(-2.2,-1.1,.14,.14,0,4.6),(2.2,-1.1,.14,.14,0,4.6),(-2.2,1.1,.14,.14,0,4.6),(2.2,1.1,.14,.14,0,4.6),(3.5,0,.65,.62,0,1.75),(0,0,2.,.95,1.6,8.)],2)
add('gear6',lambda q,s:gearw(.85,.24,22,s%2),B_(0,0,.6,.6,0,.24),2);add('crab6',lambda q,s:ladhook(3.7,.6),[],2);add('hook6',lambda q,s:ladhook(3.7,6.,s),[],2);add('magn6',lambda q,s:magn(s,q or 5.,1),[],2)

