// Гра-політ над картою. Зі справжніми тривогами не пов'язана: кольорів тривог тут немає навмисно.
window.Flight=(root,G)=>{
const T=THREE,D=Math.PI/180,W=G.w/10,H=G.h/10,KMU=1.366,XT=216; // 1 одиниця = 1,366 км; час у грі прискорено в XT разів
const TYPES={drone:{n:'Дрон',v:8,turn:1.15},rocket:{n:'Ракета',v:40,turn:.95}};
root.innerHTML='<canvas id="c3"></canvas><div class="game"><b>ГРА</b> <span id="fw"></span><div id="fd"></div></div><button id="fx" class="ib" aria-label="Закрити політ"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button><div id="hint"></div><canvas id="mini" aria-label="Карта польоту"></canvas><div id="joy"><i></i></div><div id="act"><button id="boost">Прискорення</button><button id="ty"></button></div>';
const $=i=>root.querySelector('#'+i),cv=$('c3'),mini=$('mini'),mx=mini.getContext('2d');
const R=new T.WebGLRenderer({canvas:cv,antialias:true});R.setPixelRatio(Math.min(devicePixelRatio,2));R.shadowMap.enabled=true;R.outputEncoding=T.sRGBEncoding;
const sc=new T.Scene(),sky=new T.Color('#9cc3e0');sc.background=sky;sc.fog=new T.Fog(sky,90,420);
const cam=new T.PerspectiveCamera(62,1,.1,900);sc.add(new T.HemisphereLight('#dcebff','#5f6b4c',.75));
const sun=new T.DirectionalLight('#fff1d6',1.05);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-25,right:25,top:25,bottom:-25,near:1,far:200});sc.add(sun,sun.target);
// земля: малюємо карту на текстурі
const units=G.units.map(u=>({name:u[1],ob:u[2],p:new Path2D(u[3])})),obl=G.obl.map(o=>({n:o[1],p:new Path2D(o[2]),x:o[3],y:o[4]})),on=new Map(G.obl.map(o=>[o[0],o[1]]));
const paint=(c,s,land,fs)=>{c.save();c.scale(s,s);units.forEach((u,i)=>{c.fillStyle=land(i);c.fill(u.p);c.lineWidth=2/s*.5;c.strokeStyle='#0003';c.stroke(u.p)});c.lineJoin='round';c.lineWidth=fs?8:14;c.strokeStyle=fs?'#fffb':'#11151a';obl.forEach(o=>c.stroke(o.p));
  if(fs){c.font=`600 ${fs}px system-ui,sans-serif`;c.textAlign='center';c.lineWidth=18;c.strokeStyle='#2b3a22';c.fillStyle='#fff';for(const o of obl){const t=o.n.replace(' область','').replace('Автономна Республіка ','');c.strokeText(t,o.x,o.y);c.fillText(t,o.x,o.y)}}c.restore()};
