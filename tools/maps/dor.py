"""doors that open: which doors of a map get leaves on hinges, closets behind the doors of the facades, their light and visibility"""
import numpy as np,math,os
from dorm import *
from dorg import *
from dorr import lfR,frR,ris
import arch,fac
from arch import Map,onw,lib2,lib_
from fac import hole,solid_at,H_
FRD=1.95 # free place in front of a door
KEYS=('door','doorS','doorR','roll','rollC')
# look of the closets of a map: (floor, tint, wall, lower tint, upper tint, height of the lower part), kinds of things inside
CLO=dict(ind=dict(st=('conc','a4a49c','plaster','8a9a94','d8d8ce',1.25),fill=('shelfm','board','valves','shelfm')),mil=dict(st=('conc','a0a49e','plaster','7f8f78','d6d8cc',1.25),fill=('shelfm','board','valves','shelfm')),old=dict(st=('pave','cdbfa4','plaster','b99a72','e2cfa8',.95),fill=('shelfw','jars','sacks','crates')),oas=dict(st=('terra','d8b090','plaster','c8a88a','ece0cc',.95),fill=('shelfw','jars','sacks','crates')))
def begin(M,name,DOORS=None):
    """called before the walls are dressed: from now on decorative doors become real ones"""
    f=name+'_rc.npz';M.dor=dict(L=[],cl=[],box=[],rc=dict(np.load(f)) if os.path.exists(f) else None,cand=[],cn=[],name=name,log=[],fr=[],fr2=[],mv=[])
    for i in DOORS or {}:
        b=M.arches[i]['b'];y=M.arches[i]['y'];w,d=b[2]-b[0],b[3]-b[1];az=not solid_at(M,((b[0]+b[2])/2,y+.6,b[1]-.03)) and not solid_at(M,((b[0]+b[2])/2,y+.6,b[3]+.03));
        for e,k in ((1.05,'fr'),(FRD,'fr2')): M.dor[k].append((b[0]+.05,b[2]-.05,b[1]-e,b[3]+e,y) if az else (b[0]-e,b[2]+e,b[1]+.05,b[3]-.05,y))
    return M
def reach(M,x,z,y,R=4.4,n=None):
    """does anybody come there (by the ways of the last run); n = (nx,nz): only places on this side of the wall count"""
    N=M.dor['rc']
    if N is None: return True
    ok,H,st=N['ok'],N['H'],float(N['st']);i=int((x-N['x0'])/st);j=int((z-N['z0'])/st);k=int(R/st)+1
    for a in range(-k,k+1):
        for c in range(-k,k+1):
            if 0<=i+a<ok.shape[0] and 0<=j+c<ok.shape[1] and math.hypot((i+a+.5)*st+N['x0']-x,(j+c+.5)*st+N['z0']-z)<=R and (n is None or ((i+a+.5)*st+N['x0']-x)*n[0]+((j+c+.5)*st+N['z0']-z)*n[1]>-.65):
                for l in range(ok.shape[2]):
                    if ok[i+a,j+c,l] and abs(H[i+a,j+c,l]-y)<.5: return True
    return False
_ACC={}
def check(M,N):
    """ways are known now: were the doors chosen right? else the map is made once more"""
    old=M.dor['rc'];ch=False;nm=M.dor['name'];N=dict(N,ok=N['ok']|_ACC[nm]) if nm in _ACC and _ACC[nm].shape==N['ok'].shape else N;_ACC[nm]=N['ok']
    if old is None: ch=True
    else:
        a=[reach(M,*q,n=w) for q,w in zip(M.dor['cand'],M.dor['cn'])];M.dor['rc']=dict(H=N['H'],ok=N['ok'],x0=N['x0'],z0=N['z0'],st=N['st']);b=[reach(M,*q,n=w) for q,w in zip(M.dor['cand'],M.dor['cn'])];ch=a!=b;M.dor['rc']=None
    np.savez_compressed(M.dor['name']+'_rc.npz',H=N['H'].astype(np.float32),ok=N['ok'],x0=N['x0'],z0=N['z0'],st=N['st'],cand=np.array(M.dor['cand'],float).reshape(-1,3));return ch
def cells_(M,b,e=(0,0,0,0,0,0)):
    """cells of the grid that touch the box (x0,x1,y0,y1,z0,z1)"""
    f=lambda A,a,c:slice(max(0,int(np.searchsorted(A,a+1e-4,side='right'))-1),min(len(A)-1,int(np.searchsorted(A,c-1e-4,side='left'))));return f(M.X,b[0]-e[0],b[1]+e[1]),f(M.Y,b[2]-e[2],b[3]+e[3]),f(M.Z,b[4]-e[4],b[5]+e[5])
def wbox(O,X,N,x0,x1,y0,y1,z0,z1):
    """box of a door's own axes -> box of the world"""
    P=np.array([O+X*a+N*c for a in (x0,x1) for c in (z0,z1)]);return (P[:,0].min(),P[:,0].max(),O[1]+y0,O[1]+y1,P[:,2].min(),P[:,2].max())
def solidbox(M,O,X,N,w,m,D,d,H,g=.28):
    """is there a lump of wall big enough for a closet, with its own walls left round it"""
    b=wbox(O,X,N,-w/2-m-g,w/2+m+g,0,H+.2,-d-D-g,-.02)
    if b[0]<M.X[0] or b[1]>M.X[-1] or b[4]<M.Z[0] or b[5]>M.Z[-1] or not M.sol[cells_(M,b)].all(): return False
    b=wbox(O,X,N,-w/2-m-.12,w/2+m+.12,0,H,-d-D-.12,-d);return not any(b[0]<c[1] and b[1]>c[0] and b[4]<c[5] and b[5]>c[4] and b[2]<c[3] and b[3]>c[2] for c in M.dor['cl'])
def style(key,pt,name):
    """leaf and frame of a decorative door"""
    if key[0]=='doorS': return 'S'
    return 'W' if key[0]=='door' else 'R'
