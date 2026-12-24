"""python3 shc.py "[('palmO()',{'yaw':40}),…]" cols size : pictures of models of the oasis (all kits)"""
import sys,themeo
themeo.use()
import pre
from kitob import *
from kitr import boat
from dorr import *
I=[(eval(a) if isinstance(a,str) else a[0],{}) if isinstance(a,str) else (eval(a[0]),a[1]) for a in eval(sys.argv[1])]
for m,o in I: m.fin();print(len(m.F),end=' ')
pre.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[2]),size=int(sys.argv[3]),ao=5)
