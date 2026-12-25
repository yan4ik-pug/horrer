"""dresses walls: windows, doors, balconies, cornices, plinths; arches of passages; stairs"""
from arch import *
from kit3 import *
import zlib
def H_(*a): return zlib.crc32(repr(a).encode())&0x7fffffff
def strip(s,p,u0,u1,v0,v1,n0,n1,l,t=W,skip='k',c=0.,b=None,dep=True,**k):
    """bar along a panel, lies on its light map"""
    if u1-u0<1e-3 or v1-v0<1e-3: return
    q=chat(p,(u0+u1)/2,(v0+v1)/2);L=G();L.box(u0,u1,v0,v1,n0,n1,l,t,c,skip=skip,uo=(0,0),**k);L.fin();Mx=np.stack([p.R,p.Up,p.Nn,p.O],1);L.C[:]=q[4];L.Q=L.V[:,:2]-[q[0],q[2]];s.g.join(L,Mx)
    if dep: s.charts[q[4]]['dep'].append((u0,u1,v0,v1,n1))
def sloped(s,p,u0,u1,a0,a1,h,n1,l,t=W):
    """plinth whose foot follows the ground from a0 to a1; made at the end, when the doors are known"""
    s.plq.append((p,u0,u1,a0,a1,h,n1,l,t))
def plinths(s):
    """plinths go round the doors and gates"""
    for p,u0,u1,a0,a1,h,n1,l,t in s.plq:
        at=lambda u:a0+(a1-a0)*(u-u0)/max(u1-u0,1e-6);C=[(max(u0,a),min(u1,b)) for a,b,v0,v1 in p.holes if b>u0 and a<u1 and v0<at(min(max((a+b)/2,u0),u1))+h-.08]+[(max(u0,a),min(u1,b)) for a,b in getattr(p,'_pm',[]) if b>u0 and a<u1];U=[(u0,u1)]
        for a,b in C: U=[q for x,z in U for q in ((x,min(z,a)),(max(x,b),z)) if q[1]-q[0]>.03]
        for a,b in U: _sloped(s,p,a,b,at(a),at(b),h,n1,l,t)
    s.plq=[]
def _sloped(s,p,u0,u1,a0,a1,h,n1,l,t=W):
    q=chat(p,(u0+u1)/2,(a0+a1)/2+.1);L=G();e=.05;P=[(u0,a0-.1,n1),(u1,a1-.1,n1),(u1,a1+h-e,n1),(u0,a0+h-e,n1)];L.quad(*P,l,t,uv=[(x[0],x[1]) for x in P],n=(0,0,1));P=[(u0,a0+h-e,n1),(u1,a1+h-e,n1),(u1,a1+h,0),(u0,a0+h,0)];L.quad(*P,l,np.asarray(t)*1.05,uv=[(x[0],x[1]) for x in P])
    for x,a,sg in ((u0,a0,-1),(u1,a1,1)): P=[(x,a-.1,0),(x,a-.1,n1),(x,a+h-e,n1),(x,a+h,0)];L.quad(*P,l,np.asarray(t)*.95,uv=[(z[2],z[1]) for z in P],n=(sg,0,0))
    L.fin();L.C[:]=q[4];L.Q=L.V[:,:2]-[q[0],q[2]];s.g.join(L,np.stack([p.R,p.Up,p.Nn,p.O],1));s.charts[q[4]]['dep'].append((u0,u1,min(a0,a1),max(a0,a1)+h,n1))
def cell(s,P): 
    i=int(np.searchsorted(s.X,P[0])-1);j=int(np.searchsorted(s.Y,P[1])-1);k=int(np.searchsorted(s.Z,P[2])-1);return i,j,k
def solid_at(s,P):
    i,j,k=cell(s,P)
    if not(0<=i<s.nx and 0<=j<s.ny and 0<=k<s.nz): return True
    return bool(s.sol[i,j,k])
def rampy(s,x,z,y=None):
    for q in s.ramps:
        a,b,c,d=q['b']
        if a-1e-6<=x<=c+1e-6 and b-1e-6<=z<=d+1e-6:
            f=(x-a)/(c-a) if q['ax']=='x' else (z-b)/(d-b);r=q['y0']+(q['y1']-q['y0'])*f
            if y is None or abs(r-y)<4: return r
    return None
def ground(s,p):
    """per piece of the width: (u0,u1,foot at u0,foot at u1) where the wall stands on ground; and where it hangs over an opening"""
    G_=[];O_=[]
    for i in range(len(p.us)-1):
        c=np.where(p.m[i])[0]
        if not len(c): continue
        v0=p.vs[c[0]];u0,u1=p.us[i],p.us[i+1];w=s.pt(p,(u0+u1)/2,v0-.02,.03)
        if solid_at(s,w):
            a,b=s.pt(p,u0+.01,v0,.03),s.pt(p,u1-.01,v0,.03);ra,rb=rampy(s,a[0],a[2],v0),rampy(s,b[0],b[2],v0);e=c[0]
            while e+1<p.m.shape[1] and p.m[i,e+1]: e+=1
            G_.append([u0,u1,v0 if ra is None else max(ra,v0),v0 if rb is None else max(rb,v0),v0,p.vs[e+1]])
        else: O_.append((u0,u1,v0))
    M=[]
    for q in G_:
        if M and abs(M[-1][1]-q[0])<1e-6 and abs(M[-1][3]-q[2])<1e-4 and abs(M[-1][3]-M[-1][2])<1e-4 and abs(q[3]-q[2])<1e-4 and abs(M[-1][5]-q[5])<1e-4: M[-1][1]=q[1]
        else: M.append(list(q))
    return M,O_
