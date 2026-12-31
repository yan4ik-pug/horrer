// Машини, катери й люди
const VK={sedan:{n:'Ламантин',acc:9,max:36,turn:1.9,m:1.3,l:4.5,w:1.85,r:.33,hp:100},sport:{n:'Барракуда',acc:16,max:54,turn:2.2,m:1.2,l:4.4,w:1.9,r:.34,hp:90},van:{n:'Пелікан',acc:7,max:30,turn:1.6,m:2.2,l:5.2,w:2.05,r:.37,hp:150},pickup:{n:'Тарпон',acc:9,max:35,turn:1.75,m:1.9,l:5.3,w:2,r:.4,hp:140},taxi:{n:'Таксі «Лайм»',acc:10,max:38,turn:2,m:1.3,l:4.6,w:1.85,r:.33,hp:110},police:{n:'Патруль',acc:13,max:46,turn:2.1,m:1.5,l:4.7,w:1.9,r:.34,hp:130},scooter:{n:'Колібрі',acc:9,max:25,turn:2.7,m:.35,l:1.8,w:.7,r:.24,hp:60},boat:{n:'Летюча риба',acc:10,max:30,turn:1.35,m:1.6,l:6,w:2.2,r:0,hp:160,boat:1}};
const PAINT=[0xe6e6e2,0xe6e6e2,0x9ea3a6,0x5d6266,0x17191c,0x17191c,0x23344f,0x6e1a1e,0x2f4d70,0xb9b2a2,0x37463b,0xa8abad];
const CARG={},CLR=[1,.95,.86];let carDet,carLit;
const WHL={sedan:[.8,1.395],taxi:[.8,1.395],police:[.8,1.395],sport:[.82,1.364],van:[.88,1.61],pickup:[.86,1.643]};
function mkCars(){carDet=new T3.MeshStandardMaterial({vertexColors:true,side:T3.DoubleSide,roughness:.34,metalness:.25,envMap:ENV,envMapIntensity:.8});carLit=new T3.MeshBasicMaterial({vertexColors:true});
  // фарбовані трикутники окремо: колір машини змінюється матеріалом
  const cut=(L)=>{const P=[],N=[],C=[],I=[];for(const[m,f,c]of L){if(!m)continue;const mp=new Map;for(let t=0;t<m.i.length;t+=3){if(!f(m.c[m.i[t]*4+3]))continue;for(let k=0;k<3;k++){const v=m.i[t+k];let j=mp.get(v);if(j===undefined){mp.set(v,j=P.length/3);const g=m.c[v*4+3];for(let q=0;q<3;q++){P.push(m.p[v*3+q]);N.push(m.q[v*3+q]);C.push(c?c[q]:m.c[v*4+q]/255*(g===2?CLR[q]:1))}}I.push(j)}}}const g=new T3.BufferGeometry;g.setAttribute('position',new T3.Float32BufferAttribute(P,3));g.setAttribute('normal',new T3.Float32BufferAttribute(N,3));g.setAttribute('color',new T3.Float32BufferAttribute(C,3));g.setIndex(I);g.computeBoundingSphere();return g},all=()=>true;
  for(const k in VK){const m=decodeModel(CARM[k]),w=WHL[k];CARG[k]={p:cut([[m.m,g=>g===1]]),d:cut([[m.m,g=>g!==1],[m.g,all,[.1,.16,.19]]]),l:cut([[m.l,all]]),wh:k==='boat'?[]:k==='scooter'?[[0,.72],[0,-.62]]:[[w[0],w[1]],[-w[0],w[1]],[w[0],-w[1]],[-w[0],-w[1]]]};if(k!=='boat'&&k!=='scooter')VK[k].r=k==='sport'?.34:k==='van'?.37:k==='pickup'?.41:.33;delete CARM[k]}
  const w=decodeModel(CARM.wheel);WH=['m','lo'].map((k,i)=>{const m=new T3.InstancedMesh(cut([[w[k],all]]),carDet,160);m.frustumCulled=false;m.castShadow=!i;scene.add(m);return m});
  HL=new T3.InstancedMesh(new T3.PlaneGeometry(1,1).rotateX(-PI/2),new T3.MeshBasicMaterial({map:M.rad,transparent:true,blending:T3.AdditiveBlending,depthWrite:false,color:0xffe9bd,polygonOffset:true,polygonOffsetFactor:-7,polygonOffsetUnits:-14}),40);HL.frustumCulled=false;HL.renderOrder=4;scene.add(HL)}
