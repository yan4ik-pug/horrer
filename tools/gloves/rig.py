"""The hand of the player: joints, bends, and how a point of the open glove follows them. Frame of the right hand: x to the thumb, y out of the back, z along the fingers; metres; 0 = the wrist."""
import numpy as np
f32=np.float32
def rx(a): c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
D=np.pi/180
# fingers: place of the knuckle, lengths, spread and bends of the open hand
FG=[dict(o=(.0305,.0010,.0905),L=(.0480,.0295,.0262),b=(5.5,8,12,9)),
    dict(o=(.0094,.0036,.0950),L=(.0530,.0335,.0270),b=(.5,8,13,9)),
    dict(o=(-.0122,.0020,.0905),L=(.0492,.0315,.0267),b=(-5,9,14,9)),
    dict(o=(-.0320,-.0024,.0825),L=(.0390,.0232,.0236),b=(-12,10,15,9))]
TB=dict(o=(.0200,-.0075,.0150),L=(.0440,.0345,.0310),b=(39,-3,-44,0,6,7)) # yaw, pitch, roll, bends
# how long each joint bends and where the frames are kept
W_=[(.0135,.0090,.0072)]*3+[(.0120,.0075,.0062),(.0130,.0105,.0085)]
def basis(yaw,pitch,roll): return ry(yaw*D)@rx(-pitch*D)@rz(roll*D)
KP=[-1,-.36,.0,.36,1],[-1,-.42,0,.42,1],[-1,0,1]
def knots(i):
    L=(FG[i] if i<4 else TB)['L'];J=np.r_[0,np.cumsum(L)[:-1]]
    if i<4: return np.concatenate([J[k]+np.array(KP[k])*W_[i][k] for k in range(3)])
    return np.concatenate([[-.02]]+[J[k]+np.array(KP[k])*W_[i][k] for k in (1,2)])
def axis(i,pose,m=101):
    """axis of finger i for a pose: s, places, frames (columns across, out of the back, along)"""
    f=FG[i] if i<4 else TB;L=f['L'];w=W_[i];tot=sum(L);s0=-.0275 if i<4 else -.02;s=np.linspace(s0,tot,m);ds=s[1]-s[0];J=np.r_[0,np.cumsum(L)[:-1]];o=np.array(f['o'],float)
    q=np.stack([(lambda t:t*t*(3-2*t))(np.clip((s-(j-wi))/(2*wi),0,1)) for j,wi in zip(J,w)],1);R=np.zeros((m,3,3))
    for k in range(m):
        if i<4: R[k]=ry(pose[0]*D*q[k,0])@rz(-pose[0]*.5*D*q[k,0])@rx(pose[1]*D*q[k,0])@rx(pose[2]*D*q[k,1])@rx(pose[3]*D*q[k,2])
        else: R[k]=basis(*pose[:3])@rx(pose[3]*D)@rx(pose[4]*D*q[k,1])@rx(pose[5]*D*q[k,2])
    d=R[:,:,2];P=np.r_[[np.zeros(3)],np.cumsum((d[1:]+d[:-1])/2*ds,0)];j0=np.array([np.interp(0,s,P[:,c]) for c in range(3)]);return s,P-j0+o,R
OPEN=[f['b'] for f in FG]+[TB['b']]+[(0,0,0)]
RA=[axis(i,OPEN[i]) for i in range(5)]
def at(A,x):
    s,C,R=A;k=np.clip(np.searchsorted(s,x)-1,0,len(s)-2);t=(x-s[k])/(s[k+1]-s[k]);r=R[k]*(1-t)+R[k+1]*t
    z=r[:,2]/np.linalg.norm(r[:,2]);y=r[:,1]-(r[:,1]@z)*z;y/=np.linalg.norm(y);return C[k]*(1-t)+C[k+1]*t,np.stack([np.cross(y,z),y,z],1)
KN=[knots(i) for i in range(5)]
# the wrist: bend (up +), turn to the thumb side (+), twist of the forearm, spread over z
WZ=np.array([.012,.002,-.008,-.018,-.030]);WQ=np.array([0,.2,.5,.8,1.])
def bones(pose):
    """matrices 3x4 for all bones: 0 the palm, then 13 (thumb 9) for every finger, then 5 of the wrist"""
    B=[np.eye(3,4)]
    for i in range(5):
        A=axis(i,pose[i])
        for x in KN[i]:
            c0,r0=at(RA[i],x);c,r=at(A,x);M=r@r0.T;B.append(np.c_[M,c-M@c0])
    b,t,w=pose[5];piv=np.array([0,-.002,-.006])
    for q in WQ: M=ry(-t*q*D)@rx(-b*q*D)@rz(w*q*D);B.append(np.c_[M,piv-M@piv])
    return np.array(B)
OFS=np.r_[1,1+np.cumsum([len(k) for k in KN])] # first bone of finger i; OFS[5] = the wrist
NB=OFS[5]+len(WZ)
def pose_pts(P,I,W,pose,N=None):
    B=bones(pose);M=(B[I]*W[:,:,None,None]).sum(1);X=np.einsum('nij,nj->ni',M[:,:,:3],P)+M[:,:,3]
    if N is None: return X
    n=np.einsum('nij,nj->ni',M[:,:,:3],N);return X,n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
if __name__=='__main__':
    print(NB,OFS,[k.round(3) for k in KN]);B=bones(OPEN);print(np.abs(B-np.eye(3,4)).max())
    for i in range(5): print(i,RA[i][1][-1].round(4))
