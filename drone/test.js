// node test.js: whole matches played by bots; checks the rules and the length of a match
const G=require('./game.js'),a=require('assert');
for(const lv of[1,2,4,7,10,15]){let win=0,T=[],n=12,none=0;for(let s=1;s<=n;s++){const g=G.newGame(lv,s*7919+lv);a(g.total>900,'small land '+g.total);a.equal(g.b.filter(b=>b.t==='hq').length,g.nat.length);
 while(!g.over&&g.t<1800){G.step(g,.1,true);g.ev.length=0;for(const m of g.nat){a(m.money>=-1e-6&&Number.isFinite(m.money));a(m.troops>=0)}}
 if(s===1){const h=G.unpack(G.pack(g));a.deepEqual([...h.own],[...g.own]);a.equal(h.b.length,g.b.length)}
 if(g.over>0)win++;if(!g.over)none++;T.push(Math.round(g.t))}console.log('level',lv,'wins',win+'/'+n,'unfinished',none,'seconds',T.sort((x,y)=>x-y).join(' '))}