def stairs(M,O,X,N,w,v,k0,k1):
    """is the body of a stair in the way between k0 and k1 in front of (behind: negative) a door"""
    b=wbox(O,X,N,-w/2+.08,w/2-.08,0,1,k0,k1)
    for r in M.ramps:
        x0,z0,x1,z1=r['b'];lo=(max(x0,b[0]),max(z0,b[4]));hi=(min(x1,b[1]),min(z1,b[5]))
        if lo[0]>=hi[0]-.05 or lo[1]>=hi[1]-.05: continue
        i=1 if r['ax']=='z' else 0;a0,a1=(z0,z1) if i else (x0,x1);y=[r['y0']+(r['y1']-r['y0'])*(q[i]-a0)/(a1-a0) for q in (lo,hi)]
        if max(y)>v+.6 and max(r['k'].get('bot',-9),min(r['y0'],r['y1'])-6)<v+1.6: return True
    return False
def take(M,p,u,v,key,w,h,d,k):
    """a decorative door of a facade -> leaves on hinges with a closet behind; False = the closed model stays"""
    if key[0] in('roll','rollC'): return gate(M,p,u,v,key,w,h,d,k)
    R=M.dor;f=M.pt(p,u,v,.95);R['cand'].append((float(f[0]),float(f[2]),float(v)));nn=(float(p.Nn[0]),float(p.Nn[2]));R['cn'].append(nn)
    if not reach(M,f[0],f[2],v,n=nn): return False
    if R['rc'] is not None and 'cand' in R['rc'] and not reach(M,f[0],f[2],v,1.): # hard to come to: a better door on the other side of the house takes the room
        for c in R['rc']['cand']:
            e=np.array([c[0]-f[0],0,c[1]-f[2]])
            if abs(c[2]-v)<1 and -7<e@p.Nn<-1.5 and abs(e@p.R)<1.9 and reach(M,*c,1.): R['log'].append(('no door',key[0],tuple(np.round(f,1))));return True
    O=M.pt(p,u,v);X,N=p.R,p.Nn;S=key[0]=='doorS';RR=key[0]=='doorR';wl_='plaster' if RR else key[6] if not S else None;ri=key[3] if key[0]=='door' else ris(w) if RR else 0.;two=bool(key[2]) if S else True;hd=h-ri;fr=.05;lh=hd-(fr if S else .06)-.012;W=w-2*fr;lw=W/2 if two else W;seed=H_(round(float(O[0]),1),round(float(O[2]),1),7);r=np.random.default_rng(seed)
    pt=k.get('pt',(W_1,W_1));inner=1.95 if S else 1.8;done=None
    for m,D in ((.24,inner),(.24,1.65),(.18,1.45),(.14,1.25)):
        if D<lw+.42: break
        if solidbox(M,O,X,N,w,m,D,d,max(hd+.12,2.4)): done=(m,D);break
    lm=(p,u,v)
    def front(k0,k1):
        for q in (0,1): e=(FRD-1.05)*q;b=wbox(O,X,N,-W/2,W/2,0,1,k0-(e if k1<0 else 0),k1+(e if k1>0 else 0));R['fr2' if q else 'fr'].append((b[0],b[1],b[4],b[5],float(O[1])))
    front(-d,1.05)
    def frame():
        if S: M.put(('dfS',w,h,d,key[3]),lambda a,b_:frS(w,h,d,a,b_,key[3]),onw(p,u,v),lm=lm,pt=pt)
        elif RR: M.put(('dfR',w,h,d),lambda a,b_:frR(w,h,d,a,b_),onw(p,u,v),lm=lm,pt=pt)
        else: se,sn,wl=key[4],key[5],key[6];M.put(('dfW',w,h,d,ri,se,sn,wl),lambda a,b_:frW(w,h,d,a,b_,ri,sn,wl,se),onw(p,u,v),lm=lm,pt=pt)
        M.inst[-1]['wm']=1
    kd=int(r.integers(3));zc=-d+(.030 if S else .045)
    def leaves(cl,ai,ao):
        a1=[]
        for q in ((1,0) if two else (1,)): 
            ast=1 if two and q else 0;kn=0 if two and S else kd
            if RR: a1.append((('lfR',round(lw,3),round(lh,3),key[1]%3,ast),lambda a,b_,ast=ast:lfR(lw-.004,lh,a,b_,key[1]%3,ast)));continue
            a1.append((('lfS',round(lw,3),round(lh,3),kn,ast),(lambda a,b_,kn=kn,ast=ast:lfS(lw-.004,lh,a,b_,kn,ast))) if S else (('lfW',round(lw,3),round(lh,3),key[4]%3,ast),(lambda a,b_,ast=ast:lfW(lw-.004,lh,a,b_,key[4]%3,ast))))
        R['L'].append(dict(id=len(R['L']),O=O+N*zc,X=X,N=N,W=W,h=lh,lw=lw,two=two,leaf=a1,pt=pt,kind='S' if S else 'W',ai=ai,ao=ao,st=0,cl=cl))
    def small(m,D,ai,ao):
        H=max(hd+.12,2.4);frame();hole(M,p,u-w/2,u+w/2,v,v+h,d);b=wbox(O,X,N,-w/2-m,w/2+m,0,H,-d-D,-d);R['cl'].append(b);R['box']+=[(b,'closet'),(wbox(O,X,N,-w/2,w/2,0,hd,-d,0),'closet')];closet(M,p,u,v,O,X,N,w,hd,d,m,D,H,seed,len(R['L']),two,lw);leaves(b,ai,ao);R['log'].append(('closet' if ai else 'cupboard',key[0],round(D,2)));return True
    if done: return small(*done,96.,0.)
    # a thin wall with a room behind it: the door leads there
    th=None
    for t in np.arange(.1,2.4,.05):
        if not M.sol[cells_(M,wbox(O,X,N,-w/2,w/2,.05,hd,-t-.04,-t))].all(): th=round(float(t),2);break
    if th is not None:
        a=p.at-p.sg*np.array([0,0,0]);q=None
        for z in M.panels:
            if z.kind!='w' or z.ax!=p.ax or z.sg!=-p.sg: continue
            dd=(p.at-z.at)*p.sg
            if not(th-.08<=dd<=th+.08): continue
            u2=float((O-z.O)@z.R)
            if z.us[0]<=u2-w/2 and u2+w/2<=z.us[-1] and z.vs[0]-.01<=v and v+hd<=z.vs[-1]: q=(z,u2,dd)
        g=O-N*(th+.75)
        if q and stairs(M,O,X,N,w,v,-q[2]-1.3,-q[2]): q=None;R['log'].append(('stair behind',key[0],tuple(np.round(O,1))))
        if q and M.free(q[0],q[1]-w/2-.15,q[1]+w/2+.15,max(v,q[0].vs[0]),v+hd+.2) and reach(M,g[0],g[2],v,n=(-nn[0],-nn[1])) and all(M.sol[cells_(M,wbox(O,X,N,-w/2-.1,w/2+.1,0,h+.1,-q[2]+.001,-.001))].all() for _ in (0,)) and M.sol[cells_(M,wbox(O,X,N,-w/2,w/2,-.1,0,-q[2]-.6,-q[2]))].all():
            z,u2,dd=q;hh=h if S else hd;M.put(('dtun',w,hh,round(dd,3),key[3] if S else wl_,S),lambda a,b_:tun(w,hh,dd,d,a,b_,key[3] if S else wl_,S),onw(p,u,v),pt=pt);M.inst[-1]['wm']=1
            if not S: frame()
            hole(M,p,u-w/2,u+w/2,v,v+h,d);z.holes.append((u2-w/2,u2+w/2,v,v+hh));z.det.append((u2-w/2-.1,u2+w/2+.1,v,v+hh+.1));R['box'].append((wbox(O,X,N,-w/2,w/2,0,hh,-dd,0),'door'));leaves(None,100.,100.);front(-dd-1.05,-dd);R['L'][-1]['th']=dd;R['log'].append(('through',key[0],round(dd,2),bool(z.s and z.s.bands)));z._bn=getattr(z,'_bn',[])+[(u2-w/2,u2+w/2)];return True
    # thin walls: a small closet or a cupboard whose door opens outwards; else there is no door at all, for all doors have to open
    for m,D,g in ((.14,max(1.1,lw+.42),.12),(.10,.62,.12),(.08,.45,.08)):
        if solidbox(M,O,X,N,w,m,D,d,max(hd+.12,2.4),g): return small(m,D,*((96.,0.) if D>=lw+.42 else (0.,94.)))
    R['log'].append(('no door',key[0],tuple(np.round(O,1))));return True
