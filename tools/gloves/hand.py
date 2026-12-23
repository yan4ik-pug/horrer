"""Puts the hands on the weapons: the palm is placed by a rule, the fingers close until they touch."""
import numpy as np,json,os,sys,time
import rig
from rig import *
from gunsdf import Sdf,mesh,tris,NAME
from scipy.optimize import minimize
def nrm(v): v=np.asarray(v,float);return v/np.linalg.norm(v)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
if not os.path.exists('pts.npz'):
    from glow import weights,top4
    z=np.load('hi.npz');rg=np.random.default_rng(1);V,N=z['V'],z['N'];i=rg.choice(len(V),14000,replace=False);P=V[i].astype(float);W=weights(P);I,b=top4(W);import gshape as G;F=G.ev(P,full=True)['F'];np.savez('pts.npz',P=P,N=N[i],I=I,W=b/255.,T=W.argmax(1),S=np.stack([F[q]['s'] for q in range(5)],1))
z=np.load('pts.npz');P,N,I,W,T,S_=z['P'],z['N'],z['I'],z['W'],z['T'],z['S'];GR=np.searchsorted(OFS,T,side='right')-1 # 0..4 fingers, 5 the wrist
for i in range(4): GR[(T==OFS[i])]=-1
GR[(T==OFS[5])]=-1 # -1 the palm
KS=[KN[i] for i in range(5)];J2=[np.cumsum(FG[i]['L']) for i in range(4)]+[np.cumsum(TB['L'])]
SA=np.where((GR>=0)&(GR<5),S_[np.arange(len(P)),np.clip(GR,0,4)],0.) # place along the finger
def fmat(i,p):
    A=axis(i,p);o=[]
    for x in KN[i]: c0,r0=at(RA[i],x);c,r=at(A,x);M=r@r0.T;o.append(np.c_[M,c-M@c0])
    return np.array(o),A
RA0=[[at(RA[i],x) for x in KN[i]] for i in range(5)]
def fpts(i,p,m,side):
    """dots m of finger i in the pose p, hand frame"""
    A=axis(i,p);B=np.zeros((NB,3,4));B[0]=np.eye(3,4)
    for k,x in enumerate(KN[i]): c0,r0=RA0[i][k];c,r=at(A,x);M=r@r0.T;B[OFS[i]+k]=np.c_[M,c-M@c0]
    for k in range(NB):
        if not OFS[i]<=k<OFS[i+1] and k: B[k]=np.eye(3,4)
    M=(B[I[m]]*W[m][:,:,None,None]).sum(1);X=np.einsum('nij,nj->ni',M[:,:,:3],P[m])+M[:,:,3];n=np.einsum('nij,nj->ni',M[:,:,:3],N[m])
    if side<0: X=X*[-1,1,1];n=n*[-1,1,1]
    return X,n
def frame(u,right,a=28,phi=25,side=1):
    """u - the handle, up to the thumb; right - where the back of the hand looks at a=0; a - turned to the wrist side around the handle; phi - the handle lies diagonally in the palm"""
    u=nrm(u);r=np.asarray(right,float);r=nrm(r-(r@u)*u);v=np.cross(u*side,r) # forward: along the fingers at a=0
    a,phi=np.radians(a),np.radians(phi);b=np.cos(a)*r-np.sin(a)*v;v=np.cos(a)*v+np.sin(a)*r;return np.cos(phi)*u-np.sin(phi)*v,b,np.sin(phi)*u+np.cos(phi)*v
