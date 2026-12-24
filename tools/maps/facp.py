"""walls and things of the harbour, the base and the factory"""
from place import *
from kitr import *
import fac,place
def _base(s,p):
    st=p.s;gr,ov=ground(s,p)
    if not gr and not ov: return None
    yb=float(np.median([q[2] for q in gr])) if gr else p.vs[0];H=p.H
    if H-yb<1.3: return None
    return st,np.random.default_rng(H_(round(p.at,2),p.ax,p.sg,round(float(p.O[0]+p.O[2]),2),s.seed_)),H,gr,ov,yb,runs_top(s,p,H)
def _foot(s,p,gr,H,h,n,l,t):
    for u0,u1,a0,a1,_,tp in gr:
        if min(H,tp)-max(a0,a1)>h+.4: sloped(s,p,u0-(n if outer(s,p,u0,-1) and abs(u0-p.us[0])<1e-6 else 0),u1+(n if outer(s,p,u1,1) and abs(u1-p.us[-1])<1e-6 else 0),a0,a1,h,n,l,t)
def _flat(gr,u,w,yb):
    f=[g for g in gr if g[0]-1e-6<=u-w/2 and g[1]+1e-6>=u+w/2];return f[0][2] if f and abs(f[0][2]-f[0][3])<1e-4 else None
def _lampw(s,p,u,v,seed=0): wput(s,p,u,v,('lampw',seed),lambda:lampwall(seed),lm=0,li=1)
def _extra(s,p,u,yy,r,H,wide=1.4):
    """small things on an empty part of a wall"""
    q=r.random()
    if q<.22 and s.free(p,u-.3,u+.3,yy+1.,yy+3.4) and H-yy>3.6: wput(s,p,u,yy+1.1,('ebox',),ebox,lm=0,li=1);p.det.append((u-.35,u+.35,yy+1,yy+3.4))
    elif q<.42 and s.free(p,u-.5,u+.5,yy+.6,yy+1.6): wput(s,p,u,yy+.75,('hbox',),hbox,lm=0,li=1);p.det.append((u-.45,u+.45,yy+.6,yy+1.6))
    elif q<.62 and s.free(p,u-.6,u+.6,yy+2.2,yy+3.5) and H-yy>3.8: wput(s,p,u,yy+2.4,('vent',),vent,lm=0,li=1);p.det.append((u-.6,u+.6,yy+2.2,yy+3.5))
    elif q<.85 and s.free(p,u-.45,u+.45,yy+1.2,yy+2.4): s.decal(p,u,yy+1.25,.78,1.04,'post%d'%(1+int(r.integers(2))));p.det.append((u-.45,u+.45,yy+1.2,yy+2.4))
def _pipes(s,p,U,gr,H):
    for u in U:
        yy=_flat(gr,u,.2,0)
        D_=s.__dict__.setdefault('_dp',[]);P_=s.pt(p,u,0.)
        if any(abs(P_[0]-a)+abs(P_[2]-b)<1.2 for a,b in D_): continue
        if yy is not None and H-yy>2.8 and s.free(p,u-.14,u+.14,yy+.05,H-.5): D_.append((P_[0],P_[2]));h=float(round(H-.45-yy,1));wput(s,p,u,yy,('dpipe',h),lambda:downpipe(h),lm=0,li=1);p.det.append((u-.2,u+.2,yy,H-.3))
def rollC(w,h,d,c,wt,wl,seed,num):
    """the roller door with the floor of its hole: without it one looks under the wall"""
    g=rollB(w,h,d,c,wt,wl,seed,num);g.quad((-w/2,.006,.02),(w/2,.006,.02),(w/2,.006,-d-.02),(-w/2,.006,-d-.02),'conc',CON*.62,n=(0,1,0),uv=[(-w/2,0),(w/2,0),(w/2,d),(-w/2,d)]);return g