W_1=np.ones(3)
def thin(M,p,O,X,N,w,v,h,mx=2.4):
    """a thin wall: how thick it is and the panel of the room behind it, (panel, u there, thickness) or None"""
    th=None
    for t in np.arange(.1,mx,.05):
        if not M.sol[cells_(M,wbox(O,X,N,-w/2,w/2,.05,h,-t-.04,-t))].all(): th=round(float(t),2);break
    if th is None: return None
    for z in M.panels:
        if z.kind!='w' or z.ax!=p.ax or z.sg!=-p.sg: continue
        dd=(p.at-z.at)*p.sg
        if not(th-.08<=dd<=th+.08): continue
        u2=float((O-z.O)@z.R)
        if z.us[0]<=u2-w/2 and u2+w/2<=z.us[-1] and z.vs[0]-.01<=v and v+h<=z.vs[-1]:
            if M.sol[cells_(M,wbox(O,X,N,-w/2-.1,w/2+.1,0,h+.1,-dd+.001,-.001))].all() and M.sol[cells_(M,wbox(O,X,N,-w/2,w/2,-.1,0,-dd-.6,-dd))].all(): return z,u2,dd
    return None
def gate(M,p,u,v,key,w,h,d,k):
    """a roller gate or the shutter of a shop -> a curtain that goes up, a garage or a shop behind it, or the room behind a thin wall"""
    R=M.dor;f=M.pt(p,u,v,.95);R['cand'].append((float(f[0]),float(f[2]),float(v)));nn=(float(p.Nn[0]),float(p.Nn[2]));R['cn'].append(nn)
    if not reach(M,f[0],f[2],v,n=nn): return False
    big=key[0]=='rollC';wl,num=(key[4],int(key[2])) if big else ('plaster',None);pt=k.get('pt') or (hx(key[1]),PL);O=M.pt(p,u,v);X,N=p.R,p.Nn;seed=H_(round(float(O[0]),1),round(float(O[2]),1),9);H=h+.46;lm=(p,u,v);W=round(w-(.08 if big else .04),3);lh=round(h-.004,3);st=.17 if big else .11
    def front(k0,k1): b=wbox(O,X,N,-w/2+.1,w/2-.1,0,1,k0,k1);R['fr'].append((b[0],b[1],b[4],b[5],float(O[1])))
    def curtain(cl): R['L'].append(dict(id=len(R['L']),O=O+N*(-d+.012),X=X,N=N,W=W,h=lh,lw=W,two=False,leaf=[(('lfG',W,lh,num,st),lambda a,b_:lfG(W,lh,a,b_,num,st))],pt=pt,kind='G',ai=1.,ao=0.,st=0,cl=cl,up=round(h-.27,3)))
    def frame(roll): M.put(('gfr',w,h,d,wl,big,roll),lambda a,b_:gfr(w,h,d,a,b_,wl,big,roll=roll),onw(p,u,v),lm=lm,pt=pt);M.inst[-1]['wm']=1;hole(M,p,u-w/2,u+w/2,v,v+h,d)
    for m,D in ((.24,3.4),(.24,2.8),(.22,2.3),(.18,1.8),(.14,1.3)):
        if solidbox(M,O,X,N,w,m,D,d,H):
            front(-d,1.25);frame(1);b=wbox(O,X,N,-w/2-m,w/2+m,0,H,-d-D,-d);R['cl'].append(b);R['box']+=[(b,'closet'),(wbox(O,X,N,-w/2,w/2,0,h,-d,0),'closet')];garage(M,O,X,N,w,h,d,m,D,H,seed,len(R['L']),big);curtain(b);R['log'].append(('garage' if big else 'shop',key[0],D));return True
    w0=w;why=[]
    for w in [w0]+[x for x in (2.6,2.4) if big and x<w0-.05]: # a room behind a thin wall; a narrower gate if the room does not go as far as this one
        q=thin(M,p,O,X,N,w,v,h);g=O-N*((q[2] if q else 0)+.75)
        if not q: why.append((w,'no room'));continue
        if not M.free(q[0],q[1]-w/2-.1,q[1]+w/2+.1,max(v,q[0].vs[0]),v+h+.1): why.append((w,'wall taken'));continue
        if not reach(M,g[0],g[2],v,n=(-nn[0],-nn[1])): why.append((w,'no way behind'));continue
        W=round(w-(.08 if big else .04),3)
        z,u2,dd=q;front(-d,1.25);frame(0);M.put(('gtun',w,h,round(dd,3),d,wl),lambda a,b_:gtun(w,h,dd,d,a,b_,wl),onw(p,u,v),pt=pt);M.inst[-1]['wm']=1;z.holes.append((u2-w/2,u2+w/2,v,v+h));z.det.append((u2-w/2-.1,u2+w/2+.1,v,v+h+.1));R['box'].append((wbox(O,X,N,-w/2,w/2,0,h,-dd,0),'door'));curtain(None);front(-dd-1.05,-dd);R['L'][-1]['th']=dd;R['log'].append(('through',key[0],round(dd,2)));z._bn=getattr(z,'_bn',[])+[(u2-w/2,u2+w/2)];return True
    w=w0;R['log'].append(('NO GATE',key[0],tuple(np.round(O,1)),why))
    if big and solid_at(M,O-N*.3+np.array([0,1.,0])): M.put(('gblk',w,h,wl,seed%3),lambda a,b_:gblk(w,h,a,b_,wl,seed%3),onw(p,u,v),lm=lm,pt=pt);M.inst[-1]['wm']=1;hole(M,p,u-w/2,u+w/2,v,v+h,.14)
    return True # nothing that looks like a gate where none can open
