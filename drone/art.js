// Pictures, the map, sounds
'use strict';
const COL=['#35c9b4','#e5484d','#e8b23a','#a77bf0','#6fbf4a','#f0803c'];
const mk=(w,h=w)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
// real pictures: models rendered by store/ (credits in credits.html), photo textures, filmed-looking explosions
const IMG={},FILES={build:'img/build.webp',air:'img/air.webp',boom1:'img/boom1.webp',boom2:'img/boom2.webp',grass:'img/grass.jpg',rock:'img/rock.jpg',sand:'img/sand.jpg',field:'img/field.jpg'},SND={boom1:'snd/boom1.mp3',boom2:'snd/boom2.mp3',boom3:'snd/boom3.mp3',down:'snd/down.mp3',gun:'snd/gun.mp3',sam:'snd/sam.mp3'};
const BX=['hq','town','factory','power','pad','gun','sam','radar','camp','bunker'],AX=['recon','decoy','strike','jet','cruise','ball'],BS={hq:50,town:50,factory:40,power:42,pad:36,gun:27,sam:34,radar:36,camp:34,bunker:32},AS={recon:31,decoy:22,strike:25,jet:28,cruise:31,ball:30};
let airSh;
const pics=tick=>{let n=0;const L=Object.entries(FILES);return Promise.all(L.map(([k,u])=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{IMG[k]=i;tick(++n/L.length);ok()};i.onerror=()=>no(new Error(u));i.src=u}))).then(()=>{airSh=mk(IMG.air.width,IMG.air.height);const x=airSh.getContext('2d');x.drawImage(IMG.air,0,0);x.globalCompositeOperation='source-in';x.fillStyle='#000';x.fillRect(0,0,airSh.width,airSh.height)})};
const drawB=(c,t,x,y,s)=>{const i=BX.indexOf(t);c.drawImage(IMG.build,i%5*256,(i/5|0)*256,256,256,x-s/2,y-s/2,s,s)};
const drawA=(c,t,a,x,y,s,img)=>{const f=((Math.round(a/(Math.PI*2)*32)%32)+32)%32;c.drawImage(img||IMG.air,f*112,AX.indexOf(t)*112,112,112,x-s/2,y-s/2,s,s)};
const url=n=>url.c[n]??=(()=>{const c=mk(96),x=c.getContext('2d');if(BX.includes(n))drawB(x,n,48,48,104);else drawA(x,n,-Math.PI/4,48,48,100);return c.toDataURL()})();url.c={};
// puffs of smoke and the clouds
const puff=(dark=>{const c=mk(64),x=c.getContext('2d'),R=rng(dark+5);for(let i=0;i<26;i++){const a=R()*6.3,d=R()*15,r=7+R()*11,q=x.createRadialGradient(32+Math.cos(a)*d,32+Math.sin(a)*d,0,32+Math.cos(a)*d,32+Math.sin(a)*d,r);const v=dark+R()*34|0;q.addColorStop(0,`rgba(${v},${v},${v},.3)`);q.addColorStop(1,`rgba(${v},${v},${v},0)`);x.fillStyle=q;x.fillRect(0,0,64,64)}return c});
const PUFF=[puff(34),puff(205)];
function clouds(){const w=384,h=240,c=mk(w,h),x=c.getContext('2d'),D=x.createImageData(w,h),n=noise(31);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const v=n(i/46,j/38,5),e=Math.min(1,Math.min(i,j,w-i,h-j)/40);const a=Math.max(0,v-.53)*4.2*e,k=(j*w+i)*4;D.data[k]=D.data[k+1]=D.data[k+2]=255;D.data[k+3]=Math.min(210,a*255)}x.putImageData(D,0,0);return c}
// ---- the map: two picture pixels for each unit of the world
const PX=12,MW=W*PX,MH=H*PX,SS=2,GW=MW*SS,GH=MH*SS;
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));
const texel=k=>texel.c[k]??=(()=>{const c=mk(512),x=c.getContext('2d');x.drawImage(IMG[k],0,0,512,512);return x.getImageData(0,0,512,512).data})();texel.c={};
// crowns of trees from above: height and light of one repeated piece
const crowns=()=>crowns.c??=(()=>{const n=256,o=new Float32Array(n*n).fill(.34),z=new Float32Array(n*n),R=rng(9);for(let i=0;i<1500;i++){const x=R()*n,y=R()*n,r=3.5+R()*4,t=.78+R()*.4,H=R()*3;for(let j=-8;j<=8;j++)for(let k=-8;k<=8;k++){const d=Math.hypot(k,j)/r;if(d>1)continue;const h=H+Math.sqrt(1-d*d)*r,q=(((y+j|0)+n)%n)*n+((x+k|0)+n)%n;if(h>z[q]){z[q]=h;o[q]=t*(.62+.5*(-k-j)/r*.6+.22*Math.sqrt(1-d*d)+R()*.1)}}}return o})();
function paintMap(g){const T=terrain(g.seed),c=mk(GW,GH),x=c.getContext('2d',{willReadFrequently:false}),D=x.createImageData(GW,GH),p=D.data,idx=new Int32Array(GW*GH).fill(-1),J=noise(g.seed+5);
 // height, mountains and the bend of the borders on a coarse net, then smooth between
 const Q=6,qw=GW/Q+2|0,qh=GH/Q+2|0,mkf=()=>new Float32Array(qw*qh),Hh=mkf(),Mm=mkf(),Jx=mkf(),Jy=mkf(),F1=mkf(),U=PX*SS;
 for(let j=0,k=0;j<qh;j++)for(let i=0;i<qw;i++,k++){const u=i*Q/U,v=j*Q/U;Hh[k]=T.h(u,v);Mm[k]=T.m(u,v);Jx[k]=(J(u*1.1,v*1.1,3)-.5)*1.8;Jy[k]=(J(u*1.1+50,v*1.1,3)-.5)*1.8;F1[k]=J(u*.16+9,v*.16+4,2)}
 const Lx=mkf(),Ly=mkf();for(let j=1;j<qh-1;j++)for(let i=1;i<qw-1;i++){const k=j*qw+i,f=(a,b)=>((Hh[a]-Hh[b])+(Mm[a]-Mm[b])*1.1)/2;Lx[k]=f(k+1,k-1);Ly[k]=f(k+qw,k-qw)}
 const G=texel('grass'),K=texel('rock'),S=texel('sand'),F=texel('field'),CR=crowns(),cl=(v,a,b)=>{v=(v-a)/(b-a);return v<0?0:v>1?1:v*v*(3-2*v)},fn=noise(g.seed+21);
 for(let j=0;j<GH;j++){const qy=j/Q,y0=qy|0,fy=qy-y0;for(let i=0;i<GW;i++){const qx=i/Q,x0=qx|0,fx=qx-x0,a=y0*qw+x0,w0=(1-fx)*(1-fy),w1=fx*(1-fy),w2=(1-fx)*fy,w3=fx*fy,L=A=>A[a]*w0+A[a+1]*w1+A[a+qw]*w2+A[a+qw+1]*w3;
  const k=j*GW+i,o=k*4,u=i/U,v=j/U,t=((j&511)*512+(i&511))*4,g0=G[t],g1=G[t+1],g2=G[t+2];let h=L(Hh)+(g1-90)*.00013,r,gg,b;
  let ci=Math.max(0,Math.min(H-1,v+L(Jy)|0))*W+Math.max(0,Math.min(W-1,u+L(Jx)|0));if(g.own[ci]===SEA)ci=(v|0)*W+(u|0);const own=g.own[ci]!==SEA;
  if(h>-.02&&own){idx[k]=ci;const m=L(Mm),hx=L(Lx),hy=L(Ly);let li=1-(hx+hy)*6.5;li=li<.55?.55:li>1.5?1.5:li;
   r=g0*.62+14;gg=g1*.78+14;b=g2*.55+22; // the meadow
   const f=L(F1);if(m<.6&&m>.44&&f>.47){ // fields in strips, turned by place
    const an=(f*9|0)*.7,ca=Math.cos(an),sa=Math.sin(an),X=(u*ca+v*sa)/2.2,Y=(v*ca-u*sa)/1.35,xi=Math.floor(X),yi=Math.floor(Y),z=((xi*374761393^yi*668265263)>>>4)%7,e=Math.min(X-xi,1-X+xi,(Y-yi)*.65,(1-Y+yi)*.65),q=(((Y*210&511))*512+((X*270)&511))*4,w=cl(f,.47,.485);
    const C=z<2?[F[q]*1.35+22,F[q+1]*1.2+14,F[q+2]+4]:z<4?[F[q]*.5+132,F[q+1]*.5+112,F[q+2]*.4+48]:z<6?[F[q]*.4+62,F[q+1]*.5+84,F[q+2]*.3+32]:[F[q]*.4+104,F[q+1]*.5+110,F[q+2]*.3+40],d=e<.035?.55:1;r+=(C[0]*d-r)*w;gg+=(C[1]*d-gg)*w;b+=(C[2]*d-b)*w}
   const fo=cl(m,.452,.428)*(h>.03?1:0);if(fo>.02){const q=CR[(j&255)*256+(i&255)],n=fo>.55||q>.8-fo*.5?1:0;if(n){r=44*q+8+g0*.06;gg=68*q+12+g1*.05;b=32*q+10}}
   const ro=cl(m+(g1-90)*.0006,.62,.66)*cl(h,.06,.12);if(ro>0){const q=t;r+=(K[q]*.82+14-r)*ro;gg+=(K[q+1]*.8+16-gg)*ro;b+=(K[q+2]*.85+20-b)*ro;const sn=cl(m+(K[q]-110)*.0011-(hx+hy)*.35,.715,.74);r+=(226-r)*sn;gg+=(232-gg)*sn;b+=(240-b)*sn}
   const sd=cl(h,.034,.014);if(sd>0){r+=(S[t]*1.16-r)*sd;gg+=(S[t+1]*1.1-gg)*sd;b+=(S[t+2]*.98-b)*sd}
   r*=li;gg*=li;b*=li}
  else{if(h>-.004)h=-.004;const d=cl(-h,0,.34),s=cl(-h,0,.075);r=92+(20-92)*s;gg=134+(66-134)*s;b=128+(88-128)*s;r+=(9-r)*d;gg+=(33-gg)*d;b+=(56-b)*d;const wv=(S[t]-148)*.2;r+=wv*.6;gg+=wv*.8;b+=wv;
   const fm=cl(-h,.02,.004)*(.55+.45*Math.sin(h*900+u*3));if(fm>0){r+=(226-r)*fm*.7;gg+=(236-gg)*fm*.7;b+=(234-b)*fm*.7}}
  p[o]=r;p[o+1]=gg;p[o+2]=b;p[o+3]=255}}
 x.putImageData(D,0,0);
 // roads between the cities of one country
 x.lineCap=x.lineJoin='round';for(const[w,k]of[[5,'#2f2c26aa'],[3,'#8f8a7c']])for(const n of g.nat)for(const b of g.b)if(b.t==='town'){const q=near(g,cx(n.cap),cy(n.cap),99,z=>z.o===b.o&&z.t==='hq');if(!q||b.o!==n.i)continue;const A=[cx(q.i),cy(q.i)],B=[cx(b.i),cy(b.i)],N=Math.hypot(A[0]-B[0],A[1]-B[1])*4|0;x.strokeStyle=k;x.lineWidth=w;let on=0;x.beginPath();for(let i=0;i<=N;i++){const t=i/N,e=Math.sin(t*Math.PI)*3.2,X=A[0]+(B[0]-A[0])*t+(J(t*3+b.id,1,2)-.5)*e*2,Y=A[1]+(B[1]-A[1])*t+(J(t*3+b.id,9,2)-.5)*e*2,sea=g.own[(Y|0)*W+(X|0)]===SEA;if(sea){on=0;continue}on?x.lineTo(X*U,Y*U):x.moveTo(X*U,Y*U);on=1}x.stroke()}
 return{c,idx,scorch(X,Y,r){x.globalAlpha=.55;x.drawImage(PUFF[0],(X-r)*SS,(Y-r*.8)*SS,r*2*SS,r*1.6*SS);x.globalAlpha=1}}}
