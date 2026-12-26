// ===== the match loads: picture of the map and true facts; behind it everything heavy is made ready, then you are shown with your team =====
const ML={on:0},TI={on:0,T:0};
const MLF=[
 [0,'Присядь перед пострілом: кулі летять купчастіше.'],
 [0,'Перша куля, коли стоїш на місці, летить майже точно в центр.'],
 [0,'Тільки СТ мають «Вихор», «Тишу», «Бульдог», «Сапсан», «Стриж», «Таран», «Іскру» і «Рись».'],
 [0,'Тільки Т мають «Автомат», «Полоз», «Гадюку», «Сарану», «Обріз» і «Жало».'],
 [0,'В «Обрізі» лише два набої, зате впритул він б\'є найсильніше.'],
 [0,'«Автомат» вбиває зблизька одним пострілом у голову навіть крізь шолом.'],
 [0,'СТ починає з тихим пістолетом, Т зі звичайним.'],
 [0,'Кусачки може купити тільки СТ.'],
 [0,'Кусачки знешкоджують заряд за 5 секунд. Без них треба 10.'],
 [0,'Після закладення заряд вибухає через 40 секунд.'],
 [0,'Дим стоїть 15 секунд. Вороги крізь нього не бачать.'],
 [0,'Димова граната гасить вогонь.'],
 [0,'Сліпуча граната засліплює на 3 секунди. Сам на неї не дивись.'],
 [0,'Запальна граната палить підлогу 7 секунд.'],
 [0,'Бронежилет бере на себе половину шкоди в тіло.'],
 [0,'Шолом рятує від пострілу в голову: шкода майже вдвічі менша.'],
 [0,'Сильний удар ножем у спину вбиває з одного разу.'],
 [0,'За вбивство ножем дають $1500, за звичайне $300.'],
 [0,'З ножем у руках ти біжиш на 20% швидше.'],
 [0,'Вороги чують твій біг за 15 метрів. Присядь, і кроків не чутно.'],
 [0,'Зброю з глушником чути тільки зовсім поруч.'],
 [0,'Кулі пробивають дошки і тонкий метал.'],
 [0,'Снайперка без прицілу майже не влучає. Спершу натисни приціл.'],
 [0,'Програли раунд? За кожну поразку підряд дають більше грошей.'],
 [0,'Купувати зброю можна в перші 15 секунд раунду, біля своєї бази.'],
 [0,'Натисни на рахунок угорі, щоб побачити обидві команди.',1],
 [0,'Tab показує рахунок і обидві команди.',2],
 [0,'Колесо миші перемикає зброю, а Q бере попередню.',2],
 [0,'Клавіша 4 обирає, яку гранату кине G.',2],
 [1,'Щоб відчинити двері, просто натисни на них.',1],
 [1,'Двері відчиняє клавіша E.',2],
 [1,'Двері можна розбити кулями, ножем або гранатою.'],
 [1,'Зачинені двері ховають тебе, але дошки кулі пробивають.'],
 [2,'Перемагає той, хто перший набере 30 вбивств.'],
 [3,'Останній рівень гонки озброєнь: ніж.']];
let MLB=[];
// the picture of the chosen map is fetched beforehand
const mlPic=()=>{(new Image()).src='maps/w'+mapI+'.jpg?v=5'};BOOT.after.push(()=>setTimeout(mlPic,1200));$('mapSel').addEventListener('click',()=>setTimeout(mlPic,60));
const mlNeed=()=>[...new Set([...AGM[mapI].flat(),SK[eqA[0]].ag,SK[eqA[1]].ag,...onAgs()])];
function mlFact(){const e=$('mlF');if(!e)return;if(!MLB.length){const nw=v2on(mapI)?1:0;MLB=MLF.filter(f=>(!f[2]||(f[2]==1)==touch)&&(!f[0]||f[0]==1&&nw||f[0]==2&&gm==0||f[0]==3&&gm==4)).map(f=>[Math.random()-(f[0]>1?1:0),f[1]]).sort((a,b)=>a[0]-b[0]).map(f=>f[1])}
 e.classList.remove('in');void e.offsetWidth;e.lastChild.textContent=MLB.shift();e.classList.add('in')}
