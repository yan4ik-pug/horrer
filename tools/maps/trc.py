import sys,json,numpy as np,fitbox as f
for i in map(int,sys.argv[1:]):
    Q=np.array(json.load(open(f'../qk/trc{i}.json')));W=f.World(f'/home/user/horrer/m/{i}.json');M=W.D('aM').astype(int);v,w=W.front(Q[:,:3],Q[:,3:6]/np.linalg.norm(Q[:,3:6],axis=1)[:,None],60.);t=np.where(Q[:,6]<0,1e9,Q[:,6]);d=np.abs(np.minimum(t,60)-np.minimum(v,60));bad=d>.02;print('map',i,'rays',len(Q),'differ >2 cm',int(bad.sum()),'page nearer',int((bad&(t<v)).sum()),'normal towards the ray',int(((Q[:,7:]*Q[:,3:6]).sum(1)[Q[:,6]>=0]>0).sum()))
    for k in np.where(bad)[0][:3]: print('  ',np.round(Q[k,:6],2).tolist(),'page',round(t[k],3),'file',round(v[k],3),'copy',w[k])
