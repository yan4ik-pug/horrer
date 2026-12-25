"""walls of the castle and of the houses at its foot; kinds of props with their bodies"""
from place import *
from facp import add,_base,_foot,_flat,edge
from kitf import *
import kitg as KG
from kitg import *
import place,fac
from facj import _pieces,_sol,_cutp,_walk,_thin
def tk(t): return tuple(np.round(np.asarray(t,float),2))
LAYW={}
def band_(s,p,L,y0,y1,n,l,t,r,o=(0,0),u=(-1e9,1e9),j=.06):
    for a,b in L: _sol(s,p,max(a,u[0]),min(b,u[1]),(y0+y1)/2) and strip(s,p,a,b,y0,y1,0,n,l,np.asarray(t)*(1-j/2+j*r.random()),skip='k' if a>=u[0]-.01 and b<=u[1]+.01 else '')
def _inT(s,p,u,L):
    """does a round tower swallow this piece of the wall's top"""
    return any(all(math.hypot(p.O[0]+p.R[0]*q-x,p.O[2]+p.R[2]*q-z)<R+.35 for q in (u-L*.4,u+L*.4)) for x,z,R in getattr(s,'towers',()))
def _hall(s,p):
    """inner wall of a hall that has a roof but is open for the builder"""
    q=p.O+p.R*(p.us[0]+p.us[-1])/2+p.Nn*.3;return any(o['a'] and o['tag']=='hall' and o['b'][0]<=q[0]<=o['b'][2] and o['b'][1]<=q[2]<=o['b'][3] for o in s.ops)
