"""list of passages: python3 larch.py map1"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'))
from arch import *
import dor
from dor import solid_at
for i,a in enumerate(M.arches):
    b=a['b'];y=a['y'];cx,cz=(b[0]+b[2])/2,(b[1]+b[3])/2;w,d=b[2]-b[0],b[3]-b[1]
    az=not solid_at(M,(cx,y+.6,b[1]-.03)) and not solid_at(M,(cx,y+.6,b[3]+.03));ax=not solid_at(M,(b[0]-.03,y+.6,cz)) and not solid_at(M,(b[2]+.03,y+.6,cz))
    W,T=(w,d) if az else (d,w)
    def out(P):
        o=None
        for q in M.ops:
            if q['a'] and q['b'][0]<=P[0]<=q['b'][2] and q['b'][1]<=P[2]<=q['b'][3] and q['y0']<=P[1]<=min(q['y1'],99): o=q
        return ('SKY' if o['y1']>=SKY-1 else 'in') if o else '--'
    A,B=((cx,y+1,b[1]-.4),(cx,y+1,b[3]+.4)) if az else ((b[0]-.4,y+1,cz),(b[2]+.4,y+1,cz))
    print('%2d (%.2f,%.2f) y%.1f W%.2f th%.2f h%.2f rise%.2f k%s ax%s %s|%s'%(i,cx,cz,y,W,T,a['h'],a['rise'] or 0,{k:v for k,v in a['k'].items() if k in('fr','ax','win','pt')},'z' if az else 'x' if ax else '?',out(A),out(B)))