def fac_ind(s,p):
    """brick building with pillars and big steel windows"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=hx((st.acc or ['4c6a5c'])[H_(p.o,s.seed_)%len(st.acc or [1])]);fh=st.fh or 4.4;_foot(s,p,gr,H,.55,.07,'conc',CON*.92)
    for u0,u1 in top:
        e0,e1=(.1 if outer(s,p,u0,-1) else 0),(.1 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.05,H+.14,-.36,.12,'conc',CON*.95,skip='')
        if H-p.vs[0]>2.: strip(s,p,u0-e0*.5,u1+e1*.5,H-.30,H-.05,0,.09,l,t*.98);strip(s,p,u0,u1,H-.55,H-.30,0,.045,l,t*.94)
    if s.near(p)<=0: far_ind(s,p,yb,fh,r,H);return
    marks(s,p);n=max(1,round(w/(st.bay or 4.6)));bw=w/n;hp=[]
    for i in range(n+1):
        u=min(max(p.us[0]+bw*i,p.us[0]+.26),p.us[-1]-.26);yy=_flat(gr,u,.5,yb);v0=yb if yy is None else yy
        for dv in (0,3.6,4.6,5.4):
            if H-.55-(v0+dv)>.8 and s.free(p,u-.26,u+.26,v0+dv,H-.55): strip(s,p,u-.25,u+.25,v0+dv,H-.55,0,.12,l,t*1.02);p.det.append((u-.27,u+.27,v0+dv,H-.5));hp.append(u) if dv==0 else None;break
    nf=max(1,int((H-yb-.3)/fh))
    for k in range(1,nf):
        y=yb+k*fh-.16
        for i in range(n):
            a,b=p.us[0]+bw*i+.26,p.us[0]+bw*(i+1)-.26
            if b-a>.4 and s.free(p,a,b,y,y+.2) and H-y>1.4: strip(s,p,a,b,y,y+.2,0,.05,'conc',CON*.95)
    for k in range(nf):
        for i in range(n):
            u=round((p.us[0]+bw*(i+.5))*20)/20;q=r.random()
            if k==0:
                yy=_flat(gr,u,min(2.2,bw-.8),yb)
                if yy is None: continue
                pg,pd,pw=st.pgate if st.pgate is not None else .24,st.pdoor if st.pdoor is not None else .14,st.pwin0 if st.pwin0 is not None else .34;gw=round(min(3.4,bw-1.1),1)
                if q<pg and gw>=2.2 and H-yy>4.1 and s.free(p,u-gw/2-.3,u+gw/2+.3,yy,yy+3.9) and s.frontfree(p,u,yy,gw): c=int(r.integers(3));m=int(r.integers(1,10));wput(s,p,u,yy,('rollC',gw,m,c,l),lambda a,b:rollC(gw,3.3,.25,a,b,l,0,'d%d'%m),gw,3.3,.25,pt=((hx('6f7f86'),hx('7a6a58'),acc)[c],t));p.det.append((u-gw/2-.3,u+gw/2+.3,yy,yy+4.2));H-yy>4.9 and _lampw(s,p,u,yy+4.15);continue
                if q<pg+pd and s.free(p,u-.85,u+.85,yy,yy+2.7) and s.frontfree(p,u,yy,1.1):
                    two=int(r.random()<.3);dw=1.6 if two else 1.;wput(s,p,u,yy,('doorS',dw,two,l),lambda a,b:doorS(dw,2.15,a,b,l,0,.16,two),dw,2.15,.16,pt=(acc,t));p.det.append((u-.95,u+.95,yy,yy+2.6))
                    if r.random()<.5: wput(s,p,u,yy+2.55,('canopy',2.),lambda:canopy(2.,1.1),lm=0)
                    elif H-yy>3.6: _lampw(s,p,u,yy+2.75)
                    continue
                ww=round(bw-1.5,1)
                if q<pg+pd+pw and ww>=1.2 and H-yy>4. and s.free(p,u-ww/2-.25,u+ww/2+.25,yy+1.1,yy+3.7): e=int(r.integers(5));wput(s,p,u,yy+1.3,('winI',ww,2.2,e,l),lambda a,b:winI(ww,2.2,.22,a,b,l,e),ww,2.2,.22,pt=(acc,t));p.det.append((u-ww/2-.25,u+ww/2+.25,yy+1.1,yy+3.8));continue
                _extra(s,p,u+r.uniform(-.6,.6),yy,r,H)
            else:
                y=yb+k*fh+.75;h=round(min(2.4,H-.9-y,fh-1.5),1);ww=round(bw-1.5,1)
                if h<1. or ww<1.1 or q>(st.pwin if st.pwin is not None else .92): continue
                if s.free(p,u-ww/2-.22,u+ww/2+.22,y-.15,y+h+.26): e=int(r.integers(5));wput(s,p,u,y,('winI',ww,h,e,l),lambda a,b:winI(ww,h,.22,a,b,l,e),ww,h,.22,pt=(acc,t));p.det.append((u-ww/2-.2,u+ww/2+.2,y-.15,y+h+.3))
    if hp and w>7: _pipes(s,p,[x+.42 if x<(p.us[0]+p.us[-1])/2 else x-.42 for x in (hp[0],hp[-1])][:1+int(w>16)],gr,H)
def far_ind(s,p,yb,fh,r,H):
    if not s.faces_play(p): return
    n=max(1,round(p.w/4.6));bw=p.w/n
    for k in range(max(1,int((H-yb-.3)/fh))):
        for i in range(n):
            u=p.us[0]+bw*(i+.5);y=yb+k*fh+1.2;h=min(2.3,H-.8-y);ww=bw-1.5
            if h>1. and s.free(p,u-ww/2,u+ww/2,y,y+h): q=chat(p,u,y);uv=atl('glass');P=[(u-ww/2,y),(u+ww/2,y),(u+ww/2,y+h),(u-ww/2,y+h)];s.g.add([s.pt(p,a,b,.03) for a,b in P],np.tile(p.Nn,(4,1)),uv,[(0,1,2),(0,2,3)],'atl',W,c=q[4],q=[(a-q[0],b-q[2]) for a,b in P])
def fac_shed(s,p):
    """hall with metal cladding"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=hx((st.acc or ['2f5d86'])[H_(p.o,s.seed_)%len(st.acc or [1])]);_foot(s,p,gr,H,.9,.08,'conc',CON*.9);tr=t*.62
    for u0,u1 in top: e0,e1=(.12 if outer(s,p,u0,-1) else 0),(.12 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.10,H+.10,-.3,.18,'metal',GAL*.95,skip='',c=.03);strip(s,p,u0,u1,H-.42,H-.10,0,.05,'metal',acc)
    for u,sg in ((p.us[0],-1),(p.us[-1],1)):
        if outer(s,p,u,sg) and p.vs[-1]>=H-1e-3: a,b=(u-.05,u+.18) if sg<0 else (u-.18,u+.05);s.free(p,max(a,p.us[0]),min(b,p.us[-1]),max(yb,p.vs[0]),H-.5) and strip(s,p,a,b,max(yb,p.vs[0]),H-.42,0,.05,'metal',acc*.9)
    if s.near(p)<=0:
        if s.faces_play(p):
            for a,b in top:
                if b-a>3 and s.free(p,a+.4,b-.4,H-2.2,H-1.): strip(s,p,a+.4,b-.4,H-2.2,H-1.,0,.03,'plain',GLS*1.2,skip='ktblr',k=.6)
        return
    marks(s,p);n=max(1,round(w/(st.bay or 5.2)));bw=w/n
    for i in range(n):
        u=round((p.us[0]+bw*(i+.5))*20)/20;q=r.random();ww=round(bw-.9,1);y=H-2.05
        if ww>1.2 and H-yb>4.6 and s.free(p,u-ww/2-.1,u+ww/2+.1,y-.15,y+1.3): e=int(r.integers(5));wput(s,p,u,y,('winS',ww,e%5,l),lambda a,b:winI(ww,1.2,.12,a,b,l,e,0),ww,1.2,.12,pt=(acc*.9,t));p.det.append((u-ww/2-.1,u+ww/2+.1,y-.15,y+1.3))
        yy=_flat(gr,u,2.4,yb)
        if yy is None: continue
        pg,pd=st.pgate if st.pgate is not None else .34,st.pdoor if st.pdoor is not None else .16;gw=round(min(4.,bw-1.),1);gh=3.6 if H-yy>6.4 else 3.
        if q<pg and gw>=2.4 and H-yy>gh+1.6 and s.free(p,u-gw/2-.3,u+gw/2+.3,yy,yy+gh+.6) and s.frontfree(p,u,yy,gw):
            m=int(r.integers(1,10));c=int(r.integers(2));wput(s,p,u,yy,('rollC',gw,gh,m,l),lambda a,b:rollC(gw,gh,.25,a,b,l,0,'d%d'%m),gw,gh,.25,pt=((acc,hx('8a9296'))[c],t));p.det.append((u-gw/2-.3,u+gw/2+.3,yy,yy+gh+.7))
            if r.random()<.5: wput(s,p,u,yy+gh+.55,('canopy',gw+.6),lambda:canopy(gw+.6,1.6),lm=0)
            else: _lampw(s,p,u,yy+gh+.75,1)
        elif q<pg+pd and s.free(p,u-.8,u+.8,yy,yy+2.7) and s.frontfree(p,u,yy,1.1): wput(s,p,u,yy,('doorS',1.,0,l),lambda a,b:doorS(1.,2.15,a,b,l,0,.12),1.,2.15,.12,pt=(acc,t));p.det.append((u-.9,u+.9,yy,yy+2.6));_lampw(s,p,u,yy+2.7,1)
        else: _extra(s,p,u+r.uniform(-1.,1.),yy,r,H)
    _pipes(s,p,[p.us[0]+bw*i+(.2 if i==0 else -.2 if i==n else 0) for i in range(0,n+1,2)],gr,H)
