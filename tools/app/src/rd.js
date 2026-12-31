// ===== a killed fighter falls by physics: sixteen points tied to each other, pushed by the bullet, lying on whatever is under them =====
// hips 0 1, waist 2, shoulders 3 4, head 5, knees 6 7, ankles 8 9, toes 10 11, elbows 12 13, wrists 14 15 (the first of a pair is on the side x<0)
const RDR=[.11,.11,.13,.1,.1,.12,.06,.06,.05,.05,.035,.035,.045,.045,.04,.04],RDL=(()=>{const J=ARJ.n[0].map(v=>({x:v[0],y:v[1]+1.5,z:v[2]})),[S,E]=J,l=Math.hypot(J[2].x-E.x,J[2].y-E.y,J[2].z-E.z)/.262,W={x:E.x+(J[2].x-E.x)/l,y:E.y+(J[2].y-E.y)/l,z:E.z+(J[2].z-E.z)/l};
 const T=[[-.106,.9,0],[.106,.9,0],[0,1.16,0],[-S.x,S.y,S.z],[S.x,S.y,S.z],[0,1.72,0],[-.106,.48,0],[.106,.48,0],[-.125,.095,.005],[.125,.095,.005],[-.125,.04,-.165],[.125,.04,-.165],[-E.x,E.y,E.z],[E.x,E.y,E.z],[-W.x,W.y,W.z],[W.x,W.y,W.z]],d=(a,b)=>Math.hypot(T[a][0]-T[b][0],T[a][1]-T[b][1],T[a][2]-T[b][2]),L=[],k=(a,b,lo=1,hi=lo,w=1)=>L.push([a,b,d(a,b)*lo,d(a,b)*hi,w]),m=(a,b,lo,hi)=>L.push([a,b,lo,hi,1]);
 k(0,1);k(0,2);k(1,2);k(3,4);k(3,2);k(4,2);k(3,5);k(4,5);k(2,5,.88,1.02);
 for(let i=0;i<2;i++){const o=1-i;k(i,6+i);k(6+i,8+i);k(8+i,10+i);k(3+i,12+i);k(12+i,14+i);k(i,3+i,.8,1.04);k(i,3+o,.84,1.04);m(6+i,10+i,.4,.53);m(i,8+i,.3,.82);m(2,6+i,.42,9);m(6+i,8+o,.13,9);m(3+i,14+i,.17,9);m(12+i,3+o,.26,9);m(12+i,2,.23,9);m(14+i,2,.18,9);m(14+i,5,.17,9);m(12+i,5,.2,9);m(14+i,i,.15,9);m(12+i,i,.2,9)}
 m(6,7,.14,.72);m(8,9,.12,1.25);m(12,13,.22,9);L.T=T;return L})();
