// two or more games side by side for tests of the match with a friend: const G=await two({n:2,map,gm,vs,bt,code,vp,nortc,lag,br:{...}})
const {chromium}=require('playwright'),path=require('path'),br=require('./broker.js');
const w=ms=>new Promise(r=>setTimeout(r,ms));
module.exports=async function(o={}){const code=o.code||String(100000+Math.random()*9e5|0),N=o.n||2;
 const b=await chromium.launch({args:['--use-gl=swiftshader','--disable-features=WebRtcHideLocalIpsWithMdns','--disable-renderer-backgrounding','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows','--autoplay-policy=no-user-gesture-required']});
 const mk=async i=>{const c=await b.newContext({viewport:(Array.isArray(o.vp)?o.vp[i]:o.vp)||{width:320,height:180},hasTouch:true,isMobile:true,deviceScaleFactor:o.dpr||1});const B=await br(c,o.br||{});const p=await c.newPage();p.E=[];p.B=B;p.c=c;
  p.on('pageerror',e=>{const s=e.message.slice(0,300)+' '+(e.stack||'').split('\n').slice(1,4).map(x=>x.trim().slice(0,90)).join(' < ');if(!p.E.includes(s)&&p.E.length<12)p.E.push(s)});p.on('console',m=>{if(m.type()=='error'&&!/WebSocket|ERR_|Failed to load/.test(m.text())){const s=m.text().slice(0,500);if(!p.E.includes(s)&&p.E.length<12)p.E.push(s)}});
  await p.route('https://game.test/**',r=>{const u=new URL(r.request().url()).pathname;const f=/^\/(test|testA|testB)\.html$/.test(u)||u.startsWith('/n/')?path.join(__dirname,'..',u):path.join('/home/user/horrer',u);r.fulfill({path:f}).catch(()=>r.abort())});
  await p.addInitScript(({i,o})=>{if(self!==top)return;window.SITE=1;if(!localStorage.shtAcc&&!localStorage.tstSeed)localStorage.shtAcc=JSON.stringify({n:['Соняшник','Вітер','Каштан','Рись','Дуб'][i],id:'1000000'+(i+1),a:i});localStorage.tstSeed=1;sessionStorage.shtAsk=1;Element.prototype.requestFullscreen=()=>Promise.resolve();
   if(o.nortc){window.RTCPeerConnection=function(){throw Error('no')}}
   if(o.lag||o.loss){const S=RTCDataChannel.prototype.send;RTCDataChannel.prototype.send=function(d){const c=this,u=c.label=='u';if(u&&Math.random()<(o.loss||0))return;const t=performance.now()+(o.lag||0)/2+Math.random()*(o.jit||10),q=c.__q=Math.max(c.__q||0,u?0:t);const at=u?t:Math.max(t,q);const cp=d instanceof Uint8Array?d.slice():d;setTimeout(()=>{try{S.call(c,cp)}catch(e){}},at-performance.now())}}
   if(o.init)eval(o.init)},{i,o:{nortc:o.nortc&&(o.nortc===1||o.nortc===i+1),lag:o.lag,loss:o.loss,jit:o.jit,init:o.init}});
  if(o.save)await p.addInitScript(({s})=>{if(!localStorage.shturm&&!localStorage.tstSave)localStorage.shturm=JSON.stringify(s);localStorage.tstSave=1},{s:o.save[i]||{}});
  await p.goto('https://game.test/'+(o.pages?o.pages[i]:o.page||'testA.html')+'?boot'+(o.q?o.q(i,code):''));await p.waitForFunction(()=>window._T&&_T.BM&&_T.BM.m&&_T.GNP.ok,null,{timeout:90000});await p.evaluate(()=>{document.getElementById('giftPop')?.remove()});return p};
 const P=await Promise.all([...Array(N)].map((_,i)=>mk(i)));const H=P[0];
 const G={b,P,H,code,w,ev:(p,f,a)=>p.evaluate(f,a),errs:()=>P.map(p=>p.E),
  // the room: everybody in it
  room:async()=>{await H.evaluate(({c,map,gm,vs,bt})=>{if(gm!=null)document.querySelector('#modeSel [data-g="'+gm+'"]').click();if(map!=null)document.querySelector('#mapSel [data-m="'+map+'"]').click();_T.onHost(c);if(vs!=null)_T.ON.vs=vs;if(bt!=null)_T.ON.bt=bt},{c:code,map:o.map,gm:o.gm,vs:o.vs,bt:o.bt});for(let i=1;i<N;i++){await P[i].evaluate(c=>_T.onJoin(c),code);await H.waitForFunction(n=>_T.ON.H.size==n,i+1,{timeout:30000})}await Promise.all(P.slice(1).map(p=>p.waitForFunction(()=>_T.ON.lob,null,{timeout:30000})))},
  start:async()=>{await H.evaluate(()=>_T.onStart());await Promise.all(P.map(p=>p.waitForFunction(()=>_T.ON.on==3,null,{timeout:160000})))},
  // everybody past the picture of the team
  fight:async()=>{await Promise.all(P.map(p=>p.waitForFunction(()=>!_T.TI.on&&!_T.ML.on,null,{timeout:60000})));},
  snap:p=>p.evaluate(()=>({s:_T.state,rn:_T.ON.rn,sc:_T.score,fz:+_T.freezeT.toFixed(1),rt:+_T.roundT.toFixed(1),side:_T.SIDE,me:_T.ON.me,bomb:_T.bomb?[_T.bomb.x,_T.bomb.z,+_T.bomb.t.toFixed(1)].map(v=>+v.toFixed(1)):0,bc:_T.bombC?_T.onId(_T.bombC):-1,E:_T.ents().map(e=>{const q=e.isP?_T.P:e.g.position;return{i:_T.onId(e),t:e.team,n:e.name,a:e.alive?1:0,h:Math.round(e.hp),w:e.isP?_T.wi:_T.bW(e),x:+q.x.toFixed(2),y:+q.y.toFixed(2),z:+q.z.toFixed(2),k:e.k|0,d:e.d|0}}).sort((a,b)=>a.i-b.i)})),
  // how far apart the two pictures of the match are
  cmp:(a,b)=>{const L=[];for(const e of a.E){const f=b.E.find(f=>f.i==e.i);if(!f){L.push([e.i,'немає']);continue}const same=a.me==b.me||0;L.push([e.i,+Math.hypot(e.x-f.x,e.y-f.y,e.z-f.z).toFixed(2),e.a==f.a?'':'жив '+e.a+'/'+f.a,e.w==f.w?'':'зброя '+e.w+'/'+f.w,e.n==f.n?'':e.n+'/'+f.n,Math.abs(e.h-f.h)<2?'':'hp '+e.h+'/'+f.h])}for(const f of b.E)if(!a.E.some(e=>e.i==f.i))L.push([f.i,'зайвий']);return L},
  close:()=>b.close()};return G};
