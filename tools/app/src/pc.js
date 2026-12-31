// ===== a computer: the mouse belongs to the match, keys, the program for Windows, the progress brought over from the phone =====
// The page runs in a browser too. There the mouse is refused for about a second after Esc, so it is asked again; where it is never given, turning works without it
function plock(k=0){const c=R.domElement;clearTimeout(plock.t);if(touch||!c.requestPointerLock||document.pointerLockElement===c||k&&(buyOpen||!ML.on&&(state!=='play'||MENUE.style.display!=='none')))return;
 const no=e=>{if(e&&e.name=='NotSupportedError')plock.r=1;if(e&&/sandbox/i.test(e.message))plock.no=1;else if(k<14)plock.t=setTimeout(plock,k?160:30,k+1)};let p;try{p=c.requestPointerLock(plock.r?undefined:{unadjustedMovement:true})}catch(e){no(e);return}if(p&&p.catch)p.catch(no)}
// the team at the start and the end of the match are skipped with a key or the mouse
function onSkip(){if(VIC.on){if(VIC.T>1.2){clearTimeout(VIC.tm);VIC.done&&VIC.done()}return 1}if(TI.on&&!ML.on){if(TI.T>.7)tiEnd();return 1}return 0}
// Esc closes what lies on top; in a match it opens the pause, and in the program it leads back into the match
function onEsc(){const x=[...document.querySelectorAll('.sht.on .sx')].pop(),menu=MENUE.style.display!=='none';if(x){x.click();return}if(IV.on){$('icl').click();return}if(buyOpen){openBuy(false);return}if(!menu){if(!onSkip())pause();return}
 if(PC_&&(state==='pause'&&!needNew||ON.on>1&&(state==='play'||state==='end')))$('go').click()}
function isFs(){return PC_?PC_.isFull():!!document.fullscreenElement}
function fsGo(){if(PC_)PC_.full();else if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});else document.documentElement.requestFullscreen?.().catch(()=>{})}
document.addEventListener('fullscreenchange',()=>setsUI.f&&setsUI.f());
const WIN=/Windows/.test(navigator.userAgent)&&!touch,// not the address of the site: an old service worker would give the page there instead of the file
 PCU='https://raw.githubusercontent.com/yan4ik-pug/horrer/gh-pages/pc/Shturm-Setup.exe';
// where the program is got: on a computer the file itself, on a phone the address for the computer
function pcGet(){const q=sheet('pcS','<h2>Гра на комп’ютері</h2>'+(WIN?'<p>Програма для Windows: миша, клавіатура, весь екран. Оновлюється сама, грає разом із телефонами.</p><ol class="st"><li><i>1</i><span>Завантаж файл і відкрий його<small>якщо браузер питає, тисни «Зберегти»</small></span></li><li><i>2</i><span>Windows спитає, чи довіряєш: <b>«Докладніше»</b>, потім <b>«Усе одно запустити»</b><small>програма нова і без платного підпису</small></span></li><li><i>3</i><span>Скіни й гроші забери з телефона<small>налаштування (шестерня), «Перенести прогрес»</small></span></li></ol><a class="sgo" target="_blank" rel="noopener">Завантажити для Windows</a>':'<p>Відкрий цю адресу на комп’ютері з Windows і натисни «Завантаж гру на ПК»:</p><b class="adr"></b><p>Скіни й гроші потім перенесеш кодом: налаштування (шестерня), «Перенести прогрес».</p>'));
 if(WIN){const a=q.querySelector('.sgo');a.href=PCU;if(SITE)a.removeAttribute('target');a.onclick=()=>{setTimeout(()=>{a.textContent='Файл завантажується'},300)}}else q.querySelector('.adr').textContent=APPU.replace(/^https:\/\/|\/$/g,'')}
if(!touch){
 // the keys, next to the settings
 const d=document.createElement('div');d.className='kls';d.innerHTML='<h3>Керування</h3><div>'+[['W A S D','рух'],['Миша','огляд'],['Ліва кнопка','вогонь'],['Права кнопка','приціл, удар ножем'],['Колесо, 1 2 3','зброя'],['Q','попередня зброя'],['R','перезарядити'],['G','кинути гранату'],['4','обрати гранату'],['E','заряд, двері, взяти зброю'],['X','викинути зброю'],['B','купити'],['C або Ctrl','присісти'],['Shift','іти тихо'],['Пробіл','стрибок'],['F','оглянути зброю'],['Tab','рахунок'],['Esc','пауза'],['F11','весь екран']].map(([k,t])=>'<p><kbd>'+k+'</kbd><span>'+t+'</span></p>').join('')+'</div>';$('pSet').insertBefore(d,$('sets').nextSibling);
 for(const b of $('tabs').children)b.title=PTIT[b.dataset.p]||'';
 if(PC_){PC_.onFull(()=>setsUI.f&&setsUI.f());
  // there is no cross on a full screen: the way out, a second press agrees
  const x=document.createElement('button');x.id='pcX';x.title='Вийти з гри';let t=0;const off=()=>{t=0;x.className='';x.innerHTML='<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'};off();x.onclick=()=>{if(t){PC_.quit();return}x.className='q';x.textContent='Вийти з гри?';t=setTimeout(off,3000)};document.querySelector('#topbar .tright').append(x)}
 // a closed tab loses the match, and Ctrl with W is pressed there all the time
 else addEventListener('beforeunload',e=>{if(state==='play'&&!ON.on&&MENUE.style.display==='none')e.preventDefault()})}
