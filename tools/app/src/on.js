// ===== the match with a friend =====
// One phone keeps the game (the host): bots, score, time, charge. Everybody moves himself, counts his own health and decides what his bullets hit.
// ON.on: 0 alone, 1 in the room, 2 the match loads, 3 the match; ON.M this phone keeps the running match, ON.G it follows one
var ON={on:0,host:0,M:false,G:false,code:'',H:new Map(),E:new Map(),me:0,tm:0,vs:0,bt:0,rn:0,dm:[0,0],sh:[],sn:0,nn:0,wait:[],raw:0,kw:null,ui:0,srv:0};
const ONV='__VER__',HOWS=[null,'ножем','гранатою','вогнем','вибух заряду'],howN=h=>Math.max(0,HOWS.indexOf(h));
// ON.run: the match stands, its rounds are laid out by the host's word
const onSet=v=>{ON.on=v;if(v<3)ON.run=0;ON.M=v>1&&!!ON.host;ON.G=v>1&&!ON.host;document.body.classList.toggle('inon',v>1)};
const onN=(v,d=0)=>typeof v=='number'&&isFinite(v)?v:d,onI=(v,a,b,d=a)=>Number.isInteger(v)&&v>=a&&v<=b?v:d,onT=(v,n=14)=>typeof v=='string'?v.replace(/[\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2066-\u2069]/g,'').slice(0,n):'';
const onR2=v=>Math.round(v*100)/100,onP3=(v,m=400)=>Array.isArray(v)&&v.length==3&&v.every(x=>typeof x=='number'&&isFinite(x)&&Math.abs(x)<m)?v:null;
const onGs=()=>[...ON.H.values()].filter(h=>h.i!==0);
// numbers of everybody in a match: 0 the host, 1-4 his guests, 8 and up the bots
const onId=e=>!e?-1:e.isP?ON.me:e.nid??-1,onEnt=i=>i===ON.me?P:ON.host?(i>0&&i<8?(ON.H.get(i)||{}).b:bots[i-8])||null:ON.E.get(i)||null;
const onSend1=(h,o)=>{if(h&&h.pr)lkRel(h.pr,o)},onAll=(o,no)=>{for(const h of ON.H.values())if(h.pr&&h.st>1&&h!==no)lkRel(h.pr,o)};
const onSkins=()=>{const o={};W.forEach((w,i)=>{const s=skinFor(i);if(s>1&&!DEF.includes(s))o[i]=s});return o};
const onUid=(()=>{let v='';try{v=localStorage.getItem('shtDev')||'';if(!/^[a-z0-9]{8,12}$/.test(v)){v=(lkRnd().toString(36)+lkRnd().toString(36)+'00000000').slice(0,10);localStorage.setItem('shtDev',v)}}catch(e){}return v||lkRnd().toString(36)})();
const onMine=()=>({n:ACC.n||'Гравець',id:onUid,u:ACC.id,a:Math.max(0,ACC.a),ag:[SK[eqA[0]].ag,SK[eqA[1]].ag],kt:onI(SK[equip[2]].kt,0,8),sk:onSkins()});
const onWho=o=>({n:onT(o.n)||'Гравець',id:onT(String(o.id||''),12),u:/^\d{5,9}$/.test(o.u)?String(o.u):'',a:onI(o.a,0,13),ag:[0,1].map(s=>{const g=Array.isArray(o.ag)?o.ag[s]:-1;return AG[g]&&AG[g].side==s?g:AG.findIndex(q=>q.side==s)}),kt:onI(o.kt,0,8),sk:o.sk&&typeof o.sk=='object'?Object.fromEntries(Object.entries(o.sk).filter(([i,s])=>W[+i]&&Number.isInteger(s)&&SK[s]&&(+i==5?SK[s].w==2:SK[s].w<2)).slice(0,30).map(([i,s])=>[+i,s])):{}});
const onVn=v=>{const m=/(\d+)\.(\d+)\.(\d+) (\d+):(\d+)/.exec(v);return m?+m[3]*1e8+ +m[2]*1e6+ +m[1]*1e4+ +m[4]*100+ +m[5]:0};
const onKeep=()=>{try{if(ON.on)localStorage.setItem('shtG',(ON.host?'h':'g')+ON.code+Date.now());else localStorage.removeItem('shtG')}catch(e){}};
const ONF={
 up(p){if(ON.host)return;ON.pr=p;ON.err='';ON.phs=0;ON.mi=JSON.stringify(onMine());lkRel(p,{k:'hi',v:ONV,bn:BAN.n,...onMine()});onUI()},
 msg(p,o){if(!o||typeof o.k!='string')return;if(ON.host)onHostGot(p,o);else if(p===ON.pr)onGuestGot(o)},
 bin(p,d){onBin(p,d)},
 away(){onHud();onUI()},back(){onHud();onUI()},
 gone(p,said){if(ON.host){const h=onGs().find(h=>h.pr===p);if(h)onGone(h,said)}else if(p===ON.pr){ON.pr=null;if(ON.on>1){onLeave();onNote('Друг вийшов із гри. Матч закінчено.')}else{ON.err=said?'end':'lost';ON.H.clear();onUI();if(ON.on)onAgain()}}},
 info(n){ON.srv=n;onUI()},no(){ON.err='full';onUI()},
 full(id){return !LK.P.has(id)&&LK.P.size>=4}};
function onHost(code){onLeave();if(banStop())return;Object.assign(ON,{host:1,code:code||String(1e5+lkRnd()%9e5),me:0,tm:0,err:'',ui:1,t0:performance.now(),vd:0});onSet(1);ON.H.set(0,{i:0,tm:0,...onMine(),p:ACC.p});onKeep();lkOpen(1,ON.code,ONF);onUI()}
function onJoin(code){onLeave();if(banStop())return;Object.assign(ON,{host:0,code,me:-1,tm:0,err:'',ui:1,t0:performance.now(),vd:0,pr:null,lob:null});onSet(1);onKeep();lkOpen(0,code,ONF);onUI()}
// the room went away while nobody played: the guest keeps calling
function onAgain(){const c=ON.code;clearTimeout(ON.ta);ON.ta=setTimeout(()=>{if(ON.on==1&&!ON.host&&!ON.pr&&!LK.P.size)lkOpen(0,c,ONF)},900)}
function onLeave(){const was=ON.on;if(!was)return;lkClose();clearTimeout(ON.ta);onSet(0);onFree();for(const h of ON.H.values())onTagOff(h);ON.H.clear();ON.E.clear();ON.pr=null;ON.r=null;ON.host=0;ON.me=0;ON.tm=0;ON.wait=[];onKeep();if(was>1)onMenuBack();applyGM(gm);onUI();onHud()}
// all bodies belong to this phone again
function onFree(){bots.forEach((b,i)=>{b.remote=false;b.hum=null;b.nid=8+i;b.npa=b.npt=null;b.ks=0;b.crT=0;b.wt=null;if(b.arms&&b.arms.userData)b.arms.userData.gk=null});for(const h of ON.H.values()){onTagOff(h);h.b=null}}
function onStop(){if(VIC.on){clearTimeout(VIC.tm);vicStop()}if(TI.on)tiStop();if(ML.on){ML.on=0;clearInterval(ML.fi);$('ml').className=''}if(buyOpen)openBuy(false);firing=false;mv.x=mv.y=0;$('ctl').style.display='none';$('spec').style.display='none';$('bBuy').style.display='none';showSB(false)}
function onMenuBack(){onStop();state='menu';needNew=true;clearFires();smokeZ.length=0;$('menu').style.display='grid';document.querySelector('h1').textContent='Штурм: Пустеля';$('go').textContent='Грати';$('newr').style.display='none';shop();if(document.exitPointerLock&&document.pointerLockElement)document.exitPointerLock();if(touch&&document.exitFullscreen&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})}
const onNote=t=>{const q=sheet('onS','<h2>Гра з другом</h2><p></p><a class="sgo">Добре</a>');q.querySelector('p').textContent=t;q.querySelector('.sgo').onclick=()=>q.classList.remove('on')};
// ---- the room ----
const onCap=()=>gm==2?(ON.vs?4:2):5;
function onLob(){if(!ON.host||!ON.on)return;const L=[...ON.H.values()].map(h=>({i:h.i,n:h.n,u:h.u,a:h.a,tm:h.tm,ag:h.ag,kt:h.kt,sk:h.sk,pg:h.pr?Math.round(h.pr.rtt):0,aw:h.pr&&h.pr.aw?1:0}));for(const h of onGs())onSend1(h,{k:'lob',L,you:h.i,tm:h.tm,gm,mp:mapI,vs:ON.vs,bt:ON.bt,on:ON.on});onUI()}
const onTeam=()=>{const g=onGs();if(!ON.vs)return 0;const a=g.filter(h=>h.tm==1).length;return a<=g.length-a?1:0};
function onHi(p,o){if(o.v!==ONV){lkRel(p,{k:'ver',v:ONV});ON.vd=onVn(o.v)>onVn(ONV)?1:2;onUI();return}
 if(BAN.m&&BAN.n>onN(o.bn))lkRel(p,{k:'bl',m:BAN.m});else if(BAN.n<onN(o.bn))lkRel(p,{k:'bq'});
 if(banBad(String(o.u))){banKick(p);return}
 let h=onGs().find(h=>h.pr===p||h.id&&h.id===String(o.id));if(h){const old=h.pr;h.pr=p;Object.assign(h,onWho(o));if(old&&old!==p)lkDrop(old);h.st=0;h.bg=0}
 else{const i=[1,2,3,4].find(i=>!ON.H.has(i));if(!i){lkRel(p,{k:'full'});return}h={i,tm:onTeam(),pr:p,st:0,k:0,d:0,lv:0,b:null,...onWho(o)};ON.H.set(i,h)}
 p.ph=new Set();ON.vd=0;onLob();if(ON.on>1){h.st=1;h.rr=-1;h.b=h.b||null;onSend1(h,onStartWord());if(ON.on==3)say(h.n+' повертається в гру',2200)}else sbPlay('tick',null,.4)}