def fac_off(s,p):
    """painted office house"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;acc=hx((st.acc or ['2f5d86'])[H_(p.o,s.seed_)%len(st.acc or [1])]);fh=st.fh or 4.4;_foot(s,p,gr,H,.6,.05,'conc',CON*.85)
    for u0,u1 in top: e0,e1=(.16 if outer(s,p,u0,-1) else 0),(.16 if outer(s,p,u1,1) else 0);strip(s,p,u0-e0,u1+e1,H-.12,H+.10,-.3,.18,'conc',CON*1.05,skip='');strip(s,p,u0,u1,H-.32,H-.12,0,.05,l,t*.9)
    if s.near(p)<=0: far_windows(s,p,yb,st.fh or 3.2,r,H);return
    marks(s,p);nf=max(1,int((H-yb+.3)/fh));n=max(1,round((w-.4)/(st.bay or 2.7)));bw=(w-.4)/n;wi=st.win or (1.7,1.6)
    for k in range(nf):
        y0=yb+k*fh
        if k:
            for i in range(len(p.us)-1):
                if s.free(p,p.us[i],p.us[i+1],y0-.14,y0+.04): strip(s,p,p.us[i],p.us[i+1],y0-.14,y0+.04,0,.045,'conc',CON)
        for i in range(n):
            u=round((p.us[0]+.2+bw*(i+.5))*20)/20;q=r.random()
            if k==0:
                yy=_flat(gr,u,1.6,yb)
                if yy is not None and q<(st.pdoor if st.pdoor is not None else .12) and s.free(p,u-.95,u+.95,yy,yy+2.8) and s.frontfree(p,u,yy,1.6): wput(s,p,u,yy,('doorS',1.6,1,l),lambda a,b:doorS(1.6,2.25,a,b,l,0,.16,1),1.6,2.25,.16,pt=(acc,t));wput(s,p,u,yy+2.6,('canopy',2.4),lambda:canopy(2.4,1.3),lm=0);p.det.append((u-1.1,u+1.1,yy,yy+3.));continue
            y=y0+1.05;h=round(min(wi[1],H-.5-y),2);ww=min(wi[0],bw-.5)
            if h>.8 and q<.92 and s.free(p,u-ww/2-.12,u+ww/2+.12,y-.1,y+h+.1):
                e=int(r.integers(4));wput(s,p,u,y,('winO',round(ww,2),h,e,l),lambda a,b:winO(round(ww,2),h,.16,a,b,l,e),ww,h,.16,pt=(WHT,t));p.det.append((u-ww/2-.12,u+ww/2+.12,y-.1,y+h+.1))
                if s.free(p,u-ww/2,u+ww/2,y-.62,y-.12) and st.pan: strip(s,p,u-ww/2,u+ww/2,y-.62,y-.12,0,.02,'plain',acc,dep=False)
                if r.random()<.16 and k and s.free(p,u+ww/2+.12,u+ww/2+.98,y-.3,y+.5): wput(s,p,u+ww/2+.55,y-.1,('ac',),lambda:old('ac'),n=.4,lm=0);p.det.append((u+ww/2+.1,u+ww/2+1.,y-.4,y+.5))
            elif k==0 and yy is not None: _extra(s,p,u,yy,r,H)
    w>8 and _pipes(s,p,[p.us[0]+.3],gr,H)
def fac_ship(s,p):
    """white deck houses of a ship"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;n=max(1,round((p.w-.6)/2.));bw=(p.w-.6)/n;fh=2.7;marks(s,p)
    for u0,u1 in top: strip(s,p,u0-.1,u1+.1,H-.06,H+.08,-.3,.12,'metal',WHT*.9,skip='')
    for k in range(max(1,int((H-yb+.2)/fh))):
        y0=yb+k*fh
        if k:
            for i in range(len(p.us)-1):
                if s.free(p,p.us[i],p.us[i+1],y0-.05,y0+.05): strip(s,p,p.us[i],p.us[i+1],y0-.05,y0+.05,0,.05,'metal',hx('2f5d86'))
        for i in range(n):
            u=p.us[0]+.3+bw*(i+.5);yy=_flat(gr,u,1.1,yb)
            if k==0 and yy is not None and r.random()<.22 and s.free(p,u-.7,u+.7,yy,yy+2.4) and s.frontfree(p,u,yy,1.): wput(s,p,u,yy+.12,('doorS',.85,0,l:='metal'),lambda a,b:doorS(.85,1.95,a,b,'metal',0,.10),.85,1.95,.10,pt=(WHT*.93,t));p.det.append((u-.7,u+.7,yy,yy+2.4));continue
            y=y0+1.2;big=H-y0<3.4 and H>12
            a,b=(bw*.46,1.05) if big else (.38,.68)
            if y+b+.2<H and s.free(p,u-a-.08,u+a+.08,y-.08,y+b+.08) and (big or r.random()<.85): strip(s,p,u-a-.07,u+a+.07,y-.07,y+b+.07,0,.03,'metal',WHT*.82,skip='k',dep=False);strip(s,p,u-a,u+a,y,y+b,0,.034,'plain',GLS*(.9+.8*r.random()),skip='ktblr',dep=False,k=.9);p.det.append((u-a-.1,u+a+.1,y-.1,y+b+.1))
