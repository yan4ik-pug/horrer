"""quick pictures of a model without colours: python3 clay.py out.jpg [az,el,fx,fy,zoom;...]"""
import sys,numpy as np,math
from PIL import Image
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
def shot(P,N,I,col,az,el,c,zoom,W=1100,H=520,fov=22):
    a,e=math.radians(az),math.radians(el);d=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]);D=1/(2*math.tan(math.radians(fov/2))*W/H)/zoom*1.15*1.;D=.5/(math.tan(math.radians(fov/2))*W/H)/zoom*1.1;o=c+d*D
    f=-d;r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);t=math.tan(math.radians(fov/2));X,Y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2);R=f+X[...,None]*r*t*W/H+Y[...,None]*u*t;R/=np.linalg.norm(R,axis=2,keepdims=True);R=R.reshape(-1,3).astype(np.float32);O=np.tile(o,(len(R),1)).astype(np.float32)
    s=rtcs.EmbreeScene();TriangleMesh(s,P[I].astype(np.float32));q=s.run(O,R,output=True);g=q['primID'];h=g>=0;im=np.ones((W*H,3),np.float32)*.86;t_=g[h];b=np.stack([1-q['u'][h]-q['v'][h],q['u'][h],q['v'][h]],1);n=(N[I[t_]]*b[:,:,None]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;n=np.where(((n*R[h]).sum(1)>0)[:,None],-n,n);p=(P[I[t_]]*b[:,:,None]).sum(1)
    rs=np.random.default_rng(0);k=np.zeros(len(p));M=20
    for i in range(M):
        z=rs.normal(size=(len(p),3));z/=np.linalg.norm(z,axis=1,keepdims=True);z=z+n*1.001;z/=np.linalg.norm(z,axis=1,keepdims=True);k+=s.run((p+n*3e-4).astype(np.float32),z.astype(np.float32),np.full(len(p),.18,np.float32),query='OCCLUDED')==-1
    ao=k/M;L=np.array([-.35,.8,.55]);L/=np.linalg.norm(L);sh=s.run((p+n*3e-4).astype(np.float32),np.tile(L,(len(p),1)).astype(np.float32),query='OCCLUDED')==-1;H_=L-R[h];H_/=np.linalg.norm(H_,axis=1,keepdims=True)
    c_=col[t_];im[h]=np.sqrt(np.clip(c_*((.34+.22*n[:,1:2])*ao[:,None]+.75*np.maximum(n@L,0)[:,None]*sh[:,None])+(.25*np.maximum((n*H_).sum(1),0)**40*sh)[:,None],0,1));return Image.fromarray((im.reshape(H,W,3)*255).astype(np.uint8))
CC={'P':(.62,.55,.40),'Q':(.30,.30,.32),'A':(.36,.33,.28),'M':(.13,.135,.15),'B':(.55,.56,.6),'K':(.07,.07,.08),'R':(.04,.04,.045),'G':(.1,.12,.35)}
if __name__=='__main__':
    import hawk;m=hawk.load();col=np.array([CC[m['pc'][g]] for g in m['part']],np.float32);V=[tuple(map(float,v.split(','))) for v in sys.argv[2].split(';')];S=[shot(m['P'],m['N'],m['I'],col,v[0],v[1],np.array([v[2],v[3],0.]),v[4]) for v in V];n=len(S);w=2 if n>1 else 1;O=Image.new('RGB',(1100*w,520*((n+w-1)//w)))
    for i,s in enumerate(S): O.paste(s,((i%w)*1100,(i//w)*520))
    O.save(sys.argv[1],quality=92);print(len(m['P']),'verts',len(m['I']),'tris')
