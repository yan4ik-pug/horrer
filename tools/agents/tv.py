"""the light model with its picture, lit like in the game. python3 tv.py name out views px lod"""
import numpy as np,sys
from rv import scene
from PIL import Image
def tshow(name,path,views=(0,90,180,270),px=430,l=0,box=None,nm=True,bg=(70,72,76),k=1.):
    z=np.load(f'lo_{name}.npz');P,F,U,N=z[f'P{l}'],z[f'F{l}'].astype(int),z[f'U{l}'],z[f'N{l}'];T=np.asarray(Image.open(f'tx_{name}.png')).astype(np.float32)/255;NM=np.asarray(Image.open(f'nm_{name}.png')).astype(np.float32)/255;S=T.shape[0];lo,hi=(P.min(0),P.max(0)) if box is None else map(np.array,box);c=(lo+hi)/2;h=(hi[1]-lo[1])*1.03;wd=max(hi[0]-lo[0],hi[2]-lo[2])*1.03;sc=scene(P,F);out=[];W=px;H=int(px*h/wd)
    def smp(I,u): 
        x=np.clip(u[:,0]*S-.5,0,S-1.001);y=np.clip(u[:,1]*S-.5,0,S-1.001);i=x.astype(int);j=y.astype(int);a=(x-i)[:,None];b=(y-j)[:,None];return (I[j,i]*(1-a)+I[j,i+1]*a)*(1-b)+(I[j+1,i]*(1-a)+I[j+1,i+1]*a)*b
    for a in views:
        r=np.radians(a);fw=np.array([np.sin(r),0,np.cos(r)]);rt=np.array([-np.cos(r),0,np.sin(r)]);up=np.array([0,1.,0]);ac=np.zeros((H*W,3));Q=2
        for sy in range(Q):
            for sx in range(Q):
                XX,YY=np.meshgrid((np.arange(W)+(sx+.5)/Q)/W-.5,.5-(np.arange(H)+(sy+.5)/Q)/H);O=c+XX.reshape(-1,1)*wd*rt+YY.reshape(-1,1)*h*up-fw*4;D=np.tile(fw,(len(O),1));res=sc.run(O.astype(np.float32),D.astype(np.float32),output=True);t=res['primID'];hit=t>=0;t=t[hit];u,v=res['u'][hit][:,None],res['v'][hit][:,None];w=1-u-v;f=F[t];uv=U[f[:,0]]*w+U[f[:,1]]*u+U[f[:,2]]*v;n=N[f[:,0]]*w+N[f[:,1]]*u+N[f[:,2]]*v;n/=np.linalg.norm(n,axis=1,keepdims=True);cc=smp(T,uv);gl=np.full(len(cc),.2)
                if nm:
                    m=smp(NM,uv);e1=P[f[:,1]]-P[f[:,0]];e2=P[f[:,2]]-P[f[:,0]];d1=U[f[:,1]]-U[f[:,0]];d2=U[f[:,2]]-U[f[:,0]];dt=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];dt=np.where(np.abs(dt)<1e-12,1e-12,dt)[:,None];Tu=(e1*d2[:,1:]-e2*d1[:,1:])/dt;Tv=(e2*d1[:,:1]-e1*d2[:,:1])/dt
                    Tu-=n*(Tu*n).sum(1)[:,None];Tv-=n*(Tv*n).sum(1)[:,None];Tu/=np.maximum(np.linalg.norm(Tu,axis=1,keepdims=True),1e-9);Tv/=np.maximum(np.linalg.norm(Tv,axis=1,keepdims=True),1e-9);x=(m[:,0]*2-1)*1.;y=(m[:,1]*2-1)*1.;zz=np.sqrt(np.maximum(1-x*x-y*y,.05));n=Tu*x[:,None]+Tv*y[:,None]+n*zz[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True);gl=m[:,2]
                L=-fw*.6-rt*.6+up*.75;L/=np.linalg.norm(L);R=-fw*-.5+rt*.8+up*.3;R/=np.linalg.norm(R);hv=L-fw;hv/=np.linalg.norm(hv);e=np.clip((n*L).sum(1),0,None)*1.15+(.55+.25*n[:,1])+np.clip((n*R).sum(1),0,None)*.35;sp=np.clip((n*hv).sum(1),0,1)**(4+gl**2*90)*gl*gl*.8;q=cc**2*e[:,None]*k+sp[:,None]*.35;q=np.sqrt(q/(q+.75)*1.55);im=np.tile(np.array(bg)/255.,(W*H,1));im[hit]=np.clip(q,0,1);ac+=im
        out.append((ac/Q/Q).reshape(H,W,3))
    im=np.concatenate(out,1);Image.fromarray((im*255).astype(np.uint8)).save(path,quality=92);return im.shape
if __name__=='__main__':
    n=sys.argv[1];print(tshow(n,sys.argv[2],views=eval(sys.argv[3]) if len(sys.argv)>3 else (0,90,180,270),px=int(sys.argv[4]) if len(sys.argv)>4 else 430,l=int(sys.argv[5]) if len(sys.argv)>5 else 0,box=eval(sys.argv[6]) if len(sys.argv)>6 else None))
