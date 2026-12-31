// Світ: рельєф, вулиці, будинки, море й небо Кі-Веста з картографічних даних (map.js)
const T3=THREE, V3=T3.Vector3, WATER=-.7, CH=160, U=.2;
const clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,t)=>a+(b-a)*t, hyp=Math.hypot, PI=Math.PI, rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a), pick=a=>a[Math.random()*a.length|0];
const angD=(a,b)=>{let d=(b-a)%(2*PI);return d>PI?d-2*PI:d<-PI?d+2*PI:d};
const LL=(lon,lat)=>[(lon+81.779)*101255,(24.5585-lat)*110780];
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const hex=h=>[(h>>16&255)/255,(h>>8&255)/255,(h&255)/255];

// ---- накопичувач геометрії
class GB{
  constructor(){this.p=[];this.n=[];this.c=[];this.u=[]}
  tri(a,b,c,col,ua,ub,uc){
    const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2];
    let x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;const l=hyp(x,y,z)||1;x/=l;y/=l;z/=l;
    this.p.push(...a,...b,...c);for(let i=0;i<3;i++){this.n.push(x,y,z);this.c.push(col[0],col[1],col[2])}
    this.u.push(...(ua||[0,0]),...(ub||[0,0]),...(uc||[0,0]))}
  quad(a,b,c,d,col,ua,ub,uc,ud){this.tri(a,b,c,col,ua,ub,uc);this.tri(a,c,d,col,ua,uc,ud)}
  // вертикальна стіна від (x0,z0) до (x1,z1), лице праворуч від напрямку
  wall(x0,z0,x1,z1,y0,y1,col,s=1){const l=hyp(x1-x0,z1-z0)*s;this.quad([x0,y0,z0],[x0,y1,z0],[x1,y1,z1],[x1,y0,z1],col,[0,y0*s],[0,y1*s],[l,y1*s],[l,y0*s])}
  box(x,y,z,w,h,d,col,a=0){const s=Math.sin(a),c=Math.cos(a),P=(i,j,k)=>{const X=i*w/2,Z=k*d/2;return[x+X*c+Z*s,y+j*h,z-X*s+Z*c]};
    const f=(a,b,c,d)=>this.quad(P(...a),P(...b),P(...c),P(...d),col);
    f([-1,0,1],[1,0,1],[1,1,1],[-1,1,1]);f([1,0,-1],[-1,0,-1],[-1,1,-1],[1,1,-1]);f([1,0,1],[1,0,-1],[1,1,-1],[1,1,1]);f([-1,0,-1],[-1,0,1],[-1,1,1],[-1,1,-1]);f([-1,1,1],[1,1,1],[1,1,-1],[-1,1,-1]);f([-1,0,-1],[1,0,-1],[1,0,1],[-1,0,1])}
  add(g,m,col){if(g.index)g=g.toNonIndexed();const p=g.attributes.position,v=new V3,q=[];for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);if(m)v.applyMatrix4(m);q.push([v.x,v.y,v.z])}for(let i=0;i<q.length;i+=3)this.tri(q[i],q[i+1],q[i+2],typeof col==='function'?col(q[i]):col)}
  geo(){const g=new T3.BufferGeometry,f=(k,a,n)=>g.setAttribute(k,new T3.BufferAttribute(new Float32Array(a),n));f('position',this.p,3);f('normal',this.n,3);f('color',this.c,3);f('uv',this.u,2);g.computeBoundingSphere();return g}
}

// ---- растр суходолу
let RS,RT;const MX=MAP.nx,MZ=MAP.nz;
async function loadRaster(){
  const im=new Image;im.src=MAP.img;await im.decode();const c=document.createElement('canvas');c.width=MX;c.height=MZ;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);
  const d=g.getImageData(0,0,MX,MZ).data;RS=new Uint8Array(MX*MZ);RT=new Uint8Array(MX*MZ);for(let i=0;i<RS.length;i++){RS[i]=d[i*4];RT[i]=Math.round(d[i*4+1]/30)}MAP.img=''}
function sdf(x,z){const u=(x-MAP.x0)/MAP.c-.5,v=(z-MAP.z0)/MAP.c-.5,i=Math.floor(u),j=Math.floor(v);if(i<0||j<0||i>=MX-1||j>=MZ-1)return-60;const k=j*MX+i,a=u-i,b=v-j;
  return((RS[k]*(1-a)+RS[k+1]*a)*(1-b)+(RS[k+MX]*(1-a)+RS[k+MX+1]*a)*b-128)/2}
const ltype=(x,z)=>{const i=(x-MAP.x0)/MAP.c|0,j=(z-MAP.z0)/MAP.c|0;return i<0||j<0||i>=MX||j>=MZ?0:RT[j*MX+i]};
const ground=(x,z)=>{const s=sdf(x,z);return s>3?0:Math.max(-6,(s-3)*.28)};
const LIM={x0:MAP.x0+50,x1:-MAP.x0-50,z0:MAP.z0+50,z1:1690};

// ---- вулиці
const ED=[],NODE=[],SEG=new Map,segKey=(i,j)=>i*4096+j,SC=40;
function hput(h,x0,z0,x1,z1,o){for(let i=Math.floor(x0/SC);i<=Math.floor(x1/SC);i++)for(let j=Math.floor(z0/SC);j<=Math.floor(z1/SC);j++){const k=segKey(i+500,j+500);let a=h.get(k);if(!a)h.set(k,a=[]);a.push(o)}}
function buildRoads(){
  for(let i=0;i<MAP.nodes;i++)NODE.push({e:[],x:0,z:0});
  for(const r of MAP.roads){const[a,b,w,ow,n,q]=r,e={a,b,w,ow,n:MAP.names[n],p:[],l:[0],i:ED.length};for(let i=0;i<q.length;i+=2)e.p.push([q[i],q[i+1]]);
    for(let i=1;i<e.p.length;i++)e.l.push(e.l[i-1]+hyp(e.p[i][0]-e.p[i-1][0],e.p[i][1]-e.p[i-1][1]));e.len=e.l[e.l.length-1];ED.push(e);
    if(a>=0){NODE[a].e.push([e,1]);NODE[b].e.push([e,-1]);[NODE[a].x,NODE[a].z]=e.p[0];[NODE[b].x,NODE[b].z]=e.p[e.p.length-1]}
    for(let i=1;i<e.p.length;i++){const[p,q]=[e.p[i-1],e.p[i]],L=e.l[i]-e.l[i-1],k=Math.max(1,Math.ceil(L/60));for(let j=0;j<k;j++){const s={e,i,x0:lerp(p[0],q[0],j/k),z0:lerp(p[1],q[1],j/k),x1:lerp(p[0],q[0],(j+1)/k),z1:lerp(p[1],q[1],(j+1)/k),s0:lerp(e.l[i-1],e.l[i],j/k),L:L/k,w};
      hput(SEG,Math.min(s.x0,s.x1),Math.min(s.z0,s.z1),Math.max(s.x0,s.x1),Math.max(s.z0,s.z1),s);chunkOf((s.x0+s.x1)/2,(s.z0+s.z1)/2).seg.push(s)}}}}
