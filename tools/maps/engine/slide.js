// how far the planted feet slide: node slide.js page
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--disable-gpu-vsync']});const p=await b.newPage({viewport:{width:200,height:200},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+(process.argv[2]||'testA.html'));await p.waitForFunction(()=>window._T&&_T.AG,null,{timeout:40000});
const d=await p.evaluate(()=>{window.__hold=1;const T=_T;const Gp=Object.getPrototypeOf(T.bots[0].g).constructor;const out=[];const S=new THREE.Scene();
 for(const [SP,DR,cr] of [[4.4,0,0],[4.4,45,0],[2.2,90,0],[2.2,-90,0],[2.2,180,0],[1.4,0,1],[2.2,90,1]]){const g=new Gp();S.add(g);const m=T.buildModel(g,T.AG[0],0);const b=Object.assign({g,crv:0,crT:cr,fl:0,kk:0,rl:0,aim:.3,thT:0,blind:0},m);const dt=1/60,a=DR*Math.PI/180;const v=[new THREE.Vector3(),new THREE.Vector3()],o=[null,null],sl=[[],[]],er=[[],[]];
  for(let i=0;i<360;i++){g.position.x+=Math.sin(a)*SP*dt;g.position.z-=Math.cos(a)*SP*dt;T.pose(b,dt);g.updateMatrixWorld(true);if(i<90)continue;for(let k=0;k<2;k++){const f=b.ft[k];b.feet[k].getWorldPosition(v[k]);if(!(f.s>0)&&o[k]&&o[k].st&&Math.abs(f.p-o[k].p)<.004)sl[k].push(Math.hypot(v[k].x-o[k].x,v[k].z-o[k].z)/dt);if(!(f.s>0)){const w=T.pt?0:0;er[k].push(Math.hypot(v[k].x-f.x,v[k].z-f.z))}o[k]={x:v[k].x,z:v[k].z,st:!(f.s>0),p:f.p}}}
  const q=(L,u)=>{L.sort((x,y)=>x-y);return L.length?+L[Math.min(L.length-1,Math.floor(L.length*u))].toFixed(3):null};out.push([SP,DR,cr,'L',q(sl[0],.5),q(sl[0],.95),'R',q(sl[1],.5),q(sl[1],.95),'off',q(er[0],.95),q(er[1],.95)].join(' '))}
 return out});console.log(d.join('\n'));await b.close()})()