def fac_cast(s,p):
    """castle wall: sloping foot, bands, corbels and battlements, loops, windows, red vine, banners"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;l=st.l;w=p.w;near=s.near(p);hi=H-yb;cr=st.cr if st.cr is not None else 1
    for u0,u1 in top:
        if u1-u0<.5: continue
        o0,o1=outer(s,p,u0,-1),outer(s,p,u1,1);e0,e1=(.10 if o0 else 0),(.10 if o1 else 0)
        if hi<2.: strip(s,p,u0-e0*.6,u1+e1*.6,H-.14,H+.01,0,.06,'ashlar',CST,skip='k');continue
        if cr and not any(_walk(s,p,u0+(u1-u0)*k,H) for k in (.1,.5,.9)): # battlements nobody can reach
            if near>-1.6:
                n=max(1,round((u1-u0)/3.4));L=round((u1-u0)/n,2)
                for i in range(n): e=int(r.integers(3));_inT(s,p,u0+(u1-u0)*(i+.5)/n,L) or wput(s,p,u0+(u1-u0)*(i+.5)/n,H,('cren',L,e),lambda:cren(L,e,band=2,lp=0),lm=0)
                if hi>5. and st.corb is not None and near>-.9:
                    for i in range(n): u=u0+(u1-u0)*(i+.5)/n;_sol(s,p,u-L/2,u+L/2,H-.55) and wput(s,p,u,H-.24,('corbt',L),lambda:corbt(L,0,.5,.20),lm=0)
            else:
                n=max(1,round((u1-u0)/1.9));b=(u1-u0)/n
                for i in range(n): u=u0+b*(i+.5);strip(s,p,u-b*.29,u+b*.29,H-.02,H+.95,-.46,.02,'castle',t*(.92+.12*r.random()),skip='b',dep=False)
                strip(s,p,u0,u1,H-.02,H+.30,-.46,.0,'castle',t,skip='b',dep=False)
        else:
            for a,b in _pieces(r,u0-e0,u1+e1,2.6,0): band_(s,p,[(a,b)],H-.30,H-.06,.10,'ashlar',CST,r,u=(u0,u1))
        if hi>6. and near>-1.:
            for a,b in _cutp(s,p,_pieces(r,u0-e0*.7,u1+e1*.7,3.1,0),yb+3.72,u0,u1): band_(s,p,[(a,b)],yb+3.64,yb+3.80,.08,'ashlar',CST,r,u=(u0,u1))
    if hi>2.4:
        for u0,u1,a0,a1,_,tp in gr:
            if min(H,tp)-max(a0,a1)>1.6: sloped(s,p,u0-(.13 if outer(s,p,u0,-1) and abs(u0-p.us[0])<1e-6 else 0),u1+(.13 if outer(s,p,u1,1) and abs(u1-p.us[-1])<1e-6 else 0),a0,a1,.75 if hi>4 else .5,.13,l,t*.93)
    if near<=0: far_cast(s,p,yb,r,H);return
    marks(s,p)
    if w<1.6 or hi<2.6: return
    inh=_hall(s,p);bw=st.bay or 3.3;n=max(1,round((w-.4)/bw));bw=(w-.4)/n;pd=st.pdoor if st.pdoor is not None else .06;pw=st.pwin if st.pwin is not None else .16;pl=st.ploop if st.ploop is not None else .24;pb=st.pban if st.pban is not None else .08;pg=st.pg if st.pg is not None else .30
    if inh: pd=pw=pl=pg=0;pb=.30
    for i in range(n):
        u=round((p.us[0]+.2+bw*(i+.5))*20)/20;q=r.random();yy=_flat(gr,u,1.9,yb);green=r.random()<pg
        if yy is not None:
            if q<pd and s.free(p,u-1.05,u+1.05,yy,yy+2.8) and s.frontfree(p,u,yy,1.5) and yy+2.9<H: se=int(r.integers(3));dw,dh=1.3,2.35;wput(s,p,u,yy,('door',dw,dh,.55,se,1,l),lambda a,b_:door(dw,dh,.24,a,1,.55,1,0,1,se,.12,'pwood',b_,l),dw,dh,.24,pt=(hx(('7a5634','6a4a30','5a4a3c')[se]),tuple(np.round(t,3))));p.det.append((u-dw/2-.4,u+dw/2+.4,yy,yy+dh+.4));green=0
            elif q<pd+pw and yy+3.<H and s.free(p,u-.9,u+.9,yy+.9,yy+2.9): e=int(r.integers(4));ww,wh=.86,1.45;wput(s,p,u,yy+1.15,('winS',e%2,tk(t),l),lambda:winS(ww,wh,.34,e%2,t,l),ww,wh,.34);p.det.append((u-.8,u+.8,yy+.9,yy+2.9));green=0
            elif q<pd+pw+pl and yy+3.<H and s.free(p,u-.35,u+.35,yy+1.,yy+2.8): wput(s,p,u,yy+1.35,('loopw',),lambda:loop_(1.2),n=0,lm=0);p.det.append((u-.36,u+.36,yy+1.1,yy+2.8))
            elif q<pd+pw+pl+pb and yy+4.5<H and s.free(p,u-.7,u+.7,yy+1.5,yy+4.3): e=int(r.integers(3));wput(s,p,u,yy+4.2,('banw',e),lambda:banw(1.05,2.5,'ban%d'%e,e),n=.12,lm=0);p.det.append((u-.75,u+.75,yy+1.5,yy+4.35));green=0
            if green and s.free(p,u-.9,u+.9,yy,yy+1.8): h_=min((2.3,3.2,4.1)[int(r.integers(3))],round(hi*.8,1));e=int(r.integers(4));_sol(s,p,u-1.05,u+1.05,yy+h_*.7) and wput(s,p,u,yy+h_,('creepu',h_,e),lambda:creepw(2.3,h_,e,'creep',1),n=.02,lm=0)
        for y in ([yb+4.9] if hi>7.2 else [])+([yb+8.4] if hi>11. else []): # upper floors
            if not inh and r.random()<.62 and s.free(p,u-.8,u+.8,y-.2,y+2.4) and y+2.6<H: e=int(r.integers(2));wput(s,p,u,y,('winL',e,tk(t),l),lambda:winL(.95,2.05,.36,e,'lead',0,t,l),.95,2.05,.36);p.det.append((u-.85,u+.85,y-.3,y+2.5))
def winS(w=.86,h=1.45,d=.34,seed=0,wt=CST,wl='castle'):
    """small stone window with an iron grille"""
    g=G();reveal(g,w,h,d,wt,wl);z=-d+.02;g.quad((-w/2,0,z),(w/2,0,z),(w/2,h,z),(-w/2,h,z),'atl',W*.8,uv=atl('lead',0,.02,1,.62),n=(0,0,1),k=.7);voussoir(g,w,h-.02,.12,0,.05,.20,7,.0,'ashlar',CST,legs=h,seed=seed);g.box(-w/2-.26,w/2+.26,-.17,0,-.04,.12,'ashlar',CST*.98,.02,skip='k')
    for i in range(3): x=-w/2+w*(i+1)/4;g.tube([(x,0,-.12),(x,h,-.12)],.014,'metal',FER,4)
    for y in (h*.33,h*.67): g.box(-w/2,w/2,y-.014,y+.014,-.128,-.112,'metal',FER,skip='klr')
    return g
def far_cast(s,p,yb,r,H):
    if not s.faces_play(p): return
    n=max(1,int(p.w/4.));bw=p.w/n
    for i in range(n):
        u=p.us[0]+bw*(i+.5);y=yb+1.6+(H-yb>7)*3.4
        if y+1.6>H or r.random()<.4 or not s.free(p,u-.6,u+.6,y-.1,y+1.6): continue
        strip(s,p,u-.24,u+.24,y-.12,y+1.42,0,.045,'ashlar',CST,skip='kb',dep=False);strip(s,p,u-.035,u+.035,y,y+1.25,0,.05,'plain',hx('0e0d0b'),skip='ktblr',dep=False)
TCOL=('6d7a4a','8a4a32','4a6a72','7a5a3a','a8803c')
def fac_timb(s,p):
    """timber frame filled with plaster: sill, posts, rails, braces, windows with shutters and flowers"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;near=s.near(p);hi=H-yb;V=lambda:var(BEA,r,.12);col=hx(TCOL[H_(p.o,s.seed_,5)%5]) if st.shut is None else hx(st.shut);wt=tk(t)
    ends=[(p.us[0],p.us[-1])];g0=bool(gr) and yb<.01+min(a for _,_,a,_,_,_ in gr) and st.foot is not None
    if g0: [min(H,tp)-max(a0,a1)>1.2 and sloped(s,p,u0,u1,a0,a1,.62,.05,'rubble',W) for u0,u1,a0,a1,_,tp in gr]
    y0=yb+(.62 if g0 else 0);R=[y0+.02,y0+.98,H-.17] if hi<4.6 else [y0+.02,y0+.98,y0+3.55,y0+4.5,H-.17]
    def hb(y,h_,n):
        for a,b in _cutp(s,p,_pieces(r,p.us[0],p.us[-1],3.6,0),y+h_/2): strip(s,p,a,b,y,y+h_,0,n,'wood',V(),skip='k' if a>p.us[0]+.01 and b<p.us[-1]-.01 else '',dep=False)
    if near<=-.6:
        hb(R[0],.18,.05);hb(R[-1],.17,.05);n=max(1,round(w/1.7));[s.free(p,p.us[0]+w*i/n-.07,p.us[0]+w*i/n+.07,y0,H) and strip(s,p,max(p.us[0],p.us[0]+w*i/n-.07),min(p.us[-1],p.us[0]+w*i/n+.07),y0+.18,H-.17,0,.04,'wood',V(),skip='ktb',dep=False) for i in range(n+1)]
        for i in range(n):
            u=p.us[0]+w*(i+.5)/n
            if r.random()<.6 and s.free(p,u-.5,u+.5,y0+1.,y0+2.4) and y0+2.4<H: strip(s,p,u-.42,u+.42,y0+1.05,y0+2.2,0,.045,'plain',hx('26323a')*.9,skip='ktblr',dep=False)
        return
    marks(s,p);n=max(1,round(w/1.45));b=w/n;X=[p.us[0]+b*i for i in range(n+1)];wp=st.pwin if st.pwin is not None else .55
    for a,(ya,yc) in enumerate(zip(R[:-1],R[1:])):
        for x in X:
            c=min(max(x,p.us[0]+.08),p.us[-1]-.08);s.free(p,c-.08,c+.08,ya+.1,yc) and _sol(s,p,c-.07,c+.07,(ya+yc)/2) and strip(s,p,c-.08,c+.08,ya+(0 if a%2 else .16),yc,0,.055,'wood',V(),skip='ktb',dep=False)
    hb(R[0],.19,.075);hb(R[-1],.17,.075)
    if hi>=4.6: hb(R[2],.18,.065);hb(R[2]-.32,.16,.065) if 0 else None
    done=set()
    for k in ((0,1),) if hi<4.6 else ((0,1),(2,3)):
        ylo,ymid,yhi=R[k[0]]+.17,R[k[1]],R[k[1]+1]
        for i in range(n):
            u=(X[i]+X[i+1])/2;q=r.random();u=round(u*20)/20;yy=_flat(gr,u,1.5,yb) if k[0]==0 else None
            if yy is not None and q<(st.pdoor or 0) and s.free(p,u-.95,u+.95,yy,yy+2.7) and s.frontfree(p,u,yy,1.5):
                se=int(r.integers(3));dw,dh=1.2,2.2;wput(s,p,u,yy,('door',dw,dh,0,se,1,st.l),lambda a,b_:door(dw,dh,.22,a,1,0,1,0,1,se,.25,'pwood',b_,st.l),dw,dh,.22,pt=(col,wt));p.det.append((u-dw/2-.3,u+dw/2+.3,yy,yy+dh+.3));continue
            if b>1.15 and q<(st.pdoor or 0)+wp and s.free(p,u-.66,u+.66,ymid+.06,ymid+1.56) and ymid+1.6<yhi+.1 and _sol(s,p,u-.6,u+.6,ymid+.8):
                e=int(r.integers(4));ww,wh=.86,1.16;wput(s,p,u,ymid+.24,('winT',e),lambda a,b_:winT(ww,wh,.16,e,1,int(e!=1),a,b_,st.l),ww,wh,.16,pt=(col,wt));p.det.append((u-.62,u+.62,ymid+.05,ymid+1.5))
                if s.free(p,X[i]+.08,X[i+1]-.08,ylo,ymid-.05) and _sol(s,p,X[i]+.1,X[i+1]-.1,(ylo+ymid)/2): h_=round(ymid-ylo-.10,2);w_=round(b-.16,2);z=int(r.integers(2))*1+2;_brace(s,p,u,ylo+.02,w_,h_,z,r)
                if s.free(p,X[i]+.08,X[i+1]-.08,ymid,ymid+.12): strip(s,p,X[i]+.08,X[i+1]-.08,ymid-.02,ymid+.12,0,.055,'wood',V(),skip='klr',dep=False)
                continue
            if s.free(p,X[i]+.08,X[i+1]-.08,ylo,yhi-.02) and _sol(s,p,X[i]+.1,X[i+1]-.1,ylo+.3) and _sol(s,p,X[i]+.1,X[i+1]-.1,yhi-.3):
                z=int(r.integers(5));h_=round(yhi-ylo-.02,2);w_=round(b-.16,2)
                if z<3: _brace(s,p,u,ylo,w_,h_,(0,1,4)[z],r)
                else: strip(s,p,X[i]+.08,X[i+1]-.08,ymid-.02,ymid+.12,0,.055,'wood',V(),skip='klr',dep=False);_brace(s,p,u,ylo,w_,round(ymid-ylo-.02,2),3 if z==3 else 2,r)