const RDV=Array.from({length:12},()=>new THREE.Vector3()),RDQ=Array.from({length:8},()=>new THREE.Quaternion()),RDMX=new THREE.Matrix4(),RDB={x:0,y:0,z:0,t:-9},RDP={x:0,z:0};
const rdF0=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1,0,0),Math.atan2(.055,.17));
// a turn made of two directions: x is kept nearly, y exactly
function rdFr(q,x,y){const X=RDV[9].copy(x),Y=RDV[10].copy(y).normalize(),Z=RDV[11];X.addScaledVector(Y,-X.dot(Y));if(X.lengthSq()<1e-6)X.set(Y.y,-Y.x,0);X.normalize();Z.crossVectors(X,Y);RDMX.makeBasis(X,Y,Z);return q.setFromRotationMatrix(RDMX)}
function rdStart(b){const g=b.g;if(!BM.m||!b.ar||b.ar.length<2||!b.ar[0].h)return 0;g.updateMatrixWorld(true);const p=new Float64Array(48),q=new Float64Array(48),V=RDV[0],T=RDL.T,put=(i,o,x=0,y=0,z=0)=>{V.set(x,y,z).applyMatrix4(o.matrixWorld);p[i*3]=V.x;p[i*3+1]=V.y;p[i*3+2]=V.z};
 for(let i=0;i<2;i++){put(i,b.legs[i]);put(6+i,b.knees[i]);put(8+i,b.feet[i]);put(10+i,b.feet[i],0,-.055,-.17);const r=b.ar[1-i];put(3+i,r.u);put(12+i,r.f);put(14+i,r.h)}
 put(2,b.body,0,1.16,0);put(5,b.head,0,.16,-.01);q.set(p);
 const D=b.R={p,q,l:new Float64Array(p),fx:new Float64Array(16).fill(1e9),fz:new Float64Array(16),fl:new Float64Array(16),t:0,ac:0,st:0,y0:g.position.y,h0:[0,1].map(i=>rdD(p,i,8+i)),o:null};
 // the pose of the last moment melts into the fall
 D.o=[b.body,b.pel,...b.legs,...b.knees,...b.feet,b.head,...b.ar.flatMap(r=>[r.u,r.f,r.h])].map(o=>[o,new THREE.Quaternion()]);
 for(let k=0;k<8;k++)rdLinks(D,1);q.set(p);const im=Math.max(.7,Math.min(2.6,b.imp||.8)),l=Math.hypot(b.hdx||0,b.hdz||0),hx=l>.01?b.hdx/l:Math.random()-.5,hz=l>.01?b.hdz/l:Math.random()-.5,hd=b.dhd?1:0,tw=(Math.random()-.5)*1.6,R=Math.random;b.dhd=0;b.imp=0;
 const bm=performance.now()/1000-RDB.t<.25&&Math.hypot(RDB.x-g.position.x,RDB.y-g.position.y,RDB.z-g.position.z)<9;
 for(let i=0;i<16;i++){const h=(p[i*3+1]-D.y0)/1.7,up=i==5?(hd?2.5:1.05):i==3||i==4?1.15:i==2?.85:i<2?.6:i>11?.9:i>7?0:.25,s=(i%2?1:-1)*(i>2&&i<5||i>11?1:0)*tw;let vx=hx*im*1.25*up+(b.vx||0)*.7-hz*s*.5,vy=0,vz=hz*im*1.25*up+(b.vz||0)*.7+hx*s*.5;
  if(bm){const dx=p[i*3]-RDB.x,dy=p[i*3+1]-RDB.y+.5,dz=p[i*3+2]-RDB.z,d=Math.hypot(dx,dy,dz)||1,f=6.5/(1+d*.45);vx+=dx/d*f;vy+=dy/d*f*.75+1.2;vz+=dz/d*f}
  q[i*3]-=(vx+(R()-.5)*.25)/60;q[i*3+1]-=(vy)/60;q[i*3+2]-=(vz+(R()-.5)*.25)/60}
 if(bm)D.h0=[.3,.3];g.rotation.set(0,0,0);for(const e of D.o)e[1].copy(e[0].quaternion);const C=RDQ[7].setFromEuler(new THREE.Euler(0,b.Ryw||0,0));D.o[0][1].premultiply(C);return 1}
const rdD=(p,a,b)=>Math.hypot(p[a*3]-p[b*3],p[a*3+1]-p[b*3+1],p[a*3+2]-p[b*3+2]);
function rdLinks(D,free){const p=D.p,u=Math.min(1,D.t/.42),tn=free?1:1-u*u;for(let n=0;n<RDL.length;n++){const c=RDL[n],a=c[0]*3,b=c[1]*3;let lo=c[2];if(tn>0&&c[0]<2&&c[1]==c[0]+8)lo=Math.max(lo,D.h0[c[0]]*tn);const x=p[b]-p[a],y=p[b+1]-p[a+1],z=p[b+2]-p[a+2],d=Math.sqrt(x*x+y*y+z*z)||1e-6,t=d<lo?lo:d>c[3]?c[3]:d;if(t===d)continue;const f=(d-t)/d*.5;p[a]+=x*f;p[a+1]+=y*f;p[a+2]+=z*f;p[b]-=x*f;p[b+1]-=y*f;p[b+2]-=z*f}
 // knees bend one way only and not to the side
 const Xx=p[3]-p[0],Xy=p[4]-p[1],Xz=p[5]-p[2],Yx=p[6]-(p[0]+p[3])/2,Yy=p[7]-(p[1]+p[4])/2,Yz=p[8]-(p[2]+p[5])/2;let fx=-(Xy*Yz-Xz*Yy),fy=-(Xz*Yx-Xx*Yz),fz=-(Xx*Yy-Xy*Yx);const l=Math.hypot(fx,fy,fz)||1,xl=Math.hypot(Xx,Xy,Xz)||1;fx/=l;fy/=l;fz/=l;
 for(let i=0;i<2;i++){const h=i*3,k=(6+i)*3,a=(8+i)*3,mx=p[k]-(p[h]+p[a])/2,my=p[k+1]-(p[h+1]+p[a+1])/2,mz=p[k+2]-(p[h+2]+p[a+2])/2;let e=.015-(mx*fx+my*fy+mz*fz);if(e>0){e*=.5;p[k]+=fx*e;p[k+1]+=fy*e;p[k+2]+=fz*e;for(const o of [h,a]){p[o]-=fx*e*.5;p[o+1]-=fy*e*.5;p[o+2]-=fz*e*.5}}
  const s=(mx*Xx+my*Xy+mz*Xz)/xl;let r=Math.abs(s)-.1;if(r>0){r*=(s>0?-.4:.4)/xl;p[k]+=Xx*r;p[k+1]+=Xy*r;p[k+2]+=Xz*r}
  const bk=-((p[k]-p[h])*fx+(p[k+1]-p[h+1])*fy+(p[k+2]-p[h+2])*fz)-.16;if(bk>0){const w=bk*.4;p[k]+=fx*w;p[k+1]+=fy*w;p[k+2]+=fz*w;p[h]-=fx*w*.5;p[h+1]-=fy*w*.5;p[h+2]-=fz*w*.5}}}
