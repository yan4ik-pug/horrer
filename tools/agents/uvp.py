import numpy as np,sys;from low import *
n=sys.argv[1];z=np.load(f'lo_{n}.npz');P,F,U=z['P0'],z['F0'].astype(int),z['U0'];l=comps(P,F);n=l.max()+1;fc=l[F[:,0]]
d1=U[F[:,1]]-U[F[:,0]];d2=U[F[:,2]]-U[F[:,0]];print('charts',n,'cover',np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]).sum()/2,'area',fnorm(P,F)[1].sum())
from PIL import Image,ImageDraw
im=Image.new('RGB',(1000,1000),(20,20,20));d=ImageDraw.Draw(im);r=np.random.default_rng(3).integers(70,255,(n,3))
for i,f in enumerate(F): d.polygon([tuple(q) for q in U[f]*1000],fill=tuple(int(v) for v in r[fc[i]]))
im.save('uv.jpg')
