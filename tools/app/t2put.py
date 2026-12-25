import numpy as np,os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/820588600785/scratchpad/';G='/home/user/horrer/t2/'
N='wood pwood oak plaster pave dirt conc asph slab moss pavem castle'.split()
def tx(n):
    a=np.load(f'{S}mk/tex/{n}.npz');c,q=a['c'],a['h'];im=np.zeros((c.shape[0],c.shape[1]*2,3),np.uint8);im[:,:c.shape[1]]=c;im[:,c.shape[1]:]=q[...,None] if q.ndim==2 else q;b=os.path.getsize(G+n+'.webp');Image.fromarray(im).save(G+n+'.webp',quality=74,method=6);return n,b,os.path.getsize(G+n+'.webp')
with ThreadPoolExecutor(4) as ex: r=list(ex.map(tx,N))
print(r,sum(x[1] for x in r)//1024,'->',sum(x[2] for x in r)//1024,'KB')
