# recorded voices: the places where somebody speaks
sub("// ---- the screen of the fight","// ---- the screen of the fight") if 0 else None
sub("function voice(t){if(!SET.voice||!SET.vol||!window.speechSynthesis)return;","function voice(t){if(!SET.voice||!SET.vol)return;{const q=t.toLowerCase().replace(/\\.$/,'');if(voSay(/^нове звання/.test(q)?'rank':VOA[q]||''))return}if(!window.speechSynthesis||VO.B[1])return;")
sub("addXP(win?300:100);voice(win?'Перемога!':'Поразка');","addXP(win?300:100);if(!voSay(win?'rwin':'rlose'))voice(win?'Перемога!':'Поразка');")
sub("say('Вперед!',900);snd(1320,.15,.2)","say('Вперед!',900);snd(1320,.15,.2);voGo()")
sub("b.ammo=bw.mag;b.rl=bw.rl+.3;","b.ammo=bw.mag;b.rl=bw.rl+.3;voShout(b,'rel',.45);")
sub("launch(sx,p.y+1.6,sz,vx,vy,vz,type,b);","launch(sx,p.y+1.6,sz,vx,vy,vz,type,b);voShout(b,['he','smoke','flash','fire'][type],.8);if(type==0){const o=voNear({x,z},1-b.team,9);if(o)setTimeout(()=>voShout(o,'duck',.7),600)}")
sub("if(best!==b.target){b.target=best;","if(best!==b.target){if(best&&!(b.lastSeen&&b.lastSeen.tm<4))voShout(b,'see',.4);b.target=best;")
sub("if(e.hp<=0){e.alive=false;e.fall=0;kill(e,src,head,how)}}}","if(e.hp<=0){e.alive=false;e.fall=0;kill(e,src,head,how)}else if(e.hp<40&&!e.hum)voShout(e,Math.random()<.6?'hurt':'help',.35)}}")
sub("function kill(v,k,head,how){","function kill(v,k,head,how){voKill(v,k,head);")
sub("{c.plT=(c.plT||0)+dt;if(c.plT>=3)","{if(!c.plT)voShout(c,'plant');c.plT=(c.plT||0)+dt;if(c.plT>=3)")
sub("if(bomb.defT==0){feed(def.name+' знешкоджує заряд!');","if(bomb.defT==0){feed(def.name+' знешкоджує заряд!');voShout(def,'defuse');")
i=s.index("//<<hud.js");s=s[:i]+"//<<vo.js\n//vo.js>>\n"+s[i:]
