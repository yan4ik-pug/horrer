"""pictures of models out of a finished map: python3 libv.py map5 "stallK@30,10;wagonc@30,10;'roof', 9@20,-20" cols size [zoom]  (text of the key @ yaw,pitch[,zoom])"""
import sys,pickle,json,numpy as np
import geo,importlib
name=sys.argv[1];h=json.load(open(f'/home/user/horrer/m/{name[3:]}.json'))['h']
TH={'map0':None,'map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[name]
if TH: importlib.import_module(TH).use()
import pre as pre_
M=pickle.load(open(f'{name}_2.pk','rb'))[0];I=[]
for q in sys.argv[2].split(';'):
    k,_,v=q.partition('@');v=[float(x) for x in v.split(',')] if v else [30,12];K=[x for x in M.lib if k in str(x)]
    if not K: print('no',k);continue
    I.append((M.lib[K[0]],{'yaw':v[0],'pitch':v[1],'zoom':v[2] if len(v)>2 else 1.}));print(str(K[0])[:60],len(M.lib[K[0]].F))
pre_.sheet(I,f'../qk/_lib{name[3:]}.jpg',wall=False,cols=int(sys.argv[3]),size=int(sys.argv[4]),ao=4)
