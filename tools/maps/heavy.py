"""which models cost most triangles in the picture, mean over all places: python3 heavy.py map5 ../qk/hv5.json file.json [n]"""
import sys,json,pickle,importlib,collections,zlib,base64,numpy as np
from lod import dec
n=sys.argv[1];importlib.import_module(n);M,N,D=pickle.load(open(n+'_2.pk','rb'))[:3];J=json.load(open(sys.argv[2]));o=json.load(open(sys.argv[3]));h=o['h'];B=zlib.decompress(base64.b64decode(o['d']),-15);lib=dec(h,B,'lib');iB=dec(h,B,'iB').astype(int);C=np.array(J['C']).reshape(-1,5)/J['n'];O=np.array(J['O']).reshape(-1,10)
from mk2 import *
seen=[];K={}
for q in M.inst:
    if q['k'] not in K: K[q['k']]=len(seen);seen.append(q['k'])
T=collections.Counter();U=collections.Counter();E={};cnt=collections.Counter();sh=lambda k:(k[0] if isinstance(k,tuple) and not(k[0]=='big' and len(k)>1) else k[:2] if isinstance(k,tuple) else k)
tot=0;wal=np.zeros(len(O))
for i in range(len(iB)):
    m,c=iB[i,0],iB[i,1];l=lib[m];t=l[1]*C[c,0]+l[4]*C[c,1]+l[5]*C[c,2]+l[2]*C[c,3]+l[6]*C[c,4];k=sh(seen[m]) if m<len(seen) else ('?',m);T[str(k)]+=t;cnt[str(k)]+=1;U[str(k)]+=l[2]*(C[c,3]+C[c,4]);e=E.setdefault(str(k),np.zeros(8));e+=np.array([l[1],l[4],l[5],1,l[1]*C[c,0],l[4]*C[c,1],l[5]*C[c,2],0]);wal[c]+=t
full=(O[:,1]*C[:,0]+O[:,5]*C[:,1]+O[:,7]*C[:,2]+O[:,3]*C[:,3]+O[:,9]*C[:,4]).sum()/3
print('drawn near/mid/far',sum(E.values())[4:7].round());print('mean triangles',round(full),'models',round(sum(T.values())),'walls',round(full-sum(T.values())));s=0
for k,v in T.most_common(int(sys.argv[4]) if len(sys.argv)>4 else 45): s+=v;e=E[k];print('%-22s %6d %4d copies lv %5d %3.0f%% | near %5d mid %5d far %5d | drawn %5d %5d %5d'%(k[:22],v,cnt[k],U[k],100*s/full,e[0]/e[3],e[1]/e[3],e[2]/e[3],e[4],e[5],e[6]))