let WH,HL;const CARS=[],pm={};
const paint=c=>pm[c]||(pm[c]=new T3.MeshStandardMaterial({color:c,vertexColors:true,side:T3.DoubleSide,roughness:.20,metalness:.30,envMap:ENV,envMapIntensity:.95}));
function addCar(k,x,z,a,o={}){const v=VK[k],g=CARG[k],col=o.col??(k==='taxi'?0xa9d62f:k==='police'?0xf3f4f2:pick(PAINT)),m=new T3.Group,p=new T3.Mesh(g.p,paint(col));p.castShadow=true;m.add(p,new T3.Mesh(g.d,carDet),new T3.Mesh(g.l,carLit));m.rotation.order='YXZ';scene.add(m);const c={k,v,m,p,x,z,y:0,a,vx:0,vz:0,sp:0,st:0,hp:v.hp,roll:0,pitch:0,spin:0,ai:null,drv:null,col,...o};CARS.push(c);place(c);return c}
function place(c){c.m.position.set(c.x,c.y,c.z);c.m.rotation.set(c.pitch,c.a,c.roll)}
function delCar(c){scene.remove(c.m);const i=CARS.indexOf(c);if(i>=0)CARS.splice(i,1);c.gone=1}
// аркадна фізика: газ -1..1, кермо -1..1, ручне гальмо
function drive(c,thr,st,hb,dt){const v=c.v,fx=Math.sin(c.a),fz=Math.cos(c.a);let f=c.vx*fx+c.vz*fz,l=-c.vx*fz+c.vz*fx;const wreck=c.hp<=0;if(wreck)thr=0;
  if(thr>0)f+=(f<0?v.acc*2:v.acc*Math.max(0,1-f/v.max)*1.25)*thr*dt;else if(thr<0)f+=(f>0?-24:f>-11?-7:0)*-thr*dt;f-=f*(v.boat?.25:.06)*dt;if(!thr)f-=Math.sign(f)*Math.min(Math.abs(f),(wreck?9:2.2)*dt);if(hb)f-=Math.sign(f)*Math.min(Math.abs(f),9*dt);
  c.st+=clamp(st-c.st,-5*dt,5*dt);const k=clamp(f/7,-1,1)/(1+Math.abs(f)/(v.boat?60:34));c.a-=c.st*v.turn*k*(hb?1.45:1)*dt;const grip=v.boat?1.8:hb?1.5:c.k==='sport'?9:7.5;const l0=l;l*=Math.exp(-grip*dt);c.slip=Math.abs(l0);
  const nx=Math.sin(c.a),nz=Math.cos(c.a);c.vx=nx*f-fz*0-nz*l;c.vz=nz*f+nx*l;c.sp=f;c.x+=c.vx*dt;c.z+=c.vz*dt;
  if(c.k==='scooter')c.roll=lerp(c.roll,c.st*clamp(f/16,0,1)*.5,dt*8);else{c.roll=lerp(c.roll,(v.boat?1:-1)*c.st*clamp(f/30,-1,1)*(v.boat?.22:.06),dt*6);c.pitch=lerp(c.pitch,-thr*(v.boat?.09*clamp(f/12,0,1):.016),dt*5)}}
function carWorld(c,dt){const v=c.v;let hit=0;
  if(v.boat){const s=sdf(c.x,c.z);if(s>-2.2){const e=1,gx=sdf(c.x+e,c.z)-sdf(c.x-e,c.z),gz=sdf(c.x,c.z+e)-sdf(c.x,c.z-e),l=hyp(gx,gz)||1,nx=-gx/l,nz=-gz/l,d=c.vx*nx+c.vz*nz;c.x+=nx*(s+2.2)*.5;c.z+=nz*(s+2.2)*.5;if(d<0){c.vx-=nx*d*1.3;c.vz-=nz*d*1.3;hit=-d}}c.y=WATER+.28+Math.sin(TIME.value*1.7+c.x)*.06+clamp(c.sp/v.max,0,1)*.15}
  else{const g=ground(c.x,c.z);if(g<-1.35){c.sunk=(c.sunk||0)+dt;c.vx*=1-2*dt;c.vz*=1-2*dt;c.y=Math.max(g,c.y-dt*1.1)}else{c.y=lerp(c.y,g,Math.min(1,dt*12))}
    const n=c.k==='scooter'?[0]:[-.32,.32],r=v.w*.52;for(const o of n){const fx=Math.sin(c.a)*v.l*o,fz=Math.cos(c.a)*v.l*o,h=pushOut(c.x+fx,c.z+fz,r);if(h){const dx=h.x-c.x-fx,dz=h.z-c.z-fz,m=hyp(dx,dz);if(m>4)continue;c.x+=dx;c.z+=dz;const d=c.vx*h.nx+c.vz*h.nz;if(d<0){c.vx-=h.nx*d*1.25;c.vz-=h.nz*d*1.25;hit=Math.max(hit,-d);c.a+=(h.nx*fz-h.nz*fx)*.012*Math.min(-d,8)}}}}
  c.x=clamp(c.x,LIM.x0,LIM.x1);c.z=clamp(c.z,LIM.z0,LIM.z1);return hit}

