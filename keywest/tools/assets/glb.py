"""Читання glb у numpy без Blender: вузли, шкіра, картинки."""
import json,struct,io
import numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
class Glb:
    def __init__(s,path):
        b=open(path,'rb').read();o=12;s.bin=b''
        while o<len(b):
            n,t=struct.unpack('<II',b[o:o+8]);d=b[o+8:o+8+n];o+=8+n
            if t==0x4E4F534A:s.j=json.loads(d)
            else:s.bin=d
        s.N=s.j['nodes'];s.par={}
        for i,n in enumerate(s.N):
            for c in n.get('children',[]):s.par[c]=i
        s.W={}
        for i in range(len(s.N)):s.world(i)
    def acc(s,i):
        a=s.j['accessors'][i];c=NC[a['type']];dt=CT[a['componentType']];n=a['count']
        if 'bufferView' not in a:return np.zeros((n,c),np.float32)
        v=s.j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',0);w=dt().itemsize*c
        if st and st!=w:r=np.frombuffer(s.bin,np.uint8,st*(n-1)+w,o);r=np.stack([r[k*st:k*st+w] for k in range(n)]).copy().view(dt).reshape(n,c)
        else:r=np.frombuffer(s.bin,dt,n*c,o).reshape(n,c)
        if a.get('normalized'):r=r.astype(np.float32)/np.iinfo(dt).max
        return r
    def local(s,i,t=None):
        n=s.N[i]
        if 'matrix' in n and not t:return np.array(n['matrix'],float).reshape(4,4).T
        t=t or {};T=t.get('translation',n.get('translation',[0,0,0]));q=t.get('rotation',n.get('rotation',[0,0,0,1]));S=t.get('scale',n.get('scale',[1,1,1]))
        m=np.eye(4);m[:3,:3]=qm(q)*np.array(S,float);m[:3,3]=T;return m
    def world(s,i):
        if i not in s.W:
            m=s.local(i);p=s.par.get(i);s.W[i]=s.world(p)@m if p is not None else m
        return s.W[i]
    def pose(s,tr):
        """світові матриці при перетвореннях tr {вузол:{...}}"""
        W={}
        def f(i):
            if i not in W:
                m=s.local(i,tr.get(i));p=s.par.get(i);W[i]=f(p)@m if p is not None else m
            return W[i]
        for i in range(len(s.N)):f(i)
        return W
    def anim(s,k,ts):
        a=s.j['animations'][k];ch=[]
        for c in a['channels']:
            if c['target']['path']=='weights':continue
            q=a['samplers'][c['sampler']];ti=s.acc(q['input'])[:,0];v=s.acc(q['output']).astype(float)
            if q.get('interpolation')=='CUBICSPLINE':v=v[1::3]
            ch.append((c['target']['node'],c['target']['path'],ti,v))
        dur=max(c[2][-1] for c in ch);out=[]
        for t in ts:
            t=t*dur;tr={}
            for n,p,ti,v in ch:
                i=min(max(np.searchsorted(ti,t)-1,0),len(ti)-1);j=min(i+1,len(ti)-1);f=0 if j==i else min(max((t-ti[i])/(ti[j]-ti[i]),0),1);a,b=v[i],v[j]
                if p=='rotation' and np.dot(a,b)<0:b=-b
                x=a+(b-a)*f
                if p=='rotation':x=x/np.linalg.norm(x)
                tr.setdefault(n,{})[p]=x
            out.append(s.pose(tr))
        return out,dur
    def prims(s,node):
        for p in s.j['meshes'][s.N[node]['mesh']]['primitives']:
            A=p['attributes'];d=dict(p=s.acc(A['POSITION']).astype(float),mat=p.get('material'));n=len(d['p'])
            d['n']=s.acc(A['NORMAL']).astype(float) if 'NORMAL' in A else np.zeros((n,3));d['uv']=s.acc(A['TEXCOORD_0']).astype(float) if 'TEXCOORD_0' in A else np.zeros((n,2))
            d['i']=s.acc(p['indices'])[:,0].astype(np.int64).reshape(-1,3) if 'indices' in p else np.arange(n).reshape(-1,3)
            if 'JOINTS_0' in A:
                d['j']=s.acc(A['JOINTS_0']).astype(int);d['w']=s.acc(A['WEIGHTS_0']).astype(float)
                if 'JOINTS_1' in A:d['j']=np.hstack([d['j'],s.acc(A['JOINTS_1'])]);d['w']=np.hstack([d['w'],s.acc(A['WEIGHTS_1'])])
            if 'COLOR_0' in A:d['c']=s.acc(A['COLOR_0'])[:,:3].astype(float)
            yield d
    def image(s,tex):
        from PIL import Image
        t=s.j['textures'][tex];v=s.j['bufferViews'][s.j['images'][t['source']]['bufferView']];o=v.get('byteOffset',0);return Image.open(io.BytesIO(s.bin[o:o+v['byteLength']]))
def qm(q):
    x,y,z,w=np.array(q,float)/np.linalg.norm(q);return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def mq(m):
    from scipy.spatial.transform import Rotation
    u,_,v=np.linalg.svd(m);r=u@v
    if np.linalg.det(r)<0:u[:,-1]*=-1;r=u@v
    return Rotation.from_matrix(r).as_quat()
