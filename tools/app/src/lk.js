// ===== a line between phones: they find each other by a short code, then talk straight to each other; the game has no server of its own =====
// The first words go through several public message servers at once, locked with a key made from the code.
// Where a direct line is impossible (some mobile networks forbid it), everything keeps going through those servers.
const LKS=[['wss://broker.emqx.io:8084/mqtt'],['wss://broker.hivemq.com:8884/mqtt'],['wss://public.cloud.shiftr.io','public','public'],['wss://mqtt.eclipseprojects.io/mqtt'],['wss://test.mosquitto.org:8081/mqtt']],
 LKI=[{urls:['stun:stun.l.google.com:19302','stun:stun.cloudflare.com:3478']},{urls:['turn:eu-0.turn.peerjs.com:3478','turn:us-0.turn.peerjs.com:3478'],username:'peerjs',credential:'peerjsp'}],
 LKE=new TextEncoder(),LKD=new TextDecoder(),
 // host, own number, servers, the others by their numbers; on: up(p) back or new, msg(p,object), bin(p,bytes), away(p), gone(p), info(text key)
 LK={on:0,host:0,code:'',me:0,S:[],P:new Map(),key:null,n:0,seen:new Set(),f:{},t0:0,hs:0};
const lkRnd=()=>crypto.getRandomValues(new Uint32Array(1))[0]>>>0;
// one message server: the few words of MQTT 3.1.1 that are needed, over a web socket
function lkServer(i,sub,pub,got){const [url,us,pw]=LKS[i],m={i,ok:0,rtt:900,url,dead:0,tr:0};let ws=null,buf=new Uint8Array(0),pt=0,pw_=0,tm=0;
 const str=s=>{const b=LKE.encode(s);return[b.length>>8,b.length&255,...b]},
  pkt=(h,...p)=>{let n=0,k,b;for(const a of p)n+=a.length;const l=[];k=n;do{b=k&127;k>>=7;l.push(k?b|128:b)}while(k);const o=new Uint8Array(1+l.length+n);o[0]=h;o.set(l,1);let q=1+l.length;for(const a of p){o.set(a,q);q+=a.length}return o},
  out=a=>{try{if(ws&&ws.readyState===1){ws.send(a);return 1}}catch(e){}return 0},
  ping=()=>{pt=performance.now();pw_=1;out(pkt(0xC0))},
  again=()=>{if(ws){const w=ws;ws=null;w.onopen=w.onmessage=w.onclose=w.onerror=null;try{w.close()}catch(e){}}const was=m.ok;m.ok=0;pw_=0;buf=new Uint8Array(0);if(was)lkInfo();clearTimeout(tm);if(!m.dead)tm=setTimeout(open,Math.min(15000,700*1.7**m.tr++))},
  take=()=>{for(;;){if(buf.length<2)return;let n=0,k=1,s=0,b;do{if(k>=buf.length)return;b=buf[k++];n|=(b&127)<<s;s+=7}while(b&128&&s<28);if(buf.length<k+n)return;const h=buf[0],d=buf.subarray(k,k+n);
   if(h>>4==2){if(d[1]!==0){m.tr=8;again();return}out(pkt(0x82,[0,1],str(sub),[0]))}
   else if(h>>4==9){m.ok=1;m.tr=0;ping();lkInfo();LK.f.srv&&LK.f.srv(m)}
   else if(h>>4==13){if(pw_){m.rtt=Math.round(performance.now()-pt);pw_=0}}
   else if(h>>4==3){const t=(d[0]<<8|d[1])+2+(h&6?2:0);got(d.slice(t),m)}
   buf=buf.slice(k+n)}};
 function open(){if(m.dead)return;clearTimeout(tm);let w;try{w=new WebSocket(url,'mqtt')}catch(e){again();return}ws=w;w.binaryType='arraybuffer';tm=setTimeout(()=>{if(!m.ok)again()},9000);
  w.onopen=()=>out(pkt(0x10,str('MQTT'),[4,2|(us?0xC0:0),0,60],str('s'+lkRnd().toString(36)+lkRnd().toString(36)),us?str(us):[],us?str(pw):[]));
  w.onmessage=e=>{const a=new Uint8Array(e.data),b=new Uint8Array(buf.length+a.length);b.set(buf);b.set(a,buf.length);buf=b;take()};w.onclose=w.onerror=()=>{if(ws===w)again()}}
 m.send=a=>m.ok&&out(pkt(0x30,str(pub),a));
 m.tick=()=>{if(m.ok){const t=performance.now();if(pw_&&t-pt>9000)again();else if(!pw_&&t-pt>24000)ping()}};
 // after a sleep of the phone: a socket that looks open may be dead
 m.wake=()=>{if(m.dead)return;m.tr=0;if(ws&&ws.readyState===1&&m.ok)pt-=20000,ping();else again()};
 m.end=()=>{m.dead=1;clearTimeout(tm);out(pkt(0xE0));again()};open();return m}
