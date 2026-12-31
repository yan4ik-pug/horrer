// ===== recorded voices: 0 the speaker of the match, 1 a soldier of the government side, 2 a militant =====
// one file for each voice, the lines lie in it one after another; without the files (inside Claude) the phone's own voice speaks as before
const VOT=__VOT__,VO={B:[],q:0,n:0,tm:[-9,-9],me:-9};
const VOA={'перемога!':'win','поразка':'lose','заряд закладено':'planted','ворог заклав заряд!':'eplant','союзник розміновує!':'adef','вони знешкоджують заряд!':'edef','в голову!':'head','ножем!':'knife','подвійне вбивство':'k2','потрійне вбивство':'k3','нестримний':'k4','легенда':'k5','ейс!':'ace','залишився один':'','голос увімкнено':'on'};
function voLoad(){if(VO.l||!SITE||!AC)return;VO.l=1;for(const i in VOT)fetch('snd/v'+i+'.mp3?v=__VOV__').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>new Promise((y,n)=>AC.decodeAudioData(a,y,n))).then(b=>{VO.B[i]=b}).catch(()=>{setTimeout(()=>{VO.l=0},20000)})}
// i the voice, k the line; pos a place in the world, none = over the radio or from the speaker
function voPlay(i,k,vol,pos,rate=1,radio=0){voLoad();const b=VO.B[i],t=b&&VOT[i][k];if(!t||!AC||!SET.vol)return 0;let v=vol,pan=0,lp=0;if(pos){const a=sbAt(pos,vol,11,46);v=a.v;pan=a.pan;lp=a.lp}if(v<.01)return 0;
 const s=AC.createBufferSource(),g=AC.createGain();s.buffer=b;s.playbackRate.value=rate;g.gain.value=v;let n=s;const F=(ty,f,q)=>{const x=AC.createBiquadFilter();x.type=ty;x.frequency.value=f;x.Q.value=q;n.connect(x);n=x};
 if(radio){F('highpass',480,.8);F('lowpass',2700,1.1)}else if(lp&&lp<14000)F('lowpass',lp,.5);n.connect(g);n=g;if(pan&&AC.createStereoPanner){const p=AC.createStereoPanner();p.pan.value=pan;g.connect(p);n=p}n.connect(mixOut());
 s.onended=()=>n.disconnect();s.start(0,Math.max(0,t[0]-.03),t[1]+.08);return t[1]/rate}
// the speaker: the newest word is the important one
function voSay(k){const i=0;if(!VO.B[0]||!VOT[0]||!VOT[0][k])return 0;return voPlay(0,k,.85)||1}
// a fighter shouts: every one not too often, one voice of a team at a time; far friends are heard over the radio
const VOC={see:['see','see2','contact'],rel:['rel','rel2'],kill:['kill','kill2'],go:['go','go2']};
function voShout(b,k,p=1,gap=1.5){if(!SET.voice||!AC||state!=='play'||!b||b.isP||!b.on||!b.alive||Math.random()>p)return;const t=performance.now()/1000,m=b.team?1:0;if(t<VO.tm[m]||t<(b.voT||0))return;
 const L=VOC[k]||[k],q=L[Math.random()*L.length|0],s=b.team?1-SIDE:SIDE,c=ep(b),d=Math.hypot(c.x-P.x,c.z-P.z),r=b.vor||(b.vor=.93+Math.random()*.15);if(b.team&&d>42)return;
 const far=!b.team&&d>20,l=voPlay(s?2:1,q,far?.3:.95,far?null:c,r,far);if(l){VO.tm[m]=t+l+gap;b.voT=t+5}}
function voNear(p,team,R=16){let o=null,e=R;for(const b of bots)if(b.on&&b.alive&&b.team===team){const q=b.g.position,d=Math.hypot(q.x-p.x,q.z-p.z);if(d<e){e=d;o=b}}return o}
function voKill(v,k,head){if(k&&!k.isP&&k!==v&&k.team!==v.team)voShout(k,'kill',.5);else if(k&&k.isP)setTimeout(()=>voShout(voNear(P,0,30),head?'nice':'kill',head?.6:.25),700);if(!v.isP){const o=voNear(v.g.position,v.team,22);if(o&&o!==v)setTimeout(()=>voShout(o,'dead',.45),900)}}
function voGo(){if(SET.voice){const n=score[0]+score[1],w=MTW[gm];if(!n)voSay('start');else if(mode==1&&w>1&&score[0]==w-1&&score[1]==w-1)voSay('final')}
 voShout(voNear(P,0,40),'go',.9);const e=bots.filter(b=>b.on&&b.team);setTimeout(()=>voShout(e[Math.random()*e.length|0],'go',.5),1200)}
// what the speaker notices by himself: the last ten seconds, the player left alone
const VOK={t:0,a:0,x:0};
function voTick(dt){VOK.t-=dt;if(VOK.t>0)return;VOK.t=.3;if(state==='play')voLoad();if(state!=='play'||mode!=1||freezeT>0){VOK.a=0;VOK.x=0;return}let n=0,e=0;for(const b of bots)if(b.on&&b.alive)b.team?e++:n++;const say1=k=>{if(SET.voice)voSay(k)};
 if(P.alive&&!n&&VOK.a>0&&e>1)setTimeout(()=>{if(state==='play'&&P.alive)say1('last')},900);VOK.a=n;if(!bomb&&roundT<10.4&&roundT>8&&!VOK.x){VOK.x=1;say1('ten')}}
