"""clay pictures of coded weapons: python3 cl.py out.jpg "wa.polz,wa.gadk" [views] [cw ch cols]; a view = az,el[,fx,fy,zoom] in parts of the length (180 = left side, muzzle to the left)"""
import sys,importlib,numpy as np,time
from PIL import Image,ImageDraw
from multiprocessing import Pool
from gk import load
from clay import shot
CC={'P':(.52,.50,.46),'Q':(.42,.26,.15),'A':(.30,.36,.42),'M':(.13,.135,.15),'B':(.55,.56,.6),'K':(.06,.06,.07),'R':(.035,.035,.04),'G':(.1,.12,.35)}
def one(a):
    n,V,W,H=a;mo,fn=n.split('.');M=importlib.import_module(mo);t=time.time();m=load(fn,getattr(M,fn));col=np.array([CC[m['pc'][g]] for g in m['part']],np.float32);O=[];sy=m['size'][1]
    for v in V:
        fx,fy,z=(v+[.5,sy/2,1.])[2:5] if len(v)<5 else v[2:5];O.append(shot(m['P'],m['N'],m['I'],col,v[0],v[1],np.array([fx,fy,0.]),z*min(1,(H/W)*.92/max(sy,1e-3) if len(v)<5 else 1),W,H))
    return n,O,(len(m['P']),len(m['I']),len(m['pc'])),(m['lo'].round(3).tolist(),m['hi'].round(3).tolist()),round(time.time()-t,1)
if __name__=='__main__':
    L=sys.argv[2].split(',');V=[[float(x) for x in v.split(',')] for v in (sys.argv[3] if len(sys.argv)>3 else '180,0;0,0;215,22;35,22').split(';')];W=int(sys.argv[4]) if len(sys.argv)>4 else 760;H=int(sys.argv[5]) if len(sys.argv)>5 else 340;C=int(sys.argv[6]) if len(sys.argv)>6 else 2
    with Pool(min(4,len(L))) as p: R=p.map(one,[(n,V,W,H) for n in L],1)
    k=len(L)*len(V);O=Image.new('RGB',(W*C,H*((k+C-1)//C)),(255,255,255));i=0
    for n,S,c,b,t in R:
        print(n,'verts',c[0],'tris',c[1],'parts',c[2],b,t,'s')
        for s in S: O.paste(s,((i%C)*W,(i//C)*H));ImageDraw.Draw(O).text(((i%C)*W+6,(i//C)*H+4),n,(200,0,0));i+=1
    O.save(sys.argv[1],quality=90)
