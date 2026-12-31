import sys,os;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../assets']
from head import *;from eyes import *;from hair import *;import pack
from PIL import Image
def norm(m):
    pack.normals(m);return m
def build(F,sk,style,haircol,iris,S=1024,**kw):
    """атлас 2S x S: ліворуч шкіра; праворуч волосся й очі"""
    c,h,m=skin(F,S,sk,haircol,**kw);v,u=np.mgrid[0:S,0:S];th=u2th((u+.5)/S);y=Y1-(Y1-Y0)*(v+.5)/S
    if style:hl=hairline(F,th);n=gf(np.random.default_rng(5).normal(size=(S,S)),1.5);n/=n.std();k=ss(hl-.004,hl+.007,y+n*.0012)*.88;c=c*(1-k[...,None])+np.array(haircol)*(.70+.24*min(1,sum(haircol)/330))*(1+.10*gf(np.random.default_rng(6).normal(size=(S,S)),(9,.7))[...,None]*9)*k[...,None]
    a=np.where(m['hole'],0,255);A=np.zeros((S,2*S,4),np.uint8);A[:,:S]=np.dstack([c,a]).astype(np.uint8);H=card_tex(S//2,S//2,haircol,curl=.12 if style=='curly' else 0) if style else None
    if style:A[:S//2,S:S+S//2]=H
    e=eye_tex(256,iris);A[S//2:S//2+256,S:S+256]=np.dstack([e,np.full((256,256),255)]).astype(np.uint8)
    N=np.zeros((S,2*S,3),np.uint8);N[:]=(128,128,255);N[:,:S]=normal_map(h,S,.42).astype(np.uint8)
    b=mesh(F);b=norm(b);b['uv']=b['uv']*[.5,1];L=[b]+eyeballs(F,(.5,.5,256/(2*S),256/S));E_=ears(F,(0,0,.5,1));
    for q in E_:q.pop('relief');norm(q);L.append(q)
    if style:L.append(hair(F,style,(.5,0,.25,.5),F.seed))
    for q in L:q['uv']=np.clip(q['uv'],0,1)
    return pack.cat([{k:q[k] for k in('p','n','uv','i')} for q in L]),Image.fromarray(A),Image.fromarray(N)
if __name__=='__main__':
    O=sys.argv[1]
    T=dict(a=(Face(f=0,seed=1),'light','short',(52,34,24),(88,116,128),dict(beard=.45)),b=(Face(f=1,seed=2,lips=1.1),'tan','long',(58,34,22),(92,60,36),dict(makeup=1)),c=(Face(f=0,seed=3,nose=1.05,nosew=1.25,lips=1.3,jaw=1.04),'dark','crop',(18,14,13),(48,30,20),dict(beard=.25)),d=(Face(f=1,seed=4,nose=.92,eyey=.001),'fair','pony',(150,104,62),(104,132,110),dict(fre=.7)))
    for k,(F,sk,st,hc,ir,kw) in T.items():
        if sys.argv[2:] and k not in sys.argv[2:]:continue
        m,A,N=build(F,sk,st,hc,ir,**kw);print(k,len(m['i']),pack.write(f'{O}/h_{k}.bin',{},dict(m=m)));A.save(f'{O}/h_{k}.png');N.save(f'{O}/h_{k}n.png')