function onHostGot(p,o){if(o.k=='hi')return onHi(p,o);if(o.k=='bl')return void banTake(o.m);const h=onGs().find(h=>h.pr===p);if(!h)return;
 if(o.k=='ph'){if(typeof o.p=='string'&&o.p.length<16000&&/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(o.p)){h.p=o.p;onUI()}}
 else if(o.k=='me'){Object.assign(h,onWho(o));onLook(h);onLob()}
 else if(o.k=='bg'){h.bg=o.v?1:0;onHud();if(ON.M)onAll({k:'bg',i:h.i,v:h.bg},h)}
 else if(o.k=='tm'&&ON.on==1&&ON.vs){h.tm=o.t?1:0;onLob()}
 else if(o.k=='rdy'&&ON.M){h.st=Math.max(h.st,onI(o.s,2,3));onLate(h)}
 else if(ON.M&&h.st>1)onHostEv(h,o)}
// photos go only over the straight line, small
function onPhoto(){const small=p=>{if(ON.phm===p)return ON.phs2;ON.phm=p;ON.phs2='';const im=new Image();im.onload=()=>{const c=document.createElement('canvas');c.width=c.height=72;const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(im,0,0,72,72);ON.phs2=c.toDataURL('image/jpeg',.72)};im.src=p;return''};
 if(ON.host){for(const h of onGs()){if(!h.pr||h.pr.via!=1||!h.pr.ph)continue;for(const q of ON.H.values()){if(q===h||!q.p||h.pr.ph.has(q.i))continue;const s=q.i?q.p:small(q.p);if(!s)continue;h.pr.ph.add(q.i);lkRel(h.pr,{k:'ph',i:q.i,p:s})}}}
 else if(ON.pr&&ON.pr.via==1&&ACC.p&&!ON.phs){const s=small(ACC.p);if(s){ON.phs=1;lkRel(ON.pr,{k:'ph',p:s})}}}
const onStartWord=()=>({k:'st',gm,mp:mapI,vs:ON.vs,bt:ON.bt,mi:ON.mt});
function onStart(){if(!ON.host||ON.on!==1||gm>4)return;const L=onGs().filter(h=>h.pr);if(!L.length||ON.H.size>onCap())return;onStop();onSet(2);Object.assign(ON,{mt:lkRnd()%1e9,rn:0,dm:[0,0],over:0,sh:[],t1:0,t2:0,ds:'',dsS:'',dn:[],pl:null});onFree();for(const h of ON.H.values()){h.k=h.d=h.lv=0;h.st=h.i?1:3;h.b=null;h.old=0;if(h.pr)h.pr.bf=[]}
 for(const h of L)onSend1(h,onStartWord());ON.ui=0;onUI();needNew=true;mlOpen()}
// the host calls the match off while it loads
function onOff(){if(!ON.host||ON.on!==2)return;for(const h of onGs())onSend1(h,{k:'off'});onRoom()}
function onRoom(){onFree();onStop();onSet(1);state='menu';needNew=true;$('menu').style.display='grid';$('go').textContent='Грати';applyGM(gm);ON.ui=1;ON.r=null;ON.go=0;ON.wait=[];shop();onHud();if(ON.host)onLob();else onUI()}
// ---- loading: everybody waits for the slowest ----
function onGate(k){if(ON.on<2)return 1;const t=performance.now();if(ON.host){if(!ON['t'+k])ON['t'+k]=t;const L=onGs().filter(h=>h.pr&&h.st>=k),ok=L.every(h=>h.st>k)||t-ON['t'+k]>(k==1?75000:14000);if(ok&&!L.some(h=>h.st>1)&&L.length&&k==1&&t-ON.t1<150000)return 0;if(ok&&k==2){onAll({k:'go'});onSet(3)}return ok}
 if(!ON['t'+k]){ON['t'+k]=t;if(ON.pr)lkRel(ON.pr,{k:'rdy',s:k+1})}if(k==1)return !!ON.r;if(ON.go||t-ON.t2>20000){onSet(3);const L=ON.wait;ON.wait=[];setTimeout(()=>{if(ON.on==3&&ON.r&&ON.r.rn!==ON.rn){if(TI.on)tiStop();state='end';nextRound()}L.forEach(o=>onGuestGot(o))},0);return 1}return 0}
// ---- the host: bodies for the guests ----
function onFresh(b){Object.assign(b,{on:true,alive:true,hp:100,fall:1,crv:0,crT:0,ammo:null,rl:0,nrl:0,tgt:null,target:null,path:null,dest:null,seeT:0,spot:0,sp1:0,carrier:false,plT:0,fD:0,role:null,hold:null,emo:null,dd:0,ut:[],site:sites[0]});b.g.visible=true;b.g.rotation.set(0,b.g.rotation.y,0)}
function onBody(h){if(h.b)return h.b;const T=h.tm?bots.slice(0,8):bots.slice(8,12),b=T.reverse().find(b=>!b.remote);if(!b)return null;b.remote=true;b.hum=h;b.nid=h.i;b.name=h.n;b.k=h.k;b.d=h.d;b.lf=h.lf|0;b.w=null;b.wt=null;h.b=b;b.arms.userData.gk=null;onDress(b);return b}
function onDress(b){const h=b.hum,ai=h.ag[b.team?1-SIDE:SIDE];b.name=h.n;if(b.agI!==ai)dress(b,ai);onTag(h)}
function onAgs(){return ON&&ON.on?[...ON.H.values()].flatMap(h=>h.ag):[]}
// how many bots stand on each side
function onCount(){const g=onGs().filter(h=>h.b),h1=g.filter(h=>h.tm).length,h0=g.length-h1,dm=gm==0||gm==4,n=gm==2?2:dm?ON.vs?4:7:5,m=dm?ON.vs?4:1:n;botCount=Math.max(0,n-h1);allyCount=Math.max(0,m-1-h0);if(ON.vs&&!ON.bt)botCount=allyCount=0}
// before a round is laid out: the host seats his guests, a guest takes over what the host decided
function onPre(){if(!ON.run)return;if(ON.M){ON.rn=ON.rn%250+1;for(const h of onGs()){if(h.st>1&&h.pr)onBody(h);if(h.b){if(h.b.dg)gunBack(h.b);onFresh(h.b);if(mode==2){const q=v2spawn(h.b.team);h.b.g.position.set(q.x,q.y||0,q.z)}}if(h.pr)h.pr.bf=[]}P.sp1=0;onCount();return}
 const r=ON.r;ON.rn=r.rn;MSD=ON.tm?1-r.ms:r.ms;if(mode==2)SIDE=MSD;score=ON.tm?[r.s[1],r.s[0]]:r.s.slice(0,2);bots.forEach(b=>{b.remote=true});if(ON.pr)ON.pr.bf=[]}
