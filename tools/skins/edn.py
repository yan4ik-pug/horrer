# exact replacements in a painter file: python3 edn.py file < list of old\n=>\nnew blocks separated by \n----\n
import sys
f=sys.argv[1];s=open(f).read();B=sys.stdin.read().strip('\n').split('\n----\n')
for b in B:
    a,c=b.split('\n=>\n');n=s.count(a)
    if n!=1: print('NOT ONE',n,a[:90]);sys.exit(1)
    s=s.replace(a,c)
open(f,'w').write(s);print('ok',len(B))
