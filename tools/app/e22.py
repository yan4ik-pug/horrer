# 1. shots: no more strobe on the walls, the view rises in a smooth wave, a hit gives one soft nod
sub("if(!w.sil)flashKick(w);mlight.intensity=w.sil?.4:2.5;gunFlash.intensity=w.sil?.3:2;setTimeout(()=>{flash.visible=false;mlight.intensity=0;gunFlash.intensity=0},45);",
    "if(!w.sil)flashKick(w);MZ.t=0;MZ.l=w.sil?0:w.t=='sniper'||w.t=='shotgun'||w.t=='deagle'?.4:.22;MZ.g=w.sil?.15:.8;")
sub("addShake(w.t=='sniper'?.5:w.t=='shotgun'?.45:w.t=='deagle'?.3:.06);","")
sub("P.pitch+=dp;P.yaw+=dy;SPR.p+=dp;SPR.y+=dy;SPR.n++}","RCL.p+=dp;RCL.y+=dy;SPR.p+=dp;SPR.y+=dy;SPR.n++}")
sub("  P.pitch=Math.max(-1.45,Math.min(1.45,P.pitch));fireT-=dt;","  P.pitch+=rcl1('p','vp',dt);P.yaw+=rcl1('y','vy',dt);P.pitch=Math.max(-1.45,Math.min(1.45,P.pitch));fireT-=dt;")
sub("hitDir(ep(src));addShake(.35+dmg/80);","hitDir(ep(src));punch(dmg);")
sub("let LAND=0,shk=0,SUP=0;","""// the light of a shot fades away softly and stays small: a strong one made all walls around blink ten times a second
const MZ={t:9,l:0,g:0};function mzTick(dt){if(MZ.t<1){const t=MZ.t+=dt,k=Math.max(0,1-t/.13),q=k*k;if(t>.042&&flash&&flash!==WARM.f)flash.visible=false;mlight.intensity=MZ.l*q;gunFlash.intensity=MZ.g*q;if(k<=0)MZ.t=9}
 const u=FXL.userData;if(u.fd>0){u.fd-=dt;const k=Math.max(0,u.fd/u.fT);if(u.o&&u.o.fl){FXL.intensity=u.fI*k*k;if(k<=0){u.o=null;FXL.intensity=0}}}}
function boomLit(x,y,z,c,I,T,D){const u=FXL.userData;u.o={fl:1};u.fT=u.fd=T;u.fI=I;FXL.color.setHex(c);FXL.distance=D;FXL.decay=1.6;FXL.intensity=I;FXL.position.set(x,y,z)}
// the kick of a shot goes into the view as a smooth wave of ~0.1 s (exact solution of a damped spring, the same at any frame rate)
const RCL={p:0,y:0,vp:0,vy:0};function rcl1(k,q,dt){const r=RCL[k],v=RCL[q];if(r===0&&v===0)return 0;const w=40,B=w*r-v,e=Math.exp(-w*dt),g=r+B*dt,n=g*e;RCL[k]=n;RCL[q]=(w*g-B)*e;if(Math.abs(n)<1e-6&&Math.abs(RCL[q])<1e-4){RCL[k]=RCL[q]=0;return r}return r-n}
const PUN={x:0,z:0,vx:0,vz:0};function punch(d){if(SET.shake===false)return;const a=Math.min(1,.35+d/70);PUN.vx=Math.min(.6,PUN.vx+.4*a);PUN.vz=Math.max(-.45,Math.min(.45,PUN.vz+(Math.random()<.5?-1:1)*.28*a))}
function punTick(dt){if(!PUN.vx&&!PUN.x&&!PUN.vz&&!PUN.z)return;const w=16,e=Math.exp(-w*dt);for(let i=0;i<2;i++){const k=i?'z':'x',q=i?'vz':'vx',x=PUN[k],v=PUN[q],b=v+w*x;PUN[k]=(x+b*dt)*e;PUN[q]=(v-w*b*dt)*e;if(Math.abs(PUN[k])<1e-5&&Math.abs(PUN[q])<1e-4)PUN[k]=PUN[q]=0}}
let LAND=0,shk=0,SUP=0;""")
sub("if(shk>0){const a=shk*shk,n=now*.001;cam.rotation.x+=(Math.sin(n*61)+Math.sin(n*97+1))*.0085*a;cam.rotation.y+=(Math.sin(n*53+2)+Math.sin(n*89))*.0085*a;cam.rotation.z+=Math.sin(n*47+4)*.011*a}",
    "punTick(dt);cam.rotation.x+=PUN.x;cam.rotation.z+=PUN.z;if(shk>0){const a=shk*shk,n=now*.001;cam.rotation.x+=(Math.sin(n*37)+Math.sin(n*53+1))*.005*a;cam.rotation.y+=(Math.sin(n*31+2)+Math.sin(n*47))*.005*a;cam.rotation.z+=Math.sin(n*29+4)*.007*a}")
sub("dynRes(rd);ambTick(dt);","dynRes(rd);mzTick(dt);ambTick(dt);")
# fire and explosions: calm light
sub("FXL.intensity=(1.8+Math.random()*.8)*k}","FXL.intensity=(1.2+.16*Math.sin(f.t*9.3)+.1*Math.sin(f.t*15.1))*k}")
sub("{const tk={};FXL.userData.o=tk;FXL.color.setHex(0xffffff);FXL.distance=30;FXL.decay=1.5;FXL.intensity=6;FXL.position.set(p.x,p.y,p.z);setTimeout(()=>{if(FXL.userData.o===tk){FXL.userData.o=null;FXL.intensity=0}},120)}","boomLit(p.x,p.y,p.z,0xffffff,4,.26,30);")
sub("{const tk={};FXL.userData.o=tk;FXL.color.setHex(0xffb060);FXL.distance=26;FXL.decay=1.6;FXL.intensity=5;FXL.position.set(p.x,p.y+1,p.z);setTimeout(()=>{if(FXL.userData.o===tk){FXL.userData.o=null;FXL.intensity=0}},130)}","boomLit(p.x,p.y+1,p.z,0xffb060,3.2,.3,26);")
sub("FXL.userData.o=null;FXL.intensity=0}\nconst smokeZ","FXL.userData.o=null;FXL.userData.fd=0;FXL.intensity=0}\nconst smokeZ")
