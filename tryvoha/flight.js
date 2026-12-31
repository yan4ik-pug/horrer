// Гра-політ у справжньому масштабі: 1 одиниця = 1 метр. Міста, річки й межі справжні, забудова згенерована.
// Тривога тут ігрова й зі справжніми даними не пов'язана.
window.Flight=(root,G,WD)=>{
const T=THREE,U=136.6,MW=G.w*U,MH=G.h*U,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),mix=(a,b,k)=>a+(b-a)*k,H2=Math.PI/2;
const hash=(a,b=0,c=0)=>{let h=Math.imul(a|0,374761393)^Math.imul(b|0,668265263)^Math.imul(c|0,2147483647);h=Math.imul(h^h>>>13,1274126177);h^=h>>>16;h=Math.imul(h,2246822519);return((h^h>>>15)>>>0)/4294967296};
// Типи за відкритими джерелами, цифри округлені: L довжина в метрах, v і vb крейсерська й найбільша швидкість у км/год.
// Балістика: avg середня швидкість у м/с, max дальність у км, h частка висоти від дальності, top стеля в метрах.
const FAM={fpv:{turn:1.5,climb:1.05,cam:[2.1,.75],alt:60,start:90,size:1,r:.3,top:1500},wing:{turn:.38,climb:.42,alt:350,start:350,size:4,r:1.2,top:5000},cruise:{turn:.24,climb:.4,alt:130,start:180,size:7,r:1.5,top:9000},bal:{size:10,r:2}};
const LIST=[
['Дрони з гвинтом',[['fpv','fpv','FPV-дрон',.4,80,120],['g1','wing','Shahed-131, «Герань-1»',2.6,185,200,{size:2.6}],['g2','wing','Shahed-136, «Герань-2»',3.5,185,205]]],
['Реактивні «Шахеди»',[['g3','wing','Shahed-238, «Герань-3»',3.5,330,370,{jet:1,alt:700,start:900}],['g4','wing','«Герань-4»',3.5,400,500,{jet:1,alt:900,start:1200}],['g5','wing','«Герань-5»',6,500,600,{jet:1,alt:800,start:1000,size:5}]]],
['Крилаті ракети',[['ban','cruise','С8000 «Бандероль»',5,500,560,{size:5}],['x101','cruise','Х-101',7.4,720,970,{alt:90}],['x555','cruise','Х-555',6,720,900,{alt:100}],['kal','cruise','3М-14 «Калібр»',6.2,830,960,{alt:90}],['iskk','cruise','9М728 «Іскандер-К»',7,900,980,{alt:80}],['x59','cruise','Х-59М',5.7,900,1000,{size:6}],['x69','cruise','Х-69',4.2,900,1000,{size:6}],['x35','cruise','Х-35',3.9,980,1050,{size:5}]]],
['Надзвукові й гіперзвукові',[['oniks','cruise','П-800 «Онікс»',8.6,2600,2900,{hi:1,alt:13000,start:13000,size:7}],['x22','cruise','Х-22 / Х-32',11.6,3900,4300,{hi:1,alt:22000,start:22000,size:11}],['zir','cruise','3М22 «Циркон»',9,7500,8500,{hi:1,alt:26000,start:26000,size:7}]]],
['Балістика',[['toch','bal','«Точка-У»',6.4,0,0,{avg:800,max:120,h:.22,cap:26e3,size:9}],['s300','bal','С-300 / С-400 по землі',7.5,0,0,{avg:950,max:150,h:.24,cap:3e4,size:6}],['iskm','bal','9М723 «Іскандер-М»',7.3,0,0,{avg:1450,max:500,h:.16,cap:5e4}],['kn23','bal','KN-23 (КНДР)',7.5,0,0,{avg:1450,max:690,h:.13,cap:5e4,size:11}],['kinz','bal','Х-47М2 «Кинджал»',7.7,0,0,{avg:2200,max:2000,h:.08,cap:4e4,air:12e3}],['ore','bal','«Орєшнік»',15,0,0,{avg:2700,max:5500,h:.3,cap:12e4,mirv:6,size:5}]]]];
const KIND={};for(const[g,a]of LIST)for(const[id,fam,n,L,v,vb,o]of a){const F=FAM[fam],k=KIND[id]={...F,cam:F.cam||[L*2.5,L*.8],id,f:fam,n,L,v:v/3.6,vb:vb/3.6,top:9000,...(F.top?{top:F.top}:{}),...o};if(k.hi){k.top=3e4;k.climb=1.35;k.turn=.09}else if(fam!=='bal'&&fam!=='fpv')k.turn=cl(20/k.v,.1,.42);
 k.d=`${String(L).replace('.',',')} м, `+(fam==='bal'?`до ${k.max} км`:`${v} км/год`)}
root.innerHTML=`<canvas id="c3"></canvas>
<div id="al" role="status" hidden></div>
<div class="game"><b>ГРА</b> <span id="fw"></span><div id="fd"></div><div id="fg"></div></div>
<div id="fb"><button id="fx" class="ib" aria-label="Закрити політ"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button><button id="fm" class="ib" aria-label="Звук"><svg class="i" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM16 9a4 4 0 0 1 0 6M18.500 6.500a8 8 0 0 1 0 11"/></svg></button></div>
<canvas id="mini" role="button" aria-label="Карта"></canvas><div id="hint"></div><div id="ag" hidden><button class="b re" id="re">Ще раз</button><button class="b" id="ot">Інший тип</button></div>
<div id="joy"><i></i></div><div id="act"><button id="boost">Газ</button><button id="cam">Ззаду</button><button id="tm">Час ×1</button><button id="mn">Меню</button></div>
<div id="bm" hidden><canvas id="bc"></canvas><p id="bt">Торкнися карти</p><div><button class="b" id="bg">Летіти сюди</button><button class="b" id="bx">Закрити</button></div></div>
<div id="pn"><div><h1>Чим летимо?</h1><div id="kd"></div><label for="ca">Залітаю з РФ</label><select id="ca"></select><label for="cb">Куди</label><select id="cb"></select><button class="b" id="nt" aria-pressed="false">Ніч</button><div id="gw"><button class="b" id="go">Запустити</button></div><button class="b" id="rs" hidden>Продовжити політ</button><button class="b" id="qt">Вийти до карти тривог</button><small>Це гра. Сирена в ній ігрова: зменш гучність, щоб не налякати людей поруч.</small></div></div>`;
const $=i=>root.querySelector('#'+i),show=(i,v)=>{$(i).hidden=!v};

// ---------- сцена
const R=new T.WebGLRenderer({canvas:$('c3'),antialias:true,powerPreference:'high-performance'});let pr=Math.min(devicePixelRatio,2);R.setPixelRatio(pr);
R.outputEncoding=T.sRGBEncoding;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const sc=new T.Scene(),cam=new T.PerspectiveCamera(60,1,.5,9e4);sc.fog=new T.Fog('#c3d3df',4e3,3e4);
const hemi=new T.HemisphereLight('#cfe2ff','#6d6a52',.42),sun=new T.DirectionalLight('#ffe9c8',1.45),sd=new T.Vector3(.52,.62,.45).normalize();sc.add(hemi,sun,sun.target);
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.6;
const boom=new T.PointLight('#ffb060',0,900,2);sc.add(boom);
const sky=new T.Mesh(new T.SphereGeometry(1,32,20),new T.ShaderMaterial({side:T.BackSide,depthTest:false,depthWrite:false,uniforms:{s:{value:sd},a:{value:0},n:{value:0}},
 vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position.z=gl_Position.w*.9999;}',
 fragmentShader:`varying vec3 d;uniform vec3 s;uniform float a,n;float h(vec3 p){return fract(sin(dot(p,vec3(12.98,78.23,37.71)))*43758.5);}
 void main(){vec3 v=normalize(d);float e=max(v.y,0.);vec3 c=mix(vec3(.60,.71,.79),vec3(.13,.31,.62),pow(e,.45));float g=max(dot(v,s),0.);c+=vec3(1.,.8,.5)*(pow(g,900.)*8.+pow(g,14.)*.22);
 c=mix(c,mix(vec3(.35,.55,.85)*exp(-e*14.),vec3(0.),.0)+vec3(1.,.95,.9)*pow(g,1500.)*9.,a);
 vec3 q=mix(vec3(.035,.045,.07),vec3(.004,.007,.018),pow(e,.4));vec3 k=floor(v*190.);float st=step(.9975,h(k))*smoothstep(.05,.3,v.y);c=mix(c,q+st*.6,n);if(a>.5)c+=st*(a-.5)*(1.-n);
 gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <encodings_fragment>
 }`}));sky.frustumCulled=false;sky.renderOrder=-30;sc.add(sky);
{const e=new T.Scene();e.add(new T.Mesh(new T.SphereGeometry(10,24,16),new T.ShaderMaterial({side:T.BackSide,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 d;void main(){vec3 v=normalize(d);vec3 c=v.y>0.?mix(vec3(.75,.82,.88),vec3(.2,.38,.7),pow(v.y,.5)):vec3(.24,.25,.17);c+=vec3(6.,5.,4.)*pow(max(dot(v,normalize(vec3(.52,.62,.45))),0.),80.);gl_FragColor=vec4(c,1.);\n#include <encodings_fragment>\n}'})));sc.environment=new T.PMREMGenerator(R).fromScene(e,.02).texture}

// ---------- земля
const cvs=(s,f)=>{const c=document.createElement('canvas');c.width=c.height=s;f(c.getContext('2d'),s);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.encoding=T.sRGBEncoding;t.anisotropy=R.capabilities.getMaxAnisotropy();return t};
const speck=(g,s,n,a)=>{const d=g.getImageData(0,0,s,s);for(let i=0;i<d.data.length;i+=4){const v=(Math.random()-.5)*n;d.data[i]+=v;d.data[i+1]+=v;d.data[i+2]+=v*a}g.putImageData(d,0,0)};
const F=2400,fieldT=cvs(1024,(g,s)=>{const P=['#6f7a3c','#8a8a4c','#a3924f','#5f7035','#7c6a45','#b09f5d','#58702f','#918552','#6b5a3c','#4f6a2e'],q=s/4;
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){const k=hash(i,j,5);const n=k<.35?2:k<.7?1:3;for(let m=0;m<n;m++){g.fillStyle=P[hash(i,j,m+9)*10|0];const v=hash(i,j,3)>.5;v?g.fillRect(i*q+m*q/n,j*q,q/n+1,q):g.fillRect(i*q,j*q+m*q/n,q,q/n+1);g.strokeStyle='rgba(60,50,30,.18)';g.lineWidth=1;for(let l=0;l<q;l+=5){g.beginPath();v?(g.moveTo(i*q+l,j*q),g.lineTo(i*q+l,j*q+q)):(g.moveTo(i*q,j*q+l),g.lineTo(i*q+q,j*q+l));g.stroke()}}}
 g.strokeStyle='#4a5a2c';g.lineWidth=5;for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*q,0);g.lineTo(i*q,s);g.moveTo(0,i*q);g.lineTo(s,i*q);g.stroke()}g.strokeStyle='#a39a78';g.lineWidth=1.500;for(let i=0;i<=4;i+=2){g.beginPath();g.moveTo(i*q,0);g.lineTo(i*q,s);g.moveTo(0,i*q);g.lineTo(s,i*q);g.stroke()}speck(g,s,20,.7)});
const grainT=cvs(256,(g,s)=>{g.fillStyle='#808080';g.fillRect(0,0,s,s);for(let i=0;i<900;i++){g.fillStyle=`rgba(${Math.random()>.5?'255,255,255':'0,0,0'},.10)`;g.beginPath();g.arc(Math.random()*s,Math.random()*s,1+Math.random()*5,0,7);g.fill()}speck(g,s,60,1)});grainT.encoding=T.LinearEncoding;
const tintT=cvs(256,(g,s)=>{g.fillStyle='#808080';g.fillRect(0,0,s,s);for(let i=0;i<70;i++){const x=Math.random()*s,y=Math.random()*s,r=20+Math.random()*50,d=Math.random()>.5?'40,70,20':'215,190,130';for(const a of[-s,0,s])for(const b of[-s,0,s]){const q=g.createRadialGradient(x+a,y+b,0,x+a,y+b,r);q.addColorStop(0,`rgba(${d},.30)`);q.addColorStop(1,`rgba(${d},0)`);g.fillStyle=q;g.fillRect(0,0,s,s)}}});tintT.encoding=T.LinearEncoding;
// міська плитка 600 м: 4 на 4 квартали по 150 м
const B=150,TL=600,cityT=cvs(1024,(g,s)=>{const q=s/4,m=s/TL;g.fillStyle='#777b62';g.fillRect(0,0,s,s);for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=['#6f7a50','#7d7f68','#667347','#85836f'][hash(i,j,2)*4|0];g.fillRect(i*q,j*q,q,q);g.fillStyle='rgba(150,146,132,.75)';g.fillRect(i*q+30*m,j*q+q/2-2*m,q-60*m,4*m);g.fillRect(i*q+q/2-2*m,j*q+14*m,4*m,q-28*m)}
 for(let i=0;i<=4;i++){const w=i%2?11:20;for(const v of[0,1]){g.fillStyle='#9a978c';v?g.fillRect(i*q-(w/2+3)*m,0,(w+6)*m,s):g.fillRect(0,i*q-(w/2+3)*m,s,(w+6)*m)}}
 for(let i=0;i<=4;i++){const w=i%2?11:20;for(const v of[0,1]){g.fillStyle='#4c4e51';v?g.fillRect(i*q-w/2*m,0,w*m,s):g.fillRect(0,i*q-w/2*m,s,w*m)}}
 g.strokeStyle='#d8d8d0';g.lineWidth=1;g.setLineDash([7,9]);for(let i=0;i<=4;i++){g.beginPath();g.moveTo(i*q,0);g.lineTo(i*q,s);g.moveTo(0,i*q);g.lineTo(s,i*q);g.stroke()}speck(g,s,14,1)});
const off={value:new T.Vector4()},night={value:0},time={value:0},hgt={value:0};
const flat=(kind,o={})=>{const m=new T.MeshLambertMaterial({color:'#fff',depthTest:false,depthWrite:false,side:T.DoubleSide,...o});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{tA:{value:kind==='c'?cityT:fieldT},tG:{value:grainT},tT:{value:tintT},off,night,time,hgt});
  s.vertexShader='varying vec2 vW,vC;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xz;vC=position.xz;');
  s.fragmentShader='varying vec2 vW,vC;uniform sampler2D tA,tG,tT;uniform vec4 off;uniform float night,time,hgt;\n'+s.fragmentShader.replace('#include <map_fragment>',kind==='w'?
   'float w1=texture2D(tG,(vW+off.zw)/61.+time*.006).r-texture2D(tG,(vW+off.zw)/37.-time*.008).r;diffuseColor.rgb=vec3(.07,.19,.27)*(1.+w1*.9)+vec3(.02,.05,.07);':
   (kind==='c'?`vec3 c=pow(texture2D(tA,vC/${TL}.).rgb,vec3(2.2));`:`vec3 c=pow(texture2D(tA,(vW+off.xy)/${F}.).rgb,vec3(2.2));c=mix(c,vec3(.19,.2,.085),smoothstep(5e3,1.8e4,hgt+length(vW)*.25)*.93);`)+'c*=.85+1.3*texture2D(tT,(vW+off.xy)/19200.).r;float gr=texture2D(tG,(vW+off.zw)/24.).r;c*=mix(1.,.45+1.1*gr,.8);diffuseColor.rgb=c;')
   .replace('#include <emissivemap_fragment>',kind==='c'?'vec2 l=abs(fract(vC/150.+.5)-.5)*150.;float rd=smoothstep(16.,3.,min(l.x,l.y));vec2 lp=abs(fract(vC/50.)-.5)*50.;totalEmissiveRadiance+=vec3(1.,.62,.26)*night*rd*(.10+.55*smoothstep(12.,0.,min(lp.x,lp.y)));':'')};
  m.customProgramCacheKey=()=>'fl'+kind;return m};
