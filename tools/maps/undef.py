"""names a module uses but nobody defines: python3 undef.py map5q [theme]"""
import sys,types,builtins,importlib
if len(sys.argv)>2: importlib.import_module(sys.argv[2]).use()
m=importlib.import_module(sys.argv[1]);G=vars(m);out={}
import dis
def walk(c,p):
    for i in dis.get_instructions(c):
        if i.opname in('LOAD_GLOBAL','LOAD_NAME') and i.argval not in G and not hasattr(builtins,i.argval): out.setdefault(i.argval,set()).add(p)
    for k in c.co_consts:
        if isinstance(k,types.CodeType): walk(k,p+'.'+k.co_name)
for n,f in list(G.items()):
    if isinstance(f,types.FunctionType) and f.__module__==m.__name__: walk(f.__code__,n)
import inspect
walk(compile(open(m.__file__).read(),m.__file__,'exec'),'<module>')
for k,v in out.items(): print(k,sorted(v)[:4])
