# bots: after the enemy is lost one follows, one goes round, one keeps the angle; steps are heard only roughly; nobody shoots through a friend
sub("b.lastSeen={x,y:BM.m?y:0,z,tm:0,snd:1};b.alert=Math.max(b.alert||0,r>20?1.4:.8)}}","const d_=Math.hypot(b.g.position.x-x,b.g.position.z-z),q_=d_*(r>20?.13:.09),a_=Math.random()*6.283;b.lastSeen={x:x+Math.cos(a_)*q_,y:BM.m?y:0,z:z+Math.sin(a_)*q_,tm:0,snd:1};b.alert=Math.max(b.alert||0,r>20?1.4:.8)}}")
sub("function botAI(b,dt){","""// what to do about an enemy who went out of sight: 0 follow, 1 go round, 2 keep the angle
function huntPick(b,p,L){const h=b.hunt={x:L.x,z:L.z,k:0,g:null},n=[0,0,0];for(const o of bots)if(o!==b&&o.on&&o.alive&&o.team==b.team&&!o.target&&o.hunt&&o.lastSeen&&o.lastSeen.tm<6&&Math.hypot(o.hunt.x-L.x,o.hunt.z-L.z)<9)n[o.hunt.k]++;
 const d=dst(p,L),far=W[bW(b)].t=='sniper';if(d>9&&d<48&&(far||n[0]&&!n[2]&&Math.random()<.7)&&los(V1.set(p.x,p.y+1.5,p.z),V2.set(L.x,(L.y||0)+1.5,L.z))){h.k=2;return}
 if(L.snd&&d>30||n[1]||!n[0]&&Math.random()<.6||d<7)return;const ux=(p.x-L.x)/d,uz=(p.z-L.z)/d;let best=null,bs=.35,c=0;const s0=Math.random()*spots.length|0;for(let i=0;i<spots.length&&c<10;i++){const q=spots[(i+s0)%spots.length],e=Math.hypot(q.x-L.x,q.z-L.z);if(e<5||e>17||Math.abs((q.y||0)-(L.y||0))>2.5||dst(q,p)>d+14)continue;const a=1-((q.x-L.x)*ux+(q.z-L.z)*uz)/e;if(a<=bs||a>1.75)continue;c++;if(!los(V1.set(q.x,1.5+(q.y||0),q.z),V2.set(L.x,1.5+(L.y||0),L.z)))continue;bs=a;best=q}
 if(best){h.k=1;h.g={x:best.x,y:best.y,z:best.z,lx:L.x,lz:L.z}}}
// a friend stands in the way of the shot
function mateIn(b,p,q){const dx=q.x-p.x,dz=q.z-p.z,l=Math.hypot(dx,dz)||1;const f=e=>{const c=ep(e),x=c.x-p.x,z=c.z-p.z,u=(x*dx+z*dz)/l;return u>.5&&u<l-.6&&Math.abs(x*dz-z*dx)/l<.42&&Math.abs(c.y-p.y-(q.y-p.y)*u/l)<1.2};for(const o of bots)if(o!==b&&o.on&&o.alive&&o.team==b.team&&f(o))return 1;return b.team==0&&P.alive&&f(P)?1:0}
function botAI(b,dt){""")
sub("b.lastSeen.tm<(pl&&pl.go?3:7)&&","b.lastSeen.tm<(pl&&pl.go?3:b.hunt&&b.hunt.k==1?10:7)&&")
sub("if(b.cover){goal=b.cover;hold=true}}","if(b.cover){goal=b.cover;hold=true}else if(b.lastSeen.tm>.25&&!(pl&&pl.go)){const L=b.lastSeen;let h=b.hunt;if(!h||Math.hypot(h.x-L.x,h.z-L.z)>8||h.s!=ROUNDN)huntPick(b,p,L),h=b.hunt,h.s=ROUNDN;if(h.k==2){if(L.tm<4.5){goal={x:p.x,y:p.y,z:p.z,lx:L.x,lz:L.z};hold=true}else h.k=0}else if(h.k==1){if(dst(p,h.g)<1.8||L.tm>9.5)h.k=0;else{goal=h.g;spd=2.9}}}}")
s=s.replace("h.s!=ROUNDN","h.s!==score[0]*99+score[1]").replace("h.s=ROUNDN","h.s=score[0]*99+score[1]")
sub("if(t)b.lastSeen={x:ep(t).x","if(t)b.hunt=null,b.lastSeen={x:ep(t).x")
sub("else if(b.seeT>((ally?ALSK:d).react","else if(b.seeT>.2&&(b.mtT=(b.mtT||0)-dt)<0&&(b.mtT=.12,b.mt=mateIn(b,p,q)),b.mt){b.mvP=1;b.stT=Math.max(b.stT||0,.2);if(!sp){b.strafe=b.strafe||1;mx=Math.cos(a)*b.strafe;mz=-Math.sin(a)*b.strafe;sp=2.4;b.crT=0}}else if(b.seeT>((ally?ALSK:d).react")
