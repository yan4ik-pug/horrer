# sharpness: measured on the phone behind the loading screen
sub("const DPR_MAX=touch?Math.min(devicePixelRatio||1,1.8):Math.min(devicePixelRatio||1,2);let dynPR=touch?Math.max(1.2,Math.min(DPR_MAX,+SET.dr||1.2)):1.4,frN=0,",
"""// how many points are drawn: as many as the phone manages without sweat; resCal measures it behind the loading screen
const resMax=()=>Math.min(devicePixelRatio||1,Math.max(1.2,Math.sqrt((touch?2.4e6:5e6)/(SCR.w*SCR.h)))),RCL_={a:0,b:0};let resTop=Math.min(resMax(),+SET.dq||1.5),dynPR=resTop;
// mean time of a picture with p points per pixel, seen from the start place to all four sides
function resBench(p){const g=R.getContext(),b=new Uint8Array(4),go=k=>{cam.position.set(P.x,P.y+1.6,P.z);cam.rotation.set(-.04,P.yaw+k*Math.PI/2,0,'YXZ');cam.updateMatrixWorld();skyD.position.copy(cam.position);R.autoClear=true;R.render(scene,cam);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b)};
 R.setPixelRatio(p);resize();go(0);const t=performance.now();go(0);if(performance.now()-t>70)return 1e3;for(let k=1;k<4;k++)go(k);const u=performance.now();for(let k=0;k<8;k++)go(k);return(performance.now()-u)/8}
function resCal(k){if(SET.q!=3||!BM.m)return;const p=resMax(),lo=Math.min(1.1,p);if(k==0){RCL_.a=resBench(lo);return}if(k==1){RCL_.b=RCL_.a>22?1e3:p>lo+.05?resBench(p):RCL_.a;return}
 const {a,b}=RCL_,G=7.5;let n;if(a>=1e3)n=Math.min(p,1.2);else if(b<=G)n=p;else{const s=b<1e3?(b-a)/(p*p-lo*lo):a/(lo*lo),c=a-s*lo*lo;n=s>1e-4&&G>c?Math.sqrt((G-c)/s):1.2;n=Math.max(1.2,Math.min(p,n))}
 resTop=dynPR=n;SET.dq=+n.toFixed(2);save();R.setPixelRatio(n);resize();frN=0;frT=0;DRlo=0;DRhi=0;DRtry=null;DRlock=0}
let frN=0,""")
sub("else if(FP.cap){if(calm&&dynPR<1.4&&DPR_MAX>=1.4)n=1.4}","else if(FP.cap){if(calm&&dynPR<resTop)n=resTop}")
sub("n=Math.max(touch?.9:.55,dynPR-(fps<36?.25:.15));if(n<dynPR-.01)DRtry={p:dynPR,f:fps}","n=Math.max(touch?1:.6,dynPR-(fps<36?.35:.2));if(n<dynPR-.01)DRtry={p:dynPR,f:fps}")
sub("DRlock=now+90000}else DRlock=now+20000}","DRlock=now+90000}else DRlock=now+45000}")
sub("n=Math.min(DPR_MAX,dynPR+.15)}}","n=Math.min(resTop,dynPR+.25)}}")
sub("dynPR=n;DRch=now;SET.dr=+n.toFixed(2);save();R.setPixelRatio(dynPR);resize()}}","dynPR=n;DRch=now;R.setPixelRatio(dynPR);resize()}}")
sub("(touch?[.9,1.2,Math.min(devicePixelRatio,1.6)]:[.6,1.25,Math.min(devicePixelRatio,2)])[SET.q])","(touch?[1,1.5,resMax()]:[.6,1.25,resMax()])[SET.q])")
