// ---- doors: leaves on hinges. They move, so they lie in small buffers of their own, but are drawn with the program of the map
// h.dor: p place of the opening, a way of its outer side, W h opening, l leaf, k models of the leaves, m 1 wood 2 metal, i/o how far they open in and out, s state at the start, c g the closet behind
function v2doors(h,B,L){const D=h.dor;if(!D||!D.length)return null;const {LV,LN,LB,LU,LX,lT,lM,v0,t0,lib,nl,nL,FX,FT}=L,dl=v2sec(h,B,'dL'),nq=h.s.dL[1],[rw,cl]=h.dg,M={},out=[];let nv=0,big=0,lq=0;
 const mod=(k,l,H)=>M[k]||(M[k]=(()=>{const n=lib[k],a=v0[k],o={k,n,P:LV.slice(a*3,(a+n)*3),N:LN.slice(a*3,(a+n)*3),T:LB.slice(a*6,(a+n)*6),U:LU.slice(a*2,(a+n)*2),C:new Uint8Array(n*6),G:new Float32Array(n*2),I:new Uint8Array(n)};
  for(let v=0;v<n;v++){for(let j=0;j<3;j++)o.C[v*6+j]=lT[j*nL+a+v];o.C[v*6+3]=lM[a+v];o.C[v*6+4]=(lM[nL+a+v]&3)*3;o.C[v*6+5]=lM[2*nL+a+v]|32;const x=Math.max(0,Math.min(cl-1.001,(o.P[v*3]-.03)/(l-.12)*(cl-1))),y=Math.max(0,Math.min(rw-1.001,(o.P[v*3+1]-.1)/(H-.2)*(rw-1))),i=Math.floor(x),j=Math.floor(y);o.G[v*2]=x-i;o.G[v*2+1]=y-j;o.I[v]=(o.P[v*3+2]<0?rw*cl:0)+j*cl+i}return o})());
 for(const d of D){const c=Math.cos(d.a),s=Math.sin(d.a),q={i:out.length,x:d.p[0],y:d.p[1],z:d.p[2],A:d.a,nx:s,nz:c,W:d.W,h:d.h,l:d.l,m:d.m,ai:d.i,ao:d.o,s:d.s,c:d.c,g:d.c?d.g:-1,t:d.t,L:[],v:nv,n:0,a:0,a0:0,a1:0,p:1,to:0,w:0,gh:0,dy:1};
  d.k.forEach((k,j)=>{const e=j?-1:1,m=mod(k,d.l,d.h);q.L.push({M:m,s:e,x:q.x-e*c*(d.W/2-.03),z:q.z+e*s*(d.W/2-.03),v:nv,k:0,q:lq});nv+=m.n;q.n+=m.n;lq+=6*rw*cl});big=Math.max(big,q.n);out.push(q)}
 // triangles: near, middle and far looks of all doors one after another
 const T=[],R_=new Int32Array(out.length*6);let nt=0;const rng=(k,f)=>f&&FX?[FX[f-1],FT[f-1][k]*3,FT[f-1][k+1]*3]:[LX,t0[k]*3,(t0[k]+lib[nl+k])*3];for(let f=0;f<3;f++)for(const d of out)for(const q of d.L){const r=rng(q.M.k,f);nt+=r[2]-r[1]}
 const X=new Uint32Array(nt);let w=0;for(let f=0;f<3;f++)for(const d of out){const o=d.i*6+f*2;R_[o]=w;for(const q of d.L){const [G,a,b]=rng(q.M.k,f);for(let t=a;t<b;t+=3){X[w++]=G[t]+q.v;X[w++]=G[t+(q.s>0?1:2)]+q.v;X[w++]=G[t+(q.s>0?2:1)]+q.v}}R_[o+1]=w-R_[o]}
 const bb=new Float32Array(out.length*6);out.forEach((d,i)=>{const e=d.W/2+d.l;bb.set([d.x-e,d.y,d.z-e,d.x+e,d.y+d.h,d.z+e],i*6)});const buf=new ArrayBuffer(big*32);
 return{D:out,nv,X,R:R_,bb,dl,nq,rw,cl,F:new Float32Array(buf),I8:new Int8Array(buf),U8:new Uint8Array(buf),I16:new Int16Array(buf),g:new Float32Array(2*rw*cl*4),V:new Int16Array(out.length),nV:0,R0:new Int32Array(out.length*2),n0:0}}
