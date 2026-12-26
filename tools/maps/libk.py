"""names of the models of a map with the number of copies: python3 libk.py mapN [module]"""
import sys,pickle,collections,importlib
n=sys.argv[1];importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[n]);M=pickle.load(open(n+'_1.pk','rb'))[0]
c=collections.Counter(str(q['k'][0]) if isinstance(q['k'],tuple) else str(q['k']) for q in M.inst);v=collections.Counter(str(k[0]) if isinstance(k,tuple) else str(k) for k in M.lib)
print(n,'kinds',len(c),'models',len(M.lib));print(', '.join(f'{k} {v[k]}x{m}' for k,m in sorted(c.items())))