function rdStep(D,it){const p=D.p,q=D.q,l=D.l;D.t+=1/60;for(let i=0;i<48;i++){const v=Math.max(-.2,Math.min(.2,(p[i]-q[i])*.99));q[i]=p[i];p[i]+=v-(i%3==1?.00272:0)}for(let k=0;k<it;k++)rdLinks(D);let mv=0;
 for(let i=0;i<16;i++){const a=i*3,r=RDR[i];
  if((D.t<.03||Math.abs(p[a]-l[a])>1e-3||Math.abs(p[a+2]-l[a+2])>1e-3||Math.abs(p[a+1]-l[a+1])>.02)&&inBox(p[a],p[a+2],p[a+1]+.02)){if(!inBox(p[a],l[a+2],l[a+1]+.02)){p[a+2]=l[a+2]}else if(!inBox(l[a],p[a+2],l[a+1]+.02)){p[a]=l[a]}else if(!inBox(l[a],l[a+2],l[a+1]+.02)){p[a]=l[a];p[a+1]=l[a+1];p[a+2]=l[a+2]}else{RDP.x=p[a];RDP.z=p[a+2];v2push(RDP,.03,p[a+1]-.02,.06,.01);if(Math.hypot(RDP.x-p[a],RDP.z-p[a+2])>.35){RDP.x=p[a]+(p[6]-p[a])*.25;RDP.z=p[a+2]+(p[8]-p[a+2])*.25}l[a]=p[a]=RDP.x;l[a+2]=p[a+2]=RDP.z;l[a+1]=p[a+1]}q[a]+=(p[a]-q[a])*.6;q[a+2]+=(p[a+2]-q[a+2])*.6}
  else{l[a]=p[a];l[a+1]=p[a+1];l[a+2]=p[a+2]}
  if(Math.abs(p[a]-D.fx[i])>.04||Math.abs(p[a+2]-D.fz[i])>.04||p[a+1]<D.fl[i]-.02){D.fx[i]=p[a];D.fz[i]=p[a+2];D.fl[i]=Math.max(D.y0-30,v2gnd(p[a],p[a+2],.02,Math.max(p[a+1],l[a+1]),.05))}
  const f=D.fl[i]+r;if(p[a+1]<f){const v=p[a+1]-q[a+1];p[a+1]=f;q[a+1]=f+Math.min(0,v)*.12;const k=D.t<.3&&i>7&&i<12?.6:.3;q[a]+=(p[a]-q[a])*k;q[a+2]+=(p[a+2]-q[a+2])*k}
  mv=Math.max(mv,Math.abs(p[a]-q[a])+Math.abs(p[a+1]-q[a+1])+Math.abs(p[a+2]-q[a+2]))}
 // a limb torn off behind a wall comes back to the body
 for(const c of RDL)if(c[2]===c[3]){const a=c[0]*3,b=c[1]*3;if(rdD(p,c[0],c[1])>c[2]*1.45+.03)for(let k=0;k<3;k++)q[b+k]=l[b+k]=p[b+k]=p[a+k]+(p[b+k]-p[a+k])*.3}
 D.st=mv<.0035?D.st+1:0;if(D.t>.9&&D.st>14||D.t>4.5)D.z=1}
