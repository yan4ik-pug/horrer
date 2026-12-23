"""Weapons in the space of the hands (metres): triangles, inside/outside grid, pictures from the side."""
import numpy as np,json,trimesh
from scipy.ndimage import distance_transform_edt,map_coordinates
NAME={'0':'ak','1':'g17','2':'tpm','3':'r870','4':'awp','6':'m4','7':'de','8':'m4s','9':'aug','10':'p90','11':'as','12':'usp','13':'xm'}
def tris(k):
    d=json.load(open(f'gun_{k}.json'));R=[np.array(r).reshape(-1,3,3) for r in d['R']];R=[r for r in R if np.abs(r).max()<2];return R
def mesh(k):
    T=np.concatenate(tris(k));return trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False)
class Sdf:
    def __init__(s,k,h=.002,pad=.05): s.build(mesh(k),h,pad)
    def build(s,m,h,pad):
        s.m=m;lo,hi=m.bounds;s.lo=lo-pad;s.h=h;n=np.ceil((hi-lo+2*pad)/h).astype(int)+1;s.n=n;I=m.ray;from trimesh.ray.ray_pyembree import RayMeshIntersector as RI;I=RI(m);votes=np.zeros(n,np.int8)
        for ax in range(3):
            o=[i for i in range(3) if i!=ax];g=np.meshgrid(*[s.lo[i]+np.arange(n[i])*h+1e-5*(i+1) for i in o],indexing='ij');O=np.zeros((g[0].size,3));O[:,o[0]]=g[0].ravel();O[:,o[1]]=g[1].ravel();O[:,ax]=s.lo[ax]-.01;D=np.zeros_like(O);D[:,ax]=1
            loc,ir,it=I.intersects_location(O,D,multiple_hits=True);t=loc[:,ax];c=np.zeros((g[0].size,n[ax]+1),np.int32);j=np.clip(np.ceil((t-s.lo[ax])/h).astype(int),0,n[ax]);np.add.at(c,(ir,j),1);par=(np.cumsum(c,1)[:,:n[ax]]%2).reshape(n[o[0]],n[o[1]],n[ax]);votes+=np.moveaxis(par,2,ax).astype(np.int8)
        ins=votes>=2;s.ins=ins
        # thin parts that the vote loses: cells touched by a surface
        P=m.sample(400000);c=np.round((P-s.lo)/h).astype(int);ins=ins.copy();ins[c[:,0],c[:,1],c[:,2]]=True;s.d=(distance_transform_edt(~ins)-distance_transform_edt(ins)).astype(np.float32)*h
    def __call__(s,p): return map_coordinates(s.d,((p-s.lo)/s.h).T,order=1,mode='nearest')
    def grad(s,p,e=.002): return np.stack([s(p+np.eye(3)[i]*e)-s(p-np.eye(3)[i]*e) for i in range(3)],1)/(2*e)
def sdf(k):
    import pickle,os
    f=f'sdf_{k}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    s=Sdf(k);s.m=None;s.ins=None;pickle.dump(s,open(f,'wb'));return s
def side(k,sx=-1,px=900,box=None,extra=None):
    """picture from the left (sx=-1: the barrel looks left) or from the right, grid of 5 cm"""
    from PIL import Image,ImageDraw
    m=mesh(k) if extra is None else trimesh.util.concatenate([mesh(k)]+extra);lo,hi=m.bounds if box is None else np.array(box);z0,z1,y0,y1=lo[2]-.01,hi[2]+.01,lo[1]-.01,hi[1]+.01;W=int((z1-z0)*px);H=int((y1-y0)*px);Z,Y=np.meshgrid(z0+(np.arange(W)+.5)/px,y1-(np.arange(H)+.5)/px)
    if sx>0: Z=Z[:,::-1]
    from trimesh.ray.ray_pyembree import RayMeshIntersector as RI;O=np.stack([np.full(Z.size,sx*1.),Y.ravel(),Z.ravel()],1);D=np.tile([-sx,0,0],(Z.size,1)).astype(float);t=RI(m).intersects_first(O,D);n=m.face_normals[t];c=np.where(t<0,.12,.25+.6*np.abs(n@np.array([sx*.75,.6,.25])));I=np.repeat((c*255).astype(np.uint8).reshape(H,W)[...,None],3,2);im=Image.fromarray(I.copy());d=ImageDraw.Draw(im)
    f=lambda z:int((z-z0)*px) if sx<0 else int((z1-z)*px)
    for q in np.arange(np.ceil(z0/.05),np.floor(z1/.05)+1)*.05: d.line([(f(q),0),(f(q),H)],fill=(90,140,90) if abs(q)>1e-6 else (230,200,60));d.text((f(q)+2,1),'%.2f'%q,fill=(160,230,160))
    for q in np.arange(np.ceil(y0/.05),np.floor(y1/.05)+1)*.05: y=int((y1-q)*px);d.line([(0,y),(W,y)],fill=(90,140,90) if abs(q)>1e-6 else (230,200,60));d.text((2,y+1),'%.2f'%q,fill=(160,230,160))
    d.text((60,H-14),f'{k} {NAME.get(k,k)} from {"left" if sx<0 else "right"}',fill=(255,255,255));return im
if __name__=='__main__':
    from PIL import Image
    A=[side(k,-1,900) for k in ('0','6','9','3','13','4','2','10','11')];W=max(a.width for a in A);rows=[A[i:i+2] for i in range(0,len(A),2)];H=sum(max(a.height for a in r) for r in rows);im=Image.new('RGB',(W*2,H));y=0
    for r in rows:
        for i,a in enumerate(r): im.paste(a,(i*W,y))
        y+=max(a.height for a in r)
    im.save('sides.jpg',quality=88);print(im.size)