const onSide=()=>ON.tm?1-ON.r.ms:ON.r.ms;
const onList=()=>ents().map(e=>{const q=ep(e),h=e.isP?1:e.hum?1:0;return{i:onId(e),t:e.team,n:e.isP?ACC.n||'Гравець':e.name,a:e.isP?myAg():e.agI,h,k:e.k|0,d:e.d|0,w:e.isP?wi:bW(e),x:onR2(q.x),y:onR2(q.y),z:onR2(q.z),r:onR2(e.isP?P.yaw:e.g.rotation.y),l:e.alive?1:0,p:Math.ceil(e.hp),m:e.isP?(P.armor>0?P.helm?2:1:0):e.armor?e.helm?2:1:0,f:e.lf|0}});
function onRoundWord(h){const o={k:'r',rn:ON.rn,s:score.slice(),ms:MSD,c:onId(bombC),dm:ON.dm,L:onList(),fz:onR2(freezeT)};if(h&&!h.b)o.lt=1;if(h&&mode==1&&state==='play'&&freezeT<=0&&!ML.on&&!TI.on)o.mid=1;if(bomb)o.b=[sites.indexOf(bomb.st),onR2(bomb.x),onR2(bomb.y),onR2(bomb.z)];else if(bombD)o.bd=[onR2(bombD.x),onR2(bombD.y),onR2(bombD.z)];return o}
function onSendRound(){if(!ON.run)return;for(const h of onGs())if(h.st>1){h.rr=ON.rn;onSend1(h,onRoundWord(h))}ON.dsS=''}
// somebody whose phone was slow or who comes back in the middle: he takes over a bot of his side that is alive
function onSeat(h,q){Object.assign(q,{remote:true,hum:h,nid:h.i,k:h.k|0,d:h.d|0,target:null,tgt:null,path:null,role:null,plT:0});h.b=q;h.lf=q.lf|0;q.arms.userData.gk=null;onDress(q);try{setBotGun(q)}catch(e){}onCount()}
function onLate(h){if(!ON.rn)return;if(h.rr!==ON.rn){h.rr=ON.rn;if(!h.b&&state==='play'){const L=bots.filter(b=>b.on&&b.alive&&!b.remote&&b.team===h.tm),q=L.filter(b=>b!==bombC).pop()||L[0];if(q)onSeat(h,q);else if(mode==2){const b=onBody(h);if(b){onFresh(b);b.lf=h.lf=(h.lf|0)+1&255;const p=v2spawn(b.team);b.g.position.set(p.x,p.y||0,p.z);onCount();try{setBotGun(b)}catch(e){}}}
  if(h.b)for(const x of onGs())if(x!==h&&x.st>1)onSend1(x,{k:'en',L:onList()})}onSend1(h,onRoundWord(h));onDoorsTo(h)}if(h.st==3&&ON.on==3)onSend1(h,{k:'go'})}
// a guest left: a bot plays on for him
function onGone(h,said){const b=h.b;onTagOff(h);ON.H.delete(h.i);if(ON.M){for(const x of onGs())onSend1(x,{k:'bye',i:h.i});if(b){b.remote=false;b.hum=null;b.nid=8+bots.indexOf(b);b.npa=b.npt=null;b.ks=0;h.b=null;b.arms.userData.gk=null;const s=b.team?1-SIDE:SIDE;b.name=BN[s][bots.indexOf(b)%8];b.target=b.lastSeen=null;b.path=b.dest=b.tgt=null;b.ut=[];b.retT=0;b.fD=0;if(mode==1){const at=TPLAN&&b.team==TPLAN.team;b.role=at?'stack':'hold';b.stg=b.push=null;b.site=sites[0];if(!at)b.hold=holdSpot(b,sites[0],[])}if(bombC===b)b.carrier=true;try{setBotGun(b)}catch(e){}
  for(const x of onGs())if(x.st>1)onSend1(x,{k:'en',L:onList()})}
  if(!onGs().some(x=>x.pr)){if(ON.on==2){onRoom();return}say(h.n+' вийшов. Далі грають боти',2600)}else say(h.n+' вийшов',2000)}onLob()}
// ---- the guest ----
function onGuestGot(o){const k=o.k;
 if(k=='lob'){ON.me=onI(o.you,1,4,ON.me);ON.tm=o.tm?1:0;const S=new Set();for(const e of (Array.isArray(o.L)?o.L:[]).slice(0,5)){const i=onI(e.i,0,4);S.add(i);const h=ON.H.get(i)||{i,k:0,d:0};Object.assign(h,onWho(e),{tm:e.tm?1:0,pg:onI(e.pg,0,99999),aw:e.aw});ON.H.set(i,h);onLook(h)}if(banHost())return;for(const [i,h] of ON.H)if(!S.has(i)){onTagOff(h);ON.H.delete(i)}
  ON.lob={gm:onI(o.gm,0,5),mp:onI(o.mp,0,MAPS.length-1),on:o.on};ON.vs=o.vs?1:0;ON.bt=o.bt?1:0;ON.err='';if(ON.on==1&&state!=='play'){clearTimeout(ON.pm);ON.pm=setTimeout(()=>{if(ON.on==1&&!ON.host&&ON.lob&&mapI!==ON.lob.mp)onMap(ON.lob.mp)},500);onAgs().forEach(n=>agGet(n))}if(o.on===1&&ON.on==3&&!VIC.on)onRoom();else onUI();return}
 if(k=='ver'){ON.vd=onVn(o.v)>onVn(ONV)?1:2;onUI();return}
 if(k=='ban'){onLeave();ON.ui=0;onUI();banNote();return}
 if(k=='bl'){banTake(o.m);return}
 if(k=='bq'){if(BAN.m&&ON.pr)lkRel(ON.pr,{k:'bl',m:BAN.m});return}
 if(k=='full'){ON.err='full';onUI();return}
 if(k=='ph'){const h=ON.H.get(o.i);if(h&&typeof o.p=='string'&&o.p.length<16000&&/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(o.p)){h.p=o.p;onUI()}return}
 if(k=='st'){const g=onI(o.gm,0,4,-1),m=onI(o.mp,0,MAPS.length-1,-1);if(g<0||m<0)return;onStop();onFree();state='menu';ON.vs=o.vs?1:0;ON.bt=o.bt?1:0;Object.assign(ON,{mt:onN(o.mi),r:null,go:0,t1:0,t2:0,wait:[],over:0,ds:'',dm:[0,0],sh:[],late:0,dn:[]});for(const h of ON.H.values())h.lv=h.k=h.d=0;onSet(2);applyGM(g);document.querySelectorAll('#modeSel button').forEach(x=>x.classList.toggle('sel',+x.dataset.g===g));if(mapI!==m)onMap(m);ON.ui=0;onUI();needNew=true;mlOpen();return}
 if(ON.on<2)return;
 if(k=='off'){onRoom();return}
 if(k=='go'){ON.go=1;return}
 if(k=='r'){if(!Array.isArray(o.L)||!Array.isArray(o.s))return;ON.r=o;ON.late=o.lt?1:0;if(Array.isArray(o.dm))ON.dm=o.dm;if(ON.on==2){ON.wait=ON.wait.filter(w=>/^(d|w|ds|bye|bg|lv)$/.test(w.k));return}if(VIC.on||state=='menu')return;score=ON.tm?[o.s[1],o.s[0]]:o.s.slice(0,2);state='end';nextRound();return}
 if(ON.on==2){ON.wait.push(o);return}
 onGuestEv(o)}
function onMap(m){buildMap(m);document.querySelectorAll('#mapSel button').forEach(x=>x.classList.toggle('sel',+x.dataset.m===m));mbgSet(m);agPre();mlPic()}
// the bodies of a round: everyone keeps the same one as long as he can
function onBodies(L,mid){const used=new Set(),T=[];let me=null;for(const e of L.slice(0,16)){if(!e||!Number.isInteger(e.i))continue;if(e.i===ON.me){me=e;continue}T.push({e,tm:e.t===ON.tm?0:1,b:null})}const pool=[bots.slice(8,12),bots.slice(0,8)];
 for(const q of T){const b=pool[q.tm].find(b=>b.on&&b.nid===q.e.i&&!used.has(b));if(b){q.b=b;used.add(b)}}for(const q of T)if(!q.b){const b=pool[q.tm].find(b=>!used.has(b));if(b){q.b=b;q.nu=1;used.add(b)}}
 bots.forEach(b=>{b.remote=true;if(!used.has(b)){b.on=b.alive=false;b.g.visible=false;b.nid=-1;if(b.hum){onTagOff(b.hum);b.hum.b=null;b.hum=null}}});ON.E.clear();
 for(const {e,b,tm,nu} of T){if(!b)continue;const h=e.h?ON.H.get(e.i)||null:null;if(b.hum&&b.hum!==h){onTagOff(b.hum);b.hum.b=null}ON.E.set(e.i,b);b.nid=e.i;b.hum=h;if(h)h.b=b;b.name=onT(e.n,20);b.k=onN(e.k)|0;b.d=onN(e.d)|0;b.armor=e.m>0;b.helm=e.m>1;if(W[e.w])b.w=e.w;const a=AG[e.a]?e.a:0;if(b.agI!==a)dress(b,a);if(nu)b.arms.userData.gk=null;if(h)onTag(h);
  if(!mid||nu){if(b.dg)gunBack(b);onFresh(b);b.w=W[e.w]?e.w:null;b.alive=!!e.l;b.hp=onN(e.p,100);b.lf=e.f|0;b.g.position.set(onN(e.x),onN(e.y),onN(e.z));b.g.rotation.set(0,onN(e.r),0);b.g.visible=b.alive;b._px=null;b.ft=null;if(nu&&mid)try{setBotGun(b)}catch(x){}}}
 if(mid)return;if(me){P.x=onN(me.x);P.y=onN(me.y);P.z=onN(me.z);P.yaw=onN(me.r);P.vy=0;P.k=onN(me.k)|0;P.d=onN(me.d)|0;P.lf=me.f|0;P.alive=true;if(ON.r.mid){P.alive=!!me.l;P.hp=P.alive?Math.max(1,onN(me.p,100)):0;P.armor=me.m?100:0;P.helm=me.m>1?1:0;if(W[me.w]&&me.w!=5&&gunOk(me.w)){if(isPs(me.w)){sec=me.w;prim=sec}else prim=me.w;slot=0;setW()}if(!P.alive)P.dt0=performance.now()-2000}}else{P.alive=false;P.hp=0;P.dt0=performance.now()-2000;P.dsd=1}}
