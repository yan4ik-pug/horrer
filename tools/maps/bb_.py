"""sizes of models: python3 bb_.py "['fhead()',…]" modules"""
import themej;themej.use()
import sys
from kitv import *
for m in sys.argv[2:]: exec('from %s import *'%m)
for e in eval(sys.argv[1]):
    g=eval(e);g=g[0] if isinstance(g,tuple) else g;g.fin();V=g.V;lo,hi=V.min(0),V.max(0);print(e.ljust(34),len(g.F),'x %.2f %.2f  y %.2f %.2f  z %.2f %.2f'%(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]))