const mGround=flat('f'),mCity=flat('c'),mWater=flat('w'),ground=new T.Mesh(new T.PlaneGeometry(1.6e6,1.6e6,16,16).rotateX(-H2),mGround);ground.renderOrder=-10;ground.receiveShadow=true;ground.frustumCulled=false;sc.add(ground);
const O={x:0,z:0},layer=new T.Group();sc.add(layer);
const dec=r=>{const o=[];let x=0,y=0;for(let i=0;i<r.length;i+=2){x+=r[i];y+=r[i+1];o.push([x*10,y*10])}return o};
const bbox=p=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const[x,y]of p){a=Math.min(a,x);b=Math.min(b,y);c=Math.max(c,x);d=Math.max(d,y)}return[a,b,c,d]};
const inside=(p,x,y)=>{let r=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if(a[1]>y!==b[1]>y&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])r=!r}return r};
const cities=WD.c.map(([n,x,z,ar,cap,p],i)=>{const t=hash(i,77)*1.2-.6,poly=dec(p);return{i,n,x,z,ar,cap,poly,bb:bbox(poly),t,c:Math.cos(t),s:Math.sin(t),R:Math.sqrt(ar*1e6/Math.PI),m:null,tiles:new Map()}});
const waters=WD.w.map(w=>{const r=w.map(dec);return{r,bb:bbox(r[0]),m:null}});
const roads=[];for(let i=0;i<WD.r.length;i+=2){const a=cities[WD.r[i]],b=cities[WD.r[i+1]];roads.push({a,b,bb:bbox([[a.x,a.z],[b.x,b.z]]),m:null})}
const away=(b,x,z)=>Math.hypot(Math.max(b[0]-x,0,x-b[2]),Math.max(b[1]-z,0,z-b[3]));
const tri=(rings,f)=>{const v=rings.map(r=>r.map(p=>new T.Vector2(...f(p)))),fc=T.ShapeUtils.triangulateShape(v[0],v.slice(1)),a=v.flat(),g=new T.BufferGeometry(),P=new Float32Array(a.length*3),N=new Float32Array(a.length*3);a.forEach((p,i)=>{P[i*3]=p.x;P[i*3+2]=p.y;N[i*3+1]=1});g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setIndex(fc.flatMap(([i,j,k])=>(a[j].x-a[i].x)*(a[k].y-a[i].y)-(a[j].y-a[i].y)*(a[k].x-a[i].x)>0?[i,k,j]:[i,j,k]));return g};
const mRoad=new T.MeshLambertMaterial({color:'#55565a',depthTest:false,depthWrite:false,side:T.DoubleSide});
const place=(o,mk,x,z)=>{if(!o.m){o.m=mk();o.m.receiveShadow=true;layer.add(o.m)}o.m.visible=true;o.m.position.set(x-O.x,0,z-O.z)};
const near={c:[],w:[]};
const lay=(budget=6)=>{const x=s.x,z=s.z,r=cl(3e4+s.y*4,3e4,2e5);near.c=[];near.w=[];let left=budget,more=false;
  for(const c of cities){const d=away(c.bb,x,z);if(d<r){if(!c.m&&left--<=0){more=true;continue}place(c,()=>{const m=new T.Mesh(tri([c.poly],p=>{const a=p[0]-c.x,b=p[1]-c.z;return[a*c.c-b*c.s,a*c.s+b*c.c]}),mCity);m.rotation.y=c.t;m.renderOrder=-8;return m},c.x,c.z);if(d<9e3)near.c.push(c)}else if(c.m)c.m.visible=false}
  for(const w of waters){const d=away(w.bb,x,z);if(d<r*1.3){if(!w.m&&left--<=0){more=true;continue}const cx=w.bb[0],cz=w.bb[1];place(w,()=>{const m=new T.Mesh(tri(w.r,p=>[p[0]-cx,p[1]-cz]),mWater);m.renderOrder=-7;return m},cx,cz);if(d<9e3)near.w.push(w)}else if(w.m)w.m.visible=false}
  for(const q of roads){if(away(q.bb,x,z)<r*.7){place(q,()=>{const dx=q.b.x-q.a.x,dz=q.b.z-q.a.z,l=Math.hypot(dx,dz),m=new T.Mesh(new T.PlaneGeometry(13,l).rotateX(-H2),mRoad);m.rotation.y=Math.atan2(dx,dz);m.renderOrder=-9;return m},(q.a.x+q.b.x)/2,(q.a.z+q.b.z)/2)}else if(q.m)q.m.visible=false}return more};
const wet=(x,z)=>near.w.some(w=>x>w.bb[0]&&x<w.bb[2]&&z>w.bb[1]&&z<w.bb[3]&&inside(w.r[0],x,z)&&!w.r.slice(1).some(h=>inside(h,x,z)));