// a guest's own round: everything random comes from the host
function onRoundIn(){if(!ON.run)return;const r=ON.r;onBodies(r.L);const c=onEnt(r.c);bombC=r.c>=0?c:null;if(c&&!c.isP)c.carrier=true;if(mode==2)dmK=ON.dm[ON.tm]|0;if(Array.isArray(r.b)&&sites[r.b[0]]){bombMk(sites[r.b[0]],r.b[1],r.b[2],r.b[3]);bombC=null}else if(onP3(r.bd)){dropBomb(null,r.bd,1)}}
const onStash=()=>{try{localStorage.setItem('shtS',JSON.stringify([ON.mt,ON.rn,money,prim,sec,P.armor|0,P.helm|0,P.kit|0,nades,smk,fls,mol,kills,arI]))}catch(e){}};
function onStashIn(){let a=null;try{a=JSON.parse(localStorage.getItem('shtS')||'')}catch(e){}if(!Array.isArray(a)||a[0]!==ON.mt||!a.every(v=>typeof v=='number'))return 0;money=a[2];kills=a[12];if(gm==4){arI=Math.min(a[13],ARL.length-1);arGun()}else if(mode==1&&a[1]===ON.rn&&gunOk(a[3])&&gunOk(a[4])){prim=a[3];sec=a[4];P.armor=a[5];P.helm=a[6];P.kit=a[7];nades=a[8];smk=a[9];fls=a[10];mol=a[11];slot=0;setW()}return 1}
// ---- what happens in the match ----
function onDoorsTo(h){const m=BM.m;for(const d of DRL)onSend1(h,drMsg(d));if(!m||!m.dr)return;onSend1(h,{k:'ds',s:onDs()});for(const b of V2BK.L)if(b.n<b.al.length)onSend1(h,{k:'w',e:[b.d.i,b.d.L.indexOf(b.q),v2bhx(b),0,0]})}
const onDs=()=>BM.m&&BM.m.dr?BM.m.dr.D.map(d=>d.to+1).join(''):'';
function onDoor(d){const o={k:'d',i:d.i,t:d.to};if(ON.M)onAll(o);else lkRel(ON.pr,o)}
function onBrk(b,dx,dz){const o={k:'w',e:[b.d.i,b.d.L.indexOf(b.q),v2bhx(b),+dx.toFixed(1),+dz.toFixed(1)]};if(ON.M)onAll(o);else lkRel(ON.pr,o)}
function onNade(n){const p=n.m.position,v=n.v,r=x=>Math.round(x*1e3)/1e3;n.i=ON.me*1000+(ON.nn=(ON.nn+1)%1000);const o={k:'n',i:n.i,t:n.type,o:onId(n.own),p:[r(p.x),r(p.y),r(p.z)],v:[r(v.x),r(v.y),r(v.z)]};if(ON.M)onAll(o);else lkRel(ON.pr,o)}
const onDone=i=>{(ON.dn=ON.dn||[]).push(i);if(ON.dn.length>24)ON.dn.shift()};
function onDet(n,p){const o={k:'nd',i:n.i,t:n.type,o:onId(n.own),p:p?[onR2(p.x),onR2(p.y),onR2(p.z)]:0};if(ON.M)onAll(o);else lkRel(ON.pr,o)}
// things that everybody can do: doors, planks, grenades
function onCommon(o,h){const m=BM.m;
 if(o.k=='d'){const d=m&&m.dr&&m.dr.D[o.i];if(d&&(o.t===0||o.t===1||o.t===-1)){v2dgo(d,o.t,null);if(h&&h.b)heard(d.x,d.z,h.b.team,14,d.y)}}
 else if(o.k=='w'){const e=o.e,d=m&&m.dr&&Array.isArray(e)&&m.dr.D[e[0]];if(d&&d.L[e[1]]){v2bnet(d,[e[0],5,0,e[1],e[2],e[3],e[4]]);if(h&&h.b)heard(d.x,d.z,h.b.team,26,d.y)}}
 else if(o.k=='g')drNet(o);
 else if(o.k=='n'){const p=onP3(o.p),v=onP3(o.v,60),t=onI(o.t,0,3,-1);if(!p||!v||t<0)return 1;const own=onEnt(o.o)||{remote:true,team:1,g:null};if(own.isP)return 1;ON.rx=1;try{launch(...p,...v,t,own)}finally{ON.rx=0}const n=nadeL[nadeL.length-1];n.i=o.i;n.rep=1;if(own.g){own.thT=.7+Math.random()*.4;sbPlay('swing',own.g.position,.3,.85,.05,4,22);if(own.team==1&&!own.hum&&Math.hypot(P.x-p[0],P.z-p[2])<35&&performance.now()-(botThrow.s||0)>1500){botThrow.s=performance.now();say(own.name+': '+NADEN[t],900)}}}
 else if(o.k=='nd'){if(ON.dn&&ON.dn.includes(o.i))return 1;onDone(o.i);const j=nadeL.findIndex(n=>n.rep&&n.i===o.i),n=nadeL[j]||{type:onI(o.t,0,3),own:onEnt(o.o)||{remote:true,team:1}},p=onP3(o.p);if(n.own&&n.own.isP)return 1;if(j>=0){scene.remove(n.m);nadeL.splice(j,1)}if(p)nadeGo(n,new THREE.Vector3(...p));else if(BM.m&&n.m)splash({x:n.m.position.x,y:BM.m.sea,z:n.m.position.z},4)}
 else return 0;return 1}
// a hit on a body that is not decided here goes to the phone that decides it
function onHit(e,dmg,src,head,how){if(how==HOWS[4]||ON.on<3)return;if(ON.G&&!(src&&src.isP))return;e.fl=1;if(src&&src!==e){const q=ep(src),w=e.g.position,dx=w.x-q.x,dz=w.z-q.z,l=Math.hypot(dx,dz)||1,yw=e.g.rotation.y;e.hdx=dx/l;e.hdz=dz/l;e.hf=e.hdx*Math.sin(yw)+e.hdz*Math.cos(yw);e.hr=-(e.hdx*Math.cos(yw)-e.hdz*Math.sin(yw))}if(how!='вогнем')sbPlay('flesh',ep(e),.7,RJ(.1),0,6,40);
 const o={k:'h',t:onId(e),s:onId(src),d:Math.round(dmg*10)/10,h:head?1:0,o:howN(how),b:KWB?1:0,w:src?src.isP?wi:bW(src):0};if(ON.G)lkRel(ON.pr,o);else if(e.hum)onSend1(e.hum,o)}
// bullets and blades of people count like those against bots, bots' ones as ever
function onHurtMe(o,a){const raw=a&&(a.hum||a.isP);ON.raw=raw&&o.o<2?1:0;ON.kw=W[o.w]?o.w:null;try{hurt(P,Math.min(400,Math.max(0,onN(o.d))),a,!!o.h,HOWS[o.o]||undefined)}finally{ON.raw=0;ON.kw=null}}
// every death, once on every phone
function onKill(v,k,head,how){const w=ON.kw!=null?ON.kw:k?k.isP?wi:bW(k):0,o={v:onId(v),a:k?onId(k):-1,h:head?1:0,o:howN(how),w,b:KWB?1:0};if(ON.G){if(v.isP&&ON.pr)lkRel(ON.pr,{k:'dead',...o});return}
 if(gm==0&&k&&(k.isP||k.hum)&&k.team!==v.team&&!ON.over){ON.dm[k.team]++;dmK=ON.dm[0];if(ON.dm[k.team]>=DMT)onWin(k.team,o.a)}onAll({k:'k',...o,dm:ON.dm})}
function onDie(b,o){if(!b||!b.alive)return;b.alive=false;b.fall=0;b.hp=0;b.dt0=performance.now();b.lfd=b.lf;const k=onEnt(o.a);ON.kw=W[o.w]?o.w:null;KWB=o.b?1:0;try{kill(b,k,!!o.h,HOWS[o.o]||undefined)}finally{ON.kw=null;KWB=0}}
function onHostEv(h,o){const b=h.b;if(onCommon(o,h)){if(ON.H.size>2)onAll(o,h);return}
 if(o.k=='h'){const e=onEnt(o.t);if(!b||!e||state!=='play'||!e.alive||!(o.d>0)||e.team===b.team||!b.alive&&performance.now()-(b.dt0||0)>600)return;if(e.hum){onSend1(e.hum,{...o,s:h.i});return}if(e.isP){onHurtMe(o,b);return}ON.kw=W[o.w]?o.w:null;KWB=o.b?1:0;try{hurt(e,Math.min(400,+o.d),b,!!o.h,HOWS[o.o]||undefined)}finally{ON.kw=null;KWB=0}}
 else if(o.k=='dead')onDie(b,o)
 else if(o.k=='lv'){h.lv=onI(o.v,0,99);onAll({k:'lv',i:h.i,v:h.lv},h)}
 else if(o.k=='arm'){if(gm==4&&state==='play'&&b)onWin(b.team,h.i)}
 else if(o.k=='b'&&b&&state==='play'){const p=onP3(o.p);if(o.a=='s'&&p&&bombC===b&&!bomb&&sites[o.s])plant(sites[o.s],b,p);else if(o.a=='x'&&bomb&&b.team==(defR?0:1)){scene.remove(bomb.m);bomb=null;const nm=b.name;feed(nm+' знешкодив заряд');endRound(b.team==0,b.team==0?nm+' знешкодив заряд! Перемога':'Ворог знешкодив заряд',3,h.i)}}}
