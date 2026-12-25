#!/bin/bash
# pictures of map 6 for the menu: bash bt/art6.sh w|t
cd /tmp/claude-0/s/820588600785/scratchpad; J="T.scene.traverse(q=>{if(q.isSprite)q.visible=false})"
if [ "$1" = w ]; then timeout 118 node bt/art.js a6w 6 1120 522 "[{lay:1,c:[-31.5,1.75,-6.5,52,3,66],js:'$J',b:[{k:0,x:-36.2,z:-11.6,r:60,a:7,w:0},{k:1,x:-33.6,z:-12.8,r:20,a:3,w:14}]},{lay:1,c:[5.5,1.8,-8.2,83,6,66],js:'$J',b:[{k:0,x:0.6,z:-9.2,r:95,a:4,w:6},{k:1,x:-1.2,z:-5.9,r:70,a:11,w:9}]},{lay:1,c:[-4,1.8,57.5,72,7,66],js:'$J',b:[{k:0,x:-9.6,z:55.2,r:60,a:7,w:0},{k:1,x:-12.4,z:57.6,r:80,a:3,w:15}]}]" 2>&1 | grep -v "agent-proxy\|If a host\|Use the Read" | tail -2
else timeout 118 node bt/art.js a6t 6 480 640 "[{lay:1,c:[-31.5,1.75,-6.5,44,4,72],js:'$J',b:[{k:0,x:-34.6,z:-10.8,r:40,a:7,w:0}]},{lay:1,c:[5.5,1.8,-8.2,83,8,72],js:'$J',b:[{k:0,x:1.8,z:-8.6,r:100,a:4,w:6}]},{lay:1,c:[-6,1.8,57.5,68,10,72],js:'$J',b:[{k:0,x:-10.4,z:55.4,r:60,a:7,w:0}]}]" 2>&1 | grep -v "agent-proxy\|If a host\|Use the Read" | tail -2; fi