function nearRoad(x,z,R=60,drive=true){let best=null,bd=R;const I=Math.floor(x/SC)+500,J=Math.floor(z/SC)+500,n=Math.ceil(R/SC);
  for(let i=I-n;i<=I+n;i++)for(let j=J-n;j<=J+n;j++){const a=SEG.get(segKey(i,j));if(a)for(const s of a){if(drive&&s.e.a<0)continue;const dx=s.x1-s.x0,dz=s.z1-s.z0,t=clamp(((x-s.x0)*dx+(z-s.z0)*dz)/(dx*dx+dz*dz||1),0,1),px=s.x0+dx*t,pz=s.z0+dz*t,d=hyp(x-px,z-pz);if(d<bd){bd=d;best={d,e:s.e,s:s.s0+s.L*t,x:px,z:pz,a:Math.atan2(dx,dz)}}}}
  return best||(R<700?nearRoad(x,z,R*2.5,drive):null)}
const snap=(lon,lat)=>{const[x,z]=LL(lon,lat),r=nearRoad(x,z,120);return[r.x,r.z]};
function edgeAt(e,dir,s,off=0){if(dir<0)s=e.len-s;s=clamp(s,0,e.len);let i=1;while(i<e.l.length-1&&e.l[i]<s)i++;const p=e.p[i-1],q=e.p[i],L=e.l[i]-e.l[i-1]||1,t=(s-e.l[i-1])/L,fx=(q[0]-p[0])/L*dir,fz=(q[1]-p[1])/L*dir;return{x:lerp(p[0],q[0],t)-fz*off,z:lerp(p[1],q[1],t)+fx*off,a:Math.atan2(fx,fz)}}
function path(x0,z0,x1,z1){ // найкоротший шлях вулицями
  const A=nearRoad(x0,z0),B=nearRoad(x1,z1);if(!A||!B)return[[x1,z1]];const cut=(e,s,t)=>{const o=[];if(s<t){for(let i=1;i<e.p.length-1;i++)if(e.l[i]>s&&e.l[i]<t)o.push(e.p[i])}else for(let i=e.p.length-2;i>0;i--)if(e.l[i]<s&&e.l[i]>t)o.push(e.p[i]);return o};if(A.e===B.e)return[[A.x,A.z],...cut(A.e,A.s,B.s),[B.x,B.z],[x1,z1]];
  const D=new Float32Array(NODE.length).fill(1e9),P=[],done=new Uint8Array(NODE.length),H=[],h=i=>hyp(NODE[i].x-B.x,NODE[i].z-B.z);
  const push=(i,d,pr)=>{if(d<D[i]){D[i]=d;P[i]=pr;const f=d+h(i);let k=H.length;H.push([f,i]);while(k){const q=k-1>>1;if(H[q][0]<=f)break;[H[q],H[k]]=[H[k],H[q]];k=q}}};
  const pop=()=>{const r=H[0],l=H.pop();if(H.length){H[0]=l;let k=0;for(;;){let c=2*k+1;if(c>=H.length)break;if(c+1<H.length&&H[c+1][0]<H[c][0])c++;if(H[c][0]>=H[k][0])break;[H[c],H[k]]=[H[k],H[c]];k=c}}return r[1]};
  push(A.e.a,A.s,null);push(A.e.b,A.e.len-A.s,null);let end=-1;
  while(H.length){const i=pop();if(done[i])continue;done[i]=1;if(i===B.e.a||i===B.e.b){end=i;break}for(const[e,d]of NODE[i].e)push(d>0?e.b:e.a,D[i]+e.len,[i,e,d])}
  const out=[[x1,z1],[B.x,B.z]];if(end<0)return[[x1,z1]];out.push(...cut(B.e,B.s,end===B.e.a?0:B.e.len));let i=end;for(;;){out.push([NODE[i].x,NODE[i].z]);const p=P[i];if(!p)break;const q=p[1].p;if(p[2]>0)for(let k=q.length-2;k>0;k--)out.push(q[k]);else for(let k=1;k<q.length-1;k++)out.push(q[k]);i=p[0]}
  out.push(...cut(A.e,i===A.e.a?0:A.e.len,A.s),[A.x,A.z]);return out.reverse()}

// ---- будинки
const BL=[],BH=new Map,CHUNK=new Map;
function chunkOf(x,z){const i=Math.floor(x/CH),j=Math.floor(z/CH),k=i+','+j;let c=CHUNK.get(k);if(!c)CHUNK.set(k,c={i,j,seg:[],bl:[],m:null});return c}
function buildBuildings(){const s=atob(MAP.b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const a=new Int16Array(u.buffer);MAP.b='';
  for(let i=0;i<a.length;){const b={h:a[i]/10,t:a[i+1],d:a[i+2]/2,p:[]},n=a[i+3];i+=4;let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(let k=0;k<n;k++,i+=2){const x=a[i]*U,z=a[i+1]*U;b.p.push([x,z]);x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
    Object.assign(b,{x0,z0,x1,z1});BL.push(b);hput(BH,x0-2,z0-2,x1+2,z1+2,b);chunkOf((x0+x1)/2,(z0+z1)/2).bl.push(b)}}
function inPoly(p,x,z){let r=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const a=p[i],b=p[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])r=!r}return r}
const cellB=(x,z)=>BH.get(segKey(Math.floor(x/SC)+500,Math.floor(z/SC)+500));
function solid(x,z,y=1){const a=cellB(x,z);if(a)for(const b of a)if(b.h>y&&x>b.x0&&x<b.x1&&z>b.z0&&z<b.z1&&inPoly(b.p,x,z))return b;return null}
function los(x0,z0,x1,z1,y=1.4){const d=hyp(x1-x0,z1-z0),n=Math.ceil(d/1.5);for(let i=1;i<n;i++)if(solid(lerp(x0,x1,i/n),lerp(z0,z1,i/n),y))return false;return true}
function pushOut(x,z,r){const a=cellB(x,z);let hit=null;if(a)for(const b of a){if(x<b.x0-r||x>b.x1+r||z<b.z0-r||z>b.z1+r)continue;let bd=1e9,bx,bz;const p=b.p;for(let i=0,j=p.length-1;i<p.length;j=i++){const ax=p[j][0],az=p[j][1],dx=p[i][0]-ax,dz=p[i][1]-az,t=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz||1),0,1),qx=ax+dx*t,qz=az+dz*t,d=hyp(x-qx,z-qz);if(d<bd){bd=d;bx=qx;bz=qz}}
  const ins=inPoly(p,x,z);if(!ins&&bd>=r)continue;let nx=x-bx,nz=z-bz;const l=hyp(nx,nz)||1;nx/=l;nz/=l;if(ins){nx=-nx;nz=-nz}const dep=ins?bd+r:r-bd;x+=nx*dep;z+=nz*dep;hit={x,z,nx,nz,dep}}return hit}

