# an own account for the money of the menu; half of the cases for gold, the others very dear; settings in groups; the help for the author
import re
sub("allyCount=2,money=800,daily","allyCount=2,money=800,bank=800,daily")
sub("if(typeof d.money=='number')money=d.money;","if(typeof d.money=='number')bank=d.money;")
sub("equip,eqA,money,gold,daily","equip,eqA,money:bank,gold,daily")
sub("money+=mode==2?100:how=='ножем'?1500:300;","earn(mode==2?100:how=='ножем'?1500:300);")
sub("function save(){","const earn=n=>{money+=n;bank+=n},usd=n=>'$'+String(Math.round(n)).replace(/\\B(?=(\\d{3})+$)/g,'\\u00a0');\nfunction save(){")
sub("money=Math.min(16000,money+(win?3250:1400+500*Math.min(4,lsT[0]-1)));","{const a=win?3250:1400+500*Math.min(4,lsT[0]-1);bank+=a;money=Math.min(16000,money+a)}")
sub("money+=300;","earn(300);",2)
sub("$('wallet').textContent='$'+money;{const gt=$('goldTop');if(gt)gt.textContent='🪙 '+gold;","$('wallet').textContent=usd(bank);{goldUI();")
s=s.replace("money+=sellPrice(","bank+=sellPrice(")
sub("if(!free&&money<cs.p)return;if(!free)money-=cs.p;","if(!free&&bank<cs.p)return;if(!free)bank-=cs.p;")
sub("скінів, $'+money","скінів, '+usd(bank)")
sub("trSum({inv,money,gold})","trSum({inv,money:bank,gold})")
sub("else{money+=r;addGold(10)","else{bank+=r;addGold(10)")
sub("' 🪙 і безкоштовний '","' золота і безкоштовний '");sub("'. Нагорода +'+g+' 🪙.'","'. Нагорода +'+g+' золота.'")
sub("отримує 60 🪙 і","отримує 60 золота і");sub("' 🪙 золота! Дякую за підтримку ❤️'","' золота! Дякую за підтримку'")
sub('id="goldTop">🪙 0</div>','id="goldTop">0</div>')
sub("const DON=[['Золотий кейс',100],['Потужний',200],['Перчатковий',350],['Ніжовий',500]];","""const DON=[['Золотий кейс',100],['Літо',120],['Космос',160],['Гроза',180],['Потужний',200],['Живий кейс',220],['Золото',240],['Дракони',300],['Перчатковий',350],['Ніжовий',500]];
{const Q={'Пустельний кейс':40000,'Лови аптечку':45000,'Троян 3':55000,'Нічний кейс':60000,'Мопсоленд':60000,'#Пекінес(67)':67000,'Кейс «Арсенал»':70000,'Толян':75000,'Hot / Cold':80000,'Кейс агентів':90000,'100skins':100000};for(const c of CASES)c.p=Q[c.n]||Math.max(c.p*8,50000)}""")
i=s.index("function addGold(n){");j=s.index("function caseArt(cs)");s=s[:i]+"""const GIC='<svg class="gi" viewBox="0 0 24 24" aria-hidden="true"><path fill="#ffe9a0" d="M7.2 7.5h9.6l1.6 3.2H5.6z"/><path fill="#ffc531" d="M5.6 10.7h12.8L21.5 18h-19z"/><path fill="#d98a12" d="M2.5 18h19l-.6 1.6H3.1z"/><path fill="#fff3c4" d="M7.2 12.3h2.2l-1.5 4H5.6z"/></svg>';
function goldUI(){const t=$('goldTop');if(t&&t._g!==gold){t._g=gold;t.innerHTML=GIC+gold}}
function addGold(n){gold+=n;goldUI()}
const csSkins=cs=>cs.agents?'Агенти й скіни':cs.pool.length+' скінів'+(cs.pool.some(i=>SK[i].w==2)?', є ножі':'');
function donShop(){const d=$('don');if(!d)return;let row=d.querySelector('.cases');if(!row){d.innerHTML='<div class="csh"><b>За золото</b><small>Золото дають за перемоги, поразки і щоденний вхід</small></div><div class="cases"></div>';row=d.querySelector('.cases');const h=document.createElement('div');h.className='csh usd';h.innerHTML='<b>За долари</b><small>Долари заробляєш у матчах: вбивства, раунди, заряд, продаж скінів</small>';$('cases').before(h);if(!window.STORE)$('cases').after(donCard())}
 DON.forEach(([nm,pr])=>{const cs=CASES.find(c=>c.n==nm);if(!cs)return;const fi=CASES.indexOf(cs),fr=freeC[fi]>0,c=caseCard(cs,csSkins(cs),()=>{if(rolling)return;if(freeC[fi]>0){openCase(cs);donShop();return}if(gold<pr)return;gold-=pr;save();openCase(cs,true);donShop()});if(!c.parentNode){c.classList.add('gcard');row.append(c)}caseBtn(c,fr?'Безкоштовно':GIC+pr,!fr&&gold<pr||rolling,fr)})}
function donCard(){const c=document.createElement('div');c.className='dnc';c.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 20.5S3.5 15.4 3.5 9.3A4.6 4.6 0 0 1 12 6.8a4.6 4.6 0 0 1 8.5 2.5c0 6.1-8.5 11.2-8.5 11.2z"/></svg><span><b>Підтримати автора</b><small>Допоможи грі рости й отримай код на золото</small></span><button>Підтримати</button>';c.querySelector('button').onclick=donOpen;return c}
function donOpen(){const q=sheet('dnS','<h2>Підтримати автора</h2><ol class="st"><li><i>1</i><span>Відкрий банку і надішли будь-яку суму</span></li><li><i>2</i><span>У коментарі напиши свій Telegram або Instagram</span></li><li><i>3</i><span>Автор надішле код на золото. Введи його тут</span></li></ol><a class="sgo" target="_blank" rel="noopener">Відкрити банку</a><div class="pin"><input id="rcode" type="text" placeholder="XXXX-XXXX-XXXX" maxlength="20" autocapitalize="characters" autocomplete="off"><button>Активувати</button></div>');q.classList.add('hi');q.querySelector('.sgo').href=DONATE_URL;q.querySelector('.pin button').onclick=()=>redeem($('rcode').value)}

"""+s[j:]
sub("const b=c.lastChild;if(b.textContent!==t)b.textContent=t;","const b=c.lastChild;if(b._t!==t){b._t=t;b.innerHTML=t}")
i=s.index("function shopCases(){");j=s.index("\n",i);s=s[:i]+"function shopCases(){donShop();const q=$('cases');CASES.filter(c=>!DON.some(d=>d[0]==c.n)).sort((a,b)=>a.p-b.p).forEach(cs=>{const fi=CASES.indexOf(cs),fr=freeC[fi]>0,c=caseCard(cs,csSkins(cs),()=>openCase(cs));if(!c.parentNode)q.append(c);caseBtn(c,fr?'Безкоштовно':usd(cs.p),(bank<cs.p&&!fr)||rolling,fr)})}"+s[j:]
# settings
i=s.index("function setsUI(){");j=s.index(";const r=document.createElement('div');r.className='row'",i)
s=s[:i]+"""const SGR=[['Прицілювання','ms sens aimSens fov aa af hold invY'],['Кнопки','bs bo lh'],['Графіка','q fx fs fps'],['Звук','vol voice'],['Гра','skl']],SACT=document.querySelector('#pSet .act');
function setsUI(){const el=$('sets'),apx=document.querySelector('.apx');el.innerHTML='';const G={};SGR.forEach(([n,k])=>{if(touch||n!='Кнопки'){const g=document.createElement('section');g.className='sg';g.innerHTML='<h3></h3>';g.firstChild.textContent=n;el.append(g);k.split(' ').forEach(x=>G[x]=g);G[n]=g}});if(G['Кнопки'])setTimeout(()=>G['Кнопки'].append(SACT),0);if(apx)G['Гра'].append(apx);
 SGR.flatMap(g=>g[1].split(' ')).map(k=>SETS.find(q=>q[0]==k)).filter(Boolean).forEach(([k,n,t,a,b,st])=>{if(k=='skl'&&!SET.sklU||(touch?['ms','hold','fs','fx']:['sens','bs','bo','aa','af','lh']).includes(k))return"""+s[j:]
