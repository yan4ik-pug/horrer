"""all layers -> tex/{name}.npz (colour, height as bytes) and webp pictures for the page"""
import sys,importlib
from tn import *
from PIL import Image
from multiprocessing import Pool
import os
def one(a):
    mod,f=a;m=importlib.import_module(mod);rgb,h=getattr(m,f)();h=(h-np.percentile(h,.3))/(np.percentile(h,99.7)-np.percentile(h,.3)+1e-9);c=(np.clip(rgb,0,1)*255+.5).astype(np.uint8);h=(np.clip(h,0,1)*255+.5).astype(np.uint8);np.savez_compressed(f'tex/{f}.npz',c=c,h=h);sv(f,c,h);return f
def sv(f,c,h,q=82):
    im=Image.fromarray(np.concatenate([c,np.repeat(h[...,None],3,2)],1));im.save(f'tex/{f}.webp',quality=q,method=6)
if __name__=='__main__':
    L=[('tx1',k) for k in 'plaster ashlar brick rubble pave sand dirt'.split()]+[('tx2',k) for k in 'wood pwood metal corr cloth tiles conc plain'.split()]
    L+=[('tx3',k) for k in 'asph slab brickr cont gravel plate water metalp corrp'.split()]
    L+=[('tx4',k) for k in 'snow rock brickw'.split()]
    L+=[('tx5',k) for k in 'zel carv roofg grass terra'.split()]
    L+=[('tx6',k) for k in 'moss later relief pavem mud bark thatch'.split()]
    L+=[('tx7',k) for k in 'castle cobble rooft oak'.split()]
    L+=[('tx8',k) for k in 'rivet glz gblk clink'.split()]
    if len(sys.argv)>1: L=[x for x in L if x[1] in sys.argv[1].split(',')]
    with Pool(4) as p: print(p.map(one,sorted(L,key=lambda x:-('wood' in x[1])),chunksize=1))
    if len(sys.argv)<2 or 'atl' in sys.argv[1]:
        d=np.load('atl.npz');np.savez_compressed('tex/atl.npz',c=d['rgb'],h=d['a']);sv('atl',d['rgb'],d['a'],88)
