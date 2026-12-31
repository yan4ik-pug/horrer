# sound of the place: echo under a roof and in the open, far shots, which side it comes from
sub("function sbDsp(sr){","""// echo: two rooms that never change, only how much goes into them does. RVB.i under a roof, RVB.o in the open
const RVB={i:null,o:null,gi:0,go:0,in:0,sz:20,k:0,D:new Float32Array(8).fill(20)},RVW={boom:.9,fbang:.8,body:.35,flesh:.2,stSand:.3,stHard:.55,stGrass:.2,stMetal:.7,land:.5,doorW:.5,doorM:.7,dshutW:.7,dshutM:.9,gate:.8,dshutG:.9,wbrk:.6,wfal:.6,mbrk:.8,mfal:.8,glas:.7,clank:.6,case:.35,metal:.5,stone:.4,wood:.4,ric:.5,bolt:.25,magIn:.25,magOut:.25,pump:.25,pin:.2,swing:.12,plop:.4,fbg:.8};
function rvIR(out){const sr=AC.sampleRate,L=out?1.7:.62,n=Math.round(L*sr),b=AC.createBuffer(2,n,sr),E=[];if(out)for(let i=0;i<9;i++)E.push([.07+i*.055+Math.random()*.05,(.95-i*.08)*(.6+Math.random()*.4),Math.random()]);else for(let i=0;i<10;i++)E.push([.004+i*.0055+Math.random()*.005,.9-i*.06,Math.random()]);
 for(let c=0;c<2;c++){const d=b.getChannelData(c);let y=0,z=0,h=0;const dc=out?.42:.17,at=out?.11:.012;for(let i=0;i<n;i++){const t=i/sr;d[i]=(Math.random()*2-1)*Math.exp(-t/dc)*Math.min(1,t/at)*(out?.34:.55)}
  for(const [t,a,s] of E){const w=c?s:1-s,m=Math.round((out?.012:.0016)*sr),o=Math.round(t*sr);for(let i=0;i<m*3&&o+i<n;i++)d[o+i]+=(Math.random()*2-1)*Math.exp(-i/m)*a*(.45+.55*w)*(out?1.5:1.7)}
  for(let i=0;i<n;i++){const t=i/sr,k=1-Math.exp(-6.28319*(out?500+2600*Math.exp(-t/.3):900+6200*Math.exp(-t/.12))/sr);y+=k*(d[i]-y);z+=k*(y-z);h+=.012*(z-h);d[i]=(z-h)*Math.min(1,(n-i)/(sr*.05))}}return b}
function rvInit(m){for(const k of ['i','o']){const c=AC.createConvolver(),g=AC.createGain();c.buffer=rvIR(k=='o');g.gain.value=k=='o'?.5:0;c.connect(g);g.connect(m);RVB[k]=c;RVB['g'+k]=g}}
// q how much of the sound goes there; nothing at all on the lowest graphics
function rvSend(n,q){if(!RVB.i||SET.q===0||q<.012)return;const g=AC.createGain();g.gain.value=q;n.connect(g);if(RVB.in>.04)g.connect(RVB.i);if(RVB.in<.96)g.connect(RVB.o)}
// one look around at a time: is there a roof, how near are the walls
function rvTick(dt){if(!RVB.i||!BM.m||(RVB.t=(RVB.t||0)-dt)>0)return;RVB.t=.06;const k=RVB.k=(RVB.k+1)%10,x=P.x,z=P.z,y=P.y+1.7;if(k<8){const a=k*.7854,d=v2ray(x,y,z,Math.cos(a),0,Math.sin(a),40);RVB.D[k]=d<0?40:d;return}
 if(k==8){let c=0;for(const [u,w] of [[0,0],[1.6,0],[-1.6,0],[0,1.6],[0,-1.6]]){const h=v2ceil(x+u,z+w,.1,y);if(h-y<9)c++}RVB.c=c/5;return}
 let s=0;for(const d of RVB.D)s+=d;s/=8;RVB.sz=s;const I=Math.min(1,RVB.c*1.25)*(s>26?.45:1);RVB.in+=(I-RVB.in)*.6;const t=AC.currentTime,small=Math.max(0,Math.min(1,(16-s)/12));RVB.gi.gain.setTargetAtTime(RVB.in*(.62+.3*small),t,.12);RVB.go.gain.setTargetAtTime((1-RVB.in)*(.42+.3*small),t,.12)}
// two ears: the far one hears later, quieter and duller
function earOut(g,pan,b=0){const m=mixOut();if(Math.abs(pan)<.05||!AC.createChannelMerger){g.connect(m);return g}const a=Math.min(1,Math.abs(pan)),M=AC.createChannelMerger(2),N=AC.createGain(),F=AC.createGain(),D=AC.createDelay(.01),f=AC.createBiquadFilter(),L=pan<0;N.gain.value=1+.22*a;F.gain.value=1-.62*a;D.delayTime.value=.00066*a;f.type='lowpass';f.Q.value=.4;f.frequency.value=17000-14600*a;g.connect(N);g.connect(D);D.connect(f);f.connect(F);N.connect(M,0,L?0:1);F.connect(M,0,L?1:0);M.connect(m);return g}
function sbDsp(sr){""")
sub("MIXN.connect(MIXG);MIXG.connect(AC.destination)}return MIXN}","MIXN.connect(MIXG);MIXG.connect(AC.destination);try{rvInit(MIXN)}catch(e){RVB.i=null}}return MIXN}")
# far shots: no crack, only the thump and its roll over the roofs
sub(" J.plop=()=>"," const far=(f,L,a)=>{const o=buf(L);mix(o,norm(env(bq(bq(noise(.5),'l',f*3.2,.7),'h',70),.003,.05)),0,1);mix(o,sweep(.35,f*.8,f*.3,.05,.07),0,.8);const T=noise(L);lpTail(T,f*5,f*1.1,L*.22);env(T,.03,L*.24);norm(bq(T,'h',90,.6));mix(o,T,.01,a);for(let i=0;i<4;i++)mix(o,norm(env(bq(noise(.25),'l',f*(2.4-i*.35),.7),.008,.04)),.13+i*.12+R()*.07,.42/(1+i*.7));const F=N(.08);for(let i=0;i<F;i++)o[o.length-1-i]*=i/F;return norm(o,.95)};J.farS=()=>far(260,1,.4);J.farR=()=>far(170,1.5,.5);J.farB=()=>far(105,2.1,.6);\n J.plop=()=>")
sub("SBL={wind:1,","SBL={farS:1,farR:1,farB:1,wind:1,")
sub("plop:2,doorW:2","plop:2,farS:2,farR:3,farB:2,doorW:2")
# behind the back duller
sub("if(dx*e[8]+dz*e[10]>0){lp*=.72;v*=.9}","{const bk=(dx*e[8]+dz*e[10])/d;if(bk>0){lp=Math.min(lp*(1-.35*bk),17000-11500*bk);v*=1-.14*bk}}")
sub("*Math.min(1,d/3)*.8}}","*Math.min(1,d/3)}}")
sub(" if(pan&&AC.createStereoPanner){const p=AC.createStereoPanner();p.pan.value=pan;g.connect(p);p.connect(mixOut())}else g.connect(mixOut());\n VON++"," earOut(g,pan);{const q=RVW[k]!=null?RVW[k]:GSB[k]?k=='sil'?.3:1:0;if(q)rvSend(g,q*(pos?.75:.5)*Math.min(1,v*2.5+.2))}\n VON++")
sub("if(pan&&AC.createStereoPanner){const p=AC.createStereoPanner();p.pan.value=pan;g.connect(p);n=p}n.connect(mixOut());\n s.onended=()=>n.disconnect()","earOut(g,pan);if(pos)rvSend(g,.4);\n s.onended=()=>g.disconnect()")
sub("RJ=(a=.03)=>","GSB=Object.fromEntries([...Object.values(GSK),'sil','farS','farR','farB'].map(k=>[k,1])),RJ=(a=.03)=>")
sub(":sbPlay(k,pos,1.15*vol,RJ(.045),0,15,170);return}",":gunFar(k,o,pos,vol);return}")
sub("function gunSnd(","""// near: the shot itself; from 30 to 85 metres it turns into a far thump
function gunFar(k,o,pos,vol){const e=cam.matrixWorld.elements,d=Math.hypot(pos.x-e[12],pos.z-e[14]),t=Math.max(0,Math.min(1,(d-30)/55)),f=t*t*(3-2*t);if(f<.97)sbPlay(k,pos,1.15*vol*Math.sqrt(1-f),RJ(.045),0,15,170);if(f>.03){const y=o&&o.t;sbPlay(y=='pistol'||y=='smg'?'farS':y=='sniper'||y=='shotgun'?'farB':'farR',pos,1.7*vol*Math.sqrt(f),RJ(.07),0,17,230)}}
function gunSnd(""")
sub("function ambTick(dt){DUCK=","function ambTick(dt){if(AC&&(state==='play'||state==='end'))rvTick(dt);DUCK=")
