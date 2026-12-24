// hits of the knife: node tkn.js page map
const {chromium}=require('playwright');const path=require('path');const S='/tmp/claude-0/s/820588600785/scratchpad';const PG=process.argv[2]||'testA.html',MP=process.argv[3]||'0';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--disable-gpu-vsync']});const p=await b.newPage({viewport:{width:580,height:276},hasTouch:true,isMobile:true});const errs=[];p.on('pageerror',e=>errs.push(e.message));await require('./vt.js')(p,0);
await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB|old)\.html$/.test(u)||u.startsWith('/n/')?path.join(S,u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
await p.goto('https://game.test/'+PG);await p.waitForTimeout(900);await p.evaluate(m=>{document.getElementById('giftPop')?.remove();document.getElementById('menu').style.display='grid';document.querySelector(`#mapSel [data-m="${m}"]`).click();document.querySelector('#modeSel [data-g="1"]').click()},MP);await p.waitForFunction(()=>_T.BM.m,null,{timeout:60000,polling:100});
await p.evaluate(()=>{document.getElementById('go').click();VT.on()});await p.waitForTimeout(150);
const r=await p.evaluate(()=>{const T=window.T=_T,P=T.P,out=[];T.R.render=()=>{};const E=T.bots.filter(b=>b.team==1),e=E[0];T.bots.forEach(b=>{b.on=b===e;if(b!==e)b.g.visible=false});
 const st=n=>{for(let i=0;i<n;i++){T.freezeT=0;P.hp=100;P.alive=true;T.bots.forEach(b=>{if(b!==e)b.on=false});VT.step(16.67)}};T.slot=2;T.setW();
 const put=(d,side,yaw)=>{P.x=3;P.z=46;P.y=P.y;P.yaw=0;P.pitch=-.12;e.alive=true;e.on=true;e.hp=100;e.armor=0;e.target=null;e.lastSeen=null;e.g.position.set(3+side,P.y,46-d);e.g.rotation.y=yaw};
 const hold=(d,side,yaw,n)=>{for(let i=0;i<n;i++){const hp=e.hp,al=e.alive;e.g.position.set(3+side,P.y,46-d);e.g.rotation.y=yaw;P.x=3;P.z=46;P.yaw=0;P.pitch=-.12;T.freezeT=0;T.bots.forEach(b=>{if(b!==e){b.on=false;b.alive=false;b.target=null}});VT.step(16.67);if(!e.alive)break}};
 st(60);
 const run=(name,d,side,yaw,strong)=>{put(d,side,yaw);T.fireT=0;hold(d,side,yaw,75);e.hp=100;e.alive=true;const n0=T.NET?T.NET.sh:0;if(strong)T.toggleScope();else T.shoot();const h1=e.hp;hold(d,side,yaw,30);out.push(name+': hp '+h1+' -> '+Math.round(e.hp)+' alive '+e.alive)};
 run('light front 1.2 m',1.2,0,Math.PI,0);run('light from behind',1.2,0,0,0);run('light beside 0.6 m at 1.6',1.6,.6,Math.PI,0);run('light far 3 m',3,0,Math.PI,0);run('light 90° beside',.3,1.2,Math.PI,0);
 run('strong front',1.4,0,Math.PI,1);run('strong behind',1.4,0,0,1);run('strong far',3,0,Math.PI,1);
 // rate
 let c=0,k=T.KNT;put(5,0,0);T.fireT=0;const seq=[];for(let i=0;i<360;i++){const f0=T.fireT;T.shoot();if(T.fireT>f0+.1)seq.push(T.KNI);VT.step(16.67)}out.push('strokes in 6 s '+seq.length+' '+seq.join(''));
 out.push('button '+document.getElementById('bScope').textContent);T.slot=0;T.setW();out.push('button '+document.getElementById('bScope').textContent);T.toggleScope();out.push('scoped '+T.scoped);return out});
console.log(r.join('\n'));console.log(JSON.stringify([...new Set(errs)].slice(0,4)),JSON.stringify(await p.evaluate(()=>[...new Set(VT.errs||[])].slice(0,4))));await b.close()})().catch(e=>{console.log('ERR',e.message.slice(0,500));process.exit(1)})