const lkInfo=()=>{LK.f.info&&LK.f.info(LK.S.filter(s=>s.ok).length)};
// ---- a room ----
async function lkOpen(host,code,f){lkClose();const my=++LK.n;Object.assign(LK,{on:1,host,code,f,me:lkRnd()||1,k:0,t0:performance.now(),hs:0});LK.P.clear();LK.seen.clear();
 const b=await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:LKE.encode('shturm·online·1'),iterations:60000},await crypto.subtle.importKey('raw',LKE.encode(code),'PBKDF2',false,['deriveBits']),384);if(LK.n!==my||!LK.on)return;
 LK.key=await crypto.subtle.importKey('raw',b.slice(16),'AES-GCM',false,['encrypt','decrypt']);if(LK.n!==my||!LK.on)return;const T=[...new Uint8Array(b,0,16)].map(v=>v.toString(16).padStart(2,'0')).join('');
 LK.S=LKS.map((_,i)=>lkServer(i,T+(host?'/h':'/g'),T+(host?'/g':'/h'),(d,m)=>lkGot(d,m,my)));LK.tm=setInterval(lkTick,250);if(!host)lkAsk()}
function lkClose(){if(!LK.on)return;LK.on=0;LK.n++;clearInterval(LK.tm);const S=LK.S;for(const p of LK.P.values())lkBye(p,S);LK.S=[];setTimeout(()=>S.forEach(s=>s.end()),700);LK.P.clear();LK.f={}}
// says that it leaves, both ways
function lkBye(p,S){lkPub(1,p.id,LKE.encode('{"k":"x"}'),S);const c=p.r,pc=p.pc;p.r=p.pc=null;try{if(c&&c.readyState=='open')c.send(new Uint8Array([88]))}catch(e){}setTimeout(()=>{try{pc&&pc.close()}catch(e){}},400);lkCut(p)}
// a locked message through the servers: kind, from, to, number, body
async function lkPub(kind,to,body,S){const a=new Uint8Array(13+body.length),v=new DataView(a.buffer);a[0]=kind;v.setUint32(1,LK.me);v.setUint32(5,to);v.setUint32(9,++LK.k);a.set(body,13);const iv=crypto.getRandomValues(new Uint8Array(12)),key=LK.key;if(!key)return;
 const c=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv},key,a)),o=new Uint8Array(12+c.length);o.set(iv);o.set(c,12);for(const s of S||LK.S)s.send(o)}
const lkSay=(to,o)=>lkPub(1,to,LKE.encode(JSON.stringify(o)));
async function lkGot(d,m,my){if(d.length<30||!LK.key)return;let a;try{a=new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:d.subarray(0,12)},LK.key,d.subarray(12)))}catch(e){return}if(LK.n!==my||!LK.on||a.length<13)return;
 const v=new DataView(a.buffer),fr=v.getUint32(1),to=v.getUint32(5),n=v.getUint32(9),b=a.subarray(13);if(to&&to!==LK.me||fr===LK.me)return;const p=LK.P.get(fr);if(p)p.via_.set(m.i,performance.now());
 if(a[0]==2){if(p)lkFrame(p,b,1);else if(LK.host)lkSay(fr,{k:'x'});return}
 const id=fr+':'+n;if(LK.seen.has(id))return;LK.seen.add(id);if(LK.seen.size>400)LK.seen.delete(LK.seen.values().next().value);let o;try{o=JSON.parse(LKD.decode(b))}catch(e){return}if(o&&typeof o=='object')lkWord(fr,o,m)}
function lkPeer(id){let p=LK.P.get(id);if(!p){p={id,up:0,via:0,c:0,pc:null,r:null,u:null,sq:0,q:[],rs:0,rq:new Map(),ak:0,rx:performance.now(),rtt:0,via_:new Map(),t0:performance.now(),tp:0,ec:0,et:0,aw:0,cq:[],tw:0};LK.P.set(id,p)}return p}
// the guest calls until somebody answers
function lkAsk(){if(!LK.on||LK.host)return;const p=[...LK.P.values()][0];if(p&&p.via)return;if(!p)lkSay(0,{k:'q'});clearTimeout(LK.ta);LK.ta=setTimeout(lkAsk,1100)}
function lkWord(fr,o,m){let p=LK.P.get(fr);
 if(o.k=='q'&&LK.host){if(LK.f.full&&LK.f.full(fr)){lkSay(fr,{k:'f'});return}lkPeer(fr).via_.set(m.i,performance.now());lkSay(fr,{k:'h'})}
 else if(o.k=='f'&&!LK.host)LK.f.no&&LK.f.no('full');
 else if(o.k=='h'&&!LK.host){if(!p&&LK.P.size){const q=[...LK.P.values()][0];if(!q.aw)return;lkDrop(q);if(!LK.on)return}if(!p){p=lkPeer(fr);p.via_.set(m.i,performance.now());lkCall(p)}else if(!p.via&&!p.pc)lkCall(p)}
 else if(o.k=='o'&&LK.host){p=lkPeer(fr);p.via_.set(m.i,performance.now());lkAnswer(p,o)}
 else if(o.k=='a'&&p&&p.pc&&o.c===p.c){p.pc.setRemoteDescription({type:'answer',sdp:o.s}).then(()=>lkCand(p)).catch(()=>{})}
 else if(o.k=='c'&&p&&Array.isArray(o.i)){if(o.c===p.c){p.cq.push(...o.i);lkCand(p)}else if(o.c>p.c)(p.cn=p.cn||[]).push(o)}
 else if(o.k=='x'&&p){lkDrop(p,1)}}