def garage(M,O,X,N,w,h,d,m,D,H,seed,di,big):
    """what is behind a gate: a garage with tools and goods, or a shop"""
    q=CLO[getattr(M,'clo','old')];r=np.random.default_rng(seed+1);A=np.stack([X,np.array([0,1.,0]),N,O-N*d],1);x0,x1=-w/2-m,w/2+m;cw=x1-x0;M.put(('uniq','clo',di),lambda:room(x0,x1,D,H,w,h,q['st'],seed),A,tag='closet');ax=abs(X[0])>.5;b=-D+.012;se=int(r.integers(4))
    at=lambda x,y,z,ry=0.:A@np.vstack([mv(x,y,z,ry=ry),[0,0,0,1.]])
    def put(key,fn,x,y,z,ry=0.,c=None,mt=1):
        M.put(key,fn,at(x,y,z,ry),tag='closet')
        if c: P=O-N*d+X*(x+(c[4] if len(c)>4 else 0))+N*(z+(c[3] if len(c)>3 else 0));M.col.append(dict(x=float(P[0]),z=float(P[2]),hx=c[0] if ax else c[1],hz=c[1] if ax else c[0],a=0.,y0=float(O[1])+y,y1=float(O[1])+y+c[2],m=mt,f=3))
    if big:
        k=seed%3;sw=round(min(cw/2-.12,1.9),1);s=1 if r.random()<.5 else -1
        rack=lambda x,z=b,ry=0.,i=0:put(('shC',sw,(se+i)%4,1,.42),lambda:shelfC(sw,2.15,.42,(se+i)%4,1),x,0,z,ry,(sw/2,.21,2.1,.21) if ry==0 else (.21,sw/2,2.1,0,.21*(1 if ry>0 else -1)),2)
        if D<1.7: rack(-cw/4);rack(cw/4,i=1)
        elif k==0:
            put(('wkb',1.7),lambda:bench_(0,1.7),s*(cw/2-1.0),0,b,0,(.87,.33,.92,.33),2);rack(-s*(cw/2-.08-sw/2))
            if D>2.2: put(('tirS',4,se%2),lambda:tires(4,se%2),s*(cw/2-.42),0,-D+1.35,0,(.32,.32,.82));put(('drS','a8482a'),lambda:drumS('a8482a'),-s*(cw/2-.34),0,-D+.92,0,(.26,.26,.86),2);put(('drS','3a5a74'),lambda:drumS('3a5a74'),-s*(cw/2-.36),0,-D+1.50,.8,(.26,.26,.86),2)
        elif k==1:
            put(('palw',se%4),lambda:pallet_wrap(se%4),s*(cw/2-.80),0,b+.66,.04,(.61,.52,1.3));put(('palw',(se+1)%4),lambda:pallet_wrap((se+1)%4),s*(cw/2-2.20),0,b+.68,-.05,(.61,.52,1.3))
            if cw>3.9: put(('drS','c8a030'),lambda:drumS('c8a030'),-s*(cw/2-.36),0,b+.36,.4,(.26,.26,.86),2);put(('drS','c8a030'),lambda:drumS('c8a030'),-s*(cw/2-.40),0,b+.96,1.4,(.26,.26,.86),2)
            if D>2.7: put(('tirS',3,se%2),lambda:tires(3,se%2),-s*(cw/2-.42),0,-D+1.75,0,(.32,.32,.62))
        else:
            rack(-cw/4);rack(cw/4,i=1)
            if D>2.2: put(('crt',.9,se%3),lambda:crate(.9,None,se%3),s*(cw/2-.56),0,-D+1.15,.05,(.46,.46,.9));put(('crt',.62,se%3),lambda:crate(.62,None,se%3),s*(cw/2-.55),.9,-D+1.13,-.2,(.32,.32,.62));put(('drS','4a6a4a'),lambda:drumS('4a6a4a'),-s*(cw/2-.34),0,-D+.92,0,(.26,.26,.86),2)
        put(('tubl',),lambda:tubelamp(),0,H-.02,-D*.55);lc,lp=(.93,.97,1.),2.6
    else:
        k=seed%3;s=1 if r.random()<.5 else -1;sw=round(min(cw-.16,1.9),1);put(('shC',sw,se,0,.36),lambda:shelfC(sw,1.95,.36,se,0),-s*(cw-sw-.10)/2,0,b,0,(sw/2,.18,1.95,.18))
        if D>2.2: put(('shcn',1.5,seed%3),lambda:counter(1.5,seed%3),s*(cw/2-.80),0,-D*.5,0,(.78,.26,.93))
        if k==0 and D>1.7: put(('crpr',se),lambda:carpr(se),-s*(cw/2-.74) if cw>3.6 else s*(cw/2-.72),0,b+(0 if cw>3.6 else .36),0,(.70,.24,1.7,.24))
        elif D>1.2:
            for i in range(2): put(('sack',(i+se)%3,i%2),lambda i=i:sack((i+se)%3,'c8641e' if i%2 else None),-s*(cw/2-.34),0,-D+.80+i*.62,i*1.3,(.24,.24,.8),3)
        if D>2.2 and k!=1: put(('amph',se%3,se,.8),lambda:amph(se%3,se,.8),-s*(cw/2-.30),0,-D+2.05,0,(.2,.2,.7),0)
        put(('blb',),lambda:bulbC(),0,H-.02,-D*.5);lc,lp=(1.,.76,.46),1.9
    b_=wbox(O,X,N,x0,x1,0,H,-d-D,-d);lx=O-N*(d+D*.5)+np.array([0,H-.26,0]);M.lamps.append((tuple(lx),lc,lp*(D+1.2)/4.2,b_))
