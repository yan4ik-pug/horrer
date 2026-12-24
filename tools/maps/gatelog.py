"""what became of the gates and shutters: python3 gatelog.py map1"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M=pickle.load(open(n+'_1.pk','rb'))[0]
for l in M.dor['log']: print(*l)
for i,q in enumerate(M.dor['L']):
    if q.get('up'): print(i,np.round(q['O'],1).tolist(),'N',np.round(q['N']).tolist(),'W',round(q['W'],2),'h',q['h'],'up',q['up'],'closet' if q['cl'] is not None else 'through')
