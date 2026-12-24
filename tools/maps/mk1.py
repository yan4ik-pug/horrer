"""first half of the work: model -> ways -> what is seen; result in a file for the second half"""
import sys,importlib,time,pickle,numpy as np
import arch,nav,vis,bake,dor
from geo import *
t0=time.time();log=lambda *a:print(*a,'|',round(time.time()-t0,1))
def model(name):
    m=importlib.import_module(name);M=m.layout();M.build();m.pre(M);dor.begin(M,name,getattr(m,'DOORS',None));M.clo=getattr(m,'CLO','old');M.dress(3);dor.carve(M);m.props(M);dor.finish(M,getattr(m,'DOORS',None));return m,M
def run(name):
    for i in range(4):
        m,M=model(name);log('model');N=nav.nav(M,m.START,log=lambda *a:None)
        if not dor.check(M,N): break
        log('doors: ways have changed, once more')
    c={}
    for q in M.dor['log']: c[q[:2]]=c.get(q[:2],0)+1
    log('doors',len(M.dor['L']),c,[q for q in M.dor['log'] if q[0]=='NO ROOM']);log('ways',len(N['W']),int(N['ok'].sum()));nav.picture(M,N,'../qk/_n.png');D=bake.gather(M);log('corners',len(D['V']),'triangles',len(D['F']));E=vis.eyes(N,None)
    # objects: blocks of the walls, then copies of models
    na=len(M.g.V);vo=np.zeros(len(D['V']),int);b=M.g.blk;vo[:na]=np.searchsorted(b,np.arange(na),side='right')-1;nb=len(b)-1
    for i,q in enumerate(M.inst): vo[q['v0']:q['v0']+q['nv']]=nb+i
    ob=vo[D['F'][:,0]];v=vis.seen(D['V'],D['F'],D['K'],ob,E);log('seen',int(v.sum()),'of',len(v),'triangles',int(v[ob].sum()));M.fx=[];[M.__dict__.pop(k) for k,x in list(M.__dict__.items()) if callable(x)];pickle.dump((M,N,D,vo,v,nb),open(f'{name}_1.pk','wb'),protocol=4);log('saved')
if __name__=='__main__': run(sys.argv[1])
