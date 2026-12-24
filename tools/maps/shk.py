"""python3 shk.py "[('container(6.06)',{}),…]" cols size : pictures of industrial models"""
import sys,themep
themep.use()
import pre
from kitp import *
try:
    from kitr import *
except ImportError: pass
I=[(eval(a) if isinstance(a,str) else a[0],{}) if isinstance(a,str) else (eval(a[0]),a[1]) for a in eval(sys.argv[1])]
for m,o in I: m.fin();print(len(m.F),end=' ')
pre.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[2]),size=int(sys.argv[3]),ao=5)