function onGuestEv(o){if(onCommon(o))return;const e=o.i==null?null:onEnt(o.i);
 if(o.k=='h'){if(o.t===ON.me)onHurtMe(o,onEnt(o.s))}
 else if(o.k=='k'){if(Array.isArray(o.dm)){ON.dm=o.dm;if(gm==0)dmK=ON.dm[ON.tm]|0}const v=onEnt(o.v);if(v&&!v.isP)onDie(v,o)}
 else if(o.k=='en'){if(Array.isArray(o.L)&&state!=='menu')onBodies(o.L,1)}
 else if(o.k=='bye'){const h=ON.H.get(o.i);if(h)say(h.n+' вийшов',2000)}
 else if(o.k=='bg'){const h=ON.H.get(o.i);if(h){h.bg=o.v;onHud()}}
 else if(o.k=='lv'){const h=ON.H.get(o.i);if(h)h.lv=onI(o.v,0,99)}
 else if(o.k=='ds'){ON.ds=onT(o.s,200)}
 else if(o.k=='sy'){if(o.t===ON.tm)say(onT(o.x,60),1600)}
 else if(o.k=='e'){const win=(o.w?1:0)===ON.tm,x=e;let t='';if(o.c==1)t=win?'Перемога! Всіх ворогів знищено':'Твою команду знищено';else if(o.c==3){if(bomb){scene.remove(bomb.m);bomb=null}t=win?x&&!x.isP?x.name+' знешкодив заряд! Перемога':'Заряд знешкоджено! Перемога':'Ворог знешкодив заряд'}else if(o.c==4)t=defR?'Заряд вибухнув. Поразка':'Заряд вибухнув! Перемога';else t=mode==1?(defR?'Час вийшов: вороги не заклали заряд':'Час вийшов, заряд не закладено'):'Час вийшов';defusing=planting=false;if(state==='play'){if(Array.isArray(o.s))score=ON.tm?[onI(o.s[1],0,99),onI(o.s[0],0,99)]:[onI(o.s[0],0,99),onI(o.s[1],0,99)];endRound(win,t)}}
 else if(o.k=='m')onOver(o.t?1:0,o.i)
 else if(o.k=='b'){const p=onP3(o.p);if(o.a=='d'&&p)dropBomb(bombC,p);else if(o.a=='p'){if(bombD){scene.remove(bombD.m);bombD=null}bombC=e;if(e){if(!e.isP)e.carrier=true;if(e.team==0)say(e.isP?'Ти підібрав заряд':e.name+' підібрав заряд',1400)}}else if(o.a=='s'&&bomb)bomb.ok=1;else if(o.a=='s'&&p&&sites[o.s]&&!bomb){if(e&&!e.isP){e.carrier=false;e.plT=0}plant(sites[o.s],e&&!e.isP?e:{name:'Гравець',team:defR?1:0,g:{position:{x:p[0],y:p[1],z:p[2]}}},p);if(bomb)bomb.ok=1}
  else if(o.a=='b'&&bomb){const q=new THREE.Vector3(bomb.x,bomb.y+.5,bomb.z);scene.remove(bomb.m);bomb=null;defusing=false;boom(q,14,260)}}}
// a match without rounds is won by the first who gets there
function onWin(t,i){if(!ON.M||ON.over||state!=='play')return;ON.over=1;onAll({k:'m',t,i});setTimeout(()=>{if(ON.M)onOver(t,i)},gm==0?300:0)}
function onArm(){if(ON.M)onWin(0,0);else if(ON.pr)lkRel(ON.pr,{k:'arm'})}
function onLevel(){const o={k:'lv',v:arI};if(ON.M)onAll({...o,i:0});else if(ON.pr)lkRel(ON.pr,o)}
function onOver(t,i){const win=t===ON.tm,e=onEnt(i);VIC.sc=gm==0?(ON.dm[ON.tm]|0)+' : '+(ON.dm[1-ON.tm]|0):'Рівень '+Math.min(arI+1,ARL.length);matchOver(win,gm==0?(win?'Ти з командою перший набрав '+DMT+' вбивств':'Суперник перший набрав '+DMT+' вбивств'):e&&e.isP?'Гонку озброєнь виграно ножем!':(e?e.name:'Суперник')+' виграв гонку озброєнь')}
// ---- where everybody is: twenty short messages a second, played back a little later and evenly ----
function onFire(e,q){ON.sh.push({n:ON.sn=(ON.sn+1)&65535,i:onId(e),w:e.isP?wi:bW(e),x:q.x,y:q.y,z:q.z});if(ON.sh.length>60)ON.sh.shift()}
const ONB=new Uint8Array(900),ONW=new DataView(ONB.buffer),onC=v=>Math.max(-32700,Math.min(32700,Math.round(v*100)));
function onPack(p){const v=ONW,E=ON.host?ents():[P],hold=ML.on||TI.on;let o=10;v.setUint8(0,ON.rn);v.setUint32(1,performance.now()>>>0);v.setUint8(5,hold?255:Math.min(250,Math.round(Math.max(0,freezeT)*20)));v.setUint16(6,Math.round(Math.max(0,bomb?bomb.t:roundT)*100));v.setUint8(8,(bomb?1:0)|(state==='play'?2:0));v.setUint8(9,bomb&&bomb.defT>0?Math.min(255,bomb.defT*20):0);const n0=o++;let n=0;
 for(const e of E){if(n>15)break;const q=ep(e),me=e.isP;let f=e.alive?1:0;if(me){if(P.crT)f|=2;f|=4;if(reloadT>0)f|=8;if(P.blind>.4)f|=16;if(planting)f|=32;if(defusing)f|=64;if(P.sp1>0)f|=256}else{if(e.crT>.5)f|=2;if(e.hum?1:e.target&&e.target.alive)f|=4;else if(e.lastSeen&&e.lastSeen.tm<5)f|=512;if(e.rl>0)f|=8;if(e.blind>0)f|=16;if(e.plT>0)f|=32;if(e.fD)f|=64;if(e.spot>0)f|=128;if(e.sp1>0)f|=256}
  v.setUint8(o,onId(e)&255);v.setUint16(o+1,f);v.setInt16(o+3,onC(q.x));v.setInt16(o+5,onC(q.y));v.setInt16(o+7,onC(q.z));v.setUint16(o+9,Math.round((me?P.yaw:e.g.rotation.y)/6.283185307*65536)&65535);v.setInt8(o+11,Math.max(-126,Math.min(126,Math.round((me?P.pitch:e._pt||0)*80))));v.setUint8(o+12,me?wi:bW(e));v.setUint8(o+13,Math.max(0,Math.min(255,Math.ceil(e.hp))));v.setUint8(o+14,(e.lf|0)&255);o+=15;n++}v.setUint8(n0,n);
 const m0=o++;let m=0;const a=p.sa??ON.sn;for(const s of ON.sh){if(((s.n-a)&65535)>32768||s.n===a||m>=26)continue;v.setUint16(o,s.n);v.setUint8(o+2,s.i&255);v.setUint8(o+3,s.w);v.setInt16(o+4,onC(s.x));v.setInt16(o+6,onC(s.y));v.setInt16(o+8,onC(s.z));o+=10;m++}v.setUint8(m0,m);p.sa=p.sb??ON.sn;p.sb=ON.sn;return ONB.slice(0,o)}
