
import sys,numpy as np,backfix as b
i=int(sys.argv[1]);M,T,got,px,cl,own,gi=b.run(i,test=1);cnt=np.bincount(M.kid,minlength=len(M.lib))[own[T]];b.log('test')
g=np.bincount(gi,px);n=np.bincount(gi);gp=px;tot=(px*cnt).sum();ct=cl[T].sum()
print('all looks on models',cl.sum(),'of faces tried',ct,'px sum',round(tot))
for th in (.02,.05,.1,.2,.4,.8,1.6,3.2):
    k=(px>=th)&(got>=2);print('px >=',th,'lib faces',int(k.sum()),'world',int(cnt[k].sum()),'share of px %.3f'%((px*cnt)[k].sum()/tot),'share of looks %.3f'%(cl[T][k].sum()/ct))
import kidn
nm=kidn.names(i)[0];k=(px>=.4)&(got>=2);w=np.bincount(own[T][k],cnt[k],minlength=len(M.lib));q=np.bincount(own[T],px*cnt,minlength=len(M.lib));o=np.argsort(-w)[:30];print('most triangles at .4:',', '.join('%s %d (px %d)'%(nm[j][:22],w[j],q[j]) for j in o))
o=np.argsort(-q)[:30];print('most px:',', '.join('%s %d (tri %d)'%(nm[j][:22],q[j],w[j]) for j in o))
