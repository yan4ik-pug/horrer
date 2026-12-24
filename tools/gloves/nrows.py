"""rows of HGP for the ten new weapons: python3 nrows.py -> hgpn.js"""
import json,os,numpy as np
from scipy.spatial.transform import Rotation as Ro
KEY=['plz','gdk','srn','obr','jlo','sps','srj','trn','isk','rys']
def f(x,n):
    s=repr(round(float(x),n)) if round(float(x),n) else '0'
    if s.endswith('.0'): s=s[:-2]
    if s=='-0': s='0'
    return s.replace('-0.','-.') if s.startswith('-0.') else s[1:] if s.startswith('0.') else s
def one(d):
    R=np.array(d['R']).reshape(3,3);v=Ro.from_matrix(R).as_rotvec()
    return '['+','.join([f(x,4) for x in v]+[f(x,4) for x in d['t']]+[f(d['sc'],2)]+[str(int(round(x))) for q in d['pose'] for x in q])+']'
L=[]
for i,k in enumerate(KEY):
    g=json.load(open(f'n/{k}.json'));E=[one(g['r']),one(g['l'])];p=lambda s:one(json.load(open(f'n/{k}{s}.json'))) if os.path.exists(f'n/{k}{s}.json') else '0'
    E.append(p('b'))
    if k=='rys': E+=['0',p('c')]
    else: E.append(p('c'))
    while E[-1]=='0': E.pop()
    for e in E: assert e=='0' or len(e.split(','))==32,(k,len(e.split(',')))
    L.append(f"{14+i}:[{','.join(E)}]")
s=',\n'.join(L);open('hgpn.js','w').write(s);print(len(s));print(s[:900])