fac.STY.update(ind=fac_ind,shed=fac_shed,off=fac_off,ship=fac_ship)
# ---------------------------------------------------------------- things with their bodies
def add(n,f,c='box',m=1): KIND[n]=(f,c,m)
_b=lambda *a:[a]
def _q(q,d): return d if q is None else q
add('cont6',lambda q,s:container(6.06,q or 'red',s,(None,'n_kyt','n_chai','n_atl','n_yak','n_mor','n_ves')[s%7]),_b(0,0,3.03,1.22,0,2.59),2)
add('contO',lambda q,s:container(6.06,q or 'red',s,None,open_=112),[(0,1.19,3.0,.05,0,2.59),(0,-1.19,3.0,.05,0,2.59),(-2.98,0,.05,1.2,0,2.59),(0,0,3.03,1.22,2.45,2.59),(0,0,3.03,1.22,0,.16)],2)
add('cblock',lambda q,s:conc_block(s%3),_b(0,0,.8,.4,0,.8),0);add('bollard',lambda q,s:bollard(s%2),_b(0,0,.3,.3,0,.7),2);add('post',lambda q,s:post(),_b(0,0,.09,.09,0,1.),2);add('cone',lambda q,s:cone(),[],3)
for i_ in range(4): add('pal%d'%i_,lambda q,s,i_=i_:pallet_wrap(i_+4*(s%2)),_b(0,0,.6,.5,0,(1.2,1.34,1.36,.98)[i_]),(1,3,1,2)[i_])
add('drum',lambda q,s:drum(s%3),_b(0,0,.39,.6,0,1.24));add('coil',lambda q,s:coil(s%3),[],3);add('pipes',lambda q,s:pipes(s%2),_b(0,0,1.85,.74,0,1.36),2);add('lmast',lambda q,s:lampmast(12.),[(0,0,.32,.32,0,.3),(0,0,.14,.14,0,11.)],2)
add('fence',lambda q,s:fence(3.,2.3,s),_b(0,0,1.5,.05,0,2.4),1);add('rail3',lambda q,s:railing(3.),[],2)
add('tractor',lambda q,s:tractor(q or 'b03a2a',s),[(0,-1.62,1.2,1.12,.3,2.98),(0,1.2,1.2,1.7,.3,1.1)],2);add('trailer',lambda q,s:trailer(12.4,s),[(0,0,1.22,6.2,.55,1.35),(0,3.8,1.22,2.,0,.6)],2);add('forklift',lambda q,s:forklift(q or 'd8961f'),[(0,.2,.55,1.02,.05,1.2),(0,-.92,.42,.12,0,2.35)],2)
add('boxcar',lambda q,s:boxcar(9.6,q or '7a3f2c',s%2),[(0,0,1.5,4.82,.95,4.05),(0,2.9,1.05,1.4,0,.98),(0,-2.9,1.05,1.4,0,.98)],1)
add('boxcarO',lambda q,s:boxcar(9.6,q or '5a5f44',s%2,1),[(0,0,1.44,4.82,.95,1.25)]+[(sx*1.42,sz*3.02,.08,1.78,1.2,3.8) for sx in (-1,1) for sz in (-1,1)]+[(0,sz*4.77,1.45,.06,1.2,4.) for sz in (-1,1)]+[(0,0,1.5,4.82,3.72,4.08)]+[(0,sz*2.9,1.05,1.4,0,.98) for sz in (-1,1)],1)
add('cistern',lambda q,s:cistern(10.,q or '4a5458'),[(0,0,1.32,4.95,1.2,3.95),(0,0,1.05,5.,.95,1.2),(0,2.9,1.05,1.4,0,.98),(0,-2.9,1.05,1.4,0,.98)],2);add('flatcar',lambda q,s:flatcar(12.6,s%2),[(0,0,1.44,6.3,.95,1.24),(0,4.4,1.05,1.4,0,.98),(0,-4.4,1.05,1.4,0,.98)],1);add('bstop',lambda q,s:bufferstop(),_b(0,0,1.25,.3,0,1.45),2);add('track',lambda q,s:track(12.,s%3),[],2)
add('dumpster',lambda q,s:dumpster(s%2),_b(0,0,.98,.76,0,1.25),2);add('booth',lambda q,s:booth(),_b(0,0,1.22,1.02,0,2.6),2);add('bargate',lambda q,s:bargate(5.),[(0,0,.2,.2,0,1.05),(2.6,.2,2.5,.05,.85,1.02)],2);add('bargateU',lambda q,s:bargate(5.,0,1.25),[(0,0,.2,.2,0,1.05)],2)
add('anchor',lambda q,s:anchor(),_b(0,0,.9,.16,0,1.7),2);add('buoy',lambda q,s:buoy(s%3),[(0,0,.72,.72,0,1.05),(0,0,.25,.25,1.,2.6)],2);add('propel',lambda q,s:prop4(),_b(0,0,.7,.7,0,.6),2);add('ibc',lambda q,s:ibc(s%2),_b(0,0,.6,.5,0,1.15),1);add('cyl',lambda q,s:cylrack(s%5),_b(0,0,.62,.33,0,1.6),2)
add('rack',lambda q,s:rack(s%4),_b(0,0,1.42,.56,0,4.6),1);add('rackS',lambda q,s:rack(s%4,2.7,2.6,1.05,2),_b(0,0,1.42,.56,0,3.2),1);add('locker',lambda q,s:locker(s%4),_b(0,0,.8,.26,0,1.85),2);add('desk',lambda q,s:desk(s%2),_b(0,0,.75,.38,0,.74),1);add('ochair',lambda q,s:ochair(s%2),_b(0,0,.24,.24,0,.5),3);add('cabinet',lambda q,s:cabinet(s%4),_b(0,0,.42,.24,0,1.9),2);add('bench2',lambda q,s:bench2(s%2),_b(0,-.02,1.1,.36,0,.92),1);add('cooler',lambda q,s:cooler(),_b(0,0,.17,.18,0,1.3),2)
def shelfm(seed=0,w=1.6,h=2.,d=.42):
    """steel shelves with cardboard boxes, folders and tins"""
    g=G();r=rnd(seed+40);c=hx(('7c8a90','8a8f80')[seed%2])
    for x in (-w/2+.02,w/2-.02): [g.box(x-.02,x+.02,0,h,z-.02,z+.02,'metal',c*.8,skip='b') for z in (-d/2+.02,d/2-.02)];bar(g,(x,.2,-d/2+.02),(x,h-.1,d/2-.02),.015,.015,'metal',c*.8,cap=False)
    Y=np.linspace(.12,h-.04,5)
    for i,y in enumerate(Y):
        g.box(-w/2+.02,w/2-.02,y-.03,y,-d/2,d/2,'metal',c,skip='lr')
        if i==4: continue
        x=-w/2+.07;top=Y[i+1]-y-.06
        while x<w/2-.16:
            q=r.random()
            if q<.42: a=min(float(r.uniform(.24,.42)),w/2-.06-x);b=float(r.uniform(.6,.98))*top;g.join(crb(a,b,.32,r),mv(x+a/2,y,float(r.uniform(-.02,.03)),ry=float(r.uniform(-.06,.06))));x+=a+.02
            elif q<.80:
                n=int(r.integers(4,9));cc=hx(('2f4f7a','7a2f2a','3a5a44','c8c2b0','2b2d30')[int(r.integers(5))])
                for j in range(n):
                    if x>w/2-.12: break
                    t=.045+.02*r.random();g.box(x,x+t-.004,y,y+.31*(.94+.08*r.random()),-.12,.16,'plain',cc*(.8+.4*r.random()),skip='bk');x+=t
            elif q<.92: R=.07;g.lathe([(R,0),(R,.17),(0,.17)],'metal',hx(('b8402a','c8c8c0','3a6a8a')[int(r.integers(3))]),8,c=(x+R,.04)) if 0 else g.join(_tin(r),mv(x+R,y,.05));x+=2*R+.03
            else: x+=.14
    return g
