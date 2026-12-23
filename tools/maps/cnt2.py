import sys,importlib,collections
m=importlib.import_module(sys.argv[1]);M=m.layout();M.build();m.pre(M);M.dress(3);m.props(M);M.g.fin()
k=collections.Counter();n=collections.Counter();L=set();lt=0
for q in M.inst:
    a=q['k'][0] if q['k'][0]!='uniq' else 'u_'+q['k'][1];t=len(M.lib[q['k']].F);k[a]+=t;n[a]+=1
for a,g in M.lib.items(): lt+=len(g.F)
print('arch',len(M.g.F),'inst',sum(k.values()),'lib',lt,'copies',len(M.inst),'charts',len(M.charts),'verts',len(M.g.V),sum(len(M.lib[q['k']].V) for q in M.inst))
print('  '.join(f'{a}:{v}/{n[a]}' for a,v in k.most_common(60)))
