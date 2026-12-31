"""Спільне: спрощення сітки, атлас текстур, запис .bin для гри."""
import json,struct,hashlib
import numpy as np
from PIL import Image
import meshoptimizer as mo,ctypes as _c
from meshoptimizer._loader import lib as _l
_f,_u,_z=_c.POINTER(_c.c_float),_c.POINTER(_c.c_uint),_c.c_size_t
_l.meshopt_simplifyWithAttributes.argtypes=[_u,_u,_z,_f,_z,_z,_f,_z,_f,_z,_c.POINTER(_c.c_ubyte),_z,_c.c_float,_c.c_uint,_f];_l.meshopt_simplifyWithAttributes.restype=_z
def weld(m):
    """злити однакові вершини; m: dict p,n,uv,c?,j?,w?,i"""
    ks=[k for k in('p','n','uv','c','j','w') if k in m];K=np.hstack([np.round(m[k]*(1e5 if k=='p' else 1e3 if k!='uv' else 1e4)) for k in ks]);_,a,b=np.unique(K,axis=0,return_index=True,return_inverse=True)
    r={k:m[k][a] for k in ks};r['i']=b.reshape(-1)[m['i']];t=r['i'];r['i']=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];return r
def used(m):
    u,inv=np.unique(m['i'],return_inverse=True);r={k:v[u] for k,v in m.items() if k!='i'};r['i']=inv.reshape(-1,3);return r
def simp(m,target,err=.02,wn=.35,wu=.6,us=1,opt=0):
    """target — кількість трикутників"""
    m=weld(m)
    if len(m['i'])<=target:return m
    P=m['p'].astype(np.float32).copy(order='C');I=m['i'].astype(np.uint32).reshape(-1);D=np.zeros(len(I),np.uint32);A=[m['n']]+([m['uv']*us] if 'uv' in m else []);W=[wn]*3+([wu]*2 if 'uv' in m else [])
    A=np.hstack(A).astype(np.float32).copy(order='C');n=mo.simplify_with_attributes(D,I,P,A,np.array(W,np.float32),target_index_count=int(target)*3,target_error=err,options=opt)
    r=dict(m);r['i']=D[:n].reshape(-1,3).astype(np.int64);return used(r)
def cat(L):
    L=[m for m in L if m is not None and len(m['i'])]
    if not L:return None
    r={};o=0;I=[]
    for m in L:I.append(m['i']+o);o+=len(m['p'])
    for k in L[0]:
        if k not in('i','in'):r[k]=np.concatenate([m[k] for m in L])
    r['i']=np.concatenate(I);return r
def normals(m):
    f=m['p'][m['i']];n=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);K=np.round(m['p']*1e4);_,b=np.unique(K,axis=0,return_inverse=True);b=b.reshape(-1);N=np.zeros((b.max()+1,3))
    for k in range(3):np.add.at(N,b[m['i'][:,k]],n)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;m['n']=N[b]
def write(path,meta,meshes):
    """meshes: {ім'я: сітка}. Порядок: p int16*4, n int8*4, uv uint16*2, [c u8*4], [j u8*4, w u8*4], i u16/u32"""
    B=bytearray();M={}
    def put(a):
        while len(B)%4:B.append(0)
        o=len(B);B.extend(a.tobytes());return o
    for k,m in meshes.items():
        if m is None or not len(m['i']):continue
        i=m['i'].reshape(-1).astype(np.uint32);_o=np.zeros_like(i);mo.optimize_vertex_cache(_o,i,len(i),len(m['p']));m=used({**m,'i':_o.reshape(-1,3).astype(np.int64)})
        lo,hi=m['p'].min(0),m['p'].max(0);c=(lo+hi)/2;s=float((hi-lo).max()/2) or 1;n=len(m['p']);d=dict(n=n,c=[round(float(x),5) for x in c],s=round(s,6))
        q=np.zeros((n,4),np.int16);q[:,:3]=np.round(np.clip((m['p']-c)/s,-1,1)*32767);d['p']=put(q)
        q=np.zeros((n,4),np.int8);q[:,:3]=np.round(np.clip(m['n'],-1,1)*127);d['q']=put(q)
        if 'uv' in m:d['u']=put(np.round(np.clip(m['uv'],0,1)*65535).astype(np.uint16))
        if 'c' in m:
            q=np.full((n,4),255,np.uint8);q[:,:3]=np.round(np.clip(m['c'],0,1)*255);d['k']=put(q)
        if 'j' in m:
            w=np.round(m['w']*255).astype(int);w[:,0]+=255-w.sum(1);d['j']=put(m['j'].astype(np.uint8));d['w']=put(w.astype(np.uint8))
        i=m['i'].reshape(-1);big=n>65535;d['i']=put(i.astype(np.uint32 if big else np.uint16));d['t']=len(i)
        if big:d['b']=1
        M[k]=d
    h=json.dumps(dict(meta,m=M),ensure_ascii=False,separators=(',',':')).encode();h+=b' '*(-len(h)%4)
    open(path,'wb').write(struct.pack('<I',len(h))+h+bytes(B));return {k:v['t']//3 for k,v in M.items()},(len(h)+len(B))//1024
class Atlas:
    def __init__(s,size,rows):s.S=size;s.im=Image.new('RGBA',size,(128,128,128,255));s.orm=Image.new('RGB',(size[0]//2,size[1]//2),(255,140,0));s.t={};s.x=s.y=s.h=0
    def tile(s,key,base,orm,w,h):
        if key in s.t:return s.t[key]
        if s.x+w>s.S[0]:s.x=0;s.y+=s.h;s.h=0
        assert s.y+h<=s.S[1],('атлас повний',key)
        s.im.paste(base.resize((w,h),Image.LANCZOS),(s.x,s.y));s.orm.paste(orm.convert('RGB').resize((w//2,h//2),Image.LANCZOS),(s.x//2,s.y//2));e=3;s.t[key]=r=((s.x+e)/s.S[0],(s.y+e)/s.S[1],(w-2*e)/s.S[0],(h-2*e)/s.S[1]);s.x+=w;s.h=max(s.h,h);return r