def runs_top(s,p,H):
    """pieces of the upper edge at the height of the roof"""
    R=[]
    if abs(p.vs[-1]-H)>1e-6: return R
    for i in range(len(p.us)-1):
        if p.m[i,-1]:
            if R and abs(R[-1][1]-p.us[i])<1e-6: R[-1][1]=p.us[i+1]
            else: R.append([p.us[i],p.us[i+1]])
    return R
def hole(s,p,u0,u1,v0,v1,d):
    p.holes.append((u0,u1,v0,v1));q=chat(p,(u0+u1)/2,(v0+v1)/2);s.charts[q[4]]['dep'].append((u0,u1,v0,v1,-d+.05))
def wput(s,p,u,v,key,fn,w=None,h=None,d=0.,n=0.,**k):
    if key[0]=='door' and key[5]==1 and w: p._pm=getattr(p,'_pm',[])+[(u-w/2-.19,u+w/2+.19)]
    if key[0] in('door','doorS','doorR','roll','rollC') and getattr(s,'dor',None):
        import dor
        if dor.take(s,p,u,v,key,w,h,d,k): return
    if w: hole(s,p,u-w/2,u+w/2,v,v+h,d)
    s.put(key,fn,onw(p,u,v,n),lm=(p,u,v) if k.pop('lm',1) else None,**k);s.inst[-1]['wm']=1
def outer(s,p,u,sg):
    """does the wall end with an outer corner there"""
    P=s.pt(p,u+sg*.05,(p.vs[0]+p.vs[-1])/2,-.05);return not solid_at(s,P)
STY={}
def marks(s,p):
    for q in s.fx:
        if q['ax']==p.ax and q['sg']==p.sg and abs(q['at']-p.at)<.02:
            u=(np.array(q['P'])-p.O)@p.R;v=q['P'][1]
            if p.us[0]-.01<=u<=p.us[-1]+.01 and p.vs[0]-.3<=v<=p.vs[-1]+.3 and not q.get('done'): q['done']=1;q['f'](s,p,u,v)