def _brace(s,p,u,y,w,h,k,r): e=int(r.integers(2));wput(s,p,u,y,('brc',w,h,k,e),lambda:brace(w,h,k,e),n=.0,lm=0)
def fac_town(s,p):
    """stone or plastered ground floor of a town house"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;l=st.l;w=p.w;near=s.near(p);hi=H-yb;wt=tk(t);col=hx(TCOL[H_(p.o,s.seed_,5)%5]) if st.shut is None else hx(st.shut)
    if hi>2.2: _foot(s,p,gr,H,.62,.07,'rubble',W)
    if near<=-.6: far_cast(s,p,yb,r,H) if 0 else None;return
    marks(s,p)
    if w>3.: # corner stones
        for u,sg in ((p.us[0],1),(p.us[-1],-1)):
            if outer(s,p,u,-sg):
                for j in range(int((hi-.7)/.36)):
                    y=yb+.66+j*.36;L=(.46,.30)[j%2];a,b=sorted((u,u+sg*L));s.free(p,a,b,y,y+.34) and _sol(s,p,a+.02,b-.02,y+.17) and strip(s,p,a-(.03 if sg>0 else 0),b+(.03 if sg<0 else 0),y,y+.345,0,.03,'ashlar',CST*(.9+.14*r.random()),skip='k',dep=False)
    bw=st.bay or 2.6;n=max(1,round((w-.6)/bw));bw=(w-.6)/n;pd=st.pdoor if st.pdoor is not None else .10;pw=st.pwin if st.pwin is not None else .5
    for i in range(n):
        u=round((p.us[0]+.3+bw*(i+.5))*20)/20;q=r.random();yy=_flat(gr,u,1.9,yb)
        if yy is None: continue
        if q<pd and s.free(p,u-1.05,u+1.05,yy,yy+2.8) and s.frontfree(p,u,yy,1.5) and yy+2.7<H: se=int(r.integers(3));dw,dh=1.25,2.25;wput(s,p,u,yy,('door',dw,dh,0,se,1,l),lambda a,b_:door(dw,dh,.24,a,1,0,1,0,1,se,.25,'pwood',b_,l),dw,dh,.24,pt=(col,wt));p.det.append((u-dw/2-.4,u+dw/2+.4,yy,yy+dh+.4))
        elif q<pd+pw and yy+2.9<H and s.free(p,u-1.05,u+1.05,yy+.75,yy+2.75): e=int(r.integers(4));ww,wh=.95,1.25;wput(s,p,u,yy+1.1,('winT2',e,l),lambda a,b_:winT(ww,wh,.20,e,1,int(e!=1),a,b_,l),ww,wh,.20,pt=(col,wt));p.det.append((u-1.0,u+1.0,yy+.8,yy+2.6))
        elif q>.88 and s.free(p,u-.9,u+.9,yy,yy+2.4): e=int(r.integers(4));h_=round(min(3.3,hi*.9),1);wput(s,p,u,yy+h_,('creepu',h_,e),lambda:creepw(2.3,h_,e,'creep',1),n=.02,lm=0)
def fac_low(s,p):
    """garden wall of field stones with a coping"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;near=s.near(p)
    for u0,u1 in top:
        if _walk(s,p,(u0+u1)/2,H): continue
        o0,o1=outer(s,p,u0,-1),outer(s,p,u1,1)
        for a,b in _pieces(r,u0-(.07 if o0 else 0),u1+(.07 if o1 else 0),1.9,0): strip(s,p,a,b,H-.03,H+.15,-.30 if _thin(s,p,(u0+u1)/2,H) else -.45,.07,'ashlar',CSD*(.9+.16*r.random()),skip='' if near>-1 else 'k',dep=False)
    if near<=0: return
    marks(s,p);n=max(1,round(p.w/3.));b=p.w/n
    for i in range(n):
        u=round((p.us[0]+b*(i+.5))*20)/20;yy=_flat(gr,u,1.9,yb)
        if yy is not None and r.random()<(st.pg if st.pg is not None else .34) and s.free(p,u-1.,u+1.,yy,H-.1) and _sol(s,p,u-1.05,u+1.05,H-.4): e=int(r.integers(4));h_=round(min(2.4,H-yy),1);wput(s,p,u,H+.08,('creepw',h_,e),lambda:creepw(2.3,h_,e),n=.09,lm=0)
