"""plants that stick into rooms on platforms: poke.py map4"""
import sys,pickle,importlib,numpy as np
import arch
n=sys.argv[1];M,N,D,vo,v,nb=pickle.load(open(f'{n}_1.pk','rb'));m=importlib.import_module(n)
P=('hamm','fern','fernS','heli','bushj','bushJ','gras','bamb','bambS','jtree','jtreeS','kapok','reed','lily','banan','monst','strang','lian','hmos','ivyw','root')
R=[(q,m.HU) for q in m.HUTS]+[((22.6,47.2,28.2,51.8),0.)]
for i,q in enumerate(M.inst):
    k=q['k'];s=str(k)
    A=q['M'];g=M.lib[k];lay=g.K==2
    if not lay.any(): continue
    V=g.V[lay]@A[:,:3].T+A[:,3]
    for b,y in R:
        c=(V[:,0]>b[0]+.12)&(V[:,0]<b[2]-.12)&(V[:,2]>b[1]+.12)&(V[:,2]<b[3]-.12)&(V[:,1]>y+.05)&(V[:,1]<y+2.6)
        if c.sum()>2: print(b,s[:60],'at',A[:,3].round(1).tolist(),int(c.sum()),'of',len(V))
