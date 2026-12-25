"""free ground that belongs to no yard or room (bots don't know it): strips.py map4"""
import sys,importlib,numpy as np
from scipy import ndimage as nd
n=sys.argv[1];m=importlib.import_module(n);M=m.layout();M.build();m.pre(M)
from place import solid_at
b=np.array([o['b'] for o in M.ops if o['a']]);x0,z0,x1,z1=b[:,0].min()-2,b[:,1].min()-2,b[:,2].max()+2,b[:,3].max()+2
X=np.arange(x0+.25,x1,.5);Z=np.arange(z0+.25,z1,.5);A=[o for o in M.ops if o['a'] and o['y0']<.15 and o['y1']>.6]
F=np.zeros((len(X),len(Z)),bool);C=F.copy()
for i,x in enumerate(X):
    for j,z in enumerate(Z):
        C[i,j]=any(o['b'][0]<x<o['b'][2] and o['b'][1]<z<o['b'][3] for o in A);F[i,j]=not C[i,j] and not any(solid_at(M,(x,y,z)) for y in (.3,.9,1.6))
nr=nd.binary_dilation(C,iterations=2);L,k=nd.label(F)
for a in range(1,k+1):
    q=np.argwhere(L==a);t=(L==a)&nr
    if t.sum()<2: continue
    q=np.argwhere(t);print(round(t.sum()*.25,1),'m2 near a yard; x',X[q[:,0].min()],X[q[:,0].max()],'z',Z[q[:,1].min()],Z[q[:,1].max()])