def closet(M,p,u,v,O,X,N,w,hd,d,m,D,H,seed,di,two,lw):
    """a small room with things at its back wall"""
    q=CLO[getattr(M,'clo','old')];r=np.random.default_rng(seed+1);A=np.stack([X,np.array([0,1.,0]),N,O-N*d],1);x0,x1=-w/2-m,w/2+m;cw=x1-x0;M.put(('uniq','clo',di),lambda:room(x0,x1,D,H,w,hd,q['st'],seed),A,tag='closet')
    at=lambda x,y,z,ry=0.:A@np.vstack([mv(x,y,z,ry=ry),[0,0,0,1.]]);k=q['fill'][int(r.integers(len(q['fill'])))];b=-D+.012;se=int(r.integers(4));put=lambda key,fn,x,y,z,ry=0.:M.put(key,fn,at(x,y,z,ry),tag='closet');sw=round(min(cw-.10,1.95),1);dep=.36
    if D<1.4 and k in('jars','sacks','crates'): k='shelfw'
    if D<.9: k='board' if k in('board','valves','shelfm') and seed%3 else 'shelfm' if k in('board','valves','shelfm') else 'shelfw'
    if D<.9 and k!='board': dp=.26 if D<.6 else .34;put(('shC',sw,se,int(k=='shelfm'),dp),lambda:shelfC(sw,1.9,dp,se,int(k=='shelfm')),0,0,b);dep=D-.06
    elif D<.9: put(('ebd',),lambda:eboard(),.13,0,b);dep=D-.06
    elif k=='shelfm': put(('shC',sw,se,1),lambda:shelfC(sw,1.95,.36,se,1),0,0,b)
    elif k=='shelfw': put(('shC',sw,se,0),lambda:shelfC(sw,1.85,.34,se,0),0,0,b)
    elif k=='board': put(('ebd',),lambda:eboard(),.12 if cw>1.6 else .06,0,b);put(('mop',se%2),lambda:mop(se%2),x1-.24,0,b);dep=.30
    elif k=='valves': s=round(cw-.03,1);put(('vlv',s),lambda:valves(s),0,0,b);put(('ext',),lambda:exting(),x0+.24,0,b+.05);dep=.32
    elif k=='jars':
        for i,x in enumerate(np.linspace(x0+.27,x1-.27,3 if cw>1.7 else 2)): put(('amph',i%3,se,.8),lambda i=i:amph(i%3,se,.8),x,0,b+.22)
        dep=.42
    elif k=='sacks':
        for i,x in enumerate(np.linspace(x0+.31,x1-.31,3 if cw>1.8 else 2)): put(('sack',(i+se)%3,i%2),lambda i=i:sack((i+se)%3,'c8641e' if i%2 else None),x,0,b+.30,i*1.3)
        dep=.55
    else: put(('crt',.62,se%3),lambda:crate(.62,None,se%3),x0+.36,0,b+.34,.06);put(('crt',.5,se%3),lambda:crate(.5,None,se%3,t=WD*.9),x0+.34,.62,b+.32,-.12);put(('wbar',se%2),lambda:wbarrel(se%2),x1-.36,0,b+.34);dep=.60
    # what stands at the back wall can't be walked through
    c=O-N*(d+D-dep/2);ax=abs(X[0])>.5;M.col.append(dict(x=c[0],z=c[2],hx=cw/2 if ax else dep/2,hz=dep/2 if ax else cw/2,a=0.,y0=float(O[1]),y1=float(O[1])+1.9,m=1,f=3))
    lx=O-N*(d+D*.45)+np.array([0,H,0]);put(('blb',),lambda:bulbC(),0,H,-D*.45);b_=wbox(O,X,N,x0,x1,0,H,-d-D,-d);M.lamps.append((tuple(lx-[0,.22,0]),(1.,.74,.44),1.15 if D>.9 else .5,b_))
