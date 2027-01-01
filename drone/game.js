// The war itself, with no drawing: the same file runs in the browser and in node (test.js)
'use strict';
const W=96,H=60,SEA=255,ISLE=254;
const BT={ // c cost, pw power, hp, inc money per second, r range
 hq:{hp:600,inc:5,pw:6},town:{hp:300,inc:1.6},
 factory:{c:200,hp:110,inc:3.2,pw:-2},power:{c:150,hp:90,pw:8},pad:{c:240,hp:120,pw:-2},
 gun:{c:120,hp:90,r:5,pw:0},sam:{c:360,hp:110,r:9,pw:-3},radar:{c:220,hp:80,r:9,pw:-2},
 camp:{c:180,hp:130,pw:0},bunker:{c:100,hp:260,r:4,pw:0}};
const WT={ // sp cells per second, ch charges of a launch site, g/s chance to be hit by a gun or a missile
 recon:{c:15,sp:4.5,d:0,r:0,ch:1,g:.3,s:.7},decoy:{c:12,sp:3.4,d:0,r:0,ch:1,g:.35,s:.85},
 strike:{c:45,sp:3.1,d:62,r:1.5,ch:1,g:.34,s:.85},jet:{c:95,sp:6.2,d:72,r:1.6,ch:1,g:.17,s:.7,lv:3},
 cruise:{c:190,sp:5,d:150,r:2.1,ch:2,g:.13,s:.6,lv:5},ball:{c:380,sp:13,d:240,r:2.7,ch:3,g:0,s:.28,lv:8}};
const NAMES=[['Твоя країна','Your country'],['Кармазія','Karmazia'],['Дюнмарк','Dunmark'],['Віоленд','Violand'],['Смарагія','Smaragia'],['Рудоград','Rudograd']];
function rng(s){return()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function noise(seed){const h=(x,y)=>{let n=Math.imul(x,374761393)+Math.imul(y,668265263)+Math.imul(seed,1274126177)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)>>>0)/4294967296};
 const v=(x,y)=>{const a=Math.floor(x),b=Math.floor(y);let u=x-a,w=y-b;u=u*u*(3-2*u);w=w*w*(3-2*w);return(h(a,b)*(1-u)+h(a+1,b)*u)*(1-w)+(h(a,b+1)*(1-u)+h(a+1,b+1)*u)*w};
 return(x,y,o=4)=>{let s=0,a=.5,t=0;for(let i=0;i<o;i++){s+=a*v(x,y);t+=a;x=x*2+17;y=y*2+31;a/=2}return s/t}}
function terrain(seed){const n=noise(seed),m=noise(seed+77);return{
 h:(x,y)=>{const u=(x/W-.5)*2,v=(y/H-.5)*2;return(n(x/13,y/13,5)-.5)*1.5+.5-Math.pow(u*u*.95+v*v*.95,1.25)*1.02},
 m:(x,y)=>m(x/9,y/9,4)}}
