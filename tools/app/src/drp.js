// ===== weapons and grenades lie where they fell; anybody can take them =====
const DRL=[],DRX={n:0,h:null,t:0,ix:0,o:null,wm:new Set()},DRF=new Set(),DNM=[2,1,2,1],DNN=['Граната','Димова','Сліпуча','Запальна'],drOn=()=>gm!==4&&mode>0;
const DRE=new THREE.Euler(0,0,0,'YXZ'),DRQ=new THREE.Quaternion(),DRV=new THREE.Vector3();
function drAdd(i,w,n,am,rs,p,v,q){const G=new THREE.Group();let k='';if(n>=0){const g=NGL[n];if(!GLM[g[0]])return null;G.add(glFit(g[0],g[1]))}else{k=MKEY[W[w].m||W[w].t];const H=new THREE.Group();botGun(H,0,[0,0,0],k);if(!H.children.length)return null;G.add(H.children[0])}
 G.position.set(p[0],p[1],p[2]);if(q)G.quaternion.copy(q);else G.quaternion.setFromEuler(DRE.set((Math.random()-.5)*.8,Math.random()*6.28,(Math.random()-.5)*.8));scene.add(G);
 const d={i,w,n,am,rs,g:G,p:G.position,v:[...v],a:0,z:0,sn:0,wx:(Math.random()-.5)*7,wz:(Math.random()-.5)*5,no:0,s:Math.random()<.5?1:-1};DRL.push(d);while(DRL.length>20)drDel(DRL[0]);return d}
function drDel(d){const j=DRL.indexOf(d);if(j<0)return;DRL.splice(j,1);scene.remove(d.g);if(DRX.h===d)DRX.h=null}
function drClear(){while(DRL.length)drDel(DRL[0]);drHint(null)}
const drMsg=(d,v)=>({k:'g',a:'d',r:ON.rn,i:d.i,w:d.w,n:d.n,m:d.am,s:d.rs,p:[onR2(d.p.x),onR2(d.p.y),onR2(d.p.z)],v:v?v.map(onR2):[0,0,0]}),drSend=o=>{if(!(ON.on>2))return;if(ON.M)onAll(o);else if(ON.pr)lkRel(ON.pr,o)};
function drNew(w,n,am,rs,p,v,q){const d=drAdd((ON.me|0)*10000+(DRX.n=(DRX.n+1)%10000),w,n,am,rs,p,v,q);if(d)drSend(drMsg(d,v));return d}
function drNet(o){if(o.a=='t'){const d=DRL.find(d=>d.i===o.i);if(d)drDel(d);return}const p=onP3(o.p),v=onP3(o.v,60),n=onI(o.n,-1,3,-1);if(o.r!==ON.rn||!p||!v||n<0&&(!W[o.w]||o.w==5)||DRL.some(d=>d.i===o.i))return;const w=n<0?o.w:-1;drAdd(o.i,w,n,n<0?onI(o.m,0,W[w].mag):0,n<0?onI(o.s,0,W[w].res):0,p,v)}
// what a killed fighter had in the hands, and one of the grenades
function drDeath(v){if(!drOn()||v.remote)return;const R=Math.random,hx=v.hdx||0,hz=v.hdz||0;if(v.isP){const y=P.y+1.1,a=P.yaw,p=[P.x-Math.sin(a)*.3,y,P.z-Math.cos(a)*.3];drMine(prim,p,[R()-.5,1.4,R()-.5]);const t=nCount(ntype)>0?ntype:[0,1,2,3].find(t=>nCount(t)>0);if(t!=null)drNew(-1,t,0,0,p,[(R()-.5)*2.4,1.8,(R()-.5)*2.4]);if(mode!=2)nades=smk=fls=mol=0;return}
 const w=bW(v),G=v.arms&&v.arms.children.find(c=>c.isGroup&&c.userData.bg),q=v.g.position;let p=[q.x,q.y+1.1,q.z],Q=null;if(G){G.updateWorldMatrix(true,false);G.matrixWorld.decompose(DRV,DRQ,G0S);p=[DRV.x,DRV.y,DRV.z];Q=DRQ.clone();if(inBox(p[0],p[2],p[1])){p[0]=q.x;p[2]=q.z}}
 if(W[w]&&w!=5)drNew(w,-1,Math.ceil(W[w].mag*(.3+R()*.7)),Math.round(W[w].res*(.4+R()*.6)),p,[hx*1.1+(R()-.5)*1.4,1.2+R(),hz*1.1+(R()-.5)*1.4],Q);
 const t=v.ut&&v.ut.length?v.ut[v.ut.length-1]:-1;if(t>=0&&t<4)drNew(-1,t,0,0,[q.x,q.y+.95,q.z],[(R()-.5)*2.6,1.4,(R()-.5)*2.6])}
