"""two finished map files: which arrays differ"""
import sys,json,zlib,base64,numpy as np
from lod import dec
def ld(f): o=json.load(open(f));h=o['h'];return h,zlib.decompress(base64.b64decode(o['d']),-15)
(h,A),(g,B)=ld(sys.argv[1]),ld(sys.argv[2])
for k in sorted(set(h['s'])|set(g['s'])):
    if k not in h['s'] or k not in g['s']: print(k,'only in one');continue
    a,b=dec(h,A,k),dec(g,B,k)
    if a.shape!=b.shape: print(k,a.shape,b.shape);continue
    d=(a!=b)
    if d.any(): print(k,a.shape,'differ',int(d.sum()),'most',np.abs(a.astype(float)-b.astype(float)).max())
for k in sorted(set(h)|set(g)):
    if k!='s' and json.dumps(h.get(k))!=json.dumps(g.get(k)): print('head',k,json.dumps(h.get(k))[:100],json.dumps(g.get(k))[:100])