def facade(s,p):
    st=p.s
    if st is None: return
    if st.st in STY: return STY[st.st](s,p)
    if not st.st: marks(s,p);return
    r=np.random.default_rng(H_(round(p.at,2),p.ax,p.sg,round(float(p.O[0]+p.O[2]),2),s.seed_));H=p.H;t=st.t;gr,ov=ground(s,p);w=p.w
    if not gr and not ov: return
    yb=float(np.median([q[2] for q in gr])) if gr else p.vs[0];fh=st.fh or 3.3;acc=st.acc or [TEAL];ac=hx(acc[H_(p.o,s.seed_)%len(acc)]);kc=tuple(np.round(ac,3));wt=tuple(np.round(t,3));top=runs_top(s,p,H)
    hi=H-yb;visible=hi>1.4
    if not visible: return
    # foot
    pl=st.plinth
    if pl:
        for u0,u1,a0,a1,_,tp in gr:
            if min(H,tp)-max(a0,a1)>pl[1]+.5: sloped(s,p,u0-(.06 if outer(s,p,u0,-1) and abs(u0-p.us[0])<1e-6 else 0),u1+(.06 if outer(s,p,u1,1) and abs(u1-p.us[-1])<1e-6 else 0),a0,a1,pl[1],.06,pl[0],pl[2] if len(pl)>2 else W)
    # roof edge
    for u0,u1 in top:
        o0,o1=outer(s,p,u0,-1),outer(s,p,u1,1);e0,e1=(.14 if o0 else 0),(.14 if o1 else 0)
        if st.top=='cornice': strip(s,p,u0-e0*.6,u1+e1*.6,H-.34,H-.16,0,.08,st.tl or 'ashlar',st.tt if st.tt is not None else STO);strip(s,p,u0-e0,u1+e1,H-.16,H+.04,-.28,.14,st.tl or 'ashlar',(st.tt if st.tt is not None else STO)*1.05,skip='')
        elif st.top=='adobe':
            strip(s,p,u0-e0*.3,u1+e1*.3,H-.02,H+.16,-.3,.05,st.l,t*1.06,skip='',c=.05,dep=False);n=max(1,int((u1-u0-.6)/1.05))
            if p.vs[-1]-p.vs[0]>2.4 and s.near(p)>.4:
                for i in range(n): u=u0+(u1-u0)*(i+.5)/n;wput(s,p,u,H-.55,('viga',i%3),lambda i=i:viga(i%3),lm=0,li=1)
        elif st.top=='cren':
            strip(s,p,u0-e0*.6,u1+e1*.6,H-.30,H-.14,0,.08,st.tl or 'ashlar',STO);strip(s,p,u0,u1,H-.02,H+.14,-.3,.03,st.l,t*1.03,skip='',dep=False);n=max(1,round((u1-u0)/1.1));b=(u1-u0)/n
            for i in range(n): u=u0+b*(i+.5);strip(s,p,u-b*.29,u+b*.29,H+.14,H+.46,-.28,.02,st.l,t*1.03,skip='b',dep=False);strip(s,p,u-b*.13,u+b*.13,H+.46,H+.66,-.26,.0,st.l,t*1.06,skip='b',dep=False)
        else: strip(s,p,u0-e0*.5,u1+e1*.5,H-.06,H+.08,-.26,.07,st.tl or 'ashlar',STO*1.02,skip='')
    if s.near(p)<=0: far_windows(s,p,yb,fh,r,H);return
    # floors
    nf=max(1,int((H-yb+.35)/fh));bw=st.bay or 3.1;n=max(1,round((w-.5)/bw));bw=(w-.5)/n;ww,wh=(st.win or (1.,1.4));kinds=st.kinds or ['shut','shut','grille','closed'];rowk={}
    for k in range(1,nf):
        y=yb+k*fh-.12
        if st.band and H-y>1.2:
            for i in range(len(p.us)-1):
                if s.free(p,p.us[i],p.us[i+1],y,y+.16): strip(s,p,p.us[i],p.us[i+1],y,y+.16,0,.055,st.tl or 'ashlar',STO)
    # marks set by hand on this wall
    for q in s.fx:
        if q['ax']==p.ax and q['sg']==p.sg and abs(q['at']-p.at)<.02:
            u=(np.array(q['P'])-p.O)@p.R;v=q['P'][1]
            if p.us[0]-.01<=u<=p.us[-1]+.01 and p.vs[0]-.3<=v<=p.vs[-1]+.3 and not q.get('done'): q['done']=1;q['f'](s,p,u,v)
    for k in range(nf):
        y0=yb+k*fh;kind=kinds[r.integers(len(kinds))]
        for i in range(n):
            u=p.us[0]+.25+bw*(i+.5);u=round(u*20)/20;q=r.random()
            if k==0:
                foot=[g for g in gr if g[0]-1e-6<=u-1.0 and g[1]+1e-6>=u+1.0]
                yy=foot[0][2] if foot else yb
                if foot and abs(foot[0][2]-foot[0][3])<1e-4 and q<(st.pdoor if st.pdoor is not None else .24):
                    a=r.random()<(st.parch if st.parch is not None else .4);dw,dh,ri=(1.5,2.85,.65) if a else (1.45,2.3,0)
                    if s.free(p,u-dw/2-.3,u+dw/2+.3,yy,yy+dh+.35) and s.frontfree(p,u,yy,dw):
                        se=int(r.integers(3));sn=1 if r.random()<.75 else 2;wput(s,p,u,yy,('door',dw,dh,ri,se,sn,st.l),lambda a,b:door(dw,dh,.22,a,2 if se else 1,ri,sn,1,1,se,.25,'pwood',b,st.l),dw,dh,.22,pt=(ac,t));p.det.append((u-dw/2-.4,u+dw/2+.4,yy,yy+dh+.4))
                        if r.random()<.45 and s.free(p,u+dw/2+.35,u+dw/2+.6,yy+1.9,yy+2.6): wput(s,p,u+dw/2+.48,yy+2.35,('lantern',),lantern,lm=0,li=1)
                        elif not a and r.random()<.35 and H-yy>dh+1.2: aw=int(r.integers(4));wput(s,p,u,yy+dh+.62,('awn',aw,2.2),lambda:awning(2.2,1.1,.42,('b5452f','2f6f7a','c08a2e','5a7a4a')[aw],seed=aw),lm=0)
                        continue
                elif foot and st.shop and q<.24+st.shop:
                    if s.free(p,u-1.45,u+1.45,yy,yy+3.0) and s.frontfree(p,u,yy,2.4) and abs(foot[0][2]-foot[0][3])<1e-4:
                        c=('7d8a86','8a7a5a','5f7a86')[r.integers(3)];wput(s,p,u,yy+.02,('roll',c),lambda:roller(2.4,2.4,.14,c),2.4,2.4,.14);p.det.append((u-1.45,u+1.45,yy,yy+3.05));g_=('s_tea','s_bread','s_carp')[r.integers(3)]
                        if r.random()<.7: wput(s,p,u,yy+2.78,('sign',g_),lambda:sign(g_),lm=0)
                        else: aw=int(r.integers(4));wput(s,p,u,yy+2.95,('awn',aw,2.8),lambda:awning(2.8,1.4,.5,('b5452f','2f6f7a','c08a2e','5a7a4a')[aw],seed=aw),lm=0)
                        continue
                hw=.9;hh=1.05;y=yy+1.35
                if q>.34 and q<.34+(st.pwin0 if st.pwin0 is not None else .34) and y+hh+.45<H and s.free(p,u-hw/2-.3,u+hw/2+.3,y-.15,y+hh+.35):
                    ln='stone' if st.lint=='stone' else 'wood';se=int(r.integers(3));gk=2 if r.random()<.4 else 1;wput(s,p,u,y,('wg',hw,hh,ln,se%2,gk),lambda a,b:win(hw,hh,.17,a,0,gk,1,ln,seed=se%2),hw,hh,.17,pt=(ac,t));p.det.append((u-hw/2-.3,u+hw/2+.3,y-.15,y+hh+.35));continue
                if q>.70 and s.free(p,u-.8,u+.8,yy+.9,yy+2.4):
                    z=r.random()
                    if z<.35: e=1 if z<.17 else 2;pv=yy+1.25;s.decal(p,u,pv,.72,.96,'post%d'%e,r);p.det.append((u-.5,u+.5,pv,pv+1.))
                    elif z<.6 and not st.st=='stone': wput(s,p,u,yy+1.1,('ebox',),ebox,lm=0,li=1);p.det.append((u-.3,u+.3,yy+1,yy+3.3))
                    elif z<.75: s.decal(p,u,yy+.9,1.7,1.35,'stain',r)
            else:
                y=y0+.95 if st.sill is None else y0+st.sill;h_=wh
                if y+h_+.35>H-.2: h_=H-.2-.35-y
                h_=wh if h_>wh-.05 else 1.1 if h_>1.1 else .8 if h_>.8 else 0
                if h_<.8: continue
                need=1.0 if kind=='shut' else .35
                if q<(st.bal if st.bal is not None else .14) and w>3 and y0+2.55<H-.2 and s.free(p,u-1.35,u+1.35,y0-.55,y0+2.5) and y0-yb>2.9 and s.frontfree(p,u,y0+.5,2.6,1.4):
                    wd=int(r.random()<.35);se=int(r.integers(3));dw,dh=1.2,2.15;wput(s,p,u,y0,('doorb',dw,dh,se%2,st.l),lambda a,b:door(dw,dh,.2,a,2,0,0,0,0,se%2,0,'pwood',b,st.l),dw,dh,.2,pt=(ac,t));wput(s,p,u,y0,('balc',se%2,wd),lambda a,b:balcony(2.6,1.,a,se%2,wd),lm=0,pt=(ac,t));p.det.append((u-1.4,u+1.4,y0-.6,y0+2.4));continue
                if q>.95-(st.ori or 0) and s.free(p,u-1.1,u+1.1,y0+.1,y0+3.) and y0+3.<H and y0-yb>2.9 and s.frontfree(p,u,y0+.5,2.,1.): se=int(r.integers(2));wput(s,p,u,y0+.45,('ori',se),lambda:oriel(2.,2.1,.8,BROWN,se),lm=0);p.det.append((u-1.1,u+1.1,y0,y0+3.));continue
                if q>(st.pwin if st.pwin is not None else .86): continue
                if not s.free(p,u-ww/2-need*.55,u+ww/2+need*.55,y-.15,y+h_+.25): continue
                se=int(r.integers(4));kk=kind if r.random()<.72 else ['shut','closed','grille','plain'][r.integers(4)];ln='stone' if st.lint=='stone' else 'wood';sh=dict(shut=1,closed=2,grille=0,plain=0)[kk];gk=1 if kk=='grille' else 0;hk=round(h_,2);wput(s,p,u,y,('win',ww,hk,sh,gk,ln,se%2),lambda a,b:win(ww,hk,.17,a,sh,gk,1,ln,seed=se%2),ww,hk,.17,pt=(ac,t));p.det.append((u-ww/2-need*.5,u+ww/2+need*.5,y-.1,y+h_+.2))
                if r.random()<.13 and s.free(p,u+.75,u+1.75,y-.55,y+.25) and st.st!='stone': wput(s,p,u+1.2,y-.1,('ac',),lambda:old('ac'),n=.4,lm=0);p.det.append((u+.7,u+1.75,y-.6,y+.3))
    if w>4 and r.random()<.5 and hi>4 and st.st!='stone':
        u=p.us[0]+.35 if r.random()<.5 else p.us[-1]-.35;f=[g for g in gr if g[0]<=u<=g[1]]
        if f and H-f[0][2]>2.6 and s.free(p,u-.12,u+.12,f[0][2]+.1,H-.4): hh=float(round(H-.45-f[0][2]));wput(s,p,u,f[0][2]+.12,('pipe',hh),lambda:pipe(hh),lm=0)