function mlOpen(){if(ML.on)return;let e=$('ml');if(!e){e=document.createElement('div');e.id='ml';e.innerHTML='<div class="mi"></div><button id="mlX">Назад</button><div class="mw"><small id="mlG"></small><b id="mlN"></b><p id="mlF"><i>Факт</i><span></span></p><div class="mb"><p><span id="mlT"></span><b id="mlP"></b></p><span class="bar"><i id="mlB"></i></span></div></div>';document.body.append(e);$('mlX').onclick=mlBack}
 const i=e.querySelector('.mi');i.style.backgroundImage='url(maps/w'+mapI+'.jpg?v=5),url(data:image/jpeg;base64,'+MBG[mapI]+')';
 $('mlG').textContent=GMN[gm]+(gm==5&&CUP&&cupOpp()!=null?': '+CTM[CUP.t][0]+' проти '+CTM[cupOpp()][0]:'')+(ON.on>1?ON.vs?' · команда на команду':' · разом із другом':'');$('mlN').textContent=MAPS[mapI].n;$('mlX').style.display=ON.on>1&&!ON.host?'none':'';
 MLB=[];mlFact();clearInterval(ML.fi);ML.fi=setInterval(mlFact,4600);
 Object.assign(ML,{on:1,p:0,pt:-1,t0:performance.now(),q:null,n:0});mlNeed().forEach(n=>agGet(n));for(const i of [myRf(0),myRf(1),pst(0),pst(1)])glSkinMat(MKEY[W[i].m||W[i].t],skinFor(i));e.className='on';mlSay('Завантажую карту');mlTick()}
function mlSay(t){UT('mlT',t)}
function mlBar(p){ML.p=Math.max(ML.p,p);const n=Math.round(ML.p*100);if(n!==ML.pt){ML.pt=n;$('mlP').textContent=n+'%';$('mlB').style.transform='scaleX('+ML.p+')'}}
function mlBack(){if(ML.on!==1)return;if(ON.on>1){onOff();return}ML.on=0;clearInterval(ML.fi);$('ml').className='';if(touch&&document.exitFullscreen&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})}
function mlTick(){if(ML.on!==1)return;const L=mlNeed(),a=L.filter(n=>AGF[n]&&AGF[n].m).length/L.length,m=v2on(mapI)&&!BM.m?v2prg():1,t=performance.now()-ML.t0,g=GNP.ok||t>40000;
 mlBar(Math.min(.76*m+.08*a+.02*GNP.n,.3+t/2600));mlSay(FF.bad&&performance.now()-FF.bad<9000?'Немає інтернету. Пробую ще раз':m<1?'Завантажую карту':a<1?'Завантажую агентів':!g?'Завантажую зброю':'Готую матч');
 // an agent that does not come must not stop the match: a plain body stands in for it
 if(m>=1&&g&&(a>=1||t>45000&&L.some(n=>AGF[n]&&AGF[n].m))&&t>900){if(onGate(1)){mlGo();return}mlSay('Чекаю друга')}setTimeout(mlTick,80)}
// one heavy thing per frame, so that the bar moves on
function mlGo(){ML.on=2;$('mlX').style.display='none';mlSay('Готую матч');const fr=()=>new Promise(r=>{let d=0;const f=()=>{if(!d){d=1;r()}};requestAnimationFrame(()=>setTimeout(f,0));setTimeout(f,120)}),
 Q=[()=>{$('menu').style.display='none';if(ON.on>1)ON.run=1;startMatch();state='play';resetRound();if(mode==2)freezeT=99;roundXP=0;roundKills=0;if(ON.G)onStashIn();applyLayout();upd()},
  ...bots.map(b=>()=>{if(b.on)lodAll(b)}),()=>{RDM.n===-1&&radar();radar()},...mlNeed().map(n=>()=>{const m=AGF[n]&&AGF[n].m;if(m){R.initTexture(m.map);if(m.normalMap)R.initTexture(m.normalMap)}}),
  ()=>{for(let i=0;i<8&&SKU.length;i++)skUp()},()=>warmFX(),()=>resCal(0),()=>resCal(1),()=>resCal(2),()=>{if(mode==1&&!(ON.G&&ON.r.mid))tiStart(0)},()=>wuTick()];
 (async()=>{const n=Q.length;for(let i=0;i<n;i++){await fr();if(!ML.on)return;try{Q[i]()}catch(e){console.error(e)}mlBar(.88+.09*(i+1)/n)}
  // the first pictures are drawn behind the screen: it opens when they run evenly
  ML.on=3;ML.n=0;ML.ok=0;const t1=performance.now();let last_=t1;const see=()=>{if(ML.on!==3)return;const t=performance.now(),d=t-last_;last_=t;ML.n++;ML.ok=d<48?ML.ok+1:0;mlBar(.97+.03*Math.min(1,ML.n/10));
   if((ML.n>=10&&ML.ok>=5||t-t1>2500)&&t-ML.t0>3300){mlBar(1);setTimeout(mlEnd,120)}else requestAnimationFrame(see)};requestAnimationFrame(see)})()}