function onBin(p,d){if(ON.on<3||d.length<12)return;const h=ON.host?onGs().find(h=>h.pr===p):null;if(ON.host&&!(h&&h.b))return;const v=new DataView(d.buffer,d.byteOffset,d.length);if(v.getUint8(0)!==ON.rn)return;const t=v.getUint32(1),now=performance.now(),B=p.bf||(p.bf=[]),l=B[B.length-1];if(l&&t<=l.t)return;
 const c=now-t;if(p.of==null||Math.abs(c-p.of)>1500){p.of=c;p.dv=8;p.pt=null;p.iv=p.via==2?125:50}else{const e=c-p.of;p.of+=e<-120?e:e*.05;p.dv+=(Math.abs(e)-p.dv)*.07;if(l)p.iv+=(Math.min(400,t-l.t)-p.iv)*.08}
 let o=10;const n=v.getUint8(o++),F=new Float64Array(n*10);if(o+n*15>=d.length)return;for(let k=0;k<n;k++,o+=15){const q=k*10;F[q]=v.getUint8(o);F[q+1]=v.getUint16(o+1);F[q+2]=v.getInt16(o+3)/100;F[q+3]=v.getInt16(o+5)/100;F[q+4]=v.getInt16(o+7)/100;F[q+5]=v.getUint16(o+9)/65536*6.283185307;F[q+6]=v.getInt8(o+11)/80;F[q+7]=v.getUint8(o+12);F[q+8]=v.getUint8(o+13);F[q+9]=v.getUint8(o+14)}
 B.push({t,n,F});if(B.length>24)B.shift();const m=v.getUint8(o++);p.sh=p.sh||[];for(let k=0;k<m&&o+10<=d.length;k++,o+=10){const i=v.getUint16(o);if(p.sl!=null&&((i-p.sl)&65535)>32768||i===p.sl)continue;p.sl=i;const s={t,i:h?h.i:v.getUint8(o+2),w:v.getUint8(o+3),x:v.getInt16(o+4)/100,y:v.getInt16(o+6)/100,z:v.getInt16(o+8)/100};p.sh.push(s);if(h&&ON.H.size>2)ON.sh.push({n:ON.sn=(ON.sn+1)&65535,i:h.i,w:s.w,x:s.x,y:s.y,z:s.z})}
 if(!ON.host)onClock(v,(p.rtt||0)/2000)}
// the host's clock: time before the fight, time of the round, the charge
function onClock(v,lag){const f=v.getUint8(5),r=v.getUint16(6)/100,b=v.getUint8(8);if(TI.on||ML.on||state!=='play')return;if(f==255){if(mode==1)freezeT=10}else{const z=Math.max(0,f/20-lag);if(z<=0){if(freezeT>0)freezeT=Math.min(freezeT,.01)}else if(Math.abs(z-freezeT)>.3)freezeT=z}if(b&1){if(bomb){if(Math.abs(bomb.t-r+lag)>.4)bomb.t=Math.max(.05,r-lag);bomb.ok=1;const q=v.getUint8(9)/20;if(q>0&&!(bomb.defT>0))voice(defR?'Союзник розміновує!':'Вони знешкоджують заряд!');bomb.defT=q}}else if(!bomb&&Math.abs(roundT-r+lag)>.4)roundT=r-lag}
function onTick(dt){if(!ON.on)return;if(ON.on==3&&(state==='play'||state==='end')){onSendS(dt);onMove(dt)}ON.ht=(ON.ht||0)-dt;if(ON.ht<=0){ON.ht=.5;onSlow()}}
function onSendS(dt){const S=p=>{p.nx=(p.nx||0)-dt;if(p.nx>0)return;const iv=p.via==2?.125:.05;p.nx=Math.max(p.nx+iv,-.02);lkRaw(p,onPack(p))};if(ON.host){for(const h of ON.H.values())if(h.pr&&h.st>2)S(h.pr)}else if(ON.pr)S(ON.pr)}
function onMove(dt){for(const b of bots)if(b.remote&&b.on){if(b.thT>0)b.thT-=dt;b.spot-=dt;b.sp1=(b.sp1||0)-dt;if(b.rl>0)b.rl=Math.max(b.nrl?.05:0,b.rl-dt)}P.sp1=(P.sp1||0)-dt;if(ON.host){for(const h of ON.H.values())if(h.pr&&h.b)onPlay(h.pr,dt)}else if(ON.pr)onPlay(ON.pr,dt)}
function onPlay(p,dt){const B=p.bf;if(!B||!B.length)return;const now=performance.now(),D=Math.max(45,Math.min(450,p.iv*.9+p.dv*2.8+8));p.D=p.D==null?D:p.D+(D-p.D)*Math.min(1,dt*1.5);const tg=now-p.of-p.D,el=now-(p.lm||now);p.lm=now;if(p.pt==null||Math.abs(tg-p.pt)>600)p.pt=tg;else{p.pt+=el;p.pt+=(tg-p.pt)*Math.min(1,dt*4)}
 while(B.length>2&&B[1].t<=p.pt)B.shift();const a=B[0],b=B[1]||B[0],w=b.t-a.t,k=w>0?Math.max(0,Math.min(1+90/w,(p.pt-a.t)/w)):1;
 const hb=ON.host?(onGs().find(h=>h.pr===p)||{}).b:null;for(let j=0;j<b.n;j++){const q=j*10,i=b.F[q],e=ON.host?hb:i===ON.me?null:ON.E.get(i);if(!e||e.isP||e.ti||VIC.on)continue;let r=-1;if(a!==b)for(let s=0;s<a.n;s++)if(a.F[s*10]===b.F[q]){r=s*10;break}onPose(e,a.F,r,b.F,q,k,dt)}
 const S=p.sh;while(S&&S.length&&S[0].t<=p.pt+4){const s=S.shift();if(s.i!==ON.me)onShot(onEnt(s.i),s)}if(S&&S.length>60)S.splice(0,30)}
function onPose(e,A,r,B,q,k,dt){const late=k>=1||r<0,F=late?B:A,o=late?q:r,f=F[o+1],lf=F[o+9],w=F[o+7];if(!(f&1)){if(e.alive&&(e.lf&255)===lf){e.dd=(e.dd||0)+dt;if(e.dd>2.5){e.alive=false;e.fall=0;e.dd=0}}return}e.dd=0;
 let jump=0;if(!e.alive){if((e.lf&255)===lf)return;e.alive=true;e.fall=1;e.hp=100;if(e.dg)gunBack(e);e.g.rotation.set(0,B[q+5],0);e.g.visible=true;e.vx=e.vz=0;e.ft=null;jump=1}if((e.lf&255)!==lf){e.lf=lf;jump=1;if(e.hum)e.hum.lf=lf}
 const p=e.g.position;if(jump||r<0||Math.hypot(B[q+2]-A[r+2],B[q+4]-A[r+4])>4||Math.abs(B[q+3]-A[r+3])>4)p.set(B[q+2],B[q+3],B[q+4]);else p.set(A[r+2]+(B[q+2]-A[r+2])*k,A[r+3]+(B[q+3]-A[r+3])*Math.min(1,k),A[r+4]+(B[q+4]-A[r+4])*k);
 if(r<0)e.g.rotation.y=B[q+5];else e.g.rotation.y=A[r+5]+WRP(B[q+5]-A[r+5])*Math.min(1,k);e.npt=r<0?B[q+6]:A[r+6]+(B[q+6]-A[r+6])*Math.min(1,k);e.npa=f&4?1:f&512?.85:.2;e.crT=f&2?1:0;e.hp=F[o+8];e.yw=null;
 if(W[w]&&e.w!==w){e.w=w;try{setBotGun(e)}catch(x){}}if(f&8){if(!e.nrl){e.nrl=1;e.rl=(W[w]&&W[w].rl)||2;if(dst(p,P)<18&&w!=5){const T=e.rl;sbPlay('magOut',p,.55,1,.35,4,20);sbPlay('magIn',p,.6,1,T*.55,4,20);sbPlay('bolt',p,.5,1,T*.85,4,20)}}}else if(e.nrl){e.nrl=0;e.rl=0}
 e.blind=f&16?.3:0;e.plT=f&32?Math.max(.01,e.plT||0):0;if(f&64&&!e.fD&&e.hum&&bomb&&state==='play')voice(e.team==0?'Союзник розміновує!':'Вони знешкоджують заряд!');e.fD=f&64?1:0;if(ON.G){if(f&(ON.tm?256:128))e.spot=.4}
 if(ON.M&&!(f&2)){const s=Math.hypot(e._vx||0,e._vz||0);if(s>3.2&&(e.nz=(e.nz||0)-dt)<=0){e.nz=.36;heard(p.x,p.z,e.team,15,p.y)}}}
function onShot(e,s){const w=W[s.w];if(!e||e.isP||!e.g||!e.alive||e.ti||!w)return;const p=e.g.position;e.kk=1;if(w.t=='knife'){e.ks=.34;sbPlay('swing',p,.5,RJ(.1),0,4,20);return}gunSnd(w,p,e.team?1:.6);botShotFx(e,p,new THREE.Vector3(s.x,s.y,s.z),{},1);if(ON.M)heard(p.x,p.z,e.team,w.sil?9:40,p.y)}
// ---- twice a second: doors that got out of step, photos, notes on the screen ----
function onSlow(){if(ON.G&&ON.pr&&!ON.pr.aw&&bomb&&bomb.own&&!bomb.ok&&bomb.t<36.5&&state==='play'){scene.remove(bomb.m);bomb=null;if(P.alive)bombC=P}if(ON.on==1||ON.on==3){const s=JSON.stringify(onMine());if(ON.mi!==s){if(ON.host){if(ON.mi){Object.assign(ON.H.get(0)||{},onMine(),{p:ACC.p});onLob()}}else if(ON.pr&&ON.mi)lkRel(ON.pr,{k:'me',...onMine()});ON.mi=s}}if(ON.on==1){onPhoto();if(performance.now()-(ON.kt||0)>9000){ON.kt=performance.now();onKeep();if(ON.host)onLob()}onUI();return}onPhoto();if(performance.now()-(ON.kt||0)>9000){ON.kt=performance.now();onKeep()}
 if(ON.on==3&&ON.G&&(ON.kn=(ON.kn|0)+1)%4==0)onStash();if(ON.on==3){if(ON.M){const s=onDs();if(s!==ON.dsS){ON.dsS=s;onAll({k:'ds',s})}}else if(ON.ds&&BM.m&&BM.m.dr){const D=BM.m.dr.D,t=performance.now();if(ON.ds.length==D.length)for(let i=0;i<D.length;i++){const v=+ON.ds[i]-1,d=D[i];if(d.to!==v&&(v===0||v===1||v===-1)&&t-(d.nt||0)>1800)v2dgo(d,v,null)}}}onHud()}
