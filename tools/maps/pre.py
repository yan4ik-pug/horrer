"""quick pictures of models and maps with their materials"""
import numpy as np,math,os,sys
from geo import *
from rt import RT
from PIL import Image
from multiprocessing import Pool
TX={}
def texs(q=2):
    for k in LAY:
        if k not in TX:
            d=np.load(tfile(k));c=np.asarray(Image.fromarray(d['c']).resize((1024//q,1024//q),Image.BOX)).astype(np.float32)/255;h=np.asarray(Image.fromarray(d['h']).resize((1024//q,1024//q),Image.BOX)).astype(np.float32)/255;TX[k]=(c,h)
S={}
def shade(a):
    o,d=a;g,rt,sun,sky=S['g'],S['rt'],S['sun'],S['sky'];p,t,u,v=rt.hit(o,d);n=len(o);out=sky(d);h=np.where(p>=0)[0]
    if not len(h): return out
    p,t,u,v=p[h],t[h],u[h][:,None],v[h][:,None];F=g.F[p];w=1-u-v;ip=lambda A:A[F[:,0]]*w+A[F[:,1]]*u+A[F[:,2]]*v;P=o[h]+d[h]*t[:,None];N=ip(g.N);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;gn=np.cross(g.V[F[:,1]]-g.V[F[:,0]],g.V[F[:,2]]-g.V[F[:,0]]);gn/=np.linalg.norm(gn,axis=1)[:,None]+1e-12;gb=(gn*d[h]).sum(1)>0;bk=gb
    U=ip(g.U);T=ip(g.T);L=g.L[F[:,0]];B=g.B[F[:,0]];K=g.K[F[:,0]];c=np.zeros((len(h),3));al=np.ones(len(h))
    for i,k in enumerate(LAY):
        m=L==i
        if m.any(): X=TX[k];q=X[0].shape[0];uv=U[m]/TILE[k];x=(uv[:,0]%1*q).astype(int)%q;y=((1-uv[:,1]%1)*q).astype(int)%q;c[m]=X[0][y,x];al[m]=X[1][y,x] if k=='atl' else 1
    alb=np.clip(c*T,0,1.2)**2;off=P+gn*np.where(gb,-1,1)[:,None]*3e-3;vis=~rt.occ(off,np.tile(sun,(len(h),1)));ndl=np.clip((N*sun).sum(1),0,1)*vis;r=np.random.default_rng(len(h));q=S['ao'];amb=np.zeros((len(h),3))
    for _ in range(q):
        D=r.normal(size=(len(h),3));D/=np.linalg.norm(D,axis=1)[:,None];D+=N*1.001;D/=np.linalg.norm(D,axis=1)[:,None]+1e-9;f=~rt.occ(off,D);amb+=np.where(f[:,None],np.array([.50,.62,.86])*(.55+.6*np.clip(D[:,1],0,1))[:,None],np.array([.34,.26,.18])*.42)
    amb/=max(q,1);col=alb*(ndl[:,None]*np.array([1,.9,.76])*2.1+amb);em=K<0;col[em]=alb[em]*3;gl=np.clip(K,0,1);R=d[h]-2*(d[h]*N).sum(1)[:,None]*N;fr=.05+.95*(1-np.abs((d[h]*N).sum(1)))**5;col+=sky(R)*(gl*fr)[:,None]*.8;x=col*.9;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14)
    f=np.clip(t/S['fog'],0,1)[:,None]**1.5*.75;x=np.sqrt(np.clip(x,0,1));x=x*(1-f)+out[h]*f;out[h]=x;tr=(al<.5)|bk
    if tr.any() and S['dp']<6:
        S['dp']+=1;out[h[tr]]=shade((P[tr]+d[h][tr]*2e-3,d[h][tr]));S['dp']-=1
    return out
def sky_(d):
    y=np.clip(d[:,1],0,1)[:,None];return np.array([.86,.80,.70])*(1-y)**5+np.array([.36,.56,.82])*(1-(1-y)**5)
def cam(o,yaw,pitch,W_,H_,fov,ss=1):
    w,h=W_*ss,H_*ss;y,p=math.radians(yaw),math.radians(pitch);f=np.array([-math.sin(y)*math.cos(p),math.sin(p),-math.cos(y)*math.cos(p)]);r=np.cross(f,(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f);X,Y=np.meshgrid((np.arange(w)+.5)/w*2-1,1-(np.arange(h)+.5)/h*2);k=math.tan(math.radians(fov/2));d=(f+r*(X[...,None]*k*w/h)+u*(Y[...,None]*k)).reshape(-1,3);d/=np.linalg.norm(d,axis=1)[:,None];return np.tile(np.array(o,float),(len(d),1)),d
def init(g,sun=(-.55,.72,.42),ao=6,fog=260,q=2,bk=1.):
    texs(q);g.fin();s=np.array(sun,float);S.update(g=g,rt=RT(g.V,g.F),sun=s/np.linalg.norm(s),sky=sky_,ao=ao,fog=fog,dp=0,bk=bk)
def shots(L,W_,H_,cols,file,ss=2,scale=None):
    """L: (eye, yaw, pitch, fov)"""
    R=[]
    for o,y,p,f in L:
        a,d=cam(o,y,p,W_,H_,f,ss);n=len(a);m=16;R+=[(a[i::m],d[i::m]) for i in range(m)]
    with Pool(4) as p: Q=p.map(shade,R,chunksize=2)
    rows=(len(L)+cols-1)//cols;A=np.zeros((rows*H_,cols*W_,3),np.uint8)
    for j in range(len(L)):
        n=W_*ss*H_*ss;im=np.zeros((n,3));
        for i in range(16): im[i::16]=Q[j*16+i]
        T=(np.clip(im,0,1)*255).astype(np.uint8).reshape(H_*ss,W_*ss,3);T=np.asarray(Image.fromarray(T).resize((W_,H_),Image.LANCZOS));A[j//cols*H_:j//cols*H_+H_,j%cols*W_:j%cols*W_+W_]=T
    Image.fromarray(A).save(file,quality=90)
def around(m,yaw,pitch,fov=28,zoom=1.):
    lo,hi=m;c=(lo+hi)/2;R=np.linalg.norm(hi-lo)/2/zoom;D=R/math.tan(math.radians(fov/2))*1.02;y,p=math.radians(yaw),math.radians(pitch);return c+np.array([math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)])*D,yaw,-pitch,fov
def sheet(items,file,wall=True,cols=6,size=260,yaw=28,pitch=12,ao=6):
    """models side by side on a wall or on the ground"""
    g=G();L=[];x=0
    for m,opt in items:
        m.fin();lo,hi=m.V.min(0),m.V.max(0);w=hi[0]-lo[0];x+=max(w/2,1.5)+4;g.join(m,mv(x,0,0))
        q=around((np.array([x+lo[0],lo[1],lo[2]]),np.array([x+hi[0],hi[1],hi[2]])),opt.get('yaw',yaw),opt.get('pitch',pitch),zoom=opt.get('zoom',1.05));L.append(q)
        if wall:
            h=opt.get('hole');a,b=x-max(w/2,1.5)-2,x+max(w/2,1.5)+2;y0,y1=lo[1]-1.5,hi[1]+1.5
            if h: R=[(a,h[0]+x,y0,y1),(h[1]+x,b,y0,y1),(h[0]+x,h[1]+x,y0,h[2]),(h[0]+x,h[1]+x,h[3],y1)]
            else: R=[(a,b,y0,y1)]
            for u0,u1,v0,v1 in R: g.quad((u0,v0,0),(u1,v0,0),(u1,v1,0),(u0,v1,0),'plaster',hx('e6cda0'),uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
        x+=max(w/2,1.5)+4
    if not wall: g.quad((-20,0,30),(x+20,0,30),(x+20,0,-30),(-20,0,-30),'pave' if 'pave' in LI else 'slab',W)
    init(g,ao=ao);shots(L,size,size,cols,file)
