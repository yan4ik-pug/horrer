from g3 import *
from PIL import Image,ImageDraw
import trimesh
def shade2(M,O,Dv,shp,C):
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
    t=RI(M).intersects_first(O,Dv);n=M.face_normals[t];n=np.where((n*Dv).sum(1)[:,None]>0,-n,n);L=nrm([.35,.8,.45]);c=.34+.5*np.clip(n@L,0,1)+.22*np.clip(-(n*Dv).sum(1),0,1);X=C[t]*c[:,None];X[t<0]=[.13,.14,.17];return (np.clip(X,0,1)*255).astype(np.uint8).reshape(*shp,3)
def scene(kt,Gs):
    gm=kmesh(kt);V=[gm.vertices];F=[gm.faces];C=[np.tile([.40,.44,.55],(len(gm.faces),1))];o=len(gm.vertices);dm=LI[LF[:,0],0];pal=[(.80,.45,.40),(.80,.70,.40),(.50,.72,.45),(.45,.62,.80),(.75,.52,.75)]
    for g in Gs:
        X=g.verts(LP,LI,LW_);f=LF if g.side>0 else LF[:,::-1];cc=np.tile([.72,.62,.50],(len(f),1)).astype(float)
        for i in range(5): cc[(dm>=OFS[i])&(dm<OFS[i+1])]=pal[i]
        V.append(X);F.append(f+o);C.append(cc);o+=len(X)
        Bn=bones(g.pose)[-1];p0=g.w(((Bn[:,:3]@np.array([0,-.002,-.040])+Bn[:,3])*[g.side,1,1])[None])[0];p1=g.w(((Bn[:,:3]@np.array([0,-.002,-.300])+Bn[:,3])*[g.side,1,1])[None])[0];cy=trimesh.creation.cylinder(1,1,sections=14);cv=cy.vertices.copy();ax=nrm(p1-p0);u=nrm(np.cross(ax,[0,1,.1]));v=np.cross(ax,u);tt=cv[:,2]+.5;rr=(.030+.022*tt)*g.sc;cv=p0+(p1-p0)*tt[:,None]+u*(cv[:,0]*rr)[:,None]+v*(cv[:,1]*rr)[:,None];V.append(cv);F.append(cy.faces+o);C.append(np.tile([.30,.36,.48],(len(cy.faces),1)));o+=len(cv)
    return trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False),np.concatenate(C)
def draw(kt,Gs,B,W=560,H=400,fov=48,zoom=2.1,at=None,label=''):
    """first person (cut round the hand), from the left of the knife, from the right, from below, from the front"""
    M,C=scene(kt,Gs);R=Rv(B);A=[];g=Gs[0];c=g.w(np.array([[0.,-.01,.07]]))[0]
    th=np.tan(fov*np.pi/360);p=R@c+np.array(B[:3]);cx,cy=p[0]/-p[2]/th,p[1]/-p[2]/th # the middle of the picture
    x,y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2);d=np.stack([((x*W/H)/zoom+cx-.25).ravel()*th,((y)/zoom+cy+.05).ravel()*th,-np.ones(x.size)],1);d/=np.linalg.norm(d,axis=1,keepdims=True);O=(-np.array(B[:3]))@R;A.append(shade2(M,np.tile(O,(len(d),1)),d@R,(H,W),C))
    w2=int(W*.62);s=.26/H
    for dv,up in (((1,0,0),(0,1,0)),((-1,0,0),(0,1,0)),((0,1,0),(0,0,-1)),((0,0,1),(0,1,0))):
        dv=np.array(dv,float);up=np.array(up,float);r=np.cross(dv,up);X_,Y_=np.meshgrid((np.arange(w2)-w2/2)*s,-(np.arange(H)-H/2)*s);O=c+X_.ravel()[:,None]*r+Y_.ravel()[:,None]*up-dv*1.5;A.append(shade2(M,O,np.tile(dv,(len(O),1)),(H,w2),C))
    im=Image.fromarray(np.concatenate(A,1));ImageDraw.Draw(im).text((6,4),label,fill=(255,255,255));return im
def load_out(o,kt):
    r=Grip.__new__(Grip);r.sdf=None;r.side=1;r.sc=o['sc'];r.R=np.array(o['R']).reshape(3,3);r.x,r.b,r.f=r.R[:,0],r.R[:,1],r.R[:,2];r.t=np.array(o['t']);r.al=.0018;r.pose=[list(p) for p in o['pose']];return r
def sheet(L,path):
    W=max(i.width for i in L);im=Image.new('RGB',(W,sum(i.height for i in L)));y=0
    for i in L: im.paste(i,(0,y));y+=i.height
    im.save(path,quality=88)
if __name__=='__main__':
    kt=int(sys.argv[1]);O=json.load(open(K+f's_{kt}.json'));L=[]
    for j in ([int(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else (0,)):
        for sd in ('saber','hammer'):
            r,e=thumbs(kt,O[j][2],sd);L.append(draw(kt,[r],B0[kt],label=f'{kt} {O[j][1]} {O[j][0]:.2f} {sd} {e} thumb {[int(x) for x in r.pose[4]]}'))
    sheet(L,K+f'../qk/_p{kt}.jpg')