function newGame(level,seed,up={}){
 const R=rng(seed),T=terrain(seed),N=W*H,own=new Uint8Array(N).fill(SEA),land=[];
 for(let i=0;i<N;i++)if(T.h(i%W+.5,(i/W|0)+.5)>0&&i%W>1&&i%W<W-2&&i>=2*W&&i<N-2*W)own[i]=ISLE;
 let best=[];const seen=new Uint8Array(N);
 for(let i=0;i<N;i++)if(own[i]===ISLE&&!seen[i]){const q=[i];seen[i]=1;for(let k=0;k<q.length;k++)for(const j of nb(q[k]))if(own[j]===ISLE&&!seen[j]){seen[j]=1;q.push(j)}if(q.length>best.length)best=q}
 const cnt=level<2?2:level<4?3:level<7?4:level<12?5:6,inner=best.filter(i=>nb(i).every(j=>own[j]===ISLE)&&i%W>7&&i%W<W-8);
 // capitals far from each other
 let caps=[inner[R()*inner.length|0]];const d2=(a,b)=>{const x=a%W-b%W,y=(a/W|0)-(b/W|0);return x*x+y*y};
 for(let p=0;p<12;p++){if(caps.length>=cnt)caps.shift();while(caps.length<cnt){let b=-1,bi=0;for(const i of inner){const q=Math.min(...caps.map(c=>d2(c,i)));if(q>b){b=q;bi=i}}caps.push(bi)}}
 const dist=new Float32Array(N).fill(1e9),q=[];caps.forEach((c,k)=>{dist[c]=0;q.push([0,c,k])});
 while(q.length){let b=0;for(let i=1;i<q.length;i++)if(q[i][0]<q[b][0])b=i;const[d,i,k]=q[b];q[b]=q[q.length-1];q.pop();if(own[i]!==ISLE)continue;own[i]=k;for(const j of nb(i))if(own[j]===ISLE){const e=d+.5+R()*1.6;if(e<dist[j]){dist[j]=e;q.push([e,j,k])}}}
 const g={v:1,level,seed,t:0,own,nat:[],b:[],air:[],shots:[],id:1,ev:[],over:0,up,total:best.length,st:{kills:0,hits:0,taken:0,built:0,launched:0,recon:0},rs:seed^991};
 caps.forEach((c,k)=>{g.nat.push({i:k,cap:c,alive:1,money:k?350:600,troops:k?40:55,att:-1,foc:-1,pw:1,rel:Array(cnt).fill(0),war:Array(cnt).fill(0),truce:Array(cnt).fill(0),ally:Array(cnt).fill(0),next:25+R()*25,agg:.4+R()*.6,cells:0});
  put(g,k,'hq',c);const mine=inner.filter(i=>own[i]===k);const tn=[c];
  for(let n=0;n<4;n++){let b=-1,bi=-1;for(let z=0;z<50;z++){const i=mine[R()*mine.length|0];const m=Math.min(...tn.map(t=>d2(t,i)));if(m>b){b=m;bi=i}}if(b>12){tn.push(bi);put(g,k,'town',bi)}}
  for(const[t,n]of[['power',1],['factory',1],['gun',k?2:1]])for(let z=0;z<n;z++){const i=spot(g,k,c,4);if(i>=0)put(g,k,t,i)}});
 g.goal=cnt===2?.8:.65;count(g);g.share=g.nat[0].cells/g.total;return g}