// ---- люди: спільний скелет, частини намальовані екземплярами
const PG={},AN=.62;let GUN,PMAT;
const TOR=[['r',null,0,0,0],['hips','r',0,.96,0],['torso','hips',0,.06,0],['head','torso',0,.56,0],['ua0','torso',.185,.435,0,AN],['fa0','ua0',0,-.27,0],['ua1','torso',-.185,.435,0,-AN],['fa1','ua1',0,-.27,0],['th0','hips',.09,-.06,0],['sh0','th0',0,-.43,0],['th1','hips',-.09,-.06,0],['sh1','th1',0,-.43,0]];
function mkRig(){const R={};for(const[k,p,x,y,z,a]of TOR){const b=R[k]=new T3.Bone;b.position.set(x,y,z);if(a)b.rotation.z=a;if(p)R[p].add(b)}R.r.rotation.order='YXZ';return R}
let INV;const HUM={},CIV=['m1','m2','m3','f1','f2','f3','f4'],HNAME=['mara','leo','cop','cop2','thug',...CIV];
async function loadPeople(){await Promise.all(HNAME.map(async k=>{const[b,t]=await Promise.all([bin('hu/'+k+'.bin'),tex('hu/'+k+'.webp')]);HUM[k]={g:[b.g.m,b.g.lo],t,f:b.h.f}}))}
function mkPeople(){const R=mkRig();R.r.updateMatrixWorld(true);INV=TOR.slice(1).map(t=>R[t[0]].matrixWorld.clone().invert());const b=new GB,c=[.10,.105,.11];b.box(0,-.33,.12,.03,.035,.21,c);b.box(0,-.30,.12,.026,.03,.20,[.2,.2,.21]);b.box(0,-.40,.04,.028,.12,.05,c);GUN=b.geo()}
// у кожного свій колір сорочки й штанів: у текстурі вони займають нижні чверті
function humMat(k,top,bot){const m=new T3.MeshStandardMaterial({map:HUM[k].t,vertexColors:true,skinning:true,side:T3.DoubleSide,alphaTest:.42,roughness:.78,metalness:0}),U={tc:{value:new T3.Color(top)},bc:{value:new T3.Color(bot)}};m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.fragmentShader='uniform vec3 tc,bc;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\nif(vUv.y>.5)diffuseColor.rgb*=pow(vUv.x<.5?tc:bc,vec3(2.2));').replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);if(vUv.y>.5&&!gl_FrontFacing)normal=-normal;vec3 geometryNormal=normal;')
   // шкіра: світло трохи проходить углиб, тіні м'які й теплі
   .replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
   #if NUM_DIR_LIGHTS>0
   if(vUv.y<.5){float nl=dot(normal,directionalLights[0].direction),wr=max(0.,(nl+.45)/1.45)-max(0.,nl);bool hr=vUv.x>.5&&vUv.x<.75&&vUv.y<.25;reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*wr*(hr?vec3(.35):vec3(.62,.34,.25));reflectedLight.indirectDiffuse*=hr?1.2:1.3;}
   #endif`)};m.customProgramCacheKey=()=>'hum';return m}
function dress(p){const L=p.look,R=p.R=mkRig(),fem=HUM[L.model].f;for(const i of[0,1])R['ua'+i].position.x*=fem?.90:.96;const B=TOR.slice(1).map(t=>R[t[0]]),sk=new T3.Skeleton(B,INV),h=HUM[L.model],mat=p.mat=humMat(L.model,L.top,L.bot);
  p.mm=h.g.map((g,l)=>{const m=new T3.SkinnedMesh(g,mat);m.bind(sk,new T3.Matrix4);m.frustumCulled=false;m.castShadow=true;m.receiveShadow=!l;m.matrixAutoUpdate=false;m.visible=false;scene.add(m);return m});
  p.gm=new T3.Mesh(GUN,carDet);p.gm.matrixAutoUpdate=false;p.gm.visible=false;scene.add(p.gm)}
