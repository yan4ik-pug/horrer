import numpy as np,json,base64,sys
def enc(k,out):
    z=np.load(f'geo_{k}.npz');P=z['P'];N=z['N'];U=z['uv'];F=z['F'].astype(np.int64)
    mn=P.min(0);sc=float((P.max(0)-mn).max());p=np.round((P-mn)/sc*65535).astype(np.uint16);n=np.round(np.clip(N,-1,1)*127).astype(np.int8);u=np.round(np.clip(U,0,1)*65535).astype(np.uint16)
    b=lambda a:base64.b64encode(a.tobytes()).decode()
    d=dict(mn=mn.tolist(),sc=sc,p=b(p),n=b(n),u=b(u),i=b(F.astype(np.uint16)),vc=len(P),tc=len(F));json.dump(d,open(out,'w'));return d
if __name__=='__main__':
    for k in sys.argv[1:]: enc(k,f'g_{k}.json')