// with a friend: both begin at the same moment
function mlEnd(){if(ML.on!==3)return;if(!onGate(2)){mlSay('Чекаю друга');setTimeout(mlEnd,60);return}ML.on=0;clearInterval(ML.fi);const e=$('ml');e.className='on off';setTimeout(()=>{if(!ML.on)e.className=''},460);if(TI.on)tiShow();else fightOn();setTimeout(agDrop,6000)}
// the fight begins: the time before it starts to run
function fightOn(){if(state!=='play')return;last=performance.now();freezeT=mode==2||ON.G&&ON.r.mid?.01:10;lastN=-1;if(touch)$('ctl').style.display='block';else plock();DRW=0;PMT=9;fireT=.25;if(AC)sbPlay('draw',null,.2,RJ());upd();
 if(mode==1){setTimeout(taskSay,250);if(canBuy())setTimeout(()=>{if(canBuy())say('Час закупівлі: натисни '+(touch?'КУПИТИ':'B'),1900)},3000)}else say(gm==0?'Набери '+DMT+' вбивств':'Кожне вбивство дає нову зброю',2400);voice(mode==2?'Вперед!':defR?'Захищаємо точки':'Атакуємо')}
const taskSay=()=>{if(state==='play'&&mode==1)say(defR?'ЗАХИСТ: не дай ворогам закласти заряд':bombC===P?'АТАКА: заряд у тебе! Заклади його на A або B':'АТАКА: заряд несе '+(bombC?bombC.name:'союзник')+'. Прикривай його',2800)};
// every size of a body and its weapon is made before the fight, not in it
function lodAll(b){b.g.updateMatrixWorld(true);for(const lv of [1,2,0]){b._lv=null;botLODb(b,lv)}}

// --- your team at the start of a half: who you are for, what to do, who stands beside you ---
// free ground around a point, up to 8 m
function clr(x,z,y=0){let d=9;if(BM.m){const M_=BM.m,i=Math.floor((x-M_.nx)*2),j=Math.floor((z-M_.nz)*2);for(let r=0;r<16;r++)for(const [a,c] of [[r,0],[-r,0],[0,r],[0,-r],[r,r],[-r,-r],[r,-r],[-r,r]])if(v2h(M_,i+a,j+c,y,.4)<-90)return r/2;return 8}for(const b of boxes){if(b.top<.4)continue;const dx=Math.max(b.x0-x,0,x-b.x1),dz=Math.max(b.z0-z,0,z-b.z1);d=Math.min(d,Math.hypot(dx,dz))}return d}
// where the team stands: near its own base, on open and sunny ground, with something to see behind it
function tiFind(ref){const C=spots.filter(q=>dst(q,ref)<26&&Math.abs((q.y||0)-(ref.y||0))<2.5).sort((a,b)=>dst(a,ref)-dst(b,ref)).slice(0,46),s=new THREE.Vector3().copy(sun.position).setY(0).normalize(),o=new THREE.Vector3(),d=new THREE.Vector3();let B=null,bs=-1e9;
 for(const q of C){const y=q.y||0,r=clr(q.x,q.z,y);if(r<2)continue;const pr=probeRaw(q.x,q.z,y),lit=pr?Math.min(1,pr[0]):.6;
  for(let k=0;k<16;k++){const a=k/16*Math.PI*2,fx=Math.sin(a),fz=Math.cos(a),r2=clr(q.x+fx*2.6,q.z+fz*2.6,y),r5=clr(q.x+fx*5,q.z+fz*5,y);if(r2<1||r5<.8)continue;
   const side=Math.min(clr(q.x+fz*2.1-fx,q.z-fx*2.1-fz,y),clr(q.x-fz*2.1-fx,q.z+fx*2.1-fz,y));if(side<.5)continue;
   d.set(-fx,.02,-fz).normalize();const h=wallRay(o.set(q.x-fx*1.6,y+1.7,q.z-fz*1.6),d,60),far=h?h.distance:60;if(far<1.2)continue;
   const w=Math.min(r,4)+Math.min(r2,2)+Math.min(side,1.5)+lit*3+(s.x*fx+s.z*fz)*lit*2.2+Math.min(far,24)*.13-dst(q,ref)*.09;if(w>bs){bs=w;B={x:q.x,y,z:q.z,a}}}}
 return B}
