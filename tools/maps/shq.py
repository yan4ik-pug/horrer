"""pictures of models defined in map3q: python3 shq.py "[('counterB(1)',{'yaw':150}),…]" cols size"""
import sys,themeo
themeo.use()
import pre
import map3p
from map3q import *
I=[(eval(a[0]),a[1]) for a in eval(sys.argv[1])]
for m,o in I: m.fin()
pre.sheet(I,'../qk/_x.jpg',wall=False,cols=int(sys.argv[2]),size=int(sys.argv[3]),ao=5)
