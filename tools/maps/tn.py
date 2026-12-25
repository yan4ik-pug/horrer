"""tools for seamless procedural textures (everything wraps round)"""
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
N=1024
def rng(s): return np.random.default_rng(s)
def nz(seed,lo=2,hi=N/2,beta=1.0,n=None,ax=(1.,1.)):
    """noise with frequencies from lo to hi waves per tile, spectrum 1/f^beta, mean 0 and deviation 1; ax stretches it"""
    n=n or N;f=np.fft.fft2(rng(seed).normal(size=(n,n)));k=np.fft.fftfreq(n)*n;ky,kx=np.meshgrid(k*ax[1],k*ax[0],indexing='ij');r=np.hypot(kx,ky);r[0,0]=1
    w=r**(-beta)*(1/(1+(lo/np.maximum(r,1e-3))**8))*(1/(1+(r/hi)**8));w[0,0]=0;g=np.fft.ifft2(f*w).real;return (g-g.mean())/(g.std()+1e-9)
def blur(a,s): return ndi.gaussian_filter(a,s if a.ndim==2 else (s,s,0),mode='wrap')
def warp(a,dx,dy):
    n=a.shape[0];y,x=np.mgrid[0:n,0:n].astype(np.float32);c=[(y+dy)%n,(x+dx)%n]
    if a.ndim==2: return ndi.map_coordinates(a,c,order=1,mode='grid-wrap')
    return np.stack([ndi.map_coordinates(a[...,i],c,order=1,mode='grid-wrap') for i in range(a.shape[2])],-1)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def mix(a,b,t):
    a,b=np.asarray(a,float),np.asarray(b,float);t=t[...,None] if (np.ndim(t)==2 and (a.ndim in(1,3) or b.ndim in(1,3))) else t;return a*(1-t)+b*t
def col(h): return np.array([int(h[i:i+2],16) for i in (0,2,4)])/255.
def ramp(t,stops):
    xs=[s[0] for s in stops];c=np.array([col(s[1]) if isinstance(s[1],str) else s[1] for s in stops]);return np.stack([np.interp(t,xs,c[:,i]) for i in range(3)],-1)
def vor(cells,seed,jit=.9,n=None,asp=(1,1),hexa=True):
    """cells of a wrapped Voronoi pattern: distance to the border, id, centre offset (px)"""
    n=n or N;r=rng(seed);cy,cx=cells;P=[]
    for i in range(cy):
        for j in range(cx): P.append(((j+.5*(i%2)*hexa+.5+(r.random()-.5)*jit)/cx%1,(i+.5+(r.random()-.5)*jit)/cy%1))
    P=np.array(P);m=len(P);Q=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]);ids=np.tile(np.arange(m),9);S=np.array(asp,float);t=cKDTree(Q*S)
    y,x=np.mgrid[0:n,0:n];X=np.stack([(x.ravel()+.5)/n,(y.ravel()+.5)/n],1);d,k=t.query(X*S,k=3);a,b,c=Q[k[:,0]]*S,Q[k[:,1]]*S,Q[k[:,2]]*S;Y=X*S
    def bis(p,q): v=q-p;l=np.linalg.norm(v,axis=1)+1e-9;return (((p+q)/2-Y)*v).sum(1)/l
    e=np.minimum(bis(a,b),bis(a,c));return (e*n).reshape(n,n),ids[k[:,0]].reshape(n,n),((X-Q[k[:,0]])*n).reshape(n,n,2),m
def blocks(rows,seed,wmin=.5,wmax=1.1,hv=.25,widths=None,n=None,shift=.5):
    """courses of stones: distance to the edge (px), id, local coordinates; rows = number of courses, widths in units of 1/rows"""
    n=n or N;r=rng(seed);h=1+(r.random(rows)-.5)*2*hv;h=h/h.sum()*n;yb=np.concatenate([[0],np.cumsum(h)]);E=np.zeros((n,n),np.float32);ID=np.zeros((n,n),int);U=np.zeros((n,n),np.float32);V=np.zeros((n,n),np.float32);WW=np.zeros((n,n),np.float32);HH=np.zeros((n,n),np.float32);c=0
    y,x=np.arange(n)+.5,np.arange(n)+.5
    for i in range(rows):
        if widths: k=widths;w=np.ones(k)
        else:
            w=[];tot=0
            while tot<rows*1.0: q=wmin+(wmax-wmin)*r.random();w.append(q);tot+=q
            w=np.array(w)
        w=w/w.sum()*n;o=(i%2)*shift*w[0]+(0 if widths else r.random()*n);xb=np.concatenate([[0],np.cumsum(w)]);X=(x-o)%n;j=np.clip(np.searchsorted(xb,X,side='right')-1,0,len(w)-1);u=X-xb[j];ys=np.where((y>=yb[i])&(y<yb[i+1]))[0]
        for q in ys:
            v=y[q]-yb[i];E[q]=np.minimum(np.minimum(u,w[j]-u),min(v,h[i]-v));ID[q]=c+j;U[q]=u;V[q]=v;WW[q]=w[j];HH[q]=h[i]
        c+=len(w)
    return E,ID,U,V,WW,HH,c
def rrect(U,V,W,H,r):
    """distance to the edge of a stone with round corners"""
    a=np.abs(U-W/2)-(W/2-r);b=np.abs(V-H/2)-(H/2-r);return -(np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r)
def cav(h,s,k): return np.clip(1-k*np.maximum(blur(h,s)-h,0),0,1.2)
def edge(h,s,k): return np.maximum(h-blur(h,s),0)*k
def cracks(seed,cells=(5,5),w=1.2,keep=.35,wob=26):
    e,i,o,m=vor(cells,seed,.95);dx,dy=[nz(seed+j,1.5,9,1.8)*wob*.75+nz(seed+j+40,24,160,1.1)*1.5 for j in (1,2)];e=warp(e,dx,dy);k=ss(.0,.8,nz(seed+3,1.5,6,1.2)+keep*2-1);return ss(w*1.6,w*.3,e)*k
def out(name,rgb,h,q=90,n=None):
    """colour (sRGB 0..1) and height go to one picture side by side: left colour, right height"""
    from PIL import Image
    rgb=np.clip(rgb,0,1);h=(h-np.percentile(h,.3))/(np.percentile(h,99.7)-np.percentile(h,.3)+1e-9);h=np.clip(h,0,1);n0=rgb.shape[0]
    a=np.concatenate([rgb,np.repeat(h[...,None],3,2)],1);im=Image.fromarray((a*255+.5).astype(np.uint8))
    if n and n!=n0: im=im.resize((n*2,n),Image.LANCZOS)
    im.save(name,quality=q,subsampling=0)
def grain(seed,a=.02): return rng(seed).normal(size=(N,N))*a
