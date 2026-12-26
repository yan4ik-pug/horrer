// ---- account: nick, number and picture; they stay on this phone ----
const ACC={n:'',id:'',a:-1,p:'',t:0};try{const a=JSON.parse(localStorage.getItem('shtAcc')||'null');if(a&&typeof a.n=='string'&&a.n)Object.assign(ACC,{n:a.n.slice(0,14),id:String(a.id||''),a:a.a|0,p:typeof a.p=='string'&&/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(a.p)?a.p:'',t:+a.t||0})}catch(e){}
if(ACC.n)P.name=ACC.n;
function avSet(e,a,p){e.style.backgroundImage='url('+(p||'d/av.jpg?v=1')+')';e.style.backgroundSize=p?'cover':'700% 200%';e.style.backgroundPosition=p?'center':(a%7)/6*100+'% '+(a/7|0)*100+'%';return e}
const avEl=(a,p)=>{const e=document.createElement('i');e.className='av';return avSet(e,a,p)};
function accUI(){const b=$('prof');if(!b)return;const r=RANKS[rankOf(xp)][0];b.querySelector('b').textContent=ACC.n||'Гравець';b.querySelector('small').textContent=r+(ACC.id?' · ID '+ACC.id:'');avSet(b.querySelector('.av'),Math.max(0,ACC.a),ACC.p)}
// a photo becomes a small square
const accShot=f=>new Promise((ok,er)=>{const im=new Image(),u=URL.createObjectURL(f);im.onload=()=>{try{const w=im.naturalWidth,h=im.naturalHeight,s=Math.min(w,h),c=document.createElement('canvas');c.width=c.height=160;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(im,(w-s)/2,(h-s)*.34,s,s,0,0,160,160);URL.revokeObjectURL(u);ok(c.toDataURL('image/jpeg',.86))}catch(e){er(e)}};im.onerror=()=>{URL.revokeObjectURL(u);er(Error('photo'))};im.src=u});
function regOpen(ed,done){let q=$('reg');if(!q){q=document.createElement('div');q.id='reg';document.body.append(q)}
 const cur={a:ACC.a<0?0:ACC.a,p:ACC.p};q.className='on'+(ed?' ed':'');
 q.innerHTML='<form class="rg" autocomplete="off" novalidate><h2></h2><div class="ru"><label class="rp"><i class="av"></i><u><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.4"/></svg></u><input type="file" accept="image/*" aria-label="Фото"></label><div class="rn"><input type="text" maxlength="14" placeholder="Придумай нік" enterkeyhint="done" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Нік"><small></small></div></div><div class="ra"></div><div class="rb"></div></form>';
 const f=q.firstChild,nm=f.querySelector('input[type=text]'),sm=f.querySelector('small'),av=f.querySelector('.rp .av'),ra=f.querySelector('.ra'),rb=f.querySelector('.rb'),h0=ed?(ACC.id?'ID '+ACC.id+' · ':'')+RANKS[rankOf(xp)][0]:'Натисни на коло, щоб додати фото';
 f.querySelector('h2').textContent=ed?'Мій акаунт':'Створи акаунт';nm.value=ACC.n;sm.textContent=h0;
 const show=()=>{avSet(av,cur.a,cur.p);[...ra.children].forEach((e,i)=>e.classList.toggle('sel',!cur.p&&i==cur.a))},say_=(t,er)=>{sm.textContent=t;sm.className=er?'er':''};
 for(let i=0;i<14;i++){const e=avEl(i);e.onclick=()=>{cur.a=i;cur.p='';show()};ra.append(e)}show();if(cur.a>3)requestAnimationFrame(()=>{ra.scrollLeft=ra.children[cur.a].offsetLeft-ra.offsetLeft-70});
 f.querySelector('input[type=file]').onchange=async e=>{const g=e.target.files&&e.target.files[0];e.target.value='';if(!g)return;say_('Відкриваю фото…');try{cur.p=await accShot(g);show();say_('Фото додано')}catch(x){say_('Це фото не відкрилось, спробуй інше',1)}};
 const b=document.createElement('button');b.type='submit';b.textContent=ed?'Зберегти':'Почати гру';rb.append(b);if(!ed&&SITE){const c=document.createElement('button');c.type='button';c.className='rt';c.textContent=PC_||!touch?'Вже граєш на телефоні? Забери свій прогрес':'Вже маєш акаунт? Забери його з іншого пристрою';c.onclick=()=>trOpen(1);f.append(c)}
 if(ed){const c=document.createElement('button');c.type='button';c.className='alt';c.textContent='Закрити';c.onclick=()=>{q.className=''};rb.append(c)}
 nm.oninput=()=>{if(sm.className)say_(h0)};
 f.onsubmit=e=>{e.preventDefault();const n=nm.value.replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2066-\u2069]/g,'').replace(/\s+/g,' ').trim().slice(0,14);if([...n].length<2){say_('Нік має бути від 2 до 14 символів',1);q.classList.remove('bad');void q.offsetWidth;q.classList.add('bad');nm.focus();return}
  nm.blur();Object.assign(ACC,{n,a:cur.a,p:cur.p,id:ACC.id||(1e7+Math.random()*9e7|0)+'',t:ACC.t||Date.now()});try{localStorage.setItem('shtAcc',JSON.stringify(ACC))}catch(x){}
  P.name=n;accUI();q.className='';done&&done()}}
$('prof').onclick=()=>regOpen(1);accUI();
// the first screen goes away when the menu has its pictures and the agent; a new player makes an account first
BOOT.need=()=>{const L=Object.keys(TH0),e=AGF[SK[equip[3]].ag];return L.filter(f=>THA[f]&&THA[f].ok).length/L.length*.55+(e&&e.m&&PV.m?.45:0)};
BOOT.then=()=>{if(ACC.n)return BOOT.end();$('boot').classList.add('reg');regOpen(0,()=>{auUnlock();BOOT.end()})};
