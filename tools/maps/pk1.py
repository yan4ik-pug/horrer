"""lamp mast and sandbags in the format of the page"""
import numpy as np,math,json,sys
sys.path.insert(0,'.')
from pk0 import P,prd
import trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
rng=np.random.default_rng(4)
def lathe(m,prof,n=12,c=(0,0),ax=None,jit=0):
    """prof: list of (r,y,color); smooth normals along the profile where the colour tuple has no 4th value"""
    pr=[(r,y) for r,y,_ in prof]
    for i in range(len(prof)-1):
        (r0,y0,c0),(r1,y1,c1)=prof[i],prof[i+1];d=np.array([y1-y0,-(r1-r0)]);d=d/(np.linalg.norm(d)+1e-9)
        for k in range(n):
            a,b=2*math.pi*k/n,2*math.pi*(k+1)/n;o=m.n
            for r,y,t,col in ((r0,y0,a,c0),(r1,y1,a,c1),(r1,y1,b,c1),(r0,y0,b,c0)):
                q=1+jit*(rng.random()-.5);m.V.append(np.array([c[0]+r*math.cos(t),y,c[1]+r*math.sin(t)]));m.N.append(np.array([d[0]*math.cos(t),d[1],d[0]*math.sin(t)]));m.C.append(tuple(np.asarray(col)*q))
            m.F+=[(o,o+1,o+2),(o,o+2,o+3)];m.n+=4
def path(m,pts,rad,col,n=8,cap=True):
    pts=[np.asarray(p,float) for p in pts];T=[]
    for i in range(len(pts)): t=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)];T.append(t/np.linalg.norm(t))
    u=np.cross(T[0],(0,0,1) if abs(T[0][2])<.9 else (1,0,0));u/=np.linalg.norm(u);R=[]
    for t in T: u=u-t*(u@t);u/=np.linalg.norm(u);R.append((u.copy(),np.cross(t,u)))
    for i in range(len(pts)-1):
        for k in range(n):
            a,b=2*math.pi*k/n,2*math.pi*(k+1)/n;o=m.n
            for j,t in ((i,a),(i,b),(i+1,b),(i+1,a)):
                nn=R[j][0]*math.cos(t)+R[j][1]*math.sin(t);m.V.append(pts[j]+nn*rad[j]);m.N.append(nn);m.C.append(tuple(np.asarray(col)*(.82+.18*nn[1])))
            q=np.cross(m.V[o+1]-m.V[o],m.V[o+2]-m.V[o]);m.F+=[(o,o+1,o+2),(o,o+2,o+3)] if q@m.N[o]>0 else [(o,o+2,o+1),(o,o+3,o+2)];m.n+=4
def mast(H=6.9,two=False):
    m=P();st=np.array([.36,.39,.40]);ru=np.array([.31,.235,.185]);dk=np.array([.17,.18,.19])
    m.box(-.19,.19,0,.035,-.19,.19,dk,.008)
    for sx in (-1,1):
        for sz in (-1,1): lathe(m,[(.026,.035,dk),(.026,.062,dk*1.3),(.0,.064,dk*1.4)],6,(sx*.145,sz*.145));lathe(m,[(.012,.06,dk*1.2),(.012,.10,dk*1.5),(0,.102,dk*1.5)],6,(sx*.145,sz*.145))
    # foot, mast with rings, streaks of rust at the seams
    prof=[(.125,.035,ru*.8),(.118,.16,ru*1.1),(.112,.42,st*.86),(.100,.62,st*.95),(.088,.66,st*1.1),(.095,.665,st*1.2),(.095,.70,st*1.2),(.086,.705,ru)]
    y=.705
    while y<H-.9: y+=.62;prof.append((.086-.036*(y/H),y,st*(.92+.14*rng.random())))
    prof+=[(.052,H-.14,st),(.066,H-.135,st*1.15),(.066,H-.03,st*1.15),(.05,H,st*1.2),(0,H+.012,st*1.2)];lathe(m,prof,10,jit=.05)
    # hatch with a lock
    m.box(-.05,.05,.92,1.26,.074,.092,st*.8,.006);m.box(-.012,.012,1.06,1.10,.092,.10,dk,.003)
    for s in ((1,-1) if two else (1,)):
        pts=[(0,H-.10,0),(0,H-.02,s*.18),(0,H+.09,s*.50),(0,H+.14,s*.82)];path(m,pts,[.032,.03,.028,.028],st*.95,8)
        path(m,[(0,H-.62,s*.045),(0,H-.30,s*.24),(0,H+.03,s*.44)],[.012]*3,dk*1.3,6)
        # head: flat housing with a dome of ribs, lens under it
        z0,z1=s*.74,s*1.40;a,b=min(z0,z1),max(z0,z1);y0=H+.075
        m.box(-.135,.135,y0,y0+.075,a,b,st*1.05,.02)
        m.box(-.10,.10,y0+.07,y0+.13,(a+.10 if s>0 else a+.18),(b-.18 if s>0 else b-.10),st*.95,.02)
        for i in range(6): t=a+.17+i*.055;m.box(-.112,.112,y0+.125,y0+.142,t,t+.016,st*1.1,0)
        m.box(-.118,.118,y0-.012,y0+.002,a+.09,b-.05,dk*.8,.004,skip='t')
    return m
