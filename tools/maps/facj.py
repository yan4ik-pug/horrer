"""walls of the ruins: frieze and cornice, broken upper rows, niches, ivy, moss, roots; huts; kinds of props with their bodies"""
from place import *
from facp import add,_base,_foot,_flat,_A,edge
from kitv import *
import place,fac
def _pieces(r,u0,u1,L,miss):
    """pieces of a long stone band; some have fallen"""
    n=max(1,round((u1-u0)/L));b=(u1-u0)/n;return [(u0+b*i,u0+b*(i+1)) for i in range(n) if r.random()>=miss]
def talud(s,p,u0,u1,a0,a1,h=.9,n=.20,l='moss',t=MOS):
    """sloping foot of big stones"""
    q=chat(p,(u0+u1)/2,(a0+a1)/2+.1);L=G();P=[(u0,a0-.1,n),(u1,a1-.1,n),(u1,a1+h,0),(u0,a0+h,0)];L.quad(*P,l,np.asarray(t),uv=[(x[0],x[1]) for x in P])
    for x,a,sg in ((u0,a0,-1),(u1,a1,1)): V=[(x,a-.1,0),(x,a-.1,n),(x,a+h,0)];V=V if sg<0 else V[::-1];L.add(V,np.tile([sg,0,0],(3,1)),[(v[2],v[1]) for v in V],[(0,1,2)],l,np.asarray(t)*.95)
    L.fin();L.C[:]=q[4];L.Q=L.V[:,:2]-[q[0],q[2]];s.g.join(L,np.stack([p.R,p.Up,p.Nn,p.O],1));s.charts[q[4]]['dep'].append((u0,u1,min(a0,a1),max(a0,a1)+h,n*.5))
def _sol(s,p,a,b,v,d=.06):
    """is there wall behind the whole piece at this height"""
    return all(solid_at(s,s.pt(p,u,v,-d)) for u in np.linspace(a+min(.04,(b-a)/4),b-min(.04,(b-a)/4),max(2,int((b-a)/.6)+1)))
def _cutp(s,p,L,v,u0=-1e9,u1=1e9):
    """pieces without the parts that would cross an opening"""
    O=[]
    for a,b in L:
        if _sol(s,p,max(a,u0),min(b,u1),v): O.append((a,b));continue
        n=max(2,round((b-a)/.1));k=[_sol(s,p,max(a+(b-a)*i/n,u0),min(a+(b-a)*(i+1)/n,u1),v) if min(a+(b-a)*(i+1)/n,u1)-max(a+(b-a)*i/n,u0)>.02 else True for i in range(n)];i=0
        while i<n:
            j=i
            while j<n and k[j]==k[i]: j+=1
            if k[i] and (j-i)*(b-a)/n>.25: O.append((a+(b-a)*i/n,a+(b-a)*j/n))
            i=j
    return O
def _walk(s,p,u,H):
    """is the top of the wall a floor to walk on"""
    P=s.pt(p,u,H+.1,-.4);return any(q['a'] and q['tag']!='door' and abs(q['y0']-H)<.05 and q['b'][0]<=P[0]<=q['b'][2] and q['b'][1]<=P[2]<=q['b'][3] for q in s.ops)
def _thin(s,p,u,H):
    """thickness of a thin wall at its upper edge, else 0"""
    for d in np.arange(.4,1.5,.05):
        if not solid_at(s,s.pt(p,u,H-.2,-d)): return round(float(d),2)
    return 0
def _ends(s,p,u0,u1,H,b=.5):
    """parts of the upper edge that carry broken rows: not over floors to walk on, thin walls only from one side"""
    n=max(1,round((u1-u0)/b));R=[]
    for i in range(n):
        a,c=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n;m=(a+c)/2;t=_thin(s,p,m,H);k=None if _walk(s,p,m,H) or (t and p.sg<0) else t
        if k is None: continue
        if R and abs(R[-1][1]-a)<1e-6 and R[-1][2]==k: R[-1][1]=c
        else: R.append([a,c,k])
    return R
