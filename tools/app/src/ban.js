// ===== bans: the author's program (tools/ban) shows everybody who plays and turns players away =====
// A banned player cannot play at all, with people or with bots. The list is signed: only the program's key can change it.
// It comes through the public message servers, stays on the phone and goes from phone to phone when they meet in a room.
//<<mq
const BNT='shturm-horrer/1/',BNS=[['wss://broker.emqx.io:8084/mqtt'],['wss://broker.hivemq.com:8884/mqtt'],['wss://test.mosquitto.org:8081/mqtt']];
// a message server: subscribes to subs; got(topic,bytes,kept,line), up(line)
function banMq(url,subs,got,up){const E=new TextEncoder(),D=new TextDecoder(),m={url,ok:0,dead:0};let ws=null,buf=new Uint8Array(0),tr=0,tm=0,pg=0,rx=0;
 const str=s=>{const b=E.encode(s);return[b.length>>8,b.length&255,...b]},
  pkt=(h,...p)=>{let n=0;for(const a of p)n+=a.length;const l=[];let k=n;do{const b=k&127;k>>=7;l.push(k?b|128:b)}while(k);const o=new Uint8Array(1+l.length+n);o[0]=h;o.set(l,1);let q=1+l.length;for(const a of p){o.set(a,q);q+=a.length}return o},
  out=a=>{try{if(ws&&ws.readyState===1){ws.send(a);return 1}}catch(e){}return 0},
  shut=()=>{clearTimeout(tm);clearInterval(pg);m.ok=0;buf=new Uint8Array(0);if(ws){const w=ws;ws=null;w.onopen=w.onmessage=w.onclose=w.onerror=null;try{w.close()}catch(e){}}},
  again=()=>{shut();if(!m.dead)tm=setTimeout(open,Math.min(60000,1500*1.8**tr++))};
 function open(){shut();if(m.dead)return;let w;try{w=new WebSocket(url,'mqtt')}catch(e){again();return}ws=w;w.binaryType='arraybuffer';tm=setTimeout(again,12000);
  w.onopen=()=>out(pkt(0x10,str('MQTT'),[4,2,0,60],str('b'+[...crypto.getRandomValues(new Uint8Array(9))].map(x=>x.toString(36)).join(''))));w.onclose=w.onerror=()=>{if(ws===w)again()};
  w.onmessage=e=>{const a=new Uint8Array(e.data),b=new Uint8Array(buf.length+a.length);rx=Date.now();b.set(buf);b.set(a,buf.length);buf=b;for(;;){if(buf.length<2)return;let n=0,k=1,s=0,c;do{if(k>=buf.length)return;c=buf[k++];n|=(c&127)<<s;s+=7}while(c&128&&s<28);if(n>3e5){again();return}if(buf.length<k+n)return;const h=buf[0],d=buf.slice(k,k+n);buf=buf.slice(k+n);
   if(h>>4==2){if(d[1]){tr=8;again();return}out(pkt(0x82,[0,1],...subs.map(s=>[...str(s),0])))}
   else if(h>>4==9){if(m.ok)continue;clearTimeout(tm);m.ok=1;tr=0;pg=setInterval(()=>{if(Date.now()-rx>75000)again();else out(pkt(0xC0))},25000);up(m)}
   else if(h>>4==3){const l=d[0]<<8|d[1];got(D.decode(d.subarray(2,2+l)),d.slice(2+l+(h&6?2:0)),h&1,m)}if(!ws)return}}}
 m.keep=(t,a)=>m.ok&&out(pkt(0x31,str(t),a));m.say=(t,a)=>m.ok&&ws&&ws.bufferedAmount<2e5&&out(pkt(0x30,str(t),a));m.sub=t=>{if(!subs.includes(t))subs.push(t);if(m.ok)out(pkt(0x82,[0,2],str(t),[0]))};m.unsub=t=>{subs=subs.filter(s=>s!==t);if(m.ok)out(pkt(0xA2,[0,3],str(t)))};m.end=()=>{m.dead=1;out(pkt(0xE0));shut()};open();return m}
