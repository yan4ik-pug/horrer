"""Light model + pictures -> one file for the game: picture (JPG), mesh with bone weights, sizes at the end; relief picture apart for the menu."""
import numpy as np,sys,struct,io
from body import *;from body import _u,_f
from shirt import arms
from PIL import Image
from scipy.spatial import cKDTree
SS=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
# bones: 0 body 1 arms 2,3 thighs (left, right) 4,5 shins 6 head 7,8,11 right arm, forearm, hand 9,10,12 left
def legw(P):
    x,y=P[:,0],P[:,1];W=np.zeros((len(P),13));k=1-SS(.385,.585,y);t=1-SS(.69,.985,y);r=.003+.05*SS(.72,.90,y);q=np.where(y<.70,(x>0)*1.,SS(-r,r,x));W[:,0]=t*0+(1-t);W[:,2]=t*(1-q)*(1-k);W[:,3]=t*q*(1-k);W[:,4]=t*(1-q)*k;W[:,5]=t*q*k;return W
def neckw(P,y0=1.495,y1=1.605): h=SS(y0,y1,P[:,1]+.10*(P[:,2]-.02));W=np.zeros((len(P),13));W[:,0]=1-h;W[:,6]=h;return W
def armj(P):
    """upper arm / forearm / hand shares for points of the arm"""
    s=np.where(P[:,0]>0,1.,-1.);q=P*np.stack([s,np.ones_like(s),np.ones_like(s)],1);n=_u+_f;n/=np.linalg.norm(n);e=(q-EL)@n;f=SS(-.042,.042,e);tf=(q-EL)@_f;h=SS(FA-.022,FA+.020,tf)*(f>.99);return s,1-f,f*(1-h),f*h
def put(W,s,m,u,f,h):
    r=s>0;W[r&m,7]=u[r&m];W[r&m,8]=f[r&m];W[r&m,11]=h[r&m];l=(~r)&m;W[l,9]=u[l];W[l,10]=f[l];W[l,12]=h[l]
def shirtw(z,name_i,Q):
    """shoulder: the share of the arm is spread over the cloth between the trunk and the sleeve"""
    import cloth;F=z['F'][z['I']==name_i];u,j=np.unique(F,return_inverse=True);V=z['V'][u];F=j.reshape(-1,3);kd=cKDTree(V)
    # thin the cloth: one point per 9 mm cell
    c=np.round(V/.009).astype(np.int64);key=np.unique(c,axis=0,return_inverse=True)[1].ravel();m=key.max()+1;cn=np.bincount(key,minlength=m);X=np.stack([np.bincount(key,V[:,i],m)/cn for i in range(3)],1);E=np.concatenate([key[F[:,[0,1]]],key[F[:,[1,2]]],key[F[:,[2,0]]]]);E=E[E[:,0]!=E[:,1]];E=np.unique(np.sort(E,1),axis=0)
    wa,wf,t,an,s=arms(X);sg=np.where(X[:,0]>0,1.,-1.);q=X*np.stack([sg,np.ones_like(sg),np.ones_like(sg)],1);tu=(q-SH)@_u;ru=np.linalg.norm(q-SH-tu[:,None]*_u,axis=1);arm=(wa>.5)&((t>.115)|(ru<.0));side=np.abs(X[:,0])
    fixed0=(side<.128)|((wa<.5)&(X[:,1]<1.30))|((X[:,1]<1.36)&(side<.165)&(wa<.5));A=np.where(arm,1.,np.where(fixed0,0.,.5));free=~arm&~fixed0
    from scipy.sparse import coo_matrix
    n=len(X);w=np.ones(len(E));M=coo_matrix((np.concatenate([w,w]),(np.concatenate([E[:,0],E[:,1]]),np.concatenate([E[:,1],E[:,0]]))),shape=(n,n)).tocsr();dg=np.maximum(np.asarray(M.sum(1)).ravel(),1)
    for _ in range(500): B=M@A/dg;A=np.where(free,B,A)
    d,i=cKDTree(X).query(Q,k=4,workers=-1);w=1/np.maximum(d,1e-4)**2;return (A[i]*w).sum(1)/w.sum(1)