def far_windows(s,p,yb,fh,r,H):
    """plain dark windows for houses that are never close"""
    n=max(1,int(p.w/2.8));bw=p.w/n;fcol=(hx('8a6a4c'),hx('c9b48c'),hx('5f7f86'))[r.integers(3)]
    if not s.faces_play(p): return
    for k in range(0,int((H-yb)/fh)+1):
        for i in range(n):
            u=p.us[0]+bw*(i+.5);y=yb+k*fh+1.;hh=1.25
            if y+hh+.4>H or r.random()<.25 or not s.free(p,u-.6,u+.6,y-.1,y+hh+.1): continue
            strip(s,p,u-.56,u+.56,y-.12,y+hh+.12,0,.02,'plain',fcol,skip='ktblr',dep=False);strip(s,p,u-.45,u+.45,y,y+hh,0,.04,'plain',GLS*(1.+.5*r.random()),skip='ktblr',dep=False)
def frontfree(s,p,u,y,w,d=.9):
    """nothing solid in front of a door or balcony"""
    for a in (-w/2+.1,0,w/2-.1):
        for q in (.1,d):
            for h in (.5,1.6):
                if solid_at(s,s.pt(p,u+a,y+h,q)): return False
    return True
def decal(s,p,u,v,w,h,k,r=None,t=W,n=.012,rot=0.):
    """picture on a wall or on the floor, cut out by its alpha"""
    if k=='stain': return
    uv=atl(k);c,q=math.cos(rot),math.sin(rot);P=[(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)];P=[(u+a*c-(b-h/2)*q,v+h/2+a*q+(b-h/2)*c) for a,b in P];z=chat(p,u,v+h/2);s.g.add([s.pt(p,a,b,n) for a,b in P],np.tile(p.Nn,(4,1)),uv,[(0,1,2),(0,2,3)],'atl',t,k=2.,c=z[4],q=[(a-z[0],b-z[2]) for a,b in P])