sub(" el.append(r)})}\n// how many points"," G[k].append(r)})}\n// how many points")
sub("G['Кнопки'].append(SACT),0)","{const g=G['Кнопки'];if(g.isConnected)g.append(SACT)},0)")
sub("s.insertBefore(d,s.children[1]);","s.append(d);setsUI();if(!window.STORE){const c=donCard();c.className='apr dn';d.prepend(c)}")
s=s.replace("bt.className='tg'+(SET[k]?' on':'');bt.textContent=SET[k]?'Увімк.':'Вимк.';","bt.className='tg'+(SET[k]?' on':'');bt.setAttribute('aria-pressed',!!SET[k]);")
s=s.replace("bt.className='tg'+(v?' on':'');bt.textContent=v?'Увімк.':'Вимк.'","bt.className='tg'+(v?' on':'');bt.setAttribute('aria-pressed',v)")
sub("SD('fpsc',SET.fps||LAGN>6?'block':'none')","SD('fpsc',(SET.fps||LAGN>6)&&state==='play'?'block':'none')")
s=re.sub(r"\['5','Донат'.*?\]","['5','Кейси','Половина кейсів за золото','Золото дають за перемоги, поразки і щоденний вхід. Решта кейсів за долари, які заробляєш у матчах.']",s,count=1)
assert '🪙' not in s,s[s.index('🪙')-80:s.index('🪙')+40]
