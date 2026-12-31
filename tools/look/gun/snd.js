const out=[],P=T.P,cam=T.cam||T.camera;await w(3500);const live=T.xAC(null);T.xAC(live);out.push('live '+(live&&live.state));
const run=async(inn,sz,f,L=2.4)=>{const oc=new OfflineAudioContext(2,L*44100,44100),old=T.xAC(oc);try{T.RVB.in=inn;f(1);T.RVB.gi.gain.value=inn*(.62+.3*sz);T.RVB.go.gain.value=(1-inn)*(.42+.3*sz);const b=await oc.startRendering();return b}finally{T.xAC(old)}};
const M=b=>{const L=b.getChannelData(0),R=b.getChannelData(1),r=(a,s,e)=>{let q=0;for(let i=s*44100|0;i<e*44100;i++)q+=a[i]*a[i];return +(10*Math.log10(q/((e-s)*44100)+1e-9)).toFixed(0)};let p=0;for(let i=0;i<L.length;i++)p=Math.max(p,Math.abs(L[i]),Math.abs(R[i]));return 'pk '+p.toFixed(2)+' L '+[[0,.1],[.1,.3],[.3,.7],[.7,1.2],[1.2,2]].map(([s,e])=>r(L,s,e))+' R '+[[0,.1],[.1,.3],[.3,.7]].map(([s,e])=>r(R,s,e))};
const e=(x,z)=>{const a=T.eye();return{x:a[0]+a[2]*x+a[4]*z,y:P.y,z:a[1]+a[3]*x+a[5]*z}};
const G='rifle';
for(const [n,i,s] of [['open',0,0],['street',0,1],['room',1,1],['hall',1,.2]])out.push(n+' own '+M(await run(i,s,()=>T.gunSnd(G,null,1))));
T.SET.q=0;out.push('dry own '+M(await run(0,0,()=>T.gunSnd(G,null,1))));T.SET.q=3;
for(const d of [10,40,60,90,130])out.push(d+'m ahead '+M(await run(0,.3,()=>T.gunSnd(G,e(0,-d),1))));
for(const [n,x,z] of [['right',12,0],['left',-12,0],['front',0,-12],['back',0,12]])out.push(n+' step '+M(await run(0,.3,()=>T.sbPlay('stHard',e(x*.5,z*.5),1,1,0,4,27),1)));
out.push('voice '+M(await run(1,1,()=>T.voPlay(1,'see',1,e(4,-4)))));
// places
const t0=performance.now();return out