def carve(M):
    """cuts the closets and the new passages out of the solid city"""
    R=M.dor
    if not R['box']: return
    xs,ys,zs=[],[],[]
    for b,_ in R['box']: xs+=b[:2];ys+=b[2:4];zs+=b[4:]
    def ref(A,q):
        q=[v for v in q if np.abs(A-v).min()>2e-3 and A[0]<v<A[-1]];q=sorted(q);o=[]
        for v in q:
            if not o or v-o[-1]>2e-3: o.append(v)
        B=np.unique(np.concatenate([A,o]));return B,np.searchsorted(A,(B[1:]+B[:-1])/2)-1
    X,ix=ref(M.X,xs);Y,iy=ref(M.Y,ys);Z,iz=ref(M.Z,zs);M.sol=M.sol[np.ix_(ix,iy,iz)].copy();M.own=M.own[np.ix_(ix,iy,iz)].copy();M.air_=M.air_[np.ix_(ix,iy,iz)].copy();M.zn=M.zn[np.ix_(ix,iz)];M.X,M.Y,M.Z=X,Y,Z;M.nx,M.ny,M.nz=len(X)-1,len(Y)-1,len(Z)-1;f=lambda A:(lambda v:int(np.argmin(np.abs(A-v))));M.ix,M.iy,M.iz=f(X),f(Y),f(Z);last=None
    for b,t in R['box']:
        s=(slice(M.ix(b[0]),M.ix(b[1])),slice(M.iy(b[2]),M.iy(b[3])),slice(M.iz(b[4]),M.iz(b[5])));M.ops.append(dict(a=1,b=(b[0],b[4],b[1],b[5]),y0=b[2],y1=b[3],f=-1,w=-1,c=-1,tag=t,k=dict(bare=1,fill=0)));M.sol[s]=False;M.air_[s]=len(M.ops)-1
def _pts(b,n=5):
    a,s=math.cos(b['a']),math.sin(b['a']);t=np.linspace(-1,1,n);u,v=np.meshgrid(t*b['hx'],t*b['hz']);return np.stack([b['x']+u.ravel()*a+v.ravel()*s,b['z']-u.ravel()*s+v.ravel()*a],1)
def _inb(P,b,e=0.):
    a,s=math.cos(b['a']),math.sin(b['a']);dx,dz=P[:,0]-b['x'],P[:,1]-b['z'];return (np.abs(dx*a-dz*s)<b['hx']+e)&(np.abs(dx*s+dz*a)<b['hz']+e)
def shift(M,C,at):
    """a thing that would stand in front of a door goes aside: (dx,dz) or None"""
    R=M.dor
    if not C: return None
    for b,y1,d in R['mv']: # it stands on something that was moved
        if abs(at[2]-y1)<.2 and _inb(np.array([[at[0],at[1]]]),b)[0]: R['mv']+=[(dict(c),c['y1'],d) for c in C];return d
    y=min(c['y0'] for c in C);F_=[[f for f in (R['fr']+R['fr2']*z) if abs(f[4]-y)<1.2] for z in (1,0)];F=F_[0]
    def blocks(P): return any(((P[:,0]>f[0])&(P[:,0]<f[1])&(P[:,1]>f[2])&(P[:,1]<f[3])).any() for f in F)
    P=np.concatenate([_pts(c) for c in C if c['y1']>c['y0']+.25] or [np.zeros((0,2))])
    if not len(P) or not blocks(P): return None
    ids={id(c) for c in C};O=[c for c in M.col if id(c) not in ids and abs(c['x']-at[0])<6 and abs(c['z']-at[1])<6 and c['y0']<y+1.6 and c['y1']>y+.2]
    for r in np.concatenate([np.arange(.1,2.4,.1),np.arange(.1,2.9,.1)+100]):
        F=F_[0]
        if r>50:
            F=F_[1];r-=100
            if r<.15 and not blocks(P): return None
        for k in range(16):
            d=np.array([math.cos(k*math.pi/8),math.sin(k*math.pi/8)])*r;Q=P+d
            if blocks(Q) or any(solid_at(M,(a,y+.4,b)) for a,b in Q) or not solid_at(M,(at[0]+d[0],y-.06,at[1]+d[1])): continue
            if any(_inb(Q,c,-.03).any() for c in O): continue
            C2=[dict(c,x=c['x']+d[0],z=c['z']+d[1]) for c in C]
            if any(_inb(_pts(c),q,-.03).any() for c in O for q in C2): continue
            R['mv']+=[(dict(c),c['y1'],(float(d[0]),float(d[1]))) for c in C];R['log'].append(('aside',round(float(at[0]),1),round(float(at[1]),1),round(float(r),1)));return float(d[0]),float(d[1])
    R['log'].append(('STAYS',round(float(at[0]),1),round(float(at[1]),1)));return None
def _hit(M,P,y0,y1):
    """is a place inside something solid"""
    for y in (y0+.35,y0+1.1,y1-.25):
        if solid_at(M,(P[0],y,P[2])): return True
    for c in M.dor['near']:
        if c['y0']>y1-.05 or c['y1']<y0+.12: continue
        a,s=math.cos(c['a']),math.sin(c['a']);dx,dz=P[0]-c['x'],P[2]-c['z']
        if abs(dx*a-dz*s)<c['hx']+.02 and abs(dx*s+dz*a)<c['hz']+.02: return True
    return False