def fac_ruin(s,p):
    """temple wall: foot of big stones, band, carved frieze with masks, cornice, broken upper rows; niches, slits, ivy"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;t=st.t;w=p.w;near=s.near(p);hi=H-yb;fz=st.fz if st.fz is not None else 1;kp=st.keep if st.keep is not None else .82;cv=1.42 if hi>4.6 else 1.12
    # upper edge
    for u0,u1 in top:
        o0,o1=outer(s,p,u0,-1),outer(s,p,u1,1)
        if st.top=='cope': strip(s,p,u0-(.10 if o0 else 0),u1+(.10 if o1 else 0),H-.24,H+.005,0,.10,'moss',MOS*1.03,skip='k')
        elif near>-1.6:
            for v0,v1,th in _ends(s,p,u0,u1,H):
                if v1-v0<.7: continue
                n=max(1,round((v1-v0)/3.));L=round((v1-v0)/n,1);d_=round(th or .60,2)
                for i in range(n):
                    if r.random()<.92: e=int(r.integers(6));wput(s,p,v0+(v1-v0)*(i+.5)/n,H,('capr',L,e,kp,d_),lambda:capr(L,e,.62,d_,kp,th>0),lm=0)
        else: 
            for a,b in _pieces(r,u0,u1,1.7,.25): h_=.2+.5*r.random();strip(s,p,a,b,H-.02,H+h_,-.5,.03,'moss',t*(.86+.2*r.random()),skip='b',dep=False)
        if fz and hi>3.4 and near>-2.5:
            e0,e1=(.12 if o0 else 0),(.12 if o1 else 0);ms=.10 if near>0 else .16
            for a,b in _pieces(r,u0-e0,u1+e1,2.3,ms*.6): _sol(s,p,max(a,u0),min(b,u1),H-.30) and strip(s,p,a,b,H-.32,H-.02,0,.17+.03*r.random(),'moss',MOS*(.92+.16*r.random()),skip='k' if a>=u0-.01 and b<=u1+.01 else '',c=0)
            for a,b in _pieces(r,u0,u1,2.6,ms): _sol(s,p,a,b,H-cv+.2) and strip(s,p,a,b,H-cv+.16,H-.32,0,.05,'relief',REL*(.92+.12*r.random()),skip='k')
            for a,b in _pieces(r,u0-e0*.8,u1+e1*.8,2.1,ms*.8): _sol(s,p,max(a,u0),min(b,u1),H-cv+.04) and strip(s,p,a,b,H-cv,H-cv+.17,0,.12+.02*r.random(),'moss',MOS*(.92+.16*r.random()),skip='k' if a>=u0-.01 and b<=u1+.01 else '')
        elif st.top!='cope' and hi>2.2 and near>-2.5:
            for a,b in _pieces(r,u0,u1,2.2,.15): strip(s,p,a,b,H-.30,H-.04,0,.10+.03*r.random(),'moss',MOS*(.92+.16*r.random()),skip='k')
    if hi>1.7:
        for u0,u1,a0,a1,_,tp in gr:
            if min(H,tp)-max(a0,a1)>1.5: sloped(s,p,u0-(.09 if outer(s,p,u0,-1) and abs(u0-p.us[0])<1e-6 else 0),u1+(.09 if outer(s,p,u1,1) and abs(u1-p.us[-1])<1e-6 else 0),a0,a1,.52 if hi<5 else .66,.09,'moss',MOS*.93)
    if near<=0: far_ruin(s,p,yb,r,H);return
    marks(s,p)
    if fz and hi>4.4 and w>3.2:
        n=max(1,round(w/6.5));b=w/n
        for i in range(n):
            u=round((p.us[0]+b*(i+.5))*20)/20
            if r.random()<(st.pmask if st.pmask is not None else .62) and s.free(p,u-.8,u+.8,H-cv-.2,H-.05): e=int(r.integers(3));wput(s,p,u,H-cv-.06,('mask',e),lambda:mask(1.55,1.40,e),n=.04,lm=0);p.det.append((u-.85,u+.85,H-cv-.1,H))
    bw=st.bay or 3.;n=max(1,round((w-.5)/bw));bw=(w-.5)/n;lo=H-cv if fz else H-.4
    for i in range(n):
        u=round((p.us[0]+.25+bw*(i+.5))*20)/20;q=r.random();yy=_flat(gr,u,1.9,yb)
        if yy is not None:
            pd,pn,ps,pr=st.pdoor if st.pdoor is not None else .05,st.pn if st.pn is not None else .15,.10,.12
            if q<pd and s.free(p,u-1.05,u+1.05,yy,yy+2.75) and s.frontfree(p,u,yy,1.5) and yy+2.8<H:
                se=int(r.integers(3));dw,dh=1.3,2.25;c=('6a4a30','4a6a5a','7a5a34')[int(r.integers(3))];wput(s,p,u,yy,('door',dw,dh,0,se,1,'moss'),lambda a,b_:door(dw,dh,.22,a,1,0,1,0,1,se,.25,'pwood',b_,'moss'),dw,dh,.22,pt=(hx(c),tuple(np.round(t,3))));p.det.append((u-dw/2-.4,u+dw/2+.4,yy,yy+dh+.4));continue
            if q<pd+pn and yy+3.<lo and s.free(p,u-.85,u+.85,yy+.55,yy+2.75): e=int(r.integers(4));wput(s,p,u,yy+.85,('nich',e),lambda:nich(e,1.,1.42,.42,e%3!=2),1.,1.42,.42);p.det.append((u-.85,u+.85,yy+.55,yy+2.7));continue
            if q<pd+pn+ps and yy+2.8<lo and s.free(p,u-.5,u+.5,yy+.9,yy+2.7): e=int(r.integers(2));wput(s,p,u,yy+1.2,('slitw',e),lambda:slitw(e),.42,1.15,.34);p.det.append((u-.5,u+.5,yy+1.,yy+2.7));continue
            if q<pd+pn+ps+pr and yy+2.7<lo and s.free(p,u-1.,u+1.,yy+.6,yy+2.6): # framed carved field
                a,b,c,d=u-.85,u+.85,yy+.75,yy+2.35;strip(s,p,a,b,c,d,0,.03,'relief',REL,skip='k')
                for x in ((a-.12,a,c-.12,d+.12),(b,b+.12,c-.12,d+.12),(a,b,c-.12,c),(a,b,d,d+.12)): strip(s,p,*x,0,.09,'moss',MOS,skip='k')
                p.det.append((u-1.,u+1.,yy+.55,yy+2.55));continue
        # second floor
        if hi>6.6 and s.free(p,u-1.,u+1.,yb+5.,yb+6.9) and yb+6.9<lo+.2 and r.random()<.7: e=int(r.integers(2));wput(s,p,u,yb+5.25,('balus3',e),lambda:balus3(1.5,1.25,.3),1.5,1.25,.3);p.det.append((u-1.,u+1.,yb+5.,yb+6.8))
        # green: ivy over the edge, moss under the band
        if q>(st.pg if st.pg is not None else .58) and top:
            a=[x for x in top if x[0]<=u-.6 and x[1]>=u+.6]
            if a:
                z=r.random();e=int(r.integers(4))
                if z<.62: h_=(1.8,2.6,3.4)[int(r.integers(3))];h_=min(h_,round(hi*.72,1));wput(s,p,u,H+.06,('ivyw',h_,e),lambda:ivyw(2.3,h_,e),n=.19 if fz else .10,lm=0)
                elif fz: wput(s,p,u,H-.30,('hmos',e),lambda:hmos(1.6,1.0,e),n=.17,lm=0)
                else: wput(s,p,u,H-.02,('hmos',e),lambda:hmos(1.6,1.0,e),n=.10,lm=0)
def far_ruin(s,p,yb,r,H):
    if not s.faces_play(p): return
    n=max(1,int(p.w/4.));bw=p.w/n
    for i in range(n):
        u=p.us[0]+bw*(i+.5);y=yb+1.2+(H-yb>7)*3.4;hh=1.5
        if y+hh+.6>H or r.random()<.35 or not s.free(p,u-.6,u+.6,y-.1,y+hh+.1): continue
        strip(s,p,u-.52,u+.52,y-.12,y+hh+.14,0,.04,'moss',MOS,skip='kb',dep=False);strip(s,p,u-.34,u+.34,y,y+hh,0,.05,'plain',hx('1c1d16'),skip='ktblr',dep=False)
def fac_tab(s,p):
    """side of a step of the pyramid: sloping foot, sunken carved fields between stone bars"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;w=p.w;near=s.near(p)
    for u0,u1 in top:
        o0,o1=outer(s,p,u0,-1),outer(s,p,u1,1);e0,e1=(.15 if o0 else 0),(.15 if o1 else 0)
        for a,b in _pieces(r,u0-e0,u1+e1,2.6,.0): strip(s,p,a,b,H-.26,H+.005,0,.15,'moss',MOS*(.94+.14*r.random()),skip='k' if a>=u0-.01 and b<=u1+.01 else '')
        if H-yb<1.9: continue
        for a,b in _cutp(s,p,_pieces(r,u0,u1,2.4,.05),H-1.18): strip(s,p,a,b,H-.26-.95,H-.26,0,.03,'relief',REL*(.92+.14*r.random()),skip='k')
        for a,b in _cutp(s,p,_pieces(r,u0-e0*.7,u1+e1*.7,2.9,.0),H-1.36,u0,u1): strip(s,p,a,b,H-1.38,H-1.20,0,.12,'moss',MOS*(.92+.14*r.random()),skip='k' if a>=u0-.01 and b<=u1+.01 else '')
        n=max(1,round((u1-u0)/3.4));b=(u1-u0)/n
        for i in range(n+1):
            u=min(max(u0+b*i,u0+.14),u1-.14)
            if s.free(p,u-.14,u+.14,H-1.2,H-.26): strip(s,p,u-.14,u+.14,H-1.20,H-.26,0,.115,'moss',MOS*(.94+.12*r.random()),skip='ktb')
        if near>0:
            for i in range(n):
                u=u0+b*(i+.5)
                if r.random()<.22: e=int(r.integers(2));wput(s,p,u,H-.72,('shield',e),lambda:shield(.42,e),n=.03,lm=0)
                elif r.random()<.30: e=int(r.integers(4));h_=(1.4,2.)[int(r.integers(2))];wput(s,p,u,H+.05,('ivyw',h_,e),lambda:ivyw(2.3,h_,e),n=.17,lm=0)
    for u0,u1,a0,a1,_,tp in gr:
        if min(H,tp)-max(a0,a1)>1.7: talud(s,p,u0,u1,a0,a1,min(.95,H-yb-1.45),.20)
    marks(s,p)
