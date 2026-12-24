// doors that break, part 2: running through, fire, other players, bots see through holes, marks: node v2/b2.js map
const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';const M=+process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:580,height:276},hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log('ERR',e.message));await require('../vt.js')(p);
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/testA.html');await p.waitForTimeout(1200);await p.evaluate(([M])=>{document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${M}"]`).click();document.querySelector(`#modeSel [data-g="1"]`).click();_T.R.render=()=>{};_T.R.compile=()=>{}},[M]);await p.waitForFunction(()=>_T.BM.m,null,{timeout:60000,polling:100});
await p.evaluate(()=>{document.getElementById('go').click();VT.on()});await p.waitForTimeout(150);
console.log(await p.evaluate(()=>{const T=_T,m=T.BM.m,P=T.P,D=m.dr.D,out=[],V3=T.V3;
 const st=(s,keep)=>{for(let i=0;i<s*30;i++){T.freezeT=0;T.roundT=99;P.hp=100;P.alive=true;if(!keep)T.bots.forEach((b,k)=>{b.on=true;b.alive=true;b.hp=100;b.g.position.set(300+k*3,0,300);b.path=[];b.tgt=null});VT.step(33.3)}};
 const key=(k,v)=>window.dispatchEvent(new KeyboardEvent(v?'keydown':'keyup',{code:k})),sd=d=>(P.x-d.x)*d.nx+(P.z-d.z)*d.nz,free=(d,s)=>{const h=T.v2ray(d.x+d.nx*s*.35,d.y+1.2,d.z+d.nz*s*.35,d.nx*s,0,d.nz*s,20);return h<0?20:h+.35},at=(d,s)=>{P.x=d.x+d.nx*s;P.z=d.z+d.nz*s;P.y=d.y;P.vy=0};
 const wood=D.filter(d=>d.m==1&&!d.u&&Math.max(free(d,1),free(d,-1))>3);st(.2);T.v2dreset();
 for(const d of wood.slice(0,40).filter((_,i)=>i%5==0)){const s=free(d,1)>3?1:-1;if(d.a)T.v2dgo(d,0,null,true);
  // half of the pieces are shot out, then run into it
  for(const q of d.L){const b=T.v2bget(d,q),L=[];for(let i=0;i<b.F.p.length;i++)if(i%2)L.push(i);T.v2bout(b,L,-d.nx*s*2,.5,-d.nz*s*2,1.5,null,P)}
  at(d,s*2);P.yaw=Math.atan2(d.nx*s,d.nz*s);st(.1);const n0=d.L.map(q=>q.B.n);key('KeyW',true);st(1.1);key('KeyW',false);out.push('run door '+d.i+' pieces '+n0+' -> '+d.L.map(q=>q.B.n)+' he '+(sd(d)*s).toFixed(2));T.v2dreset()}
 // fire next to a door
 {const d=wood[0],s=free(d,1)>3?1:-1;if(d.a)T.v2dgo(d,0,null,true);at(d,s*8);const l=[];for(let i=0;i<24;i++){T.v2dburn(d.x+d.nx*s*.8,d.y,d.z+d.nz*s*.8,2.2);if(i%6==5)l.push(d.L.map(q=>q.B?q.B.n:'-').join('/'))}out.push('fire: '+l.join(' '));T.v2dreset()}
 // events for the others: break here, wind back, play them
 {const d=wood[1],q=d.L[0];if(d.a)T.v2dgo(d,0,null,true);const b=T.v2bget(d,q);T.v2bout(b,[1,2,5],1,1,1,1,null,P);const ev=JSON.parse(JSON.stringify(T.V2DS.ev)),al=[...b.al].join('');T.v2dreset();T.v2dnet('x'+Math.random(),ev.concat([[d.i,5,1e6,0,'zz',NaN,'a'],[d.i,5,1e6+1,7,'ff',0,0],[9999,5,1e6+2,0,'00',0,0],[d.i,5,1e6+3,0,null,0,0]]));const q2=d.L[0].B;out.push('net '+JSON.stringify(ev)+' same '+(q2&&[...q2.al].join('')===al)+' '+(q2?[...q2.al].join(''):''));T.v2dreset()}
 // sight through a hole
 {const d=wood[2],q=d.L[0],s=free(d,1)>3?1:-1;if(d.a)T.v2dgo(d,0,null,true);const B=m.BX,o=q.k*12,x=B[o],z=B[o+1],y=d.y+1.2,r=()=>T.v2ray(x+d.nx*s*1.5,y,z+d.nz*s*1.5,-d.nx*s,0,-d.nz*s,3,1);const a=r(),b=T.v2bget(d,q);T.v2bout(b,[...b.al.keys()].filter(i=>b.F.p[i].y0<1.7&&b.F.p[i].y1>.7),1,1,1,1,null,P);out.push('sight before '+a.toFixed(2)+' after '+r().toFixed(2));T.v2dreset()}
 return out.join('\n')}));
console.log((await p.evaluate(()=>[...new Set(VT.errs)].slice(0,5))).join('\n'));await b.close()})()
