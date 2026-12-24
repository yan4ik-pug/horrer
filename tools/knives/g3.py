"""The hand on a knife: many places are tried, the one where all fingers lie round the handle wins. python3 g3.py kt [n]"""
import sys,os,time,json
os.chdir('/tmp/claude-0/s/820588600785/scratchpad/fp');sys.path[:0]=['/tmp/claude-0/s/820588600785/scratchpad/fp','/tmp/claude-0/s/820588600785/scratchpad/kf']
import hand
from hand import *
import gunsdf,trimesh
from multiprocessing import Pool
K='/tmp/claude-0/s/820588600785/scratchpad/kf/'
def kmesh(kt): z=np.load(K+f'kg_{kt}.npz');return trimesh.Trimesh(z['P'],z['F'],process=False)
def ksdf(kt,h=.0012,pad=.045):
    """inside = between the first and the last surface on a line across the knife: a knife is a plate, holes stay holes"""
    import pickle;f=K+f'sdf_{kt}.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>max(os.path.getmtime(K+f'kg_{kt}.npz'),1.): return pickle.load(open(f,'rb'))
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
    m=kmesh(kt);z0={0:-.05,1:-.06,2:-.06,3:-.06,4:-.04,5:-.05,6:-.06,7:-.06}[kt];V=m.vertices;lo,hi=V.min(0),V.max(0);lo[2]=z0;s=Sdf.__new__(Sdf);s.lo=lo-pad;s.h=h;n=np.ceil((hi-lo+2*pad)/h).astype(int)+1;s.n=n
    y,z=np.meshgrid(s.lo[1]+np.arange(n[1])*h+1e-5,s.lo[2]+np.arange(n[2])*h+1.3e-5,indexing='ij');O=np.stack([np.full(y.size,-1.),y.ravel(),z.ravel()],1);D_=np.tile([1.,0,0],(len(O),1));loc,ir,_=RI(m).intersects_location(O,D_,multiple_hits=True);a=np.full(len(O),9.);b=np.full(len(O),-9.);np.minimum.at(a,ir,loc[:,0]);np.maximum.at(b,ir,loc[:,0]);k=O[:,2]<z0;a[k]=9;b[k]=-9
    x=(s.lo[0]+np.arange(n[0])*h)[:,None];ins=((x>=a[None]-h*.5)&(x<=b[None]+h*.5)).reshape(n[0],n[1],n[2]);s.d=((gunsdf.distance_transform_edt(~ins)-.5)*(~ins)-(gunsdf.distance_transform_edt(ins)-.5)*ins).astype(np.float32)*h;s.m=None;s.ins=None;pickle.dump(s,open(f,'wb'));return s
# place of the knife in the view: right, up, back, blade up, turned to the left, roll
B0={0:[.13,-.115,-.40,.40,.95,-.1],1:[.13,-.115,-.40,.40,.95,-.1],2:[.12,-.115,-.38,.35,1.05,-.15],3:[.13,-.115,-.40,.30,.75,-1.25],4:[.13,-.115,-.40,.40,.95,-.1],5:[.13,-.115,-.40,.40,.95,-.1],6:[.14,-.12,-.42,.36,.95,-.1],7:[.13,-.115,-.40,.40,.95,-.1]}
def Rv(B): return ry(B[4])@rx(B[3])@rz(B[5])
EL=np.array([.30,-.46,.06])
def handle(kt):
    """direction of the handle to the blade and its middle at the grip"""
    P=np.load(K+f'kg_{kt}.npz');V,F=P['P'],P['F']
    from kgeo import prof
    a,b={0:(.022,.095),1:(-.010,.085),2:(.000,.070),4:(.012,.100),5:(.010,.100),6:(-.012,.062),7:(.018,.098)}[kt];zs=np.linspace(a,b,25);lo,hi=prof(V,F,zs);c=(lo+hi)/2;k=np.polyfit(zs,c,1);u=nrm([0,-k[0],-1.]);zm=(a+b)/2;return u,np.array([0,np.polyval(k,zm),zm]),(a,b)
def score(r,L,cw):
    e=0;tot=[]
    for i in range(4):
        if not isinstance(L[i],list): e+=3;continue
        e+=sum(w*(1-np.exp(-(max(0,x)/3.)**2)) for w,x in zip((.35,1.1,1.5),L[i]));p=r.pose[i];b=sum(p[1:]);tot.append(b);e+=max(0,(185-b)/60)**2*.6+max(0,(b-262)/30)**2;e+=max(0,(28-p[1])/20)**2*.5+max(0,(p[3]-62)/20)**2*.3
    for i in range(3): e+=.7*sum(((a-b)/25.)**2 for a,b in zip(r.pose[i][1:],r.pose[i+1][1:]))
    X=P[PALM];d=r.sdf(r.w(X*[r.side,1,1]));n=(d<.0018).mean();e+=1.5*np.exp(-n/.05)
    return e+6*max(0,.985-cw)*10,n