def arches(s):
    """round tops of passages, frames, beams"""
    for q in s.arches:
        x0,z0,x1,z1=q['b'];y,h,ri=q['y'],q['h'],q['rise'];xc,zc=(x0+x1)/2,(z0+z1)/2;k=q['k'];inair=lambda P:not solid_at(s,P);az=inair((xc,y+.6,z0-.03)) and inair((xc,y+.6,z1+.03)) if 'ax' not in k else k['ax']=='z'
        w,th=(x1-x0,z1-z0) if az else (z1-z0,x1-x0);E=[(2,-1,z0),(2,1,z1)] if az else [(0,-1,x0),(0,1,x1)];pt=k.get('pt',.25);hd=h-ri;sp0=None
        if k.get('hs'): _hs(s,q,E,w,th,xc,zc,y,h,k,az);continue
        for e,(ax,sg,at) in enumerate(E):
            for p in s.panels:
                if p.kind!='w' or p.ax!=ax or p.sg!=sg or abs(p.at-at)>.01: continue
                u=(np.array([xc,0,zc])-p.O)@p.R
                if not(p.us[0]-.01<=u-w/2 and u+w/2<=p.us[-1]+.01 and p.vs[0]-.01<=y+h and p.vs[-1]>=y+h-.01): continue
                sp=p.s;sp0=sp;wt=tuple(np.round(sp.t,3))
                if ri: s.put(('span',w,hd,ri,pt,sp.l),lambda a,b:_sp(w,hd,ri,h,pt,sp.l,a),onw(p,u,y),lm=(p,u,y),pt=(sp.t,W))
                fr=k.get('fr',1);fr=fr[e] if isinstance(fr,(tuple,list)) else fr
                if fr==1: s.put(('vous',w,hd,ri,pt,k.get('fl_','ashlar')),lambda:_vo(w,hd,ri,pt,k.get('fl_','ashlar')),onw(p,u,y),lm=(p,u,y));p.det.append((u-w/2-.4,u+w/2+.4,y,y+h+.45));_dp(s,p,u,w,y,h,.05)
                elif fr==3: s.put(('fst',w,h),lambda:_fst(w,h),onw(p,u,y),lm=(p,u,y));p.det.append((u-w/2-.3,u+w/2+.3,y,y+h+.4))
                elif fr==4: import dorr;s.put(('fcR',w,h,ri,pt,p._t4 if 0 else 1),lambda:dorr.faceR(w,h,ri,pt),onw(p,u,y),lm=(p,u,y));p.det.append((u-w/2-.3,u+w/2+.3,y,y+h+.35));p._pm=getattr(p,'_pm',[])+[(u-w/2-.28,u+w/2+.28)]
                elif fr==5: import dorr;s.put(('fcR',w,h,ri,pt,0),lambda:dorr.faceR(w,h,ri,pt,0),onw(p,u,y),lm=(p,u,y));p.det.append((u-w/2-.3,u+w/2+.3,y,y+h+.25));p._pm=getattr(p,'_pm',[])+[(u-w/2-.28,u+w/2+.28)]
                elif fr==6: import kitu as KU;e_=int(k.get('sd',round(xc*3+zc*5)))%3;s.put(('corbf',w,h,e_,k.get('rel',1)),lambda:KU.corbf(w,h,.10,e_,k.get('rel',1)),onw(p,u,y),lm=(p,u,y));p.det.append((u-w/2-.5,u+w/2+.5,y,y+h+.62));q['corb']=1
                elif fr==2: s.put(('beam',w),lambda:_be(w),onw(p,u,y+h),lm=(p,u,y+h));p.det.append((u-w/2-.4,u+w/2+.4,y,y+h+.4))
                else: p.det.append((u-w/2-.2,u+w/2+.2,y,y+h+.2))
                break
        if q.get('corb') and h>2.4 and k.get('cv',1): import kitu as KU;s.put(('corbs',w,h,round(th,2)),lambda:KU.corbs(w,h,th),mv(xc,y,zc,ry=0 if az else math.pi/2))
        if ri:
            sp=sp0 or s.specs[0];g=G();n=12;xx,yy=arcpts(w,hd,ri,n,pt);m=max(2,int(th/1.0)+1);Z=np.linspace(-th/2,th/2,m);P=np.array([[(a,b,z) for a,b in zip(xx,yy)] for z in Z]);l=k.get('il',sp.l);g.sheet(P,l,k.get('it',sp.t));M_=mv(xc,y,zc,ry=0 if az else math.pi/2);s.put(('intr',round(xc,2),round(zc,2),y),lambda:g,M_)