class Grip:
    def __init__(s,sdf,side,fr,ref,q,sc=1.,al=.0014):
        """fr = (to the thumb, out of the back, along the fingers) in the gun frame; ref (hand frame, right hand) lies at q (gun frame)"""
        s.sdf=sdf;s.side=side;s.sc=sc;s.x,s.b,s.f=fr;s.R=np.stack([s.x*side,s.b,s.f],1);s.al=al;ref=np.array(ref,float)*[side,1,1];s.t=np.asarray(q,float)-s.R@ref*sc;s.pose=[[3,30,40,20],[0,30,40,20],[-2,30,40,20],[-5,30,40,20],[30,-10,-55,0,10,12],[0,0,0]]
        assert np.linalg.det(s.R)>.99
    def w(s,X): return X@s.R.T*s.sc+s.t
    def press(s,d,far=.05,back=.03,cnt=3,only=None):
        """slides the hand along d (gun frame) until the palm touches"""
        d=nrm(d);m=np.flatnonzero((GR==-1)&(P[:,2]>-.002)&(P[:,1]<.006)) if only is None else only;X0=s.w(P[m]*[s.side,1,1])
        for t in np.arange(-back,far,.0005):
            if (s.sdf(X0+d*t)<-s.al).sum()>=cnt: break
        s.t=s.t+d*(t-.0005);return round(t*1000,1)
    def ftry(s,i,p,m):
        X,n=fpts(i,p,m,s.side);d=s.sdf(s.w(X));return X,n,d
    def close(s,i,**kw):
        """closes the finger from a few half-open poses and keeps the one that lies on the weapon best"""
        best=None
        for st in ((0,4,2),(12,38,20),(25,55,30),(40,70,38)):
            r=s.close1(i,start=st,**kw)
            if r is None: continue
            e=max(0,r[0])*.5+max(0,r[1])+1.5*max(0,r[2])
            if best is None or e<best[0]-1.5: best=(e,list(s.pose[i]),r)
        if best is None: s.pose[i]=[s.pose[i][0] if kw.get('spread') is None else kw['spread'],0,4,2];return 'blocked'
        s.pose[i]=best[1];return best[2]
    def close1(s,i,rate=(1.,1.12,.62),start=(0,4,2),lim=(90,106,66),spread=None,step=1.5,sink=None):
        """the finger closes joint by joint: what has touched stops"""
        al=s.al if sink is None else sink;m=np.flatnonzero((GR==i)&(SA>-.002));J=J2[i];sa=SA[m];seg=[np.flatnonzero((sa>a)&(sa<b)) for a,b in ((.006,J[0]-.003),(J[0]+.002,J[1]-.003),(J[1]+.002,9))];sp=s.pose[i][0] if spread is None else spread;q=np.array(start,float);on=np.ones(3,bool);rate=np.array(rate);lim=np.array(lim,float)
        X,n,d=s.ftry(i,(sp,*q),m)
        if any((d[g]<-al).sum()>=2 for g in seg): return None
        while on.any():
            q1=np.where(on,np.minimum(q+rate*step,lim),q);X,n,d=s.ftry(i,(sp,*q1),m);hit=-1
            for k in range(3):
                if (d[seg[k]]<-al).sum()>=2: hit=k
            if hit<0: q=q1;on&=q<lim-1e-6;continue
            on0=on.copy();on[:hit+1]=False
            if not on0[:hit+1].any() and on.any(): on[:]=False # a nearer part is held already, the farther joints alone push it in
        s.pose[i]=[sp,*q];X,n,d=s.ftry(i,s.pose[i],m);return [round(float(d[g].min())*1000,1) for g in seg]
    def reach(s,i,T,dirn=None,p0=(0,30,45,20),lim=((-8,86),(0,100),(0,62)),k_pen=1.,pad=(.35,.85),spr=(-14,14)):
        """the pad of the finger goes to the dot T (gun frame)"""
        m=np.flatnonzero((GR==i)&(SA>-.002));J=J2[i];sa=SA[m];pd=np.flatnonzero((sa>J[1]+(J[2]-J[1])*pad[0])&(sa<J[1]+(J[2]-J[1])*pad[1])&(N[m][:,1]<-.75));T=np.asarray(T,float)
        def E(v):
            X,n,d=s.ftry(i,tuple(v),m);c=s.w(X[pd].mean(0)[None])[0];pen=np.maximum(0,-d-s.al);e=((c-T)**2).sum()/.004**2+(pen**2).sum()*k_pen*3e5/len(m)*30;e+=((v[0]-p0[0])/16)**2*.3+sum((max(0,a-v[k+1])**2+max(0,v[k+1]-b)**2)*.05 for k,(a,b) in enumerate(lim))+(max(0,spr[0]-v[0])**2+max(0,v[0]-spr[1])**2)*.05+.05*((v[3]-.6*v[2])/20)**2
            if dirn is not None: e+=1.2*(1-(s.R@n[pd].mean(0))@nrm(dirn))
            return e
        best=None
        for st in (p0,(p0[0],p0[1]*.5,p0[2]*1.4,p0[3]),(p0[0],p0[1]*1.5,p0[2]*.6,p0[3])):
            r=minimize(E,st,method='Nelder-Mead',options=dict(maxiter=300,xatol=.2,fatol=1e-4,initial_simplex=np.array([st]*5)+np.vstack([np.zeros(4),np.diag([6,12,14,10])])))
            if best is None or r.fun<best.fun: best=r
        s.pose[i]=list(best.x);return best.fun
    def thumb(s,T=None,p0=(26,-26,-64,0,16,22),want=1.,k=.35,dirn=None,lim=((-5,62),(-62,14),(-110,-20),(-12,30),(-8,62),(-14,72)),reg=1.):
        """the thumb lies on the weapon: its pad near T if given"""
        i=4;m=np.flatnonzero((GR==4)&(SA>.012));sa=SA[m];J=J2[4];p0=np.array(p0,float);pd=np.flatnonzero((sa>J[1]+.004)&(sa<J[1]+.026)&(N[m]@np.array([.64,-.70,.3])<-.55)) if False else None
        # the side of the thumb that touches: opposite to its pad with armour
        c=[at(RA[4],x) for x in (.090,)][0];pn=-(c[1][:,1]);pd=np.flatnonzero((sa>J[1]+.004)&(sa<J[1]+.026)&(N[m]@pn>.75));mid=np.flatnonzero((sa>J[0]+.004)&(sa<J[1]-.002)&(N[m]@pn>.5));Tt=None if T is None else np.asarray(T,float)
        def E(v):
            X,n,d=s.ftry(i,tuple(v),m);pen=np.maximum(0,-d-s.al);e=(pen**2).sum()*3e5/len(m)*30+want*(max(0,d[pd].min())/.008)**2+.35*want*(max(0,d[mid].min())/.012)**2;e+=reg*(((v-p0)/np.array([22,22,26,14,22,26]))**2).sum()*.10+sum((max(0,a-v[q])**2+max(0,v[q]-b)**2)*.05 for q,(a,b) in enumerate(lim))
            if Tt is not None: c=s.w(X[pd].mean(0)[None])[0];e+=k*((c-Tt)**2).sum()/.008**2
            if dirn is not None: e+=1.5*(1-(s.R@n[pd].mean(0))@nrm(dirn))
            return e
        best=None
        for d0 in (0,1,2):
            st=p0+np.array([[0,0,0,0,0,0],[8,10,-10,0,14,10],[-10,-12,8,0,-6,16]][d0]);r=minimize(E,st,method='Nelder-Mead',options=dict(maxiter=520,xatol=.3,fatol=1e-4,initial_simplex=np.array([st]*7)+np.vstack([np.zeros(6),np.diag([9,9,12,5,14,16])])))
            if best is None or r.fun<best.fun: best=r
        s.pose[4]=list(best.x);return best.fun
    def wrist(s,E,bend=(-38,42),turn=(-24,20),roll=0.,tw=1.):
        """the forearm looks at the elbow E (gun frame): bend and turn of the wrist inside its limits"""
        d=nrm(s.R.T@(np.asarray(E,float)-s.t));d=d*[s.side,1,1];turn_=np.degrees(np.arctan2(-d[0],-d[2]))*-1 ;b=np.degrees(np.arcsin(np.clip(d[1],-1,1)))
        # bones(): M=ry(-t)rx(-b)rz(w) moves the cuff: -z -> direction
        def dirv(b,t): return rig.ry(-t*D)@rig.rx(-b*D)@np.array([0,0,-1.])
        r=minimize(lambda v: ((dirv(*v)-d)**2).sum()+(max(0,bend[0]-v[0])**2+max(0,v[0]-bend[1])**2+max(0,turn[0]-v[1])**2+max(0,v[1]-turn[1])**2)*.01,[0,0],method='Nelder-Mead',options=dict(maxiter=300));s.pose[5]=[float(r.x[0]),float(r.x[1]),float(roll)];return dirv(*r.x)@d
    def verts(s,Pm,Im,Wm,Nm=None):
        X=pose_pts(Pm,Im,Wm,s.pose);return s.w(X*[s.side,1,1])
    def stat(s):
        X=pose_pts(P,I,W,s.pose)*[s.side,1,1];d=s.sdf(s.w(X));return {k:(round(float(d[GR==g].min())*1000,1),int((d[GR==g]<-.0035).sum())) for k,g in (('palm',-1),('ind',0),('mid',1),('ring',2),('lit',3),('thumb',4),('cuff',5))}
    def out(s): return dict(R=[round(float(v),5) for v in s.R.ravel()],t=[round(float(v),5) for v in s.t],sc=s.sc,pose=[[round(float(v),1) for v in p] for p in s.pose])
