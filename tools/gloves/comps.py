import numpy as np,sys,json
from gunsdf import tris
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
BX={'0':[-.1,.1,-.24,.08,-.3,-.07],'9':[-.1,.1,-.16,.12,.1,.25],'10':[-.1,.1,-.025,.04,-.2,.22],'4':[-.1,.1,-.13,0,-.03,.08],'2':[-.1,.1,-.37,-.01,-.095,-.005],'6':[-.1,.1,-.17,-.03,-.15,-.02],'7':[-.1,.1,-.15,.01,-.02,.07]}
for k in sys.argv[1:]:
    T=np.concatenate(tris(k)).reshape(-1,3,3)/.72;V=np.round(T.reshape(-1,3)*1000).astype(int);u,j=np.unique(V,axis=0,return_inverse=True);j=j.ravel().reshape(-1,3);n=len(u)
    e=np.concatenate([j[:,[0,1]],j[:,[1,2]]]);_,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)),directed=False);L=l[j[:,0]];print('==',k,len(T))
    R=[]
    for c in np.unique(L): m=L==c;b=T[m].reshape(-1,3);R.append((m.sum(),b.min(0).round(3).tolist(),b.max(0).round(3).tolist()))
    bx=BX.get(k)
    if bx: R=[r for r in R if all(r[1][i]>=bx[2*i]-1e-3 and r[2][i]<=bx[2*i+1]+1e-3 for i in range(3))]
    for r in sorted(R,key=lambda r:-r[0])[:30]: print(r[0],' '.join(f'{a:.3f}..{b:.3f}' for a,b in zip(r[1],r[2])))