function onHud(){let t='';if(ON.on>1){if(ON.host){const L=onGs(),a=L.filter(h=>h.pr&&h.pr.aw),b=L.filter(h=>h.bg&&!(h.pr&&h.pr.aw));if(a.length)t='Зв’язок із '+a[0].n+' зник. Чекаю…';else if(b.length)t=b[0].n+' згорнув гру'}else if(ON.pr){const h=ON.H.get(0);if(ON.pr.aw)t='Зв’язок зник. Відновлюю…';else if(h&&h.bg)t=h.n+' згорнув гру. Чекаю…';else if(ON.late&&!P.alive&&state==='play'&&mode==1)t='Ти вступиш у бій у наступному раунді'}}
 SD('netst',t&&ON.on==3&&!TI.on&&MENUE.style.display==='none'?'block':'none');if(t)UT('netst',t);for(const h of ON.H.values())if(h.tag)h.tag.visible=!!(h.b&&h.b.alive&&!h.b.ti&&!VIC.on)}
document.addEventListener('visibilitychange',()=>{if(ON.on<2)return;const o={k:'bg',v:document.hidden?1:0};if(ON.host)onAll({...o,i:0});else if(ON.pr)lkRel(ON.pr,o)});
// the name over a friend's head
function onTag(h){const b=h.b;if(h.tag&&b&&h.tag.parent===b.g&&b.team==0)return;onTagOff(h);if(!b||b.team!=0)return;const c=document.createElement('canvas');c.width=256;c.height=52;const x=c.getContext('2d');x.font='600 34px Rubik,sans-serif';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=7;x.strokeStyle='rgba(0,0,0,.62)';x.strokeText(h.n,128,26,248);x.fillStyle='#8dffa0';x.fillText(h.n,128,26,248);const t=new THREE.CanvasTexture(c);t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthTest:false,depthWrite:false,fog:false,sizeAttenuation:false}));s.scale.set(.24,.049,1);s.position.set(0,2.16,0);s.renderOrder=50;s.raycast=()=>{};s.visible=false;b.g.add(s);h.tag=s;b._lc=b.g.children.length}
function onTagOff(h){const s=h.tag;if(!s)return;h.tag=null;if(s.parent)s.parent.remove(s);s.material.map.dispose();s.material.dispose()}
// what a friend holds: his weapon with his skin, his knife with his skin
function onGun(b,a){const h=b.hum,i=bW(b),w=W[i],kn=w.t=='knife',s=h.sk[i]||0,kt=kn&&s?onI(SK[s].kt,0,8):0,k=kn?(KGL[kt]||KGL[0])[0]:MKEY[w.m||w.t]||'ak',K=k+'|'+s;b.wt=kn?'knife':w.m||w.t;if(a.userData.gk===K)return;
 a.children.filter(c=>c.userData.bg).forEach(c=>{a.remove(c);trash(c)});a.userData.gp='n';if(!kn){botGun(a,a.userData.side,'n',k);a.userData.gk=K;if(GLM[k]&&(s||!BGD[k])){const o=a.children[a.children.length-1].children[0];o.geometry=gG(k);o.material=glSkinMat(k,s)}return}
 a.userData.gk=K;if(!GLM[k])return;const g=gG(k),bb=g.boundingBox,[,len,bf]=KGL[kt]||KGL[0],z=len*1.12/(bb.max.z-bb.min.z);for(const u of kt==3?[1,-1]:[1]){const o=new THREE.Mesh(g,glSkinMat(k,s)),G=new THREE.Group();o.scale.setScalar(z);o.position.set(-(bb.min.x+bb.max.x)/2*z,-(bb.min.y+bb.max.y)/2*z,-(bb.min.z+bf*(bb.max.z-bb.min.z))*z);G.add(o);G.userData.bg=1;G.position.set(...ONKN[u>0?0:1]);G.rotation.set(...ONKN[u>0?2:3]);a.add(G)}}
// new skins in the middle of a match
const onLook=h=>{if(h.b&&ON.on==3&&!h.b.ti)try{setBotGun(h.b)}catch(e){}};
const ONKN=[[.2,-.2,-.42],[-.15,-.13,-.33],[.6,.1,0],[.6,-.1,0]];
// who is watched after death: the friend first
const onSpec=()=>bots.find(b=>b.hum&&b.on&&b.alive&&b.team==0)||bots.find(b=>b.on&&b.alive&&b.team==0),
 onLv=()=>{const h=[...ON.H.values()].find(h=>h.i!==ON.me);return h?' · '+(h.tm===ON.tm?'друг ':'суперник ')+((h.lv|0)+1):''};
const onAv=b=>b.hum?avEl(b.hum.a,b.hum.p):avEl(Math.max(0,b.agI|0)),onPing=h=>h.i===ON.me?'':ON.host?h.pr&&h.pr.via?Math.round(h.pr.rtt)+' мс':'':h.i===0&&ON.pr?Math.round(ON.pr.rtt)+' мс':'';
// the menu in the middle of a match: the fight goes on
function onMenu(){if(ML.on||TI.on||VIC.on||state!=='play'&&state!=='end')return;firing=false;mv.x=mv.y=0;scoped=false;$('menu').style.display='grid';$('ctl').style.display='none';$('bBuy').style.display='none';document.querySelector('h1').textContent='Матч триває';$('sub').textContent='Матч із другом не зупиняється, поки ти тут.';$('go').textContent='Продовжити';$('newr').style.display='none';shop();if(document.exitPointerLock&&document.pointerLockElement)document.exitPointerLock()}
function onResume(){$('menu').style.display='none';if(touch)$('ctl').style.display='block';else R.domElement.requestPointerLock?.();applyLayout()}
// ---- the screen of the room ----
const ICO={two:'<svg viewBox="0 0 24 24"><circle cx="8.500" cy="8" r="3.200"/><path d="M2.500 19c.4-3.600 2.700-5.500 6-5.500s5.600 1.900 6 5.500"/><circle cx="16.800" cy="9" r="2.500"/><path d="M16.700 13.600c2.700 0 4.500 1.500 4.900 4.400"/></svg>',x:'<svg viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19"/></svg>'},onDg=c=>c.slice(0,3)+' '+c.slice(3);
const onLink=()=>APPU+'?g='+ON.code;
function onOpen(){auUnlock();if(!SITE){const q=sheet('onS','<h2>Гра з другом</h2><p>Грати по мережі можна в самій програмі або на сайті гри: всередині Claude телефонам не дають з’єднатися. Скіни, гроші й нік перейдуть разом із тобою.</p><a class="sgo" target="_blank" rel="noopener">Відкрити гру</a>'),a=q.querySelector('.sgo');a.href=APPU+progTail();progCode().then(c=>a.href=APPU+'?p='+c+progTail());return}
 if(ON.on>1){onMenu();return}if(banStop())return;ON.ui=1;ON.sg='';onUI()}
function onShut(){if(ON.on==1&&ON.H.size>1&&!onShut.t){const b=$('onl').querySelector('.ox');b.classList.add('sure');b.textContent='Вийти?';onShut.t=setTimeout(()=>{onShut.t=0;ON.sg='';onUI()},2600);return}clearTimeout(onShut.t);onShut.t=0;ON.ui=0;if(ON.on)onLeave();else onUI()}
async function onShare(copy,b){const u=onLink(),t='Заходь грати зі мною у «Штурм: Пустеля». Код: '+ON.code;if(!copy&&navigator.share&&!PC_){try{await navigator.share({title:'Штурм: Пустеля',text:t,url:u})}catch(e){}return}
 let ok=0;try{await navigator.clipboard.writeText(t+' '+u);ok=1}catch(e){const a=document.createElement('textarea');a.value=t+' '+u;a.style.cssText='position:fixed;opacity:0';document.body.append(a);a.select();try{ok=document.execCommand('copy')}catch(x){}a.remove()}const o=b.textContent;b.textContent=ok?'Скопійовано':'Не вийшло';setTimeout(()=>{b.textContent=o},1500)}