def fac_hut(s,p):
    """wall of sticks and mats between posts"""
    q=_base(s,p)
    if q is None: return
    st,r,H,gr,ov,yb,top=q;w=p.w;n=max(1,round(w/1.7));b=w/n
    for i in range(n+1): u=min(max(p.us[0]+b*i,p.us[0]+.06),p.us[-1]-.06);s.free(p,u-.06,u+.06,yb,H) and strip(s,p,u-.055,u+.055,yb,H,0,.075,'wood',LOG*(.84+.2*r.random()),skip='ktb',dep=False)
    for y in (yb+.55,yb+1.35,yb+2.1):
        for i in range(n):
            u0,u1=p.us[0]+b*i,p.us[0]+b*(i+1)
            if y+.1<H and s.free(p,u0,u1,y-.03,y+.03): strip(s,p,u0,u1,y-.024,y+.024,0,.045,'wood',BAM*(.8+.2*r.random()),skip='k',dep=False)
    marks(s,p)
fac.STY.update(ruin=fac_ruin,tab=fac_tab,hut=fac_hut)
# ---------------------------------------------------------------- kinds
b_=lambda *a:[a]
def _pile(w,s): return [(0,0,w*.40,w*.30,0,.62),(.05,0,w*.22,w*.18,.62,.92)]
add('head',lambda q,s:fhead(s%2),[(0,.05,1.02,1.02,0,2.0),(0,0,.85,.85,2.0,2.55)],0);add('serp',lambda q,s:fserp(s%2),b_(0,0,.72,1.15,0,1.35),0);add('idol',lambda q,s:fidol(s%3,s%2),[(0,.1,.84,.84,0,1.0),(0,.05,.52,.52,1.0,3.1)],0);add('jag',lambda q,s:fjag(s%2),[(0,.08,.82,1.46,0,.60),(0,.05,.45,1.2,.60,1.45)],0)
add('stele',lambda q,s:stele(s%4),[(0,0,.74,.52,0,.25),(0,0,.55,.30,.25,3.)],0);add('altar',lambda q,s:altar(s%2),b_(0,0,1.28,.70,0,.95),0);add('ralt',lambda q,s:ralt(s%2),b_(0,0,1.02,1.02,0,.62),0)
add('col',lambda q,s:colr(3.95,.42,s%4,1),[(0,0,.57,.57,0,.26),(0,0,.40,.40,.26,3.95)],0);add('colL',lambda q,s:colr(4.6,.46,s%4,1),[(0,0,.62,.62,0,.26),(0,0,.44,.44,.26,4.6)],0);add('colB',lambda q,s:colr(1.5,.42,s%4,1,1),[(0,0,.57,.57,0,.26),(0,0,.40,.40,.26,1.5)],0)
add('pil',lambda q,s:pilr(3.95,.80,s%3),[(0,0,.52,.52,0,.34),(0,0,.40,.40,.34,3.95)],0);add('pile',lambda q,s:bpile(2.4,s%4),_pile(2.4,0),0);add('pileL',lambda q,s:bpile(3.4,s%3,20,8),_pile(3.5,0),0);add('pileS',lambda q,s:bpile(1.4,s%4,5,3),[(0,0,.58,.48,0,.58)],0)
add('fbowl',lambda q,s:bowls(1.15,s%2),[(0,0,.44,.44,0,.8),(0,0,.54,.54,.8,1.15)],0);add('fbowl0',lambda q,s:bowls(1.15,s%2,0),[(0,0,.44,.44,0,.8),(0,0,.54,.54,.8,1.15)],0);add('blk1',lambda q,s:_blk1(s%5),b_(0,0,.62,.42,0,.62),0);add('blk2',lambda q,s:_blk2(s%4),[(0,0,.66,.46,0,.66),(.05,0,.52,.40,.66,1.18)],0);add('boul',lambda q,s:rockm(.95,s%4,(1,.74,.9),'rock',hx('c9c6b4'),220),b_(0,0,.78,.70,0,1.15),0);add('boulS',lambda q,s:rockm(.5,s%4,(1,.74,.9),'rock',hx('c9c6b4'),120),b_(0,0,.40,.36,0,.60),0)
# plants
add('kapok',lambda q,s:kapok(s%4),[(0,0,.95,.95,0,1.2),(0,0,.78,.78,1.2,12.)],1);add('jtree',lambda q,s:jtree(s%5),b_(0,0,.20,.20,0,4.),1);add('jtreeS',lambda q,s:jtree(5+s%3,4.4,1.4,'crown'),b_(0,0,.16,.16,0,3.),1);add('bamb',lambda q,s:bambu(s%4),b_(0,0,.58,.58,0,3.2),1);add('bambS',lambda q,s:bambu(4+s%3,4.4,7,.5),b_(0,0,.40,.40,0,2.6),1)
add('fern',lambda q,s:fernp(s%5,1.05),[],1);add('fernS',lambda q,s:fernp(s%4,.72,7),[],1);add('heli',lambda q,s:helip(s%4),[],1);add('bushj',lambda q,s:bushj(s%4,1.),[],1);add('bushJ',lambda q,s:bushj(s%4,1.5,'canop'),[(0,0,.7,.7,0,1.2)],1);add('log',lambda q,s:logt(4.6,.40,s%3),b_(0,0,2.25,.40,0,.80),1);add('root',lambda q,s:rootg(1.6,s%4),[],1);add('gras',lambda q,s:grassj(s%4,1.),[],1);add('lian',lambda q,s:lian((2.4,3.2,4.)[s%3],s%6),[],1)
import kito as KO_
add('banan',lambda q,s:KO_.banan(s%3),b_(0,0,.13,.13,0,1.6),1);add('monst',lambda q,s:KO_.monstp(s%4,1.15),[],1);add('reed',lambda q,s:KO_.reedp(s%3),[],1);add('lily',lambda q,s:KO_.lilyp(s%4),[],1)
# village and camp
add('totem',lambda q,s:totem(s%3),b_(0,.03,.30,.32,0,3.3),1);add('canoe',lambda q,s:canoe(s%3),b_(0,0,.42,2.2,0,.55),1);add('fishr',lambda q,s:fishr(s%3),b_(0,0,1.25,.16,0,1.95),1);add('hamm',lambda q,s:hamm(2.7,s%3),b_(0,0,1.0,.45,-.86,-.55),3);add('cfire',lambda q,s:cfire(s%2),b_(0,0,.58,.58,0,.30),0);add('torchp',lambda q,s:torchp(1.95,s%2),b_(0,0,.05,.05,0,1.9),1)
add('bask',lambda q,s:bask(s%6),b_(0,0,.25,.25,0,.40),1);add('pots',lambda q,s:pots(s%4),b_(.05,.15,.56,.44,0,.60),0);add('pots2',lambda q,s:pots(4+s%3,2),b_(.15,.05,.46,.34,0,.60),0);add('matj',lambda q,s:mats(s%3),[],3);add('tentX',lambda q,s:tentX(2.8,3.8,2.15,s%2,('d2c49c','b8b48a')[s%2]),[(sg*1.36,0,.10,1.9,0,1.1) for sg in (-1,1)]+[(sg*1.0,0,.16,1.9,1.1,1.5) for sg in (-1,1)]+[(0,-1.86,1.4,.08,0,1.6),(0,1.86,.04,.04,0,2.1)],3);add('mapt',lambda q,s:maptab(s%2),b_(0,0,.82,.48,0,.80),1)
add('sieve',lambda q,s:sievej(s%2),b_(0,0,.62,.48,0,1.0),1);add('wbar',lambda q,s:wbar(s%2,(s//2)%2),b_(0,-.05,.38,.62,0,.80),2);add('scafj',lambda q,s:scafj(4.,4.,1.2,s%2),[(x,z,.05,.05,0,4.) for x in (-2.,0,2.) for z in (.12,1.2)]+[(0,.66,2.15,.60,1.88,2.02),(0,.66,2.15,.60,3.88,4.02)],1);add('scafS',lambda q,s:scafj(2.2,2.2,1.1,s%2,1),[(x,z,.05,.05,0,2.2) for x in (-1.1,1.1) for z in (.12,1.1)]+[(0,.6,1.2,.55,2.06,2.22)],1);add('flood',lambda q,s:floodl(s%2),b_(0,0,.10,.10,0,2.5),2);add('digr',lambda q,s:digr(4.,3.,s%3),[],3);add('digrS',lambda q,s:digr(3.,2.,s%3),[],3)
add('rail6',lambda q,s:railv(2.4,.95,s%3),b_(0,0,1.2,.05,0,.95),1);add('rail4',lambda q,s:railv(1.2,.95,s%3),b_(0,0,.6,.05,0,.95),1);add('ringst',lambda q,s:ringst(s%2),b_(0,.6,.14,.52,-.5,.5),0)
def _blk1(s): g=G();blk(g,-.62,.62,-.04,.60,-.42,.42,'moss' if s%3 else 'relief',MOS,.05,s,'b',.03);return mossy(g,1.,.4,.9,s)
def _blk2(s): g=G();blk(g,-.66,.66,-.04,.64,-.46,.46,'moss',MOS,.05,s,'b',.03);q=G();blk(q,-.50,.50,0,.54,-.38,.38,'relief' if s%2 else 'moss',MOS*1.04,.05,s+7,'b',.02);g.join(q,mv(.05,.63,.02,ry=.12*(1 if s%2 else -1)));return mossy(g,1.,.4,.9,s)
place.LK.update(hangj=(bowlamp,0,-.70,(1.,.64,.32)),torch=(torchw,.33,.66,(1.,.62,.28)),flood=(lambda:G(),0,0,(1.,.9,.7)))