def _tin(r):
    L=G();L.lathe([(.07,0),(.07,.17),(0,.17)],'metal',hx(('b8402a','c8c8c0','3a6a8a')[int(r.integers(3))]),8);return L
add('shelfm',lambda q,s:shelfm(s%4),_b(0,0,.8,.21,0,2.),1)
add('boat',lambda q,s:boat(0,1,q or '2f6a8a'),[(0,-.1,.9,5.2,.9,3.9),(0,0,1.85,4.2,1.3,3.95),(0,5.2,1.3,.9,1.7,3.9),(0,-5.0,1.1,.9,2.2,4.2),(0,1.,1.15,1.6,3.5,5.8)]+[(0,z,1.9,.18,0,.36) for z in (-3.,.6,4.2)]+[(sx*1.72,z,.12,.2,.3,2.1) for sx in (-1,1) for z in (-3.,.6,4.2)],1)
add('ring',lambda q,s:ring(),[],3);add('hoist',lambda q,s:hoist(),[],2);add('tire1',lambda q,s:tire(0,.45,.26),[],3)
place.LK.update(tube=(tubelamp,0,-.16,(.86,.95,1.)),hall=(lamphall,0,-1.05,(1.,.92,.74)),wall=(lampwall,.65,-.1,(1.,.80,.55)))
def _g(f): return f
def _A(x,z,a): c,s=math.cos(R_(a)),math.sin(R_(a));return lambda dx,dz:(x+dx*c+dz*s,z-dx*s+dz*c)
place.GRP.update({
 'desk+':lambda M,x,z,a,y,r:(M.prop('desk',x,z,a+180,y=y,seed=int(r.integers(4))),M.prop('ochair',*_A(x,z,a)(float(r.uniform(-.2,.2)),-0.75),a+float(r.uniform(-40,40)),y=y,seed=int(r.integers(2)))) if 0 else (M.prop('desk',x,z,a,y=y,seed=int(r.integers(4))),M.prop('ochair',*_A(x,z,a)(float(r.uniform(-.2,.2)),.78),a+180+float(r.uniform(-40,40)),y=y,seed=int(r.integers(2)))),
 'drums2':lambda M,x,z,a,y,r:[M.prop('barrel',*_A(x,z,a)(d,float(r.uniform(-.03,.03))),float(r.uniform(0,180)),y=y,col=('3a6a8a','8a3a2a','c79a2c','4a5a4a')[int(r.integers(4))]) for d in (-.32,.32)],
 'crates2':lambda M,x,z,a,y,r:(M.prop('crate',x,z,a+float(r.uniform(-4,4)),y=y,seed=int(r.integers(3))),r.random()<.6 and M.prop('crateS',x,z,a+float(r.uniform(-25,25)),y=y+1.25,seed=int(r.integers(3)))),
 'pal':lambda M,x,z,a,y,r:M.prop('pal%d'%int(r.integers(4)),x,z,a+float(r.uniform(-4,4)),y=y,seed=int(r.integers(2))),
 'pal2':lambda M,x,z,a,y,r:[M.prop('pal%d'%int(r.integers(3)),*_A(x,z,a)(d,0),a+float(r.uniform(-3,3)),y=y,seed=int(r.integers(2))) for d in (-.66,.66)]})