LT=np.load('lt.npz');LP,LI,LW_,LF=LT['P'].astype(float),LT['I'],LT['W']/255.,LT['F']
def shade(M,O,Dv,shp,col,nrm_=None):
    import trimesh
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
    t=RI(M).intersects_first(O,Dv);n=M.face_normals[t];n=np.where((n*Dv).sum(1)[:,None]>0,-n,n);L=nrm([.35,.8,.45]);c=.34+.5*np.clip(n@L,0,1)+.22*np.clip(-(n*Dv).sum(1),0,1);C=col[t]*c[:,None];C[t<0]=[.13,.14,.17];return (np.clip(C,0,1)*255).astype(np.uint8).reshape(*shp,3)
VWS=None
def look(k,Gs,path,B=(.125,-.17,-.33,.05),fov=48,extra=None,W_=870,H_=414,aim=None):
    """first-person picture, from the left, from the right, from below and from the front"""
    import trimesh
    from PIL import Image
    gm=mesh(k);V=[gm.vertices];F=[gm.faces];C=[np.tile([.42,.43,.46],(len(gm.faces),1))];o=len(gm.vertices)
    for g,c in Gs:
        X=g.verts(LP,LI,LW_);f=LF if g.side>0 else LF[:,::-1];V.append(X);F.append(f+o);cc=np.tile(np.array(c,float),(len(f),1));dm=LI[LF[:,0],0];cc[(dm>0)&(dm<OFS[4])]*=1.0;cc[(dm>=OFS[4])&(dm<OFS[5])]*=[1.,.85,.7];C.append(cc);o+=len(X)
        # forearm: a cone from the cuff to the elbow
        Bn=bones(g.pose)[-1];p0=g.w(((Bn[:,:3]@np.array([0,-.002,-.040])+Bn[:,3])*[g.side,1,1])[None])[0];p1=g.w(((Bn[:,:3]@np.array([0,-.002,-.300])+Bn[:,3])*[g.side,1,1])[None])[0];cy=trimesh.creation.cone(.05,1) if False else trimesh.creation.cylinder(1,1,sections=14);cv=cy.vertices.copy();ax=nrm(p1-p0);u=nrm(np.cross(ax,[0,1,.1]));v=np.cross(ax,u);tt=cv[:,2]+.5;rr=(.030+.022*tt)*g.sc;cv=p0+(p1-p0)*tt[:,None]+u*(cv[:,0]*rr)[:,None]+v*(cv[:,1]*rr)[:,None];V.append(cv);F.append(cy.faces+o);C.append(np.tile([.30,.36,.48],(len(cy.faces),1)));o+=len(cv)
    M=trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False);C=np.concatenate(C);A=[]
    # eye
    R=ry(B[3]) if len(B)==4 else ry(B[4])@rx(B[3])@rz(B[5])
    th=np.tan(fov*np.pi/360);px,py=np.meshgrid((np.arange(W_)+.5)/W_*2-1,1-(np.arange(H_)+.5)/H_*2);d=np.stack([px.ravel()*th*W_/H_,py.ravel()*th,-np.ones(px.size)],1);d/=np.linalg.norm(d,axis=1,keepdims=True);O=(np.zeros(3)-np.array(B[:3]))@R;A.append(shade(M,np.tile(O,(len(d),1)),d@R,(H_,W_),C))
    c=np.mean([g.w(np.array([[0,0,.06]]))[0] for g,_ in Gs],0);s=max(.30/H_,(max(abs(g.t[2]-c[2]) for g,_ in Gs)*2+.24)/(W_//2));w2=W_//2
    for dv,up in VWS or (((1,0,0),(0,1,0)),((-1,0,0),(0,1,0)),((0,1,0),(0,0,-1)),((0,0,1),(0,1,0)),((0,-1,0),(0,0,-1))):
        dv=np.array(dv,float);up=np.array(up,float);r=np.cross(dv,up);X_,Y_=np.meshgrid((np.arange(w2)-w2/2)*s,-(np.arange(H_)-H_/2)*s);O=c+X_.ravel()[:,None]*r+Y_.ravel()[:,None]*up-dv*1.5;A.append(shade(M,O,np.tile(dv,(len(O),1)),(H_,w2),C))
    A.append(np.zeros((H_,w2,3),np.uint8));im=np.concatenate([np.concatenate([A[0],A[1],A[2]],1),np.concatenate([A[3],A[4],A[5],A[6]],1)],0);Image.fromarray(im).save(path,quality=88)
