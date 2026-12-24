"""ways once more for a baked map: python3 renav.py map1"""
import sys,pickle,importlib,nav,os
n=sys.argv[1];m=importlib.import_module(n);M,N,D=pickle.load(open(f'{n}_2.pk','rb'));N2=nav.nav(M,m.START);print('cells',N['ok'].sum(),'->',N2['ok'].sum(),'points',len(N['W']),len(N2['W']));pickle.dump((M,N2,D),open(f'{n}_2.tmp','wb'),protocol=4);os.replace(f'{n}_2.tmp',f'{n}_2.pk')