const TIW=[[9,20,4,19],[16,14,4,15]];
function tiStart(half){const s=mySide(),ref=SPW?(defR?SPW.ct:SPW.t):{x:P.x,y:P.y,z:P.z},c=tiFind(ref);if(!c)return 0;
 const ai=myAg();if(!EMO.g)EMO.g=new THREE.Group();if(EMO.ai!==ai||!AGF[ai]){EMO.g.clear();EMO.m=buildModel(EMO.g,AG[ai]);EMO.ai=ai}scene.add(EMO.g);EMO.g.visible=true;Object.assign(EMO.m,{g:EMO.g,on:true,alive:true,crv:0,fall:1});TI.me=EMO.m;tiGun(EMO.m,myRf(s),1);botPF(EMO.m);
 const L=[{m:EMO.m,g:EMO.g,n:ACC.n||'Ти',me:1}];[...bots].sort((a,b)=>!!b.hum-!!a.hum).forEach(b=>{if(b.on&&b.team==0&&b.body&&L.length<5){const k=L.length-1,hs=b.hum&&b.hum.sk;L.push({m:b,g:b.g,n:b.name,w:b.w,p:b.g.position.clone(),r:b.g.rotation.y});b.ti=1;if(hs)tiGun(b,SGN[s].r.find(i=>hs[i]&&gunOk(i))??SGN[s].r[0],1,hs);else tiGun(b,TIW[s][k%4]);botLODb(b,0)}else if(b.on)b.g.visible=false});
 const fx=Math.sin(c.a),fz=Math.cos(c.a),rx=fz,rz=-fx,ord=L.length==2?[.5,-.5]:[0,-1,1,-2,2];L.forEach((o,i)=>{const k=ord[i],x=c.x+rx*k*1.06-fx*Math.abs(k)*.52,z=c.z+rz*k*1.06-fz*Math.abs(k)*.52,y=BM.m?floorAt(x,z,c.y+.5):0;o.g.position.set(x,y,z);o.g.rotation.set(0,c.a+Math.PI-k*.13,0);o.k=k;o.ph=i*1.7;tiLit(o)});
 Object.assign(TI,{on:1,T:0,c,L,s,half});document.body.classList.add('tib');
 let e=$('ti');if(!e){e=document.createElement('div');e.id='ti';document.body.append(e);e.addEventListener('click',()=>{if(TI.on&&!ML.on&&TI.T>.7)tiEnd()})}
 e.innerHTML='<div class="th"><i>'+(s?'<svg viewBox="0 0 24 24"><path d="M12.6 1.8c.5 4.1 5.9 6.400 5.900 12.200a6.500 6.500 0 0 1-13 0c0-2.600 1.300-4.300 2.600-5.500 0 2 .8 3 1.900 3.400.9-3.300.4-6.600 2.600-10.100z"/></svg>':'<svg viewBox="0 0 24 24"><path d="M12 1.800l8.300 3v6.400c0 5.200-3.500 9.200-8.300 11-4.800-1.800-8.300-5.800-8.300-11V4.800z"/><path d="M7.700 11.700l3.100 3.100 5.600-6" class="ln"/></svg>')+'</i><div><small></small><b></b><span></span></div></div><u>'+(touch?'Торкнись':'Натисни пробіл')+', щоб пропустити</u><div class="tc"></div>';
 e.querySelector('small').textContent=half?'Зміна сторін':gm==5&&CUP?CTM[CUP.t][0]+' грає за':'Ти граєш за';e.querySelector('b').textContent=(s?'БОЙОВИКИ':'СПЕЦНАЗ');e.querySelector('.th span').textContent=defR?'Захист: не дай закласти заряд на A і B':'Атака: заклади заряд на A або B';
 const T=e.querySelector('.tc');[...L].sort((a,b)=>a.k-b.k).forEach((o,i)=>{const d=document.createElement('div');d.className=o.me?'me':'';d.style.animationDelay=(.35+i*.08)+'s';d.append(o.me?avEl(ACC.a<0?0:ACC.a,ACC.p):onAv(o.m));const n=document.createElement('span');n.textContent=o.n;d.append(n);T.append(d)});
 TI.cls=(s?'t':'ct')+' on';if(!ML.on)tiShow();return 1}
