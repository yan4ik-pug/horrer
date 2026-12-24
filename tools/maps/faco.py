"""walls and things of the oasis: white palace, ochre houses; kinds of props with their bodies"""
from place import *
from facp import add,_base,_foot,_flat,_A,edge
from kitoa import *
import place,fac
from dorr import doorRc
def _band(s,p,y,h=.42,k='band',l=None):
    """painted strip along the wall, only where it is free"""
    for i in range(len(p.us)-1):
        a,b=p.us[i],p.us[i+1];n=max(1,round((b-a)/4.));w=(b-a)/n
        for j in range(n):
            u0,u1=a+w*j,a+w*(j+1)
            if not s.free(p,u0,u1,y,y+h): continue
            if l: strip(s,p,u0,u1,y,y+h,0,.03,l,W if l=='zel' else CRM)
            else:
                q=chat(p,(u0+u1)/2,y+h/2);c=atl(k);f=w/4.;uv=np.array([(c[0,0]+(c[1,0]-c[0,0])*z[0],c[0,1]+(c[3,1]-c[0,1])*z[1]) for z in ((0,0),(min(f,1),0),(min(f,1),1),(0,1))]);P=[(u0,y),(u1,y),(u1,y+h),(u0,y+h)];s.g.add([s.pt(p,a_,b_,.02) for a_,b_ in P],np.tile(p.Nn,(4,1)),uv,[(0,1,2),(0,2,3)],'atl',W,c=q[4],q=[(a_-q[0],b_-q[2]) for a_,b_ in P])
            for v in (y,y+h): strip(s,p,u0,u1,v-.035,v+.035,0,.06,'plain',MAR,dep=False)