//mq>>
const BNP={"s":["b6nkuQLHOjLecfYbg_uMUVz5YT7qNpsFjC1I8eWr45s","PmgnBWpWD2YwWIIwgF12syNNvTDp9B7cOjT6mUp7kkU"],"r":"sR-OgChRpab7_alXi9zxN2XrVhJquLdBUKt_urU-TXCkIzz3EN_YS61XAfuKxi3ZfVdXRj2HxR4N6U4fBJ3f-32x2eyuvkaguzvmjiVzd21wNDpGZmpADGez88OLQGXk3IEuXtj0WQ9nBzE8veTlbh6DcIJgc0ZmAyRKPq9-46BOkJxlmJQB99MEpHEp82uzHtgGTv8q8bhByCCdD-CGMXhL_zlO5Uq8Fn0420jEosl52qvgab-6Jt4cGVYP6Bp_yUO4xkMSEvSqhbMOfeJfnrQV63y1bk5pPLDtAOp7Mr1F1KhC1YosKjuShBf1TiwRIX8VX4UQ9wP6TaS3jE8nBQ"},BAN={L:{},K:{},X:{},n:0,m:'',ok:0,S:[],ks:null,kr:null,tp:''};
const banRead=(o,k)=>{const L={};if(o&&typeof o=='object')for(const i in o){const b=o[i];if(/^\d{5,9}$/.test(i)&&b)L[i]=k?onN(b):{r:onT(b.r,60),e:onN(b.e)}}return L};
const banOf=i=>{const b=Object.hasOwn(BAN.L,i)?BAN.L[i]:null;return b&&(!b.e||b.e>Date.now())?b:null};
const banBad=i=>banOf(i)||Object.hasOwn(BAN.X,i);
// a list is taken only with the right signature and only if it is newer
async function banTake(t){try{if(typeof t!='string'||t.length>3e5||t===BAN.m)return;const o=JSON.parse(t);if(typeof o.d!='string'||typeof o.s!='string')return;if(!BAN.ks)BAN.ks=crypto.subtle.importKey('jwk',{kty:'EC',crv:'P-256',x:BNP.s[0],y:BNP.s[1]},{name:'ECDSA',namedCurve:'P-256'},false,['verify']);
  if(!await crypto.subtle.verify({name:'ECDSA',hash:'SHA-256'},await BAN.ks,Uint8Array.from(atob(o.s),c=>c.charCodeAt(0)),new TextEncoder().encode(o.d)))return;const d=JSON.parse(o.d);if(!(d.n>BAN.n))return;
  Object.assign(BAN,{n:d.n,m:t,ok:1,L:banRead(d.b),K:banRead(d.k,1),X:banRead(d.x)});try{localStorage.setItem('shtBanL',t)}catch(e){}banApply();if(ON.on&&ON.host)for(const h of onGs())if(h.pr)lkRel(h.pr,{k:'bl',m:t})}catch(e){}}
// ---- accounts deleted by the author and given back: the progress is not erased, it is put aside on this phone (shtBin) ----
const banBin=()=>{try{return JSON.parse(localStorage.getItem('shtBin')||'{}')||{}}catch(e){return {}}},BNK=['shturm','shtCup','shtAcc'];
function banFull(h,t,b){const q=document.createElement('div');q.id='banF';q.innerHTML='<div><h2></h2><p></p><button></button></div>';q.querySelector('h2').textContent=h;q.querySelector('p').textContent=t;const e=q.querySelector('button');e.textContent=b;e.onclick=()=>location.replace(location.pathname);document.body.append(q)}
const banTakeOff=()=>{const o={t:Date.now()};for(const k of BNK)o[k]=localStorage.getItem(k);return o},banPutOn=o=>{for(const k of BNK)if(typeof o[k]=='string')localStorage.setItem(k,o[k]);else localStorage.removeItem(k)};
// 1: the account of this phone changed, the page starts anew
function banAcc(){if(BAN.gone)return 1;if(!BAN.ok)return 0;const G=banBin(),me=ACC.id,x=i=>Object.hasOwn(BAN.X,i);let n='';
 try{if(me&&x(me)){if(!banIn())save();BOOT.frozen=1;banOut();BAN.gone=1;if(!G[me]||!G[me].d)G[me]={...banTakeOff(),d:1};localStorage.setItem('shtBin',JSON.stringify(G));banPutOn({});banSay(1);
   banFull('Акаунт видалено','Автор гри видалив акаунт «'+ACC.n+'», ID '+me+'. Причина: '+(BAN.X[me].r||'не вказана')+'. Можна створити новий.','Створити новий');return 1}
  const b=Object.keys(G).filter(i=>G[i]&&G[i].d&&!x(i)).sort((a,b)=>G[b].t-G[a].t)[0];if(!b)return 0;if(ACC.n&&!banIn())save();BOOT.frozen=1;banOut();BAN.gone=1;const o=G[b];delete G[b];if(ACC.n&&me&&me!==b)G[me]=banTakeOff();localStorage.setItem('shtBin',JSON.stringify(G));banPutOn(o);try{n=JSON.parse(o.shtAcc).n}catch(e){}
  banFull('Акаунт повернуто','Акаунт «'+n+'», ID '+b+', знову твій: скіни, гроші й звання на місці.','Продовжити');return 1}catch(e){console.error(e);return BAN.gone?1:0}}
