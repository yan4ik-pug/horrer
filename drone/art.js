// Pictures made by code: 24x24 sprites, the map, sounds
'use strict';
const COL=['#35c9b4','#e5484d','#e8b23a','#a77bf0','#6fbf4a','#f0803c'],DK=['#14695f','#7a1f2a','#80591a','#553a8c','#33652a','#86401a'];
const mk=(w,h=w)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const spr={};
function S(name,o,f,n=24){const c=mk(n),x=c.getContext('2d'),r=(k,a,b,w=1,h=1)=>{x.fillStyle=k;x.fillRect(a,b,w,h)};f(r,COL[o],DK[o],x);
 // dark outline
 const d=x.getImageData(0,0,n,n),p=d.data,A=(i,j)=>i>=0&&j>=0&&i<n&&j<n&&p[(j*n+i)*4+3]>200,q=[];for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(!A(i,j)&&(A(i-1,j)||A(i+1,j)||A(i,j-1)||A(i,j+1)))q.push([i,j]);
 for(const[i,j]of q)r('#0b1114',i,j);spr[name+o]=c}
function disc(r,k,cx,cy,R){for(let j=-R;j<=R;j++){const w=Math.floor(Math.sqrt(R*R+R*.8-j*j));r(k,cx-w,cy+j,w*2+1,1)}}
function sprites(){for(let o=0;o<6;o++){
 S('hq',o,(r,c,d)=>{r('#8d99a0',3,11,18,10);r('#b9c4c8',3,11,18,2);r('#5d6a72',3,19,18,2);r('#a5b1b6',8,6,8,15);r('#d5dee0',8,6,8,2);for(const x of[5,18])for(const y of[14,17])r('#ffd67a',x,y);r('#ffd67a',10,10);r('#ffd67a',13,10);r('#39444b',11,16,2,5);r('#dfe6e8',12,1,1,5);r(c,13,1,6,2);r(d,13,3,5,1)});
 S('town',o,(r,c,d)=>{r('#7b8790',2,10,6,11);r('#a9b5ba',2,10,6,1);r('#96a3aa',9,5,6,16);r('#c9d3d6',9,5,6,1);r('#6f7b84',16,12,6,9);r(c,16,11,6,2);for(const[x,y]of[[3,12],[6,12],[3,15],[6,18],[10,7],[13,7],[10,10],[13,13],[10,16],[13,16],[17,15],[20,15],[17,18]])r('#ffd67a',x,y)});
 S('factory',o,(r,c,d)=>{r('#a14f36',2,12,20,9);r('#c66a47',2,12,20,2);for(const x of[2,8,14]){r('#7b3a2a',x,9,6,3);r('#8fd0e0',x+1,9,3,2)}r('#6d5148',17,2,3,9);r('#d9c6b8',17,2,3,1);r(c,2,17,20,1);r('#3b2a28',5,18,4,3);r('#ffb13d',13,18,2,2)});
 S('power',o,(r,c,d)=>{for(let y=0;y<14;y++){const w=y<5?4:4+((y-4)>>2);r(y%2?'#b9c3c6':'#c9d2d4',8-w,7+y,w*2,1)}r('#eef3f3',4,6,8,2);r('#8b979c',10,9,2,12);r('#59666d',14,14,8,7);r(c,14,14,8,2);r('#ffe14d',18,6,2,3);r('#ffe14d',17,8,3,2);r('#ffe14d',16,10,3,2)});
 S('pad',o,(r,c,d)=>{r('#56636a',1,15,22,6);r('#76848b',1,15,22,1);r('#ffce4a',3,18,2,1);r('#ffce4a',8,18,2,1);r('#ffce4a',13,18,2,1);r('#ffce4a',18,18,2,1);for(let i=0;i<11;i++)r('#9aa7ad',5+i,16-i,3,2);r('#e6ecee',12,4,7,3);r('#c6d0d4',10,6,7,2);r(c,17,2,3,3);r('#39444b',4,13,4,3)});
 S('gun',o,(r,c,d)=>{disc(r,'#6c6a4a',12,16,6);disc(r,'#8d8a60',12,15,4);r(d,8,18,9,2);r(c,8,17,9,1);for(let i=0;i<9;i++){r('#c7d0d3',13+i*.9|0,12-i,1,2);r('#8b979c',10+i*.9|0,12-i,1,2)}});
 S('sam',o,(r,c,d)=>{r('#434f3b',2,16,20,3);r('#5f6e50',2,15,20,1);for(const x of[4,9,14,19])disc(r,'#1d2529',x,20,1);for(let k=0;k<3;k++)for(let i=0;i<9;i++){r(k===1?'#dfe6e8':'#b6c1c5',5+k*4+(i>>1),13-i,3,1)}for(let k=0;k<3;k++)r('#ff5a36',9+k*4,4,3,2);r(c,17,12,4,3)});
 S('radar',o,(r,c,d)=>{r('#6b777e',6,17,12,4);r('#95a2a8',6,17,12,1);r('#808d94',11,11,3,6);for(let i=0;i<11;i++){const w=i<5?i+1:11-i;r('#dce4e6',5+i,2+i,w>4?5:w+1,1)}r('#aab6bb',9,10,8,2);r(c,16,3,2,2);r('#aab6bb',14,5,2,2)});
 S('camp',o,(r,c,d)=>{for(let i=0;i<9;i++){r(i%3?'#6f7f4f':'#839562',11-i,7+i,i*2+2,1)}r('#55633c',2,16,20,4);r('#2a3222',10,12,4,8);r('#dfe6e8',19,3,1,13);r(c,13,3,6,4);r(d,13,6,6,1)});
 S('bunker',o,(r,c,d)=>{r('#8b979c',3,12,18,9);r('#aab6bb',5,10,14,2);r('#c3cdd0',5,10,14,1);r('#151d21',6,14,12,2);r(c,3,18,18,1);r('#67747b',3,19,18,2)});
 // air: nose to the right
 const W=(n,f)=>S(n,o,f,16);
 W('strike',(r,c,d)=>{for(let i=0;i<7;i++){r('#d3dbde',3,7-i,11-i*2+1>1?11-i*1.6|0:1,1);r('#a7b3b8',3,8+i,11-i*1.6|0,1)}r('#7f8c92',3,7,12,2);r(c,4,2,2,2);r(c,4,12,2,2);r('#3a454b',2,6,1,4)});
 W('decoy',(r,c,d)=>{for(let i=0;i<5;i++){r('#c9b48a',5,7-i,8-i*1.6|0,1);r('#a08c64',5,8+i,8-i*1.6|0,1)}r(c,5,7,7,1)});
 W('recon',(r,c,d)=>{r('#dfe6e8',3,7,11,2);r('#b2bdc2',8,1,2,14);r(c,8,1,2,2);r(c,8,13,2,2);r('#b2bdc2',3,5,1,6);r('#2a3439',13,7,2,2)});
 W('jet',(r,c,d)=>{r('#8d9aa1',2,7,13,2);for(let i=0;i<5;i++){r('#6d7a81',4,6-i,6-i,1);r('#56636a',4,9+i,6-i,1)}r(c,11,7,2,2);r('#ffb13d',0,7,2,2)});
 W('cruise',(r,c,d)=>{r('#e3e9ea',1,7,13,2);r('#ff5a36',14,7,1,2);r('#a7b3b8',6,4,2,8);r('#a7b3b8',1,5,2,6);r(c,4,7,2,2)});
 W('ball',(r,c,d)=>{r('#d9e0e2',2,6,10,4);r('#ff5a36',12,7,3,2);r('#ff5a36',12,6,1,4);r('#7f8c92',1,4,3,8);r(c,6,6,2,4)})}}
