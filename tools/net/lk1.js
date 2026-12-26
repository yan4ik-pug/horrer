// the line between two pages alone: node net/lk1.js
const {chromium}=require('playwright'),fs=require('fs'),br=require('./broker.js');
(async()=>{const b=await chromium.launch({args:['--disable-features=WebRtcHideLocalIpsWithMdns']});const src=fs.readFileSync(__dirname+'/../bt/src/lk.js','utf8');
 let K=100000;const run=async(name,o={})=>{const code=String(++K);const cs=[];const mk=async(host,oo)=>{const c=await b.newContext();const br_=await br(c,Object.assign({},o,oo));const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',name,e.message.slice(0,200)));p.on('console',m=>{if(m.type()=='error'&&!/WebSocket/.test(m.text()))console.log('CON',name,m.text().slice(0,200))});
   if(o.nortc)await p.addInitScript(()=>{delete window.RTCPeerConnection;window.RTCPeerConnection=function(){throw Error('no')}});
   if(o.deadrtc)await p.addInitScript(()=>{const R=RTCPeerConnection.prototype.addIceCandidate;RTCPeerConnection.prototype.addIceCandidate=()=>Promise.resolve()});
   await p.route('https://game.test/**',r=>r.fulfill({contentType:'text/html',body:'<!doctype html><body>'}));await p.goto('https://game.test/');
   await p.addScriptTag({content:src+`;window.LK=LK;window.G={};window.EV=[];const T0=performance.now(),ev=(...a)=>EV.push([Math.round(performance.now()-T0),...a]);window.RX=[];window.BN=0;
    window.start=(h,c)=>lkOpen(h,c,{up:p=>{ev('up',p.via);window.PR=p},msg:(p,o)=>RX.push(o),bin:(p,a)=>{BN++},away:p=>ev('away'),back:p=>ev('back'),gone:(p,s)=>ev('gone',s),info:n=>ev('srv',n),no:t=>ev('no',t)});window.lkRel=lkRel;window.lkRaw=lkRaw;window.lkClose=lkClose;window.lkWake=lkWake;`});return{p,c,br:br_}};
  const H=await mk(1),G=await mk(0,o.g||{});const t0=Date.now();await H.p.evaluate(c=>start(1,c),code);if(o.wait)await new Promise(r=>setTimeout(r,o.wait));await G.p.evaluate(c=>start(0,c),code);
  const up=await Promise.all([H,G].map(x=>x.p.waitForFunction(()=>window.PR&&PR.via,null,{timeout:20000}).then(()=>1,()=>0)));const t1=Date.now()-t0;let extra={};if(up[0]&&up[1])extra=await (o.f||(async()=>({})))(H,G)||{};
  // 200 sure words each way and 200 quick ones
  const S=x=>x.p.evaluate(()=>{for(let i=0;i<200;i++){lkRel(PR,{i,t:'слово '+i});lkRaw(PR,new Uint8Array(200))}});if(up[0]&&up[1]&&!o.quiet){await S(H);await S(G);await new Promise(r=>setTimeout(r,o.after||2500))}
  const R=await Promise.all([H,G].map(x=>x.p.evaluate(()=>({ev:EV,rx:RX.length,ok:RX.every((o,i)=>o.i===i),bin:BN,via:window.PR&&PR.via,rtt:window.PR&&Math.round(PR.rtt),left:window.PR&&PR.q.length}))));console.log(name,'up',up.join(''),t1+'ms',JSON.stringify(R),JSON.stringify(extra),'server words',H.br.n+G.br.n,H.br.bytes+G.br.bytes);await H.c.close();await G.c.close()};
 const w=ms=>new Promise(r=>setTimeout(r,ms));const A={plain:{},one:{down:['emqx','hivemq','shiftr','eclipse']},nortc:{nortc:1},deadrtc:{deadrtc:1,after:4000},
  cut:{f:async(H,G)=>{// the straight line dies silently: both sides stop hearing each other
    await H.p.evaluate(()=>{for(let i=0;i<30;i++)lkRel(PR,{i})});await G.p.evaluate(()=>{const p=PR;p.pc.close()});await w(400);await H.p.evaluate(()=>{for(let i=30;i<60;i++)lkRel(PR,{i})});await w(9000);const r=await G.p.evaluate(()=>({rx:RX.length,ok:RX.every((o,i)=>o.i===i),via:PR.via}));await H.p.evaluate(()=>{});await G.p.evaluate(()=>{RX.length=0});return r},after:3000},
  leave:{quiet:1,f:async(H,G)=>{await w(500);await G.p.evaluate(()=>lkClose());await w(1500)}},late:{wait:200}};
 const only=process.argv[2];const L=Object.keys(A).filter(k=>!only||only.split(',').includes(k));await Promise.all(L.map(k=>run(k,A[k]).catch(e=>console.log(k,'FAIL',e.message.slice(0,300)))));await b.close()})();
