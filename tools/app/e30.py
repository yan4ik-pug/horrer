# bullets and marks lie on what is seen; small sharp marks cut at the edges; less smoke; calmer sharpness
sub("const add=(t,x,nx,ny,nz,mx,my,mz,w)=>{const h=BHP[n]||(BHP[n]={});h.t=t;","const add=(t,x,nx,ny,nz,mx,my,mz,w)=>{const h=BHP[n]||(BHP[n]={});h.o=null;h.e=1;h.z=0;h.t=t;")
sub("h.w=w;BHL[n++]=h};\n if(BM.m){","""h.w=w;return BHL[n++]=h};
 // new maps: triangles, doors, water. Behind the first thing the bodies count too, because what nobody can see was left out of the triangles
 if(BM.m&&BM.m.tr){const m=BM.m,N={},E={},x=d.x,y=d.y,z=d.z,A=V2HA;let tc=0,c=0;for(let g=0;g<8&&c<2.3;g++){const t=v2tri(o.x,o.y,o.z,x,y,z,tc,far),k=V2HI.k,f=V2HI.f,lim=t<0?far:t,r=v2ray(o.x+x*tc,o.y+y*tc,o.z+z*tc,x,y,z,lim-tc,0,0,g?0:m.nd);
   if(r>=0&&(RHT.b>=m.nd||r+tc<lim-.3)){const b=RHT.b;v2clip(m,b,o.x,o.y,o.z,x,y,z);const e=RI.t1;v2n(m,b,RI.a,N);v2n(m,b,RI.b,E);const h=add(r+tc,b<m.nd?1e9:e,N.x,N.y,N.z,E.x,E.y,E.z,b);if(b<m.nd){h.z=1;break}c+=.15;tc=e+.002;continue}
   const w=v2sea(o,d,lim);if(w>tc){add(w,1e9,0,1,0,0,-1,0,-2);break}if(t<0)break;
   v2trn(k,f,N);const q=v2tri(o.x,o.y,o.z,x,y,z,t+1e-4,t+2.6,1);let e=1e9,j=-1;for(let i=0;i<q;i++)if(A.k[i]==k&&A.s[i]<0&&A.t[i]<e){e=A.t[i];j=i}
   if(j>=0)v2trn(k,A.f[j],E);else{const b=v2bod(o.x+x*(t+.03),o.y+y*(t+.03),o.z+z*(t+.03),.01);if(b>=0){v2clip(m,b,o.x,o.y,o.z,x,y,z);e=Math.max(t+.03,RI.t1)}else e=k<0?1e9:t+.05;E.x=x;E.y=y;E.z=z}
   const h=add(t,e,N.x,N.y,N.z,E.x,E.y,E.z,0);h.e=j>=0?1:0;h.o=v2trs(k,f,o.x+x*(t+.03),o.y+y*(t+.03),o.z+z*(t+.03),h.ob||(h.ob=V2TO()));c+=(PENC[h.o.v2s.k]||PENC.stone)(e-t);if(e>1e8)break;tc=e+.002}BHL.length=n;return BHL}
 if(BM.m){""")