const url=(n,o=0)=>(url.c[n+o]??=spr[n+o].toDataURL());url.c={};
// ---- the map
const PX=12,MW=W*PX,MH=H*PX;
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16));
function paintMap(g){const T=terrain(g.seed),c=mk(MW,MH),x=c.getContext('2d'),D=x.createImageData(MW,MH),p=D.data,idx=new Int32Array(MW*MH).fill(-1),J=noise(g.seed+5);
 const sea=['#0f2f45','#123a52','#17475f','#22606f'].map(hex),gr=['#54753f','#4b6a3a','#5f7f45','#3f5b35'].map(hex),fo=['#2c4a2f','#345636','#243f2b'].map(hex),mo=['#7a7668','#8f8a7a','#a7a394','#dfe3df'].map(hex),sa=hex('#c2aa74');
 for(let j=0;j<MH;j+=1)for(let i=0;i<MW;i+=1){const qx=i>>1,qy=j>>1,u=(qx*2+1)/PX,v=(qy*2+1)/PX,h=T.h(u,v),k=(j*MW+i);let r=((qx*73856093^qy*19349663)>>>3)%97/97,C;
  const jx=u+(J(u*1.1,v*1.1,2)-.5)*1.6,jy=v+(J(u*1.1+50,v*1.1,2)-.5)*1.6;let ci=Math.max(0,Math.min(H-1,jy|0))*W+Math.max(0,Math.min(W-1,jx|0));if(g.own[ci]===SEA)ci=(v|0)*W+(u|0);
  if(g.own[ci]!==SEA&&h>-.02){idx[k]=ci;const m=T.m(u,v);if(h<.022)C=sa;else if(m>.64&&h>.1)C=mo[Math.min(3,((m-.64)*26+r*.9)|0)];else if(m<.43)C=fo[(r*3)|0];else C=gr[(m*9+r*1.4|0)%4]}
  else{const d=h>-.05?3:h>-.16?2:h>-.34?1:0;C=sea[d&&r<.25&&((qy&3)===0)?d-1:d]}
  const s=.94+r*.1;p[k*4]=C[0]*s;p[k*4+1]=C[1]*s;p[k*4+2]=C[2]*s;p[k*4+3]=255}
 x.putImageData(D,0,0);return{c,idx}}