function rdPose(b){const D=b.R,p=D.p,[A,B,X,Y,O,F,E,U]=RDV,[Qc,Qi,Qp,Ql,Qs,Qa]=RDQ,at=(v,i)=>v.set(p[i*3],p[i*3+1],p[i*3+2]),df=(v,i,j)=>v.set(p[i*3]-p[j*3],p[i*3+1]-p[j*3+1],p[i*3+2]-p[j*3+2]),g=b.g,S=RDL.T[4];
 const mx=(p[0]+p[3])/2,mz=(p[2]+p[5])/2;g.position.set(mx,Math.min(D.fl[0],p[1]),mz);
 at(A,3).add(at(B,4)).multiplyScalar(.5);df(X,4,3);Y.copy(A).sub(at(B,2));rdFr(Qc,X,Y);O.copy(A).sub(B.set(0,S[1],S[2]).applyQuaternion(Qc));Qi.copy(Qc).invert();b.body.quaternion.copy(Qc);b.body.position.copy(O).sub(g.position);
 const loc=(o,i)=>o.position.copy(at(B,i)).sub(O).applyQuaternion(Qi);
 df(U,1,0).normalize();at(A,0).add(at(B,1)).multiplyScalar(.5);Y.copy(at(B,2)).sub(A);rdFr(Qp,U,Y);b.pel.quaternion.copy(Qi).multiply(Qp);b.pel.position.copy(A).sub(O).applyQuaternion(Qi);
 for(let i=0;i<2;i++){df(Y,i,6+i);df(E,6+i,8+i);F.copy(E).negate().normalize().cross(X.copy(Y).negate().normalize()).addScaledVector(U,.18);loc(b.legs[i],i);rdFr(Ql,F,Y);b.legs[i].quaternion.copy(Qi).multiply(Ql);rdFr(Qs,F,E);b.knees[i].quaternion.copy(Ql.invert()).multiply(Qs);
  df(X,8+i,10+i).normalize();E.copy(X).cross(F);if(E.lengthSq()>1e-4){rdFr(Qa,F,E).multiply(rdF0);b.feet[i].quaternion.copy(Qs.invert()).multiply(Qa)}}
 df(X,4,3);at(A,3).add(at(B,4)).multiplyScalar(.5);Y.copy(at(B,5)).sub(A);rdFr(Qp,X,Y);b.head.quaternion.copy(Qi).multiply(Qp);b.arms.position.set(0,1.5,0);b.arms.rotation.set(0,0,0,'XYZ');
 for(let i=0;i<2;i++){const r=b.ar[1-i];r.u.position.copy(r.J.S);X.copy(r.J.E).sub(r.J.S).normalize();df(Y,12+i,3+i).applyQuaternion(Qi).normalize();r.u.quaternion.setFromUnitVectors(X,Y);X.copy(r.J.W).sub(r.J.E).normalize();df(Y,14+i,12+i).applyQuaternion(Qi).applyQuaternion(Qa.copy(r.u.quaternion).invert()).normalize();r.f.quaternion.setFromUnitVectors(X,Y);r.h.quaternion.slerp(Qa.set(0,0,0,1),.12)}
 if(D.t<.16){const v=1-D.t/.16;for(const [o,q] of D.o)o.quaternion.slerp(q,v)}}
function rdTick(dt){let n=0;for(const b of bots){const D=b.R;if(!D||D.z)continue;if(b.alive){rdOff(b);continue}n++;D.ac=Math.min(.05,D.ac+dt);let s=0;while(D.ac>=1/60&&s++<3){D.ac-=1/60;rdStep(D,n>3?4:7)}if(s)rdPose(b);
  if(D.t>.95&&!D.bl){D.bl=1;const p=D.p,x=(p[9]+p[12])/2,z=(p[11]+p[14])/2,y=floorAt(x,z,p[10]);if(p[7]-y<.6)dcl(x,y+.012,z,0,1,0,12+(Math.random()*2|0),RN(.9,1.35),0x5e0d0a,.88)}}}
function rdOff(b){if(!b.R)return;b.R=null;b.pel.position.set(0,.9,0);emoReset(b)}
// an explosion moves those who lie already
function rdBoom(q,own){RDB.x=q.x;RDB.y=q.y;RDB.z=q.z;RDB.t=performance.now()/1000;for(const b of bots){const D=b.R;if(!D||b.alive)continue;const p=D.p;if(Math.hypot(p[6]-q.x,p[7]-q.y,p[8]-q.z)>6)continue;D.z=0;D.st=0;D.t=Math.min(D.t,1);for(let i=0;i<16;i++){const x=p[i*3]-q.x,y=p[i*3+1]-q.y+.6,z=p[i*3+2]-q.z,d=Math.hypot(x,y,z)||1,f=4.5/(1+d*.6)/60;D.q[i*3]-=x/d*f;D.q[i*3+1]-=y/d*f;D.q[i*3+2]-=z/d*f}}}
