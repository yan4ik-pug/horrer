"""python3 dorv.py theme "[('lfS(.7,2.1)',{}),…]" cols size : pictures of doors"""
import sys,importlib
importlib.import_module(sys.argv[1]).use()
import pre
from dorm import *
from dorg import *
if sys.argv[1]=="themeo": from dorr import *
I=[(eval(a) if isinstance(a,str) else a[0],{}) if isinstance(a,str) else (eval(a[0]),a[1]) for a in eval(sys.argv[2])]
for m,o in I: m.fin();print(len(m.F),end=' ')
pre.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[3]),size=int(sys.argv[4]),ao=5)