const tw=Math.min(4096,R.capabilities.maxTextureSize),tc=document.createElement('canvas');tc.width=tw;tc.height=Math.round(tw*H/W);
const GR=['#6f8f4e','#7b9a55','#87a35a','#66874a','#93a65f','#789252'];paint(tc.getContext('2d'),tw/G.w,i=>GR[i*7%6],95);
const tex=new T.CanvasTexture(tc);tex.encoding=T.sRGBEncoding;tex.anisotropy=R.capabilities.getMaxAnisotropy();
const flat=(m,y,w=W,h=H)=>{const p=new T.Mesh(new T.PlaneGeometry(w,h),m);p.rotation.x=-Math.PI/2;p.position.set(W/2,y,H/2);p.receiveShadow=true;sc.add(p);return p};
flat(new T.MeshLambertMaterial({map:tex,transparent:true,alphaTest:.4}),0);flat(new T.MeshLambertMaterial({color:'#4b87ab'}),-2.5,3000,3000);
{ // бічні стінки, щоб країна мала товщину
  const v=[];for(const o of G.obl)for(const s of o[2].split('z')){const m=/^M(-?\d+) (-?\d+)l(.*)$/.exec(s);if(!m)continue;const n=m[3].match(/-?\d+/g).map(Number);let x=+m[1]/10,y=+m[2]/10;const a=[[x,y]];for(let i=0;i<n.length;i+=2){x+=n[i]/10;y+=n[i+1]/10;a.push([x,y])}a.push(a[0]);
    for(let i=1;i<a.length;i++){const[p,q]=[a[i-1],a[i]];v.push(p[0],-.02,p[1],q[0],-.02,q[1],p[0],-2.5,p[1],q[0],-.02,q[1],q[0],-2.5,q[1],p[0],-2.5,p[1])}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();sc.add(new T.Mesh(g,new T.MeshLambertMaterial({color:'#6b5a43',side:T.DoubleSide})))}
{ // хмари
  const g=new T.IcosahedronGeometry(1,1),n=260,m=new T.InstancedMesh(g,new T.MeshLambertMaterial({color:'#fff',transparent:true,opacity:.88}),n*4),q=new T.Object3D();let k=0,s=7;const r=()=>(s=s*16807%2147483647)/2147483647;
  for(let i=0;i<n;i++){const x=r()*W,z=r()*H,y=24+r()*22;for(let j=0;j<4;j++){q.position.set(x+(j-1.5)*2.2,y+r()*.6,z+r()*2);q.scale.set(1.6+r()*2,.7+r()*.7,1.3+r()*1.4);q.updateMatrix();m.setMatrixAt(k++,q.matrix)}}sc.add(m)}
// апарати, ніс дивиться в -z
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.5,metalness:.25,...o}),add=(g,geo,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const e=new T.Mesh(geo,m);e.position.set(x,y,z);e.rotation.set(rx,ry,rz);e.castShadow=true;g.add(e);return e};
const wing=(p,h)=>{const s=new T.Shape();p.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));const g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:2});g.rotateX(-Math.PI/2);return g};
const drone=new T.Group(),rocket=new T.Group(),h2=Math.PI/2;let prop;
{const b=M('#e4e7ea'),d=M('#30363d'),y=M('#f7d047'),bl=M('#2f6fd0');
 const body=add(drone,new T.SphereGeometry(.32,24,16),b);body.scale.set(1,.85,3.6);
 add(drone,wing([[-2.500,-.15],[-2.500,.1],[-.3,.5],[.3,.5],[2.500,.1],[2.500,-.15],[.3,-.1],[-.3,-.1]],.06),b,0,.08,0);
 for(const s of[-1,1]){add(drone,new T.BoxGeometry(.55,.1,.36),s<0?bl:y,s*2.200,.13,.03);add(drone,new T.BoxGeometry(.07,.07,1.500),d,s*.55,.02,.9);add(drone,new T.BoxGeometry(.06,.6,.36),b,s*.55,.3,1.55)}
 add(drone,new T.BoxGeometry(1.150,.05,.34),b,0,.58,1.55);add(drone,new T.SphereGeometry(.17,16,12),d,0,-.24,-.7);
 prop=new T.Group();prop.position.set(0,0,1.200);add(prop,new T.BoxGeometry(.95,.09,.03),d);add(prop,new T.SphereGeometry(.09,10,8),d);drone.add(prop)}
let flame;
{const b=M('#eef0f2'),d=M('#3a4048'),y=M('#f7d047'),bl=M('#2f6fd0');
 add(rocket,new T.CylinderGeometry(.27,.27,3.400,28),b,0,0,0,h2);add(rocket,new T.ConeGeometry(.27,.9,28),bl,0,0,-2.150,-h2);
 add(rocket,new T.CylinderGeometry(.275,.275,.25,28),y,0,0,-1.100,h2);add(rocket,new T.CylinderGeometry(.19,.25,.25,24),d,0,0,1.800,h2);
 for(let i=0;i<4;i++){const g=new T.Group();g.rotation.z=i*h2+Math.PI/4;add(g,wing([[.2,-1.650],[.95,-1.700],[.95,-1.350],[.2,-.75]],.04),d);add(g,wing([[.2,.1],[.7,-.15],[.7,-.4],[.2,-.4]],.03),b);rocket.add(g)}
 flame=add(rocket,new T.ConeGeometry(.2,1.800,16,1,true),new T.MeshBasicMaterial({color:'#ffb340',transparent:true,opacity:.85,blending:T.AdditiveBlending,depthWrite:false}),0,0,2.750,h2);flame.castShadow=false}