function lkCand(p){if(!p.pc||!p.pc.remoteDescription)return;for(const c of p.cq.splice(0))p.pc.addIceCandidate(c).catch(()=>{})}
function lkPc(p,c){lkCut(p);p.c=c;p.cq=[];p.tc=performance.now();let pc;try{pc=new RTCPeerConnection({iceServers:LKI})}catch(e){return null}p.pc=pc;let L=[],t=0;
 pc.onicecandidate=e=>{if(!e.candidate||p.pc!==pc)return;L.push(e.candidate.toJSON());if(!t)t=setTimeout(()=>{t=0;lkSay(p.id,{k:'c',c,i:L.splice(0)})},120)};
 pc.onconnectionstatechange=()=>{if(p.pc===pc&&pc.connectionState=='failed'){if(p.via!=1)lkVia(p,2);else lkLost(p)}};return pc}
function lkChan(p,ch,pc){ch.binaryType='arraybuffer';if(ch.label=='r')p.r=ch;else p.u=ch;const go=()=>{if(p.pc===pc&&p.r&&p.u&&p.r.readyState=='open'&&p.u.readyState=='open')lkVia(p,1)};ch.onopen=go;ch.onmessage=e=>{if(p.pc===pc)lkFrame(p,new Uint8Array(e.data),0)};
 ch.onclose=()=>{if(p.pc===pc&&p.via==1)lkLost(p)};go()}
function lkLost(p){p.nt=performance.now()+700;p.nc=0;lkVia(p,2)}
async function lkCall(p){const pc=lkPc(p,p.c+1);if(!pc){lkVia(p,2);return}try{lkChan(p,pc.createDataChannel('r'),pc);lkChan(p,pc.createDataChannel('u',{ordered:false,maxRetransmits:0}),pc);const c=p.c;await pc.setLocalDescription(await pc.createOffer());lkSay(p.id,{k:'o',c,s:pc.localDescription.sdp})}catch(e){lkVia(p,2)}}
async function lkAnswer(p,o){if(o.c<=p.c&&p.pc)return;const pc=lkPc(p,o.c);if(!pc)return;if(p.cn){for(const q of p.cn)if(q.c===o.c)p.cq.push(...q.i);p.cn=null}pc.ondatachannel=e=>{if(p.pc===pc)lkChan(p,e.channel,pc)};
 try{await pc.setRemoteDescription({type:'offer',sdp:o.s});lkCand(p);await pc.setLocalDescription(await pc.createAnswer());lkSay(p.id,{k:'a',c:o.c,s:pc.localDescription.sdp})}catch(e){}}