def angles(M,q):
    """how far the leaves can turn to every side"""
    O,X,N=q['O'],q['X'],q['N'];r=[];M.dor['near']=[c for c in M.col if abs(c['x']-O[0])<6 and abs(c['z']-O[2])<6]
    for s in (1,-1): # 1 inwards (to -N)
        best=100
        for sg in ((1,-1) if q['two'] else (1,)):
            H=O-X*sg*(q['W']/2-.0);a=100
            for t in range(8,101,4):
                c,e=math.cos(math.radians(t)),math.sin(math.radians(t))
                if any(_hit(M,H+X*sg*c*l-N*s*e*l,O[1],O[1]+q['h']) for l in np.linspace(.25,q['lw']-.05,5)): a=t-6;break
            best=min(best,a)
        r.append(best)
    return r
def narrow(M,q,need=1.75):
    """an open leaf must not close a corridor: the side where too little place is left goes away, if the other one is good"""
    if q['cl'] is not None or q.get('up') or not (q['ai'] and q['ao']): return False
    O,X,N=q['O'],q['X'],q['N'];th=q.get('th',0.);F=[]
    for s,b in ((-1,th),(1,0.)): # inwards, outwards
        m=9.
        for u in np.linspace(-q['W']/2,q['W']/2,5):
            t=b+.45
            while t<6 and not solid_at(M,O+X*u+N*s*t+np.array([0,1.,0])): t+=.05
            m=min(m,t-b)
        F.append(m)
    a,b=(f-q['lw'] for f in F)
    if min(a,b)>=need or abs(a-b)<.3: return False
    k='ai' if a<b else 'ao';q[k]=0.
    if q['st'] and not q['ai' if q['st']>0 else 'ao']: q['st']=-q['st']
    return k,round(a,2),round(b,2)
def finish(M,DOORS=None):
    """after the props: doors of the passages, how far everything opens. DOORS: number of the passage -> dict(k kind S/W, c colour, v look of the leaf, st start 0/1/-1, at place across the wall)"""
    R=M.dor
    for i,o in (DOORS or {}).items():
        q=M.arches[i];x0,z0,x1,z1=q['b'];y,h,ri=q['y'],q['h'],q['rise'];az=o.get('az');xc,zc=(x0+x1)/2,(z0+z1)/2
        if az is None: az=not solid_at(M,(xc,y+.6,z0-.03)) and not solid_at(M,(xc,y+.6,z1+.03))
        w,th=(x1-x0,z1-z0) if az else (z1-z0,x1-x0);sd=o.get('side',1);N=np.array([0,0,1.]) if az else np.array([1.,0,0]);N=N*sd;X=np.cross(np.array([0,1.,0]),N);e=o.get('e',min(.24,th/2-.07) if th>.5 else 0.);O=np.array([xc,y,zc])+N*(th/2-e if th>.5 else 0.);S=o.get('k','S')=='S';RR=o.get('k')=='R';b=.05;W=w-2*b;two=w>1.25;lw=W/2 if two else W;hd=h-ri;lh=hd-b-.012;c=hx(o.get('c','5a6a72'));vv=o.get('v',0);A=np.stack([X,np.array([0,1.,0]),N,O],1);kd='S' if S else 'W'
        M.put(('dfP',round(w,3),round(h,3),ri,kd),lambda a,b_:frP(w,h,a,ri,kd),A,pt=(c,W_1));a1=[]
        for t in ((1,0) if two else (1,)):
            ast=1 if two and t else 0
            if RR: a1.append((('lfR',round(lw,3),round(lh,3),vv%3,ast),lambda a,b_,ast=ast,lw=lw,lh=lh,vv=vv:lfR(lw-.004,lh,a,b_,vv%3,ast)));continue
            a1.append((('lfS' if S else 'lfW',round(lw,3),round(lh,3),vv,ast),(lambda a,b_,ast=ast,lw=lw,lh=lh,vv=vv,f_=lfS if S else lfW:f_(lw-.004,lh,a,b_,vv,ast))))
        if ri: M.col.append(dict(x=O[0],z=O[2],hx=w/2 if az else .05,hz=.05 if az else w/2,a=0.,y0=y+hd-.04,y1=y+h,m=1,f=3))
        R['L'].append(dict(id=len(R['L']),O=O,X=X,N=N,W=W,h=lh,lw=lw,two=two,leaf=a1,pt=(c,W_1),kind=kd,ai=100.,ao=100.,st=o.get('st',0),cl=None,ar=i))
    L=[]
    for q in R['L']:
        if q['cl'] is None and not q.get('up'):
            a,b=angles(M,q);q['ai'],q['ao']=[(t-3. if t>=78 else 0.) for t in (min(a,97),min(b,97))]
            if not q['ai'] and not q['ao']: R['log'].append(('NO ROOM',q.get('ar'),tuple(np.round(q['O'],1)),a,b));continue
            if q['st'] and not q['ai' if q['st']>0 else 'ao']: q['st']=-q['st']
            v=narrow(M,q)
            if v: R['log'].append(('one side',tuple(np.round(q['O'],1)),v))
        for i,(k,fn) in enumerate(q['leaf']):
            if k not in M.lib: M.lib[k]=lib2(k,fn)
        q['key']=[k for k,_ in q['leaf']];del q['leaf'];L.append(q)
    R['L']=L;arch.libsave();return M
def forced(M,H,ok,x0,z0,B,st=.5):
    """squares of the ways through single doors: their hole is narrower than the grid"""
    from nav import _rect
    for q in M.dor['L']:
        if q['W']>1.5: continue
        O,X,N=q['O'],q['X'],q['N'];near=B[(np.abs(B[:,0]-O[0])<B[:,8]+3)&(np.abs(B[:,1]-O[2])<B[:,8]+3)&(B[:,7]>O[1]+.46)&(B[:,6]<O[1]+1.74)]
        for t in np.arange(-2.6,1.6,.1):
            P=O+N*t;i,j=int((P[0]-x0)/st),int((P[2]-z0)/st)
            if not(0<=i<H.shape[0] and 0<=j<H.shape[1]): continue
            C=np.array([x0+(i+.5)*st,0,z0+(j+.5)*st]);k=np.where(np.abs(H[i,j]-O[1])<.3)[0]
            if not len(k) or ok[i,j,k[0]]: continue
            if min(_rect(C[0],C[2],b) for b in near)>.12 if len(near) else True: ok[i,j,k[0]]=True
