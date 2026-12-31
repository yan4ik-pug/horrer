# bodies fall by physics
sub("function pose(b,dt){if(b.dg)gunBack(b);","function pose(b,dt){if(b.R)rdOff(b);if(b.dg)gunBack(b);")
sub("a=WRP(a+(R()-.5)*.9);const bk=","a=WRP(a+(R()-.5)*.9);b.Ryw=yw;const rag=()=>{try{return rdStart(b)}catch(e){console.error(e);b.R=null;return 0}};if(b.body.rotation.order!=='XYZ')b.body.rotation.reorder('XYZ');const im0=b.imp;const bk=")
sub("a:b.arms,p:G.position.clone(),","a:b.arms,p:G.position.clone(),") 
sub("t:0};scene.attach(G)}}\nfunction deathAnim(b,f){","t:0};scene.attach(G)}b.imp=im0;if(rag())b.D=null}\nfunction deathAnim(b,f){if(b.R)return;")
sub("deathAnim(b,b.fall)}});updDG(dt);","deathAnim(b,b.fall)}});rdTick(dt);updDG(dt);")
sub("function boom(p,BR=7,BD=110,own=P){","function boom(p,BR=7,BD=110,own=P){rdBoom(p,own);")
sub("if(e.hp<=0){e.alive=false;e.fall=0;kill(e,src,head,how)}else if","if(e.hp<=0){e.alive=false;e.fall=0;e.dhd=head;kill(e,src,head,how)}else if")
i=s.index("//<<vo.js");s=s[:i]+"//<<rd.js\n//rd.js>>\n"+s[i:]