HALL=[('rack',1.45,.58),('rack',1.45,.58),('pal2',1.3,.54),('pal',.64,.54),('drums2',.62,.34),('crates2',.66,.66),('drum',.42,.64),('ibc',.62,.52),('cyl',.64,.35),('bench2',1.12,.40),('planksW',1.3,.45),('dumpster',1.1,.8),('crateL',.78,.78)]
OFFI=[('desk+',.78,.42),('desk+',.78,.42),('cabinet',.44,.26),('locker',.82,.28),('cooler',.2,.2),('bench',.82,.22),('potL',.4,.4),('shelfm',.82,.24),('shelfm',.82,.24),('crateS',.46,.46)]
# ---------------------------------------------------------------- containers that belong to the walls: their light lies in the big picture
CSP={}
def cspec(col,k='w'):
    c=hx(CC.get(col,col));q=(col,k)
    if q not in CSP: CSP[q]=spec('cont',c) if k=='w' else spec('cont',c*.95) if k=='r' else spec('cont',c*.95,rot=1) if k=='rz' else spec('cont',c*.62) if k=='i' else spec('wood',WD*.62)
    return CSP[q]
def cbox(M,x,z,y,ax='x',col='red',L=6.06,brand=None,door=1,open_=0,ang=108,code=0):
    """container with its centre at x,z on the height y; ax: along x or z; door: +1/-1 which end; open_: 0 closed, 1 doors open, 2 open from both ends"""
    if not hasattr(M,'cons'): M.cons=[]
    l,h,H=L/2,1.20,2.57;w=cspec(col);rf=cspec(col,'r' if ax=='x' else 'rz');S=lambda a,b,c,d,y0,y1,*s:M.solid(*((x+a,z+b,x+c,z+d) if ax=='x' else (x+b,z+a,x+d,z+c)),y+y0,y+y1,*s)
    if not open_: S(-l+.01,-h,l-.03,h,0,H,w,rf)
    else:
        i=cspec(col,'i');fl=cspec(col,'f');S(-l+.01,-h,l-.03,-h+.07,0,H,w,rf);S(-l+.01,h-.07,l-.03,h,0,H,w,rf);S(-l+.01,-h+.07,l-.03,h-.07,2.45,H,w,rf,i);S(-l+.01,-h+.07,l-.03,h-.07,0,.15,w,fl)
        if open_==1: S(*((-l+.01,-h+.07,-l+.08,h-.07) if door>0 else (l-.10,-h+.07,l-.03,h-.07)),.15,2.45,w,rf)
    M.cons.append(dict(x=x,z=z,y=y,ax=ax,col=col,L=L,brand=brand,door=door,open=open_,ang=ang))