// corners of one door as it stands now
function v2dput(m,d){const R_=m.dr,{F,I8,U8,I16,dl,nq,g}=R_,[sx,sy,sz]=m.sun,K=R_.rw*R_.cl,cl=R_.cl,u=d.a>0?d.a/d.ai:d.a<0?-d.a/d.ao:0,p1=d.a>0?2*K:4*K;let w=0;
 for(const q of d.L){const M=q.M,t=d.A+d.a*q.s,c=Math.cos(t),s=Math.sin(t),e=q.s,mx=(c*sx-s*sz)*e*127,my=sy*127,mz=(s*sx+c*sz)*127,{P,N,T,U,C,G,I}=M;for(let i=0;i<2*K;i++)for(let j=0;j<4;j++){const o=j*nq+q.q+i;g[i*4+j]=dl[o]+(dl[o+p1]-dl[o])*u}
  for(let v=0;v<M.n;v++,w++){const i=v*3,x=P[i]*e,z=P[i+2],o=w*8,b=w*32,r=v*6,nx=N[i]*e,nz=N[i+2];F[o]=q.x+x*c+z*s;F[o+1]=d.y+P[i+1];F[o+2]=q.z-x*s+z*c;let a=nx*c+nz*s,y=N[i+1],f=nz*c-nx*s;const l=127/(Math.abs(a)+Math.abs(y)+Math.abs(f)||1);a*=l;y*=l;if(f<0){const k=a;a=(127-Math.abs(y))*(a<0?-1:1);y=(127-Math.abs(k))*(y<0?-1:1)}I8[b+12]=Math.round(a);I8[b+13]=Math.round(y);
   I8[b+14]=T[r]*mx+T[r+1]*my+T[r+2]*mz;I8[b+15]=T[r+3]*mx+T[r+4]*my+T[r+5]*mz;I16[w*16+8]=U[v*2];I16[w*16+9]=U[v*2+1];const k=I[v]*4,h=G[v*2],n=G[v*2+1],k2=k+cl*4;for(let j=0;j<4;j++)U8[b+20+j]=(g[k+j]*(1-h)+g[k+4+j]*h)*(1-n)+(g[k2+j]*(1-h)+g[k2+4+j]*h)*n;
   const ps=C[r+4];for(let j=0;j<3;j++)U8[b+24+j]=Math.min(255,ps?C[r+j]*d.t[ps-3+j]/196:C[r+j]);U8[b+27]=0;U8[b+28]=U8[b+29]=C[r+3];U8[b+30]=C[r+5]}}
 GL2.bindBuffer(GL2.ARRAY_BUFFER,R_.vb);GL2.bufferSubData(GL2.ARRAY_BUFFER,d.v*32,U8,0,w*32);d.dy=0}
// turns the leaves: a>0 inwards
function v2dset(m,d,a){d.a=a;d.dy=1;const B=m.BX,op=Math.abs(a)>1.05?1:0;for(const q of d.L){const t=d.A+a*q.s,c=Math.cos(t),s=Math.sin(t),r=q.s*(d.l/2-.028),o=q.k*12;B[o]=q.x+r*c;B[o+1]=q.z-r*s;B[o+4]=c;B[o+5]=s;m.dq[q.k-m.nd]=d.gh?2:op;v2dmark(q,t,d.y)}}
// is the place behind a closed door
const v2din=(c,x,y,z)=>x>c[0]-.05&&x<c[1]+.05&&z>c[4]-.05&&z<c[5]+.05&&y>c[2]-.3&&y<c[3]+.1;
const V2DS={t:0,b:null,ev:[],n:0,th:0,tp:0,hd:null};let V2TL=-1;// leaf touched by the last push
function v2dgo(d,to,by,quiet){const m=V2.m;if(d.to===to&&!(to&&d.p<1&&d.a1===0))return;const a1=to>0?d.ai:to<0?-d.ao:0;d.to=to;d.a0=d.a;d.a1=a1;d.p=0;d.w=0;d.gh=0;if(quiet){d.p=1;v2dset(m,d,a1);return}
 const q={x:d.x,y:d.y,z:d.z};if(to)sbPlay(d.m==2?'doorM':'doorW',q,.62,RJ(.07),0,5,38);if(by&&by.isP){heard(d.x,d.z,0,14);V2DS.ev.push([d.i,to,++V2DS.n]);if(V2DS.ev.length>10)V2DS.ev.shift()}}
