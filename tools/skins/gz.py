"""clay picture of the baked geometry: python3 gz.py out.jpg key az,el,fx,fy,zoom …"""
import sys,numpy as np
from PIL import Image
from clay import shot
from cl import CC
k=sys.argv[2];z=np.load(f'geo_{k}.npz');P=z['PN'];F=z['F'];N=z['N'];c=z['cls'][F[:,0]];col=np.array([CC[chr(q)] for q in c],np.float32)
O=[]
for v in sys.argv[3:]: a=[float(x) for x in v.split(',')];O.append(shot(P,N,F,col,a[0],a[1],np.array([a[2],a[3],0.]),a[4],900,520))
W=Image.new('RGB',(900*2,520*((len(O)+1)//2)))
for i,o in enumerate(O): W.paste(o,((i%2)*900,(i//2)*520))
W.save(sys.argv[1],quality=90)