def cframes(M):
    for i,q in enumerate(getattr(M,'cons',[])):
        t=hx(CC.get(q['col'],q['col']));a=(0 if q['door']>0 else 180)+(0 if q['ax']=='x' else -90);o=q['open'];L=q['L'];M.put(('cframe',L,o,q['ang'] if o else 0),lambda:container(L,W,0,None,open_=q['ang'] if o else 0,shell=0),mv(q['x'],q['y'],q['z'],ry=R_(a)),t=t)
        if o==2: M.put(('cleaf',L,q['ang']),lambda:cleaves(L,q['ang']),mv(q['x'],q['y'],q['z'],ry=R_(a+180)),t=t)
        if o:
            for e in ((1,-1) if o==2 else (1,)):
                for s in (-1,1): an=R_(q['ang']);lx,lz=e*(L/2+.6*math.sin(an)),s*(1.12+(-.6*math.cos(an)));A=R_(a);X=q['x']+lx*math.cos(A)+lz*math.sin(A);Z=q['z']-lx*math.sin(A)+lz*math.cos(A);M.col.append(dict(x=X,z=Z,hx=.58,hz=.04,a=A+(-(an) if e*s<0 else an)+0,y0=q['y'],y1=q['y']+2.5,m=2,f=3)) if q['y']<.5 else None
        if q['brand']:
            s_=1 if q['col'] not in('white','yellow') else .22;w=L*.6;hh=min(.95,w/4)
            for s in (-1,1): M.put(('cname',q['brand'],round(w,2)),lambda:cname(q['brand'],w,hh),mv(q['x'],q['y'],q['z'],ry=R_((0 if q['ax']=='x' else -90)+(0 if s>0 else 180))),t=W*s_)
