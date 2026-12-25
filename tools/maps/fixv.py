"""gives a finished layout the pieces back that were thrown away as invisible though they are seen: python3 fixv.py mapN   (changes mapN_1.pk; the old marks are kept in mapN_v.npy)"""
import sys,pickle,importlib,numpy as np,time,os
name=sys.argv[1];importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name])
import vis
t=time.time();M,N,D,vo,v,nb=pickle.load(open(f'{name}_1.pk','rb'))
if not os.path.exists(f'{name}_v.npy'): np.save(f'{name}_v.npy',v)
E=vis.eyes(N,None);ob=vo[D['F'][:,0]];w=vis.seen(D['V'],D['F'],D['K'],ob,E,only=np.where(~v)[0]);l=vis.look(D['V'],D['F'],D['K'],ob,E,18000000)[0]>0
u=v.copy();u[:len(w)]|=w;u[:len(l)]|=l;print(name,'objects',len(v),'seen before',int(v.sum()),'now',int(u.sum()),'triangles',int(v[ob].sum()),'->',int(u[ob].sum()),'time',round(time.time()-t,1));pickle.dump((M,N,D,vo,u,nb),open(f'{name}_1.pk','wb'),protocol=4)