def _hs(s,q,E,w,th,xc,zc,y,h,k,az):
    """horseshoe arch of a passage: corners, ring, frame, columns"""
    import kitoa as K
    lob=k.get('lob',0);sp0=None;rich=k.get('rich',0);rich=rich if isinstance(rich,(tuple,list)) else (rich,rich);sd=int(k.get('sd',0));b=.17 if w<2.6 else .26 if w<3.6 else .34
    for e,(ax,sg,at) in enumerate(E):
        for p in s.panels:
            if p.kind!='w' or p.ax!=ax or p.sg!=sg or abs(p.at-at)>.01: continue
            u=(np.array([xc,0,zc])-p.O)@p.R
            if not(p.us[0]-.01<=u-w/2 and u+w/2<=p.us[-1]+.01 and p.vs[0]-.01<=y+h and p.vs[-1]>=y+h-.01): continue
            sp=p.s;sp0=sp;R_=rich[e];s.put(('hspan',w,h,lob,sp.l),lambda a,b:K.hspn(w,h,sp.l,a,lob),onw(p,u,y),lm=(p,u,y),pt=(sp.t,W));s.put(('hfrm',w,h,R_,lob,sd%2),lambda:K.hsfrm(w,h,R_,lob,sd),onw(p,u,y),lm=(p,u,y));x=w/2+b+(.42 if R_ else .06);p.det.append((u-x,u+x,y,y+h+b+(.45 if R_ else .08)));_dp(s,p,u,w,y,h,.05);break
    if sp0 is None: sp0=s.specs[0]
    l,t=k.get('il',sp0.l),k.get('it',sp0.t);col=k.get('col',1 if w>=2.6 else 0);M_=mv(xc,y,zc,ry=0 if az else math.pi/2);s.put(('hjmb',w,h,round(th,2),l,lob,col,tuple(np.round(np.asarray(hx(t),float),3))),lambda:K.hsjmb(w,h,th,l,t,lob,col),M_)
    if col:
        for sg in (-1,1): d=sg*(w/2-.16);s.col.append(dict(x=xc+(d if az else 0),z=zc+(0 if az else d),hx=.16 if az else th/2,hz=th/2 if az else .16,a=0.,y0=y,y1=y+h-.6,m=0,f=3))
def _dp(s,p,u,w,y,h,d):
    q=chat(p,u,y+h);s.charts[q[4]]['dep']+=[(u-w/2-.28,u-w/2,y,y+h+.2,d),(u+w/2,u+w/2+.28,y,y+h+.2,d),(u-w/2,u+w/2,y+h,y+h+.26,d)]
def _sp(w,hd,ri,h,pt,l,t): g=G();spandrel(g,w,hd,ri,h,0,l,t,12,pt);return g
def _vo(w,hd,ri,pt,l):
    g=G()
    if ri: voussoir(g,w,hd,ri,0,.055,.26,max(9,int(w*4)|1),pt,l,STO,hd,seed=int(w*10))
    else: voussoir(g,w,hd,0,0,.05,.2,1,0,l,STO,hd,seed=int(w*10));g.box(-w/2-.26,w/2+.26,hd,hd+.24,-.02,.07,l,STO,.014,skip='k')
    return g
def _fst(w,h):
    """steel angles and a concrete beam round an opening"""
    g=G();c=hx('8a8f8c');g.box(-w/2-.22,w/2+.22,h,h+.28,-.03,.03,'conc',hx('c9c6bd'),skip='k')
    for x in (-w/2,w/2): e=1 if x>0 else -1;g.box(min(x-e*.012,x+e*.10),max(x-e*.012,x+e*.10),0,h,-.02,.016,'metal',c,skip='ktb');g.box(min(x-e*.012,x+e*.012),max(x-e*.012,x+e*.012),0,h,-.14,.016,'metal',c*.9,skip='ktb')
    g.box(-w/2,w/2,h-.014,h+.10,-.02,.016,'metal',c,skip='k');return g
