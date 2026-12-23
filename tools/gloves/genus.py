import numpy as np,sys
from scipy.spatial import cKDTree
z=np.load(sys.argv[1] if len(sys.argv)>1 else 'hi.npz');V=(z['V'] if 'V' in z else z['P']).astype(float);F=z['F']
E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u=np.unique(E,axis=0);print('chi',len(np.unique(F))-len(u)+len(F))
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
n,l=connected_components(coo_matrix((np.ones(len(u)),(u[:,0],u[:,1])),shape=(len(V),)*2),directed=False);print('components',[(int(c),V[l==i].mean(0).round(4).tolist()) for i,c in enumerate(np.bincount(l)) if c>1][:12])
a=np.zeros(len(V))
for i in range(3):
    p,q,r=V[F[:,i]],V[F[:,(i+1)%3]],V[F[:,(i+2)%3]];x=q-p;y=r-p;c=(x*y).sum(1)/np.maximum(np.linalg.norm(x,axis=1)*np.linalg.norm(y,axis=1),1e-15);np.add.at(a,F[:,i],np.arccos(np.clip(c,-1,1)))
d=2*np.pi-a;k=cKDTree(V);s=np.arange(0,len(V),5);nb=k.query_ball_point(V[s],.0032);t=np.array([d[q].sum() for q in nb]);o=np.argsort(t);seen=[]
for i in o:
    if t[i]>-7: break
    if all(np.linalg.norm(V[s[i]]-w)>.008 for w in seen): seen.append(V[s[i]]);print('tunnel?',V[s[i]].round(4),round(t[i]/np.pi,2),'pi')
    if len(seen)>10: break
