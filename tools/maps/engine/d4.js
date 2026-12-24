// doors and people in the way: node v2/d4.js map
const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';const M=+process.argv[2],pg=process.argv[3]||'testA.html';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const p=await b.newPage({viewport:{width:580,height:276},hasTouch:true,isMobile:true});p.on('pageerror',e=>console.log('ERR',e.message));await require('../vt.js')(p);
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+pg);await p.waitForTimeout(1200);await p.evaluate(([M])=>{document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${M}"]`).click();document.querySelector(`#modeSel [data-g="1"]`).click();_T.R.render=()=>{};_T.R.compile=()=>{}},[M]);await p.waitForFunction(()=>_T.BM.m,null,{timeout:60000,polling:100});
await p.evaluate(()=>{document.getElementById('go').click();VT.on()});await p.waitForTimeout(150);
console.log(await p.evaluate(()=>{const T=_T,m=T.BM.m,P=T.P,D=m.dr.D,out=[],st=(s)=>{for(let i=0;i<s*30;i++){T.freezeT=0;T.roundT=99;P.hp=100;T.bots.forEach((b,k)=>{b.on=true;b.alive=true;b.hp=100;b.g.position.set(300+k*3,0,300);b.path=[];b.tgt=null});VT.step(33.3)}};
 const key=(k,v)=>window.dispatchEvent(new KeyboardEvent(v?'keydown':'keyup',{code:k})),at=(d,s,u=0)=>{P.x=d.x+d.nx*s+d.nz*u;P.z=d.z+d.nz*s-d.nx*u;P.y=d.y;P.vy=0},sd=d=>(P.x-d.x)*d.nx+(P.z-d.z)*d.nz,side=d=>(P.x-d.x)*d.nz-(P.z-d.z)*d.nx;let nc=0;const cnt={};const bad=(k,d,x)=>{cnt[k]=(cnt[k]||0)+1;if(out.length<40)out.push(k+' door '+d.i+' ['+[d.x,d.y,d.z].map(v=>v.toFixed(1))+'] W '+d.W+' ai '+d.ai.toFixed(2)+' ao '+d.ao.toFixed(2)+' '+x)};
 st(.3);T.v2dreset();
 for(const d of D){
  // 1 somebody in a closet, the door is shut, opened from inside, he walks out
  if(d.c&&d.ai){nc++;T.v2dgo(d,1,null,true);const c=d.c,cx=(c[0]+c[1])/2,cz=(c[4]+c[5])/2,s=(cx-d.x)*d.nx+(cz-d.z)*d.nz;at(d,s*1.0,0);st(.3);const s1=sd(d);T.v2dgo(d,0);st(2.2);const a1=d.a,s2=sd(d);if(a1!==0)bad('shut-in',d,'angle '+a1.toFixed(2)+' he at '+s2.toFixed(2)+' (was '+s1.toFixed(2)+') deep '+s.toFixed(2)+' gh '+d.gh);
   if(d.to===0)T.v2duse(d,P,P);st(1.4);if(Math.abs(d.a)<1.2)bad('from inside',d,'angle '+d.a.toFixed(2)+' he '+sd(d).toFixed(2)+' '+side(d).toFixed(2)+' gh '+d.gh);P.yaw=Math.atan2(-d.nx,-d.nz);key('KeyW',true);st(.9);key('KeyW',false);if(sd(d)<.3){const s3=sd(d),u3=side(d);bad('walk out',d,'he '+s3.toFixed(2)+' '+u3.toFixed(2)+' angle '+d.a.toFixed(2))}}
  // 2 somebody in the opening while it is being shut: it comes back
  T.v2dgo(d,d.ai?1:-1,null,true);at(d,0,0);st(.2);T.v2dgo(d,0);st(1.9);{const s=Math.abs(sd(d));if(s<.25&&Math.abs(d.a)<.9)bad('squeezed',d,'angle '+d.a.toFixed(2)+' he '+sd(d).toFixed(2)+' '+side(d).toFixed(2))}
  // 3 walk against the shut door from outside: opens and lets in
  T.v2dgo(d,0,null,true);at(d,1.7,0);P.yaw=Math.atan2(d.nx,d.nz);st(.1);key('KeyW',true);st(1.5);key('KeyW',false);const s=sd(d);if(s>(d.ai?-.15:.9)&&!(d.c&&!d.ai))bad('walk in',d,'he '+s.toFixed(2)+' '+side(d).toFixed(2)+' angle '+d.a.toFixed(2)+' to '+d.to)}
 T.v2dreset();const w=D.filter(d=>d.to!==d.s||Math.abs(d.a-(d.s>0?d.ai:d.s<0?-d.ao:0))>.01).length;return 'doors '+D.length+' closets tested '+nc+' wrong after reset '+w+' '+JSON.stringify(cnt)+'\n'+out.join('\n')}));
console.log((await p.evaluate(()=>VT.errs.slice(0,5))).join('\n'));await b.close()})()