const craft=new T.Group();craft.rotation.order='YXZ';craft.add(drone,rocket);sc.add(craft);
// слід
const N=900,tp=new Float32Array(N*3),tg=new T.BufferGeometry();tg.setAttribute('position',new T.BufferAttribute(tp,3));const line=new T.Line(tg,new T.LineBasicMaterial({color:'#fff',transparent:true,opacity:.75}));line.frustumCulled=false;sc.add(line);
const pin=new T.Mesh(new T.CylinderGeometry(.5,.5,60,12,1,true),new T.MeshBasicMaterial({color:'#f7d047',transparent:true,opacity:.45,side:T.DoubleSide}));pin.visible=false;sc.add(pin);
const ky=G.units.find(u=>u[1]==='Київ')||G.units[0];
const s={x:ky[4]/10,y:14,z:ky[5]/10+6,yaw:0,pitch:0,roll:0,v:8,type:'drone',goal:null,place:''};let trail=[],big=false,boost=false,key=new Set(),jx=0,jy=0,run=false,pt=0,hintT=0;
const say=(t,sec=4)=>{$('hint').textContent=t;hintT=sec};
const set=t=>{s.type=t;drone.visible=t==='drone';rocket.visible=t==='rocket';$('ty').textContent=t==='drone'?'На ракету':'На дрон';s.v=TYPES[t].v};
// мала карта
let mw,mh,ms,bg=document.createElement('canvas');
const layout=()=>{const w=root.clientWidth,h=root.clientHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h?72:58;cam.updateProjectionMatrix();
  mw=big?Math.min(w-24,(h-150)*W/H):Math.min(190,w*.4);mh=mw*H/W;const p=Math.min(devicePixelRatio,2);mini.style.width=mw+'px';mini.style.height=mh+'px';mini.width=bg.width=mw*p;mini.height=bg.height=mh*p;ms=mini.width/W;mini.classList.toggle('big',big);paint(bg.getContext('2d'),mini.width/G.w,()=>'#4a5260')};
const map=()=>{mx.clearRect(0,0,mini.width,mini.height);mx.drawImage(bg,0,0);const p=mini.width/mw;mx.lineWidth=2*p;mx.strokeStyle='#7fd0ff';mx.beginPath();trail.forEach((t,i)=>i?mx.lineTo(t[0]*ms,t[2]*ms):mx.moveTo(t[0]*ms,t[2]*ms));mx.lineTo(s.x*ms,s.z*ms);mx.stroke();
  if(s.goal){mx.setLineDash([5*p,4*p]);mx.strokeStyle='#f7d047';mx.beginPath();mx.moveTo(s.x*ms,s.z*ms);mx.lineTo(s.goal[0]*ms,s.goal[1]*ms);mx.stroke();mx.setLineDash([]);mx.fillStyle='#f7d047';mx.beginPath();mx.arc(s.goal[0]*ms,s.goal[1]*ms,4*p,0,7);mx.fill()}
  mx.save();mx.translate(s.x*ms,s.z*ms);mx.rotate(s.yaw);mx.fillStyle='#fff';mx.strokeStyle='#000';mx.lineWidth=p;mx.beginPath();const a=(big?10:7)*p;mx.moveTo(0,-a);mx.lineTo(a*.7,a*.8);mx.lineTo(0,a*.35);mx.lineTo(-a*.7,a*.8);mx.closePath();mx.fill();mx.stroke();mx.restore();
  mx.font=`700 ${11*p}px system-ui`;mx.fillStyle='#fffc';mx.fillText('ГРА',6*p,mini.height-6*p)};
mini.onclick=e=>{if(big){const r=mini.getBoundingClientRect();s.goal=[Math.min(W-4,Math.max(4,(e.clientX-r.left)/r.width*W)),Math.min(H-4,Math.max(4,(e.clientY-r.top)/r.height*H))];say('Лечу до точки. Джойстик поверне керування тобі.')}else say('Торкнися карти, щоб вибрати, куди летіти',6);big=!big;layout()};
// керування
const joy=$('joy'),kn=joy.firstChild;let jid=null;const jm=e=>{const r=joy.getBoundingClientRect();let x=(e.clientX-r.left)/r.width*2-1,y=(e.clientY-r.top)/r.height*2-1;const l=Math.max(1,Math.hypot(x,y));jx=x/l;jy=y/l;kn.style.transform=`translate(${jx*40}px,${jy*40}px)`};
joy.onpointerdown=e=>{jid=e.pointerId;joy.setPointerCapture(jid);jm(e)};joy.onpointermove=e=>{if(e.pointerId===jid)jm(e)};joy.onpointerup=joy.onpointercancel=()=>{jid=null;jx=jy=0;kn.style.transform=''};
const B=$('boost');B.onpointerdown=e=>{B.setPointerCapture(e.pointerId);boost=true;B.classList.add('on')};B.onpointerup=B.onpointercancel=()=>{boost=false;B.classList.remove('on')};B.oncontextmenu=root.oncontextmenu=e=>e.preventDefault();
$('ty').onclick=()=>{set(s.type==='drone'?'rocket':'drone');say(TYPES[s.type].n)};$('fx').onclick=()=>api.stop();
addEventListener('keydown',e=>{if(!run)return;if(e.code==='Escape')return api.stop();if(/^Arrow|^Key[WASD]$|^Shift/.test(e.code)){key.add(e.code);e.preventDefault()}});addEventListener('keyup',e=>key.delete(e.code));addEventListener('blur',()=>key.clear());
const K=(...a)=>a.some(k=>key.has(k))?1:0,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),cp=new T.Vector3(),look=new T.Vector3();
const sim=dt=>{const t=TYPES[s.type];let ix=cl(jx+K('ArrowRight','KeyD')-K('ArrowLeft','KeyA'),-1,1),iy=cl(-jy+K('ArrowUp','KeyW')-K('ArrowDown','KeyS'),-1,1);
  if(Math.abs(ix)+Math.abs(iy)>.15)s.goal=null;
  let want=iy*.6;if(s.goal){const dx=s.goal[0]-s.x,dz=s.goal[1]-s.z;ix=cl(wrap(Math.atan2(dx,-dz)-s.yaw)*2,-1,1);want=cl((15-s.y)*.05,-.4,.4);if(Math.hypot(dx,dz)<(s.type==='drone'?4:9)){s.goal=null;say('Прилетіли. Далі керуй сам.')}}
  if(s.x<3||s.x>W-3||s.z<3||s.z>H-3){s.goal=null;ix=cl(wrap(Math.atan2(W/2-s.x,-(H/2-s.z))-s.yaw)*2,-1,1);if(hintT<=0)say('Край карти, повертаю назад',2)}
  s.yaw=wrap(s.yaw+ix*t.turn*dt);if(s.y<3&&want<0)want=.1;if(s.y>68&&want>0)want=-.1;s.pitch+=(want-s.pitch)*Math.min(1,dt*3);s.roll+=(ix*.75-s.roll)*Math.min(1,dt*4);
  s.v+=(t.v*(boost||K('ShiftLeft','ShiftRight')?1.8:1)-s.v)*Math.min(1,dt*1.5);const c=Math.cos(s.pitch)*s.v*dt;s.x+=Math.sin(s.yaw)*c;s.z-=Math.cos(s.yaw)*c;s.y=cl(s.y+Math.sin(s.pitch)*Math.min(s.v,20)*dt,2,70);
  s.x=cl(s.x,0,W);s.z=cl(s.z,0,H);const l=trail.at(-1);if(!l||Math.hypot(s.x-l[0],s.z-l[2],s.y-l[1])>1.2){trail.push([s.x,s.y,s.z]);if(trail.length>=N)trail=trail.slice(100)}};