// ---- the progress goes from one device to another: six digits, the same line as in the match with a friend ----
const TR={code:'',p:null,b:[]};
const trSum=o=>'скінів '+(o.inv||[]).length+', $'+(+o.money||0)+', золото '+(+o.gold||0);
function trOpen(take){if(ON.on){say('Спершу вийди з гри з другом',2200);return}
 const q=sheet('trS','<h2>Перенести прогрес</h2><div class="trm"><button data-t="0">Передати звідси</button><button data-t="1">Забрати сюди</button></div><div class="trb"></div><small class="per"></small><details><summary>Довгим кодом, без інтернету</summary><div></div></details>'),B=q.querySelector('.trb'),E=q.querySelector('.per'),err=t=>{E.textContent=t};q.classList.add('hi');q._x=lkClose;
 const det=q.querySelector('details');det.ontoggle=()=>{if(det.open&&!det.lastChild.childNodes.length)prLong(det.lastChild)};
 const go=t=>{lkClose();err('');[...q.querySelectorAll('.trm button')].forEach(b=>b.classList.toggle('sel',b.dataset.t==t));
  if(t==0){const c=TR.code=String(1e5+lkRnd()%9e5);B.innerHTML='<p>На іншому пристрої відкрий у грі налаштування (шестерня), «Перенести прогрес», «Забрати сюди», і введи:</p><b class="trc"></b><p class="trs"></p>';B.querySelector('.trc').textContent=c.slice(0,3)+' '+c.slice(3);const S=B.querySelector('.trs'),st=x=>{S.textContent=x};st('З’єднуюсь');
   lkOpen(1,'p'+c,{info:n=>{if(!TR.p)st(n?'Чекаю на інший пристрій':'З’єднуюсь')},full:i=>LK.P.size>0&&!LK.P.has(i),up:p=>{TR.p=p;st('Є зв’язок, передаю')},gone:()=>{TR.p=null;if(S.dataset.ok)return;st('Чекаю на інший пристрій')},
    msg:async(p,o)=>{if(o.k=='get'){const s=await progCode(),n=Math.ceil(s.length/9000);lkRel(p,{k:'acc',n:ACC.n,a:ACC.a,id:ACC.id,p:ACC.p||'',t:touch?1:0,c:n});for(let i=0;i<n;i++)lkRel(p,{k:'d',i,s:s.slice(i*9000,i*9000+9000)})}else if(o.k=='ok'){S.dataset.ok=1;st('Готово, прогрес передано. Тут він теж лишився.')}}})}
  else{B.innerHTML='<p>На пристрої, де твої скіни: налаштування (шестерня), «Перенести прогрес», «Передати звідси». Введи код звідти:</p><div class="pin"><input type="text" inputmode="numeric" maxlength="16" placeholder="000 000" autocomplete="off"><button>Забрати</button></div>';const I=B.querySelector('input'),K=B.querySelector('button');I.oninput=()=>{const d=I.value.replace(/\D/g,'').slice(0,6);I.value=d.length>3?d.slice(0,3)+' '+d.slice(3):d;err('')};
   const f=()=>{const c=I.value.replace(/\D/g,'');if(c.length!=6){err('Код має шість цифр');return}K.disabled=true;TR.b=[];TR.a=null;err('Шукаю пристрій');clearTimeout(TR.t);TR.t=setTimeout(()=>{if(TR.a||!q.classList.contains('on'))return;lkClose();K.disabled=false;err('Не знайшов. Перевір код, і хай на тому пристрої лишається відкритим цей екран.')},35000);
    lkOpen(0,'p'+c,{up:p=>{err('Є зв’язок');lkRel(p,{k:'get'})},no:()=>{err('З цим кодом уже хтось з’єднався');K.disabled=false},gone:()=>{if(!TR.a)err('Зв’язок зник')},msg:async(p,o)=>{if(o.k=='acc')TR.a=o;else if(o.k=='d'&&TR.a){TR.b[o.i|0]=String(o.s);err('Забираю');if(TR.b.filter(x=>x).length<TR.a.c)return;const g=await BOOT.dec(TR.b.join(''));if(!g){err('Прийшло не все, спробуй ще раз');K.disabled=false;return}lkRel(p,{k:'ok'});trTake(q,B,E,g,TR.a)}}})};K.onclick=f;I.onkeydown=e=>{if(e.key=='Enter')f()};if(!touch)setTimeout(()=>I.focus(),60)}};
 for(const b of q.querySelectorAll('.trm button'))b.onclick=()=>go(+b.dataset.t);go(take?1:0)}
// what came is shown first; the settings of this device stay as they are
function trTake(q,B,E,g,a){E.textContent='';const nm=String(a.n||'').replace(/[<>\u0000-\u001f]/g,'').slice(0,14),had=!!ACC.n&&(inv.length>3||xp>0);B.innerHTML='<p class="trn"></p><p class="tro"></p><div class="pin"><button style="flex:1">Взяти</button></div>';B.querySelector('.trn').textContent=(nm?nm+': ':'')+trSum(g.shturm);B.querySelector('.tro').textContent=had?'Те, що тут, заміниться: '+trSum({inv,money:bank,gold})+'.':'';
 B.querySelector('button').onclick=()=>{const S=g.shturm.set||{};g.shturm.set=touch&&a.t?{...S,dq:SET.dq}:{...SET,sklU:!!(SET.sklU||S.sklU),skl:!!S.skl};BOOT.put(g);
  if(nm)try{const p=typeof a.p=='string'&&a.p.length<9e4&&/^data:image\/(jpeg|webp|png);base64,[A-Za-z0-9+/=]+$/.test(a.p)?a.p:'';localStorage.setItem('shtAcc',JSON.stringify({n:nm,a:Math.min(13,Math.max(0,a.a|0)),id:String(a.id||'').replace(/\D/g,'').slice(0,9),p,t:Date.now()}))}catch(e){}
  BOOT.frozen=1;lkClose();setTimeout(()=>location.reload(),900);E.textContent='Готово, гра перезапускається'}}
appCard();