def pose(q,sg,a):
    """matrix of a leaf turned by a degrees (+ inwards); sg 1 hinge on the left"""
    O,X,N=q['O'],q['X'],q['N'];P=O-X*sg*(q['W']/2-.030);t=math.radians(a)*sg
    if q.get('up'): P=P+np.array([0,q['up'] if a>0 else 0.,0]);t=0.
    ry=math.atan2(N[0],N[2])+t;c,s=math.cos(ry),math.sin(ry);return np.array([[c*sg,0,s,P[0]],[0,1.,0,P[1]],[-s*sg,0,c,P[2]]])
ROWS,COLS=6,3
def light(M,L,log=print):
    """light on both faces of every leaf in three places: closed, opened inwards, opened outwards"""
    import bake
    P,N,T,B=[],[],[],[];D_=M.dor['L'];cl=[]
    for q in D_:
        for sg in ((1,-1) if q['two'] else (1,)):
            for i,a in enumerate((0.,q['ai'],-q['ao'])):
                A=pose(q,sg,a)
                for s in (1,-1):
                    for y in np.linspace(.10,q['h']-.10,ROWS):
                        for x in np.linspace(.03,q['lw']-.09,COLS): P.append(A[:,:3]@[x,y,s*(LT+.035)]+A[:,3]);N.append(A[:,2]*s);T.append(A[:,0]*sg);cl.append(i==0)
    if not P: return None
    P,N,T=(np.array(v,float) for v in (P,N,T));B=np.tile([0,1.,0],(len(P),1));cl=np.array(cl);E,bad=bake.par(bake._gi,len(P),lambda a,b,i:(P[a:b],N[a:b],64,3,i+700),4000);E+=bake.par(bake._lam,len(P),lambda a,b,i:(P[a:b],N[a:b]));E=bake.lift(E,L);s=np.zeros(len(P));rs=bake.S['rs']
    for k,q in ((cl,rs),(~cl,bake.S['rt'])): bake.S['rs']=q;I=np.where(k)[0];s[I]=bake.par(bake._sun,len(I),lambda a,b,i:(P[I[a:b]],T[I[a:b]],B[I[a:b]],N[I[a:b]],np.full(b-a,.24),i+44,16))
    bake.S['rs']=rs
    # places inside a wall or a thing take the mean of the good ones of their face
    G=np.concatenate([E,s[:,None]],1).reshape(-1,ROWS*COLS,4);b=(bad>.4).reshape(-1,ROWS*COLS)
    for i in np.where(b.any(1))[0]: G[i][b[i]]=G[i][~b[i]].mean(0) if not b[i].all() else (.25,.24,.22,0)
    log('doors: places of light',len(P),'bad',int(b.sum()));return G.reshape(-1,3,2,ROWS,COLS,4)
def shut(M,D):
    """closed leaves of the passages for the rays of the sun"""
    V,F=[],[];n=len(D['V'])
    for q in M.dor['L']:
        if q['cl'] is not None or q['st']: continue
        O,X=q['O'],q['X'];a=q['W']/2;V+=[O-X*a,O+X*a,O+X*a+[0,q['h'],0],O-X*a+[0,q['h'],0]];F+=[(n,n+1,n+2),(n,n+2,n+3)];n+=4
    return (np.array(V),np.array(F)) if V else None
def pvs(M,D,E):
    """from which squares of the map every door can be seen, open or closed"""
    import vis
    from rt import RT
    V,F,C=[],[],[];n=0
    for i,q in enumerate(M.dor['L']):
        for sg in ((1,-1) if q['two'] else (1,)):
            for a in {0.,q['ai'],-q['ao']}:
                A=pose(q,sg,a);V+=[A[:,:3]@[x,y,0]+A[:,3] for x,y in ((0,.02),(q['lw'],.02),(q['lw'],q['h']),(0,q['h']))];F+=[(n,n+1,n+2),(n,n+2,n+3)];C+=[i,i];n+=4
    V,F,C=np.array(V),np.array(F),np.array(C);K=D['K'][D['F'][:,0]];return vis.pvs(V,F,np.full(len(V),1.6),C,E,occ=RT(D['V'],D['F'][K<1.5]))[1]
def pack(M,O,hd,kid,lt,nc,ci,light8):
    """writes the doors: header rows and light"""
    rows=[];j=0;R=lambda v,n=3:[round(float(t),n) for t in v];q8=lambda a:[int(np.clip(round(float(t)*196),0,255)) for t in a]
    li={}
    for i,q in enumerate(M.inst):
        if q['k'][:2]==('uniq','clo'): li[q['k'][2]]=int(ci[i])
    for i,q in enumerate(M.dor['L']):
        N=q['N'];a0=math.atan2(N[0],N[2]);L=[kid[k] for k in q['key']];rows.append(dict(p=R(q['O']),a=round(a0,4),W=round(q['W'],3),h=round(q['h'],3),l=round(q['lw'],3),k=L,m=2 if q['kind'] in 'SG' else 1,t=q8(q['pt'][0])+q8(q['pt'][1]),i=1. if q.get('up') else round(math.radians(q['ai']),3),o=round(math.radians(q['ao']),3),s=int(q['st']),**(dict(u=q['up']) if q.get('up') else {}),**(dict(c=R(q['cl'],2),g=li.get(q['id'],-1)) if q['cl'] is not None else {})))
    hd['dor']=rows
    if lt is not None: O.add('dL',light8(lt.reshape(-1,4)),1);hd['dg']=[ROWS,COLS]