const G0S=new THREE.Vector3();
function drMine(w,p,v){if(!W[w]||w==5)return null;const d=drNew(w,-1,Math.min(ammo[w],W[w].mag),reserve[w],p,v);if(d)d.no=.9;return d}
const drFwd=()=>{const s=Math.sin(P.yaw),c=Math.cos(P.yaw);let k=.45;if(inBox(P.x-s*k,P.z-c*k,P.y+1.2))k=0;return[[P.x-s*k,P.y+1.25,P.z-c*k],[-s*3.1+(P.vx||0)*.5,1.5,-c*3.1+(P.vz||0)*.5]]};
// throw what is in the hands
function drThrow(){if(!P.alive||state!=='play'||!drOn()||planting||defusing||slotC()==2)return;const f=drFwd();if(slot==0&&prim!==sec){drMine(prim,...f);prim=sec;slot=1}else return say('Пістолет лишається при тобі',900);setW();upd();sbPlay('swing',null,.25,1)}
function drTake(d){if(!d||!P.alive||state!=='play'||planting||defusing||DRL.indexOf(d)<0)return 0;
 if(d.n>=0){if(nCount(d.n)>=DNM[d.n])return 0;if(d.n==0)nades++;else if(d.n==1)smk++;else if(d.n==2)fls++;else mol++;if(nCount(ntype)==1&&d.n!=ntype||nCount(ntype)<=0)ntype=d.n;sbPlay('draw',null,.22,1.25)}
 else{const w=d.w,f=drFwd(),none=prim===sec;if(isPs(w)){if(sec===w&&d.am+d.rs<=ammo[w]+reserve[w])return 0;drMine(sec,...f);sec=w;if(none)prim=w;if(!none&&slot!=1)slot=1}else{if(!none)drMine(prim,...f);prim=w;slot=0}DRF.add(w);ammo[w]=d.am;reserve[w]=d.rs;setW()}
 drSend({k:'g',a:'t',i:d.i});drDel(d);drHint(null);upd();return 1}
