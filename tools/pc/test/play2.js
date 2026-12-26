// all keys and the mouse of a match on a computer, one after another: node pc/play2.js [map] [prog]   (prog = as in the program for Windows)
const {chromium}=require('playwright'),path=require('path');const [,,MAP='0',PROG='',PART='ab']=process.argv;
const t0=Date.now(),L=(...a)=>console.log(((Date.now()-t0)/1000).toFixed(1),...a);let bad=0;const ok=(c,...a)=>{if(!c)bad++;L(c?'ok  ':'BAD ',...a)};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader']});const c=await b.newContext({viewport:{width:1280,height:720},deviceScaleFactor:1});const p=await c.newPage();const E=[];p.on('pageerror',e=>E.push(e.message.slice(0,200)));
 await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,'..',u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
 await p.addInitScript(([M,PG])=>{window.SITE=1;if(PG)window.PC={v:1,quit(){window.__q=1},full(){window.__f=(window.__f||0)+1},isFull:()=>!!((window.__f||0)%2),update(){window.__u=1},onFull(){},onUpd(){}};window.__mm=[];addEventListener('mousemove',e=>{if(document.pointerLockElement)window.__mm.push([e.movementX,e.movementY])},true);
  localStorage.setItem('shturm',JSON.stringify({inv:[64,78,136,63,70],equip:[0,1,64,78,136],money:99999,gold:900,gift6:1,gift7:1,gift8:1,gift9:1,gift10:1,xp:4000,set:{fps:true,dq:.3},mp:+M}));localStorage.shtAcc=JSON.stringify({n:'Тест',id:'90000001',a:1});sessionStorage.shtAsk=1},[MAP,PROG]);
 const w=ms=>p.waitForTimeout(ms),K=p.keyboard,ev=(f,a)=>p.evaluate(f,a),st=()=>ev(()=>{const T=_T,P=T.P;return{s:T.state,lock:!!document.pointerLockElement,x:+P.x.toFixed(2),z:+P.z.toFixed(2),y:+P.y.toFixed(2),yaw:+P.yaw.toFixed(3),pit:+P.pitch.toFixed(3),wi:T.wi,hp:P.hp,cr:P.cr||0,nd:document.getElementById('nades').textContent,menu:getComputedStyle(document.getElementById('menu')).display}});
 await p.goto('https://game.test/testA.html');await p.waitForFunction(()=>window._T&&_T.BM&&_T.BM.m&&_T.GNP.ok,null,{timeout:25000});await w(500);await ev(()=>{document.getElementById('giftPop')?.remove();document.querySelector('#tabs [data-p=pPlay]').click();document.querySelector('#modeSel [data-g="1"]').click()});
 await p.click('.go2');await p.waitForFunction(()=>_T.state==='play'&&!_T.ML.on&&!_T.TI.on,null,{timeout:30000,polling:200});await w(500);
 await ev(()=>{const T=_T;T.freezeT=.05;T.bots.forEach(b=>{b.on=false;b.g.visible=false;b.alive=false});T.nades=1;T.smk=1;T.fls=1;T.mol=1;T.money=9000;T.P.hp=1e6});await w(500);
 let a=await st(),q;ok(a.lock,'mouse belongs to the match',JSON.stringify(a));
 if(PART.includes('a')){
 // the weapons
 await ev(()=>{const T=_T;T.prim=0;T.slot=0;T.setW()});await w(200);const pri=(await st()).wi;await K.press('Digit3');await w(250);const kn=(await st()).wi;await K.press('Digit2');await w(250);const pi=(await st()).wi;await K.press('Digit1');await w(250);const ri=(await st()).wi;ok(kn==5&&pi!=kn,'1 2 3:',ri,pi,kn,'at the start',pri);
 await K.press('KeyQ');await w(250);q=(await st()).wi;ok(q==pi,'Q back to the pistol',q);await K.press('KeyQ');await w(250);q=(await st()).wi;ok(q==ri,'Q again',q);
 await p.mouse.wheel(0,120);await w(300);q=(await st()).wi;ok(q==pi,'wheel down',q);await p.mouse.wheel(0,120);await w(300);q=(await st()).wi;ok(q==kn,'wheel down',q);await p.mouse.wheel(0,-120);await w(300);q=(await st()).wi;ok(q==pi,'wheel up',q);await ev(()=>{const T=_T;T.prim=T.sec;T.slot=0;T.setW()});await w(200);await p.mouse.wheel(0,120);await w(300);q=(await st()).wi;ok(q==kn,'only a pistol, wheel down: knife',q);await K.press('KeyQ');await w(250);q=(await st()).wi;ok(q==pi,'Q: pistol',q);await K.press('KeyQ');await w(250);q=(await st()).wi;ok(q==kn,'Q: knife',q);
 // grenades
 a=(await st()).nd;await K.press('Digit4');await w(250);q=(await st()).nd;ok(a!=q&&/▸/.test(q),'4:',a,'->',q);const n0=await ev(()=>_T.nadeL.length);await K.press('KeyG');await w(700);const n1=await ev(()=>_T.nadeL.length+_T.fxs?.length*0);q=(await st()).nd;ok(q!==(a),'G threw, left:',q,n0,n1);
 // moving
 a=await st();await K.down('KeyW');await w(700);await K.up('KeyW');q=await st();ok(Math.hypot(q.x-a.x,q.z-a.z)>.3,'W',Math.hypot(q.x-a.x,q.z-a.z).toFixed(2));a=q;await K.down('KeyD');await w(500);await K.up('KeyD');q=await st();ok(Math.hypot(q.x-a.x,q.z-a.z)>.2,'D',Math.hypot(q.x-a.x,q.z-a.z).toFixed(2));
 a=q;await K.press('Space');let my=0;for(let i=0;i<8;i++){await w(60);my=Math.max(my,(await st()).y)}ok(my>a.y+.3,'jump',(my-a.y).toFixed(2));await w(500);
 // the mouse: several steps, the view must turn by the sum of them
 await ev(()=>{window.__mm=[]});await p.mouse.move(640,360);await w(100);a=await st();await ev(()=>{window.__mm=[]});for(let i=1;i<=5;i++){await p.mouse.move(640+i*20,360+i*4);await w(40)}await w(200);q=await st();const mm=await ev(()=>window.__mm);const sx=mm.reduce((s,m)=>s+m[0],0);L('mouse (this browser has no real one: every step comes back)',mm.length,(a.yaw-q.yaw).toFixed(3),(q.pit-a.pit).toFixed(3));
 // fire, scope
 const am=()=>ev(()=>_T.ammo[_T.wi]);await K.press('Digit1');await w(600);await K.press('Digit2');await w(900);let m0=await am();await p.mouse.down();await w(200);await p.mouse.up();await w(300);q=await am();ok(q<m0,'left button',m0,q);await K.press('KeyR');await w(300);ok(await ev(()=>_T.reloadT>0),'R');await w(2600);
 }
 if(PART.includes('b')){
 // Tab, E, B, Esc
 await K.down('Tab');await w(200);let v=await ev(()=>getComputedStyle(_T.SB?document.getElementById('sb')||document.body:document.body).display);await K.up('Tab');L('tab',v);
 await K.press('KeyB');await w(400);v=await ev(()=>({o:document.getElementById('buyO')?.className||document.getElementById('buyO')?.style.display,l:!!document.pointerLockElement}));L('B',JSON.stringify(v));ok(!v.l,'the mouse is free in the shop');await K.press('Escape');await w(700);q=await st();ok(q.s=='play'&&q.lock&&q.menu=='none','Esc closes the shop only',JSON.stringify([q.s,q.lock,q.menu]));
 await K.press('Escape');await w(500);q=await st();ok(q.s=='pause'&&!q.lock&&q.menu!='none','Esc: pause',JSON.stringify([q.s,q.lock,q.menu]));
 if(PROG){await K.press('Escape');await w(700);q=await st();ok(q.s=='play'&&q.lock&&q.menu=='none','Esc: back into the match',JSON.stringify([q.s,q.lock,q.menu]));await K.press('Escape');await w(400)}
 await ev(()=>document.querySelector('#tabs [data-p=pSet]').click());await w(200);await K.press('Escape');await w(300);q=await st();L('Esc in the settings',q.s,q.menu);if(q.s!='play'){await ev(()=>document.querySelector('#tabs [data-p=pPlay]').click());await w(200);await p.click('.go2');await w(1500)}q=await st();ok(q.s=='play'&&q.lock,'goes on',JSON.stringify([q.s,q.lock]));
 // another window
 await K.down('KeyW');await ev(()=>window.dispatchEvent(new Event('blur')));await w(300);ok(await ev(()=>!_T.keys.KeyW),'keys let go when another window comes');await K.up('KeyW');
 if(PROG){await K.press('Escape');await w(500);const x=await p.$('#pcX');ok(!!x,'the way out is there');if(x){await x.click();await w(200);ok(await ev(()=>!window.__q),'asks first',await ev(()=>document.getElementById('pcX').textContent));await x.click();await w(200);ok(await ev(()=>!!window.__q),'quits')}}
 }
 L(bad?'BAD: '+bad:'ALL OK',JSON.stringify(E));await b.close()})().catch(e=>{L('FAIL',e.message.slice(0,400),e.stack.split('\n').slice(-2).join(' '));process.exit(1)});
