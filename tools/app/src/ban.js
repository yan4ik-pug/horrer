// ===== bans: a list kept by the author on GitHub (branch bans), changed on the page ban.html =====
// A banned player keeps the game against bots but not the match with a friend. His own phone stops him, and the phones of others turn him away.
const BNU='https://raw.githubusercontent.com/yan4ik-pug/horrer/bans/bans.json',BAN={L:{},ok:0,t:0};
const banRead=o=>{const L={};if(o&&o.bans&&typeof o.bans=='object')for(const i in o.bans){const b=o.bans[i];if(/^\d{5,9}$/.test(i)&&b&&typeof b=='object')L[i]={r:onT(b.r,60),e:onN(b.e),t:onN(b.t)}}return L};
try{BAN.L=banRead(JSON.parse(localStorage.getItem('shtBans')||'null'))}catch(e){}
const banOf=i=>{const b=Object.hasOwn(BAN.L,i)?BAN.L[i]:null;return b&&(!b.e||b.e>Date.now())?b:null};
// the phone remembers the banned number: another account on it does not help until that number is let go
function banMe(){let m='';try{m=localStorage.getItem('shtBan')||''}catch(e){}const i=banOf(ACC.id)?ACC.id:banOf(m)?m:'';try{if(i)localStorage.setItem('shtBan',i);else if(m&&BAN.ok)localStorage.removeItem('shtBan')}catch(e){}return i?{i,...banOf(i)}:null}
async function banLoad(){BAN.t=performance.now();try{const r=await fetch(BNU,{cache:'no-cache'});if(!r.ok)return;const o=await r.json();if(!o||!o.bans)return;BAN.L=banRead(o);BAN.ok=1;try{localStorage.setItem('shtBans',JSON.stringify(o))}catch(e){}banApply()}catch(e){}}
const banTill=b=>b.e?'до '+new Date(b.e).toLocaleString('uk',{day:'numeric',month:'long',year:'numeric',hour:'2-digit',minute:'2-digit'}):'назавжди';
function banNote(){const b=banMe(),q=sheet('banS','<h2>Акаунт заблоковано</h2><p class="b1"></p><p class="b2"></p><p>Грати з ботами можна, гра з іншими гравцями закрита.</p><a class="sgo">Зрозуміло</a>');
 q.querySelector('.b1').textContent=b?'Причина: '+(b.r||'порушення правил гри')+'. Блокування '+banTill(b)+'.':'Тебе не пустили в цю гру: акаунт у списку заблокованих.';q.querySelector('.b2').textContent='Твій ID: '+(b?b.i:ACC.id);q.querySelector('.sgo').onclick=()=>q.classList.remove('on')}
// stops the way into the match with a friend
function banStop(){if(!banMe())return 0;if(ON.on)onLeave();ON.ui=0;onUI();banUI();banNote();return 1}
function banUI(){const b=banMe();let e=$('banB');if(!b){if(e)e.remove();return}if(!e){e=document.createElement('button');e.id='banB';e.onclick=banNote;$('onBtn').before(e)}e.textContent='Акаунт заблоковано '+banTill(b)}
// the host turns somebody away; the word goes first, the line is cut a moment later
function banKick(p){lkRel(p,{k:'ban'});setTimeout(()=>{if(LK.P.get(p.id)===p)lkDrop(p)},900)}
function banApply(){banUI();if(!ON.on)return;if(banStop())return;if(ON.host){for(const h of onGs())if(h.pr&&!h.bk&&banOf(h.u)){h.bk=1;say(h.n+' заблокований',2600);banKick(h.pr)}}else banHost()}
function banHost(){const h=ON.H.get(0);if(ON.host||!h||!banOf(h.u))return 0;onLeave();ON.ui=0;onUI();onNote('Гравця, який створив цю гру, заблоковано.');return 1}
// whom this phone played with: the page of bans shows them, so that nobody has to ask for a number
function banMet(h){if(!h.u||h.u===ACC.id)return;try{const M=JSON.parse(localStorage.getItem('shtMet')||'{}'),o=M[h.u];if(o&&o.n===h.n&&Date.now()-o.t<6e4)return;M[h.u]={n:h.n,t:Date.now()};localStorage.setItem('shtMet',JSON.stringify(Object.fromEntries(Object.entries(M).sort((a,b)=>b[1].t-a[1].t).slice(0,40))))}catch(e){}}
BOOT.after.push(()=>{if(ACC.n&&!ACC.id){ACC.id=(1e7+Math.random()*9e7|0)+'';try{localStorage.setItem('shtAcc',JSON.stringify(ACC))}catch(e){}accUI()}
 banUI();if(!SITE)return;banLoad();setInterval(()=>{if(!document.hidden&&performance.now()-BAN.t>(ON.on?12e4:6e5))banLoad();else banUI()},3e4)});
document.addEventListener('visibilitychange',()=>{if(SITE&&!document.hidden&&performance.now()-BAN.t>12e4)banLoad()});
// seven taps on the version in the settings open the page of bans
{let n=0,t=0;document.addEventListener('click',e=>{if(!e.target.closest||!e.target.closest('.verl'))return;const x=performance.now();n=x-t<900?n+1:1;t=x;if(n>=7){n=0;if(SITE)location.href='ban.html'}})}
