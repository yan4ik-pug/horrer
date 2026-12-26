"""names of the models in the order of the finished file: kidn.names(3) -> list of keys"""
import pickle,importlib,os,json
TH={'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}
def names(i,pk=None):
    c=f'_kn{i}.json';p=pk or f'map{i}_2.pk'
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(p): return json.load(open(c))
    importlib.import_module(TH[f'map{i}']);M=pickle.load(open(p,'rb'))[0];keys=[];kid={}
    for q in M.inst:
        if q['k'] not in kid: kid[q['k']]=len(keys);keys.append(q['k'])
    dr=getattr(M,'dor',None)
    for q in (dr['L'] if dr else []):
        for k in q['key']:
            if k not in kid: kid[k]=len(keys);keys.append(k)
    r=[str(k) for k in keys];n=[len(M.lib[k].F) for k in keys];json.dump([r,n],open(c,'w'));return [r,n]
