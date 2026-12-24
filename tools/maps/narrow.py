"""doors that open into corridors: python3 narrow.py map2 [write]  (changes the baked file name_2.pk)"""
import sys,pickle,importlib,numpy as np,dor,os
n=sys.argv[1];w=len(sys.argv)>2;importlib.import_module(n);f=n+('_2.pk' if w else '_1.pk');P=pickle.load(open(f,'rb'));M=P[0]
for i,q in enumerate(M.dor['L']):
    if q['cl'] is not None or q.get('up'): continue
    a=(q['ai'],q['ao']);v=dor.narrow(M,q);print(i,np.round(q['O'],1).tolist(),'N',np.round(q['N']).tolist(),'W',round(q['W'],2),'was',a,'->',v)
if w: pickle.dump(P,open(f+'.t','wb'),protocol=4);os.replace(f+'.t',f)
