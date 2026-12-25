"""python3 runder.py map4 : places where one can walk under a ramp although the ramp is solid there for the game"""
import sys,pickle,numpy as np
import importlib;importlib.import_module({'map0':'kit1','map1':'themep','map2':'themeb','map3':'themeo','map4':'themej','map5':'themec','map6':'themef'}[sys.argv[1]])
M,N,*_=pickle.load(open(sys.argv[1]+('_2.pk' if len(sys.argv)>2 else '_1.pk'),'rb'));H,ok,st=N['H'],N['ok'],N['st']
for i,q in enumerate(M.ramps):
    x0,z0,x1,z1=q['b'];b=max(q['k'].get('bot',-9),min(q['y0'],q['y1'])-6);n=0;L=[]
    for a in range(int((x0-N['x0'])/st)-1,int((x1-N['x0'])/st)+2):
        for c in range(int((z0-N['z0'])/st)-1,int((z1-N['z0'])/st)+2):
            if not(0<=a<H.shape[0] and 0<=c<H.shape[1]): continue
            x,z=N['x0']+(a+.5)*st,N['z0']+(c+.5)*st
            if not(x0+.1<x<x1-.1 and z0+.1<z<z1-.1): continue
            t=np.clip((z-z0)/(z1-z0) if q['ax']=='z' else (x-x0)/(x1-x0),0,1);p=q['y0']+(q['y1']-q['y0'])*t
            for l in range(H.shape[2]):
                if ok[a,c,l] and H[a,c,l]<p-.35 and H[a,c,l]+1.7>b: n+=1;L.append((round(x,1),round(float(H[a,c,l]),2),round(z,1)))
    if n: print(i,[round(v,2) for v in q['b']],q['y0'],q['y1'],'bot',q['k'].get('bot'),n,'cells',L[:3])