// ---------- забудова: коробки з вікнами, хати, дерева
const boxG=new T.BoxGeometry(1,1,1).translate(0,.5,0),mBox=new T.MeshStandardMaterial({roughness:.8,metalness:0,envMapIntensity:.3});
mBox.onBeforeCompile=q=>{q.uniforms.night=night;q.vertexShader='varying vec3 vL,vM;varying float vS;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvec3 z3=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));vL=position*z3;vL.xz+=z3.xz*.5;vM=normal;vS=floor(fract(z3.x*7.31+z3.y*3.77+z3.z*1.13)*64.);');
 q.fragmentShader='varying vec3 vL,vM;varying float vS;uniform float night;float hh(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 float win=0.;vec2 id=vec2(0.);if(abs(vM.y)<.5){vec2 p=vec2(abs(vM.x)>.5?vL.z:vL.x,vL.y)/vec2(3.4,3.);id=floor(p);vec2 f=fract(p),w=fwidth(p);float far=smoothstep(.35,1.1,max(w.x,w.y));vec2 e=clamp(w,.01,.5);
 vec2 a=smoothstep(vec2(.2,.28),vec2(.2,.28)+e,f)*(1.-smoothstep(vec2(.8,.86),vec2(.8,.86)+e,f));win=mix(a.x*a.y,.33,far);if(vL.y<3.)win*=.6;
 float seam=max(1.-smoothstep(.0,.05+e.x,min(f.x,1.-f.x)),1.-smoothstep(.0,.05+e.y,min(f.y,1.-f.y)))*(1.-far);diffuseColor.rgb*=1.-seam*.16;
 float gl=hh(id+floor(vS+.5)*1.37);diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.05,.07,.09),vec3(.28,.34,.38),gl*gl),win);}
 else{diffuseColor.rgb=mix(vec3(.2,.2,.21),diffuseColor.rgb*.5,.35);}`)
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(roughness,.12,win);')
 .replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=vec3(1.,.72,.38)*win*step(.62,hh(id*1.7+floor(vS+.5)*2.11))*night*(.35+.6*hh(id+3.));')};mBox.extensions={derivatives:true};
const houseG=(()=>{const w=.5,v=[],n=[],c=[],q=(a,b,d,e,k)=>{const A=new T.Vector3(...a),N=new T.Vector3(...b).sub(A).cross(new T.Vector3(...d).sub(A)).normalize();for(const p of e?[a,b,d,a,d,e]:[a,b,d]){v.push(...p);n.push(N.x,N.y,N.z);c.push(...k)}},W=[1,1,1],r=[.34,.17,.13],h=.55;
 q([-w,0,w],[w,0,w],[w,h,w],[-w,h,w],W);q([w,0,-w],[-w,0,-w],[-w,h,-w],[w,h,-w],W);q([w,0,w],[w,0,-w],[w,h,-w],[w,h,w],W);q([-w,0,-w],[-w,0,w],[-w,h,w],[-w,h,-w],W);q([w,h,w],[w,h,-w],[w,1,0],null,W);q([-w,h,-w],[-w,h,w],[-w,1,0],null,W);
 const o=.58;q([-o,h-.05,o],[o,h-.05,o],[o,1.02,0],[-o,1.02,0],r);q([o,h-.05,-o],[-o,h-.05,-o],[-o,1.02,0],[o,1.02,0],r);const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));return g})();
const treeG=(()=>{const a=new T.IcosahedronGeometry(.5,1).toNonIndexed(),b=new T.CylinderGeometry(.05,.07,.4,5).toNonIndexed().translate(0,.2,0),p=a.attributes.position,P=[],N=[],C=[];for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=.85+.3*hash(x*99,y*99,z*99);P.push(x*k,y*k*1.2+.72,z*k);N.push(x*2,y*2,z*2);const l=.55+.45*(y+.5);C.push(l,l,l)}const q=b.attributes.position;for(let i=0;i<q.count;i++){P.push(q.getX(i),q.getY(i),q.getZ(i));N.push(b.attributes.normal.getX(i),0,b.attributes.normal.getZ(i));C.push(1.6,.8,.7)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));return g})();
const pool=(g,m,n,sh)=>{const e=new T.InstancedMesh(g,m,n);e.instanceMatrix.setUsage(T.DynamicDrawUsage);e.instanceColor=new T.InstancedBufferAttribute(new Float32Array(n*3),3);e.instanceColor.setUsage(T.DynamicDrawUsage);e.frustumCulled=false;e.castShadow=sh;e.receiveShadow=true;e.count=0;e.max=n;sc.add(e);return e};
const PB=pool(boxG,mBox,16e3,true),PH=pool(houseG,new T.MeshLambertMaterial({vertexColors:true}),12e3,true),PT=pool(treeG,new T.MeshLambertMaterial({vertexColors:true}),9e3,true),PC=pool(new T.CylinderGeometry(.35,.5,1,14).translate(0,.5,0),new T.MeshLambertMaterial(),700,true),PD=pool(new T.SphereGeometry(.5,18,12),new T.MeshStandardMaterial({metalness:.95,roughness:.22}),400,true);
const col=h=>{const c=new T.Color(h).convertSRGBToLinear();return[c.r,c.g,c.b]},WALL=['#bdb39c','#a39c8b','#cbb98f','#b09a86','#979ea1','#c4beb0','#b88a68','#9fb0ab'].map(col),HUT=['#e8e1d0','#d9c8a6','#c98f6a','#dfe3e2','#b9c7b0','#d6b48a'].map(col),GRN=['#4d6b2b','#5d7a34','#3f5c28','#6d8038','#47632f'].map(col),GLASS=col('#7f95a3'),GOLD=col('#f0b83c'),WH=col('#f1efe8'),BRK=col('#9a5f4a');
// один запис: [вид,u,v,ширина,висота,глибина,поворот,колір] у системі міста
const tile=(c,i,j)=>{const o=[],D=(a,b)=>hash(a+i*16+c.i*7919,b+j*16,c.i),add=(...a)=>o.push(a);
  for(let a=0;a<4;a++)for(let b=0;b<4;b++){const u=i*TL+a*B+B/2,v=j*TL+b*B+B/2,x=c.x+u*c.c+v*c.s,z=c.z-u*c.s+v*c.c;if(!inside(c.poly,x,z)||wet(x,z))continue;
    let k=0;const h=n=>hash(D(a,b)*1e9,n,++k),d=Math.hypot(u,v)/c.R,t=h(1),big=c.ar>45,tree=(x,y,q)=>add(2,u+x,v+y,q*(.7+h(2)*.5),q*(.9+h(3)*.6),q*(.7+h(4)*.5),h(5)*6,GRN[h(6)*5|0]);
    if(i===0&&j===0&&a===1&&b===1){ // собор у центрі
      add(0,u,v,26,17,40,0,WH);for(const[p,q,r,w]of[[0,0,13,34],[-10,-14,6,24],[10,-14,6,24],[-10,14,6,24],[10,14,6,24]]){add(3,u+p,v+q,r*1.15,w,r*1.15,0,WH);add(4,u+p,v+q,r*1.25,r*1.5,r*1.25,0,GOLD,w);add(3,u+p,v+q,.7,r*1.7,.7,0,GOLD,w)}for(let n=0;n<14;n++)tree(-60+h(9)*120,(n%2?1:-1)*(38+h(8)*22),8);continue}
    if(t<.07||(d>.9&&t<.3)){for(let n=0;n<26;n++)tree(h(1)*124-62,h(2)*124-62,8+h(3)*5);continue}
    if(big&&d<.16||!big&&c.ar>16&&d<.1){const f=big?5+(h(1)*5|0):3+(h(1)*2|0),w=WALL[h(2)*8|0];
      if(c.cap&&t>.8){const H=45+h(3)*(c.ar>300?95:45);add(0,u-22,v,30,H,30,0,h(4)>.4?GLASS:w);add(0,u+22,v+8,62,10,70,0,w)}
      else for(const[p,q,W,L]of[[0,-54,112,15],[0,54,112,15],[-50,0,15,78],[50,0,15,78]])if(h(5)>.12)add(0,u+p,v+q,W,(f+(h(6)*2|0))*3.2,L,0,WALL[h(7)*8|0]);for(let n=0;n<7;n++)tree(h(1)*66-33,h(2)*66-33,8)}
    else if(big&&d<.62&&h(11)<(d<.45?.8:.5)){const e=h(1),f=e<.28?5:e<.72?9:e<.9?16:c.ar>150?24:12,w=WALL[h(2)*8|0],ro=h(3)>.5;
      if(f>=16)for(const p of[-36,30])add(0,u+p,v+h(4)*50-25,24,f*3,20,0,w);else for(const p of[-46,0,46])if(h(5)>.14)ro?add(0,u+p,v+h(6)*16-8,13,f*3,72+h(7)*36,0,w):add(0,u+h(6)*16-8,v+p,72+h(7)*36,f*3,13,0,w);
      if(h(8)>.6)add(0,u+(ro?23:0),v+(ro?0:23),30,7,16,0,WH);for(let n=0;n<13;n++)tree(h(1)*126-63,h(2)*126-63,7+h(3)*4)}
    else if(c.ar>20&&d>.35&&t>.92){add(0,u-15,v-20,90,12,60,0,WALL[4]);add(0,u+20,v+42,70,9,26,0,BRK);if(h(1)>.4)add(3,u+48,v,7,55+h(2)*60,7,0,BRK)}
    else for(let n=0;n<10;n++){if(h(12)<.13)continue;const p=(n%5)*27-54,q=(n<5?-1:1)*(40+h(1)*14),W=9+h(2)*5;add(1,u+p,v+q,W,5.5+h(3)*3,8+h(4)*3,h(5)>.5?0:H2,HUT[h(6)*6|0]);if(h(7)>.35)tree(p+13,q+(h(8)-.5)*30,6+h(9)*3)}}
  return o};
const wild=(i,j)=>{const o=[],x=i*600,z=j*600;for(const v of[0,1])if(hash(i,j,v+30)<.55)for(let k=0;k<44;k++){const a=k*13.6+hash(k,i,j)*5,b=(hash(k,j,i+v)-.5)*12,p=x+(v?b:a),q=z+(v?a:b);if(near.c.some(c=>inside(c.poly,p,q))||wet(p,q))continue;const h=7+hash(i,k,j+9)*5;o.push([2,p,q,h*.8,h*1.3,h*.8,k,GRN[hash(k,i)*5|0]])}return o};
const hits=[],mark=(x,z,p)=>{hits.push([x,z,p*3.2]);if(hits.length>40)hits.shift();dirty=true};
const wl=new Map(),pools=[PB,PH,PT,PC,PD];let bx=1e12,bz=0,dirty=true,solid=[];
const build=()=>{ // повертає true, якщо ще є що генерувати
  const lim=s.y>9e3?0:5600,X=s.x,Z=s.z;let gen=5,more=false;for(const p of pools)p.count=0;solid=[];
  const put=(o,x,z,t,d2)=>{const k=o[0];if(k===1&&d2>2600**2||k===2&&d2>1500**2||k===0&&d2>2800**2&&o[4]<20)return;const a=o[6]+t;for(const e of hits){const u=e[0]-x,v=e[1]-z;if(Math.abs(u)>e[2]+90||Math.abs(v)>e[2]+90)continue;const C=Math.cos(a),S=Math.sin(a),D=Math.hypot(Math.max(0,Math.abs(u*C-v*S)-o[3]/2),Math.max(0,Math.abs(u*S+v*C)-o[5]/2));if(D>e[2])continue;if(k===2||k===4)return;const r=.3+.45*D/e[2]+.15*hash(x,z);o=[k,0,0,o[3],o[4]*r,o[5],o[6],o[7].map(w=>w*(.3+.4*D/e[2])),o[8]]}
    const p=pools[k],n=p.count;if(n>=p.max)return;const c=Math.cos(a),q=Math.sin(a),m=p.instanceMatrix.array,i=n*16;
    m[i]=c*o[3];m[i+1]=0;m[i+2]=-q*o[3];m[i+3]=0;m[i+4]=0;m[i+5]=o[4];m[i+6]=0;m[i+7]=0;m[i+8]=q*o[5];m[i+9]=0;m[i+10]=c*o[5];m[i+11]=0;m[i+12]=x-O.x;m[i+13]=o[8]||0;m[i+14]=z-O.z;m[i+15]=1;p.instanceColor.array.set(o[7],n*3);p.count++;
    if((k<2||k===3)&&d2<9e5)solid.push([x,z,c,q,o[3]/2,(o[8]||0)+o[4],o[5]/2])};
  if(lim){for(const c of near.c){const dx=X-c.x,dz=Z-c.z,u=dx*c.c-dz*c.s,v=dx*c.s+dz*c.c,i0=Math.floor(u/TL),j0=Math.floor(v/TL),n=Math.ceil(lim/TL),L=[];
      for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const e=Math.hypot((i0+i+.5)*TL-u,(j0+j+.5)*TL-v);if(e<lim&&Math.hypot((i0+i+.5)*TL,(j0+j+.5)*TL)<c.R*3)L.push([e,i0+i,j0+j])}L.sort((a,b)=>a[0]-b[0]);
      for(const[e,i,j]of L){const k=i*4096+j;let t=c.tiles.get(k);if(!t){if(gen--<=0&&e>1200){more=true;continue}c.tiles.set(k,t=tile(c,i,j))}
        for(const o of t){const x=c.x+o[1]*c.c+o[2]*c.s,z=c.z-o[1]*c.s+o[2]*c.c;put(o,x,z,c.t,(x-X)**2+(z-Z)**2)}}
      if(c.tiles.size>900)c.tiles.clear()}
    if(s.y<1200){const i0=Math.floor(X/600),j0=Math.floor(Z/600);for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){const k=(i0+i)*8192+j0+j;let t=wl.get(k);if(!t)wl.set(k,t=wild(i0+i,j0+j));for(const o of t)put(o,o[1],o[2],0,(o[1]-X)**2+(o[2]-Z)**2)}if(wl.size>600)wl.clear()}}
  for(const p of pools){p.instanceMatrix.needsUpdate=true;p.instanceColor.needsUpdate=true}return more};

// ---------- машини: їдуть вулицями найближчого міста навколо камери
const carG=(()=>{const P=[],N=[],C=[];for(const[w,h,l,y,z,k]of[[1.8,.75,4.4,.3,0,1],[1.6,.6,2.3,1.05,.2,.22]]){const b=new T.BoxGeometry(w,h,l).toNonIndexed(),p=b.attributes.position,n=b.attributes.normal;for(let i=0;i<p.count;i++){P.push(p.getX(i),p.getY(i)+y+h/2,p.getZ(i)+z);N.push(n.getX(i),n.getY(i),n.getZ(i));C.push(k,k,k)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));return g})();
const mCar=new T.MeshLambertMaterial({vertexColors:true,emissive:'#ffdf9a',emissiveIntensity:0}),PK=pool(carG,mCar,320,true),CARS=['#d8dadb','#2a2d31','#8d9499','#a83228','#2f4f7a','#c9c2ae','#e0b23a'].map(col),carOk=new Uint8Array(320);let carN=0;
const cars=()=>{const X=cam.position.x+O.x,Z=cam.position.z+O.z,c=cam.position.y<1100&&near.c.reduce((m,e)=>!m||away(e.bb,X,Z)<away(m.bb,X,Z)?e:m,null);PK.count=0;if(!c)return;carN++;const dx=X-c.x,dz=Z-c.z,u0=dx*c.c-dz*c.s,v0=dx*c.s+dz*c.c,m=PK.instanceMatrix.array;let n=0;
  for(let i=0;i<320;i++){const ax=i&1,w=ax?v0:u0,l=ax?u0:v0,c0=Math.floor(l/B),r=hash(i,3),d=hash(i,5)>.5?1:-1,L=(c0+(((i>>1)%11-c0)%11+11)%11-5)*B+d*3.2,S=1500,q=r*S+d*(8+hash(i,9)*9)*time.value,p=w+(((q-w)%S+S)%S)-S/2,u=ax?L:p,v=ax?p:L,x=c.x+u*c.c+v*c.s,z=c.z-u*c.s+v*c.c;
    if((i+carN)%16===0||carN<3)carOk[i]=inside(c.poly,x,z)&&!wet(x,z)&&!hits.some(e=>Math.hypot(e[0]-x,e[1]-z)<e[2]+12)?1:0;if(!carOk[i])continue;const a=c.t+(ax?0:H2),C=Math.cos(a),Q=Math.sin(a),k=n*16;m.set([C,0,-Q,0,0,1,0,0,Q,0,C,0,x-O.x,.05,z-O.z,1],k);PK.instanceColor.array.set(CARS[i%7],n*3);n++}
  PK.count=n;PK.instanceMatrix.needsUpdate=true;PK.instanceColor.needsUpdate=true;mCar.emissiveIntensity=night.value*.55};

// ---------- хмари
const puff=cvs(256,(g,s)=>{for(let i=0;i<60;i++){const a=Math.random()*7,r=Math.random()**.7*70,x=s/2+Math.cos(a)*r*1.2,y=s/2+Math.sin(a)*r*.5,q=22+Math.random()*26,k=g.createRadialGradient(x,y,0,x,y,q);k.addColorStop(0,'rgba(255,255,255,.22)');k.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=k;g.fillRect(0,0,s,s)}});
const mCl=new T.SpriteMaterial({map:puff,transparent:true,depthWrite:false,opacity:.85}),clouds=[...Array(70)].map((_,i)=>{const e=new T.Sprite(mCl);e.scale.set(1700+hash(i,1)*2200,700+hash(i,2)*700,1);e.p=[hash(i,3)*4e4,1500+hash(i,4)*1100,hash(i,5)*4e4];sc.add(e);return e});

// ---------- моделі, ніс дивиться в -z, розміри справжні
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.45,metalness:.35,envMapIntensity:.6,...o});
const add=(g,geo,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const e=new T.Mesh(geo,m);e.position.set(x,y,z);e.rotation.set(rx,ry,rz);e.castShadow=true;e.receiveShadow=true;g.add(e);return e};
const lathe=(p,m,g,n=40)=>add(g,new T.LatheGeometry(p.map(q=>new T.Vector2(q[0],q[1])),n).rotateX(H2),m); // [радіус, z]
const plate=(p,h,b=.015)=>{const q=new T.Shape(p.map(a=>new T.Vector2(a[0],-a[1])));return new T.ExtrudeGeometry(q,{depth:h,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:2}).rotateX(-H2).translate(0,-h/2,0)};
const cyl=(a,b,h,n=20)=>new T.CylinderGeometry(a,b,h,n),box=(a,b,c)=>new T.BoxGeometry(a,b,c);
const flame=(g,r,l,z,c='#ffb050')=>{const f=new T.Group();f.position.z=z;for(const[k,q,o]of[[1,c,.45],[.6,'#fff0c0',.8]])add(f,new T.ConeGeometry(r*k,l*k,20,1,true).rotateX(H2).translate(0,0,l*k/2),new T.MeshBasicMaterial({color:q,transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide})).castShadow=false;g.add(f);return f};
const model={},spin=[],fire={};
{const g=model.fpv=new T.Group(),c=M('#16181b',{roughness:.6,metalness:.2}),a=M('#8d949c',{metalness:.9,roughness:.25}),y=M('#d8a51c'),b=M('#23272c',{roughness:.8});
 for(const q of[-1,1])add(g,box(.42,.008,.03),c,0,0,0,0,q*.82);add(g,plate([[-.035,-.11],[.035,-.11],[.045,.1],[-.045,.1]],.006,.002),c,0,.012);add(g,plate([[-.03,-.1],[.03,-.1],[.035,.09],[-.035,.09]],.004,.002),c,0,.045);
 for(const[x,z]of[[-.026,-.08],[.026,-.08],[-.03,.07],[.03,.07]])add(g,cyl(.003,.003,.034,8),a,x,.029,z);add(g,box(.045,.03,.1),b,0,.066,.01);add(g,box(.05,.006,.03),y,0,.082,.01);
 add(g,box(.028,.028,.026),b,0,.032,-.108,-.35);add(g,cyl(.009,.011,.014,16),M('#0b1020',{roughness:.05,metalness:.6}),0,.037,-.124,H2-.35);add(g,cyl(.0025,.0025,.09,6),b,0,.075,.105,.5);add(g,cyl(.009,.009,.012,12),y,0,.115,.127,.5);
 for(const[x,z,d]of[[-.145,-.153,1],[.145,-.153,-1],[-.145,.153,-1],[.145,.153,1]]){add(g,cyl(.014,.014,.018,18),a,x,.013,z);add(g,cyl(.0145,.0145,.004,18),y,x,.02,z);const p=new T.Group();p.position.set(x,.027,z);for(let i=0;i<3;i++){const h=new T.Group();h.rotation.y=i*2.094;add(h,box(.06,.0015,.011),M('#3a3f45',{transparent:true,opacity:.75}),.033,0,0,.25);p.add(h)}add(p,new T.CircleGeometry(.064,28).rotateX(-H2),new T.MeshBasicMaterial({color:'#aab',transparent:true,opacity:.13,side:T.DoubleSide,depthWrite:false})).castShadow=false;p.d=d*70;p.ax='y';spin.push(p);g.add(p)}}
const shahed=(id,L,sp,jet,colr)=>{const g=model[id]=new T.Group(),w=M(colr,{roughness:.7,metalness:.05}),d=M('#2b2e31',{roughness:.7}),e=M('#7d8286',{metalness:.85,roughness:.3}),l=M('#9fa29d',{roughness:.7,metalness:.05});
 add(g,plate([[0,-1.55],[.16,-1.3],[1.25,.95],[1.25,1.3],[.3,1.3],[.3,1.42],[-.3,1.42],[-.3,1.3],[-1.250,1.3],[-1.250,.95],[-.16,-1.3]],.07,.035),w);
 lathe([[0,-1.85],[.05,-1.82],[.12,-1.7],[.18,-1.45],[.215,-1.1],[.22,-.3],[.21,.7],[.17,1.3],[.13,1.42],[0,1.42]],w,g);for(const z of[-1.1,-.2,.7])add(g,new T.TorusGeometry(.217,.004,6,40),d,0,0,z);
 for(const q of[-1,1]){add(g,plate([[-.36,-.28],[.3,-.12],[.3,.16],[-.36,.16]],.03,.008),l,q*1.27,0,1.12,0,0,H2);add(g,box(.62,.012,.16),l,q*.78,.046,1.23);add(g,box(.62,.076,.006),d,q*.78,0,1.15)}
 if(jet){lathe([[.16,1.1],[.2,1.2],[.19,1.7],[.13,1.95],[.1,1.95],[.11,1.7],[0,1.6]],e,g).position.y=.1;add(g,box(.26,.13,.5),d,0,.25,.55,-.12);add(g,box(.2,.09,.02),M('#050607'),0,.26,.29);const f=flame(g,.09,.9,1.93,'#ff9a50');f.position.y=.1;(fire[id]=f)}else{
 add(g,cyl(.085,.085,.42,16),e,0,0,1.48,0,0,H2);for(const q of[-.25,-.21,.21,.25])add(g,cyl(.098,.098,.012,16),d,q,0,1.48,0,0,H2);add(g,cyl(.05,.07,.2,16),e,0,0,1.56,H2);
 const p=new T.Group();p.position.z=1.7;for(const q of[1,-1])add(p,box(.4,.055,.012),M('#5b3d22',{roughness:.6,metalness:0}),q*.23,0,0,q*.35);add(p,new T.ConeGeometry(.045,.12,16).rotateX(H2),e,0,0,.03);add(p,new T.CircleGeometry(.43,40),new T.MeshBasicMaterial({color:'#99a',transparent:true,opacity:.12,side:T.DoubleSide,depthWrite:false})).castShadow=false;p.d=60;p.ax='z';spin.push(p);g.add(p)}
 g.scale.set(sp/2.55,L/3.4,L/3.4)};
{const g=model.x101=new T.Group(),b=M('#a9b0b2',{roughness:.5}),d=M('#33383c'),e=M('#6d7478',{metalness:.9,roughness:.3});
 lathe([[0,-3.75],[.08,-3.72],[.2,-3.5],[.3,-3.1],[.355,-2.5],[.36,1.9],[.33,2.7],[.24,3.35],[.18,3.45],[0,3.4]],b,g);for(const z of[-2.5,-1.2,.4,1.9])add(g,new T.TorusGeometry(.36,.005,6,48),d,0,0,z);add(g,new T.SphereGeometry(.13,20,12),M('#10151c',{roughness:.05}),0,-.27,-3.05);
 for(const q of[-1,1])add(g,plate(q>0?[[.2,-.32],[1.75,.12],[1.75,.42],[.2,.22]]:[[-.2,-.32],[-.2,.22],[-1.750,.42],[-1.750,.12]],.045,.012),b,0,-.03,0);
 for(let i=0;i<3;i++){const h=new T.Group();h.rotation.z=[0,2.2,-2.2][i];add(h,plate([[0,-.28],[.62,.02],[.62,.24],[0,.24]],.03,.01),b,0,.24,3,0,0,H2);g.add(h)}
 add(g,cyl(.17,.17,1.25,24),b,0,-.52,2.15,H2);lathe([[.17,1.52],[.185,1.5],[.15,1.56],[0,1.8]],d,g).position.y=-.52;add(g,cyl(.1,.14,.2,20),e,0,-.52,2.85,H2);add(g,box(.09,.2,.7),b,0,-.37,2.15);const f=fire.x101=flame(g,.09,1.3,2.95,'#6aa0ff');f.position.y=-.52}
{const g=model.iskm=new T.Group(),b=M('#6f7a5c',{roughness:.6,metalness:.15}),d=M('#24282a'),e=M('#53585b',{metalness:.9,roughness:.35}),w=M('#d8d8d2');
 lathe([[0,-3.95],[.03,-3.9],[.1,-3.55],[.25,-2.7],[.38,-1.7],[.45,-.7],[.46,.2],[.46,3],[.43,3.35],[.36,3.4],[0,3.38]],b,g,48);lathe([[0,-3.96],[.035,-3.9],[.105,-3.53]],w,g);for(const z of[-1.7,-.6,.2,1.6,2.9])add(g,new T.TorusGeometry(z<-1?.383:.46,.006,6,56),d,0,0,z);
 for(let i=0;i<4;i++){const h=new T.Group();h.rotation.z=i*H2+Math.PI/4;add(h,plate([[.42,-.35],[.92,.2],[.92,.42],[.42,.42]],.045,.012),b,0,0,2.9);add(h,plate([[.3,0],[.52,0],[.52,.18],[.3,.18]],.03,.008),d,0,0,3.42);g.add(h)}add(g,cyl(.24,.36,.35,28),e,0,0,3.5,H2);fire.iskm=flame(g,.42,6.5,3.6)}
shahed('g1',2.6,2.2,0,'#d2d3cd');shahed('g2',3.5,2.5,0,'#c9cbc6');shahed('g3',3.5,3,1,'#34383b');shahed('g4',3.5,3,1,'#8b9296');model.g4.children[0].scale.x=.9;
// загальна ракета: корпус, крила, хвіст, двигун
const rocket=(id,L,D,o)=>{const g=model[id]=new T.Group(),b=M(o.c||'#a4abad',{roughness:.5}),d=M('#2c3134'),e=M('#6d7478',{metalness:.9,roughness:.3}),r=D/2,h=L/2,nl=o.nose*D;let y=0;
 const P=o.intake?[[r*.62,-h+nl*.1],[r*.7,-h],[r*.97,-h+nl],[r,-h+nl*1.2]]:[...Array(12)].map((_,i)=>[r*(o.cone?Math.pow(i/11,.92):Math.sin(i/11*H2)),-h+nl*i/11]);P.push([r,h-D*.7],[r*(o.tailr||.86),h],[0,h]);lathe(P,b,g,44);if(o.square){g.children[0].scale.set(1.05,.82,1);add(g,box(D*.98,D*.5,L*.62),b,0,-D*.12,L*.06)}
 if(o.intake){add(g,new T.ConeGeometry(r*.5,nl*1.300,28).rotateX(-H2),d,0,0,-h+nl*.22);add(g,new T.CircleGeometry(r*.66,28).rotateY(Math.PI),M('#050607'),0,0,-h+nl*.3)}
 if(o.tip)lathe([[0,-h-.004],...P.slice(1,4).map(p=>[p[0]*1.02+.002,p[1]])],M(o.tip),g);for(const z of[-.24,.04,.3])add(g,new T.TorusGeometry(r,.005,6,48),d,0,0,L*z).scale.set(o.square?1.05:1,o.square?.82:1,1);
 if(o.wing){const[z,sp,ch,sw,wy=0]=o.wing;for(const q of[-1,1])add(g,plate(q>0?[[r*.6,-ch/2],[sp/2,-ch/2+sw],[sp/2,ch*.15+sw],[r*.6,ch/2]]:[[-r*.6,-ch/2],[-r*.6,ch/2],[-sp/2,ch*.15+sw],[-sp/2,-ch/2+sw]],.04,.012),b,0,wy,z)}
 if(o.tail){const[n,sp,ch,rot]=o.tail;for(let i=0;i<n;i++){const t=new T.Group();t.rotation.z=rot+i*2*Math.PI/n;add(t,plate([[r*.8,-ch/2],[sp/2,ch*.05],[sp/2,ch/2],[r*.8,ch/2]],.035,.01),o.dark?d:b,0,0,h-ch*.55);g.add(t)}}
 if(o.eng){y=o.eng*r*1.55;const l=L*.2,z=h-l*.75;add(g,cyl(D*.24,D*.24,l,22),b,0,y,z,H2);add(g,cyl(D*.17,D*.17,.02,22),M('#050607'),0,y,z-l/2-.012,H2);add(g,box(D*.12,r*.6,l*.6),b,0,o.eng*r*1.100,z);add(g,cyl(D*.13,D*.2,l*.2,20),e,0,y,z+l*.58,H2)}else add(g,cyl(r*.5,r*.72,D*.35,26),e,0,0,h+D*.12,H2);
 const f=fire[id]=flame(g,o.eng?D*.15:r*(o.jet?.5:.85),o.fl||L*.22,h+(o.eng?L*.02:D*.28),o.fc||'#ffb050');f.position.y=y};
rocket('g5',6,.62,{nose:1.3,wing:[.2,5.5,.95,.55,.1],tail:[3,1.900,.75,H2],eng:1,c:'#767f80',fc:'#ff9a50',fl:.9});
rocket('ban',5,.35,{nose:1.200,wing:[.1,2.2,.42,.12],tail:[4,1,.4,Math.PI/4],eng:1,c:'#b9bdb8',fl:.7});
rocket('x555',6,.514,{nose:.8,wing:[-.1,3.1,.46,.18],tail:[3,1.5,.55,H2],eng:-1,c:'#c2c6c4',fc:'#6aa0ff',fl:.9});
rocket('kal',6.2,.533,{nose:.95,wing:[.2,3.1,.42,.05],tail:[4,1.4,.42,Math.PI/4],c:'#d3d5cf',tip:'#8b3a2c',jet:1,fc:'#6aa0ff',fl:1});
rocket('iskk',7,.514,{nose:.8,wing:[.3,2.8,.42,.05],tail:[4,1.3,.45,Math.PI/4],c:'#6e795b',jet:1,fc:'#6aa0ff',fl:1});
rocket('x59',5.7,.38,{nose:1.200,wing:[1,1.300,1.05,.45],tail:[4,.95,.4,0],eng:-1,c:'#cfd2cd',tip:'#22282c',fl:.8});
rocket('x69',4.2,.44,{nose:1.200,square:1,wing:[.1,2.5,.42,.2],tail:[4,1.2,.42,Math.PI/4],c:'#8f979b',jet:1,fc:'#6aa0ff',fl:.7});
rocket('x35',3.9,.42,{nose:1.100,wing:[.3,1.300,.62,.25],tail:[4,.95,.35,Math.PI/4],c:'#d9dbd6',tip:'#e6d9b8',jet:1,fl:.7});add(model.x35,box(.2,.16,.8),M('#c9ccc6'),0,-.26,.3);
rocket('oniks',8.6,.67,{nose:1.1,intake:1,wing:[1.4,1.700,1.5,1],tail:[4,1.35,.7,Math.PI/4],c:'#8d9698',fl:4});
rocket('x22',11.6,.92,{nose:2.8,cone:1,wing:[1.2,3,4,2.6],tail:[4,2.5,1.500,0],c:'#d6d8d3',tip:'#2b2f33',fl:6});
rocket('zir',9,.6,{nose:2.6,cone:1,wing:[2,1.100,1.6,.9],tail:[4,1.300,.8,Math.PI/4],c:'#5a6266',dark:1,fl:5});add(model.zir,box(.42,.3,3.2),M('#4c5357'),0,-.36,.6);
rocket('toch',6.4,.65,{nose:2.6,cone:1,wing:[.9,1.400,.9,.5],tail:[4,1.400,.6,0],c:'#5f6b4b',dark:1,fl:5});
rocket('s300',7.5,.515,{nose:2.8,cone:1,tail:[4,1.15,.55,Math.PI/4],c:'#d5d7d2',tip:'#c9b98c',fl:5});
rocket('kn23',7.5,.95,{nose:2.900,cone:1,tail:[4,1.700,.75,Math.PI/4],c:'#7a8073',dark:1,tip:'#1f2325',fl:6.5});
rocket('kinz',7.7,.95,{nose:3,cone:1,tail:[4,1.700,.8,Math.PI/4],c:'#e2e4e0',tip:'#33383b',fl:6,tailr:.7});
rocket('ore',15,1.900,{nose:1.8,cone:1,c:'#58634a',tip:'#23272a',fl:12});for(const z of[-1.500,3.4])add(model.ore,cyl(.96,.96,.25,44),M('#2c3134'),0,0,z,H2);
const wear=k=>{for(const m in model)model[m].visible=m===k};
const craft=new T.Group();craft.rotation.order='YXZ';for(const k in model)craft.add(model[k]);sc.add(craft);
const nav=[['#ff3020',-1],['#30ff60',1]].map(([c,q])=>{const e=new T.Sprite(new T.SpriteMaterial({map:puff,color:c,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));e.q=q;craft.add(e);return e});

// ---------- дим і вогонь
const FX=(max,bl)=>{const g=new T.BufferGeometry(),P=new Float32Array(max*3),C=new Float32Array(max*4),Z=new Float32Array(max);g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('c4',new T.BufferAttribute(C,4));g.setAttribute('sz',new T.BufferAttribute(Z,1));
 const m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:bl?T.AdditiveBlending:T.NormalBlending,uniforms:{t:{value:puffR},h:{value:800}},vertexShader:'attribute vec4 c4;attribute float sz;varying vec4 v;uniform float h;void main(){v=c4;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=clamp(sz*h*projectionMatrix[1][1]/max(-p.z,.1),1.,480.);}',fragmentShader:'uniform sampler2D t;varying vec4 v;void main(){float a=texture2D(t,gl_PointCoord).a*v.a;if(a<.004)discard;gl_FragColor=vec4(v.rgb,a);}'});
 const e=new T.Points(g,m);e.frustumCulled=false;sc.add(e);let L=[];return{m,add(o){if(L.length>=max)L.shift();L.push({t:0,...o})},clear(){L=[]},step(dt){let n=0;L=L.filter(p=>(p.t+=dt)<p.life);for(const p of L){p.x+=p.vx*dt;p.y=Math.max(.3,p.y+p.vy*dt);p.z+=p.vz*dt;const d=Math.exp(-dt*(p.drag||0));p.vx*=d;p.vz*=d;p.vy=p.vy*d-(p.g||0)*dt;const k=p.t/p.life;P[n*3]=p.x-O.x;P[n*3+1]=p.y;P[n*3+2]=p.z-O.z;Z[n]=mix(p.s0,p.s1,Math.sqrt(k));C.set([...p.c,p.a*Math.min(1,p.t*8+.2)*(1-k)],n*4);n++}g.setDrawRange(0,n);for(const a in g.attributes)g.attributes[a].needsUpdate=true}}};
const puffR=cvs(128,(g,s)=>{for(let i=0;i<34;i++){const a=Math.random()*7,r=Math.random()*28,x=s/2+Math.cos(a)*r,y=s/2+Math.sin(a)*r,q=14+Math.random()*20,k=g.createRadialGradient(x,y,0,x,y,q);k.addColorStop(0,'rgba(255,255,255,.3)');k.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=k;g.fillRect(0,0,s,s)}});
const smoke=FX(1300,false),hot=FX(500,true),rn=(a=1)=>(Math.random()*2-1)*a;let fires=[];
const blast=(x,y,z,p)=>{for(let i=0;i<70;i++){const a=Math.random()*7,e=Math.random(),v=p*(3+Math.random()*7);hot.add({x:x+rn(p),y:y+Math.random()*p,z:z+rn(p),vx:Math.cos(a)*v*e,vy:v*(1-e*.6),vz:Math.sin(a)*v*e,drag:2.5,s0:p*1.500,s1:p*5,life:.6+Math.random()*.9,c:Math.random()>.5?[1,.62,.2]:[1,.35,.08],a:.9})}
 for(let i=0;i<90;i++){const a=Math.random()*7,v=p*(5+Math.random()*13);hot.add({x,y:y+1,z,vx:Math.cos(a)*v,vy:v*(.4+Math.random()),vz:Math.sin(a)*v,g:9.8,drag:.15,s0:.25+p*.05,s1:.1,life:1+Math.random()*2.5,c:[1,.7,.3],a:1})}
 for(let i=0;i<150;i++){const a=Math.random()*7,v=p*(1+Math.random()*5),k=.10+Math.random()*.13,up=i<70;smoke.add({x:x+rn(p),y:y+Math.random()*p*2,z:z+rn(p),vx:Math.cos(a)*v*(up?.4:1.500),vy:up?p*(1+Math.random()*3):p*.4,vz:Math.sin(a)*v*(up?.4:1.500),drag:.9,s0:p*2,s1:p*(up?9:7),life:7+Math.random()*13,c:[k*1.1,k,k*.9],a:.75})}
 fires.push({x,y,z,p,t:0});if(fires.length>4)fires.shift();boom.position.set(x-O.x,y+p*3,z-O.z);boom.intensity=2+p*.35;boom.distance=60+p*70;shake=Math.max(shake,p*.35);crater(x,z,y,p);mark(x,z,p)};
const crG=new T.CircleGeometry(1,32).rotateX(-H2),craters=[],crT=cvs(128,(g,s)=>{const q=g.createRadialGradient(s/2,s/2,4,s/2,s/2,s/2);q.addColorStop(0,'rgba(12,10,8,.95)');q.addColorStop(.45,'rgba(35,28,20,.8)');q.addColorStop(1,'rgba(40,32,24,0)');g.fillStyle=q;g.fillRect(0,0,s,s)});
const crater=(x,z,y,p)=>{if(y>3)return;const m=new T.Mesh(crG,new T.MeshBasicMaterial({map:crT,transparent:true,depthWrite:false}));m.renderOrder=-5;m.scale.setScalar(p*3);m.w=[x,z];layer.add(m);craters.push(m);if(craters.length>12)layer.remove(craters.shift());m.position.set(x-O.x,.25,z-O.z)};

// ---------- звук
let ac=null,mast,sir,sirG,eng,mute=false,nb;const audio=()=>{if(ac){ac.resume();return}ac=new(window.AudioContext||window.webkitAudioContext)();mast=ac.createGain();mast.connect(ac.destination);ac.resume();
  nb=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);const d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  sirG=ac.createGain();sirG.gain.value=0;const lp=ac.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1700;sirG.connect(lp).connect(mast);sir=[1,1.335].map(k=>{const o=ac.createOscillator(),g=ac.createGain();o.type='sawtooth';g.gain.value=.5;o.k=k;o.frequency.value=150*k;o.connect(g).connect(sirG);o.start();return o});
  const n=ac.createBufferSource(),f=ac.createBiquadFilter(),ng=ac.createGain(),o=ac.createOscillator(),o2=ac.createOscillator(),og=ac.createGain(),g=ac.createGain();n.buffer=nb;n.loop=true;f.type='bandpass';n.connect(f).connect(ng).connect(g);o.type=o2.type='sawtooth';const l2=ac.createBiquadFilter();l2.type='lowpass';l2.frequency.value=1400;o.connect(og);o2.connect(og);og.connect(l2).connect(g);g.gain.value=0;g.connect(mast);n.start();o.start();o2.start();eng={f,ng,o,o2,og,g}};
const bang=(p,d)=>{if(!ac)return;const t=ac.currentTime+Math.min(d/340,4),n=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain(),l=1.500+p*.35;n.buffer=nb;n.loop=true;f.type='lowpass';f.frequency.setValueAtTime(1800,t);f.frequency.exponentialRampToValueAtTime(60,t+l);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.9,t+.01);g.gain.exponentialRampToValueAtTime(.001,t+l);n.connect(f).connect(g).connect(mast);n.start(t);n.stop(t+l)};
let sirT=0,sirOn=0;const sound=dt=>{if(!ac)return;const t=ac.currentTime,S=(p,v,k=.12)=>p.setTargetAtTime(v,t,k);S(mast.gain,mute||!run?0:.8,.05);
  sirT+=dt;const w=.5-.5*Math.cos(sirT*2*Math.PI/7);for(const o of sir)S(o.frequency,(210+230*w)*o.k,.15);S(sirG.gain,sirOn*.22,.7);
  const live=state==='fly',b=boost?1.25:1;S(eng.g.gain,live?1:0,.08);if(!live)return;const k=s.kind;
  if(k==='fpv'){S(eng.o.frequency,190*b+Math.abs(jx)*30);S(eng.o2.frequency,203*b);S(eng.og.gain,.05);S(eng.f.frequency,1500);S(eng.ng.gain,.05)}
  else if(k==='wing'&&!KIND[s.id].jet){S(eng.o.frequency,72*b);S(eng.o2.frequency,109*b);S(eng.og.gain,.13);S(eng.f.frequency,420);S(eng.ng.gain,.09)}
  else if(k!=='bal'){S(eng.o.frequency,880*b);S(eng.o2.frequency,1320*b);S(eng.og.gain,.012);S(eng.f.frequency,700);S(eng.ng.gain,.3)}
  else{const q=s.t<s.tb;S(eng.og.gain,0);S(eng.f.frequency,q?180:500);S(eng.ng.gain,q?.9:cl(1-s.y/12e3,.02,1)*.5)}};

// ---------- тривога по районах, як у житті: дрони дають жовтий рівень, ракети й балістика червоний
const units=G.units.map((u,i)=>{let x=0,y=0,b=[1e9,1e9,-1e9,-1e9];for(const m of u[3].matchAll(/M(-?\d+) (-?\d+)l([^z]*)/g)){x=+m[1];y=+m[2];const n=[0,0,...(m[3].match(/-?\d+/g)||[]).map(Number)];for(let k=0;k+1<n.length;k+=2){x+=n[k];y+=n[k+1];b=[Math.min(b[0],x),Math.min(b[1],y),Math.max(b[2],x),Math.max(b[3],y)]}}return{i,n:u[1],ob:u[2],p:new Path2D(u[3]),b,x:u[4]*U,z:u[5]*U,lv:'',till:0}}),obl=G.obl.map(o=>({n:o[1],p:new Path2D(o[2])})),on=new Map(G.obl.map(o=>[o[0],o[1]]));
const pc=document.createElement('canvas').getContext('2d'),unitAt=(x,z)=>{x/=U;z/=U;return units.find(u=>x>=u.b[0]&&x<=u.b[2]&&z>=u.b[1]&&z<=u.b[3]&&pc.isPointInPath(u.p,x,z))};
let simT=0,here=null,alarm='';
const alarms=()=>{here=unitAt(s.x,s.z);if(state==='fly'){const P=[],lv=s.kind==='bal'||s.kind==='cruise'?'red':'yellow',ring=(x,z,r)=>{P.push([x,z]);for(let a=0;a<12;a++)P.push([x+Math.cos(a*.5236)*r,z+Math.sin(a*.5236)*r])};
    if(s.kind==='bal'){if(s.t>4)ring(s.B[0],s.B[1],22e3)}
    else{const Q=KIND[s.id],r=Q.f==='fpv'?4e3:Q.f==='wing'?16e3:3e4,f=Q.f==='fpv'?0:cl(Q.v*480,3e4,3e5);ring(s.x,s.z,r);for(let q=r;q<=f;q+=12e3)P.push([s.x+Math.sin(s.yaw)*q,s.z-Math.cos(s.yaw)*q])}
    for(const p of P){const u=unitAt(...p);if(!u)continue;if(!u.lv||u.lv!==lv){u.lv=lv;u.since=simT}u.till=simT+45}}
  for(const u of units)if(u.lv&&simT>u.till)u.lv='';
  // сирену чути там, де зараз камера: у районі з тривогою біля міста, перші дві хвилини
  const c=near.c.reduce((m,c)=>Math.min(m,away(c.bb,s.x,s.z)),1e9),old=alarm;alarm=here?.lv||'';sirOn=alarm&&simT-here.since<120&&s.y<4e3?cl(1-c/8e3,0,1)*cl(1-s.y/5e3,.15,1):0;
  if(alarm!==old){const a=$('al');a.hidden=!alarm;a.className=alarm;a.textContent=alarm==='red'?'Тривога! Ракетна небезпека':alarm?'Тривога! Загроза дронів':'';if(!alarm&&old)say('Відбій тривоги')}};

// ---------- політ
const s={kind:'wing',id:'g3',x:0,y:100,z:0,yaw:0,pitch:0,roll:0,v:20,goal:null,t:0};let state='menu',run=false,jx=0,jy=0,boost=false,nose=false,mode=0,spot=null,warp=1,shake=0,trail=[],hintT=0,dead=0,vel=new T.Vector3();const key=new Set();
const say=(t,n=4)=>{$('hint').textContent=t;hintT=n};
const rebase=()=>{const ox=Math.round(s.x/100)*100,oz=Math.round(s.z/100)*100;O.x=ox;O.z=oz;off.value.set(((ox%19200)+19200)%19200,((oz%19200)+19200)%19200,((ox%54168)+54168)%54168,((oz%54168)+54168)%54168);for(const m of craters)m.position.set(m.w[0]-ox,.25,m.w[1]-oz);dirty=true};
const launch=(k,a,b)=>{const q=KIND[k];Object.assign(s,{kind:q.f,id:k,x:a.x,z:a.z,t:0,pitch:0,roll:0,goal:b?[b.x,b.z,b.n]:null,ox:0,oz:0,dive:false});wear(k);trail=[];hits.length=0;for(const m of craters.splice(0))layer.remove(m);smoke.clear();hot.clear();fires=[];
  k=q.f;const yaw=b?Math.atan2(b.x-a.x,-(b.z-a.z)):0;s.yaw=yaw;for(const u of units)u.lv='';simT=0;alarm='';$('al').hidden=true;
  if(k==='bal'){let dx=b.x-a.x,dz=b.z-a.z,D=Math.hypot(dx,dz)||1,c=Math.min(D,q.max*1e3)/D;s.A=[a.x,a.z];s.B=[a.x+dx*c,a.z+dz*c];s.D=D*c;s.y0=q.air||4;s.H=cl(s.D*q.h,9e3,q.cap);s.tb=q.air?12:24;s.T=s.D/q.avg+s.tb/2+8;s.y=s.y0;s.pitch=q.air?.3:H2;s.goal=[s.B[0],s.B[1],c===1?b.n:'точка, далі не долітає'];s.v=0}
  else{ // починаємо за кілометр від центру, обличчям до міста або до цілі
    s.y=q.start;s.v=q.v;if(!b){s.z+=k==='cruise'?6e3:k==='wing'?2500:700}}
  state='fly';root.classList.remove('end');show('ag',false);spot=null;show('pn',false);show('bm',false);dead=0;rebase();while(lay(400));build();snap=true;alarms();say(k==='bal'?'Старт. На спуску можна підправити політ джойстиком.':b?'Летить саме. Джойстик вмикає ручне керування.':'Джойстик угору піднімає, вниз опускає.',6)};
const crash=(x,y,z)=>{root.classList.add('end');setTimeout(()=>show('ag',state==='dead'),1200);const p=KIND[s.id].size;state='dead';dead=0;s.hit=[x,y,z];blast(x,Math.max(y,.5),z,p);bang(p,60);setWarp(1);say('',.1);craft.visible=false;pend=[];for(let i=1;i<(KIND[s.id].mirv||0);i++)pend.push([.35*i,x+rn(230),z+rn(230),p])};
const balAt=t=>{const T0=s.T,q=t<s.tb?t*t/(2*s.tb):t-s.tb/2,k=cl(q/(T0-s.tb/2),0,1),h=Math.pow(k,1.25);return[mix(s.A[0],s.B[0],h),s.y0*(1-k)+4*s.H*k*(1-k),mix(s.A[1],s.B[1],h),k]};
const K=(...a)=>a.some(k=>key.has(k))?1:0,p0=new T.Vector3();
const step=dt=>{const q=KIND[s.id],ix=cl(jx+K('ArrowRight','KeyD')-K('ArrowLeft','KeyA'),-1,1),iy=cl(-jy+K('ArrowUp','KeyW')-K('ArrowDown','KeyS'),-1,1),b=boost||K('ShiftLeft','ShiftRight');s.t+=dt;simT+=dt;p0.set(s.x,s.y,s.z);
  if(s.kind==='bal'){const[x,y,z,k]=balAt(s.t);if(k>.55){s.ox=(s.ox||0)+(Math.cos(s.yaw)*ix-Math.sin(s.yaw)*-iy)*130*dt;s.oz=(s.oz||0)+(Math.sin(s.yaw)*ix-Math.cos(s.yaw)*iy)*130*dt}
    s.x=x+s.ox;s.y=y;s.z=z+s.oz;vel.set(s.x-p0.x,s.y-p0.y,s.z-p0.z).divideScalar(dt);s.v=vel.length();if(s.v>1){s.pitch=Math.asin(cl(vel.y/s.v,-1,1))}s.roll+=dt*.15;if(k>=1||s.y<=4&&k>.5)return crash(s.x,0,s.z)}
  else{let tx=ix,want=iy*q.climb;if(Math.abs(ix)+Math.abs(iy)>.12)s.goal=null;
    if(s.goal){const dx=s.goal[0]-s.x,dz=s.goal[1]-s.z,d=Math.hypot(dx,dz);if(warp>5&&d<s.v*60)setWarp(5);if(warp>1&&d<s.v*18)setWarp(1);tx=cl(wrap(Math.atan2(dx,-dz)-s.yaw)*2.5,-1,1);want=cl((q.alt+(q.f==='cruise'&&!q.hi&&near.c.some(c=>c.ar>45&&away(c.bb,s.x,s.z)<3e3)?90:0)-s.y)/(s.v*2.5),-q.climb*.7,q.climb*.7);if(q.hi){if(d<Math.max(q.alt*1.5,6e3)||s.dive){s.dive=true;want=-Math.atan2(s.y,Math.max(d,1));tx=cl(tx*3,-1,1)}}else if(d<Math.max(150,s.v*4)){s.goal=null;say('Прилетіли. Далі керуй сам.');setWarp(1)}}
    if(s.x<2e3||s.z<2e3||s.x>MW-2e3||s.z>MH-2e3){s.goal=null;tx=cl(wrap(Math.atan2(MW/2-s.x,-(MH/2-s.z))-s.yaw)*2,-1,1)}
    const top=q.top;if(s.y>top)want=Math.min(want,-.05);
    s.roll+=(tx*(q.f==='fpv'?.6:.95)-s.roll)*Math.min(1,dt*(q.f==='fpv'?6:2.2));s.yaw=wrap(s.yaw+s.roll/(q.f==='fpv'?.6:.95)*q.turn*dt);if(s.dive&&s.goal){s.yaw=wrap(s.yaw+wrap(Math.atan2(s.goal[0]-s.x,-(s.goal[1]-s.z))-s.yaw)*Math.min(1,dt*2))}s.pitch+=(want-s.pitch)*Math.min(1,dt*(q.f==='fpv'?5:1.800));
    s.v+=((b?q.vb:q.v)-Math.sin(s.pitch)*q.v*.25-s.v)*Math.min(1,dt*(q.f==='fpv'?1.500:.5));const c=Math.cos(s.pitch)*s.v*dt;s.x+=Math.sin(s.yaw)*c;s.z-=Math.cos(s.yaw)*c;s.y+=Math.sin(s.pitch)*s.v*dt;vel.set(s.x-p0.x,s.y-p0.y,s.z-p0.z).divideScalar(dt);
    if(s.y<=q.r)return crash(s.x,0,s.z);if(s.y<200)for(const[x,z,C,S,w,h,l]of solid){if(s.y>h)continue;const a=s.x-x,b=s.z-z,u=a*C-b*S,v=a*S+b*C;if(Math.abs(u)<w+q.r&&Math.abs(v)<l+q.r)return crash(s.x,s.y,s.z)}}
  const l=trail[trail.length-1];if(!l||Math.hypot(s.x-l[0],s.z-l[1])>1500){trail.push([s.x,s.z]);if(trail.length>1200)trail=trail.filter((_,i)=>i%2)}
  // дим
  if(s.kind==='bal'&&s.t<s.tb&&s.y<3e4){const n=Math.min(6,Math.ceil(s.v*dt/6)+1);for(let i=0;i<n;i++){const k=i/n,g=.62+Math.random()*.2;smoke.add({x:mix(s.x,p0.x,k)+rn(.4),y:mix(s.y,p0.y,k)-3,z:mix(s.z,p0.z,k)+rn(.4),vx:rn(s.y<60?16:2),vy:s.y<60?2:-2,vz:rn(s.y<60?16:2),drag:.8,s0:2,s1:s.y<60?22:14,life:7+Math.random()*5,c:[g,g,g],a:.5})}}
  else if(q.hi&&s.y>6e3&&!s.dive){for(let i=0;i<3;i++)smoke.add({x:mix(s.x,p0.x,i/3),y:s.y,z:mix(s.z,p0.z,i/3),vx:rn(1),vy:0,vz:rn(1),drag:.5,s0:2,s1:16,life:5,c:[.92,.94,.97],a:.3})}
  else if(s.kind==='wing'&&!q.jet&&Math.random()<dt*14)smoke.add({x:s.x-Math.sin(s.yaw)*1.500,y:s.y,z:s.z+Math.cos(s.yaw)*1.500,vx:rn(.5),vy:.4,vz:rn(.5),drag:.5,s0:.25,s1:2,life:1.500,c:[.35,.35,.36],a:.16})};

// ---------- камера й кадр
let pend=[],baseF=60,snap=true;const hi=new T.Color(),cp=new T.Vector3(),ct=new T.Vector3(),want=new T.Vector3(),dir=new T.Vector3();
const view=dt=>{const q=KIND[s.id];if(Math.hypot(s.x-O.x,s.z-O.z)>2500){rebase();snap=snap||false}
  const X=s.x-O.x,Z=s.z-O.z;dir.set(Math.sin(s.yaw)*Math.cos(s.pitch),Math.sin(s.pitch),-Math.cos(s.yaw)*Math.cos(s.pitch));
  if(state==='fly'){craft.visible=!nose;craft.position.set(X,s.y,Z);craft.rotation.set(s.pitch-(s.kind==='fpv'?.25:0),-s.yaw,-s.roll);let up=q.cam[1],d=q.cam[0];if(s.kind==='bal'&&!q.air&&s.t<7){want.set(X+34,7,Z+38);cam.position.copy(want);cam.up.set(0,1,0);cam.lookAt(X,s.y,Z);snap=true}
    else if(mode===3){const g=spot&&Math.hypot(s.x-spot[0],s.z-spot[2]),f=(s.x-(spot?.[0]||0))*Math.sin(s.yaw)-(s.z-(spot?.[2]||0))*Math.cos(s.yaw);
      if(!spot||s.kind!=='bal'&&f>0&&g>Math.max(220,s.v*3)||g>9e4){const e=s.kind==='bal',a=e?0:cl(s.v*4,120,2600),w=e?420:cl(s.y*.35,28,400),x=(e?s.B[0]:s.x)+Math.sin(s.yaw)*a+Math.cos(s.yaw)*w,z=(e?s.B[1]:s.z)-Math.cos(s.yaw)*a+Math.sin(s.yaw)*w;let y=e?70:cl(s.y*.3,3,60);for(const b of solid){const A=x-b[0],C=z-b[1];if(Math.abs(A*b[2]-C*b[3])<b[4]+4&&Math.abs(A*b[3]+C*b[2])<b[6]+4)y=Math.max(y,b[5]+3)}spot=[x,y,z]}
      cam.position.set(spot[0]-O.x,spot[1],spot[2]-O.z);cam.up.set(0,1,0);cam.lookAt(X,s.y,Z);snap=true}
    else if(mode===2){const a=s.yaw+1.35+Math.sin(time.value*.12)*.5,r=d*1.15;cam.position.set(X+Math.sin(a)*r,Math.max(.6,s.y+up*.7),Z-Math.cos(a)*r);cam.up.set(0,1,0);cam.lookAt(X,s.y,Z);snap=true}
    else if(nose){cam.position.set(X,s.y+q.r*.3,Z).addScaledVector(dir,q.cam[0]*.24);cam.up.set(Math.cos(s.yaw)*Math.sin(s.roll)*.8,1,Math.sin(s.yaw)*Math.sin(s.roll)*.8);if(Math.abs(dir.y)>.95)cam.up.set(Math.sin(s.yaw),0,-Math.cos(s.yaw)).multiplyScalar(-Math.sign(dir.y));cam.lookAt(ct.copy(cam.position).addScaledVector(dir,50));snap=true}
    else{want.set(-dir.x*d,-dir.y*d+up,-dir.z*d);if(Math.abs(dir.y)>.9){want.x-=Math.sin(s.yaw)*up;want.z+=Math.cos(s.yaw)*up}if(snap)cp.copy(want);else cp.lerp(want,1-Math.exp(-dt*4));snap=false;cam.position.set(X+cp.x,Math.max(.6,s.y+cp.y),Z+cp.z);cam.up.set(0,1,0);cam.lookAt(ct.set(X,s.y+up*.3,Z).addScaledVector(dir,d*.6))}}
  else if(state==='dead'){const[x,y,z]=s.hit,p=q.size,a=dead*.12+s.yaw+2.6,r=34+p*13;cam.position.set(x-O.x+Math.sin(a)*r,y+26+p*8,z-O.z-Math.cos(a)*r);for(let i=0;i<4;i++)for(const b of solid){const A=cam.position.x+O.x-b[0],C=cam.position.z+O.z-b[1];if(Math.abs(A*b[2]-C*b[3])<b[4]+3&&Math.abs(A*b[3]+C*b[2])<b[6]+3&&cam.position.y<b[5]+3)cam.position.y=b[5]+4}cam.up.set(0,1,0);cam.lookAt(x-O.x,y+p*3,z-O.z);snap=true}
  if(shake>.01){cam.position.x+=rn(shake);cam.position.y+=rn(shake);cam.position.z+=rn(shake);shake*=Math.exp(-dt*3)}
  const alt=cam.position.y,cl0=nose?1:state==='fly'?q.cam[0]*.12:1;{const g=mode===3&&state==='fly'?cam.position.distanceTo(craft.position):0,w=g?cl(Math.atan(q.L*9/g)*114.6,9,baseF):baseF+(boost&&state==='fly'?8:0);cam.fov=g?w:mix(Math.max(cam.fov,baseF-20),w,1-Math.exp(-dt*4))}cam.near=state==='fly'&&mode!==3?Math.max(cl0,Math.min(alt*.004,q.cam[0]*.3)):Math.max(cl0,alt*.004);cam.far=6e4+alt*14;cam.updateProjectionMatrix();sc.fog.near=2500+alt*3;sc.fog.far=26e3+alt*13;
  const sp=cl((alt-9e3)/26e3,0,1),nt=night.value;sky.material.uniforms.a.value=sp;const F0=mix(.60,.022,nt),F1=mix(.71,.03,nt),F2=mix(.79,.05,nt);sc.fog.color.setRGB(F0,F1,F2).lerp(hi.setRGB(.32*(1-nt),.45*(1-nt),.62*(1-nt)),sp*.6);
  ground.position.set(X,0,Z);const L=state==='dead'?60+q.size*18:s.kind==='fpv'&&s.y<150?90:cl(60+s.y*1.300,120,420),c=sun.shadow.camera;if(Math.abs(c.right-L)>L*.15){c.left=c.bottom=-L;c.right=c.top=L;c.near=1;c.far=L*8;c.updateProjectionMatrix()}
  const fx=state==='dead'?s.hit[0]-O.x:X+dir.x*L*.5,fz=state==='dead'?s.hit[2]-O.z:Z+dir.z*L*.5;sun.target.position.set(fx,Math.min(s.y,L)*.4,fz);sun.position.copy(sun.target.position).addScaledVector(sd,L*4);
  for(const e of clouds){const w=(v,o)=>((v-o+2e4)%4e4+4e4)%4e4-2e4;e.position.set(w(e.p[0],s.x)+X,e.p[1],w(e.p[2],s.z)+Z);const d=e.position.distanceTo(cam.position);e.visible=d>350&&d<2e4}
  for(const p of spin)p.rotation[p.ax]+=p.d*dt;for(const k in fire)fire[k].scale.z=(s.kind==='bal'&&s.t>s.tb?0.001:1)*(.8+Math.random()*.35)*(boost?1.4:1);nav.forEach(n=>{n.visible=s.kind==='fpv';n.position.set(n.q*.17,.05,0);n.scale.setScalar(.17*(night.value?.9:.35)*(simT%1<.55?1:.2))});
  boom.intensity*=Math.exp(-dt*3.5);for(const f of fires){f.t+=dt;if(f.t<45&&Math.random()<dt*16){const k=.09+Math.random()*.08;smoke.add({x:f.x+rn(f.p*.6),y:f.y+1,z:f.z+rn(f.p*.6),vx:2+rn(1),vy:f.p*.7+2,vz:rn(1),drag:.05,s0:f.p*1.200,s1:f.p*7,life:14,c:[k,k,k],a:.5});hot.add({x:f.x+rn(f.p*.7),y:f.y+.5,z:f.z+rn(f.p*.7),vx:rn(1),vy:f.p*.8,vz:rn(1),s0:f.p*1.100,s1:f.p*.3,life:.8,c:[1,.45,.1],a:.7})}}
  cars();smoke.step(dt);hot.step(dt);time.value+=dt;hgt.value=cam.position.y;R.render(sc,cam)};

// ---------- карти
let bg={},pick=null;const mini=$('mini'),bc=$('bc'),paint=(cv,w)=>{const p=Math.min(devicePixelRatio,2),h=w*G.h/G.w;cv.width=w*p;cv.height=h*p;cv.style.width=w+'px';cv.style.height=h+'px'};
const country=(cv,big)=>{const c=cv.getContext('2d'),k=cv.width/G.w,p=cv.width/parseFloat(cv.style.width);c.setTransform(1,0,0,1,0,0);c.fillStyle='#151a20';c.fillRect(0,0,cv.width,cv.height);c.save();c.scale(k,k);for(const u of units){c.fillStyle=u.lv==='red'?'#7a2f2a':u.lv?'#c5a23a':'#3b414d';c.fill(u.p);c.lineWidth=.5*p/k;c.strokeStyle='#262b34';c.stroke(u.p)}c.lineWidth=1.200*p/k;c.strokeStyle='#14181e';for(const o of obl)c.stroke(o.p);c.restore();
  const X=v=>v/U*k;c.lineWidth=2*p;c.strokeStyle='#7fd0ff';c.beginPath();trail.forEach((t,i)=>i?c.lineTo(X(t[0]),X(t[1])):c.moveTo(X(t[0]),X(t[1])));c.lineTo(X(s.x),X(s.z));c.stroke();
  if(s.goal){c.setLineDash([4*p,4*p]);c.strokeStyle='#fff';c.beginPath();c.moveTo(X(s.x),X(s.z));c.lineTo(X(s.goal[0]),X(s.goal[1]));c.stroke();c.setLineDash([])}
  if(big){c.font=`600 ${11*p}px system-ui`;c.textAlign='center';for(const q of cities)if(q.cap){c.fillStyle='#fff';c.beginPath();c.arc(X(q.x),X(q.z),2*p,0,7);c.fill();c.fillText(q.n,X(q.x),X(q.z)-5*p)}if(pick){c.strokeStyle='#f7d047';c.lineWidth=3*p;c.beginPath();c.arc(X(pick.x),X(pick.z),9*p,0,7);c.stroke()}}
  c.save();c.translate(X(s.x),X(s.z));c.rotate(s.yaw);const a=(big?9:6)*p;c.fillStyle='#fff';c.strokeStyle='#000';c.lineWidth=p;c.beginPath();c.moveTo(0,-a);c.lineTo(a*.7,a*.8);c.lineTo(0,a*.35);c.lineTo(-a*.7,a*.8);c.closePath();c.fill();c.stroke();c.restore();c.font=`700 ${11*p}px system-ui`;c.textAlign='left';c.fillStyle='#fffc';c.fillText('ГРА',6*p,cv.height-6*p)};
mini.onclick=()=>{pick=null;$('bt').textContent='Торкнися карти';show('bm',true);paint(bc,Math.min(root.clientWidth-24,(root.clientHeight-230)*G.w/G.h));country(bc,true)};
bc.onclick=e=>{const r=bc.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*MW,z=(e.clientY-r.top)/r.height*MH,px=MW/r.width;let b=null,m=14*px;for(const c of cities){const d=Math.hypot(c.x-x,c.z-z)-(c.cap?6*px:0);if(d<m){m=d;b=c}}pick=b||{x:cl(x,3e3,MW-3e3),z:cl(z,3e3,MH-3e3),n:'точка на карті'};$('bt').textContent=pick.n+', '+Math.round(Math.hypot(pick.x-s.x,pick.z-s.z)/1e3)+' км звідси';country(bc,true)};
$('bx').onclick=()=>show('bm',false);$('bg').onclick=()=>{if(!pick)return;if(s.kind==='bal'||state!=='fly')go(s.id,from,pick);else{s.goal=[pick.x,pick.z,pick.n];say('Летить саме. Торкнися джойстика, щоб керувати.')}show('bm',false)};


// ---------- керування
const joy=$('joy'),kn=joy.firstChild;let jid=null;const jm=e=>{const r=joy.getBoundingClientRect();let x=(e.clientX-r.left)/r.width*2-1,y=(e.clientY-r.top)/r.height*2-1;const l=Math.max(1,Math.hypot(x,y));jx=x/l;jy=y/l;kn.style.transform=`translate(${jx*40}px,${jy*40}px)`};
joy.onpointerdown=e=>{jid=e.pointerId;joy.setPointerCapture(jid);jm(e)};joy.onpointermove=e=>{if(e.pointerId===jid)jm(e)};joy.onpointerup=joy.onpointercancel=()=>{jid=null;jx=jy=0;kn.style.transform=''};
const BB=$('boost');BB.onpointerdown=e=>{BB.setPointerCapture(e.pointerId);boost=true;BB.classList.add('on')};BB.onpointerup=BB.onpointercancel=()=>{boost=false;BB.classList.remove('on')};root.oncontextmenu=e=>e.preventDefault();
const setWarp=n=>{warp=n;$('tm').textContent='Час ×'+n};$('tm').onclick=()=>setWarp({1:5,5:20,20:60,60:1}[warp]);const VIEWS=['Ззаду','З носа','Збоку','З землі'],setCam=n=>{mode=n;nose=n===1;spot=null;snap=true;$('cam').textContent=VIEWS[n]};$('cam').onclick=()=>setCam((mode+1)%4);$('mn').onclick=()=>{if(state==='fly')state='pause';show('rs',state==='pause');show('pn',true)};$('rs').onclick=()=>{audio();state='fly';show('pn',false)};$('qt').onclick=()=>api.stop();
$('fm').onclick=()=>{mute=!mute;$('fm').style.opacity=mute?.45:1;$('fm').setAttribute('aria-label',mute?'Звук вимкнено':'Звук')};$('fx').onclick=()=>api.stop();
addEventListener('keydown',e=>{if(!run||e.target.matches?.('select,input'))return;if(e.code==='Escape')return api.stop();if(/^Arrow|^Key[WASD]$|^Shift/.test(e.code)){key.add(e.code);e.preventDefault()}else if(e.code==='KeyC')$('cam').click();else if(e.code==='KeyT')$('tm').click()});addEventListener('keyup',e=>key.delete(e.code));addEventListener('blur',()=>key.clear());
const LON=G.proj.lon,mer=l=>Math.log(Math.tan(Math.PI/4+l*Math.PI/360))*180/Math.PI,geo=(n,lo,la)=>({n,x:(lo-LON)*540*U,z:(mer(G.proj.lat)-mer(la))*540*U});
const FROM=[geo('Брянська область',33.9,52.42),geo('Курська область',36,51.75),geo('Бєлгородська область',37.2,50.85),geo('Воронезька область',39.5,50.6),geo('Ростовська область',39.95,47.35)];let from=FROM[2];
// летимо від області старту до міста й починаємо трохи перед кордоном; балістика стартує з самої області
const entry=(a,b,k)=>{if(KIND[k].f==='bal'){const d=Math.hypot(b.x-a.x,b.z-a.z),m=KIND[k].max*950;if(d<=m)return a;const e=entry(a,b,'g2'),r=Math.hypot(b.x-e.x,b.z-e.z),t=Math.min(d-m,d-r)/d;return{x:mix(a.x,b.x,t),z:mix(a.z,b.z,t),n:a.n}}const d=Math.hypot(b.x-a.x,b.z-a.z),n=Math.ceil(d/500);let i=0;while(i<n&&!unitAt(mix(a.x,b.x,i/n),mix(a.z,b.z,i/n)))i++;const t=Math.max(0,i/n*d-(k==='fpv'?1500:KIND[k].hi?6e4:9e3))/d;return{x:mix(a.x,b.x,t),z:mix(a.z,b.z,t),n:a.n}};
const go=(k,a,b)=>{from=a;launch(k,entry(a,b,k),b)};
let kind='g3';const caps=cities.filter(c=>c.cap).sort((a,b)=>a.n.localeCompare(b.n,'uk'));FROM.forEach((c,i)=>$('ca').append(new Option(c.n,i)));for(const[l,L]of[['Обласні центри',caps],['Інші міста',cities.filter(c=>!c.cap&&c.ar>24).sort((a,b)=>a.n.localeCompare(b.n,'uk'))]]){const g=document.createElement('optgroup');g.label=l;for(const c of L)g.append(new Option(c.n,c.i));$('cb').append(g)}
$('ca').value=2;$('cb').value=caps.find(c=>c.n==='Харків').i;const kinds=()=>{$('kd').replaceChildren(...LIST.flatMap(([g,a])=>{const h=document.createElement('h2');h.textContent=g;return[h,...a.map(([k])=>{const q=KIND[k],b=document.createElement('button'),t=document.createElement('b'),d=document.createElement('span');t.textContent=q.n;d.textContent=q.d;b.append(t,d);b.dataset.k=k;b.setAttribute('aria-pressed',k===kind);b.onclick=()=>{kind=k;for(const e of $('kd').querySelectorAll('button'))e.setAttribute('aria-pressed',e===b)};return b})]}))};kinds();
$('nt').onclick=()=>{const v=night.value?0:1;night.value=v;$('nt').setAttribute('aria-pressed',!!v);sun.intensity=v?.2:1.45;sun.color.set(v?'#9db4ff':'#ffe9c8');hemi.intensity=v?.10:.42;sky.material.uniforms.n.value=v;mCl.opacity=v?.18:.85;mCl.color.set(v?'#334':'#fff');for(const k in model)model[k].traverse(o=>{if(o.material?.envMapIntensity!=null)o.material.envMapIntensity=v?.12:.6});mBox.envMapIntensity=v?.04:.3};
$('re').onclick=()=>{audio();go(s.id,FROM[$('ca').value],cities[$('cb').value])};$('ot').onclick=()=>{show('rs',false);show('pn',true)};$('go').onclick=()=>{audio();go(kind,FROM[$('ca').value],cities[$('cb').value])};

// ---------- цикл
let prev=0,ta=0,tb=0,slow=0,fr=0,moreL=false,moreB=false;
const tell=()=>{const c=near.c.filter(c=>inside(c.poly,s.x,s.z))[0];$('fw').textContent=c?c.n:here?here.n+(on.get(here.ob)&&on.get(here.ob)!==here.n?', '+on.get(here.ob):''):wet(s.x,s.z)?'Над водою':'РФ, '+from.n;
  $('fd').textContent=state==='dead'?'Влучання: '+KIND[s.id].n:`${KIND[s.id].n}: ${Math.round(s.v*3.6/(s.v>60?10:1))*(s.v>60?10:1)} км/год, висота ${s.y>=2e3?(s.y/1e3).toFixed(1).replace('.',',')+' км':Math.round(s.y)+' м'}`;$('fg').textContent=s.goal&&state==='fly'?`${s.goal[2]}: ${Math.round(Math.hypot(s.goal[0]-s.x,s.goal[1]-s.z)/1e3)} км`:''};
const tick=n=>{if(!run)return;requestAnimationFrame(tick);const raw=(n-prev)/1000||0,dt=Math.min(.05,raw);prev=n;
  if(state==='fly'){const w=s.kind==='bal'&&s.t<7?1:warp,k=Math.max(1,Math.ceil(w/2));for(let i=0;i<k&&state==='fly';i++)step(dt*w/k)}else if(state==='dead'){simT+=dt;pend=pend.filter(e=>{if((e[0]-=dt)>0)return true;blast(e[1],.5,e[2],e[3]);bang(e[3],180)});dead+=dt}
  if((ta+=dt)>.4||moreL){if(ta>.4){ta=0;alarms();const o=near.c.map(c=>c.i).join();moreL=lay();if(near.c.map(c=>c.i).join()!==o){wl.clear();dirty=true}}else moreL=lay(2);tell()}
  if(dirty||moreB||Math.hypot(s.x-bx,s.z-bz)>350){dirty=false;bx=s.x;bz=s.z;moreB=build()}
  if((tb+=dt)>.3){tb=0;country($('bm').hidden?mini:bc,!$('bm').hidden)}
  view(dt);sound(dt);if(hintT>0&&(hintT-=dt)<=0)$('hint').textContent='';
  // слабкому пристрою спрощуємо картинку
  if(raw<.3&&!/hq/.test(location.hash)){slow+=raw;if(++fr>=90){const a=slow/fr;slow=fr=0;if(a>.034){if(pr>1.25){pr=Math.max(1,pr*.75);R.setPixelRatio(pr);layout()}else if(R.shadowMap.enabled&&a>.045){R.shadowMap.enabled=false;sun.castShadow=false;sc.traverse(o=>{if(o.material)o.material.needsUpdate=true})}}}}};
const layout=()=>{const w=root.clientWidth,h=root.clientHeight;if(!w)return;R.setSize(w,h,false);cam.aspect=w/h;baseF=cam.fov=w<h?70:58;cam.updateProjectionMatrix();smoke.m.uniforms.h.value=hot.m.uniforms.h.value=h*pr/2;paint(mini,Math.min(170,w*.36));country(mini)};
new ResizeObserver(()=>{if(run)layout()}).observe(root);
{const c=caps.find(c=>c.n==='Київ');s.x=c.x;s.z=c.z;wear('g3')}
const api={s,step,KIND,craft,model,launch,go,FROM,cities,get state(){return state},info:()=>({calls:R.info.render.calls,tri:R.info.render.triangles,box:PB.count,house:PH.count,tree:PT.count}),start(){root.hidden=false;run=true;prev=performance.now();if(state==='menu'){s.y=170;s.z+=0;rebase();while(lay(400));build();s.t=9;Object.assign(s,{kind:'wing',id:'g3'});wear('g3');craft.position.set(0,170,0)}layout();show('rs',state==='pause');show('pn',true);requestAnimationFrame(tick);if(state==='menu'){state='fly';s.goal=null;s.kind='wing';s.v=51;s.y=300;state='menu';craft.visible=true;cam.position.set(s.x-O.x+420,190,s.z-O.z+520);cam.lookAt(s.x-O.x,30,s.z-O.z)}},stop(){run=false;if(ac)mast.gain.value=0;boost=false;key.clear();if(state==='fly')state='pause';root.hidden=true}};
return api};