PALM=np.flatnonzero((GR==-1)&(P[:,1]<.004)&(P[:,2]>.02))[::3]
def one(a):
    kt,th,phi,zz,sl,cfg=a;S=SD;u,q,_=handle(kt);u=nrm(u);R=Rv(cfg.get('B',B0[kt]));E=R.T@(EL-np.array(cfg.get('B',B0[kt])[:3]))
    t=np.radians(th);s_=nrm(np.array([0,1,0])-u*u[1]);b=np.cos(t)*np.array([1.,0,0])+np.sin(t)*s_;fr=frame(u,b,a=0,phi=phi);r=Grip(S,1,fr,(0,-.030,zz),q+u*sl,cfg.get('sc',1.),al=cfg.get('al',.0018));L=[]
    r.press(-r.b);sp=cfg.get('sp',(4,1,-3,-7))
    for i in range(4): L.append(r.close(i,spread=sp[i]))
    r.wrist(E,bend=(-46,40),turn=(-32,24));d=nrm(r.R.T@(E-r.t));cw=rig.ry(-r.pose[5][1]*D)@rig.rx(-r.pose[5][0]*D)@np.array([0,0,-1.])@d;e,n=score(r,L,cw);return e,(th,phi,zz,sl),r.out(),L,round(float(cw),3),round(float(n),3)
def init(kt):
    global SD,P,N,I,W,T,S_,GR,SA,PALM
    SD=ksdf(kt)
def search(kt,cfg={},grid=None):
    ksdf(kt);g=grid or [(kt,th,phi,zz,sl,cfg) for th in (35,50,65,80) for phi in (12,24,36) for zz in (.062,.070,.078,.086) for sl in (-.004,.004)]
    with Pool(4,init,(kt,)) as p: O=p.map(one,g,chunksize=2)
    O.sort(key=lambda o:o[0]);return O
def refine(kt,best,cfg={}):
    th,phi,zz,sl=best;g=[(kt,th+a,phi+b,zz+c,sl+d,cfg) for a in (-7,0,7) for b in (-5,0,5) for c in (-.004,0,.004) for d in (-.003,.003)];return search(kt,cfg,g)
def thumbs(kt,o,side='saber',dT=(0,0,0)):
    """the thumb: along the side of the handle to the blade, or bent over the first finger"""
    S=ksdf(kt);r=Grip.__new__(Grip);r.sdf=S;r.side=1;r.sc=o['sc'];r.R=np.array(o['R']).reshape(3,3);r.x,r.b,r.f=r.R[:,0],r.R[:,1],r.R[:,2];r.t=np.array(o['t']);r.al=.0018;r.pose=[list(p) for p in o['pose']];u,q,(a,b)=handle(kt);u=nrm(u)
    if side=='saber': T=q+u*.044+np.array([-.010,.004,0]);e=r.thumb(T+np.array(dT),p0=(28,-24,-72,0,14,16),k=.6)
    else:
        # the hand itself is a wall too
        mk=trimesh.Trimesh(r.verts(LP,LI,LW_),LF,process=False);dm=LI[LF[:,0],0];f=LF[(dm<OFS[4])&(dm>0)];m=trimesh.Trimesh(mk.vertices,f,process=False);s2=Sdf.__new__(Sdf);Sdf.build(s2,m,.002,.03);r.sdf=lambda p:np.minimum(S(p),s2(p));T=q+u*.022+np.array([-.020,-.010,0]);e=r.thumb(T+np.array(dT),p0=(34,-34,-80,0,26,34),k=.6);r.sdf=S
    return r,round(float(e),2)
if __name__=='__main__':
    for kt in map(int,sys.argv[1:]):
        t=time.time();g=[(kt,th,phi,zz,sl,{}) for th in (70,88) for phi in (20,32) for zz in (.072,.082) for sl in (-.005,.005)];O=search(kt,{},g);a,b,c,d=O[0][1]
        O=sorted(O[:5]+search(kt,{},[(kt,a+i,b+j,c+k,d+m,{}) for i in (-8,0,8) for j in (-5,0,5) for k in (-.004,0,.004) for m in (0,)]),key=lambda o:o[0])
        for o in O[:3]: print(kt,round(o[0],2),[round(x,3) for x in o[1]],'cw',o[4],'palm',o[5],[[int(round(x)) for x in p] for p in o[2]['pose'][:4]],o[3])
        json.dump(O[:12],open(K+f's_{kt}.json','w'));print(round(time.time()-t,1),'s',flush=True)