def lens(H,two):
    m=P()
    for s in ((1,-1) if two else (1,)):
        a,b=sorted((s*.88,s*1.34));y=H+.0615
        m.quad((-.10,y,a),(.10,y,a),(.10,y,b),(-.10,y,b),(1,1,1),(0,-1,0));m.F=m.F
        for i in range(4): z=a+.06+i*.11;m.quad((-.085,y-.001,z),(.085,y-.001,z),(.085,y-.001,z+.07),(-.085,y-.001,z+.07),(.80,.80,.76),(0,-1,0))
    return m
# ---------------------------------------------------------------- sandbags
def bag(L=.33,W=.215,H=.098,seed=0):
    r=np.random.default_rng(seed);nu,nv=15,18;U=np.linspace(-1,1,nu);U=np.sign(U)*np.abs(U)**.72;V=np.arange(nv)/nv*2*math.pi;G=np.zeros((nu,nv,3));S=np.zeros((nu,nv))
    ph=r.random(8)*6.28
    for i,u in enumerate(U):
        e=max(0.,1-abs(u)**4.2);hh=H*(.10+.90*e**.55);ww=W*(.80+.20*e**.5)
        for j,v in enumerate(V):
            c,s=math.cos(v),math.sin(v);p=2/3.1;z=ww*math.copysign(abs(c)**p,c);y=hh*math.copysign(abs(s)**(2/2.3),s)
            # folds that run from the sewn ends, dents of the sand
            f=max(0,abs(u)-.45)/.55;w=.012*f*(1-f*.6)*math.sin(v*7+ph[0]+u*2)+.007*f*math.sin(v*11+ph[1]);d=.008*math.sin(3.1*u+ph[2])*math.cos(2*v+ph[3])+.006*math.sin(5.3*u+ph[4]+v)
            k=1+(w+d)/max(.04,math.hypot(z,y));G[i,j]=(L*u*(1-.02*math.cos(2*v)),y*k,z*k);S[i,j]=w*18+d*9
    # slack of the ends
    G[...,1]-=.018*np.abs(U[:,None])**3
    V_=G.reshape(-1,3);F=[]
    for i in range(nu-1):
        for j in range(nv): a,b,c,d=i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j;F+=[(a,b,c),(a,c,d)]
    # ends
    V_=np.vstack([V_,[[-L*1.005,-.018,0],[L*1.005,-.018,0]]]);n=nu*nv
    for j in range(nv): F+=[(n,(j+1)%nv,j),(n+1,(nu-1)*nv+j,(nu-1)*nv+(j+1)%nv)]
    F=np.array(F);t=trimesh.Trimesh(V_,F,process=False)
    if t.volume<0: F=F[:,::-1]
    sh=np.append(S.ravel(),[0,0]);seam=np.append(np.repeat((np.abs(U)>.93)*1.,nv),[1,1]);return V_,F,sh,seam
