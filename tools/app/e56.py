# the new screen of the fight (bt/src/hud.css, hud.html, hud.js)
import re
S_='/tmp/claude-0/s/820588600785/scratchpad/bt/'
# places for the sources
cut('<canvas id="skel" style=','<div id="scope"></div>','<!--<hud.html>-->\n<!--</hud.html>-->\n')
sub('</style>','/*<hud.css>*/\n/*</hud.css>*/\n</style>')
# old rules
cut(".top{display:flex;justify-content:center;gap:14px","#cross{position:fixed",".sm{font-size:13px;opacity:.75;font-family:Rubik,sans-serif}\n")
cut("#feed div{background:rgba(0,0,0,.5)","#score{pointer-events:auto;cursor:pointer}#sb{","")
sub("#score{pointer-events:auto;cursor:pointer}#sb{","#sb{")
sub("#feed{top:calc(max(10px,env(safe-area-inset-top)) + 34px);font-size:12px;gap:2px}#feed div:nth-child(n+4){display:none}","")
sub("body.ffa #score{display:none!important}\n","")
sub("#hud .top+.top{position:fixed;left:0;right:16%;top:auto;bottom:calc(max(8px,var(--sab)) + 2px);margin:0!important;transform:none}#bombp{font-size:11px;max-width:38vw;padding:3px 10px}","")
sub("#hud .top{transform:scale(.8);transform-origin:50% 0}#hud .ammo{font-size:26px}","")
sub("body.lh .stats,body.lh #radar{left:auto;right:max(14px,env(safe-area-inset-right))}\nbody.lh .ammo{right:auto;left:max(14px,env(safe-area-inset-left));text-align:left}\nbody.lh #feed{right:auto;left:max(14px,env(safe-area-inset-left));align-items:flex-start}\n","body.lh #feed{align-items:flex-start}\n")
sub("#bombp{background:rgba(120,20,10,.7);border-color:#ff4a2a}\n","")
# scripts
sub("b.textContent=slot==2?'УДАР':'◎'}","scpIc()}")
sub("UT('wname','Перезарядка...')}","UC.rl=1;rldUI(w.rl);UT('wname','Перезарядка')}")
cut("let multi=0,lastKT=0;function streak(t,sub){","\n","let multi=0,lastKT=0;")
cut("let KWB=0;function feedK(","function hitMark(head){","let KWB=0;\n")
cut("function upd(){UT('hp',","\n// charge mode","//<<hud.js\n//hud.js>>\n")
cut(" const wn=how=='ножем'?'Ніж'"," if(k&&k.isP&&v.team==1){"," feedK(k,kn,killIc(k,how),v,vn,head,k&&k.isP||v.isP);if(v.isP)dcShow(k,how,head);\n")
sub("if(k&&k!==v&&k.team!==v.team)k.k=(k.k||0)+1;","if(k&&k!==v&&k.team!==v.team){k.k=(k.k||0)+1;k.rk=(k.rk||0)+1}")
cut("  if(ace){streak('ЕЙС!'"," if(mode==2){setTimeout(()=>respawn(v)","""  const kn_=mode==2?multi:roundKills;if(ace){streak('ЕЙС!','всі вороги — твої',kn_,head);voice('Ейс!')}else if(multi>=2){streak(SN[Math.min(5,multi)],'',kn_,head);voice(SN[Math.min(5,multi)].toLowerCase())}
  else if(how=='ножем'){streak('НОЖЕМ!','',kn_);voice('Ножем!')}else if(head){streak('В ГОЛОВУ','',kn_,1);voice('В голову!')}else{streak('','',kn_);if(mode!=2&&bots.filter(b=>b.alive&&b.team==1).length==1)voice('Залишився один')}}
""")
sub("const PS=MAPS[mapI].ps||{x:0,z:-34*MSC},ES=","hudNew();const PS=MAPS[mapI].ps||{x:0,z:-34*MSC},ES=")
sub("bomb.own=!who;","bomb.own=!who;bomb.by=who||P;")
sub("if(mode!=1||state!=='play'){SD('bombp','none');return}","if(mode!=1||state!=='play'){SD('bombp','none');pgUI(0);return}")
sub("UT('bPlant',nearB?'РОЗМ':'ЗАРЯД');","if(UC.bp!==nearB){UC.bp=nearB;$('bPlant').innerHTML=hIc(nearB?'cut':'bomb')+'<small>'+(nearB?'РОЗМ.':'ЗАРЯД')+'</small>'}")
sub("feed('Ти знешкодив заряд',true);","REH=P;pgUI(0);feed('Ти знешкодив заряд',true);")
sub("plantT+=dt;if(plantT>=3)plant(st)}}\n SD('bombp','inline-block');","plantT+=dt;if(plantT>=3)plant(st)}}\n SD('bombp','block');pgUI(planting?'Закладаю заряд':defusing?P.kit?'Розміновую, є набір':'Розміновую':0,planting?plantT/3:P.defT/(P.kit?5:10),defusing);")
sub("UT('bombp',c&&c.plT>0?'Вороги закладають заряд!':'Захищай точки A і B');return}","bombTx(c&&c.plT>0?'Вороги закладають заряд!':'Захищай точки A і B',c&&c.plT>0);return}")
sub("UT('bombp',bombC===P?(planting?'Закладання '+Math.min(100,plantT/3*100|0)+'%':(st?'Ти на точці '+st.n+': закладай заряд'+(touch?'':' (E)'):'Заряд у тебе: неси на A або B')):","bombTx(bombC===P?(planting?'':(st?'Ти на точці '+st.n+': закладай заряд'+(touch?'':' (E)'):'Заряд у тебе: неси на A або B')):")
sub("bombC.name+' закладає заряд!':'Заряд несе '+bombC.name+': прикривай'):'Заряду немає');return}","bombC.name+' закладає заряд!':'Заряд несе '+bombC.name+': прикривай'):'',bombD&&1||bombC===P&&st||bombC&&bombC.plT>0);return}")
sub("bomb.defT+=dt;if(bomb.defT>=dneed){scene.remove(bomb.m);bomb=null;","bomb.defT+=dt;if(bomb.defT>=dneed){REH=def;scene.remove(bomb.m);bomb=null;")
cut(" UT('bombp','Заряд: '+Math.max(0,Math.ceil(bomb.t))"," if(bomb.t<=0&&!ON.G){"," bombTx(defusing?'':bomb.defT>0?defR?'Союзник розміновує заряд':'Вороги розміновують заряд!':hd?hd.name+' розміновує заряд':nearB?touch?'Тримай РОЗМ., щоб знешкодити':'E: знешкодити':defR?'Знешкодь заряд на точці '+bomb.st.n:'Не дай знешкодити заряд',defR||bomb.defT>0||hd);\n")
sub("feed(nm+' знешкодив заряд');endRound(","REH=b;feed(nm+' знешкодив заряд');endRound(")
sub("score=ON.tm?[onI(o.s[1],0,99),onI(o.s[0],0,99)]:[onI(o.s[0],0,99),onI(o.s[1],0,99)];endRound(win,t)}","score=ON.tm?[onI(o.s[1],0,99),onI(o.s[0],0,99)]:[onI(o.s[0],0,99),onI(o.s[1],0,99)];if(o.c==3&&x)REH=x;endRound(win,t,onI(o.c,1,4))}")
sub("if(!ON.G)setTimeout(nextRound,4500);say(t+' · '+score[0]+' : '+score[1],3800)}","if(!ON.G)setTimeout(nextRound,4500);reShow(win,c)}")
sub("UT('spec','Спостереження: '+spec.name)}","specUI(spec)}")
sub("b.innerHTML=(touch?'$':'B')+'<br><small style=\"font-size:10px;font-weight:500\">'+t+'</small>'}","b.innerHTML=touch?'$<br><small style=\"font-size:10px;font-weight:500\">'+t+'</small>':'B · магазин · '+t+' с'}")
sub("setTimeout(sbInit,700);resetRound();","setTimeout(sbInit,700);btnIc();resetRound();")
# the radar is bigger on a computer
sub("const rc=$('radar').getContext('2d'),RDM={};","const rc=$('radar').getContext('2d'),RDM={},RDK=touch?1:2;if(RDK>1){const c=$('radar');c.width=c.height=200*RDK;rc.setTransform(RDK,0,0,RDK,0,0)}")
# buttons: the signs come from the script
s=re.sub(r'(<div class="btn" id="b(?:Fire|Fire2|Jump|Reload|Swap|Scope|Nade|NadeT|Plant|Pause|Crouch|Insp)">)[^<]*(</div>)',r'\1\2',s)
sub("[0,1,2,'gl',3,4,'ag',5,6,7,8].forEach(thAt);","['ic',0,1,2,'gl',3,4,'ag',5,6,7,8].forEach(thAt);")
cut("function letter(t){const c=","const sp=new THREE.Sprite(","""function letter(t){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle='rgba(12,15,19,.5)';x.beginPath();x.arc(64,64,54,0,7);x.fill();x.strokeStyle='#ff8a3a';x.lineWidth=6;x.stroke();x.fillStyle='#fff';x.font='74px "Russo One",sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(t,64,68);
 """)