def _be(w): g=G();g.box(-w/2-.28,w/2+.28,-.02,.24,-.05,.06,'wood',WDK*1.2,.015,skip='k');return g
def ramps(s):
    for q in s.ramps:
        x0,z0,x1,z1=q['b'];ya,yb=q['y0'],q['y1'];f=q['f'];k=q['k'];L=(x1-x0) if q['ax']=='x' else (z1-z0);wd=(z1-z0) if q['ax']=='x' else (x1-x0);n=q['steps'] and max(2,round(abs(yb-ya)/.175));p=Panel();sl=math.hypot(L,yb-ya)
        # plane of the light map: u across, v up the slope from the low coordinate
        if q['ax']=='x': A=np.array([x0,ya,z0]);R=np.array([0,0,1.]);U=np.array([L,yb-ya,0])/sl
        else: A=np.array([x1,ya,z0]);R=np.array([-1.,0,0]);U=np.array([0,yb-ya,L])/sl
        N=np.cross(R,U);
        if N[1]<0: A=A+R*wd;R=-R;N=-N
        p.O=A;p.R=R;p.Up=U;p.Nn=N;p.us=np.array([0,wd]);p.vs=np.array([0,sl]);p.kind='f';p.at=ya;p.s=f;p.m=np.ones((1,1),bool);p.ch=[(0,wd,0,sl,chart(s,p,0,wd,0,sl,1.))];c=p.ch[0][4];p.holes=[];p.det=[];q['p']=p
        if n: s.charts[c]['dep'].append((-1,wd+1,-1,sl+1,.05))
        m=max(1,int(wd/2.));us=np.linspace(0,wd,m+1);H=np.array([U[0],0,U[2]]);H/=np.linalg.norm(H)
        def add(P,nn,vs,uv): s.g.add(P,np.tile(nn,(4,1)),uv,[(0,1,2),(0,2,3)],f.l,f.t,b=f.b if f.b else 255,m=1. if f.b else 0.,c=c,q=[(a,b) for a,b in vs])
        if not n:
            k_=max(1,int(sl/3));v=np.linspace(0,sl,k_+1)
            for i in range(m):
                for j in range(k_): Q=[(us[i],v[j]),(us[i+1],v[j]),(us[i+1],v[j+1]),(us[i],v[j+1])];P=np.array([A+R*a+U*b for a,b in Q]);add(P,N,Q,wuv(P,(0,1,0)))
        else:
            up=yb>ya;st=abs(yb-ya)/n;run=L/n;Lo,Hi=(0,1) if up else (1,0)
            for j in range(n):
                # tread j counted from the low end
                a0,a1=(j*run,(j+1)*run) if up else (L-(j+1)*run,L-j*run);y=min(ya,yb)+(j+1)*st;ed=.02
                for i in range(m):
                    Q=[(us[i],a0),(us[i+1],a0),(us[i+1],a1),(us[i],a1)];P=np.array([[*(A+R*a+H*b)] for a,b in Q]);P[:,1]=y;add(P,(0,1.,0),[(a,b/L*sl) for a,b in Q],wuv(P,(0,1,0))+(0,j*.37))
                    e=a0 if up else a1;P=np.array([A+R*us[i]+H*e,A+R*us[i+1]+H*e,A+R*us[i+1]+H*e,A+R*us[i]+H*e]);P[:2,1]=y-st;P[2:,1]=y;nn=-H if up else H;uv=np.stack([[us[i],us[i+1],us[i+1],us[i]],P[:,1]+j*.11],1);s.g.add(P,np.tile(nn,(4,1)),uv,[(0,1,2),(0,2,3)],f.l,f.t*.92,c=c,q=[(a,e/L*sl) for a in (us[i],us[i+1],us[i+1],us[i])])
        # open sides
        sd=q['side'] or f
        if sd is not None:
            lo=min(ya,yb) if k.get('bot') is None else k['bot'];N_=n or 6
            for u,nn in ((0,-R),(wd,R)):
                W0=A+R*u
                for j in range(N_):
                    a0,a1=j*L/N_,(j+1)*L/N_;ym=ya+(yb-ya)*(a0+a1)/2/L
                    if ym-lo<.02 or all(solid_at(s,[*(W0+nn*.05+H*(a0+a1)/2)[[0]],lo+(ym-lo)*t,(W0+nn*.05+H*(a0+a1)/2)[2]]) for t in (.15,.5,.9)): continue
                    if n: y=(min(ya,yb)+((j+1) if yb>ya else (n-j))*abs(yb-ya)/n);h0=h1=y
                    else: h0,h1=ya+(yb-ya)*a0/L,ya+(yb-ya)*a1/L
                    P=np.array([W0+H*a0,W0+H*a1,W0+H*a1,W0+H*a0]);P[0,1]=P[1,1]=lo;P[2,1]=h1;P[3,1]=h0;uv=np.stack([[a0,a1,a1,a0],P[:,1]],1);s.g.add(P,np.tile(nn,(4,1)),uv,[(0,1,2),(0,2,3)],sd.l,sd.t)
def vault(s,x0,z0,x1,z1,y,rise,ax,l='brick',t=W,pt=.1,seg=1.4):
    """round ceiling of a tunnel"""
    w,L=(x1-x0,z1-z0) if ax=='z' else (z1-z0,x1-x0);g=G();xx,yy=arcpts(w,0,rise,10,pt);m=max(2,int(L/seg)+1);Z=np.linspace(-L/2,L/2,m);P=np.array([[(a,b,z) for a,b in zip(xx,yy)] for z in Z]);g.sheet(P,l,t);s.put(('vault',x0,z0,y),lambda:g,mv((x0+x1)/2,y,(z0+z1)/2,ry=0 if ax=='z' else math.pi/2))
