"""build a map with everything and list ALL models that fail: python3 try_.py map5"""
import sys,importlib,traceback,time
t=time.time();m=importlib.import_module(sys.argv[1]);import arch;from geo import G,hx
B={};o=arch.lib_
def w(k,fn):
    try: return o(k,fn)
    except Exception as e:
        T=traceback.extract_tb(e.__traceback__);B[str(k)]=(type(e).__name__+': '+str(e)[:110],' < '.join(f'{q.filename.split("/")[-1]}:{q.lineno}' for q in T[::-1][:5]));g=G();g.box(-.2,.2,0,.4,-.2,.2,'plain',hx('ff00ff'));return arch.prune(arch.fin_(g))
arch.lib_=w;arch.put.__globals__['lib_']=w
try:
    M=m.layout();M.build();m.pre(M);M.dress(3);print('dress',round(time.time()-t,1));m.props(M);M.g.fin();print('inst',len(M.inst),'col',len(M.col),'lamps',len(M.lamps))
    k={}
    for q in M.inst: n=q['k'][:2] if q['k'][0] in('big','uniq') else q['k'][0];k[n]=k.get(n,0)+len(M.lib[q['k']].F)
    print('arch',len(M.g.F),'props',sum(k.values()),sorted(k.items(),key=lambda x:-x[1])[:46])
except Exception: traceback.print_exc()
arch.libsave();print('time',round(time.time()-t,1),'failed',len(B));[print(k,v) for k,v in B.items()]
