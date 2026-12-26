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
   else if(h>>4==9){clearTimeout(tm);m.ok=1;tr=0;pg=setInterval(()=>{if(Date.now()-rx>75000)again();else out(pkt(0xC0))},25000);up(m)}
   else if(h>>4==3){const l=d[0]<<8|d[1];got(D.decode(d.subarray(2,2+l)),d.slice(2+l+(h&6?2:0)),h&1,m)}if(!ws)return}}}
 m.keep=(t,a)=>m.ok&&out(pkt(0x31,str(t),a));m.end=()=>{m.dead=1;out(pkt(0xE0));shut()};open();return m}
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
const banDo=()=>({u:ACC.id,n:ACC.n,s:document.hidden||BAN.gone?-1:ON.on==1?1:ON.on>1?2:state==='menu'?0:3,g:gm,m:mapI,...(BAN.gone?{x:1}:{})});
async function banSay(f){if(BAN.gone>1)return;if(BAN.gone)BAN.gone=2;if(!ACC.n||!ACC.id||!BAN.S.some(s=>s.ok))return;const d=banDo(),j=JSON.stringify(d),t=Date.now();if(!f&&j===BAN.j&&t-BAN.t<6e4)return;BAN.j=j;BAN.t=t;try{if(!BAN.kr)BAN.kr=crypto.subtle.importKey('jwk',{kty:'RSA',e:'AQAB',n:BNP.r,alg:'RSA-OAEP-256'},{name:'RSA-OAEP',hash:'SHA-256'},false,['encrypt']);if(!BAN.tp)BAN.tp=BNT+'p/'+[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode('p'+onUid)))].slice(0,10).map(x=>x.toString(16).padStart(2,'0')).join('');
  const a=new Uint8Array(await crypto.subtle.encrypt('RSA-OAEP',await BAN.kr,new TextEncoder().encode(JSON.stringify({...d,t}))));for(const s of BAN.S)s.keep(BAN.tp,a)}catch(e){}}
function banNet(on){if(on&&!BAN.S.length)BAN.S=BNS.map(([u])=>banMq(u,[BNT+'b'],(t,a)=>banTake(new TextDecoder().decode(a)),()=>banSay(1)));else if(!on){const L=BAN.S;BAN.S=[];L.forEach(s=>s.end())}}
// a phone whose account was put aside listens already on the screen of the new account
if(window.SITE&&Object.values(banBin()).some(o=>o&&o.d))setTimeout(()=>{if(!ACC.n){try{const t=localStorage.getItem('shtBanL');if(t)banTake(t)}catch(e){}banNet(1)}},1500);
BOOT.after.push(()=>{if(ACC.n&&!ACC.id){ACC.id=(1e7+Math.random()*9e7|0)+'';try{localStorage.setItem('shtAcc',JSON.stringify(ACC))}catch(e){}accUI()}
 try{const t=localStorage.getItem('shtBanL');if(t)banTake(t)}catch(e){}if(!SITE)return;banNet(1);setInterval(()=>{if(BAN.gone)return;banSay();banUI();if(banIn())banStop()},4000);
 let h=0;document.addEventListener('visibilitychange',()=>{clearTimeout(h);if(document.hidden){banSay(1);h=setTimeout(()=>{if(!ON.on)banNet(0)},3000)}else{banNet(1);banSay(1)}})});