function Tint(g,idx){const c=mk(GW,GH),x=c.getContext('2d'),D=x.createImageData(GW,GH),p=D.data,rgb=COL.map(hex),U=PX*SS,O=k=>{const i=idx[k];return i<0?-1:g.own[i]};
 function area(x0,y0,x1,y1){const E=7;x0=Math.max(E,x0);y0=Math.max(E,y0);x1=Math.min(GW-E-1,x1);y1=Math.min(GH-E-1,y1);for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){const k=j*GW+i,o=O(k),q=k*4;if(o<0||o>=ISLE){p[q+3]=0;continue}
   const t=d=>{const a=O(k-d),b=O(k+d),e=O(k-d*GW),f=O(k+d*GW);return a!==o&&a>=0||b!==o&&b>=0||e!==o&&e>=0||f!==o&&f>=0},C=rgb[o],e=t(1)?3:t(3)?2:t(E)?1:0;p[q]=e===3?12:C[0];p[q+1]=e===3?14:C[1];p[q+2]=e===3?16:C[2];p[q+3]=[46,120,235,210][e]}
  x.putImageData(D,0,0,x0,y0,x1-x0+1,y1-y0+1)}
 area(0,0,GW,GH);return{c,cell:i=>{const a=(i%W)*U,b=(i/W|0)*U;area(a-U,b-U,a+2*U,b+2*U)},all:()=>area(0,0,GW,GH)}}
