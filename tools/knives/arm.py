# strokes: the blade and the place are given, the turn round the blade and the elbow are found so that the wrist is not broken
import json,sys,numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Ro
K='/tmp/claude-0/s/820588600785/scratchpad/kf/';ROW=json.load(open(K+'rows.json'));B={0:[.13,-.115,-.4,.4,.95,-.1],2:[.12,-.115,-.38,.35,1.05,-.15],3:[.13,-.115,-.4,.3,.75,-1.25],6:[.14,-.12,-.42,.36,.95,-.1]}
Rg=lambda p,y,r:Ro.from_euler('YXZ',[y,p,r]).as_matrix()
E0=np.array([.3,-.46,.06]);SH=np.array([.19,-.24,.08])
def grip(kt): r=ROW[str(kt)];return Ro.from_rotvec(r[:3]).as_matrix(),np.array(r[3:6])
def wrist(kt,p,y,r,P):
    G,t=grip(kt);R=Rg(p,y,r);return R@G,np.array(P)+R@t
def bend(H,W,E):
    d=E-W;d/=np.linalg.norm(d);v=H.T@d   # the forearm seen from the hand: straight = (0,0,-1)
    return np.degrees(np.arctan2(v[1],-v[2])),np.degrees(np.arctan2(v[0],-v[2])),v
if __name__=='__main__':
    for kt in (0,1,2,3,4,5,6,7):
        b=B.get(kt,B[0]);H,W=wrist(kt,*b[3:],b[:3]);f,d,v=bend(H,W,E0);print(kt,'W',np.round(W,3),'back',np.round(H[:,1],2),'thumb',np.round(H[:,0],2),'fingers',np.round(H[:,2],2),'flex %.0f dev %.0f'%(f,d))