// opens away from the one who does it
function v2duse(d,p,by){if(d.to){v2dgo(d,0,by);return}const o=(p.x-d.x)*d.nx+(p.z-d.z)*d.nz>0;v2dgo(d,o?(d.ai?1:-1):(d.ao?-1:1),by)}
function v2dreset(){const m=V2.m;if(!m||!m.dr)return;for(const d of m.dr.D){d.to=d.s;d.p=1;d.w=0;d.gh=0;v2dset(m,d,d.s>0?d.ai:d.s<0?-d.ao:0)}V2DS.b=null;V2DS.ev=[]}
function v2dkey(){const d=V2DS.b;if(d&&P.alive&&state==='play'){V2DS.tp=2;v2duse(d,P,P)}}
// a finger on a door: the leaf under this place of the screen, if it is near and nothing stands before it
function v2dtap(x,y){const m=V2.m;if(!m||!m.dr||!P.alive||state!=='play')return null;const r=R.domElement.getBoundingClientRect(),v=new THREE.Vector3((x-r.left)/r.width*2-1,1-(y-r.top)/r.height*2,.5).unproject(cam).sub(cam.position).normalize(),o=cam.position,B=m.BX;let best=null,bt=3.6;
 for(const d of m.dr.D){if(Math.abs(d.x-o.x)>6||Math.abs(d.z-o.z)>6||Math.abs(d.y+1-o.y)>4)continue;for(const q of d.L){const k=q.k*12,c=B[k+4],s=B[k+5],X=o.x-B[k],Z=o.z-B[k+1],O=[X*c-Z*s,o.y-(B[k+6]+B[k+7])/2,X*s+Z*c],D=[v.x*c-v.z*s,v.y,v.x*s+v.z*c],H=[B[k+2]+.05,(B[k+7]-B[k+6])/2+.05,B[k+3]+.10];let a=0,b=bt;for(let i=0;i<3&&a<=b;i++){if(Math.abs(D[i])<1e-6){if(Math.abs(O[i])>H[i])a=1e9;continue}const u=(-H[i]-O[i])/D[i],w=(H[i]-O[i])/D[i];a=Math.max(a,Math.min(u,w));b=Math.min(b,Math.max(u,w))}if(a<=b&&a<bt){bt=a;best=d}}}
 if(!best)return null;const h=v2ray(o.x,o.y,o.z,v.x,v.y,v.z,bt);if(h>=0&&h<bt-.2&&!best.L.some(q=>q.k===RH.b))return null;V2DS.tp=2;v2duse(best,P,P);return best}