// ---- sounds
const snd={on:true,ac:null,last:{},buf:{},
 async files(){for(const k in SND)try{const u=SND[k],b=u.startsWith('data:')?Uint8Array.from(atob(u.split(',')[1]),c=>c.charCodeAt(0)).buffer:await(await fetch(u)).arrayBuffer();this.ac.decodeAudioData(b,d=>this.buf[k]=d,()=>{})}catch(e){}},
 file(k,v,r=1){const b=this.buf[k];if(!b)return 0;const a=this.ac,s=a.createBufferSource(),g=a.createGain();s.buffer=b;s.playbackRate.value=r*(.9+Math.random()*.2);g.gain.value=v;s.connect(g).connect(a.destination);s.start();return 1},
 init(){if(!this.ac)try{this.ac=new(window.AudioContext||window.webkitAudioContext)();const n=this.ac.sampleRate;this.nb=this.ac.createBuffer(1,n,n);const d=this.nb.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;this.files()}catch(e){}this.ac?.resume?.()},
 gate(k,ms){const t=performance.now();if(!this.on||!this.ac||document.hidden||t-(this.last[k]||0)<ms)return 0;this.last[k]=t;return 1},
 ns(t,f0,f1,v,q=.7,type='lowpass'){const a=this.ac,s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain(),n=a.currentTime;s.buffer=this.nb;f.type=type;f.Q.value=q;f.frequency.setValueAtTime(f0,n);f.frequency.exponentialRampToValueAtTime(f1,n+t);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+t);s.connect(f).connect(g).connect(a.destination);s.start(n,Math.random()*.3,t)},
 tn(t,f0,f1,v,type='sine',dl=0){const a=this.ac,o=a.createOscillator(),g=a.createGain(),n=a.currentTime+dl;o.type=type;o.frequency.setValueAtTime(f0,n);o.frequency.exponentialRampToValueAtTime(f1,n+t);g.gain.setValueAtTime(.0001,n);g.gain.exponentialRampToValueAtTime(v,n+.01);g.gain.exponentialRampToValueAtTime(.001,n+t);o.connect(g).connect(a.destination);o.start(n);o.stop(n+t)},
 play(k){const G={boom:90,gun:110,fight:160,down:60}[k]||40;if(!this.gate(k,G))return;if(k==='boom'&&this.file('boom'+(1+Math.random()*3|0),.55)||k==='down'&&this.file('down',.3)||k==='gun'&&this.file('gun',.13)||k==='sam'&&this.file('sam',.3))return;
  if(k==='boom'){this.ns(.9,900,60,.5);this.tn(.5,110,32,.4)}else if(k==='down'){this.ns(.3,2200,300,.22)}else if(k==='gun'){this.ns(.07,2600,900,.07,1,'bandpass')}else if(k==='sam'){this.ns(.7,500,3000,.12,1,'bandpass')}
  else if(k==='fight')this.ns(.09,700,200,.06);else if(k==='tap')this.tn(.05,520,380,.06,'square');else if(k==='put'){this.tn(.09,220,330,.14,'square');this.ns(.1,600,200,.12)}else if(k==='no')this.tn(.14,170,110,.1,'square');
  else if(k==='fly'){this.tn(1,88,118,.09,'sawtooth');this.tn(1,91,122,.07,'sawtooth')}else if(k==='coin'){this.tn(.07,880,880,.06,'square');this.tn(.12,1320,1320,.06,'square',.07)}
  else if(k==='siren'){for(let i=0;i<2;i++){this.tn(.7,380,720,.08,'triangle',i*1.3);this.tn(.7,720,380,.08,'triangle',.65+i*1.3)}}
  else if(k==='win')[523,659,784,1046].forEach((f,i)=>this.tn(.3,f,f,.11,'square',i*.13));else if(k==='lose')[330,262,196].forEach((f,i)=>this.tn(.4,f,f*.97,.1,'square',i*.2))}};