function undress(p){if(!p.mm)return;for(const m of p.mm)scene.remove(m);p.mat.dispose();p.mm[0].skeleton.dispose();scene.remove(p.gm);p.mm=null}
const TOPC=[0xffffff,0xf2ede0,0x9fb4c4,0x54687e,0x7f3f3c,0x4c5a48,0xc9b27e,0x34383e,0xb8c4b4,0xd98f7a],BOTC=[0xffffff,0xd8d2c4,0x9a9486,0x6c7078,0xb6b0a0],PLAIN={mara:1,leo:1,cop:1,cop2:1,thug:1};
const look=(o={})=>{let k=o.model||pick(CIV);if(k==='cop'&&Math.random()<.35)k='cop2';if(!HNAME.includes(k))k=pick(CIV);return{top:PLAIN[k]?0xffffff:pick(TOPC),bot:PLAIN[k]?0xffffff:pick(BOTC),...(PLAIN[k]?{}:o.top===undefined?{}:{top:o.top}),model:k}};
const PEOPLE=[];function addPerson(x,z,o={}){const p={x,z,y:0,a:rnd(6.3),sp:0,ph:rnd(6),hp:40,st:'walk',look:look(o.look),t:0,...o};if(o.look)p.look=look(o.look);PEOPLE.push(p);return p}
const delPerson=p=>{const i=PEOPLE.indexOf(p);if(i>=0)PEOPLE.splice(i,1);p.gone=1;undress(p)};
const _col=new T3.Color;
function drawPeople(dt,cx,cz){const C=cam.position,fw=cam.getWorldDirection(new V3);
  for(const p of PEOPLE){const dx=p.x-C.x,dz=p.z-C.z,dc=hyp(dx,dz),see=!p.hide&&dc<150&&!(dc>9&&dx*fw.x+dz*fw.z<0);if(!see){if(p.mm)p.mm[0].visible=p.mm[1].visible=p.gm.visible=false;if(dc>190&&p.mm)undress(p);continue}if(!p.mm)dress(p);const R=p.R,w=clamp(p.sp/1.6,0,1),run=clamp((p.sp-2.4)/3,0,1);p.ph+=dt*(p.sp*1.9+(p.swim?3:0));const s=Math.sin(p.ph),c=Math.cos(p.ph),br=Math.sin(TIME.value*2+p.a)*.02;
    R.r.position.set(p.x,p.y+(p.sit?p.sitY||0:0),p.z);R.r.rotation.set(0,p.a,p.lean||0);R.hips.rotation.set(0,0,0);R.hips.position.y=.96+Math.abs(c)*.035*w;R.r.scale.setScalar(p.big||1);R.torso.rotation.set(run*.18+br,-s*.12*w,0);R.head.rotation.set(-run*.1,s*.08*w,0);
    const A=.55*w+.35*run;for(let i=0;i<2;i++){const q=i?-1:1,z=s*q;R['th'+i].rotation.set(-z*A,0,0);R['sh'+i].rotation.set(Math.max(0,(i?-c:c))*(.5*w+.8*run)+.03,0,0);R['ua'+i].rotation.set(z*A*.9+br,0,q*(.1+run*.08));R["fa"+i].rotation.set(-.2*w-1.3*run-.17,0,0)}
    if(p.sit){for(let i=0;i<2;i++){R['th'+i].rotation.set(-1.35,0,(i?-1:1)*.12);R['sh'+i].rotation.set(1.3,0,0);R['ua'+i].rotation.set(-1.05,0,(i?-1:1)*.1);R['fa'+i].rotation.set(-.35,0,0)}R.torso.rotation.set(.12,0,0)}
    if(p.stand){R.ua0.rotation.set(-1.1,0,0);R.ua1.rotation.set(-1.1,0,0);R.fa0.rotation.x=R.fa1.rotation.x=-.4}
    if(p.punch>0){p.punch-=dt;const k=Math.sin(clamp(p.punch/.32,0,1)*PI),i=p.arm?1:0;R['ua'+i].rotation.set(-1.5*k-.3,0,0);R['fa'+i].rotation.x=-1.4+1.35*k;R.torso.rotation.y=(i?1:-1)*.5*k}
    if(p.aim>0){p.aim-=dt;R.ua1.rotation.set(-1.52-(p.kick||0),0,.12);R.fa1.rotation.set(0,0,0);R.ua0.rotation.set(-1.35,0,-.5);R.fa0.rotation.set(-.35,0,0);p.kick=Math.max(0,(p.kick||0)-dt*3)}
    if(p.scared){R.ua0.rotation.set(-2.7,0,.2);R.ua1.rotation.set(-2.7,0,-.2);R.fa0.rotation.x=R.fa1.rotation.x=-.5}
    if(p.air){R.th0.rotation.x=-.9;R.sh0.rotation.x=1.1;R.th1.rotation.x=.3;R.sh1.rotation.x=.6}
    if(p.swim){R.r.rotation.x=1.25;R.r.position.y=WATER-.12;for(let i=0;i<2;i++){R['ua'+i].rotation.set(-2.2+(i?-1:1)*s*1.1,0,0);R['th'+i].rotation.x=(i?-1:1)*c*.3}}
    if(p.st==='dead'){const k=clamp(p.t*3,0,1);R.r.rotation.x=-PI/2*k;R.r.position.y=p.y+.14*k-Math.max(0,p.t-9)*.1;R.ua0.rotation.z=.9*k;R.ua1.rotation.z=-.9*k}
    const lo=dc>10;R.r.updateMatrixWorld(true);p.mm[0].visible=!lo;p.mm[1].visible=lo;if(p.gm.visible=!!(p.gun&&(p.aim>0||p.gunOut)))p.gm.matrixWorld.copy(p.gm.matrix.copy(R.fa1.matrixWorld))}}