def rot(a,ax): c,s=math.cos(a),math.sin(a);return np.array({'y':[[c,0,s],[0,1,0],[-s,0,c]],'x':[[1,0,0],[0,c,-s],[0,s,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def sandbags():
    A,B=.33,.098;VV,FF,CC=[],[],[];n=0;lay=[[-.67,0,.67],[-.99,-.335,.335,.99],[-.67,0,.67],[-.40,.27]];cols=[(.63,.545,.40),(.57,.50,.365),(.66,.585,.445),(.53,.48,.36),(.60,.51,.36)]
    for r,xs in enumerate(lay):
        for i,x in enumerate(xs):
            hl=r==1 and abs(x)>.9;v,f,sh,se=bag(L=.17 if hl else .345,seed=r*7+i);y=.092+r*.172
            M=rot(rng.normal(0,.045),'y')@rot(rng.normal(0,.03),'z')@rot(rng.normal(0,.05),'x');xx=x*(.90 if hl else 1)
            v=v@M.T+[xx+rng.normal(0,.012),y+rng.normal(0,.004),(.04-r*.022)+rng.normal(0,.014)]
            v[:,1]=np.maximum(v[:,1],.002);c=np.array(cols[rng.integers(5)])*(1+rng.normal(0,.03));c=c[None]*(1+sh[:,None]*.55-.22*se[:,None]);VV.append(v);FF.append(f+n);CC.append(c);n+=len(v)
    V,F,C=np.vstack(VV),np.vstack(FF),np.vstack(CC);t=trimesh.Trimesh(V,F,process=False);N=t.vertex_normals.copy()
    # light from above with neighbours, ground and the wall behind
    g=trimesh.Trimesh([[-4,0,-4],[4,0,-4],[4,0,4],[-4,0,4],[-4,0,-.30],[4,0,-.30],[4,4,-.30],[-4,4,-.30]],[[0,2,1],[0,3,2],[4,5,6],[4,6,7]],process=False);sc=RayMeshIntersector(trimesh.util.concatenate([t,g]))
    D=rng.normal(size=(96,3));D/=np.linalg.norm(D,axis=1)[:,None];occ=np.zeros(len(V));w=np.zeros(len(V))
    for d in D:
        dt=N@d;k=dt>.08;ww=dt[k]*(.55+.45*max(d[1],0));h=sc.intersects_any(V[k]+N[k]*.006,np.tile(d,(k.sum(),1)));occ[k]+=ww*~h;w[k]+=ww
    ao=occ/np.maximum(w,1e-6);C=C*(.30+.80*ao[:,None])
    # only what can be seen
    m=P();m.V=list(V);m.N=list(N);m.C=[tuple(c) for c in np.clip(C,0,1)];m.F=[tuple(q) for q in F];m.n=len(V);return m
def drop(m,f):
    V,N,C,F=m.arr();k=f(V[F]);F=F[~k];u=np.unique(F);mp=-np.ones(len(V),int);mp[u]=np.arange(len(u));q=P();q.V=list(V[u]);q.N=list(N[u]);q.C=[tuple(c) for c in C[u]];q.F=[tuple(t) for t in mp[F]];q.n=len(u);return q
if __name__=='__main__':
    o={}
    for k,m in (('mast1',mast()),('mast2',mast(5.95,True)),('mastL1',lens(6.9,False)),('mastL2',lens(5.95,True)),('sandbags',drop(sandbags(),lambda t:(t[:,:,2]<-.17).all(1)|(t[:,:,1]<.012).all(1)))):
        # winding by the normals
        V,N,C,F=m.arr();q=np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),N[F].sum(1));F[q<0]=F[q<0][:,::-1];m.F=[tuple(t) for t in F]
        d=prd(m);o[k]=d;print(k,d['n'],d['t']//3,V.min(0).round(2),V.max(0).round(2))
    json.dump(o,open('pk1.json','w'))