RIGID={'helmet','rails','ears','chin','goggles','lens','gstrap','shades','glass','hat','nvg','headset','visor','beard','badge','mic','nvlens','frame','hband'}
def weights(z,P,L,names):
    W=np.zeros((len(P),13));nm=np.array([str(names[i]).rstrip('0123456789-') for i in L]);full=np.array([str(names[i]) for i in L]);y=P[:,1]
    leg=np.isin(nm,['pants','kstrap','hs_strap','hs_up','loops','fly','thigh','tstrap']);W[leg]=legw(P[leg])
    # pads follow the cloth under them
    k=np.isin(nm,['pad','cup']);Q=P[k].copy();Q[:,1]=np.clip(Q[:,1],.02,.7);W[k]=legw(Q)
    k=nm=='holster';Q=P[k].copy();Q[:,1]=.715;W[k]=legw(Q)
    k=np.isin(nm,['boot','sole','lace']);W[k,4]=P[k,0]<=0;W[k,5]=P[k,0]>0
    k=np.isin(nm,['face','mask','under','eyes','wrap','scarf','neck','hair']);W[k]=neckw(P[k]);k=nm=='scarf';W[k]=neckw(P[k],1.50,1.64)
    k=np.isin(nm,list(RIGID));W[k,6]=1
    s,u,f,h=armj(P)
    k=np.isin(nm,['arm','cuff','watch']);put(W,s,k,u,f,h*(nm!='cuff'));g=(nm=='cuff')&k;W[g]/=np.maximum(W[g].sum(1),1e-9)[:,None]
    k=np.isin(nm,['hand','glove','plate']);put(W,s,k,u*0,1-h,h)
    k=nm=='shirt'
    if k.any():
        i=[str(n) for n in names].index('shirt');A=shirtw(z,i,P[k]);X=P[k];u_,f_,h_=u[k],f[k],h[k];w=np.zeros((k.sum(),13));put(w,s[k],np.ones(len(X),bool),u_*A,(f_+h_)*A,0*h_);w[:,0]=1-A;W[k]=w
    k=nm=='spad';W[k]=0;put(W,s,k,np.full(len(P),.72),f*0,h*0);W[k,0]=.28
    r=W.sum(1)<1e-6;W[r,0]=1;W/=W.sum(1)[:,None]
    # four biggest
    I=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,I,1);w[w<.004]=0;w/=w.sum(1)[:,None];b=np.round(w*255).astype(int);b[:,0]+=255-b.sum(1);I[b==0]=0;return I.astype(np.uint8),b.astype(np.uint8)
def order(F,n):
    """triangles in the order that suits the vertex cache, vertices in the order of use"""
    m=np.full(n,-1);c=0;o=[]
    f=F.reshape(-1);u,i=np.unique(f,return_index=True);p=u[np.argsort(i)];m[p]=np.arange(len(p));return m[F],p
def export(name,out,q=88,qn=84):
    z=np.load(f'hi_{name}.npz');lo=np.load(f'lo_{name}.npz');names=lo['names'];mesh=b'';hd=[];pk=[]
    for l in range(3):
        P,N,U,F,L=(lo[f'{c}{l}'] for c in 'PNUFL');F,p=order(F,len(P));P,N,U,L=P[p],N[p],U[p],L[p];I,w=weights(z,P,L,names);mn=P.min(0);sc=float((P.max(0)-mn).max());q16=np.round((P-mn)/sc*65535).astype('<u2');n8=np.zeros((len(P),4),np.int8);n8[:,:3]=np.round(N*127);u16=np.round(np.clip(U,0,1)*65535).astype('<u2');f16=F.reshape(-1).astype('<u2');assert len(P)<65536
        # differences between neighbours, low and high bytes apart: packs twice better
        hd+=[struct.pack('<2I4f',len(P),F.size,*mn,sc)];d16=lambda a:(lambda d:np.concatenate([(d&255).astype(np.uint8),(d>>8).astype(np.uint8)]).tobytes())(np.diff(a.astype(np.int64),prepend=0)&65535);d8=lambda a:(np.diff(a.astype(np.int64),prepend=0)&255).astype(np.uint8).tobytes()
        pk+=[d16(q16[:,i]) for i in range(3)]+[d8(n8[:,i]) for i in range(3)]+[d16(u16[:,i]) for i in range(2)]+[I[:,i].tobytes() for i in range(4)]+[d8(w[:,i]) for i in range(4)]+[d16(f16)]
    import zlib;co=zlib.compressobj(9,zlib.DEFLATED,-15);raw=b''.join(hd)+b''.join(pk);mesh=co.compress(raw)+co.flush();c=io.BytesIO();Image.open(f'tx_{name}.png').convert('RGB').save(c,'JPEG',quality=q,optimize=True,progressive=False,subsampling=1);c=c.getvalue();c+=b'\0'*(-len(c)%4);b=c+mesh+struct.pack('<4I',len(c),len(mesh),0x31544741,len(raw));open(out+'.jpg','wb').write(b)
    n=io.BytesIO();Image.open(f'nm_{name}.png').convert('RGB').save(n,'JPEG',quality=qn,optimize=True,subsampling=0);open(out+'_n.jpg','wb').write(n.getvalue());print(name,'picture',len(c)//1024,'mesh',len(raw)//1024,'->',len(mesh)//1024,'relief',len(n.getvalue())//1024,'KB')
if __name__=='__main__':
    import os;D='/home/user/horrer/ag';os.makedirs(D,exist_ok=True)
    for a in sys.argv[1:]: n,i=a.split('=');export(n,f'{D}/{i}')