// ---- частинки
const PT=[],PN=160;let PMh;function mkFx(){PMh=new T3.InstancedMesh(new T3.IcosahedronGeometry(1,0),new T3.MeshBasicMaterial({transparent:true,opacity:.8}),PN);PMh.setColorAt(0,_col);PMh.frustumCulled=false;PMh.count=0;scene.add(PMh)}
function fx(x,y,z,o){if(PT.length<PN)PT.push({x,y,z,vx:0,vy:0,vz:0,r:.3,g:0,t:0,l:1,grow:1,c:0xffffff,...o})}
function boom(x,y,z){for(let i=0;i<34;i++){const a=rnd(6.3),s=rnd(2,9);fx(x,y+.6,z,{vx:Math.sin(a)*s,vz:Math.cos(a)*s,vy:rnd(2,9),r:rnd(.4,1.1),l:rnd(.5,1.4),c:pick([0xffc23d,0xff7a2b,0xfff0b0,0x3a3533,0x55504c]),g:3,grow:1.4})}}
const _m=new T3.Matrix4;function drawFx(dt){let n=0;for(let i=PT.length-1;i>=0;i--){const p=PT[i];p.t+=dt;if(p.t>p.l){PT.splice(i,1);continue}p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.vy-=p.g*dt;const k=p.t/p.l,s=p.r*(1+p.grow*k)*(1-k*k);_m.makeScale(s,s,s).setPosition(p.x,p.y,p.z);PMh.setMatrixAt(n,_m);PMh.setColorAt(n,_col.setHex(p.c));n++}PMh.count=n;PMh.instanceMatrix.needsUpdate=true;PMh.instanceColor.needsUpdate=true}
const _q=new T3.Quaternion,_e=new T3.Euler(0,0,0,'YXZ'),_p=new V3,_s=new V3;
function drawWheels(){const nn=[0,0];let h=0;for(const c of CARS){if(!c.m.visible)continue;const r=c.v.r,s=Math.sin(c.a),k=Math.cos(c.a),q=hyp(c.x-cam.position.x,c.z-cam.position.z)>32?1:0;CARG[c.k].wh.forEach((w,i)=>{if(nn[q]>=160)return;_e.set(c.spin,c.a-(i<(c.k==='scooter'?1:2)?c.st*.45:0),0);_q.setFromEuler(_e);_p.set(c.x+w[0]*k+w[1]*s,c.y+r,c.z-w[0]*s+w[1]*k);_s.set(c.k==='scooter'?.18:.34,r,r);WH[q].setMatrixAt(nn[q]++,_m.compose(_p,_q,_s))});
    if(nightK.value>.1&&c.on&&h<40&&!c.v.boat&&c.hp>0){_e.set(0,c.a,0);_q.setFromEuler(_e);_p.set(c.x+s*8.5,.07,c.z+k*8.5);_s.set(7,1,14);HL.setMatrixAt(h++,_m.compose(_p,_q,_s))}}WH.forEach((m,i)=>{m.count=nn[i];m.instanceMatrix.needsUpdate=true});HL.count=h;HL.instanceMatrix.needsUpdate=true;HL.material.opacity=nightK.value*.6}
