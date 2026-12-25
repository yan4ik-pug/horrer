import sys,importlib
from tn import *
from PIL import Image
from multiprocessing import Pool
def f(a):
    m,k=a;rgb,h=getattr(importlib.import_module(m),k)();return (np.clip(rgb,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    L=[a.split('.') for a in sys.argv[1].split(',')]
    with Pool(4) as p: R=p.map(f,L,chunksize=1)
    n=min(3,len(R));r=(len(R)+n-1)//n;z=760;W=Image.new('RGB',(n*z,r*z))
    for i,a in enumerate(R): W.paste(Image.fromarray(a).resize((z,z),Image.LANCZOS),(i%n*z,i//n*z))
    W.save('../qk/_pv.jpg',quality=88)