const view=(dt,snap)=>{craft.position.set(s.x,s.y,s.z);craft.rotation.set(s.pitch,-s.yaw,-s.roll);prop.rotation.z+=dt*45;flame.scale.y=.85+Math.random()*.3+(boost?.5:0);
  const d=s.type==='drone'?8:9.5;look.set(s.x-Math.sin(s.yaw)*d,s.y+3.4-s.pitch*3,s.z+Math.cos(s.yaw)*d);const f=snap?1:1-Math.exp(-dt*5);
  // камера тримається відносно апарата, тож не відстає на швидкості
  cp.set(look.x-s.x,look.y-s.y,look.z-s.z);off.lerp(cp,f);cam.position.set(s.x+off.x,Math.max(1,s.y+off.y),s.z+off.z);cam.lookAt(s.x+Math.sin(s.yaw)*5,s.y+.4+s.pitch*5,s.z-Math.cos(s.yaw)*5);
  sun.target.position.copy(craft.position);sun.position.set(s.x+30,s.y+60,s.z+25);trail.forEach((p,i)=>tp.set(p,i*3));tp.set([s.x,s.y,s.z],trail.length*3);tg.setDrawRange(0,trail.length+1);tg.attributes.position.needsUpdate=true;pin.visible=!!s.goal;if(s.goal)pin.position.set(s.goal[0],30,s.goal[1]);R.render(sc,cam)};
const off=new T.Vector3(0,3.4,8);
const tell=()=>{const u=units.find(u=>mx.isPointInPath(u.p,s.x*10,s.z*10));const o=u&&on.get(u.ob);s.place=u?u.name+(o&&o!==u.name?', '+o:''):'За межами України';$('fw').textContent=s.place;
  $('fd').textContent=`${TYPES[s.type].n}: ${Math.round(s.v*KMU*3600/XT/5)*5} км/год, висота ${Math.round(s.y*5)*10} м`};
let prev=0;const tick=n=>{if(!run)return;requestAnimationFrame(tick);const dt=Math.min(.05,(n-prev)/1000||0);prev=n;sim(dt);view(dt);if(hintT>0&&(hintT-=dt)<=0)$('hint').textContent='';if((pt+=dt)>.12){pt=0;mx.setTransform(1,0,0,1,0,0);tell();map()}};
new ResizeObserver(()=>{if(run)layout()}).observe(root);set('drone');
const api={s,start(){root.hidden=false;run=true;prev=performance.now();layout();view(0,true);tell();map();say('Кермуй джойстиком. Торкнися малої карти, щоб вибрати точку.',7);requestAnimationFrame(tick)},stop(){run=false;boost=false;key.clear();root.hidden=true}};
return api};
