#!/bin/bash
# bursts at things: bash bt/mkv.sh map tag
cd /tmp/claude-0/s/820588600785/scratchpad
python3 - $1 $2 <<'P'
import json,sys
m,tag=sys.argv[1:3];L=json.load(open('qk/_marks.json'))[m]
SH='const S=(yaw,pit,n,sp)=>{let w=0;for(let i=0;i<n;i++){const a=(yaw+(Math.random()-.5)*sp)*Math.PI/180,b=(pit+(Math.random()-.5)*sp)*Math.PI/180,q=T.cam.position.clone(),V=q.clone().set(-Math.sin(a)*Math.cos(b),Math.sin(b),-Math.cos(a)*Math.cos(b)),h=T.seeRay(q,V,120);if(h){T.impact(h,1,0);if(h.distance<6)w++}}return w};'
js=[SH+f'cam([{x},{y},{z},{a},{p}]);return S({a},{p},26,24)' for x,y,z,a,p in L]
import subprocess;print(subprocess.run(['timeout','100','node','qdoor.js',tag,m,'760','460',json.dumps([L[0][0],L[0][1],L[0][2],L[0][3],L[0][4]]),*js],capture_output=True,text=True).stdout[-300:])
P
