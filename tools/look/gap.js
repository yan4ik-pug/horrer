const M=T.BM.m,s=M.sun,c=T.cam;c.aspect=860/484;c.fov=75;c.updateProjectionMatrix();c.rotation.order='YXZ';c.position.set(9.75,5.0,26.25);c.rotation.set(12*Math.PI/180,60*Math.PI/180,0);c.updateMatrixWorld(true);const o=[];const d=c.position.clone(),q=d.clone();
for(const [px,py] of [[600,100],[600,150],[440,95],[500,190],[560,60],[620,146]]){d.set(px/860*2-1,1-py/484*2,.5).unproject(c).sub(c.position).normalize();const h=T.seeRay(c.position,d,30);const p=h.point.clone(),n={x:h.n.x,y:h.n.y,z:h.n.z};const r={px,py,p:[p.x,p.y,p.z].map(v=>+v.toFixed(3)),n:[n.x,n.y,n.z].map(v=>+v.toFixed(2)),hits:[]};
 let t0=.03;q.set(...s);const p2=p.clone();p2.x+=n.x*.05;p2.y+=n.y*.05;p2.z+=n.z*.05;for(let k=0;k<8;k++){const t=T.v2tri(p2.x,p2.y,p2.z,s[0],s[1],s[2],t0,60);if(t<0)break;r.hits.push([+t.toFixed(3),+(p2.y+s[1]*t).toFixed(2)]);t0=t+.004}
 // the light looked at from outside: what does the map of the sun see
 o.push(r)}
return o