DCOL=('6a4a30','2f6a70','5a3a28','3d6480','7a3a2a','47663f')
def fac_riad(s,p):
    """house of the palace: tiled foot, round windows, wooden bays, carved band, teeth or green tiles on the top"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;l=st.l;fh=st.fh or 4.4;near=s.near(p);och=st.tone=='och';tm=np.minimum(np.asarray(t)*1.02,1.)
    for u0,u1 in top:
        e0,e1=(.1 if outer(s,p,u0,-1) else 0),(.1 if outer(s,p,u1,1) else 0)
        if st.top=='eave' and near>-1.5:
            n=max(1,round((u1-u0+e0+e1)/3.));L=round((u1-u0+(.9 if e0 else 0)+(.9 if e1 else 0))/n,2);a0=u0-(.45 if e0 else 0);strip(s,p,u0,u1,H-.02,H+.55,-.4,0,l,t,skip='b')
            for i in range(n): wput(s,p,a0+L*(i+.5),H-.10,('eave',L),lambda:eave(L+.01,.85),lm=0)
            strip(s,p,u0,u1,H-.34,H-.12,0,.07,'plain' if not och else 'ashlar',MAR if not och else CRM)
        elif st.top=='plain' or near<=-1.5: strip(s,p,u0-e0*.6,u1+e1*.6,H-.05,H+.12,-.34,.09,'plaster',tm,skip='')
        else:
            n=max(1,round((u1-u0)/3.8));L=round((u1-u0)/n,2);tt=tuple(np.round(tm,3))
            for i in range(n): wput(s,p,u0+L*(i+.5),H,('merl',L,tt),lambda:merl(L,0,tt),lm=0)
            strip(s,p,u0-e0*.5,u1+e1*.5,H-.10,H+.03,0,.08,'plain' if not och else 'ashlar',MAR if not och else CRM)
    if near<=0: far_riad(s,p,yb,fh,r,H);return
    marks(s,p)
    # foot of tiles
    for u0,u1,a0,a1,_,tp in gr:
        if min(H,tp)-max(a0,a1)>1.7:
            if och: sloped(s,p,u0,u1,a0,a1,.7,.06,'ashlar',CRM*.94)
            else:
                n=max(1,int((u1-u0)/2.));
                for i in range(n):
                    a,b=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
                    if abs(a0-a1)<1e-3 and s.free(p,a,b,a0,a0+1.05): strip(s,p,a,b,a0,a0+1.0,0,.03,'zel',W);strip(s,p,a,b,a0+1.0,a0+1.07,0,.055,'plain',MAR,dep=False);strip(s,p,a,b,a0,a0+.09,0,.055,'plain',MAR,dep=False)
    nf=max(1,int((H-yb+.3)/fh))
    if H-yb>5. and not och and H-p.vs[0]>2.: _band(s,p,H-1.02,.62,l='carv')
    for k in range(1,nf): _band(s,p,yb+k*fh-.34,.40)
    n=max(1,round((w-.4)/(st.bay or 3.1)));bw=(w-.4)/n;wn=(st.win or (1.05,1.75))
    for k in range(nf):
        y0=yb+k*fh
        for i in range(n):
            u=round((p.us[0]+.2+bw*(i+.5))*20)/20;q=r.random()
            if k==0:
                yy=_flat(gr,u,2.,yb)
                if yy is None: continue
                pd,pw,pf=st.pdoor if st.pdoor is not None else .16,st.pwin0 if st.pwin0 is not None else .38,st.pf if st.pf is not None else .05
                if q<pd and s.free(p,u-1.1,u+1.1,yy,yy+3.) and s.frontfree(p,u,yy,1.5):
                    c=int(r.integers(3));dw,dh=((1.5,2.55),(1.7,2.8),(1.3,2.35))[c];e=int(r.integers(6));wput(s,p,u,yy,('doorR',c),lambda a,b_:doorRc(dw,dh,.24,a,b_,c),dw,dh,.24,pt=(hx(DCOL[e]),tuple(np.round(tm,3))));p.det.append((u-dw/2-.4,u+dw/2+.4,yy,yy+dh+.4))
                    if H-yy>3.6 and s.free(p,u-.9,u+.9,yy+dh+.35,yy+dh+.9) and r.random()<.5: wput(s,p,u,yy+dh+.42,('eave',dw+.9),lambda:eave(dw+.9,.7),lm=0);p.det.append((u-1.3,u+1.3,yy+dh+.3,yy+dh+1.))
                    elif s.free(p,u+dw/2+.45,u+dw/2+.75,yy+1.9,yy+2.7): wput(s,p,u+dw/2+.6,yy+2.35,('lantern',),lantern,lm=0,li=1)
                    continue
                if q<pd+pf and s.free(p,u-1.4,u+1.4,yy,yy+3.6) and s.frontfree(p,u,yy,2.2,1.1) and w>5: wput(s,p,u,yy,('wfount',),lambda:wfount(),lm=0);p.det.append((u-1.4,u+1.4,yy,yy+3.6));P_=s.pt(p,u,yy,.46);s.col.append(dict(x=P_[0],z=P_[2],hx=1.0 if p.ax==2 else .46,hz=.46 if p.ax==2 else 1.0,a=0.,y0=yy,y1=yy+.7,m=0,f=3));continue
                if q<pd+pf+pw and yy+1.3+1.7+.6<H and s.free(p,u-.85,u+.85,yy+1.15,yy+3.35): c=1 if r.random()<.6 else 0;e=int(r.integers(2));wput(s,p,u,yy+1.35,('winR',1.0,1.6,c,e),lambda:winR(1.0,1.6,.2,e*(1 if c else 2)+(1 if c==0 else 0),c),1.0,1.6,.2);p.det.append((u-.8,u+.8,yy+1.15,yy+3.3));continue
                if q>.86 and H-yy>4. and s.free(p,u-1.2,u+1.2,yy+.0,yy+3.4) and s.frontfree(p,u,yy,2.,.5): e=int(r.integers(3));wput(s,p,u,yy,('boug',e),lambda:bougw(2.6,3.2,e),lm=0);p.det.append((u-1.2,u+1.2,yy+1.1,yy+3.4))
            else:
                y=y0+.75;ww,wh=wn
                if y+wh+.4>H: wh=round(H-.4-y,1)
                if wh<1.1: continue
                if q<(st.pmash if st.pmash is not None else .20) and s.free(p,u-1.15,u+1.15,y0-.35,y0+3.3) and y0+3.4<H and s.frontfree(p,u,y0+.4,2.1,1.): e=int(r.integers(2));wput(s,p,u,y0+.35,('mashr',e),lambda:mashr(1.9,2.3,.72,e),lm=0);p.det.append((u-1.2,u+1.2,y0-.4,y0+3.3));continue
                if q>(st.pwin if st.pwin is not None else .9): continue
                if s.free(p,u-ww/2-.25,u+ww/2+.25,y-.15,y+wh+.22): c=(0,0,2,1,2)[int(r.integers(5))] if ww<1.5 else 2;e=int(r.integers(3));wput(s,p,u,y,('winR',ww,wh,c,e),lambda:winR(ww,wh,.2,e,c),ww,wh,.2);p.det.append((u-ww/2-.2,u+ww/2+.2,y-.15,y+wh+.3))
def far_riad(s,p,yb,fh,r,H):
    if not s.faces_play(p): return
    n=max(1,int(p.w/3.2));bw=p.w/n;u0=atl('glassc')
    for k in range(int((H-yb)/fh)+1):
        for i in range(n):
            u=p.us[0]+bw*(i+.5);y=yb+k*fh+1.;hh=1.7
            if y+hh+.6>H or r.random()<.2 or not s.free(p,u-.7,u+.7,y-.1,y+hh+.1): continue
            strip(s,p,u-.66,u+.66,y-.12,y+hh+.14,0,.03,'plaster',CRM,skip='ktblr',dep=False);q=chat(p,u,y);P=[(u-.48,y),(u+.48,y),(u+.48,y+hh),(u-.48,y+hh)];s.g.add([s.pt(p,a,b,.05) for a,b in P],np.tile(p.Nn,(4,1)),u0,[(0,1,2),(0,2,3)],'atl',W*.62,c=q[4],q=[(a-q[0],b-q[2]) for a,b in P])
fac.STY['riad']=fac_riad
# ---------------------------------------------------------------- kinds
b_=lambda *a:[a]
KD=place.KIND
add('camel',lambda q,s:camel(s%3),[(0,.10,.52,1.05,0,1.2),(0,-1.25,.18,.42,.4,1.2)],1);add('camsad',lambda q,s:camelsad(s%2),b_(0,0,.62,.5,0,.95),1);add('tentB',lambda q,s:tentB(6.,4.,2.5,s%2,('7a6450','8a5a44')[s%2]),[(0,-2.1,3.1,.14,0,1.4),(-3.1,-.3,.12,1.8,0,1.6),(3.1,-.3,.12,1.8,0,1.6)]+[(x,z,.06,.06,0,2.3) for x in (-2.94,-.98,.98,2.94) for z in (-.2,2.)],1)
add('trough',lambda q,s:trough(),b_(0,0,.95,.33,0,.54),0);add('jarp',lambda q,s:jarp(s%12),b_(0,0,.25,.25,0,.62),0);add('urn',lambda q,s:urn(s%6),b_(0,0,.32,.32,0,1.25),0);add('citrus',lambda q,s:citrus(s%3),b_(0,0,.52,.52,0,.72),0);add('citrbig',lambda q,s:citrbig(s%3),b_(0,0,.13,.13,0,2.2),1);add('cypr',lambda q,s:cypress(6.6+(s%3)*.7,s%3),b_(0,0,.26,.26,0,5.),1);add('cyprS',lambda q,s:cypress(3.2,s%2,.42),b_(0,0,.18,.18,0,2.6),1)
add('banan',lambda q,s:banan(s%3),b_(0,0,.13,.13,0,1.6),1);add('monst',lambda q,s:monstp(s%4,1.15),[],1);add('reed',lambda q,s:reedp(s%3),[],1);add('hedge2',lambda q,s:hedge(2.,1.15,.62,s%2),b_(0,0,1.,.31,0,1.15),1);add('hedge3',lambda q,s:hedge(3.,1.15,.62,s%2),b_(0,0,1.5,.31,0,1.15),1);add('hedgeL',lambda q,s:hedge(3.,.62,.5,s%2),b_(0,0,1.5,.25,0,.62),1);add('bougt',lambda q,s:bougt(s%3,1.),[],1);add('lily',lambda q,s:lilyp(s%4,1.7),[],1)
add('bowl',lambda q,s:bowl(),[(0,0,.42,.42,0,.8),(0,0,.80,.80,.78,1.05)],0);add('divan',lambda q,s:divan(2.2,s%3),b_(0,0,1.1,.42,0,.80),3);add('divanS',lambda q,s:divan(1.5,s%3),b_(0,0,.75,.42,0,.80),3);add('teat',lambda q,s:teat(),b_(0,0,.44,.44,0,.42),1);add('cush',lambda q,s:cush(s%6,.55,.17,.55),[],3);add('books',lambda q,s:books(1.8,2.5,.36,s%4),b_(0,0,.92,.2,0,2.58),1);add('booksL',lambda q,s:books(1.8,1.35,.36,s%4),b_(0,0,.92,.2,0,1.44),1)
add('spices',lambda q,s:spices(s%3),b_(-.0,-.2,1.0,.5,0,.5),3);add('jugs',lambda q,s:jugs(s%3),b_(0,0,.72,.22,0,.4),2);add('chest',lambda q,s:chest(s%2),b_(0,0,.58,.31,0,.78),1);add('rugr',lambda q,s:rugroll(s%3),b_(0,0,.48,.75,0,.48),3);add('oven',lambda q,s:oven(),[(0,0,1.12,1.0,0,.95),(0,-.05,.9,.9,.95,1.9)],0);add('bread',lambda q,s:bread(s%2),b_(0,0,.84,.24,0,1.7),1);add('kurna',lambda q,s:kurna(),[(0,.42,.40,.40,0,.62),(-.79,.25,.19,.2,0,.42),(.79,.25,.19,.2,0,.42)],0)
add('lpost',lambda q,s:lpost(s%3),b_(0,0,.20,.20,0,3.),2);add('lpost2',lambda q,s:lpost2(s%3),b_(0,0,.24,.24,0,3.),2);add('lampfl',lambda q,s:lampfl(),b_(0,0,.20,.20,0,1.1),2);add('throne',lambda q,s:throne(),[(0,.25,1.92,1.27,0,.19),(0,-.05,1.4,1.,.19,.38),(0,-.1,.70,.60,.38,2.2)],1);add('noria',lambda q,s:noria(),b_(0,0,.75,3.6,-3.6,3.6),1);add('feluc',lambda q,s:feluc(s%3,7.5,('2f6a8a','b8432e','3f7a5a')[s%3]),[(0,0,.95,3.3,-.4,.75)],1)
add('carpA',lambda q,s:carpet('carp1',2.2,4.4),[],3);add('carpB',lambda q,s:carpet('carp2',2.2,4.4),[],3);add('carpS',lambda q,s:carpet('carp%d'%(1+s%2),1.4,2.8),[],3);add('kiosk',lambda q,s:kiosk(s),[(sx*(-3.9+2.6*i),sz*3.9,.17,.17,0,3.) for i in range(4) for sx,sz in ((1,1),(1,-1))]+[(sz*3.9,-3.9+2.6*i,.17,.17,0,3.) for i in (1,2) for sz in (1,-1)]+[(0,0,4.15,4.15,3.95,4.6),(0,0,2.6,2.6,4.6,6.)],0)
add('bedp',lambda q,s:bedp(3.,1.6,.5,s%3),b_(0,0,1.55,.85,0,.5),0);add('stbench',lambda q,s:slabh(1.7,.55,.45),b_(0,0,.85,.28,0,.45),0);add('perg',lambda q,s:pergola(4.4,3.2,2.9,s%3),[(x,z,.12,.12,0,2.9) for x in (-2.08,0,2.08) for z in (-1.6,1.6)],1);add('chand',lambda q,s:chand(.95,s%3,1.7),[],2);add('urnS',lambda q,s:jarp(s%12,.8),b_(0,0,.2,.2,0,.5),0);add('rowb',lambda q,s:__import__('kitr').boat(s%2,0,('2f6a8a','3f7a5a')[s%2],'e8e0cc'),[(0,0,.7,2.,-.3,.5)],1)
place.LK.update(chand=(lambda:chand(.95,0,1.7),0,-1.5,(1.,.78,.50)),lampO=(lambda:lampO(0,.55),0,-.85,(1.,.74,.42)),lampO2=(lambda:lampO(1,.75),0,-1.05,(1.,.78,.48)),lampO3=(lambda:lampO(2,.45),0,-.75,(1.,.60,.40)),none=(lambda:lampO(0,.02,.02),0,0,(.80,.90,1.)))
def _pr(M,k,x,z,a,y,r,dx,dz,da=0.,**kw): return M.prop(k,*_A(x,z,a)(dx,dz),a+da,y=y,**kw)
place.GRP.update({
 'divan+':lambda M,x,z,a,y,r:(M.prop('divan',x,z,a,y=y,seed=int(r.integers(3))),_pr(M,'teat',x,z,a,y,r,float(r.uniform(-.3,.3)),.98)),
 'divanC':lambda M,x,z,a,y,r:(M.prop('divanS',x,z,a,y=y,seed=int(r.integers(3))),_pr(M,'cush',x,z,a,y,r,-.45,.75,float(r.uniform(0,90)),seed=int(r.integers(6))),_pr(M,'cush',x,z,a,y,r,.35,.85,float(r.uniform(0,90)),seed=int(r.integers(6)))),
 'books+':lambda M,x,z,a,y,r:M.prop('books',x,z,a,y=y,seed=int(r.integers(4))),
 'jar2':lambda M,x,z,a,y,r:[_pr(M,'jarp',x,z,a,y,r,d,0,seed=int(r.integers(12))) for d in (-.47,.47)],
 'chest+':lambda M,x,z,a,y,r:M.prop('chest',x,z,a+float(r.uniform(-4,4)),y=y,seed=int(r.integers(2))),
 'rugs':lambda M,x,z,a,y,r:M.prop('rugr',x,z,a+90,y=y,seed=int(r.integers(3))),
 'spice':lambda M,x,z,a,y,r:M.prop('spices',*_A(x,z,a)(0,.14),a,y=y,seed=int(r.integers(3))),
 'jugsT':lambda M,x,z,a,y,r:(M.prop('table',x,z,a,y=y,seed=int(r.integers(2))),_pr(M,'jugs',x,z,a,y+.76,r,0,0,seed=int(r.integers(3)),cols=[])),
 'lampf':lambda M,x,z,a,y,r:M.prop('lampfl',x,z,a,y=y),
 'amphs':lambda M,x,z,a,y,r:[M.prop('amph',*_A(x,z,a)(d,0),float(r.uniform(0,360)),y=y,seed=int(r.integers(12))) for d in (-.36,.36)]})