def cname(k,w,h):
    g=G();dec(g,k,0,.98,w,h,1.205,W);return g
def cleaves(L,ang):
    """only the leaves of the doors"""
    a=container(L,W,0,None,open_=ang,shell=0).fin();b=container(L,W,0,None,open_=ang,shell=0,back=None).fin();g=G();k=a.V[a.F].mean(1);l=L/2;m=(k[:,0]>l-.02)&((np.abs(k[:,2])>1.13)|(k[:,0]>l+.09));F=a.F[m];u,i=np.unique(F,return_inverse=True);g.add(a.V[u],a.N[u],a.U[u],i.reshape(-1,3),0,a.T[u]);g.L[-1]=a.L[u];g.K[-1]=a.K[u];return g
# ---------------------------------------------------------------- pictures on the ground
def fdec(M,x,z,w,h,k,rot=0.,y=0.,t=W):
    for p in M.panels:
        if p.kind=='f' and abs(p.at-y)<.02 and p.us[0]<=x<=p.us[-1] and p.vs[0]<=-z<=p.vs[-1]:
            i=int(np.clip(np.searchsorted(p.us,x)-1,0,p.m.shape[0]-1));j=int(np.clip(np.searchsorted(p.vs,-z)-1,0,p.m.shape[1]-1))
            if p.m[i,j]: M.decal(p,x,-z-h/2,w,h,k,None,t,.011,R_(rot));return
Map.fdec=fdec
def edge(M,x0,z0,x1,z1,y0,y1): M.col.append(dict(x=(x0+x1)/2,z=(z0+z1)/2,hx=(x1-x0)/2,hz=(z1-z0)/2,a=0.,y0=y0,y1=y1,m=0,f=1))
Map.edge=edge