// the phone remembers the banned number: another account on it does not help until that number is let go
function banMe(){let m='';try{m=localStorage.getItem('shtBan')||''}catch(e){}const i=banOf(ACC.id)?ACC.id:banOf(m)?m:'';try{if(i)localStorage.setItem('shtBan',i);else if(m&&BAN.ok)localStorage.removeItem('shtBan')}catch(e){}return i?{i,...banOf(i)}:null}
const banTill=b=>b.e?'до '+new Date(b.e).toLocaleString('uk',{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'}):'назавжди';
function banNote(){const b=banMe(),q=sheet('banS','<h2>Акаунт заблоковано</h2><p class="b1"></p><p class="b2"></p><p>Поки діє блокування, грати не можна ні з друзями, ні з ботами.</p><a class="sgo">Зрозуміло</a>');
 q.querySelector('.b1').textContent=b?'Причина: '+(b.r||'порушення правил гри')+'. Блокування '+banTill(b)+'.':'Тебе не пустили в цю гру: акаунт у списку заблокованих.';q.querySelector('.b2').textContent='Твій ID: '+(b?b.i:ACC.id);q.querySelector('.sgo').onclick=()=>q.classList.remove('on')}
// out of any match, also from its loading and its last picture
const banIn=()=>state!=='menu'||ML.on||TI.on||VIC.on,banOut=()=>{if(ON.on)onLeave();if(banIn())onMenuBack()};
// stops the way into every match
function banStop(){if(!banMe())return 0;banOut();ON.ui=0;onUI();banUI();banNote();return 1}
function banUI(){const b=banMe();let e=$('banB');if(!b){if(e)e.remove();return}if(!e){e=document.createElement('button');e.id='banB';e.onclick=banNote;$('onBtn').before(e)}e.textContent='Акаунт заблоковано '+banTill(b)}
// the host turns somebody away; the word goes first, the line is cut a moment later
function banKick(p){lkRel(p,{k:'ban'});setTimeout(()=>{if(LK.P.get(p.id)===p)lkDrop(p)},900)}
function banApply(){if(banAcc())return;banUI();const k=BAN.K[ACC.id]||0;let l=0;try{l=+localStorage.getItem('shtKick')||0;if(k>l)localStorage.setItem('shtKick',k)}catch(e){}if((ON.on||banIn())&&banStop())return;
 if(k>l&&Math.abs(Date.now()-k)<3e5&&(ON.on||banIn())){banOut();ON.ui=0;onUI();onNote('Автор гри вигнав тебе з цього матчу.');$('onS').querySelector('h2').textContent='Тебе вигнали';return}
 if(!ON.on)return;if(ON.host){for(const h of onGs())if(h.pr&&!h.bk&&banBad(h.u)){h.bk=1;say(h.n+' заблокований',2600);banKick(h.pr)}}else banHost()}
function banHost(){const h=ON.H.get(0);if(ON.host||!h||!banOf(h.u))return 0;onLeave();ON.ui=0;onUI();onNote('Гравця, який створив цю гру, заблоковано.');return 1}
// ---- who plays now: nick, number and what he does, locked so that only the author's program can read it ----
const banDo=()=>({u:ACC.id,n:ACC.n,s:document.hidden||BAN.gone?-1:ON.on==1?1:ON.on>1?2:state==='menu'?0:3,g:gm,m:mapI,e:1,...(BAN.gone?{x:1}:{})});
const banKey=async()=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode('p'+onUid)))].slice(0,10).map(x=>x.toString(16).padStart(2,'0')).join('');
async function banSay(f){if(BAN.gone>1)return;if(BAN.gone)BAN.gone=2;if(!ACC.n||!ACC.id||!BAN.S.some(s=>s.ok))return;const d=banDo(),j=JSON.stringify(d),t=Date.now();if(!f&&j===BAN.j&&t-BAN.t<6e4)return;BAN.j=j;BAN.t=t;try{if(!BAN.kr)BAN.kr=crypto.subtle.importKey('jwk',{kty:'RSA',e:'AQAB',n:BNP.r,alg:'RSA-OAEP-256'},{name:'RSA-OAEP',hash:'SHA-256'},false,['encrypt']);if(!BAN.tp)BAN.tp=BNT+'p/'+await banKey();
  const a=new Uint8Array(await crypto.subtle.encrypt('RSA-OAEP',await BAN.kr,new TextEncoder().encode(JSON.stringify({...d,t}))));for(const s of BAN.S)s.keep(BAN.tp,a)}catch(e){}}
