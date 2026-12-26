// two players and the author's program side by side: node net/ban1.js out_dir program.html
const two=require('./two.js'),br=require('./broker.js');const S=process.argv[2],F=process.argv[3];
(async()=>{let bad=0;const T=(n,v)=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n)};const G=await two({n:2,vp:{width:812,height:375}});const [H,J]=G.P;
 const c=await G.b.newContext({viewport:{width:1200,height:700}});await br(c,{});const A=await c.newPage();A.on('pageerror',e=>console.log('ERR',e.message.slice(0,300)));await A.goto('file://'+F);
 const see=(p,t)=>p.waitForFunction(t=>document.body.innerText.includes(t),t,{timeout:15000}).then(()=>1,()=>0),row=n=>A.locator('#L .p',{hasText:n}),btn=t=>A.locator('#R button',{hasText:t}).first();
 const st=p=>p.evaluate(()=>({on:_T.ON.on,n:_T.ON.H.size,b:!!document.getElementById('banB'),sheet:document.querySelector('#banS.on')?.textContent||document.querySelector('#onS.on')?.textContent||'',mark:localStorage.shtBan})),clr=p=>p.evaluate(()=>document.querySelectorAll('.sht.on').forEach(e=>e.classList.remove('on')));
 T('both players seen',await see(A,'Соняшник')&&await see(A,'Вітер')&&await see(A,'Онлайн: 2'));
 await G.room();T('state seen',await see(A,'У кімнаті з другом'));await G.w(2000);
 await row('Вітер').click();await A.screenshot({path:S+'/p1.png'});await btn('Вигнати').click();await G.w(1500);let b=await st(J),a=await st(H);T('thrown out of the room only',b.on==0&&/вигнав/.test(b.sheet)&&!b.b);await clr(J);
 await J.evaluate(c=>_T.onJoin(c),G.code);await H.waitForFunction(()=>_T.ON.H.size==2,null,{timeout:15000});T('may come back',1);
 await A.fill('#why','Чіти <b>x</b>');const t=Date.now();await btn('Заблокувати назавжди').click();await J.waitForFunction(()=>_T.ON.on==0,null,{timeout:8000});console.log('ban took',Date.now()-t,'ms');b=await st(J);T('banned at once',b.b&&/Чіти <b>x/.test(b.sheet)&&b.mark=='10000002');await G.w(1500);a=await st(H);T('host room lives',a.on==1&&a.n==1);
 await A.screenshot({path:S+'/p2.png'});await clr(J);await J.evaluate(c=>_T.onJoin(c),G.code);b=await st(J);T('cannot join',b.on==0&&!!b.sheet);
 await clr(J);await J.evaluate(()=>document.getElementById('go').click());await G.w(500);T('no play with bots',await J.evaluate(()=>_T.state==='menu'&&!_T.ML.on&&!!document.querySelector('#banS.on')));
 // a phone that hides the list from itself
 await J.evaluate(()=>{BAN.L={};localStorage.removeItem('shtBan')});await J.evaluate(c=>_T.onJoin(c),G.code);await G.w(4000);a=await st(H);b=await st(J);T('host turns away',a.n==1&&b.on==0);
 // a forged and a stale list
 T('forged list refused',await H.evaluate(async()=>{const n=BAN.n,o=JSON.parse(BAN.m);await banTake(JSON.stringify({d:o.d.replace('"b":{','"b":{"10000001":{},').replace(/"n":\d+/,'"n":99999999999999'),s:o.s}));return BAN.n===n}));
 // the list from phone to phone: the host knows nothing, the servers are silent
 const m=await J.evaluate(()=>BAN.m);await H.evaluate(()=>{banNet(0);Object.assign(BAN,{L:{},n:0,m:''})});await J.evaluate(()=>{BAN.L={}});await J.evaluate(c=>_T.onJoin(c),G.code);await G.w(4000);T('list passed from phone to phone',await H.evaluate(m=>BAN.m===m&&!!banOf('10000002'),m));a=await st(H);T('and used',a.n==1);
 await H.evaluate(()=>banNet(1));await clr(J);await A.reload();T('program remembers',await see(A,'Заблоковано'));await G.w(4000);await row('Вітер').click();await btn('Розблокувати').click();await J.waitForFunction(()=>!document.getElementById('banB'),null,{timeout:8000}).catch(()=>{});await G.w(500);b=await st(J);T('unbanned at once',!b.b&&!b.mark);
 await J.evaluate(c=>_T.onJoin(c),G.code);T('plays again',await H.waitForFunction(()=>_T.ON.H.size==2,null,{timeout:15000}).then(()=>1,()=>0));
 const c2=await G.b.newContext();await br(c2,{});const A2=await c2.newPage();await A2.goto('file://'+F);T('new computer sees all',await see(A2,'Вітер')&&await see(A2,'Соняшник'));
 console.log('ERR',JSON.stringify(G.errs()),bad?'BAD '+bad:'ALL OK');await G.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1)});