const ONMD=[[1,'Звичайний'],[3,'Змагальний'],[2,'2 на 2'],[0,'Бій насмерть'],[4,'Гонка озброєнь']];
function onUI(){let q=$('onl');if(!ON.ui){if(q)q.classList.remove('on');return}if(!q){q=document.createElement('div');q.id='onl';document.body.append(q)}q.classList.add('on');
 const H=[...ON.H.values()].sort((a,b)=>a.i-b.i),t=performance.now()-(ON.t0||0),slow=ON.on&&!ON.srv&&t>9000,far=ON.on==1&&!ON.host&&!ON.pr&&t>16000,m=ON.host?mapI:ON.lob?ON.lob.mp:mapI,g=ON.host||!ON.lob?gm:ON.lob.gm;
 const sg=[ON.on,ON.host,ON.code,ON.srv>0,slow,far,ON.err,ON.vd,ON.vs,ON.bt,g,m,!!ON.pr,!!ON.lob,ON.me].join()+H.map(h=>[h.i,h.n,h.a,h.tm,(h.p||'').length,h.pr&&h.pr.aw?1:0,h.pr&&h.pr.up?1:0]).join(';');
 q.querySelectorAll('[data-pg]').forEach(e=>{const h=ON.H.get(+e.dataset.pg);if(h){const x=onPing(h);if(e.textContent!==x)e.textContent=x}});if(ON.sg===sg)return;ON.sg=sg;
 const top=a=>'<div class="oh">'+ICO.two+'<b>Гра з другом</b><button class="ox" aria-label="Закрити">'+ICO.x+'</button></div>'+a;
 if(!ON.on){q.innerHTML=top('<div class="ob ch"><div class="oc"><b>Створити гру</b><p>Отримаєш код і посилання. Надішли їх другу, і він зайде до тебе.</p><button class="o1" id="onNew">Створити</button></div><div class="oc"><b>У мене є код</b><p>Введи шість цифр, які надіслав друг.</p><input id="onIn" inputmode="numeric" pattern="[0-9]*" maxlength="7" placeholder="000 000" autocomplete="off" aria-label="Код гри"><button class="o1" id="onEn" disabled>Зайти</button></div></div>');
  $('onNew').onclick=()=>{auUnlock();if(gm==5)document.querySelector('#modeSel [data-g="1"]').click();onHost()};const i=$('onIn'),e=$('onEn'),go=()=>{const c=i.value.replace(/\D/g,'');if(c.length==6){auUnlock();i.blur();onJoin(c)}};i.oninput=()=>{const c=i.value.replace(/\D/g,'').slice(0,6);i.value=c.length>3?onDg(c):c;e.disabled=c.length!=6};i.onkeydown=x=>{x.stopPropagation();if(x.key=='Enter')go()};e.onclick=go}
 else{const err=ON.vd==1?['Твоя гра старіша за гру друга.','Оновити гру']:ON.vd==2?['У друга старіша версія. Хай він повністю закриє гру й відкриє знову.']:ON.err=='full'?['У цій грі вже немає вільних місць.']:ON.err=='end'?['Друг закрив кімнату. Чекаю, чи відкриє знову…']:ON.err=='lost'?['Зв’язок зник. Пробую ще раз…']:slow?['Немає зв’язку. Перевір інтернет, я пробую далі.']:far?['Поки не знаходжу гру з цим кодом. Перевір цифри і чи відкрита гра в друга.']:null;
  const pl=H.map(h=>'<li'+(h.i===ON.me?' class="me"':'')+(ON.vs?' data-t="'+(h.tm?1:0)+'"':'')+'><i data-av="'+h.i+'"></i><span><b data-n="'+h.i+'"></b><small data-pg="'+h.i+'"></small> <small class="uid">'+(h.u?'ID '+h.u:'')+'</small></span>'+(ON.vs?'<em><q>Команда </q>'+(h.tm?2:1)+'</em>':'')+'</li>').join('')+(H.length<2?'<li class="wt"><i></i><span><b>'+(ON.host?ON.srv?'Чекаю друга':'Під’єднуюсь':'Шукаю гру')+'</b></span></li>':'');
  const L='<div class="ol"><div class="ok"><small>Код гри</small><b>'+onDg(ON.code)+'</b></div>'+(ON.host?'<div class="or"><button class="o1" id="onSh">Надіслати<q> другу</q></button><button class="o2" id="onCp">Копіювати</button></div>':'')+(err?'<p class="oe">'+err[0]+(err[1]?' <button class="o2" id="onUp">'+err[1]+'</button>':'')+'</p>':'')+'<ul class="op">'+pl+'</ul></div>';
  const sel=(id,A,c)=>'<div class="os" id="'+id+'">'+A.map(([v,n])=>'<button data-v="'+v+'"'+(v===c?' class="sel"':'')+'>'+n+'</button>').join('')+'</div>';
  const many=H.length>onCap();
  const R=ON.host?'<div class="oq">'+sel('onVs',[[0,'Разом проти ботів'],[1,H.length>2?'Команда на команду':'Один проти одного']],ON.vs)+(ON.vs?sel('onBt',[[1,'З ботами'],[0,'Без ботів']],ON.bt):'')+sel('onMd',ONMD,gm)+'<div class="oz" id="onMp">'+MAPS.map((x,i)=>'<button data-v="'+i+'"'+(i===mapI?' class="sel"':'')+' style="background-image:url(maps/'+i+'.jpg?v=7)"><span>'+x.n+'</span></button>').join('')+'</div><button class="o1 big" id="onGo"'+(H.length<2||many?' disabled':'')+'>'+(many?'Для 2 на 2 забагато гравців':H.length<2?'Чекаю друга':'Почати гру')+'</button></div>'
   :'<div class="oq gu"'+(ON.lob?' style="background-image:linear-gradient(180deg,rgba(9,13,18,.1),rgba(9,13,18,.86)),url(maps/'+m+'.jpg?v=7)"':'')+'>'+(ON.lob?'<div><small>'+(ON.vs?(H.length>2?'Команда на команду':'Один проти одного'):'Разом проти ботів')+' · '+(ONMD.find(x=>x[0]===g)||ONMD[0])[1]+'</small><b>'+MAPS[m].n+'</b><p>'+(ON.lob.on>1?'Матч уже йде. Зараз зайдеш.':'Чекаємо, поки <u></u> почне гру')+'</p></div>':'<div><p>'+(ON.srv?'Шукаю друга…':'Під’єднуюсь…')+'</p></div>')+'</div>';
  q.innerHTML=top('<div class="ob">'+L+R+'</div>');for(const h of H){const n=q.querySelector('[data-n="'+h.i+'"]');n.textContent=h.n+(h.i===ON.me?' (ти)':'');q.querySelector('[data-pg="'+h.i+'"]').textContent=onPing(h);avSet(q.querySelector('[data-av="'+h.i+'"]'),h.a,h.p)}const u=q.querySelector('.gu u');if(u)u.textContent=(ON.H.get(0)||{n:'друг'}).n;
  const on=(id,f)=>{const e=$(id);if(e)e.onclick=f},pk=(id,f)=>on(id,e=>{const b=e.target.closest('button');if(b){f(+b.dataset.v);onLob()}});
  on('onSh',e=>onShare(0,e.currentTarget));on('onCp',e=>onShare(1,e.currentTarget));on('onUp',()=>{onKeep();PC_?PC_.update():location.reload()});on('onGo',()=>{auUnlock();try{if(touch)document.documentElement.requestFullscreen?.().then(()=>screen.orientation?.lock?.('landscape').catch(()=>{})).catch(()=>{})}catch(e){}onStart()});
  pk('onVs',v=>{ON.vs=v;onGs().forEach((h,i)=>h.tm=v?1-i%2:0)});pk('onBt',v=>ON.bt=v);pk('onMd',v=>document.querySelector('#modeSel [data-g="'+v+'"]').click());pk('onMp',v=>{if(v!==mapI)document.querySelector('#mapSel [data-m="'+v+'"]').click()});
  if(ON.host&&ON.vs)q.querySelectorAll('.op li[data-t]').forEach((e,i)=>{const h=H[i];if(h&&h.i)e.onclick=()=>{h.tm=1-h.tm;onLob()}});{const s=q.querySelector('.oz .sel');if(s)s.parentNode.scrollLeft=s.offsetLeft-s.parentNode.offsetLeft-60}}
 q.querySelector('.ox').onclick=onShut}
// a link with the code opens the room; a page that was loaded anew finds its room again
{const g=window.SITE&&/^\d{6}$/.exec(new URLSearchParams(location.search).get('g')||'');if(g)try{localStorage.setItem('shtG','g'+g[0]+Date.now())}catch(e){}}
BOOT.after.push(()=>{let m=null;try{m=/^([hg])(\d{6})(\d+)$/.exec(localStorage.getItem('shtG')||'')}catch(e){}if(m&&SITE&&Date.now()-m[3]<12e5){if(m[1]=='h')onHost(m[2]);else onJoin(m[2])}else onKeep()});
$('onBtn').onclick=onOpen;$('onQ').onclick=()=>{const b=$('onQ');if(!b._s){b._s=1;b.textContent='Точно вийти?';setTimeout(()=>{b._s=0;b.textContent='Вийти з матчу'},2600);return}b._s=0;b.textContent='Вийти з матчу';onLeave()};
