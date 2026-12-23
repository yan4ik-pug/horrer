"""light glove -> json for the test page"""
import numpy as np,json,base64
z=np.load('lt.npz');P,N,F=z['P'],z['N'],z['F'];mn=P.min(0);sc=float((P.max(0)-mn).max());b=lambda a:base64.b64encode(a.tobytes()).decode()
json.dump(dict(mn=mn.tolist(),sc=sc,p=b(np.round((P-mn)/sc*65535).astype('<u2')),n=b(np.round(N*127).astype(np.int8)),u=b(np.round(z['UR']*65535).astype('<u2')),l=b(np.round(z['UL']*65535).astype('<u2')),i=b(F.astype('<u2')),j=b(z['I'].astype(np.uint8)),w=b(z['W'].astype(np.uint8)),vc=len(P),tc=len(F)),open('g_gl.json','w'));print(len(P),len(F))
