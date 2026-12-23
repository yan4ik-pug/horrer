import sys,numpy as np;from wlib import *;from PIL import Image,ImageDraw
import colorsys
def render(k,W=860):
    m=load(k);cl,nc=comps(m['P'],m['I']);rng=np.random.default_rng(3);pal=np.array([colorsys.hsv_to_rgb(h,s,v) for h,s,v in zip(rng.random(nc),rng.uniform(.4,1,nc),rng.uniform(.5,1,nc))])
    out=[]
    for side in (1,-1):
        tid,hit=cast(m,W,side);H=tid.shape[0];h=tid>=0;b=bary(m,tid[h],hit[h]);I=m['I'][tid[h]]
        n=(m['N'][I]*b[:,:,None]).sum(1);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6);uv=(m['U'][I]*b[:,:,None]).sum(1)
        l=np.array([.35*side,.75,.55*side]);l/=np.linalg.norm(l);sh=.45+.55*np.abs(n@l)
        for mode in (0,1):
            im=np.full((H,W,3),.32)
            if mode==0:
                c=np.zeros((h.sum(),3));mi=m['mi'][tid[h]]
                for q,T in enumerate(m['T']):
                    s=mi==q
                    if s.any(): c[s]=samp(T,uv[s]) if T is not None else .25
                im[h]=np.clip(c*sh[:,None]*1.35,0,1)
            else: im[h]=pal[cl[tid[h]]]*sh[:,None]
            out.append(Image.fromarray((im*255).astype(np.uint8)))
    H=out[0].size[1];g=Image.new('RGB',(W*2+6,H*2+6));[g.paste(o,((i%2)*(W+6),(i//2)*(H+6))) for i,o in enumerate(out)]
    d=ImageDraw.Draw(g);d.text((6,4),f"{k} tris {len(m['I'])} comps {nc} size {np.round(m['size'],3)} mats {len(m['T'])} tex {[None if t is None else t.shape[:2] for t in m['T']]}",fill=(255,255,0))
    g.save(f'v0_{k}.jpg',quality=88);print(k,g.size,nc,len(m['I']),[None if t is None else t.shape[:2] for t in m['T']])
for k in sys.argv[1:]: render(k)