// what other players did with the doors: [door, state, number]
function v2dnet(id,L){const m=V2.m;if(!m||!m.dr||!Array.isArray(L))return;const S=V2DS.sn=V2DS.sn||{};let k=S[id]||0;for(const e of L.slice(-10)){if(!Array.isArray(e)||!(e[2]>k))continue;k=e[2];const d=m.dr.D[e[0]];if(d&&(e[1]===0||e[1]===1||e[1]===-1))v2dgo(d,e[1])}S[id]=k}
// how deep a round person stands in the leaves of a door
function v2dhit(m,d,x,z,r){const B=m.BX;let e=0;for(const q of d.L){const o=q.k*12,dx=x-B[o],dz=z-B[o+1],u=Math.abs(dx*B[o+4]-dz*B[o+5])-B[o+2],v=Math.abs(dx*B[o+5]+dz*B[o+4])-B[o+3];if(u>r||v>r)continue;const g=u<0&&v<0?r-Math.max(u,v):r-Math.hypot(Math.max(0,u),Math.max(0,v));if(g>e)e=g}return e}
function v2dtick(dt){const m=V2.m;if(!m||!m.dr)return;const D=m.dr.D;
 for(const d of D){if(d.p>=1)continue;const T=d.a1?.5:.42;let left=dt;while(left>0&&d.p<1){const s=Math.min(left,.02);left-=s;const a=d.a,p0=d.p;d.p=Math.min(1,d.p+s/T);const u=d.p,k=d.a1?1-(1-u)*(1-u)*(1-u*.35):u*u*(1.6-.6*u);v2dset(m,d,d.a0+(d.a1-d.a0)*k);if(d.gh)continue;
   // people in the way are pushed; who has no room stops the leaf
   let bad=null;for(const e of ents()){if(!e.alive||e.remote)continue;const q=ep(e);if(!e.isP&&Math.abs(d.a)>1.05)continue;if(Math.abs(q.x-d.x)>d.W+.9||Math.abs(q.z-d.z)>d.W+.9||q.y>d.y+d.h||q.y+1.7<d.y)continue;const r=e.isP?.33:.3;if(v2dhit(m,d,q.x,q.z,r)<=0)continue;const x=q.x,z=q.z;v2push(q,r+.01,q.y);if(v2dhit(m,d,q.x,q.z,r)>.07||Math.hypot(q.x-x,q.z-z)>.4){q.x=x;q.z=z;bad=e;break}}
   if(bad){d.p=p0;v2dset(m,d,a);d.w+=s;if(d.w>.9){d.w=0;const q=ep(bad);if(d.a1&&d.c&&v2din(d.c,q.x,q.y+1,q.z)){d.gh=1;v2dset(m,d,a)}else{const t=d.a1?0:d.a0>0?1:-1;d.to=t;d.a0=d.a;d.a1=t>0?d.ai:t<0?-d.ao:0;d.p=0}}break}}
  if(d.p>=1){if(d.gh){d.gh=0;v2dset(m,d,d.a)}if(!d.a1)sbPlay(d.m==2?'dshutM':'dshutW',d,.7,RJ(.07),0,5,42)}}
 // bots open what stands in their way
 if((V2DS.t-=dt)<=0){V2DS.t=.1;for(const b of bots){if(!b.on||!b.alive||b.remote||!b.tgt)continue;const q=b.g.position;for(const d of D){if(d.to)continue;const dx=q.x-d.x,dz=q.z-d.z;if(Math.abs(dx)>2.3||Math.abs(dz)>2.3||Math.abs(q.y-d.y)>1.2)continue;const s0=dx*d.nx+dz*d.nz;if(Math.abs(s0)>1.7)continue;let x=q.x,z=q.z,a=s0;const P_=b.path&&b.path.length?b.path:[b.tgt];for(let k=0;k<P_.length&&k<3;k++){const n=P_[k],e=(n.x-d.x)*d.nx+(n.z-d.z)*d.nz;if(a*e<=0&&a!==e){const t=a/(a-e),u=(x+(n.x-x)*t-d.x)*d.nz-(z+(n.z-z)*t-d.z)*d.nx;if(Math.abs(u)<d.W/2+.45){v2duse(d,q,b);break}}x=n.x;z=n.z;a=e;if(Math.abs(e)>2.2)break}}}
  // the door the player can reach
  let best=null,bs=.42;if(!touch&&P.alive&&state==='play'){const fx=-Math.sin(P.yaw),fz=-Math.cos(P.yaw),see=(d,x,z)=>{const dx=x-P.x,dz=z-P.z,l=Math.hypot(dx,dz);if(l>1.95)return;const c=l<.45?.9:(dx*fx+dz*fz)/l,s=c-l*.18+(l<.45?.2:0);if(c>.45&&s>bs){bs=s;best=d}};for(const d of D){if(Math.abs(d.x-P.x)>3.2||Math.abs(d.z-P.z)>3.2||Math.abs(d.y-P.y)>1.3)continue;see(d,d.x,d.z);const B=m.BX;for(const q of d.L)see(d,B[q.k*12],B[q.k*12+1])}}V2DS.b=best}
 // who walks against a closed door and never opened one is told how
 const k=V2DS.hd;V2DS.hd=null;if(V2DS.tp<2&&k!=null&&k>=m.nd){const d=D.find(d=>d.L.some(q=>q.k===k));if(d&&!d.to&&d.p>=1&&(V2DS.th+=dt)>.45){V2DS.th=-8;V2DS.tp++;say(touch?'Торкнись дверей, щоб відчинити':'E — відчинити двері',2200)}}else V2DS.th=V2DS.th>0?Math.max(0,V2DS.th-dt*2):Math.min(0,V2DS.th+dt)}
// marks on a leaf turn together with it
const V2DL={n:0,l:null,P:null};
function v2dmark(q,t,y0){const L=V2DL;if(!L.n)return;const c=Math.cos(t),s=Math.sin(t),A=FXD.A;let ch=0;for(let i=0;i<L.l.length;i++){if(L.l[i]!==q)continue;const o=i*6,u=L.P[o],v=L.P[o+2],a=L.P[o+3],b=L.P[o+5];A.aP.array[i*4]=q.x+u*c+v*s;A.aP.array[i*4+2]=q.z-u*s+v*c;A.aV.array[i*3]=a*c+b*s;A.aV.array[i*3+2]=b*c-a*s;ch=1}if(ch)A.aP.needsUpdate=A.aV.needsUpdate=true}
function v2dcl(i,x,y,z,nx,nz){const m=V2.m,L=V2DL;if(!L.l){L.l=new Array(FXD.n).fill(null);L.P=new Float32Array(FXD.n*6)}L.l[i]=null;if(!m||!m.dr)return;const B=m.BX;for(const d of m.dr.D){if(Math.abs(x-d.x)>d.W+.2||Math.abs(z-d.z)>d.W+.2||y<d.y-.1||y>d.y+d.h+.1)continue;for(const q of d.L){const o=q.k*12,dx=x-B[o],dz=z-B[o+1],c=B[o+4],s=B[o+5];if(Math.abs(dx*c-dz*s)>B[o+2]+.05||Math.abs(dx*s+dz*c)>B[o+3]+.05)continue;const X=x-q.x,Z=z-q.z;L.l[i]=q;L.P.set([X*c-Z*s,0,X*s+Z*c,nx*c-nz*s,0,nx*s+nz*c],i*6);L.n++;return}}}