fac.STY.update(cast=fac_cast,timb=fac_timb,town=fac_town,low=fac_low)
# ---------------------------------------------------------------- glass in open windows, both sides visible
def glaz(w=1.2,h=3.,ar=0.,k='lead',seed=0,lit=0):
    """leaded glass with stone bars in an open window, middle plane z=0"""
    g=G();hd=h-ar;xs,ys=arcpts(w,hd,ar,10,.0) if ar else ([-w/2,w/2],[h,h]);u=atl(k);x0,x1=u[:,0].min(),u[:,0].max();y0,y1=u[:,1].min(),u[:,1].max();fy=(lambda y:y0+(y1-y0)*(.731*y/hd if y<=hd else .731+.269*(y-hd)/ar)) if ar else (lambda y:y0+(y1-y0)*.70*y/h);fx=lambda x:x0+(x1-x0)*(x/w+.5)
    for sg in (1,-1):
        z=.012*sg;Q=[(-w/2,0,z),(w/2,0,z),(w/2,hd,z),(-w/2,hd,z)];Q=Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]];g.quad(*Q,'atl',W*(1.0 if sg>0 or not lit else 1.6),uv=[(fx(p[0]),fy(p[1])) for p in Q],n=(0,0,sg),k=.6 if sg>0 or not lit else -1.)
        if ar:
            for i in range(len(xs)-1): Q=[(xs[i],hd,z),(xs[i+1],hd,z),(xs[i+1],ys[i+1],z),(xs[i],ys[i],z)];Q=Q if sg>0 else [Q[1],Q[0],Q[3],Q[2]];g.quad(*Q,'atl',W*(1.0 if sg>0 or not lit else 1.6),uv=[(fx(p[0]),fy(p[1])) for p in Q],n=(0,0,sg),k=.6 if sg>0 or not lit else -1.)
    if w>.9: g.box(-.045,.045,0,hd+ar*.4,-.07,.07,'ashlar',CST,.012,skip='b')
    if ar and w>.9: P=[(ar*.34*math.cos(a),hd+ar*.40+ar*.34*math.sin(a),0) for a in np.linspace(0,6.283,13)];g.tube(P,.045,'ashlar',CST,4)
    for y in (hd*.36,hd*.72): g.box(-w/2,w/2,y-.018,y+.018,-.03,.03,'metal',FER,skip='klr')
    g.box(-w/2-.02,w/2+.02,-.02,.05,-.12,.12,'ashlar',CST,.01,skip='b');return g
