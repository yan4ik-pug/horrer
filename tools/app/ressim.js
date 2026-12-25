// how the sharpness behaves on model phones: node bt/ressim.js
const fs=require('fs'),s=fs.readFileSync(__dirname+'/../nob5.html','utf8');
const cut=a=>{const i=s.indexOf(a);let j=s.indexOf('\n',i);const L=s.slice(i,s.indexOf('\nfunction applySet',i));return L};
const a=s.indexOf('let frN=0,frT=0,DRlo=0'),code=s.slice(a,s.indexOf('\nfunction applySet',a)).replace(/\['touchend'.*?\)\);/,'FP.ok=1;');
function run(name,opt){let T=1000;const log=[];let tips=0;const env=`
let state='play',freezeT=0,touch=true;const P={alive:true},SET={q:3,fps:1},SCR={w:956,h:440,g:0};let dynPR=${opt.p0??2.18},resTop=${opt.top??2.18};
const performance={now:()=>T()},SD=()=>{},UT=()=>{},R={getPixelRatio:()=>dynPR,setPixelRatio(){}},resize=()=>{chg(dynPR)};const save=()=>{};
`+code.replace(/function lpTip\(\)\{[^\n]*\n/,'function lpTip(){if(FP.tip)return;FP.tip=1;tip()}\n')+`
return{step(d,cpu,fr){FP.cpu+=cpu;paceTick(T());freezeT=fr?1:0;dynRes(d/1000)},get p(){return dynPR},FP}`;
 const o=new Function('T','chg','tip',env)(()=>T,p=>log.push([(T/1000)|0,+p.toFixed(2)]),()=>{tips++;log.push([(T/1000)|0,'tip'])});let slow=0,n=0,acc=0;const end=1000+(opt.secs||420)*1000;let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
 while(T<end){const t=(T-1000)/1000,g=opt.gpu(o.p,t)*(1+.12*(rnd()-.5)),c=opt.cpu*(1+.5*(rnd()-.5)),need=Math.max(g,c),cap=opt.cap&&opt.cap(t)?33.33:16.67;const d=Math.max(cap,Math.ceil(need/16.67-.02)*16.67)+(rnd()-.5)*1.5;T+=d;acc+=d;n++;if(d>20)slow++;o.step(d,c,opt.fr&&opt.fr(t))}
 console.log(name.padEnd(46),'end',o.p.toFixed(2),'mean fps',(n/(acc/1000)).toFixed(1),'cap',o.FP.cap,'changes',JSON.stringify(log.slice(0,16)))}
const G=(a,s,k=()=>1)=>(p,t)=>(a+s*p*p)*k(t);
run('strong phone (8 ms at 2.18)',{gpu:G(1.5,1.4),cpu:4});
run('border phone (16 ms at 2.18)',{gpu:G(2,2.95),cpu:4});
run('weak phone (26 ms at 2.18)',{gpu:G(2,5),cpu:5});
run('very weak, geometry heavy (22+)',{gpu:G(18,3),cpu:6});
run('30 held by the phone from the start',{gpu:G(1.5,1.4),cpu:3,cap:()=>1});
run('30 held from 60 s on',{gpu:G(1.5,1.4),cpu:3,cap:t=>t>60});
run('30 held 60..150 s, then free',{gpu:G(1.5,1.4),cpu:3,cap:t=>t>60&&t<150,secs:400,fr:t=>t%100<15});
run('gets hot: GPU 2.2 times slower from 100 s',{gpu:G(2,1.7,t=>t>100?2.2:1),cpu:4,secs:300});
run('GPU heavy so that it stays at 30 (21 ms)',{gpu:G(2,4),cpu:3});
run('slow processor (24 ms)',{gpu:G(1.5,1.4),cpu:24});