def _over(s,p,a,b,m,ax):
    """parts of a beam that carry a ceiling; over an open shaft bare beams stay, over stairs there are none"""
    X,Y=(p.us,p.vs) if ax=='x' else (p.vs,p.us);j=min(max(np.searchsorted(Y,m)-1,0),len(Y)-2);o=[]
    for i in range(len(X)-1):
        lo,hi=max(X[i],a),min(X[i+1],b)
        if hi-lo<1e-6: continue
        ok=bool(p.m[i,j] if ax=='x' else p.m[j,i])
        if not ok: x,_,z=s.pt(p,*(((lo+hi)/2,m) if ax=='x' else (m,(lo+hi)/2)),0);ok=any(q['a'] and q['tag']=='shaft' and q['b'][0]<x<q['b'][2] and q['b'][1]<z<q['b'][3] for q in s.ops)
        if ok:
            if o and abs(o[-1][1]-lo)<1e-6: o[-1][1]=hi
            else: o.append([lo,hi])
    return o
def beams(s,p,step=.8,l='wood',t=WDK*1.1,h=.16,w=.15,ax='x'):
    a,b=p.us[0],p.us[-1];c,d=p.vs[0],p.vs[-1]
    if ax=='x':
        n=max(1,int((d-c)/step))
        for i in range(n):
            v=c+(d-c)*(i+.5)/n
            for a_,b_ in _over(s,p,a,b,v,'x'): strip(s,p,a_,b_,v-w/2,v+w/2,0,h,l,t,skip='k'+('l' if a_<=a+1e-6 else '')+('r' if b_>=b-1e-6 else ''),grain='x')
    else:
        n=max(1,int((b-a)/step))
        for i in range(n):
            u=a+(b-a)*(i+.5)/n
            for c_,d_ in _over(s,p,c,d,u,'y'): strip(s,p,u-w/2,u+w/2,c_,d_,0,h,l,t,skip='k'+('b' if c_<=c+1e-6 else '')+('t' if d_>=d-1e-6 else ''),grain='y')
def bands(s,p):
    """lower part of the walls of a room painted in another colour, a line on top"""
    h,c,c2=p.s.bands
    for u0,u1,a0,a1,v0,tp in ground(s,p)[0]:
        if abs(a0-a1)>1e-3 or u1-u0<.05: continue
        y=min(a0+h,tp);U=[(u0,u1)]
        for a,b in getattr(p,'_bn',[]): U=[q for x,z in U for q in ((x,min(z,a)),(max(x,b),z)) if q[1]-q[0]>.02]
        for u0,u1 in U:
            if y-a0>.2: strip(s,p,u0,u1,a0,y,0,.006,p.s.bl or p.s.l,hx(c),skip='klrb',dep=False)
            if a0+h+.05<=tp: strip(s,p,u0,u1,a0+h,a0+h+.045,0,.008,'plain',hx(c2),skip='klr',dep=False)
def dress(s,seed=1):
    s.seed_=seed;s.wq=[];s.plq=[];s.alloc()
    for p in s.panels:
        if p.s is None: continue
        p.nr=s.near(p)
    arches(s)
    for p in s.panels:
        if p.kind=='w' and p.open and p.s is not None: facade(s,p)
        elif p.kind=='c' and p.s is not None and p.s.beam: beams(s,p,ax=p.s.beam)
        elif p.kind=='w' and not p.open:
            for q in s.fx:
                if q['ax']==p.ax and q['sg']==p.sg and abs(q['at']-p.at)<.02:
                    u=(np.array(q['P'])-p.O)@p.R;v=q['P'][1]
                    if p.us[0]-.01<=u<=p.us[-1]+.01 and p.vs[0]-.3<=v<=p.vs[-1]+.3 and not q.get('done'): q['done']=1;q['f'](s,p,u,v)
            if p.s is not None and p.s.st=='inn': STY['inn'](s,p)
    for p in s.panels:
        if p.kind=='w' and not p.open and p.s is not None and p.s.bands: bands(s,p)
    plinths(s);ramps(s)
    for p in s.panels: s.emit(p)
    s.flush();libsave()
def fix(s,x,z,y,side,f):
    """thing put on a wall by hand: side = where the wall looks: 'n' (-z) 's' (+z) 'e' (+x) 'w' (-x)"""
    ax,sg={'n':(2,-1),'s':(2,1),'e':(0,1),'w':(0,-1)}[side];s.fx.append(dict(ax=ax,sg=sg,at=z if ax==2 else x,P=(x,y,z),f=f))
def faces_play(s,p):
    """can the wall be seen from the ground of the game at all"""
    for q in s.play:
        for x in (q['b'][0],q['b'][2]):
            for z in (q['b'][1],q['b'][3]):
                if (np.array([x,0,z])-p.O)@p.Nn>1.: return True
    return False
Map.faces_play=faces_play;Map.fx=None
_i=Map.__init__
def _init(s,*a,**k): _i(s,*a,**k);s.fx=[]
Map.__init__=_init;Map.near=lambda s,p:1
for k_,f_ in dict(strip=strip,facade=facade,decal=decal,frontfree=frontfree,dress=dress,vault=vault,fix=fix,solid_at=solid_at,wput=wput).items(): setattr(Map,k_,f_)
