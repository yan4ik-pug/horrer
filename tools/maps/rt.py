"""rays with embree, straight to its core; works in forked processes"""
import numpy as np
from embreex import rtcore_scene as rtcs
from embreex.mesh_construction import TriangleMesh
class RT:
    def __init__(s,V,F):
        s.sc=rtcs.EmbreeScene();s.m=TriangleMesh(s.sc,V[F].astype(np.float32))
    def hit(s,o,d,far=1e4):
        n=len(o);D=np.full(n,far,np.float32) if np.ndim(far)==0 else far.astype(np.float32);r=s.sc.run(np.ascontiguousarray(o,np.float32),np.ascontiguousarray(d,np.float32),dists=D,query='INTERSECT',output=1);return r['primID'],r['tfar'],r['u'],r['v']
    def occ(s,o,d,far=1e4):
        n=len(o);D=np.full(n,far,np.float32) if np.ndim(far)==0 else far.astype(np.float32);r=s.sc.run(np.ascontiguousarray(o,np.float32),np.ascontiguousarray(d,np.float32),dists=D,query='OCCLUDED');return r!=-1
