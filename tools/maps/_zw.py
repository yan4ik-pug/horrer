import sys,importlib,numpy as np
for name,b in (('map1',(-5.6,-12.2,-2.2,-8.6)),('map0',(-33.,-8.,-31.2,3.)),('map0',(-34,-42,-14,-34)),('map0',(12,-43,26,-34)),('map0',(22,-22,44,1)),('map3',(-18,-20,18,-16))):
    m=importlib.import_module(name);M=m.layout()
    for k,q in enumerate(M.ops):
        c=q['b'];w=min(c[2],b[2])-max(c[0],b[0]);d=min(c[3],b[3])-max(c[1],b[1])
        if w>.3 and d>.3 and q['a']: print(name,b,'air',k,[round(float(x),1) for x in c],q['y0'],q['y1'],q.get('tag'))