function banNet(on){if(on&&!BAN.S.length)BAN.S=BNS.map(([u])=>banMq(u,[BNT+'b'],(t,a)=>{const x=new TextDecoder().decode(a);if(t===BNT+'b')banTake(x);else eyeGot(x)},m=>{banSay(1);banKey().then(k=>m.sub(BNT+'w/'+k))}));else if(!on){eyeEnd();const L=BAN.S;BAN.S=[];L.forEach(s=>s.end())}}
// a phone whose account was put aside listens already on the screen of the new account
if(window.SITE&&Object.values(banBin()).some(o=>o&&o.d))setTimeout(()=>{if(!ACC.n){try{const t=localStorage.getItem('shtBanL');if(t)banTake(t)}catch(e){}banNet(1)}},1500);
// ---- the author watches a match: his program asks with its signature, this phone sends the picture of the game (nothing else of the phone) ----
// straight from phone to computer as a video; where no straight line is possible, small pictures through the message servers. Every word is locked with a key made for this one watching
const EYE={id:'',key:null,cv:null,x:null,pc:null,ch:null,st:0,seen:0,lt:0,ht:0,busy:0,t:0,nt:0};
async function banSigned(t){const o=JSON.parse(t);if(typeof o.d!='string'||typeof o.s!='string')return null;if(!BAN.ks)BAN.ks=crypto.subtle.importKey('jwk',{kty:'EC',crv:'P-256',x:BNP.s[0],y:BNP.s[1]},{name:'ECDSA',namedCurve:'P-256'},false,['verify']);return await crypto.subtle.verify({name:'ECDSA',hash:'SHA-256'},await BAN.ks,Uint8Array.from(atob(o.s),c=>c.charCodeAt(0)),new TextEncoder().encode(o.d))?JSON.parse(o.d):null}
function eyeEnd(){const pc=EYE.pc;EYE.id='';EYE.pc=EYE.ch=EYE.key=null;EYE.st=0;if(pc)try{pc.close()}catch(e){}if(EYE.cv){EYE.cv.width=EYE.cv.height=1;EYE.cv=EYE.x=null}}
// k: 1 a picture, 0 words
async function eyeSend(k,a){const key=EYE.key,id=EYE.id;if(!key)return;const iv=crypto.getRandomValues(new Uint8Array(12)),b=new Uint8Array(1+a.length);b[0]=k;b.set(a,1);const c=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv},key,b)),o=new Uint8Array(77+c.length);o.set(EYE.pub);o.set(iv,65);o.set(c,77);if(EYE.id!==id)return;
 // words go everywhere, the heavy pictures through one server
 let L=BAN.S.filter(s=>s.ok);if(k)L=L.slice(0,1);for(const s of L)s.say(BNT+'v/'+id,o)}
const eyeSay=o=>eyeSend(0,new TextEncoder().encode(JSON.stringify(o)));
async function eyeGot(t){if(window.STORE)return;try{const d=t.length<3e4&&await banSigned(t);if(!d||typeof d.w!='string'||!/^[a-z0-9]{8,24}$/.test(d.w)||d.u!==await banKey()||Math.abs(Date.now()-d.t)>6e5)return;
  if(d.k=='go'){if(EYE.id===d.w||EYE.old===d.w)return;eyeEnd();EYE.id=EYE.old=d.w;EYE.t=EYE.seen=performance.now();EYE.nt=d.t;const my=await crypto.subtle.generateKey({name:'ECDH',namedCurve:'P-256'},false,['deriveKey']),his=await crypto.subtle.importKey('raw',Uint8Array.from(atob(d.p),c=>c.charCodeAt(0)),{name:'ECDH',namedCurve:'P-256'},false,[]),key=await crypto.subtle.deriveKey({name:'ECDH',public:his},my.privateKey,{name:'AES-GCM',length:256},false,['encrypt','decrypt']),pub=new Uint8Array(await crypto.subtle.exportKey('raw',my.publicKey));if(EYE.id!==d.w)return;EYE.pub=pub;EYE.key=key;EYE.st=1;EYE.cv=document.createElement('canvas');EYE.cv.width=640;EYE.cv.height=360;EYE.x=EYE.cv.getContext('2d',{alpha:false});eyeLine();return}
  if(d.w!==EYE.id||!(d.t>=EYE.nt))return;EYE.nt=d.t;EYE.seen=performance.now();if(d.k=='end')eyeEnd();
  else if(d.k=='a'&&EYE.pc){const a=Uint8Array.from(atob(d.c),c=>c.charCodeAt(0)),o=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:a.slice(0,12)},EYE.key,a.slice(12))));if(EYE.pc&&!EYE.pc.remoteDescription)await EYE.pc.setRemoteDescription({type:'answer',sdp:o.s})}}catch(e){}}