def wbars(w=1.,h=1.4,seed=0):
    """open window without glass: cross of beams"""
    g=G();g.box(-.05,.05,0,h,-.05,.05,'wood',BEA,.0,skip='tb');g.box(-w/2,w/2,h*.62,h*.62+.09,-.05,.05,'wood',BEA,.0,skip='lr');g.box(-w/2-.02,w/2+.02,-.03,.04,-.14,.14,'wood',BEA*1.1,.01);return g
# ---------------------------------------------------------------- kinds
b_=lambda *a:[a]
def tentc(R,h,n=16): return [(R*math.sin(a),R*math.cos(a),.42*R/2.4,.42*R/2.4,0,h) for a in (2*math.pi*(i+.5)/n for i in range(n)) if min(a,2*math.pi-a)>.42]
C1=lambda a,b,h:b_(0,0,a,b,0,h)
add('wbarrel',lambda q,s:wbarL(s%2));add('treb',lambda q,s:treb(s%2),[(-.2,0,3.1,1.25,0,.36),(0,1.02,1.1,.18,.3,2.4),(0,-1.02,1.1,.18,.3,2.4),(-2.55,0,.35,1.2,.3,1.3)],1);add('cann',lambda q,s:cann(s%2,0),[(0,.0,.62,.80,0,1.25),(0,1.35,.30,.9,0,.95)],2);add('cannI',lambda q,s:cann(s%2,1),[(0,.18,.46,1.0,0,1.0)],2);add('ballsC',lambda q,s:balls(4,.075,s),C1(.36,.36,.42),2)
add('palis',lambda q,s:palis(3.,2.6,s%4),C1(1.5,.17,2.6),1);add('chev',lambda q,s:chev(2.6,s%3),C1(1.3,.45,1.05),1);add('mantl',lambda q,s:mantl(s%2),[(0,0,1.06,.10,0,2.05),(0,.6,.8,.6,0,.45)],1);add('tentR',lambda q,s:tentR(2.4,2.1,4.4,s%3,('8c2420','2a5a70','3c5a34')[s%3],'e4d6b4'),tentc(2.3,2.2),1)
add('tentRs',lambda q,s:tentR(1.75,2.0,3.5,s%3,('2a5a70','8c2420','a8803c')[s%3],'e4d6b4'),tentc(1.65,2.1,12),1);add('wagonc',lambda q,s:wagonc(s%2),[(0,0,1.62,.80,0,2.3)],1);add('cartf',lambda q,s:cart(s%4,s%2),[(.0,0,1.0,.74,0,1.05)],1);add('flagp',lambda q,s:flagp(7.,'ban%d'%(s%3),s%3),C1(.14,.14,7.),1)
add('wellr',lambda q,s:wellr(s%2),[(0,0,1.02,1.02,0,1.02),(0.97,0,.10,.10,1,2.6),(-.97,0,.10,.10,1,2.6)],0);add('noticeb',lambda q,s:noticeb(s),[(0,0,.84,.09,0,2.1)],1);add('stocks',lambda q,s:stocks(s),[(0,0,1.05,.70,0,.27),(0,0,.85,.10,.27,1.7)],1)
add('pumpk',lambda q,s:pumpk(5+s%3,s%5),C1(.45,.45,.36),1);add('applb',lambda q,s:applb(s%4,(s//4)%3),C1(.27,.27,.40),1);add('sheaf',lambda q,s:sheaf(3,s%3),C1(.42,.42,1.1),1);add('hayrk',lambda q,s:hayrk(s%2),[(0,0,1.15,1.15,0,1.6),(0,0,.7,.7,1.6,2.4)],1);add('scarec',lambda q,s:scarec(s%2),C1(.20,.20,1.9),1);add('beeh',lambda q,s:beeh(s),C1(.34,.30,1.0),1)
add('lantp',lambda q,s:lantp(2.7,s%2),C1(.12,.12,2.7),1);add('basf',lambda q,s:basf(s%2),[(0,0,.28,.28,0,1.3)],2);add('candl',lambda q,s:candl(5,s%4),[],1);add('candst',lambda q,s:candst(s%3),C1(.12,.12,1.5),2)
add('forge',lambda q,s:forge(s),[(0,.7,1.05,.72,0,.92),(.92,1.28,.07,.07,.9,2.),(-.92,1.28,.07,.07,.9,2.)],0);add('bellow',lambda q,s:bellow(s),[(.28,0,.75,.42,.55,1.4)],1);add('anvil',lambda q,s:anvil(s%2),[(0,0,.26,.26,0,.85)],2);add('grinds',lambda q,s:grinds(s),[(0,0,.30,.44,0,1.08)],0);add('wrack',lambda q,s:wrack(2.,s%4),[(0,.20,1.02,.20,0,1.45)],1)
add('heartf',lambda q,s:heartf(2.4,1.75,s%3,1,3.4),[(1.38,.40,.22,.44,0,3.),(-1.38,.40,.22,.44,0,3.),(0,.30,1.25,.30,0,.45),(0,.40,1.70,.44,1.75,3.4)],0);add('heartL',lambda q,s:heartf(3.4,2.1,s%3,1,5.2),[(1.88,.40,.22,.44,0,3.),(-1.88,.40,.22,.44,0,3.),(0,.30,1.75,.30,0,.45),(0,.40,2.2,.44,2.1,4.)],0)
add('tabf',lambda q,s:tabf(3.2,s%4),[(0,0,1.6,.43,.10,.78),(0,.76,1.5,.15,0,.45),(0,-.76,1.5,.15,0,.45)],1);add('tabfL',lambda q,s:tabf(4.6,s%3+4),[(0,0,2.3,.43,.10,.78),(0,.76,2.2,.15,0,.45),(0,-.76,2.2,.15,0,.45)],1);add('tabr',lambda q,s:tabr(s%4),[(0,0,.42,.42,0,.76)],1);add('barc',lambda q,s:barc(3.6,s%3),[(0,.18,1.85,.32,0,1.06)],1)
add('caskr',lambda q,s:caskr(3,s%3),[(0,0,1.2,.46,0,.95),(0,0,.8,.45,.95,1.55)],1);add('cask1',lambda q,s:cask(.36,.95,s%3),[(0,0,.36,.48,0,.78)],1);add('caul',lambda q,s:caul(s%2),[(0,0,.42,.42,0,1.0)],2);add('hams',lambda q,s:hams(2.,s%5),[],1)
add('thronef',lambda q,s:thronef(0),[(0,.24,.42,.38,0,1.0),(0,-.08,.42,.08,1.0,2.3)],1);add('armor',lambda q,s:armor(s%3,int(s%2==0)),[(0,0,.30,.26,0,1.95)],2);add('pewf',lambda q,s:pewf(2.4,s%3),[(0,0,1.22,.20,0,.47),(0,.19,1.22,.05,.47,1.0)],1);add('altarf',lambda q,s:altarf(s),[(0,0,1.2,.47,0,1.05)],0)
add('knigh',lambda q,s:knigh(s%3),[(0,0,.50,.42,0,1.05),(0,0,.30,.22,1.05,2.9)],0);add('tombf',lambda q,s:tombf(s%2),[(0,0,.61,1.26,0,.86)],0);add('coffer',lambda q,s:coffer(s%3),C1(.56,.32,.62),1);add('cofferO',lambda q,s:coffer(s%3,1),C1(.56,.32,.46),1);add('bedf',lambda q,s:bedf(s%3),[(0,0,.80,1.08,0,.66)],1);add('wardr',lambda q,s:wardr(s%2),C1(.63,.28,2.0),1)
add('desf',lambda q,s:desf(s%3),C1(.86,.43,.80),1);add('chairf',lambda q,s:chairf(s%2),C1(.24,.24,.48),1);add('woodst',lambda q,s:woodst(2.6,1.5,s%3),[(0,0,1.36,.45,0,1.6)],1);add('cabbr',lambda q,s:cabbr(3.,s%3,s//3%2),[],1);add('fenw',lambda q,s:fenw(3.,1.05,s%3,0),C1(1.5,.06,1.05),1);add('fenr',lambda q,s:fenw(3.,1.05,s%3,1),C1(1.55,.07,1.05),1)
add('autt',lambda q,s:autt(s%4,s,6.5,2.2),b_(0,0,.20,.20,0,4.),1);add('auttB',lambda q,s:autt((2,0,3)[s%3],s,8.2,3.3),b_(0,0,.34,.34,0,4.5),1);add('auttS',lambda q,s:autt((3,0,1)[s%3],s,4.4,1.5),b_(0,0,.14,.14,0,3.),1);add('birch',lambda q,s:autt(1,s,6.8,2.1),b_(0,0,.15,.15,0,4.),1);add('bushf',lambda q,s:bushf(s%6,1.,s%4),[],1);add('bushF',lambda q,s:bushf(s%5,1.5,(4,0,3)[s%3]),[(0,0,.7,.6,0,1.1)],1);add('hedgf',lambda q,s:hedgf(2.,s%4),C1(1.,.34,1.05),1)
add('millw',lambda q,s:millw(),[],1);add('books',lambda q,s:books(1.8,2.5,.36,s%4),C1(.9,.18,2.5),1);add('chestO',lambda q,s:chest(s%3),C1(.6,.3,.6),1);add('baskf',lambda q,s:bask(s%6),b_(0,0,.25,.25,0,.40),1);add('potsf',lambda q,s:pots(s%4),b_(.05,.15,.56,.44,0,.60),0);add('postw',lambda q,s:postw(4.05,.26,s%3),b_(0,0,.16,.16,0,4.),1);add('gcolf',lambda q,s:gcol(3.4,.2,0),b_(0,0,.30,.36,0,3.4),0)
add('sackw',lambda q,s:sack(s%5,('e4d6b4',None,'d8c8a0')[s%3]),C1(.30,.26,.55),3);add('butt',lambda q,s:butt(6.2,.9,1.1,s%2),[(0,.5,.46,.60,0,5.)],0)
def hedgf(L=2.,seed=0):
    """clipped hedge"""
    g=G();r=rnd(seed+50);g.box(-L/2,L/2,0,.98,-.30,.30,'grass',hx('5a6a38'),.06,skip='b');u=atl('ivy')
    for i in range(int(L*15)):
        k=int(r.integers(5));w=.40+.2*r.random();x=(r.random()-.5)*L
        if k<2: sg=1 if k else -1;y=.16+.72*r.random();n=np.array([0,.1,sg]);o=np.array([x,y,sg*.325]);h=np.array([1.,0,0]);b=np.array([0,1.,0]);F=sg>0
        elif k<4: z=(r.random()-.5)*.5;n=np.array([0,1.,0]);o=np.array([x,1.0,z]);h=np.array([1.,0,0]);b=np.array([0,0,-1.]);F=True
        else: sg=1 if r.random()<.5 else -1;n=np.array([sg,.1,0]);o=np.array([sg*(L/2+.02),.16+.72*r.random(),(r.random()-.5)*.4]);h=np.array([0,0,-1.*sg]);b=np.array([0,1.,0]);F=True
        a=r.random()*6.28;A,Bv=h*math.cos(a)+b*math.sin(a),b*math.cos(a)-h*math.sin(a);n=n+r.normal(size=3)*.12;P=[o-A*w/2-Bv*w/2,o+A*w/2-Bv*w/2,o+A*w/2+Bv*w/2,o-A*w/2+Bv*w/2]
        N=np.cross(P[1]-P[0],P[2]-P[0]);g.add(P,np.tile(n/np.linalg.norm(n),(4,1)),u,[(0,1,2),(0,2,3)] if N@n>0 else [(0,2,1),(0,3,2)],'atl',W*(.8+.35*r.random()),k=2.)
    return g
KG.hedgf=hedgf
place.LK.update(torch=(lambda:torchi(0),.23,.62,(1.,.62,.28)),lantw=(lantw,.34,-.16,(1.,.74,.42)),lantf=(lambda:lantn(1.15),0,-.40,(1.,.74,.42)),wheel=(lambda:wheelc(.95,0),0,-1.45,(1.,.72,.40)),wheelS=(lambda:wheelc(.62,1,6,.9),0,-.78,(1.,.72,.40)))
