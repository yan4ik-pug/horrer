"""does a pickle of the builder belong to a finished map file? python3 pkcmp.py map1 1"""
import sys,pickle,json,zlib,base64,importlib,numpy as np
from lod import dec
name,i=sys.argv[1],sys.argv[2];importlib.import_module(name)
o=json.load(open(f'/home/user/horrer/m/{i}.json'));B=zlib.decompress(base64.b64decode(o['d']),-15);h=o['h'];P=dec(h,B,'aP').T if 0 else dec(h,B,'aP')
M,N,D=pickle.load(open(sys.argv[3] if len(sys.argv)>3 else f'{name}_2.pk','rb'));na=D['na'];V=D['V'][:na];Q=np.round(V*128).astype(np.int16)
print(name,'file corners',P.shape,'pickle',na,'faces',(D['F'][:,0]<na).sum())
a=set(map(tuple,P.tolist()));b=set(map(tuple,Q.tolist()));print('places in the file',len(a),'in the pickle',len(b),'common',len(a&b))
