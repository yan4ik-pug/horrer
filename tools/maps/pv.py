"""fast pictures of models with colours in the corners: pv(list of (V,N,C,F)), several views on one sheet"""
import numpy as np,trimesh,json,base64,sys,math
from trimesh.ray.ray_pyembree import RayMeshIntersector
from PIL import Image
def dec(d):
    b=base64.b64decode(d['b']);n=d['n'];p=np.frombuffer(b,np.int16,n*3).reshape(-1,3)/32767*d['s'];o=n*6;N=np.frombuffer(b,np.int8,n*3,o).reshape(-1,3)/127;o+=n*3;C=np.frombuffer(b,np.uint8,n*3,o).reshape(-1,3)/255;o+=n*3+(n%2);F=np.frombuffer(b,np.uint16,d['t'],o).reshape(-1,3).astype(int);return p,N,C,F
def shot(V,N,C,F,yaw,pitch,W=420,H=420,fov=28,zoom=1.,sun=(.5,.75,.45),ground=True,aim=None,ss=2):
    W*=ss;H*=ss;lo,hi=V.min(0),V.max(0);c=(lo+hi)/2 if aim is None else np.array(aim);R=np.linalg.norm(hi-lo)/2/zoom;D=R/math.tan(math.radians(fov/2))*1.05
    y,p=math.radians(yaw),math.radians(pitch);f=np.array([math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)]);eye=c+f*D;f=-f;r=np.cross(f,(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f)
    X,Y=np.meshgrid((np.arange(W)+.5)/W*2-1,1-(np.arange(H)+.5)/H*2);k=math.tan(math.radians(fov/2));d=f+r*(X[...,None]*k*W/H)+u*(Y[...,None]*k);d=d.reshape(-1,3);d/=np.linalg.norm(d,axis=1)[:,None]
    VV,FF=V,F
    if ground: g=len(V);VV=np.vstack([V,[[-60,lo[1],-60],[60,lo[1],-60],[60,lo[1],60],[-60,lo[1],60]]]);FF=np.vstack([F,[[g,g+2,g+1],[g,g+3,g+2]]])
    I=RayMeshIntersector(trimesh.Trimesh(VV,FF,process=False));loc,ri,ti=I.intersects_location(np.tile(eye,(len(d),1)),d,multiple_hits=False)
    img=np.tile(np.array([.62,.70,.80]),(len(d),1));s=np.array(sun,float);s/=np.linalg.norm(s)
    T=FF[ti];a,b,q=VV[T[:,0]],VV[T[:,1]],VV[T[:,2]];n=np.cross(b-a,q-a);ar=np.linalg.norm(n,axis=1)[:,None]+1e-12;w0=np.linalg.norm(np.cross(b-loc,q-loc),axis=1)[:,None]/ar;w1=np.linalg.norm(np.cross(q-loc,a-loc),axis=1)[:,None]/ar;w2=1-w0-w1
    gn=n/ar;Cn=np.vstack([C,np.tile([.55,.5,.42],(4,1))]) if ground else C;Nn=np.vstack([N,np.tile([0,1,0],(4,1))]) if ground else N
    col=Cn[T[:,0]]*w0+Cn[T[:,1]]*w1+Cn[T[:,2]]*w2;nn=Nn[T[:,0]]*w0+Nn[T[:,1]]*w1+Nn[T[:,2]]*w2;nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9;fl=(nn*d[ri]).sum(1)>0;back=(gn*d[ri]).sum(1)>0
    sh=~I.intersects_any(loc+gn*np.where(back,-1,1)[:,None]*2e-3,np.tile(s,(len(loc),1)));l=np.clip(nn@s,0,1)*sh;amb=.42+.22*nn[:,1];o=(col**2.0)*(l[:,None]*np.array([1.9,1.75,1.5])+amb[:,None]*np.array([.62,.72,.9]));o[back]=[1,0,1]
    img[ri]=np.sqrt(np.clip(o/(1+o*.18),0,1));return np.asarray(Image.fromarray((img.reshape(H,W,3)*255).astype(np.uint8)).resize((W//ss,H//ss),Image.LANCZOS))
def sheet(L,f,cols=4,**k):
    T=[shot(*m,yw,pt,**{**k,**o}) for m,yw,pt,o in L];h,w=T[0].shape[:2];r=(len(T)+cols-1)//cols;S=np.zeros((r*h,cols*w,3),np.uint8)
    for i,t in enumerate(T): S[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=t
    Image.fromarray(S).save(f,quality=92)
if __name__=='__main__':
    d=json.load(open('pk1.json'));m,m2,b=[dec(d[k]) for k in ('mast1','mast2','sandbags')]
    sheet([(m,40,8,{}),(m,40,-10,dict(aim=(0,6.8,.7),zoom=3.5)),(m,30,20,dict(aim=(0,.6,0),zoom=4.5)),(m2,60,0,dict(aim=(0,5.8,0),zoom=2)),(b,25,20,{}),(b,-30,12,{}),(b,0,25,dict(zoom=1.8)),(b,60,35,{})],'../qk/_x.jpg')
