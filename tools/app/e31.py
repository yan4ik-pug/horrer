# new marks (atlas version 2); sharpness: quick down, slow up, a hot phone is recognised in the fight as well
sub("FT_('tx/fx.jpg',1)","FT_('tx/fx.jpg',2)")
sub("Math.sqrt((touch?2.4e6:5e6)/(SCR.w*SCR.h))","Math.sqrt((touch?2e6:5e6)/(SCR.w*SCR.h))")
sub("const {a,b}=RCL_,G=7.5;","const {a,b}=RCL_,G=6.8;")
i=s.index("function paceTick(now){");j=s.index("function lpTip(){",i)
s=s[:i]+"""function paceTick(now){const d=now-FP.l,A=FP.a;FP.l=now;if(d<=0||d>250){A.length=0;FP.cpu=0;return}A.push(d);if(A.length<30)return;const n=A.length;A.sort((x,y)=>x-y);const md=A[n>>1],st=md>30.5&&md<36.5&&A[n*.15|0]>25&&A[n*.8|0]<42;FP.w=FP.cpu/n;FP.cpu=0;A.length=0;
 if(!FP.ok||now<FP.ok)return;FP.st=st&&FP.w<13?(FP.st||0)+1:0;if(md<24){FP.k=0;FP.cap=0}else if(FP.st&&state!=='play'){if(++FP.k>=3){FP.cap=1;lpTip()}}}
"""+s[j:]
i=s.index("// sharpness follows the frame rate, but is given back when lowering it did not help");j=s.index("function applySet(){",i)
s=s[:i]+"""// sharpness follows the frame rate: down at once, up slowly in quiet moments. Even 30 frames with little work for the processor: first a big step down; if that changes nothing, the phone itself holds the pace (hot or saving power), and less work lets it cool
function dynRes(dt){if(dt>.4||state==='play'&&freezeT>9){frN=0;frT=0;return}frN++;frT+=dt;if(frT<1)return;const fps=frN/frT,now=performance.now();frN=0;frT=0;LAGN=state==='play'&&freezeT<=0?fps<47?Math.min(10,LAGN+1):Math.max(0,LAGN-1):LAGN;
 SD('fpsc',SET.fps||LAGN>6?'block':'none');UT('fpsc',Math.round(fps)+' FPS · '+Math.round(FP.w)+' мс · '+R.getPixelRatio().toFixed(2)+'x'+(FP.cap?' · ліміт телефону':'')+(SCR.g?' · '+(SCR.h-SCR.g)+'/'+SCR.h:''));
 if(SET.q!=3||state!=='play')return;const lo=Math.min(resTop,touch?1.2:.6),cool=Math.max(lo,Math.min(resTop,Math.sqrt(1.15e6/(SCR.w*SCR.h)))),calm=freezeT>0||!P.alive||!touch,since=now-DRch;let n=dynPR;
 if(FP.st>1||FP.cap){DRhi=0;if(dynPR>cool+.01)n=cool;else if(!FP.cap&&since>2500){FP.cap=1;lpTip()}}
 else if(fps<(touch?52:46)&&FP.w<14){DRhi=0;if(++DRlo>1&&since>2000&&now>DRlock){DRlo=0;if(DRtry&&fps<DRtry.f*1.05){DRtry=null;DRlock=now+25000}else{n=Math.max(lo,dynPR*Math.max(.72,Math.min(.92,Math.sqrt(fps/60))));if(n<dynPR-.01)DRtry={p:dynPR,f:fps}}}}
 else if(fps>57){DRlo=0;DRtry=null;if(++DRhi>=(calm?6:40)&&since>(dynPR<cool-.01?9000:40000)){DRhi=0;n=Math.min(resTop,dynPR+.15)}}else{DRlo=0;DRhi=0}
 if(Math.abs(n-dynPR)>.01){dynPR=n;DRch=now;R.setPixelRatio(dynPR);resize()}}
"""+s[j:]
sub("setTimeout(()=>d.remove(),12000)}","setTimeout(()=>d.remove(),state==='play'?7000:12000)}")
