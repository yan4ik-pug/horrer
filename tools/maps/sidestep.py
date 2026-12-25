"""places where one can step from the side of a stair onto a floor only in a part of a cell (bots catch there): python3 sidestep.py map5"""
import sys,pickle,importlib,numpy as np
n=sys.argv[1];importlib.import_module(n);M,N,*_=pickle.load(open(n+'_1.pk','rb'));H,ok,st,x0,z0=N['H'],N['ok'],float(N['st']),N['x0'],N['z0']
cell=lambda x,z:(int((x-x0)/st),int((z-z0)/st))
for q in M.ramps:
    b=q['b'];ax=q['ax'];y0,y1=q['y0'],q['y1'];a0,a1=(b[1],b[3]) if ax=='z' else (b[0],b[2]);h=lambda t:y0+(y1-y0)*np.clip((t-a0)/(a1-a0),0,1)
    for side,e,o in ((0,b[0] if ax=='z' else b[1],-1),(1,b[2] if ax=='z' else b[3],1)):
        bad=[]
        for c in np.arange(a0+st/2,a1,st):
            pt=lambda d:(e+o*d,c) if ax=='z' else (c,e+o*d)
            i,j=cell(*pt(.25));k,m=cell(*pt(-.25));t=(z0+(m+.5)*st) if ax=='z' else (x0+(k+.5)*st)
            for l in range(H.shape[2]):
                for l2 in range(H.shape[2]):
                    if ok[i,j,l] and ok[k,m,l2] and H[k,m,l2]>-90 and abs(H[k,m,l2]-h(t))<.06 and abs(H[i,j,l]-H[k,m,l2])<=.45:
                        w=max(abs(H[i,j,l]-h(t-st/2)),abs(H[i,j,l]-h(t+st/2)))
                        if w>.46: bad.append((round(float(t),2),round(float(H[i,j,l]),2),round(float(w),2)))
        if bad: print(ax,b,y0,'->',y1,'side',side,bad)
