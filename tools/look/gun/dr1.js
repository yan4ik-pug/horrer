const o=[],P=T.P,bs=T.bots;const st=t=>{o.push(t+' '+JSON.stringify([T.xGn(),T.xNd(),T.DRL.map(d=>[d.w,d.n,d.am,+d.p.x.toFixed(1),+d.p.y.toFixed(2),+d.p.z.toFixed(1),d.z])]))};
const run=s=>{for(let k=0;k<s*60;k++){T.drTick(1/60)}};
bs.forEach(b=>{b.on=false;b.g.visible=false});P.x=43;P.y=1.5;P.z=-21;P.yaw=0;P.pitch=-.5;T.cam.position.set(43,3.1,-21);T.drClear();st('start');
const b=bs[9];b.on=true;b.alive=true;b.w=6;b.ut=[2,1];b.g.visible=true;b.g.position.set(43,1.5,-22.6);b.hdx=0;b.hdz=1;T.drDeath(b);b.on=false;b.g.visible=false;run(1.2);st('died');run(.3);o.push('hint '+document.getElementById('drh').className+' '+document.getElementById('drh').textContent+' auto');st('near');
P.z=-22;run(.3);st('close: rifle to an empty hand, grenade');
T.drNew(0,-1,17,60,[43,2,-23],[0,0,0]);T.drNew(12,-1,9,20,[42.2,2,-22],[0,0,0]);run(1);st('second rifle');o.push('hint '+document.getElementById('drh').className+' '+document.getElementById('drh').textContent);T.drKey();st('E');run(1.5);st('after');T.drThrow();st('X');T.drThrow();st('X2');run(2);st('later');
P.hp=100;P.alive=true;await shot('pl');return {o}
