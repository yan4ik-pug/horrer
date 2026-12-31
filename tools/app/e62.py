# weapons and grenades lie on the ground and can be taken
i=s.index("//<<rd.js");s=s[:i]+"//<<drp.js\n//drp.js>>\n"+s[i:]
sub("function kill(v,k,head,how){","function kill(v,k,head,how){drDeath(v);")
sub("scene.attach(G)}b.imp=im0;","scene.attach(G);if(drOn()){scene.remove(G);b.dg.t=9}}b.imp=im0;")
sub("function resetRound(){","function resetRound(){drClear();")
sub("function rdBoom(q,own){","function rdBoom(q,own){") if "function rdBoom(q,own){" in s else None
sub("function boom(p,BR=7,BD=110,own=P){","function boom(p,BR=7,BD=110,own=P){drBoom(p);")
sub("rdTick(dt);updDG(dt);","rdTick(dt);drTick(dt);updDG(dt);")
sub("if(c=='KeyE'){startPlant();if(!planting&&!defusing)v2dkey()}","if(c=='KeyE'){startPlant();if(!planting&&!defusing&&!drKey())v2dkey()}if(c=='KeyX')drThrow();")
sub("&&!editing&&!buyOpen)v2dtap(q.x,q.y)","&&!editing&&!buyOpen&&!drTap(q.x,q.y))v2dtap(q.x,q.y)")
sub("tap('bSwap',()=>swap());","tap('bSwap',()=>swap());tap('drh',()=>drTake(DRX.h));")
sub("function sideGuns(){const o=i=>{const s=ownS(i);return s<0||s==SIDE};","function sideGuns(){const o=i=>{const s=ownS(i);return s<0||s==SIDE||DRF.has(i)};")
sub("function loadout0(){","function loadout0(){DRF.clear();")
