// bans in the room: node net/ban1.js out_dir (testA.html must put banLoad, banUI and ACC on window)
const two=require('./two.js');const S=process.argv[2];
let G0=[{},{}];const list=(i)=>JSON.stringify({v:1,bans:G0[i]});
(async()=>{const T=(n,v)=>console.log(v?'ok  ':'FAIL',n);const G=await two({n:2,vp:{width:812,height:375},dpr:1});const [H,J]=G.P;
 for(const i of [0,1])await G.P[i].c.route('https://raw.githubusercontent.com/**',r=>r.fulfill({body:list(i),headers:{'access-control-allow-origin':'*'},contentType:'text/plain'}));
 await G.room();const st=p=>p.evaluate(()=>({on:_T.ON.on,n:_T.ON.H.size,b:!!document.getElementById('banB'),sheet:document.querySelector('#banS.on')?.textContent||document.querySelector('#onS.on')?.textContent||'',met:localStorage.shtMet,mark:localStorage.shtBan}));
 let a=await st(H),b=await st(J);T('room joined',a.n==2&&b.n==2);T('met both ways',/10000002/.test(a.met)&&/10000001/.test(b.met));await H.screenshot({path:S+'/room.png'});
 const ban={'10000002':{n:'Вітер',r:'Чіти <b>x</b>',t:Date.now(),e:0}};
 G0[0]=ban;await H.evaluate(()=>banLoad());await G.w(3000);a=await st(H);b=await st(J);T('host kicks',a.n==1&&a.on==1);T('guest out + told',b.on==0&&/не пустили/.test(b.sheet));
 await J.evaluate(()=>{document.getElementById('banS').classList.remove('on')});
 await J.evaluate(c=>_T.onJoin(c),G.code);await G.w(5000);a=await st(H);b=await st(J);T('host refuses stale guest',a.n==1&&b.on==0&&!!b.sheet);
 G0[1]=ban;await J.evaluate(()=>banLoad());await G.w(500);b=await st(J);T('own banner+mark',b.b&&b.mark=='10000002');
 await J.evaluate(()=>{document.querySelector('.sht.on')?.classList.remove('on');ACC.id='55555555';banUI();_T.onHost()});b=await st(J);T('other id still blocked',b.on==0&&/Чіти <b>x/.test(b.sheet));await J.screenshot({path:S+'/banned.png'});
 await J.evaluate(()=>{document.querySelectorAll('.sht.on').forEach(e=>e.classList.remove('on'));document.querySelector('#tabs [data-p=pPlay]').click()});await G.w(400);await J.screenshot({path:S+'/menu.png'});
 G0=[{},{}];await J.evaluate(()=>{ACC.id='10000002';return banLoad()});await H.evaluate(()=>banLoad());b=await st(J);T('unban clears',!b.b&&!b.mark);
 await J.evaluate(c=>_T.onJoin(c),G.code);await H.waitForFunction(()=>_T.ON.H.size==2,null,{timeout:20000});T('joins again',1);
 G0[1]={'10000001':{r:'x',e:0}};await J.evaluate(()=>banLoad());await G.w(500);b=await st(J);T('guest leaves banned host',b.on==0&&/заблоковано/.test(b.sheet));
 G0[1]={'10000002':{r:'x',e:Date.now()-1}};await J.evaluate(()=>banLoad());b=await st(J);T('expired ban ignored',!b.b);
 console.log('ERR',JSON.stringify(G.errs()));await G.close()})().catch(e=>{console.log('FAIL',e.message);process.exit(1)});
