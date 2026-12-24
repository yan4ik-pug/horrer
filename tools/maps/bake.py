"""light of a map: charts -> 2048 picture (sun, blend, dirt) + 1024 picture (bounced light); light per corner for props"""
import numpy as np,math,time,os
from multiprocessing import Pool
from scipy import ndimage as ndi
from geo import *
from rt import RT
import arch,fac
S={}
def meanlay():
    f='laymean_%d.npz'%(hash(tuple(LAY))&0xffff)
    A=np.zeros((len(LAY),3))
    for i,k in enumerate(LAY): c=np.load(tfile(k))['c'];A[i]=((c[::8,::8].astype(float)/255)**2).reshape(-1,3).mean(0)
    return A
def gather(M):
    """one big mesh with all copies; every corner knows its chart or that its light is its own"""
    M.g.fin();O=dict(V=[M.g.V],N=[M.g.N],U=[M.g.U],L=[M.g.L],B=[M.g.B],T=[M.g.T],M=[M.g.M],K=[M.g.K],C=[M.g.C],Q=[M.g.Q],F=[M.g.F]);n=len(M.g.V);off=[]
    for q in M.inst:
        m=M.lib[q['k']];A=q['M'][:,:3];V=m.V@A.T+q['M'][:,3];N=m.N@np.linalg.inv(A);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;t=q['t']
        if q['pt'] is not None: t=t*np.stack([W,q['pt'][0],q['pt'][1]])[m.S]
        C=np.full(len(V),-1);Q=np.zeros((len(V),2))
        if q['lm']: p,u,v=q['lm'];z=arch.chat(p,u,v);C[:]=z[4];R=V-p.O;Q=np.stack([R@p.R-z[0],R@p.Up-z[2]],1)
        F=m.F if np.linalg.det(A)>0 else m.F[:,::-1];q['v0']=n;q['nv']=len(V)
        for k,a in zip('VNULBTMKCQF',(V,N,m.U+q['uo'],m.L,m.B,m.T*t,m.M,m.K,C,Q,F+n)): O[k].append(a)
        n+=len(V)
    return {k:np.concatenate(a) for k,a in O.items()}
def pack(M,size,s):
    """places of the charts; s texels per metre"""
    R=[]
    for i,c in enumerate(M.charts):
        d=s*c['den'];a0=math.floor(c['u0']*d)-2;b0=math.floor(c['v0']*d)-2;w=math.ceil(c['u1']*d)+2-a0;h=math.ceil(c['v1']*d)+2-b0;w+=w%2;h+=h%2;c['d']=d;c['a0']=a0;c['b0']=b0;c['w']=w;c['h']=h;c['rot']=h>w;R.append((min(w,h),max(w,h),i))
    R.sort(reverse=True);sky=[(0,0,size)]
    for h,w,i in R:
        best=None
        for k in range(len(sky)):
            x=sky[k][0]
            if x+w>size: break
            y=0;j=k;r=w
            while r>0: y=max(y,sky[j][1]);r-=sky[j][2];j+=1
            if y+h<=size and (best is None or y<best[0] or (y==best[0] and x<best[1])): best=(y,x,k)
        if best is None: return False
        y,x,k=best;M.charts[i]['X']=x;M.charts[i]['Y']=y;N=[]
        for a,b,l in sky:
            if a+l<=x or a>=x+w: N.append((a,b,l))
            else:
                if a<x: N.append((a,b,x-a))
                if a+l>x+w: N.append((x+w,b,a+l-x-w))
        N.append((x,y+h,w));N.sort();sky=[]
        for q in N:
            if sky and sky[-1][1]==q[1]: sky[-1]=(sky[-1][0],q[1],sky[-1][2]+q[2])
            else: sky.append(q)
    return max(b for _,b,_ in sky)
def lmuv(M,C,Q,size):
    """texture coordinates of the light map for corners"""
    out=np.zeros((len(C),2));k=C>=0;ch=M.charts;g=lambda n:np.array([c[n] for c in ch],float)
    d,u0,v0,a0,b0,X,Y,rot=(g(n)[C[k]] for n in('d','u0','v0','a0','b0','X','Y','rot'));a=(u0+Q[k,0])*d-a0;b=(v0+Q[k,1])*d-b0;w,h=g('w')[C[k]],g('h')[C[k]];a=np.clip(a,.5,w-.5);b=np.clip(b,.5,h-.5);out[k]=np.stack([X+np.where(rot>0,b,a),Y+np.where(rot>0,a,b)],1)/size;return out