// ---- матеріали
const scene=new T3.Scene,M={};let nightK={value:0};
function canv(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T3.CanvasTexture(c);t.wrapS=t.wrapT=T3.RepeatWrapping;t.anisotropy=4;return t}
function makeMats(){
  const r=rng(3),noise=canv(256,256,(g,w,h)=>{g.fillStyle='#ececec';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=205+r()*50|0;g.fillStyle=`rgba(${v},${v},${v},.5)`;const s=r()*3+.5;g.fillRect(r()*w,r()*h,s,s)}for(let i=0;i<40;i++){g.fillStyle=`rgba(${r()>.5?'255,255,255':'150,150,150'},.05)`;g.beginPath();g.arc(r()*w,r()*h,10+r()*40,0,7);g.fill()}});
  const siding=canv(32,128,(g,w,h)=>{g.fillStyle='#fbfbfb';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=16){g.fillStyle='#c9c9cf';g.fillRect(0,y,w,2);g.fillStyle='#e8e8ea';g.fillRect(0,y+2,w,3)}});
  const seam=canv(64,64,(g,w,h)=>{g.fillStyle='#f4f4f4';g.fillRect(0,0,w,h);g.fillStyle='#bdbdc2';g.fillRect(0,0,4,h);g.fillStyle='#fff';g.fillRect(4,0,3,h)});
  const L=(o,x)=>Object.assign(new T3.MeshLambertMaterial({vertexColors:true,...o}),x||{});
  M.ter=L({map:noise});M.walk=L({map:noise,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4});M.road=L({map:noise,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-8});
  M.wall=L({map:siding});M.roof=L({map:seam,side:T3.DoubleSide});M.flat=L({side:T3.DoubleSide});M.leaf=L({side:T3.DoubleSide});
  M.leaf.onBeforeCompile=s=>{s.uniforms.T=TIME;s.vertexShader='uniform float T;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n float sw=max(0.,position.y-2.)*.02;transformed.x+=sin(T*1.6+position.x*.3)*sw;transformed.z+=cos(T*1.3+position.z*.3)*sw;')};
  M.win=new T3.MeshBasicMaterial({color:0x35505e});M.glow=new T3.MeshBasicMaterial({vertexColors:true});
  const rad=canv(64,64,(g)=>{const q=g.createRadialGradient(32,32,1,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.4,'rgba(255,255,255,.4)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64)});M.rad=rad;
  M.pool=new T3.MeshBasicMaterial({map:rad,vertexColors:true,transparent:true,blending:T3.AdditiveBlending,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-6,polygonOffsetUnits:-12});
  const S=['КАВА ХВИЛЯ','БАР РИФ','РИБА Й ЛІД','МУШЛЯ','НІЧНИЙ КРАБ','ДАЙВ-КЛУБ','ЛАЙМ І СІЛЬ','МОТЕЛЬ БРИЗ','ВЕЛО НАПРОКАТ','ГАЛЕРЕЯ ШТИЛЬ','МОРОЗИВО','КУБИНСЬКА КАВА','СУВЕНІРИ','АПТЕКА','ПРАЛЬНЯ','МУЗИКА НАЖИВО'],K=['#ffd35c','#ff6f61','#5fe0d2','#ff9ecf','#8ce36b','#ffffff','#7cc7ff','#ffb03a'],B=['#17343f','#5a1f2d','#0f4c4a','#3b2150','#24322a','#7a2f1d','#1d2c5e','#403018'];
  M.sign=new T3.MeshBasicMaterial({map:canv(1024,1024,(g)=>{g.textAlign='center';g.textBaseline='middle';S.forEach((s,i)=>{const x=i%2*512,y=(i>>1)*128;g.fillStyle=B[i*3%8];g.fillRect(x,y,512,128);g.strokeStyle=K[(i*5+1)%8];g.lineWidth=7;g.strokeRect(x+12,y+12,488,104);g.fillStyle=K[(i*5+1)%8];let f=64;do g.font=`800 ${f}px Rubik,Arial,sans-serif`;while(g.measureText(s).width>440&&(f-=3));g.fillText(s,x+256,y+68)})}),side:T3.DoubleSide});
}
const TIME={value:0};
const WALLS=[0xfaf7ee,0xf6f1e0,0xffffff,0xf7e3a8,0xf4c6bd,0xbfe3dc,0xc4dcec,0xf3b98f,0xd9e6bf,0xe9d3e6,0xf9efc9,0xa9d5d8,0xf5f5f5,0xf3a6a0,0xffffff,0xe8eef0].map(hex),SHUT=[0x2f6f73,0x24516e,0x3d7a4e,0x8a3b35,0x35455a,0xd0673f,0x1f8a8c].map(hex),ROOFS=[0xd9dee0,0xc5ccd0,0xe6e4dc,0xb9c3c4,0x9aa7a8,0xb5603f,0xcfd6d2].map(hex),TERC=[0xa9b27a,0x79a552,0x86ab62,0xb9b5aa,0xf0dfb4,0x5d8646,0xa98a63,0x8f9396].map(hex),SAND=hex(0xeeddb0),WET=hex(0xb9a27a);

const palmG=[];
function mkPlants(){for(let v=0;v<3;v++){const b=new GB,r=rng(v+9),H=5.5+v*1.7,lean=.5+r()*.9,N=5;let px=0,py=0;const tr=hex(0x9a8468);
    for(let i=0;i<N;i++){const t=(i+1)/N,x=lean*t*t,y=H*t,a=.19-.018*i,c=.19-.018*(i+1);for(let k=0;k<5;k++){const q=k*1.2566,w=q+1.2566;b.quad([px+Math.cos(q)*a,py,Math.sin(q)*a],[x+Math.cos(q)*c,y,Math.sin(q)*c],[x+Math.cos(w)*c,y,Math.sin(w)*c],[px+Math.cos(w)*a,py,Math.sin(w)*a],tr.map(e=>e*(i%2?1:.86)))}px=x;py=y}
    for(let k=0;k<11;k++){const a=k*.5712+r()*.2,up=.5+r()*.6,L=2.3+r()*.7,c=Math.cos(a),s=Math.sin(a);let q=null;for(let i=0;i<=4;i++){const t=i/4,d=L*t,y=py+up*t*1.4-t*t*(1.7+r()*.3),w=.42*Math.sin(PI*(t*.86+.1)),X=px+c*d,Z=s*d,A=[X-s*w,y-w*.45,Z+c*w],B=[X,y,Z],C=[X+s*w,y-w*.45,Z-c*w],g=hex(k%3?0x4f8f3d:0x6fa648).map(e=>e*(.72+.4*t));if(q){b.quad(q[0],q[1],B,A,g);b.quad(q[1],q[2],C,B,g.map(e=>e*.86))}q=[A,B,C]}}
    for(let k=0;k<3;k++)b.add(new T3.IcosahedronGeometry(.16,0),new T3.Matrix4().makeTranslation(px+Math.cos(k*2)*.25,py-.2,Math.sin(k*2)*.25),hex(0x6b5a2c));palmG.push(b)}
  for(let v=0;v<3;v++){const b=new GB,r=rng(v+40),H=2.2+v*.5;b.add(new T3.CylinderGeometry(.14,.24,H,5),new T3.Matrix4().makeTranslation(0,H/2,0),hex(0x6d5844));const base=hex([0x4c7f37,0x3f7440,0x5f8f3f][v]),flo=v===0?hex(0xe2573f):null;
    for(let k=0;k<5;k++){const a=k*1.257+r(),R=k?1.2:0,s=1.25+r()*.6,g=new T3.IcosahedronGeometry(s,1),P=g.attributes.position;for(let i=0;i<P.count;i++){const w=1+(Math.sin(P.getX(i)*7+k)+Math.sin(P.getZ(i)*9+P.getY(i)*6))*.07;P.setXYZ(i,P.getX(i)*w,P.getY(i)*w*.75,P.getZ(i)*w)}b.add(g,new T3.Matrix4().makeTranslation(Math.cos(a)*R,H+.6+r()*.9,Math.sin(a)*R),q=>flo&&r()<.3?flo:base.map(e=>e*(.7+clamp((q[1]-H)/3,0,1)*.5+r()*.08)))}palmG.push(b)}
  const b=new GB;for(let k=0;k<3;k++)b.add(new T3.IcosahedronGeometry(.6,0),new T3.Matrix4().makeTranslation(Math.cos(k*2.1)*.45,.35,Math.sin(k*2.1)*.45),hex(0x5c8a43).map(e=>e*(.85+k*.12)));palmG.push(b)}
function plant(g,k,x,y,z,s,a,tint=1){const b=palmG[k],c=Math.cos(a)*s,n=Math.sin(a)*s,cs=c/s,ns=n/s;for(let i=0;i<b.p.length;i+=3){g.p.push(x+b.p[i]*c+b.p[i+2]*n,y+b.p[i+1]*s,z-b.p[i]*n+b.p[i+2]*c);g.n.push(b.n[i]*cs+b.n[i+2]*ns,b.n[i+1]*.6+.4,-b.n[i]*ns+b.n[i+2]*cs);g.c.push(b.c[i]*tint,b.c[i+1]*tint,b.c[i+2]*tint)}for(let i=0;i<b.u.length;i++)g.u.push(0)}

// ---- складання кварталу
function house(b,G,r){
  const p=b.p,n=p.length,rect=n===4,shop=b.t===1||b.t===2,out=b.t===4,h=rect&&!shop?Math.min(b.h,b.h>5?6.4:3.5):b.h,col=out?hex(0xd8d4c8):shop?WALLS[r()*WALLS.length|0].map(c=>c*.97):WALLS[r()*WALLS.length|0],trim=[1,1,.98],sh=SHUT[r()*SHUT.length|0],rf=ROOFS[r()*ROOFS.length|0],fl=out?0:Math.max(1,Math.round(h/3.3));
  const wg=shop?G.plain:G.wall;
  for(let i=0;i<n;i++){const a=p[i],c=p[(i+1)%n],L=hyp(c[0]-a[0],c[1]-a[1]);if(L<.05)continue;const dx=(c[0]-a[0])/L,dz=(c[1]-a[1])/L,nx=-dz,nz=dx; // зовнішня нормаль
    b.sg===undefined&&(b.sg=inPoly(p,(a[0]+c[0])/2+nx*.1,(a[1]+c[1])/2+nz*.1)?-1:1);const ox=nx*b.sg,oz=nz*b.sg;
    if(b.sg>0)wg.wall(c[0],c[1],a[0],a[1],-.3,h,col,.625);else wg.wall(a[0],a[1],c[0],c[1],-.3,h,col,.625);
    if(out||L<2.4)continue;const step=shop?3.4:2.9,k=Math.max(1,Math.floor((L-.8)/step)),front=i===0;
    for(let f=0;f<fl;f++){const y=f*3.2+(f?.9:.85);if(y+1.5>h)break;for(let q=0;q<k;q++){const t=(q+.5)*L/k,door=front&&f===0&&q===(k>>1)&&!shop,glass=shop&&f===0&&b.d<14,w=glass?Math.min(2.6,L/k-.4):door?1:1.05,y0=door?.1:glass?.5:y,y1=door?2.25:glass?2.6:y+1.45,e=.05,X=a[0]+dx*t+ox*e,Z=a[1]+dz*t+oz*e;
      const R=(g,w0,w1,ya,yb,c2,o)=>{const A=[X+dx*w0+ox*o,ya,Z+dz*w0+oz*o],B=[X+dx*w0+ox*o,yb,Z+dz*w0+oz*o],C=[X+dx*w1+ox*o,yb,Z+dz*w1+oz*o],D=[X+dx*w1+ox*o,ya,Z+dz*w1+oz*o];b.sg<0?g.quad(A,B,C,D,c2):g.quad(D,C,B,A,c2)};
      R(G.det,-w/2-.1,w/2+.1,y0-.08,y1+.1,trim,0);
      if(door)R(G.det,-w/2,w/2,y0,y1,sh,.03);else{R(r()<.42?G.win:G.glass,-w/2,w/2,y0,y1,hex(0x3d5a68),.03);if(!glass&&L/k>2.2&&!shop){R(G.det,-w/2-.52,-w/2-.1,y0,y1,sh,.03);R(G.det,w/2+.1,w/2+.52,y0,y1,sh,.03)}}}}
    if(front&&b.d<16&&L>4){
      if(shop&&h>2.8){const w=Math.min(L*.8,5.5),X=(a[0]+c[0])/2,Z=(a[1]+c[1])/2,y=Math.min(h-.1,3.5),id=r()*16|0,u=id%2*.5,v=1-(id>>1)*.125,s=-b.sg,q=(k,yy)=>[X+dx*k*w/2+ox*.14,yy,Z+dz*k*w/2+oz*.14];G.sign.quad(q(s,y),q(s,y+w/4),q(-s,y+w/4),q(-s,y),[1,1,1],[u,v-.125],[u,v],[u+.5,v],[u+.5,v-.125]);
        const ac=sh,W=L*.46,P=(k,o,yy)=>[X+dx*k*W+ox*o,yy,Z+dz*k*W+oz*o];G.det.quad(P(-1,.05,3.3),P(-1,1.5,2.75),P(1,1.5,2.75),P(1,.05,3.3),ac);G.det.quad(P(-1,1.5,2.75),P(-1,1.5,2.5),P(1,1.5,2.5),P(1,1.5,2.75),trim)}
      else if(!shop&&rect&&b.t===0){const D=Math.min(1.9,b.d-4.2);if(D>1){const P=(t,o,y)=>[a[0]+dx*t+ox*o,y,a[1]+dz*t+oz*o];const lv=fl>1?2:1;for(let f=0;f<lv;f++){const y=f*3.2;G.det.quad(P(0,0,y+.28),P(0,D,y+.28),P(L,D,y+.28),P(L,0,y+.28),hex(0xb9b3a4));G.det.quad(P(0,D,y-.1),P(0,D,y+.28),P(L,D,y+.28),P(L,D,y-.1),trim);
          const c3=Math.max(2,Math.round(L/2.6));for(let q=0;q<=c3;q++){const t=clamp(q*L/c3,.1,L-.1),A=P(t,D-.1,0);G.det.box(A[0],y+.2,A[2],.14,2.7,.14,trim)}
          G.det.quad(P(0,D-.08,y+1.05),P(0,D-.08,y+1.13),P(L,D-.08,y+1.13),P(L,D-.08,y+1.05),trim);const nb=Math.floor(L/.45);for(let q=0;q<nb;q++){const t=(q+.5)*L/nb;if(f===0&&Math.abs(t-L/2)<.8)continue;G.det.quad(P(t-.04,D-.08,y+.3),P(t-.04,D-.08,y+1.05),P(t+.04,D-.08,y+1.05),P(t+.04,D-.08,y+.3),trim)}}
          const y=lv*3.2-.2,yy=Math.min(y+.55,h+.1);G.roof.quad(P(-.2,0,yy),P(-.2,D+.3,y-.1),P(L+.2,D+.3,y-.1),P(L+.2,0,yy),rf,[0,0],[0,2],[L*1.6,2],[L*1.6,0])}}}
  }
  // дах
  if(rect&&!(shop&&hyp(p[0][0]-p[2][0],p[0][1]-p[2][1])>26)&&b.t!==4||b.t===3){const e=.45,cx=(p[0][0]+p[2][0])/2,cz=(p[0][1]+p[2][1])/2;let q=p.slice(0,4).map(a=>{const d=hyp(a[0]-cx,a[1]-cz)||1;return[cx+(a[0]-cx)*(1+e*1.4/d),h,cz+(a[1]-cz)*(1+e*1.4/d)]});
    let A=hyp(q[0][0]-q[1][0],q[0][2]-q[1][2]),B=hyp(q[1][0]-q[2][0],q[1][2]-q[2][2]);if(A>B){q=[q[1],q[2],q[3],q[0]];[A,B]=[B,A]} // коник уздовж довшого боку
    const top=h+Math.min(3.2,A*(b.t===3?.7:.3)),hip=r()<.45?Math.min(A*.45,B*.4):0,m=(a,b,t)=>[lerp(a[0],b[0],.5),top,lerp(a[2],b[2],.5)];let R0=m(q[0],q[1]),R1=m(q[3],q[2]);const dx=(R1[0]-R0[0])/B,dz=(R1[2]-R0[2])/B;R0=[R0[0]+dx*hip,top,R0[2]+dz*hip];R1=[R1[0]-dx*hip,top,R1[2]-dz*hip];const u=B*1.6,s=A;
    const up=(a,b,c,d,...w)=>{const n=(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]);n>0?G.roof.quad(a,b,c,d,rf,...w):G.roof.quad(d,c,b,a,rf,...w.reverse())};
    up(q[1],q[2],R1,R0,[0,0],[u,0],[u-hip,s],[hip,s]);up(q[3],q[0],R0,R1,[0,0],[u,0],[u-hip,s],[hip,s]);const g=hip?G.roof:G.plain,cc=hip?rf:col;const T=(a,b,c)=>{g.tri(a,b,c,cc,[0,0],[A,0],[A/2,s])};T(q[0],q[1],R0);T(q[2],q[3],R1)}
  else{const y=h-.02,sh2=T3.ShapeUtils.triangulateShape(p.map(a=>new T3.Vector2(a[0],a[1])),[]),c=out?hex(0xb8bcbc):hex(0xd5d2c8);for(const f of sh2){const A=p[f[0]],B=p[f[1]],C=p[f[2]],n=(B[1]-A[1])*(C[0]-A[0])-(B[0]-A[0])*(C[1]-A[1]);const o=n>0?[A,B,C]:[A,C,B];G.plain.tri([o[0][0],y,o[0][1]],[o[1][0],y,o[1][1]],[o[2][0],y,o[2][1]],c)}
    if(!out&&n<30)for(let i=0;i<n;i++){const a=p[i],c2=p[(i+1)%n];G.plain.wall(a[0],a[1],c2[0],c2[1],h-.1,h+.5,col);G.plain.wall(c2[0],c2[1],a[0],a[1],h-.1,h+.5,col)}
    if(shop){const cx=(b.x0+b.x1)/2,cz=(b.z0+b.z1)/2;if(inPoly(p,cx,cz))G.det.box(cx,h,cz,2.2,1.1,1.6,hex(0xc9cccc),r()*3)}}
}
function buildChunk(c){
  const r=rng(c.i*7919+c.j*104729+7),X=c.i*CH,Z=c.j*CH,G={};for(const k of['ter','walk','road','wall','plain','roof','det','glass','win','sign','leaf','glow','pool'])G[k]=new GB;
  const N=20,S=CH/N,H=[],F=[];for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const x=X+i*S,z=Z+j*S,s=sdf(x,z),t=ltype(x,z);H.push(ground(x,z));let q=TERC[t];if(s<9&&t!==6&&t!==3&&t!==7)q=SAND.map((v,k)=>lerp(v,q[k],clamp((s-4)/5,0,1)));if(s<2)q=WET;const n=.93+.09*Math.sin(x*.07+z*.11)*Math.sin(z*.05-x*.03);F.push(q.map(v=>v*n));H.any=H.any||s>-10}
  if(H.any)for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*(N+1)+i,I=[k,k+N+1,k+N+2,k+1],P=I.map((_,m)=>[X+(i+(m>1))*S,H[I[m]],Z+(j+(m===1||m===2))*S]);if(P.every(p=>p[1]<-4))continue;for(const t of[[0,1,2],[0,2,3]]){const g=G.ter;for(const m of t){g.p.push(...P[m]);g.n.push(0,1,0);g.c.push(...F[I[m]]);g.u.push(P[m][0]/9,P[m][2]/9)}}}
  const strip=(g,s,w,y,col,e=0)=>{const dx=(s.x1-s.x0)/s.L,dz=(s.z1-s.z0)/s.L,a=s.x0-dx*e,b=s.z0-dz*e,c=s.x1+dx*e,d=s.z1+dz*e,q=[[a-dz*w,b+dx*w],[c-dz*w,d+dx*w],[c+dz*w,d-dx*w],[a+dz*w,b-dx*w]].map(p=>[p[0],y,p[1]]),u=q.map(p=>[p[0]/7,p[2]/7]);g.quad(q[0],q[1],q[2],q[3],col,...u)};
  const disc=(g,x,z,R,y,col)=>{for(let i=0;i<10;i++){const a=i*.6283,b=a+.6283,A=[x+Math.cos(a)*R,y,z+Math.sin(a)*R],B=[x+Math.cos(b)*R,y,z+Math.sin(b)*R];g.tri([x,y,z],B,A,col,[x/7,z/7],[B[0]/7,B[2]/7],[A[0]/7,A[2]/7])}};
  const asp=hex(0x5b5f64),asp2=hex(0x74746f),wk=hex(0xcfc9bb),yel=hex(0xe0b23c),wh=hex(0xe9e9e4);
  for(const s of c.seg){if(s.L<.05)continue;const w=s.w/2,big=s.w>=6.5,col=big?asp:asp2;if(big){strip(G.walk,s,w+1.9,.02,wk);disc(G.walk,s.x0,s.z0,w+1.9,.02,wk);disc(G.walk,s.x1,s.z1,w+1.9,.02,wk)}strip(G.road,s,w,.03,col);disc(G.road,s.x0,s.z0,w,.03,col);disc(G.road,s.x1,s.z1,w,.03,col)}
  for(const s of c.seg){if(s.L<.05||s.w<7)continue;const e=s.e,dx=(s.x1-s.x0)/s.L,dz=(s.z1-s.z0)/s.L;for(let t=0;t<s.L;t+=1){const g=s.s0+t;if(g<8||g>e.len-8)continue;if(e.ow?(g%9<3):s.w>=9?1:(g%9<4)){const l=Math.min(1,s.L-t),q={x0:s.x0+dx*t,z0:s.z0+dz*t,x1:s.x0+dx*(t+l),z1:s.z0+dz*(t+l),L:l};strip(G.road,q,.07,.035,e.ow?wh:yel)}}
    if(s.w>=9&&e.len>30)for(const g of[5.6,e.len-5.6])if(g>=s.s0&&g<s.s0+s.L)for(let k=-w2(s.w);k<=w2(s.w);k+=1.1){const t=g-s.s0,cx=s.x0+dx*t-dz*k,cz=s.z0+dz*t+dx*k;strip(G.road,{x0:cx-dx*1.1,z0:cz-dz*1.1,x1:cx+dx*1.1,z1:cz+dz*1.1,L:2.2},.26,.035,wh)}
    // ліхтарі
    for(let g=Math.ceil(s.s0/42)*42+(e.i%2?9:0);g<s.s0+s.L;g+=42){if(g<s.s0||e.a<0||g<9||g>e.len-9)continue;const t=g-s.s0,sd=(g/42|0)%2?1:-1,o=(s.w/2+1.2)*sd,x=s.x0+dx*t-dz*o,z=s.z0+dz*t+dx*o;if(solid(x,z)||sdf(x,z)<2)continue;const a=Math.atan2(-dz*sd,dx*sd);G.det.box(x,0,z,.13,6.2,.13,hex(0x6d7a7c));G.det.box(x+dz*sd*.8,6.1,z-dx*sd*.8,.1,.1,1.8,hex(0x6d7a7c),a);const lx=x+dz*sd*1.6,lz=z-dx*sd*1.6;G.glow.box(lx,5.98,lz,.3,.12,.6,[1,.86,.6],a);const R=8,q=(i,j)=>[lx+i*R,.05,lz+j*R];G.pool.quad(q(-1,-1),q(-1,1),q(1,1),q(1,-1),[.95,.68,.36],[0,0],[0,1],[1,1],[1,0])}}
  for(const b of c.bl)house(b,G,r);
  // рослини
  const free=(x,z,m)=>{if(sdf(x,z)<4.5||solid(x,z,-1)||pushOut(x,z,m))return false;const q=nearSeg(x,z);return q>m+.8};
  for(const t of MAP.trees)if(t[0]>=X&&t[0]<X+CH&&t[1]>=Z&&t[1]<Z+CH)plant(G.leaf,3+(r()*3|0),t[0],0,t[1],1.1+r()*.5,r()*6);
  for(const s of c.seg){if(s.e.a<0||s.L<4)continue;const dx=(s.x1-s.x0)/s.L,dz=(s.z1-s.z0)/s.L;for(let t=r()*9;t<s.L;t+=9+r()*13){const o=(s.w/2+2.7+r()*1.6)*(r()<.5?1:-1),x=s.x0+dx*t-dz*o,z=s.z0+dz*t+dx*o;if(free(x,z,1.1))plant(G.leaf,r()<.62?r()*3|0:3+(r()*3|0),x,0,z,.85+r()*.4,r()*6.3,.85+r()*.3)}}
  const nT=H.any?230:0;for(let i=0;i<nT;i++){const x=X+r()*CH,z=Z+r()*CH,t=ltype(x,z);if(t===7||t===6||(t===3||t===1||t===2)&&r()<.72)continue;if(!free(x,z,1.4))continue;const bea=t===4||sdf(x,z)<14,k=bea?r()*3|0:r()<.42?r()*3|0:r()<.55?6:3+(r()*3|0);plant(G.leaf,k,x,ground(x,z),z,k===6?.8+r()*.9:.8+r()*.45,r()*6.3,.85+r()*.3)}
  const g=new T3.Group,add=(k,mat,o={})=>{if(!G[k].p.length)return;const m=new T3.Mesh(G[k].geo(),mat);Object.assign(m,o);m.matrixAutoUpdate=false;g.add(m);return m};
  add('ter',M.ter,{receiveShadow:true});add('walk',M.walk,{receiveShadow:true,renderOrder:1});add('road',M.road,{receiveShadow:true,renderOrder:2});add('wall',M.wall,{castShadow:true,receiveShadow:true});add('plain',M.flat,{castShadow:true,receiveShadow:true});add('roof',M.roof,{castShadow:true,receiveShadow:true});add('leaf',M.leaf,{castShadow:true});add('win',M.win);add('glass',M.glassM||(M.glassM=new T3.MeshPhongMaterial({color:0x3d5a68,shininess:90,specular:0x99bbcc})));add('sign',M.sign);add('glow',M.glow);add('pool',M.pool,{renderOrder:3});c.det=add('det',M.flat,{castShadow:false,receiveShadow:true});
  scene.add(g);c.m=g}