function nb(i){const x=i%W,r=[];if(x)r.push(i-1);if(x<W-1)r.push(i+1);if(i>=W)r.push(i-W);if(i<W*(H-1))r.push(i+W);return r}
function rnd(g){g.rs=g.rs+0x6D2B79F5|0;let t=Math.imul(g.rs^g.rs>>>15,1|g.rs);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const cx=i=>i%W+.5,cy=i=>(i/W|0)+.5;
const near=(g,x,y,r,f)=>{let b=null,m=r*r;for(const o of g.b){const d=(cx(o.i)-x)**2+(cy(o.i)-y)**2;if(d<=m&&(!f||f(o))){m=d;b=o}}return b};
const free=(g,o,i)=>g.own[i]===o&&!near(g,cx(i),cy(i),1.9);
function spot(g,o,c,r){for(let z=0;z<40;z++){const x=(c%W)+Math.round((rnd(g)*2-1)*r),y=(c/W|0)+Math.round((rnd(g)*2-1)*r);if(x<1||y<1||x>W-2||y>H-2)continue;if(free(g,o,y*W+x))return y*W+x}return-1}
function put(g,o,t,i){const b={id:g.id++,o,t,i,hp:BT[t].hp,cd:0,seen:o===0||t==='hq'||t==='town'?1:0};if(t==='pad')b.ch=2;g.b.push(b);return b}
const cost=(g,o,t)=>{let n=0;for(const b of g.b)if(b.o===o&&b.t===t)n++;return Math.round(BT[t].c*Math.pow(1.13,n)*(o?1:1-.04*(g.up.build||0))/5)*5};
const wcost=(g,o,w)=>Math.max(5,Math.round(WT[w].c*(o?1:1-.05*(g.up.cheap||0))));
const say=(g,...a)=>g.ev.push({t:'msg',a});
function build(g,o,t,i){const c=cost(g,o,t),n=g.nat[o];if(n.money<c)return'money';if(!free(g,o,i))return'place';n.money-=c;if(!o)g.st.built++;g.ev.push({t:'put',x:cx(i),y:cy(i),o});return put(g,o,t,i)}
function launch(g,o,w,x,y,n=1){const N=g.nat[o],D=WT[w];let k=0,why='pad';const bid=near(g,x,y,1.5,b=>b.o!==o)?.id||0;
 for(;k<n;k++){const c=wcost(g,o,w);if(N.money<c){why='money';break}
  let p=null,m=1e9;for(const b of g.b)if(b.o===o&&b.t==='pad'&&b.ch>=D.ch){const d=(cx(b.i)-x)**2+(cy(b.i)-y)**2;if(d<m){m=d;p=b}}
  if(!p)break;p.ch-=D.ch;N.money-=c;const s=k-(n-1)/2;
  g.air.push({id:g.id++,w,o,x:cx(p.i),y:cy(p.i),x0:cx(p.i),y0:cy(p.i),tx:x+(k?rnd(g)-.5:0),ty:y+(k?rnd(g)-.5:0),bid,wob:s*1.1+(rnd(g)-.5),dl:k*.35,a:Math.atan2(y-cy(p.i),x-cx(p.i)),age:0});
  if(!o){g.st.launched++;if(w==='recon')g.st.recon++}}
 return k||why}
function declare(g,a,b){if(a===b||g.nat[a].war[b])return;g.nat[a].war[b]=g.nat[b].war[a]=1;g.nat[a].ally[b]=g.nat[b].ally[a]=0;rel(g,a,b,-60);say(g,'war',a,b)}
function peace(g,a,b){for(const[x,y]of[[a,b],[b,a]]){const n=g.nat[x];n.war[y]=0;n.truce[y]=g.t+100;if(n.att===y)n.att=-1}g.air=g.air.filter(u=>!(u.o===a&&tgt(g,u)===b||u.o===b&&tgt(g,u)===a));rel(g,a,b,25);say(g,'peace',a,b)}
const tgt=(g,u)=>g.own[(u.ty|0)*W+(u.tx|0)];
function rel(g,a,b,d){const f=(x,y)=>g.nat[x].rel[y]=Math.max(-100,Math.min(100,g.nat[x].rel[y]+d));f(a,b);f(b,a)}
function power(g,o){const n=g.nat[o];return n.troops+n.cells*.06}
function askPeace(g,a,b){const r=power(g,a)/Math.max(1,power(g,b)),p=.12+(r-.8)*.5+g.nat[b].rel[a]/250+.25;if(rnd(g)<p){peace(g,a,b);return 1}rel(g,a,b,2);return 0}
function askAlly(g,a,b){if(g.nat[b].rel[a]<45||g.nat[a].war[b])return 0;g.nat[a].ally[b]=g.nat[b].ally[a]=1;say(g,'ally',a,b);return 1}
function gift(g,a,b,c){if(g.nat[a].money<c)return 0;g.nat[a].money-=c;g.nat[b].money+=c;rel(g,a,b,c/9);return 1}
function count(g){for(const n of g.nat)n.cells=0;for(let i=0;i<W*H;i++)if(g.own[i]<ISLE)g.nat[g.own[i]].cells++}
function take(g,i,o){const was=g.own[i];g.own[i]=o;g.ev.push({t:'own',i});if(!o)g.st.taken++;
 for(const b of g.b.filter(b=>b.i===i)){if(b.t==='hq'){fall(g,was,o);return}if(b.t==='town'){b.o=o;b.seen=1;say(g,'town',o,was)}else kill(g,b)}}
function fall(g,a,o){const n=g.nat[a];n.alive=0;for(let i=0;i<W*H;i++)if(g.own[i]===a)g.own[i]=o;for(const b of g.b)if(b.o===a){b.o=o;if(!o)b.seen=1;if(b.t==='hq')b.t='town',b.hp=300}
 g.air=g.air.filter(u=>u.o!==a);for(const m of g.nat){if(m.att===a)m.att=-1;m.war[a]=n.war[m.i]=0;m.ally[a]=0}g.nat[o].money+=250;g.ev.push({t:'all'});say(g,'fall',a,o)}
function kill(g,b){g.b=g.b.filter(x=>x!==b);g.ev.push({t:'boom',x:cx(b.i),y:cy(b.i),r:2.2,big:1})}
function hit(g,u){const D=WT[u.w];if(!D.d)return;const k=u.o?1:1+.08*(g.up.dmg||0);g.ev.push({t:'boom',x:u.x,y:u.y,r:D.r,o:u.o});
 for(const b of g.b.slice()){if(b.o===u.o||!g.nat[u.o].war[b.o])continue;const d=Math.hypot(cx(b.i)-u.x,cy(b.i)-u.y);if(d>D.r+.4)continue;
  b.hp-=D.d*k*(d<.8?1:.5);if(!u.o)g.st.hits++;if(b.hp<=0){if(b.t==='hq'||b.t==='town'){b.hp=1;b.off=g.t+25}else{kill(g,b);if(!u.o){const r=Math.round(BT[b.t].c*.35);g.nat[0].money+=r;g.st.kills++;g.ev.push({t:'gain',x:cx(b.i),y:cy(b.i),n:r})}}}}
 const i=(u.y|0)*W+(u.x|0),o=g.own[i];if(o<ISLE&&o!==u.o&&g.nat[u.o].war[o])g.nat[o].troops=Math.max(0,g.nat[o].troops-D.d*.05*k)}
const down=(g,u)=>{g.air=g.air.filter(x=>x!==u);g.ev.push({t:'down',x:u.x,y:u.y,o:u.o})};
function intercept(g,u){const n=g.nat[0];if(n.money<20||u.lock)return 0;const b=near(g,u.x,u.y,14,b=>b.o===0);if(!b)return 0;n.money-=20;u.lock=1;g.shots.push({x:cx(b.i),y:cy(b.i),u:u.id,p:u.w==='ball'?.5:1,sp:15,o:0,tap:1});return 1}
function step(g,dt,bot){
 if(g.over)return;g.t+=dt;const s0=Math.floor(g.t)!==Math.floor(g.t-dt);
 // economy
 const S=g.nat.map(()=>({p:0,n:0,inc:0,cap:20,tr:.25}));
 for(const b of g.b){const D=BT[b.t],s=S[b.o],on=!(b.off>g.t);if(b.hp<D.hp)b.hp=Math.min(D.hp,b.hp+dt*1.2);if(D.pw>0&&on)s.p+=D.pw;else if(D.pw<0)s.n-=D.pw;if(D.inc&&on)s.inc+=D.inc;if(b.t==='town'||b.t==='hq'){s.cap+=22;s.tr+=.16}if(b.t==='camp'){s.cap+=45;s.tr+=.75}}
 const hard=Math.min(1.35,.66+g.level*.034);
 for(const n of g.nat)if(n.alive){const s=S[n.i];n.pw=s.n?Math.min(1,s.p/s.n):1;n.p=s.p;n.u=s.n;const k=n.i?hard:1+.06*(g.up.eco||0);n.inc=s.inc*(.35+.65*n.pw)*k;n.money+=n.inc*dt;n.capT=s.cap*(n.i?1:1+.07*(g.up.army||0));if(n.troops<n.capT)n.troops=Math.min(n.capT,n.troops+s.tr*(n.i?hard:1+.07*(g.up.army||0))*dt)}
 // sites and air defence
 for(const b of g.b){const n=g.nat[b.o],P=.3+.7*n.pw;if(b.t==='pad'){b.ch=Math.min(4,b.ch+dt*.24*P*(b.o?1:1+.08*(g.up.pad||0)));continue}
  if(b.t!=='gun'&&b.t!=='sam')continue;b.cd-=dt*(b.t==='sam'?P:1);if(b.cd>0)continue;
  const x=cx(b.i),y=cy(b.i);let u=null,m=BT[b.t].r**2;for(const a of g.air)if(a.dl<=0&&n.war[a.o]&&!(b.t==='sam'&&a.lock)&&WT[a.w][b.t==='gun'?'g':'s']>0){const d=(a.x-x)**2+(a.y-y)**2;if(d<m){m=d;u=a}}
  if(!u)continue;const rd=near(g,x,y,9,q=>q.t==='radar'&&q.o===b.o)?1.35:1,ek=(b.o?1:1+.07*(g.up.aa||0))*rd;
  if(b.t==='gun'){b.cd=.75;g.ev.push({t:'gun',x,y,x2:u.x,y2:u.y});if(rnd(g)<WT[u.w].g*ek)down(g,u)}
  else{b.cd=3.6;u.lock=1;g.shots.push({x,y,u:u.id,p:WT[u.w].s*ek,sp:13,o:b.o});g.ev.push({t:'sam',x,y})}}
 for(const s of g.shots){const u=g.air.find(a=>a.id===s.u);if(!u){s.x=-1;continue}const d=Math.hypot(u.x-s.x,u.y-s.y),m=s.sp*dt;if(d<=m+.2){if(rnd(g)<s.p){down(g,u);if(s.tap){g.nat[0].money+=35;g.ev.push({t:'gain',x:u.x,y:u.y,n:35})}}else u.lock=0;s.x=-1}else{s.x+=(u.x-s.x)/d*m;s.y+=(u.y-s.y)/d*m}}
 g.shots=g.shots.filter(s=>s.x>=0);
 // drones
 for(const u of g.air.slice()){if(u.dl>0){u.dl-=dt;continue}const D=WT[u.w];u.age+=dt;const L=Math.hypot(u.tx-u.x0,u.ty-u.y0)||1,d=Math.hypot(u.tx-u.x,u.ty-u.y),m=D.sp*dt;
  if(d<=m+.05){u.x=u.tx;u.y=u.ty;if(u.w==='recon')see(g,u,5);else hit(g,u);g.air=g.air.filter(x=>x!==u);continue}
  const p=1-d/L,nx=-(u.ty-u.y0)/L,ny=(u.tx-u.x0)/L,bend=u.w==='ball'?0:u.wob*Math.max(0,Math.cos(p*Math.PI))*D.sp*.25,vx=(u.tx-u.x)/d*D.sp+nx*bend,vy=(u.ty-u.y)/d*D.sp+ny*bend;u.x+=vx*dt;u.y+=vy*dt;u.a=Math.atan2(vy,vx);if(u.w==='recon')see(g,u,3.5)}
 // front
 if((g.ft=(g.ft||0)+dt)>=.25){front(g,g.ft);g.ft=0}
 if(s0){count(g);for(const n of g.nat)if(n.alive&&(n.i||bot))ai(g,n,hard);
  for(const b of g.b)if(!b.seen&&near(g,cx(b.i),cy(b.i),3.5,q=>q.o===0))b.seen=1;
  const P=g.nat[0];g.share=P.cells/g.total;if(!P.alive)g.over=-1;else if(g.share>=g.goal||g.nat.every(n=>!n.i||!n.alive||P.ally[n.i]))g.over=1}}
function see(g,u,r){if(u.o)return;for(const b of g.b)if(!b.seen&&Math.hypot(cx(b.i)-u.x,cy(b.i)-u.y)<r){b.seen=1;g.ev.push({t:'spot',x:cx(b.i),y:cy(b.i)})}}
function front(g,dt){for(const n of g.nat){const e=g.nat[n.att];if(!n.alive||!e)continue;if(!e.alive||!n.war[n.att]){n.att=-1;continue}if(n.troops<8){n.att=-1;if(!n.i)say(g,'tired');continue}
  n.acc=(n.acc||0)+dt*5*Math.pow(n.troops/(n.troops+e.troops+5),1.6)*(.5+Math.min(1.5,n.troops/80));if(n.acc<1)continue;
  const F=[];for(let i=0;i<W*H;i++)if(g.own[i]===n.att){let k=0;for(const j of nb(i))if(g.own[j]===n.i)k++;if(k)F.push([i,k])}
  if(!F.length){n.acc=0;if(!n.i){n.att=-1;say(g,'noborder')}continue}
  const c=n.foc>=0&&g.own[n.foc]===n.att?n.foc:e.cap;
  while(n.acc>=1&&n.troops>6){n.acc--;let b=null,m=1e9;for(let z=0;z<9;z++){const f=F[rnd(g)*F.length|0],d=Math.hypot(cx(f[0])-cx(c),cy(f[0])-cy(c))-f[1]*3.2;if(d<m&&g.own[f[0]]===n.att){m=d;b=f}}
   if(!b)break;const bk=near(g,cx(b[0]),cy(b[0]),4,q=>q.o===e.i&&q.t==='bunker');n.troops-=bk?.95:.42;e.troops=Math.max(0,e.troops-.3);if(bk&&rnd(g)<.55)continue;
   g.ev.push({t:'fight',x:cx(b[0]),y:cy(b[0])});take(g,b[0],n.i);if(!e.alive)break}}}
function ai(g,n,hard){const mine=g.b.filter(b=>b.o===n.i),c=t=>mine.filter(b=>b.t===t).length,foes=g.nat.filter(e=>e.alive&&n.war[e.i]);
 for(const e of g.nat)if(e!==n&&e.alive){if(n.rel[e.i]<0&&!n.war[e.i])n.rel[e.i]+=.15;
  if(!n.war[e.i]&&!n.ally[e.i]&&g.t>n.truce[e.i]&&g.t>50+20/g.level&&n.rel[e.i]<30&&foes.length<1&&rnd(g)<.012*n.agg*(1+g.level*.06)&&border(g,n.i,e.i))declare(g,n.i,e.i);
  if(n.ally[e.i])for(const z of g.nat)if(z.alive&&e.war[z.i]&&!n.war[z.i]&&!n.ally[z.i]&&z!==n&&rnd(g)<.05)declare(g,n.i,z.i);
  if(n.war[e.i]&&e.i&&n.i&&rnd(g)<.004)peace(g,n.i,e.i)}
 // what to build
 let t=null;if(n.p-n.u<3&&c('power')<9)t='power';else{const o=[['factory',3+g.t/70],['gun',2+g.t/55],['pad',1+g.t/110],['camp',1+g.t/130],['sam',g.level>1?g.t/120-.3:0],['radar',g.level>2?g.t/260-.3:0],['bunker',g.t/150]];let m=.99;for(const[k,w]of o){if(w<=0)continue;const r=c(k)/w;if(r<m){m=r;t=k}}}
 if(t&&n.money>=cost(g,n.i,t)+(foes.length?60:0)){const d=t==='gun'||t==='sam'||t==='bunker'?mine[rnd(g)*mine.length|0].i:n.cap,i=spot(g,n.i,g.own[d]===n.i?d:mine[0].i,t==='gun'||t==='sam'?4:9);if(i>=0)build(g,n.i,t,i)}
 if(!foes.length){n.att=-1;return}
 const e=foes.reduce((a,b)=>power(g,a.i)<power(g,b.i)?a:b);
 if(n.att<0){if(n.troops>e.troops*(1.25-.25*n.agg)+12&&g.t>70)n.att=e.i}else if(n.troops<g.nat[n.att].troops*.45)n.att=-1;
 if(g.t>n.next&&c('pad')){const T=foes[rnd(g)*foes.length|0],v={pad:3,factory:3,power:3,camp:2,sam:2,gun:1,radar:2,bunker:1},L=g.b.filter(b=>b.o===T.i&&v[b.t]);if(L.length){let b=L[0],m=0;for(const q of L){const s=v[q.t]*rnd(g);if(s>m){m=s;b=q}}
   const ok=Object.keys(WT).filter(w=>w!=='recon'&&(WT[w].lv||1)<=g.level+1),r=rnd(g),w=ok.includes('ball')&&r>.9?'ball':ok.includes('cruise')&&r>.75?'cruise':ok.includes('jet')&&r>.5?'jet':'strike';
   if(w==='strike'&&g.level>2)launch(g,n.i,'decoy',cx(b.i),cy(b.i),1);launch(g,n.i,w,cx(b.i),cy(b.i),1+(rnd(g)*(2+Math.min(4,g.level*.5))|0))}n.next=g.t+(13+rnd(g)*14)/hard}}
function border(g,a,b){for(let i=0;i<W*H;i++)if(g.own[i]===a)for(const j of nb(i))if(g.own[j]===b)return 1;return 0}
function pack(g){return JSON.stringify({...g,own:btoa(String.fromCharCode(...g.own)),ev:[]})}
function unpack(s){const g=JSON.parse(s);g.own=Uint8Array.from(atob(g.own),c=>c.charCodeAt(0));return g}
if(typeof module!=='undefined')module.exports={W,H,BT,WT,newGame,step,launch,build,declare,askPeace,askAlly,gift,intercept,pack,unpack,near,cx,cy};
