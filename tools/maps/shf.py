"""python3 shf.py "[('rtow()',{'yaw':40}),…]" cols size [modules] : pictures of models of the fortress"""
import sys,themec
themec.use()
import pre as pre_
from kitf import *
for m in (sys.argv[4].split(',') if len(sys.argv)>4 else []): exec('from %s import *'%m)
I=[(eval(a),{}) if isinstance(a,str) else (eval(a[0]),a[1]) for a in eval(sys.argv[1])]
for m,o in I: m.fin();print(len(m.F),end=' ')
pre_.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[2]),size=int(sys.argv[3]),ao=5)