function lkCut(p){const pc=p.pc;p.pc=null;for(const c of [p.r,p.u])if(c){c.onopen=c.onmessage=c.onclose=null}p.r=p.u=null;if(pc){pc.onicecandidate=pc.onconnectionstatechange=pc.ondatachannel=null;try{pc.close()}catch(e){}}}
// 1 straight, 2 through the servers; what was not confirmed goes again the new way
function lkVia(p,v){if(p.via===v||!LK.on)return;if(v==2&&!LK.S.some(s=>s.ok)&&!p.up){return}p.via=v;p.tv=performance.now();lkBeat(p);for(const q of p.q)lkPut(p,q.d,1);if(v==1){p.nc=0;if(!p.up)lkUp(p)}}
function lkUp(p){p.up=1;p.aw=0;LK.f.up&&LK.f.up(p)}
function lkDrop(p,said){if(!LK.P.has(p.id))return;lkCut(p);LK.P.delete(p.id);if(!said)lkSay(p.id,{k:'x'});LK.f.gone&&LK.f.gone(p,said)}
// the servers that carry words to this one, the quickest first
const lkBest=p=>{const t=performance.now();return LK.S.filter(s=>s.ok).sort((a,b)=>{const k=s=>s.rtt+(t-(p.via_.get(s.i)??-1e9)<9000?0:4000);return k(a)-k(b)})};
function lkPut(p,d,rel){if(p.via==1){const c=rel?p.r:p.u;if(c&&c.readyState=='open')try{if(rel||c.bufferedAmount<6e4)c.send(d)}catch(e){}}else if(p.via==2||rel==2){const S=lkBest(p);lkPub(2,p.id,d,S.slice(0,rel?2:1))}}
// sure and in order
function lkRel(p,o){const b=LKE.encode(JSON.stringify(o)),d=new Uint8Array(5+b.length);d[0]=82;new DataView(d.buffer).setUint32(1,++p.sq);d.set(b,5);p.q.push({s:p.sq,d,t:performance.now()});if(p.q.length>2500){lkDrop(p);return}if(p.via)lkPut(p,d,1)}
// quick, may be lost
function lkRaw(p,a){if(!p.via)return;const d=new Uint8Array(1+a.length);d[0]=85;d.set(a,1);lkPut(p,d,0)}
// a heartbeat: what arrived, and the time there and back
function lkBeat(p,v){const d=new Uint8Array(17),w=new DataView(d.buffer),t=performance.now();d[0]=75;w.setUint32(1,p.rs);w.setUint32(5,t>>>0);w.setUint32(9,p.ec);w.setUint32(13,p.ec?t-p.et>>>0:0);p.tp=t;p.ak=0;lkPut(p,d,v||0)}
function lkFrame(p,d,rl){const t=performance.now(),w=new DataView(d.buffer,d.byteOffset,d.length);p.rx=t;if(p.aw){p.aw=0;LK.f.back&&LK.f.back(p)}
 // words come through the servers while the straight line is silent here: answer the same way
 if(rl&&p.via!=2&&(p.via==0||t-(p.r1||0)>2500))lkVia(p,2);if(!rl)p.r1=t;if(rl&&!p.up)lkUp(p);
 if(d[0]==75&&d.length>=17){const a=w.getUint32(1);while(p.q.length&&p.q[0].s<=a)p.q.shift();p.ec=w.getUint32(5);p.et=t;const e=w.getUint32(9);if(e){const r=(performance.now()>>>0)-e-w.getUint32(13);if(r>=0&&r<9000)p.rtt=p.rtt?p.rtt+(r-p.rtt)*.25:r}}
 else if(d[0]==82){const s=w.getUint32(1);p.ak++;if(s>p.rs&&!p.rq.has(s))p.rq.set(s,d.slice(5));while(p.rq.has(p.rs+1)){const b=p.rq.get(++p.rs);p.rq.delete(p.rs);let o;try{o=JSON.parse(LKD.decode(b))}catch(e){continue}try{LK.f.msg&&LK.f.msg(p,o)}catch(e){console.error(e)}}if(p.ak>5)lkBeat(p)}
 else if(d[0]==88)lkDrop(p,1);
 else if(d[0]==85){try{LK.f.bin&&LK.f.bin(p,d.subarray(1))}catch(e){console.error(e)}}}
function lkTick(){const t=performance.now();for(const s of LK.S)s.tick();const gap=t-(LK.lt||t);LK.lt=t;
 // the phone slept: nothing that is late now means that somebody left
 if(gap>2500){for(const p of LK.P.values())p.rx=Math.max(p.rx,t-1500);lkWake()}
 for(const p of [...LK.P.values()]){const old=t-p.rx;
  if(p.via&&(t-p.tp>(p.ak?140:900)))lkBeat(p);
  if(p.via==2&&p.q.length&&t-p.q[0].t>900){for(const q of p.q.slice(0,24)){q.t=t;lkPut(p,q.d,1)}}
  // no straight line within seven seconds: through the servers, the line is tried on behind it
  if(!p.via&&p.pc&&t-p.tc>4500)lkVia(p,2);
  if(p.via==1&&old>3200)lkLost(p);
  if(!LK.host&&p.via==2&&t>(p.nt||p.tc+11000)&&(p.nc|0)<12){p.nc=(p.nc|0)+1;p.nt=t+9000+9000*Math.min(p.nc,5);lkCall(p)}
  if(!LK.host&&p.aw&&t-(LK.tq||0)>2500){LK.tq=t;lkSay(0,{k:'q'})}
  if(old>7000&&!p.aw&&p.up){p.aw=1;LK.f.away&&LK.f.away(p)}
  if(old>(p.up?75000:40000))lkDrop(p)}}
function lkWake(){if(!LK.on)return;for(const s of LK.S)s.wake();for(const p of LK.P.values())if(!LK.host&&p.via==1&&performance.now()-(p.r1||0)>3000)lkLost(p)}
addEventListener('online',lkWake);document.addEventListener('visibilitychange',()=>{if(!document.hidden)setTimeout(lkWake,60)});
