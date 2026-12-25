"""places of models: python3 plk.py map3 "'bedO'" [n]"""
import sys,pickle
M=pickle.load(open(f'{sys.argv[1]}_2.pk','rb'))[0];n=int(sys.argv[3]) if len(sys.argv)>3 else 12
import math
for t in sys.argv[2].split(';'):
    L=[(str(q['k'])[:40],[round(float(v),1) for v in q['M'][:,3]],round(math.degrees(math.atan2(q['M'][0,2],q['M'][0,0])))) for q in M.inst if t in str(q['k'])];print(t,len(L),L[:n])