def texels(M,q):
    """places of the texels (q=1 full, 2 half): position, normal, address, validity, chart"""
    P=[];A=[];Vd=[];Ch=[];UV=[]
    for i,c in enumerate(M.charts):
        w,h=c['w']//q,c['h']//q;a,b=np.meshgrid(np.arange(w),np.arange(h));a=a.ravel();b=b.ravel();u=(c['a0']+(a+.5)*q)/c['d'];v=(c['b0']+(b+.5)*q)/c['d'];p=c['p'];uc=np.clip(u,c['u0']+.01,c['u1']-.01);vc=np.clip(v,c['v0']+.01,c['v1']-.01)
        iu=np.clip(np.searchsorted(p.us,uc)-1,0,p.m.shape[0]-1);iv=np.clip(np.searchsorted(p.vs,vc)-1,0,p.m.shape[1]-1);ok=p.m[iu,iv] if p.m.shape!=(1,1) else np.ones(len(u),bool)
        base=.03 if p.kind=='f' else .05 if p.kind=='c' else .09;n=np.full(len(u),base)
        for d in c['dep']: k=(uc>d[0]-.02)&(uc<d[1]+.02)&(vc>d[2]-.02)&(vc<d[3]+.02) if d[4]>0 else (uc>d[0])&(uc<d[1])&(vc>d[2])&(vc<d[3]);n[k]=np.maximum(n[k],d[4]+.03) if d[4]>0 else d[4]
        P.append(c['O']+np.outer(uc,c['R'])+np.outer(vc,c['U'])+np.outer(n,c['N']));Vd.append(ok);Ch.append(np.full(len(u),i));UV.append(np.stack([u,v],1));X,Y=c['X']//q,c['Y']//q;A.append((Y+(a if c['rot'] else b))*(2048//q)+X+(b if c['rot'] else a))
    return np.concatenate(P),np.concatenate(A),np.concatenate(Vd),np.concatenate(Ch),np.concatenate(UV)
def frame(N):
    a=np.where(np.abs(N[:,1:2])<.9,np.array([[0,1.,0]]),np.array([[1.,0,0]]));t=np.cross(a,N);t/=np.linalg.norm(t,axis=1)[:,None]+1e-12;return t,np.cross(N,t)