const w2=w=>w/2-.6;
function nearSeg(x,z){let d=99;const I=Math.floor(x/SC)+500,J=Math.floor(z/SC)+500;for(let i=I-1;i<=I+1;i++)for(let j=J-1;j<=J+1;j++){const a=SEG.get(segKey(i,j));if(a)for(const s of a){const dx=s.x1-s.x0,dz=s.z1-s.z0,t=clamp(((x-s.x0)*dx+(z-s.z0)*dz)/(dx*dx+dz*dz||1),0,1);d=Math.min(d,hyp(x-s.x0-dx*t,z-s.z0-dz*t)-s.w/2)}}return d}
function freeChunk(c){scene.remove(c.m);c.m.children.forEach(m=>m.geometry.dispose());c.m=c.det=null}
let VIEW=400;
function streamChunks(x,z,max=1){const R=VIEW+60,I=Math.floor(x/CH),J=Math.floor(z/CH),n=Math.ceil(R/CH),L=[];const D=c=>hyp(Math.max(c.i*CH-x,0,x-(c.i+1)*CH),Math.max(c.j*CH-z,0,z-(c.j+1)*CH));
  for(let i=I-n;i<=I+n;i++)for(let j=J-n;j<=J+n;j++){const c=chunkOf(i*CH+1,j*CH+1),d=D(c);if(!c.m&&d<R)L.push([d,c]);if(c.det)c.det.visible=d<200}
  L.sort((a,b)=>a[0]-b[0]);for(let i=0;i<Math.min(max,L.length);i++)buildChunk(L[i][1]);for(const c of CHUNK.values())if(c.m&&D(c)>R+150)freeChunk(c);return Math.max(0,L.length-max)}