function Tint(g,idx){const c=mk(MW,MH),x=c.getContext('2d'),D=x.createImageData(MW,MH),p=D.data,rgb=COL.map(hex),dk=DK.map(hex),O=k=>{const i=idx[k];return i<0?-1:g.own[i]};
 function area(x0,y0,x1,y1){x0=Math.max(2,x0);y0=Math.max(2,y0);x1=Math.min(MW-3,x1);y1=Math.min(MH-3,y1);for(let j=y0;j<=y1;j++)for(let i=x0;i<=x1;i++){const k=j*MW+i,o=O(k),q=k*4;if(o<0||o>=ISLE){p[q+3]=0;continue}
   const e=O(k-2)!==o||O(k+2)!==o||O(k-2*MW)!==o||O(k+2*MW)!==o,e1=O(k-1)!==o||O(k+1)!==o||O(k-MW)!==o||O(k+MW)!==o,C=e?(e1?[10,16,20]:rgb[o]):rgb[o];p[q]=C[0];p[q+1]=C[1];p[q+2]=C[2];p[q+3]=e?235:84}
  x.putImageData(D,0,0,x0,y0,x1-x0+1,y1-y0+1)}
 area(0,0,MW,MH);return{c,cell:i=>{const a=(i%W)*PX,b=(i/W|0)*PX;area(a-PX,b-PX,a+2*PX,b+2*PX)},all:()=>area(0,0,MW,MH)}}
// ---- sounds
const snd={on:true,ac:null,last:{},
 init(){if(!this.ac)try{this.ac=new(window.AudioContext||window.webkitAudioContext)();const n=this.ac.sampleRate;this.nb=this.ac.createBuffer(1,n,n);const d=this.nb.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1}catch(e){}this.ac?.resume?.()},
 gate(k,ms){const t=performance.now();if(!this.on||!this.ac||document.hidden||t-(this.last[k]||0)<ms)return 0;this.last[k]=t;return 1},
 ns(t,f0,f1,v,q=.7,type='lowpass'){const a=this.ac,s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain(),n=a.currentTime;s.buffer=this.nb;f.type=type;f.Q.value=q;f.frequency.setValueAtTime(f0,n);f.frequency.exponentialRampToValueAtTime(f1,n+t);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+t);s.connect(f).connect(g).connect(a.destination);s.start(n,Math.random()*.3,t)},
 tn(t,f0,f1,v,type='sine',dl=0){const a=this.ac,o=a.createOscillator(),g=a.createGain(),n=a.currentTime+dl;o.type=type;o.frequency.setValueAtTime(f0,n);o.frequency.exponentialRampToValueAtTime(f1,n+t);g.gain.setValueAtTime(.0001,n);g.gain.exponentialRampToValueAtTime(v,n+.01);g.gain.exponentialRampToValueAtTime(.001,n+t);o.connect(g).connect(a.destination);o.start(n);o.stop(n+t)},
 play(k){const G={boom:70,gun:110,fight:160,down:60}[k]||40;if(!this.gate(k,G))return;
  if(k==='boom'){this.ns(.9,900,60,.5);this.tn(.5,110,32,.4)}else if(k==='down'){this.ns(.3,2200,300,.22)}else if(k==='gun'){this.ns(.07,2600,900,.07,1,'bandpass')}else if(k==='sam'){this.ns(.7,500,3000,.12,1,'bandpass')}
  else if(k==='fight')this.ns(.09,700,200,.06);else if(k==='tap')this.tn(.05,520,380,.06,'square');else if(k==='put'){this.tn(.09,220,330,.14,'square');this.ns(.1,600,200,.12)}else if(k==='no')this.tn(.14,170,110,.1,'square');
  else if(k==='fly'){this.tn(1,88,118,.09,'sawtooth');this.tn(1,91,122,.07,'sawtooth')}else if(k==='coin'){this.tn(.07,880,880,.06,'square');this.tn(.12,1320,1320,.06,'square',.07)}
  else if(k==='siren'){for(let i=0;i<2;i++){this.tn(.7,380,720,.08,'triangle',i*1.3);this.tn(.7,720,380,.08,'triangle',.65+i*1.3)}}
  else if(k==='win')[523,659,784,1046].forEach((f,i)=>this.tn(.3,f,f,.11,'square',i*.13));else if(k==='lose')[330,262,196].forEach((f,i)=>this.tn(.4,f,f*.97,.1,'square',i*.2))}};