def cosd(N,r,j=None,m=None):
    n=len(N)
    if j is None: a,b=r.random(n),r.random(n)
    else: a=(j%m+r.random(n))/m;b=(j//m+r.random(n))/m
    s=np.sqrt(a);p=2*np.pi*b;t,q=frame(N);return t*(s*np.cos(p))[:,None]+q*(s*np.sin(p))[:,None]+N*np.sqrt(1-a)[:,None]
def sky(d):
    k=S['L'];y=np.clip(d[:,1],0,1)[:,None];e=(1-y)**4;c=k['hor']*e+k['zen']*(1-e);g=np.clip((d*S['sun']).sum(1),0,1)[:,None];return np.where(d[:,1:2]>-.02,c*(1+.5*g**6),k['gnd'])
def _gi(a):
    P,N,ns,b,seed=a;r=np.random.default_rng(seed);n=len(P);E=np.zeros((n,3));bad=np.zeros(n);rt=S['rt'];alb=S['alb'];gn=S['gn'];em=S['em'];sun=S['sun'];Sc=S['L']['sun'];m=int(math.isqrt(ns));ns=m*m
    for s in range(ns):
        o=P.astype(np.float32);d=cosd(N,r,s,m).astype(np.float32);ix=np.arange(n);th=np.ones((n,3),np.float32)
        for k in range(b):
            p,t,_,_=rt.hit(o,d);h=p>=0;q=~h
            if q.any(): E[ix[q]]+=th[q]*sky(d[q])
            if not h.any(): break
            p=p[h];t=t[h];ix=ix[h];d=d[h];o=o[h]+d*t[:,None];th=th[h];g=gn[p];bk=(g*d).sum(1)>0
            if k==0: np.add.at(bad,ix[bk],1)
            f=~bk;p=p[f];ix=ix[f];d=d[f];o=o[f];th=th[f];g=g[f]
            if not len(p): break
            o=o+g*.004;nl=(g*sun).sum(1);v=np.zeros(len(p));w=nl>0
            if w.any(): v[w]=~S['rs'].occ(o[w],np.tile(sun,(w.sum(),1)).astype(np.float32))
            th=th*alb[p];L=th*(v*np.maximum(nl,0))[:,None]*Sc+th*em[p]*S['L'].get('em',6.)
            if len(S['lp']) and k<2: L+=th*lamps(o,g,r)
            np.add.at(E,ix,L)
            if k==b-1: E[ix]+=th*S['L']['amb'];break
            d=cosd(g,r).astype(np.float32)
    return E/ns,bad/ns
def lamps(P,N,r,soft=1):
    """light of lamps with shadows"""
    E=np.zeros((len(P),3))
    for q,c,w,b in S['lp']:
        d=q-P;l=np.linalg.norm(d,axis=1);k=np.where((l<w*4.2)&((P[:,0]>b[0])&(P[:,0]<b[1])&(P[:,2]>b[4])&(P[:,2]<b[5]) if b is not None else True))[0]
        if not len(k): continue
        dd=d[k]/l[k][:,None];nl=(dd*N[k]).sum(1);f=nl>0;k=k[f];dd=dd[f];nl=nl[f];lk=l[k]
        if not len(k): continue
        vis=~S['rt'].occ(P[k].astype(np.float32),dd.astype(np.float32),np.maximum(lk-.30,.01));a=np.clip(1-(lk/(w*4.2))**4,0,1)**2*w*w*.55/(lk*lk+.35);E[k]+=(vis*nl*a)[:,None]*np.array(c)
    return E
def _lam(a): P,N=a;return lamps(P,N,None)
def _sun(a):
    P,T1,T2,N,sz,seed,ns=a;r=np.random.default_rng(seed);n=len(P);A=np.zeros(n);sun=S['sun'];t,b=frame(sun[None]);m=int(math.isqrt(ns));nl=(N*sun).sum(1);k=np.where(nl>-.05)[0]
    if not len(k): return A
    P,T1,T2,sz=P[k],T1[k],T2[k],sz[k]
    for s in range(m*m):
        u=((s%m+r.random(len(k)))/m-.5)*sz;v=((s//m+r.random(len(k)))/m-.5)*sz;o=P+T1*u[:,None]+T2*v[:,None];a=r.random(len(k))*6.283;q=np.sqrt(r.random(len(k)))*.0065;d=sun+t*(np.cos(a)*q)[:,None]+b*(np.sin(a)*q)[:,None];A[k]+=sunray(o.astype(np.float32),d.astype(np.float32))
    return A/(m*m)
def sunray(o,d):
    """1 where the sun is seen; leaves let light through their holes"""
    v=(~S['rs'].occ(o,d)).astype(float)
    if S['rl'] is not None:
        k=np.where(v>0)[0];oo=o[k];dd=d[k]
        for _ in range(4):
            if not len(k): break
            p,t,u,w=S['rl'].hit(oo,dd);h=p>=0;k=k[h];p=p[h];u=u[h];w=w[h];oo=oo[h]+dd[h]*(t[h]+.004)[:,None];dd=dd[h]
            if not len(k): break
            F=S['lf'][p];uv=S['lu'][F[:,0]]*(1-u-w)[:,None]+S['lu'][F[:,1]]*u[:,None]+S['lu'][F[:,2]]*w[:,None];q=S['la'].shape[0];al=S['la'][np.clip(((1-uv[:,1]%1)*q).astype(int),0,q-1),np.clip((uv[:,0]%1*q).astype(int),0,q-1)]>.5;v[k[al]]*=.12;f=~al;k=k[f];oo=oo[f];dd=dd[f]
    return v
def _ao(a):
    P,N,ns,far,seed=a;r=np.random.default_rng(seed);A=np.zeros(len(P));m=int(math.isqrt(ns))
    for s in range(m*m): d=cosd(N,r,s,m).astype(np.float32);A+=S['rt'].occ(P.astype(np.float32),d,far)
    return 1-A/(m*m)
def par(f,n,mk,size=60000):
    """work in pieces over the processes"""
    I=[(i,min(n,i+size)) for i in range(0,n,size)];
    with Pool(4) as p: R=p.map(f,[mk(a,b,i) for i,(a,b) in enumerate(I)],chunksize=1)
    return [np.concatenate(x) for x in zip(*R)] if isinstance(R[0],tuple) else np.concatenate(R)
LOOK0=dict(sun=np.array([1.,.89,.72])*2.35,zen=np.array([.34,.50,.80])*.95,hor=np.array([.88,.80,.70])*.95,gnd=np.array([.42,.34,.24])*.8,amb=np.array([.10,.09,.08]),dir=(-.50,.70,.42))
def setup(M,D,L):
    s=np.array(L['dir'],float);s/=np.linalg.norm(s);S.update(L=L,sun=s);K=D['K'][D['F'][:,0]];sol=D['F'][K<1.5];lf=D['F'][K>=1.5];A=meanlay();S['rt']=RT(D['V'],sol)
    # paint-thin cloth lets a part of the sun through: treated as solid
    S['rs']=S['rt'];S['rl']=RT(D['V'],lf) if len(lf) else None;S['lf']=lf;S['lu']=D['U'];S['la']=np.load(tfile('atl'))['h'].astype(np.float32)/255;f0=sol[:,0];T=D['T'][sol].mean(1);S['alb']=np.clip(A[D['L'][f0]]*T**2,0,.86).astype(np.float32);g=np.cross(D['V'][sol[:,1]]-D['V'][sol[:,0]],D['V'][sol[:,2]]-D['V'][sol[:,0]]);S['gn']=(g/(np.linalg.norm(g,axis=1)[:,None]+1e-12)).astype(np.float32);S['em']=(D['K'][f0]<0).astype(np.float32)[:,None]*np.array([1.,.75,.45],np.float32);S['lp']=[(np.array(a[0],float),a[1],a[2],a[3] if len(a)>3 else None) for a in M.lamps]
    # closed doors keep the sun out, but the light of the sky goes on as if they were open
    if getattr(M,'dor',None):
        import dor;q=dor.shut(M,D)
        if q: S['rs']=RT(np.concatenate([D['V'],q[0]]),np.concatenate([sol,q[1]]))
def fnoise(P,f,seed,oct=4):
    """soft noise at places of the world, about -1..1"""
    r=np.random.default_rng(seed);o=np.zeros(len(P));a=1.;w=0
    for i in range(oct):
        G_=r.normal(size=(17,17,17));q=P*f*2**i+r.random(3)*50;j=np.floor(q).astype(int);t=q-j;t=t*t*(3-2*t);v=0
        for dx in (0,1):
            for dy in (0,1):
                for dz in (0,1): v=v+G_[(j[:,0]+dx)%17,(j[:,1]+dy)%17,(j[:,2]+dz)%17]*np.where(dx,t[:,0],1-t[:,0])*np.where(dy,t[:,1],1-t[:,1])*np.where(dz,t[:,2],1-t[:,2])
        o+=v*a;w+=a*a;a*=.55
    return o/math.sqrt(w)*.9
def _mask(a):
    """how much of the second layer shows and how dirty the place is"""
    P,N,kind,top,foot,dmg,has,ao,far=a;n=len(P);r=np.random.default_rng(1)
    big=fnoise(P,.16,11,3);mid=fnoise(P,.7,12,3);fine=fnoise(P,2.6,13,2);m=np.zeros(n);fl=kind==0
    w=np.exp(-far/.55);m[fl]=(.30+.24*big+.20*mid+.10*fine+.95*w)[fl]
    wl=~fl;h=P[:,1]-foot;t=top-P[:,1];e=np.exp(-np.maximum(h,0)/.55)*.35+np.exp(-np.maximum(t,0)/.35)*.12;m[wl]=(-.62+.85*dmg+.36*big+.30*mid+.14*fine+e*(dmg>0))[wl]
    dt=np.ones(n);st=fnoise(P*np.array([1.,.10,1.]),2.2,14,2);dt=1-.16*np.clip(st,0,1.5)*np.exp(-np.maximum(t,0)/1.6)*wl-.12*np.exp(-np.maximum(h,0)/.45)*wl-.07*np.clip(mid,0,1);return np.clip(m*has,0,1),np.clip(dt*(.35+.65*ao),0,1)
def fill(img,ok,A,ch,shape):
    """texels that lie nowhere take the nearest good one of their chart"""
    return img
def bake(M,L=LOOK0,q=11.,gs=81,log=print,fast=0,D=None):
    t0=time.time();D=gather(M) if D is None else D
    while True:
        h=pack(M,2048,q)
        if h: break
        q*=.96
    log('texels/m',round(q,2),'used height',h,'charts',len(M.charts));setup(M,D,L);D['X']=lmuv(M,D['C'],D['Q'],2048)
    P,A,ok,ch,UV=texels(M,1);c=M.charts;N=np.array([x['N'] for x in c])[ch];R=np.array([x['R'] for x in c])[ch];U=np.array([x['U'] for x in c])[ch];sz=np.array([1/x['d'] for x in c])[ch];I=np.where(ok)[0];log('full texels',len(I),round(time.time()-t0,1))
    sun=np.zeros(len(P));sun[I]=par(_sun,len(I),lambda a,b,i:(P[I[a:b]],R[I[a:b]],U[I[a:b]],N[I[a:b]],sz[I[a:b]],i,4 if fast else 16));log('sun',round(time.time()-t0,1))
    ao=np.ones(len(P));ao[I]=par(_ao,len(I),lambda a,b,i:(P[I[a:b]],N[I[a:b]],4 if fast else 16,.7,i+999));log('contact',round(time.time()-t0,1))
    kd=np.array([dict(f=0,c=2,w=1)[x['kind']] for x in c]);dm=np.array([(x['s'].dmg or 0) if x['s'] else 0 for x in c],float);ha=np.array([1. if x['s'] and x['s'].b else 0. for x in c]);tp=np.array([x['p'].H if x['kind']=='w' and x['p'].H else x['v1'] for x in c],float);ft=np.array([x['v0'] for x in c],float)
    # distance to the walls for the floor: from the solid grid
    far=walld(M,P,kd[ch]==0);J=par(_mask,len(P),lambda a,b,i:(P[a:b],N[a:b],kd[ch[a:b]],tp[ch[a:b]],ft[ch[a:b]],dm[ch[a:b]],ha[ch[a:b]],ao[a:b],far[a:b]));log('blend',round(time.time()-t0,1))
    im=np.zeros((2048*2048,3));im[:,2]=1;im[A]=np.stack([sun,J[0],J[1]],1);good=np.zeros(2048*2048,bool);good[A]=ok;im=spread(im.reshape(2048,2048,3),good.reshape(2048,2048),M,1)
    P2,A2,ok2,ch2,_=texels(M,2);N2=np.array([x['N'] for x in c])[ch2];I2=np.where(ok2)[0];log('half texels',len(I2));E,bad=par(_gi,len(I2),lambda a,b,i:(P2[I2[a:b]]+N2[I2[a:b]]*.02,N2[I2[a:b]],gs,3,i),20000);E+=par(_lam,len(I2),lambda a,b,i:(P2[I2[a:b]],N2[I2[a:b]]));log('bounce',round(time.time()-t0,1))
    E=lift(E,L);gi=np.zeros((1024*1024,3));g2=np.zeros(1024*1024,bool);k=bad<.35;gi[A2[I2[k]]]=E[k];g2[A2[I2[k]]]=True;gi=spread(smooth(gi.reshape(1024,1024,3),g2.reshape(1024,1024),M),g2.reshape(1024,1024),M,2)
    # corners with their own light
    V=D['V'];own=np.where(D['C']<0)[0];cen=V[D['F']].mean(1);cs=np.zeros_like(V);cn=np.zeros(len(V))
    for j in range(3): np.add.at(cs,D['F'][:,j],cen);np.add.at(cn,D['F'][:,j],1)
    cs/=np.maximum(cn,1)[:,None];NN=D['N'].copy();lf=D['K']>1.5;NN[lf]=NN[lf]*.3+[0,.7,0];NN/=np.linalg.norm(NN,axis=1)[:,None]+1e-9;pv=V+(cs-V)*.10+NN*.025
    # equal corners are counted once
    def same(p,n):
        k=np.round(np.concatenate([pv[own]*p,NN[own]*n],1)).astype(np.int64);k-=k.min(0);w=k.max(0)+1;h=k[:,0].copy()
        for j in range(1,6): h=h*w[j]+k[:,j]
        _,f,inv=np.unique(h,return_index=True,return_inverse=True);return own[f],inv.ravel()
    # soft light changes slowly: neighbours share it; the edge of the sun does not
    o,gv=same(*((5,3) if fast else (12,4)));e,bad=par(_gi,len(o),lambda a,b,i:(pv[o[a:b]],NN[o[a:b]],16 if fast else 36,3,i+5000),20000);e+=par(_lam,len(o),lambda a,b,i:(pv[o[a:b]],NN[o[a:b]]));e=e[gv];bad=bad[gv];ng=len(o);o,inv=same(50,8);log('corners',len(own),'->',ng,len(o));z=np.zeros(3);s=par(_sun,len(o),lambda a,b,i:(pv[o[a:b]],np.tile(z,(b-a,1)),np.tile(z,(b-a,1)),np.where(lf[o[a:b],None],S['sun'],NN[o[a:b]]),np.zeros(b-a),i+7000,9))
    e=lift(e,L);lit=np.zeros((len(V),4));lit[own,:3]=e;lit[own,3]=s[inv];bd=np.zeros(len(V));bd[own]=bad
    for j in M.inst:
        if j['lm']: continue
        a,b=j['v0'],j['v0']+j['nv'];x=bd[a:b]>.45
        if x.any() and not x.all(): lit[a:b][x]=lit[a:b][~x].mean(0)*[.7,.7,.7,.4]
        if j['li']: lit[a:b]=np.append(np.median(lit[a:b,:3],0),lit[a:b,3].max())
    D['lit']=lit;log('corner light',round(time.time()-t0,1));D['im']=im;D['gi']=gi;D['q']=q;return D
def lift(E,L):
    a,k=L.get('lift',(.32,.26));l=E@np.array([.3,.59,.11]);return E+(a*np.exp(-l/k))[:,None]*np.array(L.get('lt',(1.,.92,.80)))
def walld(M,P,m):
    """metres from floor texels to the nearest solid of the city at knee height"""
    out=np.full(len(P),9.);st=.25;x0,x1,z0,z1=M.X[0],M.X[-1],M.Z[0],M.Z[-1];gx=np.arange(x0,x1,st)+st/2;gz=np.arange(z0,z1,st)+st/2;ix=np.clip(np.searchsorted(M.X,gx)-1,0,M.nx-1);iz=np.clip(np.searchsorted(M.Z,gz)-1,0,M.nz-1)
    y=np.round(P[:,1],1)
    for h in np.unique(y[m]):
        k=m&(y==h);j=int(np.clip(np.searchsorted(M.Y,h+.35)-1,0,M.ny-1));s=M.sol[:,j,:][np.ix_(ix,iz)];d=ndi.distance_transform_edt(~s)*st;a=np.clip(((P[k,0]-x0)/st).astype(int),0,len(gx)-1);b=np.clip(((P[k,2]-z0)/st).astype(int),0,len(gz)-1);out[k]=d[a,b]
    return out
def spread(im,ok,M,q):
    for c in M.charts:
        X,Y=c['X']//q,c['Y']//q;w,h=((c['h'],c['w']) if c['rot'] else (c['w'],c['h']));s=np.s_[Y:Y+h//q,X:X+w//q];o=ok[s]
        if o.all() or not o.any(): continue
        i=ndi.distance_transform_edt(~o,return_distances=False,return_indices=True);im[s]=im[s][i[0],i[1]]
    return im
def smooth(im,ok,M,q=2,sg=.8):
    for c in M.charts:
        X,Y=c['X']//q,c['Y']//q;w,h=((c['h'],c['w']) if c['rot'] else (c['w'],c['h']));s=np.s_[Y:Y+h//q,X:X+w//q];o=ok[s].astype(float)
        if not o.any(): continue
        g=ndi.gaussian_filter(o,sg);a=im[s];im[s]=np.stack([ndi.gaussian_filter(a[...,k]*o,sg)/np.maximum(g,1e-4) for k in range(3)],-1)*(o[...,None]>0)
    return im
if __name__=='__main__':
    import sys,importlib,pickle
    m=importlib.import_module(sys.argv[1]);t=time.time();M=m.layout();M.build();m.pre(M);M.dress(3);m.props(M);print('model',round(time.time()-t,1));D=bake(M,getattr(m,'LOOK',LOOK0),fast=len(sys.argv)>2)
    from PIL import Image
    Image.fromarray((np.clip(D['im'],0,1)*255).astype(np.uint8)).save('../qk/lm.jpg',quality=88,subsampling=0);Image.fromarray((np.sqrt(np.clip(D['gi']/2.,0,1))*255).astype(np.uint8)).save('../qk/gi.jpg',quality=90,subsampling=0)
    for k in ('layers',): pass
    np.savez(sys.argv[1]+'_b.npz',**{k:v for k,v in D.items() if isinstance(v,np.ndarray)});M.charts=[{k:v for k,v in c.items() if k not in('p',)} for c in M.charts]
