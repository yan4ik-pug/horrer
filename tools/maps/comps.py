"""is the graph of the ways in one piece: python3 comps.py map2"""
import sys,pickle,importlib,numpy as np
from collections import deque
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));W,E=N['W'],N['E'];print('points',len(W))
E=np.asarray(E);ad=[list(np.where((E[i]>0)&(E[i]<1e8))[0]) for i in range(len(W))]
seen=[-1]*len(W);k=0
for i in range(len(W)):
    if seen[i]>=0: continue
    q=deque([i]);seen[i]=k;c=[i]
    while q:
        a=q.popleft()
        for b in ad[a]:
            if seen[b]<0: seen[b]=k;q.append(b);c.append(b)
    print('piece',k,'of',len(c),[tuple(np.round(W[j],1)) for j in c[:6]]);k+=1
