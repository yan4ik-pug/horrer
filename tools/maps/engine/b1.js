// doors that break: node v2/b1.js map part parts      shots, a grenade, the knife, walking through, everything whole again after the round
const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';const M=+process.argv[2],PA=+(process.argv[3]||0),PN=+(process.argv[4]||1);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:580,height:276},hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(()=>{const f=performance.now.bind(performance);window.__rn=f});await require('../vt.js')(p);
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/testA.html');await p.waitForTimeout(1200);await p.evaluate(([M])=>{document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${M}"]`).click();document.querySelector(`#modeSel [data-g="1"]`).click();_T.R.render=()=>{};_T.R.compile=()=>{}},[M]);await p.waitForFunction(()=>_T.BM.m,null,{timeout:60000,polling:100});
await p.evaluate(()=>{document.getElementById('go').click();VT.on()});await p.waitForTimeout(150);
console.log(await p.evaluate(([PA,PN])=>{const T=_T,m=T.BM.m,P=T.P,D=m.dr.D,out=[],cnt={},rn=window.__rn,V3=T.V3,tm={shot:0,fly:0,boom:0};
 const st=s=>{for(let i=0;i<s*30;i++){T.freezeT=0;T.roundT=99;P.hp=100;P.alive=true;T.bots.forEach((b,k)=>{b.on=true;b.alive=true;b.hp=100;b.g.position.set(300+k*3,0,300);b.path=[];b.tgt=null});VT.step(33.3)}};
 const key=(k,v)=>window.dispatchEvent(new KeyboardEvent(v?'keydown':'keyup',{code:k})),sd=d=>(P.x-d.x)*d.nx+(P.z-d.z)*d.nz,bad=(k,d,x)=>{cnt[k]=(cnt[k]||0)+1;if(out.length<40)out.push(k+' door '+d.i+' ['+[d.x,d.y,d.z].map(v=>v.toFixed(1))+'] m'+d.m+(d.u?' gate':'')+(d.c?' closet':'')+' '+x)};
 const at=(d,s)=>{P.x=d.x+d.nx*s;P.z=d.z+d.nz*s;P.y=d.y;P.vy=0};st(.2);T.v2dreset();const BX0=m.BX.slice(),DQ0=m.dq.slice(),shots={0:[],1:[],2:[]},open={0:[],1:[],2:[]},left={0:[],1:[],2:[]};
 const W0=T.W[0],shoot=(x0,y0,z0,x,y,z,w=W0)=>{const o=new V3(x0,y0,z0),d=new V3(x-x0,y-y0,z-z0).normalize(),t=rn();T.bullet(o,d,w,0,new Map(),[],1);tm.shot=Math.max(tm.shot,rn()-t);return d};
 const clean=()=>{T.v2dreset();let n=0;for(let i=0;i<m.BX.length;i++)if(Math.abs(m.BX[i]-BX0[i])>1e-4)n++;for(let i=0;i<m.dq.length;i++)if(m.dq[i]!==DQ0[i])n++;if(T.V2BK.L.length||T.V2BK.fl.length||D.some(d=>d.br||d.hl||d.L.some(q=>q.B)))n+=1000;return n};
 const rest=(d,w)=>{for(const b of T.V2BK.L){for(let i=0;i<b.F32.length;i++)if(!(i%8<3))continue;else if(!Number.isFinite(b.F32[i])){bad('NaN',d,w);break}for(const f of b.rs||[]){if(!Number.isFinite(f.x+f.y+f.z)){bad('NaN piece',d,w);break}if(T.v2in(f.x,f.z,f.y+.06))bad('piece in a wall',d,w+' '+[f.x,f.y,f.z].map(v=>v.toFixed(2)));if(f.y<d.y-6||Math.hypot(f.x-d.x,f.z-d.z)>9)bad('piece far',d,w+' '+[f.x,f.y,f.z].map(v=>v.toFixed(2)))}}};
 let nd=0;for(const d of D){if(d.i%PN!==PA)continue;nd++;const kd=d.u?2:d.m==2?1:0,free=s=>{const h=T.v2ray(d.x+d.nx*s*.35,d.y+1.2,d.z+d.nz*s*.35,d.nx*s,0,d.nz*s,20);return h<0?20:h+.35};const s=free(1)>=Math.min(2.2,free(-1))?1:-1,D_=Math.min(2.6,free(s)-.45);
  if(d.a)T.v2dgo(d,0,null,true);
  // 1 shots at one place
  at(d,s*D_);const B=m.BX,q=d.L[0],o=q.k*12,pt=(q,u,y)=>{const o=q.k*12;return[B[o]+B[o+4]*u*B[o+2],d.y+y,B[o+1]-B[o+5]*u*B[o+2]]},g=pt(q,.35,1.45);let n=0;const e0=T.v2ray(P.x,P.y+1.6,P.z,...(()=>{const v=new V3(g[0]-P.x,g[1]-P.y-1.6,g[2]-P.z).normalize();return[v.x,v.y,v.z]})(),30);
  if(e0<0||e0>D_*1.5)bad('nothing hit',d,'ray '+e0.toFixed(2)+' of '+D_.toFixed(2));
  while(n<40&&!(q.B&&q.B.n<q.B.F.p.length)){const v=shoot(P.x,P.y+1.6,P.z,...g);n++;st(.04)}shots[kd].push(n);
  if(q.B&&q.B.n<q.B.F.p.length){const v=new V3(g[0]-P.x,g[1]-P.y-1.6,g[2]-P.z).normalize(),h=T.v2ray(P.x,P.y+1.6,P.z,v.x,v.y,v.z,30);if(h>=0&&h<e0+.12&&T.v2ray(P.x,P.y+1.6,P.z,v.x,v.y,v.z,30)===e0)bad('hole is shut',d,'')}else bad('not broken',d,'after '+n);
  // 2 shoot it all away
  let k=0;for(let r=0;r<14&&d.L.some(q=>!q.B||q.B.n);r++)for(const q of d.L)for(const u of [-.86,-.5,-.12,.25,.6,.88])for(const y of [.3,.75,1.2,1.65,2.05]){if(q.B&&!q.B.n)continue;const g=pt(q,u,y);if(y>d.h)continue;shoot(P.x,P.y+1.6,P.z,...g);k++;if(k%8==0)st(.04)}open[kd].push(k);st(2.2);rest(d,'shots');
  for(let i=0;i<3;i++){const t=rn();VT.step(16);tm.fly=Math.max(tm.fly,rn()-t)}
  at(d,s*Math.min(D_,1.5));P.yaw=Math.atan2(d.nx*s,d.nz*s);st(.1);key('KeyW',true);st(1);key('KeyW',false);if(sd(d)*s>.1&&!d.u)bad('no way through (shots)',d,'he '+(sd(d)*s).toFixed(2)+' left '+d.L.map(q=>q.B?q.B.n:'all'));
  let c=clean();if(c)bad('reset',d,c);
  // 3 a grenade
  if(d.a)T.v2dgo(d,0,null,true);{at(d,s*D_);const t=rn();T.boomF({x:d.x+d.nx*s*.9,y:d.y+.15,z:d.z+d.nz*s*.9},7,110,P);tm.boom=Math.max(tm.boom,rn()-t)}st(2.6);rest(d,'grenade');left[kd].push(d.L.map(q=>q.B?q.B.n/q.B.F.p.length:1).reduce((a,b)=>a+b,0)/d.L.length);
  at(d,s*Math.min(D_,1.5));P.yaw=Math.atan2(d.nx*s,d.nz*s);st(.1);key('KeyW',true);st(1);key('KeyW',false);if(sd(d)*s>.1)bad('no way through (grenade)',d,'he '+(sd(d)*s).toFixed(2)+' left '+d.L.map(q=>q.B?q.B.n:'all'));
  c=clean();if(c)bad('reset 2',d,c)}
 const av=a=>a.length?(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1)+' ('+Math.min(...a).toFixed(1)+'..'+Math.max(...a).toFixed(1)+')':'-';
 return 'doors '+nd+' '+JSON.stringify(cnt)+'\n shots to the first hole: wood '+av(shots[0])+' steel '+av(shots[1])+' gate '+av(shots[2])+'\n shots for all: '+av(open[0])+' | '+av(open[1])+' | '+av(open[2])+'\n left after a grenade: '+av(left[0])+' | '+av(left[1])+' | '+av(left[2])+'\n worst ms: shot '+tm.shot.toFixed(1)+' grenade '+tm.boom.toFixed(1)+' frame '+tm.fly.toFixed(1)+'\n'+out.join('\n')},[PA,PN]));
console.log((await p.evaluate(()=>[...new Set(VT.errs)].slice(0,5))).join('\n'));await b.close()})()
