#!/bin/bash
# bursts from close by: bash bt/mke.sh map tag "[[x,y,z,yaw,pitch,spread,shots,'js'],…]"
cd /tmp/claude-0/s/820588600785/scratchpad
python3 - "$@" <<'P'
import json,sys,subprocess
m,tag,V=sys.argv[1:4];L=json.loads(V)
SH='const S=(yaw,pit,n,sp)=>{let w=0;for(let i=0;i<n;i++){const a=(yaw+(Math.random()-.5)*sp)*Math.PI/180,b=(pit+(Math.random()-.5)*sp)*Math.PI/180,q=T.cam.position.clone(),V=q.clone().set(-Math.sin(a)*Math.cos(b),Math.sin(b),-Math.cos(a)*Math.cos(b)),h=T.seeRay(q,V,120);if(h){T.impact(h,1,0);if(h.distance<6)w++}}return w};'
js=[SH+f'cam([{q[0]},{q[1]},{q[2]},{q[3]},{q[4]}]);'+(q[7] if len(q)>7 else '')+f';return S({q[3]},{q[4]},{q[6]},{q[5]})' for q in L]
r=subprocess.run(['timeout','100','node','qdoor.js',tag,m,'760','460',json.dumps(L[0][:5]),*js],capture_output=True,text=True);print(r.stdout[-400:],r.stderr[-300:] if 'agent-proxy' not in r.stderr else '')
P
