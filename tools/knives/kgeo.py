"""Knives of a real size with round handles: takes the meshes of the skins (../sk/geo_*.npz), cuts the big faces of the handle and swells it. python3 kgeo.py -> kg_{name}.npz (hand space, metres) and g_{name}.json for the page"""
import numpy as np,json,base64,sys
S='/tmp/claude-0/s/820588600785/scratchpad/'
OLD={6:('kuk',.4,.8),0:('kn0',.34,.67),1:('kn1',.36,.5),2:('kn2',.3,.5),3:('kn3',.22,.8),4:('kn4',.36,.61),5:('kn5',.34,.5),7:('kn6',.32,.58)}
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bump(x,a,b,c,d): return ss(a,b,x)*(1-ss(c,d,x))
def load(kt):
    k,L,bf=OLD[kt];z=np.load(S+f'sk/geo_{k}.npz');P=z['P'].astype(float);lo,hi=P.min(0),P.max(0);s=L/(hi[2]-lo[2])*.95;o=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]+bf*(hi[2]-lo[2])]);return (P-o)*s,z['N'].astype(float),z['uv'].astype(float),z['F'].astype(int),z['cls'],s,o
def split(P,A,F,want,it=4):
    """cuts every edge for which want(a,b) says so, no holes at the borders: P places, A other numbers of the corners"""
    for _ in range(it):
        # an edge is cut on both sides alike: the decision is taken by places only
        E=np.sort(F[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),1);u,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.reshape(-1,3);c=want(P[u[:,0]],P[u[:,1]])
        if not c.any(): break
        nid=np.full(len(u),-1);nid[c]=len(P)+np.arange(c.sum());m=u[c];P=np.vstack([P,(P[m[:,0]]+P[m[:,1]])/2]);A=np.vstack([A,(A[m[:,0]]+A[m[:,1]])/2]);M=nid[inv];n=(M>=0).sum(1);O=[F[n==0]]
        f,m=F[n==3],M[n==3];O+=[np.stack([f[:,0],m[:,0],m[:,2]],1),np.stack([f[:,1],m[:,1],m[:,0]],1),np.stack([f[:,2],m[:,2],m[:,1]],1),m]
        for r in range(3):
            q=(n==1)&(M[:,r]>=0);f,m=np.roll(F[q],-r,1),M[q,r];O+=[np.stack([f[:,0],m,f[:,2]],1),np.stack([m,f[:,1],f[:,2]],1)]
            q=(n==2)&(M[:,r]<0);f,m=np.roll(F[q],-r,1),np.roll(M[q],-r,1);O+=[np.stack([f[:,2],m[:,2],m[:,1]],1),np.stack([f[:,0],f[:,1],m[:,1]],1),np.stack([f[:,0],m[:,1],m[:,2]],1)]
        F=np.vstack(O)
    return P,A,F
def warp(P,N,f,e=2e-5):
    """moves the corners, turns the normals by the change of the shape"""
    Q=f(P);J=np.stack([(f(P+np.eye(3)[i]*e)-f(P-np.eye(3)[i]*e))/(2*e) for i in range(3)],2);n=np.linalg.solve(np.swapaxes(J,1,2),N[:,:,None])[:,:,0];return Q,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def prof(P,F,zs,ax=2,oth=1,sel=None):
    """limits of the shape in planes across the axis"""
    T=P[F];lo,hi=[],[]
    for z in zs:
        q=T[(T[:,:,ax].min(1)<=z)&(T[:,:,ax].max(1)>=z)];v=[]
        for i in range(3):
            a,b=q[:,i],q[:,(i+1)%3];d=b[:,ax]-a[:,ax];k=np.abs(d)>1e-9;t=(z-a[k,ax])/d[k];o=(t>=0)&(t<=1);v.append(a[k][o][:,oth]+(b[k][o][:,oth]-a[k][o][:,oth])*t[o])
        v=np.concatenate(v) if v else np.array([0.]);lo.append(v.min() if len(v) else np.nan);hi.append(v.max() if len(v) else np.nan)
    return np.array(lo),np.array(hi)
def smooth(a,n=5):
    k=np.ones(n)/n;return np.convolve(np.pad(a,(n//2,n//2),'edge'),k,'valid')