// ---- небо, море, світло
const sun=new T3.DirectionalLight(0xffffff,1),hemi=new T3.HemisphereLight(0xffffff,0x887755,.6);scene.add(sun,sun.target,hemi);scene.fog=new T3.Fog(0xffffff,120,VIEW);
let sky,sea;
const SKYU={top:{value:new T3.Color},hor:{value:new T3.Color},sunC:{value:new T3.Color},sunD:{value:new V3},night:nightK,T:TIME,cl:{value:.5}};
const NOISE='float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){return ns(p)*.5+ns(p*2.1+3.)*.28+ns(p*4.3+7.)*.15+ns(p*8.7)*.07;}';
function mkSky(){
  sky=new T3.Mesh(new T3.SphereGeometry(900,24,16),new T3.ShaderMaterial({uniforms:SKYU,side:T3.BackSide,depthWrite:false,fog:false,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;varying vec3 d;uniform vec3 top,hor,sunC,sunD;uniform float night,T,cl;'+NOISE+`void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(hor,top,pow(smoothstep(0.,.62,y),.65));float s=max(dot(v,sunD),0.);c=mix(c,sunC,clamp(pow(s,60.)*.45+pow(s,7.)*.25,0.,1.)*(1.-night*.75));c=mix(c,mix(sunC,vec3(1.),.6),smoothstep(.9988,.9993,s)*(1.-night*.4));
  if(v.y>.015){vec2 p=v.xz/(v.y+.12)*1.15+T*.004;float n=fb(p),m=smoothstep(1.02-cl*.75,1.16-cl*.5,n*1.5)*smoothstep(.015,.16,v.y);vec3 lit=mix(hor*1.12,vec3(1.)*(.95-night*.8)+sunC*.12,.55);c=mix(c,lit*(1.-.22*smoothstep(.55,.9,n)),m*.85);
  vec2 q=floor(v.xz/(v.y+.35)*130.);float st=step(.9965,h2(q))*night*(1.-m);c+=st*(.5+.5*sin(T*2.+q.x));}gl_FragColor=vec4(c,1.);}`}));sky.frustumCulled=false;sky.renderOrder=-10;scene.add(sky);
  const t=new T3.DataTexture(RS,MX,MZ,T3.LuminanceFormat);t.unpackAlignment=1;t.minFilter=t.magFilter=T3.LinearFilter;t.needsUpdate=true;
  sea=new T3.Mesh(new T3.PlaneGeometry(2400,2400,1,1).rotateX(-PI/2),new T3.ShaderMaterial({uniforms:{...SKYU,m:{value:t},o:{value:new T3.Vector4(MAP.x0,MAP.z0,MX*MAP.c,MZ*MAP.c)},fc:{value:scene.fog.color},ff:{value:new T3.Vector2(120,400)},lt:{value:1}},vertexShader:'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
  fragmentShader:'precision highp float;varying vec3 w;uniform vec3 top,hor,sunC,sunD,fc;uniform vec4 o;uniform vec2 ff;uniform float night,T,lt;uniform sampler2D m;'+NOISE+`void main(){vec2 uv=(w.xz-o.xy)/o.zw;float s=-60.;if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.)s=(texture2D(m,uv).r*255.-128.)/2.;float dist=length(w-cameraPosition);
  float bank=fb(w.xz*.006);float dp=clamp((-s)/52.+(bank-.5)*.5,0.,1.);vec3 c=mix(vec3(.42,.83,.76),vec3(.09,.55,.62),smoothstep(0.,.45,dp));c=mix(c,vec3(.03,.27,.42),smoothstep(.4,1.,dp));c=mix(c,vec3(.12,.36,.33),smoothstep(.56,.7,fb(w.xz*.02+4.))*.45);
  float k=exp(-dist*.012);vec2 p=w.xz*.35;float a=ns(p+T*.5)+ns(p*2.3-T*.7)*.5,b=ns(p+9.-T*.45)+ns(p*2.1+T*.6+5.)*.5;vec3 n=normalize(vec3((a-.75)*.3,1.,(b-.75)*.3));vec3 v=normalize(cameraPosition-w);float f=pow(1.-max(dot(n,v),0.),4.);vec3 r=reflect(-v,n);c*=lt;c=mix(c,mix(hor,top,clamp(r.y*1.4,0.,1.)),.08+.6*f);c+=sunC*pow(max(dot(r,sunD),0.),180.)*1.3*(1.-night*.6);
  float fo=smoothstep(-3.6,-.2,s+sin(T*.8+w.x*.09+w.z*.07)*1.1)*smoothstep(.42,.7,ns(w.xz*.9+T*.3));c=mix(c,vec3(.97)*lt,fo*.75);c+=smoothstep(1.16,1.35,a)*.16*k*lt;gl_FragColor=vec4(mix(c,fc,smoothstep(ff.x,ff.y,dist)),1.);}`}));sea.position.y=WATER;sea.frustumCulled=false;scene.add(sea)}
const KEYS=[[0,0x0f1a48,0x2c3868,0x9db2ff,.42,.62],[5,0x14204e,0x54486f,0x93a4ee,.3,.42],[6.4,0x3d6fae,0xffb48a,0xffb27a,.7,.55],[8,0x3f92d8,0xcfe8ee,0xffe6bd,1,.62],[13,0x2f86d6,0xc4e8f2,0xfff4dc,1.08,.66],[17,0x3f8ed2,0xf2dfbb,0xffe0a4,1.02,.62],[19,0x3a5aa6,0xff9a6a,0xff9a55,.85,.55],[20.2,0x2a2f70,0xe0667e,0xe07a8a,.4,.46],[21.5,0x131f50,0x3a4076,0x9db2ff,.42,.62],[24,0x0f1a48,0x2c3868,0x9db2ff,.42,.62]];
const _c=new T3.Color,_d=new T3.Color;let rainK=0;
function setTime(h,cx,cy,cz){let i=0;while(KEYS[i+1][0]<h)i++;const a=KEYS[i],b=KEYS[i+1],t=(h-a[0])/(b[0]-a[0]),mix=(o,k)=>o.copy(_c.setHex(a[k])).lerp(_d.setHex(b[k]),t);
  mix(SKYU.top.value,1);mix(SKYU.hor.value,2);mix(SKYU.sunC.value,3);const g=_c.setRGB(.5,.55,.6);if(rainK){SKYU.top.value.lerp(g,rainK*.6);SKYU.hor.value.lerp(g,rainK*.5)}SKYU.cl.value=.42+rainK*.5;
  const nt=nightK.value=clamp(h<12?(6.8-h)/1.2:(h-18.9)/1.3,0,1),day=(h-6)/14.2,A=day>=0&&day<=1?day*PI:PI*.35;SKYU.sunD.value.set(Math.cos(A),Math.sin(A)*.9+.12,.42).normalize();
  sun.color.copy(SKYU.sunC.value);sun.intensity=lerp(a[4],b[4],t)*(1-rainK*.5);hemi.intensity=lerp(a[5],b[5],t);hemi.color.copy(SKYU.top.value).lerp(_c.setRGB(1,1,1),.55-.2*nt);hemi.groundColor.setRGB(.62-.4*nt,.55-.37*nt,.45-.2*nt);
  scene.fog.color.copy(SKYU.hor.value);scene.fog.far=VIEW;scene.fog.near=VIEW*(.35-rainK*.2);sea.material.uniforms.ff.value.set(scene.fog.near,scene.fog.far+120);sea.material.uniforms.lt.value=1-.8*nt-rainK*.2;
  M.win.color.setRGB(lerp(.2,1,nt),lerp(.31,.78,nt),lerp(.38,.42,nt));M.pool.opacity=nt*.55;M.pool.visible=nt>.02;M.glow.color.setScalar(.65+.35*nt);M.sign.color.setScalar(lerp(.82,1.15,nt));
  const q=2;sun.target.position.set(Math.round(cx/q)*q,0,Math.round(cz/q)*q);sun.position.copy(sun.target.position).addScaledVector(SKYU.sunD.value,120);sky.position.set(cx,cy-20,cz);sea.position.x=Math.round(cx/50)*50;sea.position.z=Math.round(cz/50)*50}