async function eyeLine(){const id=EYE.id;let pc;try{if(!EYE.cv.captureStream)throw 0;pc=EYE.pc=new RTCPeerConnection({iceServers:LKI});const v=EYE.cv.captureStream(20).getVideoTracks()[0];try{v.contentHint='motion'}catch(e){}const sn=pc.addTrack(v);EYE.ch=pc.createDataChannel('h');pc.onconnectionstatechange=()=>{if(EYE.pc!==pc)return;if(pc.connectionState=='connected')EYE.st=2;else if(/failed|disconnected/.test(pc.connectionState))EYE.st=1};
  await pc.setLocalDescription(await pc.createOffer());await new Promise(r=>{const t=setTimeout(r,2500);pc.onicegatheringstatechange=()=>{if(pc.iceGatheringState=='complete'){clearTimeout(t);r()}}});if(EYE.id!==id)return;try{const q=sn.getParameters();if(q.encodings&&q.encodings[0]){q.encodings[0].maxBitrate=9e5;sn.setParameters(q).catch(()=>{})}}catch(e){}eyeSay({s:pc.localDescription.sdp})}catch(e){if(EYE.id===id)eyeSay({s:''})}}
const eyeHud=()=>({h:state==='menu'?0:MENUE.style.display!=='none'?2:ML.on||TI.on?3:1,hp:Math.max(0,Math.ceil(P.hp)),ar:Math.max(0,Math.ceil(P.armor||0)),al:P.alive?1:0,w:W[wi].n,am:W[wi].t=='knife'?-1:ammo[wi]|0,rs:reserve[wi]|0,rl:reloadT>0?1:0,sc:scoped?1:0,kl:P.k|0,de:P.d|0,s:mode==1?score.slice(0,2):[dmK|0],rt:Math.max(0,Math.round(bomb?bomb.t:roundT)),bo:bomb?1:0,g:gm,m:mapI,cs:SET.skl?1:0,on:ON.on>1?[...ON.H.values()].filter(h=>h.i!==ON.me).map(h=>h.n):0});
// right after the picture is drawn, while it is still there
function eyeDraw(t){if(!EYE.st)return;if(t-EYE.seen>16000){eyeEnd();return}const far=EYE.st==1&&t-EYE.t>6000;
 if(t-EYE.ht>250){EYE.ht=t;const h=eyeHud();try{if(EYE.ch&&EYE.ch.readyState=='open')EYE.ch.send(JSON.stringify(h));else if(t-(EYE.h2||0)>(far&&state!=='menu'?450:950)){EYE.h2=t;eyeSay({h})}}catch(e){}}
 if(t-EYE.lt<(far?260:EYE.st==2?48:240)||far&&EYE.busy)return;EYE.lt=t;const c=R.domElement;if(!c.width)return;const w=far?420:640,h=Math.max(2,Math.round(w*c.height/c.width/2)*2),v=EYE.cv;if(v.width!==w||Math.abs(v.height-h)>3){v.width=w;v.height=h}
 if(state==='menu'){EYE.x.fillStyle='#0b0f14';EYE.x.fillRect(0,0,w,h)}else{EYE.x.drawImage(c,0,0,w,h);const k=$('skel');if(k&&k.style.display!=='none'&&k.width)EYE.x.drawImage(k,0,0,w,h)}
 if(far&&state!=='menu'){EYE.busy=1;v.toBlob(b=>{if(!b){EYE.busy=0;return}b.arrayBuffer().then(a=>eyeSend(1,new Uint8Array(a))).catch(()=>{}).then(()=>{EYE.busy=0})},'image/jpeg',.5)}}
BOOT.after.push(()=>{if(ACC.n&&!ACC.id){ACC.id=(1e7+Math.random()*9e7|0)+'';try{localStorage.setItem('shtAcc',JSON.stringify(ACC))}catch(e){}accUI()}
 try{const t=localStorage.getItem('shtBanL');if(t)banTake(t)}catch(e){}if(!SITE)return;banNet(1);setInterval(()=>{if(BAN.gone)return;banSay();banUI();if(banIn())banStop()},4000);
 let h=0;document.addEventListener('visibilitychange',()=>{clearTimeout(h);if(document.hidden){banSay(1);h=setTimeout(()=>{if(!ON.on)banNet(0)},3000)}else{banNet(1);banSay(1)}})});