function drHint(d){if(DRX.h===d&&(d||DRX.o===0))return;DRX.h=d;const e=$('drh');DRX.o=d?1:0;if(d){e.innerHTML=(touch?hIc('sw'):'<b>E</b>')+'<span>'+W[d.w].n+'</span>'}e.classList.toggle('on',!!d)}
// a finger on a weapon that lies there
function drTap(x,y){if(!P.alive||state!=='play'||!DRL.length)return 0;const r=R.domElement.getBoundingClientRect(),v=DRV.set((x-r.left)/r.width*2-1,1-(y-r.top)/r.height*2,.5).unproject(cam).sub(cam.position).normalize(),o=cam.position;let b=null,bs=.42;for(const d of DRL){if(d.n>=0||d.no>0)continue;const X=d.p.x-o.x,Y=d.p.y-o.y,Z=d.p.z-o.z,t=X*v.x+Y*v.y+Z*v.z;if(t<.2||t>3.4||Math.hypot(X,Z)>2.6)continue;const e=Math.hypot(X-v.x*t,Y-v.y*t,Z-v.z*t);if(e<bs){bs=e;b=d}}return b?drTake(b):0}
function drKey(){if(DRX.h&&(!V2DS.b||P.pitch<-.35))return drTake(DRX.h);return 0}
function drTick(dt){if(!DRL.length){if(DRX.h)drHint(null);return}const cx=cam.position.x,cz=cam.position.z;
 for(let j=DRL.length-1;j>=0;j--){const d=DRL[j],p=d.p;d.a+=dt;if(d.no>0)d.no-=dt;if(mode==2&&d.a>25||p.y<-25||BM.m&&BM.m.sea!=null&&p.y<BM.m.sea-.3){drDel(d);continue}d.g.visible=(p.x-cx)**2+(p.z-cz)**2<(d.n>=0?400:1600);if(d.z)continue;
  d.v[1]-=11*dt;let nx=p.x+d.v[0]*dt,nz=p.z+d.v[2]*dt;if(inBox(nx,p.z,p.y)){d.v[0]*=-.3;nx=p.x}if(inBox(nx,nz,p.y)){d.v[2]*=-.3;nz=p.z}p.x=nx;p.z=nz;const y0=p.y;p.y+=d.v[1]*dt;const h=d.n>=0?.05:.035,fl=(BM.m?v2gnd(p.x,p.z,.02,y0+.04,.1):0)+h;
  if(p.y<=fl){p.y=fl;if(d.v[1]<-1.4&&d.sn<2){d.sn++;sbPlay('clank',p,d.n>=0?.22:.4/d.sn,d.n>=0?1.5:.75,0,5,26)}d.v[1]=d.v[1]<-1?d.v[1]*-.27:0;const f=Math.exp(-7*dt-.12);d.v[0]*=f;d.v[2]*=f;d.g1=1;if(!d.v[1]&&Math.hypot(d.v[0],d.v[2])<.06)d.r=(d.r||0)+dt}
  if(d.g1){DRE.setFromQuaternion(d.g.quaternion);if(d.yw==null)d.yw=DRE.y;d.yw+=d.v[0]*dt*.8;d.g.quaternion.slerp(DRQ.setFromEuler(DRE.set(0,d.yw,d.s*Math.PI/2)),1-Math.exp(-16*dt));if(d.r>.35)d.z=1}else{d.g.rotateX(d.wx*dt);d.g.rotateZ(d.wz*dt)}}
 DRX.t-=dt;if(DRX.t>0)return;DRX.t=.12;
 // fighters with only a pistol take a better one
 if(!ON.G)for(const b of bots){if(!b.on||!b.alive||b.remote||!(b.w==null||isPs(b.w)))continue;const q=b.g.position,d=DRL.find(d=>d.n<0&&!isPs(d.w)&&d.a>.6&&d.am+d.rs>5&&(d.p.x-q.x)**2+(d.p.z-q.z)**2<1.2&&Math.abs(d.p.y-q.y)<1);if(d){b.w=d.w;drSend({k:'g',a:'t',i:d.i});drDel(d);try{setBotGun(b)}catch(e){}}}
 let best=null,bs=9;if(P.alive&&state==='play'){const s=-Math.sin(P.yaw),c=-Math.cos(P.yaw);for(const d of [...DRL]){const X=d.p.x-P.x,Z=d.p.z-P.z,l=Math.hypot(X,Z);if(l>6||Math.abs(d.p.y-P.y)>1.5)continue;if(d.n<0&&!DRX.wm.has(d.w)&&d.g1){DRX.wm.add(d.w);const k=MKEY[W[d.w].m||W[d.w].t],i=d.w;setTimeout(()=>{try{if(GLM[k])glSkinMat(k,skinFor(i));if(HM)hMake(i)}catch(e){}},30)}if(d.no>0)continue;
   if(l<.95&&(d.n>=0||!isPs(d.w)&&prim===sec)&&drTake(d))continue;if(d.n>=0||l>2||l>.5&&(X*s+Z*c)/l<.2)continue;const e=l-(l>.5?(X*s+Z*c)/l*.8:.8);if(e<bs&&los(new THREE.Vector3(P.x,P.y+1.5,P.z),new THREE.Vector3(d.p.x,d.p.y+.15,d.p.z))){bs=e;best=d}}}
 drHint(best)}
function drBoom(q){for(const d of DRL){const X=d.p.x-q.x,Y=d.p.y-q.y+.4,Z=d.p.z-q.z,l=Math.hypot(X,Y,Z)||1;if(l>6)continue;const f=6/(1+l*.5);d.v=[X/l*f,Math.abs(Y/l)*f+1.5,Z/l*f];d.z=0;d.g1=0;d.r=0;d.yw=null}}