sub("function bulFx(o,d,t,x,y,z,w,big,k){BIN.set(x,y,z);BIO.object=bulOb(w);","function bulFx(o,d,t,x,y,z,w,big,k,ob){BIN.set(x,y,z);BIO.object=ob||bulOb(w);")
sub("if(!h)break;if(T<out)continue;const kd=surf(bulOb(h.w)).k,","if(!h)break;if(T<out)continue;if(h.z)return T;const kd=surf(h.o||bulOb(h.w)).k,")
sub("bulFx(o,d,T,hx,hy,hz,h.w,big*(n?.8:1),n?4:k);","bulFx(o,d,T,hx,hy,hz,h.w,big*(n?.8:1),n?4:k,h.o);")
sub("&&!(BM.m&&BM.m.BX[h.w*12+9]==3)&&fl<.24","&&!(h.o?h.o.v2s.m==3||h.o.v2s.m==5:BM.m&&BM.m.BX[h.w*12+9]==3)&&fl<.24")
sub("{const y=H[m];if(y.w<0)return T;if(y.x>x){c+=(PENC[surf(bulOb(y.w)).k]||PENC.stone)","{const y=H[m];if(y.w<0||y.z)return T;if(y.x>x){c+=(PENC[surf(y.o||bulOb(y.w)).k]||PENC.stone)")
sub("if(k<4)bulFx(o,d,x,E_.mx,E_.my,E_.mz,wx,big*1.15,4)}","if(k<4&&E_.e)bulFx(o,d,x,E_.mx,E_.my,E_.mz,wx,big*1.15,4,E_.o)}")
sub("w=wallRay(o,d,e?e.distance:far);return w&&","w=seeRay(o,d,e?e.distance:far);return w&&")
sub("const h=wallRay(V1.copy(p),V2.set(d.x,d.y-.12,d.z).normalize(),3.4);","const h=seeRay(V1.copy(p),V2.set(d.x,d.y-.12,d.z).normalize(),3.4);")
sub("const h=wallRay(a,dv,70),hit=t.isP?end:null","const h=seeRay(a,dv,70),hit=t.isP?end:null")
# bots neither see nor hit the player through things that are seen but have no body
sub("function botShotFx(b,p,end,t){","""const botBlk=(b,p)=>BM.m&&v2blk(p.x,p.y+1.66-.45*(b.crv||0),p.z,P.x,P.y+1.5-.55*P.cr,P.z)&&v2blk(p.x,p.y+1.66-.45*(b.crv||0),p.z,P.x,P.y+1-.35*P.cr,P.z);
function botShotFx(b,p,end,t){""")
sub("{bd=dd;best=e}}\n  if(best!==b.target){","{bd=dd;best=e}}\n  if(best&&best.isP&&botBlk(b,p))best=null;\n  if(best!==b.target){")
sub("if(Math.random()<chance)hurt(t,","if(Math.random()<chance&&!(t.isP&&botBlk(b,p)))hurt(t,")
# marks: cut at the edge of the surface; the picture turns, the square does not
sub("function dcl(x,y,z,nx,ny,nz,c,size,col,op,rot=Math.random()*6.283){if(ny>.9&&y<.022)y=.022;const i=dcI++%FXD.n,A=FXD.A;","function dcl(x,y,z,nx,ny,nz,c,size,col,op,rot=Math.random()*6.283){if(ny>.9&&y<.022&&y>-.02)y=.022;if(c<14)rot=Math.round(rot/1.5708)*1.5708;const K=v2mfit(x,y,z,nx,ny,nz,size*(c>14?.36:.5)),q6=v=>Math.round(Math.max(0,Math.min(1,v))*63);if(K[0]+K[1]<.1||K[2]+K[3]<.1)return;const i=dcI++%FXD.n,A=FXD.A;")
sub("A.aQ.array.set([c,rot,-1,-1],i*4)","A.aQ.array.set([c,rot,-1-q6(K[0])*64-q6(K[1]),-1-q6(K[2])*64-q6(K[3])],i*4)")
sub("vec2 k=vec2(q.x*c-q.y*s,q.x*s+q.y*c)*aP.w;\n","""vec2 k=vec2(q.x*c-q.y*s,q.x*s+q.y*c)*aP.w;
if(aQ.z<0.){vec2 a=-1.-aQ.zw;q=mix(-floor(a/64.),mod(a,64.),step(0.,q))/63.*(aQ.x>14.5?.36:.5);k=q*aP.w;vU=r.xy+(vec2(q.x*c-q.y*s,q.x*s+q.y*c)+.5)*r.zw;}
""")
sub("(S_.k=='stone'?RN(.2,.3):RN(.13,.18))*big,tint(S_.k=='metal'?1.5:1.32)","(S_.k=='stone'?RN(.15,.21):S_.k=='wood'?RN(.13,.17):RN(.12,.15))*big,tint(S_.k=='metal'?1.5:1.32)")
# dust: one short cloud and a thin rest; a burst into one place does not make a fog
sub("else{const st=S_.k=='stone',col=st?tint(1.62):tint(1.4);fxp(Math.random()*4|0,x,y,z,{...jt(4.6,.6),dr:9,life:.24,s0:.1*big,s1:.5*big,op:.95,col,pw:.8});if(k<3)for(let i=0;i<(st?3:2);i++)fxp(Math.random()*4|0,x,y,z,{...jt(RN(.6,1.9),.55),vy:n.y*1.2+RN(-.1,.6),dr:3.2,g:-.12,life:RN(.6,1.15),s0:.14*big,s1:RN(.55,.95)*big,op:st?.6:.4,col,vr:RN(-.8,.8),pw:1.3});",
"else{const st=S_.k=='stone',col=st?tint(1.62):tint(1.4),tn=performance.now(),far_=(q.x-cam.position.x)**2+(q.z-cam.position.z)**2>90;fxp(Math.random()*4|0,x,y,z,{...jt(4.6,.6),dr:9,life:.2,s0:.08*big,s1:.34*big,op:.8,col,pw:.9});if(k<3&&(tn-(impact.t||0)>150||far_)){impact.t=tn;for(let i=0;i<(st?2:1);i++)fxp(Math.random()*4|0,x,y,z,{...jt(RN(.7,2),.5),vy:n.y*1.2+RN(-.1,.5),dr:3.2,g:-.1,life:RN(.4,.75),s0:.1*big,s1:RN(.34,.56)*big,op:st?.42:.3,col,vr:RN(-.8,.8),pw:1.4})}")
