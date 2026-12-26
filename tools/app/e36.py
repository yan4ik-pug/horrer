# the match with a friend: hooks of bt/src/lk.js and bt/src/on.js in the game
# ---- the page
sub('<div class="pane" id="pPlay"><button class="go2">Грати</button>','<div class="pane" id="pPlay"><div class="gob"><button class="go2">Грати</button><button class="go3" id="onBtn"><svg viewBox="0 0 24 24"><circle cx="8.5" cy="8" r="3.2"/><path d="M2.5 19c.4-3.600 2.700-5.500 6-5.500s5.600 1.900 6 5.500"/><circle cx="16.800" cy="9" r="2.500"/><path d="M16.700 13.600c2.700 0 4.500 1.500 4.900 4.400"/></svg>Грати з другом</button><button class="go3" id="onQ">Вийти з матчу</button></div>')
cut('  <div class="diff" id="netRow" style="display:none">','  <div class="diff" id="bcnt">')
sub("font:12px sans-serif;color:#9fd8ff;background:rgba(0,0,0,.45);padding:3px 10px;border-radius:10px;display:none;pointer-events:none\"></div><div id=\"msg\">","font:600 13px Rubik,sans-serif;color:#ffd9a0;background:rgba(10,13,17,.72);padding:5px 12px;border-radius:9px;display:none;pointer-events:none;white-space:nowrap\"></div><div id=\"msg\">")
# ---- the old net play goes: only the start place stays
cut("// ---- online (room capability): players share presence; each client owns its own hp ----","// --- розумні боти ---","""//<<lk.js
//lk.js>>
//<<on.js
//on.js>>
function psp(){P.vy=0;if(BM.m){const q=mode==2?v2spawn(0):BM.m.sp.t[Math.random()*8|0];P.x=q.x;P.y=q.y;P.z=q.z;P.yaw=Math.atan2(P.x,P.z);return}const PS=MAPS[mapI].ps||{x:0,z:-34*MSC};P.x=PS.x+(Math.random()-.5)*6;P.z=PS.z;P.y=0;P.yaw=Math.PI}
""")
# ---- own shots and strokes
sub("KNI=i;PMT=0;NET.sh++}","KNI=i;PMT=0;if(ON.on>2)onFire(P,P)}")
sub("ammo[wi]--;fireT=w.rate;NET.sh++;recoil=","ammo[wi]--;fireT=w.rate;recoil=")
sub(" cam.getWorldDirection(dir); muzzleFx(w);PMT=0;"," cam.getWorldDirection(dir); muzzleFx(w);PMT=0;if(ON.on>2)onFire(P,TRH);")
# ---- bodies that another phone moves
sub("if(b.wk&&sp>1.6&&cr<.5&&b.on&&!b.remote)stepSnd(","if(b.wk&&sp>1.6&&cr<.5&&b.on)stepSnd(")
sub("b.aim=(b.aim??.3)+((T?1:b.lastSeen&&b.lastSeen.tm<5?.85:.2)-(b.aim??.3))*Math.min(1,dt*6)","b.aim=(b.aim??.3)+((b.npa??(T?1:b.lastSeen&&b.lastSeen.tm<5?.85:.2))-(b.aim??.3))*Math.min(1,dt*6)")
sub("else{b._pt=(b._pt||0)*(1-Math.min(1,dt*5));hy+=Math.sin(t*.55)*.38*(1-b.aim)}","else if(b.npt!=null)b._pt=(b._pt||0)+(b.npt-(b._pt||0))*Math.min(1,dt*16);else{b._pt=(b._pt||0)*(1-Math.min(1,dt*5));hy+=Math.sin(t*.55)*.38*(1-b.aim)}")
sub(" if(b.blind>0){ax=-.25+.05*Math.sin(t*9);"," if(b.ks>0){b.ks-=dt;const u=1-Math.max(0,b.ks)/.34;ay+=.75*SS(0,.24,u)-1.65*SS(.24,.55,u)+.9*SS(.6,1,u);ax+=.16*Math.sin(u*Math.PI)}\n if(b.blind>0){ax=-.25+.05*Math.sin(t*9);")
sub("bots.forEach(b=>{if(b.remote)return;const side=b.team?1-ms:ms,k=c[b.team]++","bots.forEach(b=>{if(b.remote){if(b.hum)onDress(b);return}const side=b.team?1-ms:ms,k=c[b.team]++")
sub("function agPre(){[...AGM[mapI].flat(),SK[eqA[0]].ag,SK[eqA[1]].ag]","function agPre(){[...AGM[mapI].flat(),SK[eqA[0]].ag,SK[eqA[1]].ag,...onAgs()]")
sub("const u=new Set([...AGM[mapI].flat(),SK[equip[3]].ag,SK[eqA[0]].ag,SK[eqA[1]].ag])","const u=new Set([...AGM[mapI].flat(),SK[equip[3]].ag,SK[eqA[0]].ag,SK[eqA[1]].ag,...onAgs()])")
# the friend's weapon has his skin, and a knife is a knife
sub("function setBotGun(b){if(b.dg)gunBack(b);const a=b.arms;if(!a||!a.userData)return;const w=W[bW(b)],k=MKEY[w.m||w.t]||'ak';b.wt=w.m||w.t;if(a.userData.gk===k)return;","function setBotGun(b){if(b.dg)gunBack(b);const a=b.arms;if(!a||!a.userData)return;if(b.hum){onGun(b,a);return}const w=W[bW(b)],k=MKEY[w.m||w.t]||'ak';b.wt=w.m||w.t;if(a.userData.gk===k)return;")
sub("else gripTo(m,1,[l[0]-.012,l[1],l[2]],[.62,-.35,-.70],[-.1,.9,-.45],-.8,-1,.1)}","else if(h[8]==3)gripTo(m,1,[-.15,-.13,-.33],[.34,.42,-.84],[0,1,.3],-.8,-1,.1);else gripTo(m,1,[l[0]-.012,l[1],l[2]],[.62,-.35,-.70],[-.1,.9,-.45],-.8,-1,.1)}")
sub("rys:[.135,-.01,-.525,-.052,.198,.32,-.009,-.068,0]}","rys:[.135,-.01,-.525,-.052,.198,.32,-.009,-.068,0],knife:[.2,-.2,-.42,0,0,.9,0,0,3]}")
# ---- a round
sub("function resetRound(){if(mode==1){const hf=","function resetRound(){if(ON&&ON.on>1)onPre();if(mode==1){const hf=")
sub("P.hp=100;P.alive=true;roundT=RT;netSpawn();refill();","P.hp=100;P.alive=true;roundT=RT;refill();")
sub("bots.forEach(b=>{if(b.remote)return;const on=!NET.want&&(b.team?e++<botCount:a++<allyCount);","bots.forEach(b=>{if(b.remote)return;const on=b.team?e++<botCount:a++<allyCount;")
sub("defusing=false;P.defT=0;placeTeams();planRound();botBuy();if(mode==2&&!NET.want)bots.forEach(b=>{if(!b.on)return;","defusing=false;P.defT=0;if(ON&&ON.G)onRoundIn();else{placeTeams();planRound();botBuy();if(mode==2)bots.forEach(b=>{if(!b.on||b.remote)return;")
sub("b.w=q[Math.random()*q.length|0]}});bots.forEach(b=>{if(b.on)try{setBotGun(b)}catch(e){}});buyZ={x:P.x,z:P.z};","b.w=q[Math.random()*q.length|0]}})}bots.forEach(b=>{if(b.on)try{setBotGun(b)}catch(e){}});buyZ={x:P.x,z:P.z};if(ON&&ON.M)onSendRound();")
sub("[x.name,x.k||0,x.d||0,x.isP?'$'+money:(x.armor?(x.helm?'шолом':'броня'):'')]","[x.name,x.k||0,x.d||0,x.isP?gm==4?'рівень '+Math.min(arI+1,ARL.length):'$'+money:x.hum?gm==4?'рівень '+(x.hum.lv+1):onPing(x.hum):(x.armor?(x.helm?'шолом':'броня'):'')]")
sub("td.prepend(x.isP?avEl(ACC.a<0?0:ACC.a,ACC.p):avEl(Math.max(0,x.agI|0)))","td.prepend(x.isP?avEl(ACC.a<0?0:ACC.a,ACC.p):onAv(x))")
# ---- damage: whoever is hit counts for himself; bullets of people weigh like those against bots
sub("if(e.isP){if(head&&how==null)dmg*=P.helm?1.25:2.2;if(P.armor>0){const ab=Math.min(P.armor,dmg*.5);P.armor-=ab;dmg-=ab}P.hp-=dmg;","if(e.isP){if(ON.raw){const ab=how==null&&P.armor>0?Math.min(P.armor,dmg*(head?P.helm?.28:0:.25)):0;P.armor-=ab;dmg-=ab}else{if(head&&how==null)dmg*=P.helm?1.25:2.2;if(P.armor>0){const ab=Math.min(P.armor,dmg*.5);P.armor-=ab;dmg-=ab}}P.hp-=dmg;")
sub("else{if(e.remote){if(src===P)netHit(e,dmg,head,how);return}","else{if(e.remote){onHit(e,dmg,src,head,how);return}")
sub("P.hp=100;P.alive=true;psp();P.pitch=0;netSpawn();refill();setW();","P.hp=100;P.alive=true;P.lf=(P.lf|0)+1&255;psp();P.pitch=0;refill();setW();")
sub(" v.alive=true;v.fall=1;v.yw=null;"," v.alive=true;v.lf=(v.lf|0)+1&255;v.fall=1;v.yw=null;")
sub("if(mode==1&&v===bombC&&!bomb)dropBomb(v);const kn=","if(ON.on>2)onKill(v,k,head,how);if(mode==1&&v===bombC&&!bomb&&!ON.G)dropBomb(v);const kn=")
sub("how=='вибух заряду'?'Вибух':k&&k.isP?W[wi].n:","how=='вибух заряду'?'Вибух':ON.kw!=null&&k?W[ON.kw].n:k&&k.isP?W[wi].n:")
sub("if(gm==0&&dmK<DMT){dmK++;","if(gm==0&&dmK<DMT&&ON.on<2){dmK++;")
sub("if(arI==ARL.length)setTimeout(()=>matchOver(true,'Гонку озброєнь виграно ножем!'),300);else{","if(ON.on>1)onLevel();if(arI==ARL.length)setTimeout(()=>ON.on>1?onArm():matchOver(true,'Гонку озброєнь виграно ножем!'),300);else{")
# ---- grenades: the one who threw it says where it went off
sub("nadeL.push({m,v:new THREE.Vector3(vx,vy,vz),t:type==1?1.6:type==2?1.3:1.8,type,own})}","const n={m,v:new THREE.Vector3(vx,vy,vz),t:type==1?1.6:type==2?1.3:1.8,type,own};nadeL.push(n);if(ON.on>2&&!ON.rx)onNade(n)}\nfunction nadeGo(n,p){if(n.type==1)smokeNade(p);else if(n.type==2)flashNade(p,n.own);else if(n.type==3)fireNade(p,n.own);else boom(p,7,110,n.own)}")
sub("const own=f.own;if(BM.m)v2dburn(f.x,f.y,f.z,f.r);","const own=f.own;if(BM.m&&!(own&&own.remote))v2dburn(f.x,f.y,f.z,f.r,own);")
sub(" for(const b of bots)if(b.alive&&b.on){const q=b.g.position,d=Math.hypot(q.x-p.x,q.z-p.z);if(d<(own"," for(const b of bots)if(b.alive&&b.on&&!b.remote){const q=b.g.position,d=Math.hypot(q.x-p.x,q.z-p.z);if(d<(own")
sub("{splash({x:nx,y:BM.m.sea,z:nz},4);scene.remove(n.m);nadeL.splice(i,1);continue}","{splash({x:nx,y:BM.m.sea,z:nz},4);scene.remove(n.m);nadeL.splice(i,1);if(ON.on>2&&!n.rep)onDet(n);continue}")
sub(" if(n.t<=0){scene.remove(n.m);nadeL.splice(i,1);if(n.type==1)smokeNade(p.clone());else if(n.type==2)flashNade(p.clone(),n.own);else if(n.type==3)fireNade(p.clone(),n.own);else boom(p.clone(),7,110,n.own)}}}"," if(n.t<=0){if(n.rep&&ON.on>2&&(n.w=(n.w||0)+dt)<1.5)continue;scene.remove(n.m);nadeL.splice(i,1);if(ON.on>2){if(n.rep)onDone(n.i);else onDet(n,p)}nadeGo(n,p.clone())}}}")
sub("const nHit=(own,e)=>own&&!own.isP?","const nHit=(own,e)=>own&&own.remote?false:own&&!own.isP?")
sub(" if(BM.m)v2dblast(p,BR,BD,own);"," if(BM.m&&!(own&&own.remote)&&!(BR>7&&ON.G))v2dblast(p,BR,BD,own);")
# ---- ends of rounds are told by the phone that keeps the match
sub("function checkEnd(){if(state!=='play'||mode==2)return;","function checkEnd(){if(state!=='play'||mode==2||ON.G)return;")
sub("endRound(true,'Перемога! Всіх ворогів знищено');else if(my==0&&(!bomb||defR))endRound(false,'Твою команду знищено');else if(roundT<=0&&!bomb)endRound(defR,mode==1?(defR?'Час вийшов: вороги не заклали заряд':'Час вийшов, заряд не закладено'):'Час вийшов')}","endRound(true,'Перемога! Всіх ворогів знищено',1);else if(my==0&&(!bomb||defR))endRound(false,'Твою команду знищено',1);else if(roundT<=0&&!bomb)endRound(defR,mode==1?(defR?'Час вийшов: вороги не заклали заряд':'Час вийшов, заряд не закладено'):'Час вийшов',2)}")
sub("mode=g==0||g==4?2:1;NET.want=0;$('netRow').style.display='none';","mode=g==0||g==4?2:1;")
sub("function startMatch(){kills=0;MSD=SIDE=Math.random()<(startMatch.n?.3:.5)?MSD:1-MSD;startMatch.n=1;if(mode==1){score=[0,0];halfReset();[P,...bots].forEach(x=>{x.k=0;x.d=0})}needNewMatch()}","function startMatch(){kills=0;MSD=SIDE=ON.G?onSide():Math.random()<(startMatch.n?.3:.5)?MSD:1-MSD;startMatch.n=1;[P,...bots].forEach(x=>{x.k=0;x.d=0});if(BM.m)v2dreset();if(mode==1){score=[0,0];halfReset()}needNewMatch()}")
sub("const tb=bots.filter(b=>b.on&&b.team==tm);","const tb=bots.filter(b=>b.on&&!b.remote&&b.team==tm);")
sub("VIC.done=()=>{vicStop();$('menu').style.display='grid';","VIC.done=()=>{vicStop();if(ON.on>1){onRoom();return}$('menu').style.display='grid';")
sub("function endRound(win,t){if(state!=='play')return;state='end';try{bots.forEach(b=>{if(b.on&&b.alive&&b.body&&","function endRound(win,t,c=1,who=-1){if(state!=='play')return;if(ON.M)onAll({k:'e',w:win?0:1,c,i:who});state='end';try{bots.forEach(b=>{if(b.on&&b.alive&&b.body&&!b.hum&&")
sub(" setTimeout(nextRound,4500);say(t+' · '"," if(!ON.G)setTimeout(nextRound,4500);say(t+' · '")
sub("document.body.classList.toggle('ffa',gm==0||gm==4);{const op=","const dv=gm==0&&ON.on>1&&ON.vs;document.body.classList.toggle('ffa',gm==0&&!dv||gm==4);{const op=")
sub("`<b>Ви ${score[0]}</b> : <i>${score[1]} Вороги</i>`","dv?`<b>Ви ${ON.dm[ON.tm]|0}</b> : <i>${ON.dm[1-ON.tm]|0} Вороги</i>`:`<b>Ви ${score[0]}</b> : <i>${score[1]} Вороги</i>`")
sub("gm==4?'Рівень '+Math.min(arI+1,ARL.length)+'/'+ARL.length:Math.floor(","gm==4?'Рівень '+Math.min(arI+1,ARL.length)+'/'+ARL.length+(ON.on>1?onLv():''):Math.floor(")
# ---- the charge
sub("function dropBomb(v){const q0=v.isP?P:v.g.position,q={x:q0.x,z:q0.z,y:BM.m?floorAt(q0.x,q0.z,q0.y+.3):0};","function dropBomb(v,p,qt){const q0=p?{x:p[0],y:p[1],z:p[2]}:v.isP?P:v.g.position,q={x:q0.x,z:q0.z,y:p?p[1]:BM.m?floorAt(q0.x,q0.z,q0.y+.3):0};if(bombD){scene.remove(bombD.m);bombD=null}if(ON.M)onAll({k:'b',a:'d',p:[onR2(q.x),onR2(q.y),onR2(q.z)]});")
sub("bombC=null;v.carrier=false;v.plT=0;if(!defR){say('Заряд впав! Підбери його',1800);feed('Заряд упав')}}","bombC=null;if(v){v.carrier=false;v.plT=0}if(!defR&&!qt){say('Заряд впав! Підбери його',1800);feed('Заряд упав')}}")
sub("bombC=who;if(!who.isP)who.carrier=true;if(attT==0)say(who.isP?","bombC=who;if(ON.M)onAll({k:'b',a:'p',i:onId(who)});if(!who.isP)who.carrier=true;if(attT==0)say(who.isP?")
sub("for(const b of bots)if(b.on&&b.alive&&b.team==attT){const d=dst(b.g.position,bombD);","for(const b of bots)if(b.on&&b.alive&&!b.remote&&b.team==attT){const d=dst(b.g.position,bombD);")
sub("function plant(st,who){planting=false;const W0=who?who.g.position:P;const grp=","""function plant(st,who,p){planting=false;const W0=p?{x:p[0],y:p[1],z:p[2]}:who?who.g.position:P;bombMk(st,W0.x,W0.y,W0.z);bombC=null;bomb.own=!who;if(ON.on>2&&(ON.M||!who)){const o={k:'b',a:'s',i:onId(who||P),s:sites.indexOf(st),p:[onR2(W0.x),onR2(W0.y),onR2(W0.z)]};if(ON.M)onAll(o);else lkRel(ON.pr,o)}
 if(who&&who.team==0){voice('Заряд закладено');feed(who.name+' заклав заряд на точці '+st.n);say(who.name+' заклав заряд на '+st.n+'! Захищай точку',2400)}else if(who){voice('Ворог заклав заряд!');feed(who.name+' заклав заряд на точці '+st.n);say('Заряд на точці '+st.n+'! Стань поруч і тримай РОЗМ',2800)}else{money+=300;addXP(100);voice('Заряд закладено');feed('Ти заклав заряд на точці '+st.n,true);say('Заряд закладено! Захищай точку '+st.n,2000)}}
function bombMk(st,x,y,z){const grp=""")
sub("grp.add(bx,li);grp.position.set(W0.x,W0.y,W0.z);scene.add(grp);","grp.add(bx,li);grp.position.set(x,y,z);scene.add(grp);")
cut(" bomb={x:W0.x,z:W0.z,y:W0.y,t:40,bt:0,defT:0,st,m:grp,li};bombC=null;if(who&&who.team==0)","function updBomb(dt,moving)"," bomb={x,z,y,t:40,bt:0,defT:0,st,m:grp,li}}\n")
sub(" if(!bomb&&state==='play'&&freezeT<=0){pickBomb();const c=bombC&&!bombC.isP&&bombC.alive?bombC:null;"," if(!bomb&&state==='play'&&freezeT<=0&&!ON.G){pickBomb();const c=bombC&&!bombC.isP&&!bombC.remote&&bombC.alive?bombC:null;")
sub("feed('Ти знешкодив заряд',true);endRound(true,'Заряд знешкоджено! Перемога');return}","feed('Ти знешкодив заряд',true);if(ON.G)lkRel(ON.pr,{k:'b',a:'x'});else endRound(true,'Заряд знешкоджено! Перемога',3,0);return}")
sub("dneed=defR?7:5,def=bots.find(b=>b.alive&&b.on&&b.team==dtm&&!(b.target&&b.target.alive)&&dst(b.g.position,bomb)<2);","dneed=defR?7:5,def=ON.G?null:bots.find(b=>b.alive&&b.on&&!b.remote&&b.team==dtm&&!(b.target&&b.target.alive)&&dst(b.g.position,bomb)<2),hd=ON.on>2&&bots.find(b=>b.fD&&b.on&&b.alive);")
sub("scene.remove(bomb.m);bomb=null;if(defR)endRound(true,def.name+' знешкодив заряд! Перемога');else endRound(false,'Ворог знешкодив заряд');return}}else bomb.defT=0;","scene.remove(bomb.m);bomb=null;if(defR)endRound(true,def.name+' знешкодив заряд! Перемога',3,onId(def));else endRound(false,'Ворог знешкодив заряд',3,onId(def));return}}else if(!ON.G)bomb.defT=0;")
sub("+(bomb.defT/dneed*100|0)+'%':''));","+(bomb.defT/dneed*100|0)+'%':hd?' · '+hd.name+' розміновує':''));")
sub(" if(bomb.t<=0){const p=new THREE.Vector3(bomb.x,bomb.y+.5,bomb.z);scene.remove(bomb.m);boom(p,14,260);if(defR)endRound(false,'Заряд вибухнув. Поразка');else endRound(true,'Заряд вибухнув! Перемога')}}"," if(bomb.t<=0&&!ON.G){const p=new THREE.Vector3(bomb.x,bomb.y+.5,bomb.z);scene.remove(bomb.m);if(ON.M)onAll({k:'b',a:'b'});boom(p,14,260);if(defR)endRound(false,'Заряд вибухнув. Поразка',4);else endRound(true,'Заряд вибухнув! Перемога',4)}}")
# ---- radar, who is watched after death
sub("if(!P.alive){const a=bots.find(b=>b.alive&&b.team==0);if(a){cx=","if(!P.alive){const a=onSpec();if(a){cx=")
sub("if(b.team==0)dot(b.g.position.x,b.g.position.z,'#5fb0ff');","if(b.team==0)dot(b.g.position.x,b.g.position.z,b.hum?'#7dff8a':'#5fb0ff');")
sub("const spec=!P.alive&&now-P.dt0>1500&&bots.find(b=>b.alive&&b.team==0);","const spec=!P.alive&&now-P.dt0>1500&&onSpec();")
# ---- bots see, hear and fight every human the same way
sub("const botBlk=(b,p)=>BM.m&&v2blk(p.x,p.y+1.66-.45*(b.crv||0),p.z,P.x,P.y+1.5-.55*P.cr,P.z)&&v2blk(p.x,p.y+1.66-.45*(b.crv||0),p.z,P.x,P.y+1-.35*P.cr,P.z);","const isH=e=>e.isP||!!e.hum,botBlk=(b,p,t=P)=>{if(!BM.m)return false;const q=ep(t),c=t.isP?P.cr:t.crv||0,y=p.y+1.66-.45*(b.crv||0);return v2blk(p.x,y,p.z,q.x,q.y+1.5-.55*c,q.z)&&v2blk(p.x,y,p.z,q.x,q.y+1-.35*c,q.z)};")
sub("function botShotFx(b,p,end,t){","function botShotFx(b,p,end,t,rep){")
sub("hit=t.isP?end:null,q=h&&(h.distance>D-.6||!hit)?h.point.clone():end;tracer(","hit=t.isP||t.hum?end:null,q=h&&(h.distance>D-.6||!hit)?h.point.clone():end;if(ON.on>2&&!rep)onFire(b,q);tracer(")
sub(" if(h&&BM.m&&RHT.b>=BM.m.nd&&h.distance>D-.4||h&&BM.m&&RHT.b>=BM.m.nd&&!hit){"," if(!rep&&(h&&BM.m&&RHT.b>=BM.m.nd&&h.distance>D-.4||h&&BM.m&&RHT.b>=BM.m.nd&&!hit)){")
sub("bots.forEach(b=>{if(b.on&&!b.remote)put(b,b.team?","bots.forEach(b=>{if(b.on)put(b,b.team?")
sub(" bots.forEach(b=>{if(!b.on||b.remote)return;const s=b.team?es["," bots.forEach(b=>{if(!b.on)return;const s=b.team?es[")
sub("atts=bots.filter(b=>b.on&&b.team==attT),defs=bots.filter(b=>b.on&&b.team!=attT);","atts=bots.filter(b=>b.on&&!b.remote&&b.team==attT),defs=bots.filter(b=>b.on&&!b.remote&&b.team!=attT),hu=[...(attT==0?[P]:[]),...bots.filter(b=>b.on&&b.hum&&b.team==attT)];")
sub("if(attT==0&&(Math.random()<.4||!cand.length))bombC=P;else{const c=cand[Math.random()*cand.length|0]||atts[0];if(c){c.carrier=true;bombC=c}else if(attT==0)bombC=P}}","if(hu.length&&(Math.random()<(hu.length>1?.55:.4)||!cand.length)){bombC=hu[Math.random()*hu.length|0];if(!bombC.isP)bombC.carrier=true}else{const c=cand[Math.random()*cand.length|0]||atts[0];if(c){c.carrier=true;bombC=c}else if(hu.length)bombC=hu[0]}}")
sub("TPLAN.go=true;if(TPLAN.team==0)say('Союзники: йдемо на '+atk.n+'!',1600)}}","TPLAN.go=true;if(ON.M)onAll({k:'sy',t:TPLAN.team,x:'Союзники: йдемо на '+atk.n+'!'});if(TPLAN.team==0)say('Союзники: йдемо на '+atk.n+'!',1600)}}")
sub("function heard(x,z,team,r){","function heard(x,z,team,r,y=P.y){")
sub("b.lastSeen={x,y:BM.m?P.y:0,z,tm:0,snd:1};b.alert=","b.lastSeen={x,y:BM.m?y:0,z,tm:0,snd:1};b.alert=")
sub("ally=b.team==0;b.spot-=dt;if(TPLAN&&","ally=b.team==0;b.spot-=dt;b.sp1=(b.sp1||0)-dt;if(TPLAN&&")
sub("if(best&&best.isP&&botBlk(b,p))best=null;","if(best&&isH(best)&&botBlk(b,p,best))best=null;")
sub("if(!ally)b.spot=1.5;else best.spot=1.5;","if(!ally){b.spot=1.5;best.sp1=1.5}else{best.spot=1.5;b.sp1=1.5}")
sub("*Math.max(.06,1-dist/bs.f)*(t.isP?(bw.t=='sniper'?","*Math.max(.06,1-dist/bs.f)*(isH(t)?(bw.t=='sniper'?")
sub("if(Math.random()<chance&&!(t.isP&&botBlk(b,p)))hurt(t,bw.t=='sniper'?(bw.dmg<100?50+Math.random()*28:t.isP&&dist>25?","if(Math.random()<chance&&!(isH(t)&&botBlk(b,p,t)))hurt(t,bw.t=='sniper'?(bw.dmg<100?50+Math.random()*28:isH(t)&&dist>25?")
sub("*(.3+Math.random()*.35)*(t.isP&&dist>18?.7:1)","*(.3+Math.random()*.35)*(isH(t)&&dist>18?.7:1)")
# ---- the menu does not stop a match with a friend; map and mode are chosen in the room
sub("const b=e.target.closest('button');if(!b)return;f(b);[...$(id)","const b=e.target.closest('button');if(!b||ON.on&&(ON.on>1||!ON.host))return;f(b);[...$(id)")
sub("function pause(){if(state!=='play'||ML.on||TI.on)return;","function pause(){if(ON.on>1){onMenu();return}if(state!=='play'||ML.on||TI.on)return;")
sub(" $('newr').style.display='none';\n if(state==='pause'&&!needNew)"," $('newr').style.display='none';if(ON.on>1){onResume();return}\n if(state==='pause'&&!needNew)")
sub("SD('bBuy',c&&!buyOpen&&!scoped&&state==='play'?","SD('bBuy',c&&!buyOpen&&!scoped&&state==='play'&&MENUE.style.display==='none'?")
sub("try{netTick(dt)}catch(e){console.error(e)}if(SKU.length)","if(ON.on)try{onTick(dt)}catch(e){console.error(e)}if(SKU.length)")
# ---- the news
sub("{const N=[['6','Нові карти',","{const N=[['3','Онлайн','Грай разом із другом','Відкрий «Грати», натисни «Грати з другом» і надішли код. Разом проти ботів або один проти одного, на будь-якій карті.'],['6','Нові карти',")