function tiShow(){TI.T=0;last=performance.now();$('ti').className=TI.cls;sbPlay('intro',null,.42,TI.s?.92:1,.05)}
// a rifle for the picture; the weapon of the round comes back afterwards
function tiGun(m,i,me,sk){if(!gunOk(i))i=myRf(ownS(i)<0?0:ownS(i));const w=W[i],k=MKEY[w.m||w.t],a=m.arms;a.children.filter(c=>c.userData.bg).forEach(c=>a.remove(c));m.wt=w.m||w.t;botGun(a,a.userData.side,'n',k);if(me&&GLM[k]){const o=a.children[a.children.length-1].children[0];o.geometry=gG(k);o.material=glSkinMat(k,sk?sk[i]||0:skinFor(i))}}
function tiLit(o){const U=o.m._pfU;if(!U)return;const r=probeRaw(o.g.position.x,o.g.position.z,o.g.position.y);if(!r)return;const h=hemi.color,am=hemi.intensity;U.value.set(Math.max(.55,r[4]/(h.r*am)),Math.max(.55,r[5]/(h.g*am)),Math.max(.55,r[6]/(h.b*am)),r[0])}
function tiCam(dt){if(!ML.on)TI.T+=dt;const c=TI.c,t=TI.T,e=1-Math.pow(1-Math.min(1,t/4.8),2),fx=Math.sin(c.a),fz=Math.cos(c.a),sd=-1.15+1.75*e,r=4.95-.85*e,h=1.02+.26*e;
 cam.position.set(c.x+fx*r+fz*sd,c.y+h,c.z+fz*r-fx*sd);cam.lookAt(c.x+fz*sd*.25,c.y+1.12,c.z-fx*sd*.25);const fv=SCR.w>SCR.h?46:62;if(cam.fov!==fv){cam.fov=fv;cam.updateProjectionMatrix()}
 for(const o of TI.L)agStand(o.m,o.ph+t+(o.me?0:.4),0,0);if(t>4.8&&!TI.e)tiEnd()}
function tiEnd(){if(!TI.on||TI.e)return;TI.e=1;cut(()=>{tiStop();fightOn()})}
function tiStop(){if(!TI.on)return;TI.on=TI.e=0;document.body.classList.remove('tib');$('ti').className='';if(EMO.g)EMO.g.visible=false;EMO.ai=-1;
 for(const o of TI.L)if(!o.me){const b=o.m;b.ti=0;b.g.position.copy(o.p);b.g.rotation.set(0,o.r,0);emoReset(b);b.arms.userData.gk=null;setBotGun(b)}bots.forEach(b=>{if(b.on)b.g.visible=true});TI.L=null;cam.fov=SET.fov;cam.updateProjectionMatrix()}
// a short black cut between two pictures
function cut(f){let e=$('cut');if(!e){e=document.createElement('div');e.id='cut';document.body.append(e)}e.className='on';setTimeout(()=>{try{f()}catch(x){console.error(x)}setTimeout(()=>{e.className=''},90)},230)}
// the half: new sides, new agents, all made behind the black picture
function halfIntro(){cut(()=>{state='play';TI.q=1;resetRound();TI.q=0;roundXP=0;roundKills=0;$('spec').style.display='none';bots.forEach(b=>b.on&&lodAll(b));if(!tiStart(1))fightOn();upd()})}
