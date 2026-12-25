// ===== big maps built of ready models: baked light, houses, floors and stairs =====
// m/{i}.json holds walls, models, their copies, lists for drawing, ways, bodies and light for moving things; m/{i}l.jpg, m/{i}g.jpg the light; t2/ the surfaces
const GL2=R.capabilities.isWebGL2&&'DecompressionStream' in window?R.getContext():null,V2={m:null,want:-1,lay:[],pg:0,bad:{},pr:null,by:{},im:{},z:1};
const V2T={i1:Int8Array,u1:Uint8Array,i2:Int16Array,u2:Uint16Array,i4:Int32Array,u4:Uint32Array,f4:Float32Array};
// depth of the relief of every surface in metres
const V2D={plaster:.007,brick:.014,ashlar:.018,rubble:.045,pave:.02,sand:.02,dirt:.022,wood:.011,pwood:.007,metal:.004,corr:.03,cloth:.004,tiles:.007,conc:.007,plain:0,atl:.004,brickr:.014,slab:.018,cont:.006,asph:.008,gravel:.03,plate:.008,atlp:.004,metalp:.004,corrp:.03,water:0,snow:.024,rock:.05,brickw:.014,atlb:.004,zel:.003,carv:.012,roofg:.03,grass:.02,terra:.006,atlo:.004,moss:.02,later:.02,relief:.03,pavem:.02,mud:.02,bark:.02,thatch:.02,atlj:.004,castle:.026,cobble:.028,rooft:.03,oak:.012,atlc:.004};
const V2F=[.12,400,60,330];
function v2sec(h,B,k){const [o,r,c,t,d]=h.s[k],n=r*c,A=new V2T[t](n),w=A.BYTES_PER_ELEMENT,U=new Uint8Array(A.buffer);for(let p=0;p<w;p++){const q=o+p*n;for(let e=0,j=p;e<n;e++,j+=w)U[j]=B[q+e]}
 if(d)for(let i=0;i<c;i++)for(let e=i*r+1,z=(i+1)*r;e<z;e++)A[e]+=A[e-1];return A}
function v2idx(A,r,t0,n,O,o){let m=0;for(let t=t0;t<t0+n;t++)for(let c=0;c<3;c++){const x=m+A[c*r+t];if(x>m)m=x;O[o++]=x}}
// corners and triangles of the whole map in two buffers, 32 bytes a corner; triangles lie by the lists they are drawn with
async function v2geo(h,B,sun,br){const S=k=>v2sec(h,B,k),Q=k=>h.s[k][1],lib=S('lib'),nl=Q('lib'),iB=S('iB'),ni=Q('iB'),nA=Q('aP'),tA=Q('aI');let nv=nA,nt=tA;const fr=h.s.lib[2]>4,ch0=S('ch'),nc0=Q('ch');for(let k=0;k<ni;k++){const m=iB[k];nv+=lib[m];nt+=lib[nl+m]+lib[2*nl+m]+(fr?lib[4*nl+m]+lib[5*nl+m]+lib[6*nl+m]:0)}if(fr)for(let c=0;c<nc0;c++)nt+=ch0[nc0+c]*2+ch0[2*nc0+c];
 const buf=new ArrayBuffer(nv*32),F=new Float32Array(buf),I8=new Int8Array(buf),U8=new Uint8Array(buf),I16=new Int16Array(buf),U16=new Uint16Array(buf),IX=new Uint32Array(nt*3),[sx,sy,sz]=sun;await br();
 const ch=S('ch'),nc=Q('ch'),bb=new Float32Array(nc*6);for(let c=0;c<nc;c++)for(let j=0;j<6;j++)bb[c*6+j]=j<3?1e9:-1e9;
 {const P=S('aP'),N=S('aN'),U=S('aU'),L=S('aL'),T=S('aT'),M=S('aM');for(let v=0;v<nA;v++){const f=v*8,b=v*32,s=v*16,l=M[v];F[f]=P[v]/128;F[f+1]=P[nA+v]/128;F[f+2]=P[2*nA+v]/128;I8[b+12]=N[v];I8[b+13]=N[nA+v];I16[s+8]=U[v];I16[s+9]=U[nA+v];U16[s+10]=L[v];U16[s+11]=L[nA+v];U8[b+24]=T[v];U8[b+25]=T[nA+v];U8[b+26]=T[2*nA+v];U8[b+27]=T[3*nA+v];U8[b+28]=l;U8[b+29]=M[nA+v]==255?l:M[nA+v];U8[b+30]=M[2*nA+v]}}
 await br();const WI=new Uint32Array(tA*3);v2idx(S('aI'),tA,0,tA,WI,0);
 // how the sun lies along the picture on a surface: shade of the relief
 const rel=(P,sP,U,sU,a,b,c,O)=>{const x1=P[b*sP]-P[a*sP],y1=P[b*sP+1]-P[a*sP+1],z1=P[b*sP+2]-P[a*sP+2],x2=P[c*sP]-P[a*sP],y2=P[c*sP+1]-P[a*sP+1],z2=P[c*sP+2]-P[a*sP+2],u1=(U[b*sU]-U[a*sU])/512,v1=(U[b*sU+1]-U[a*sU+1])/512,u2=(U[c*sU]-U[a*sU])/512,v2=(U[c*sU+1]-U[a*sU+1])/512,D=u1*v2-u2*v1;if(Math.abs(D)<1e-9)return 0;const q=1/D;O[0]=(x1*v2-x2*v1)*q;O[1]=(y1*v2-y2*v1)*q;O[2]=(z1*v2-z2*v1)*q;O[3]=(x2*u1-x1*u2)*q;O[4]=(y2*u1-y1*u2)*q;O[5]=(z2*u1-z1*u2)*q;for(const o of [0,3]){const l=Math.hypot(O[o],O[o+1],O[o+2])||1;O[o]/=l;O[o+1]/=l;O[o+2]/=l}return 1},O=new Float64Array(6);
 const U2=I16.subarray(8);for(let t=0;t<tA*3;t+=3){const a=WI[t],b=WI[t+1],c=WI[t+2];if(!rel(F,8,U2,16,a,b,c,O))continue;const u=Math.round((O[0]*sx+O[1]*sy+O[2]*sz)*127),v=Math.round((O[3]*sx+O[4]*sy+O[5]*sz)*127);for(const i of [a,b,c]){I8[i*32+14]=u;I8[i*32+15]=v}}
 await br();
 // models
 const nL=Q('lP'),tL=Q('lI'),v0=new Int32Array(nl+1),t0=new Int32Array(nl+1);for(let m=0;m<nl;m++){v0[m+1]=v0[m]+lib[m];t0[m+1]=t0[m]+lib[nl+m]+lib[2*nl+m]}
 const LV=new Float32Array(nL*3),LN=new Float32Array(nL*3),LB=new Float32Array(nL*6),LU=new Int16Array(nL*2),LX=new Uint32Array(tL*3),lT=S('lT'),lM=S('lM');
 {const P=S('lP'),N=S('lN'),U=S('lU'),I=S('lI');for(let m=0;m<nl;m++){const q=1/lib[3*nl+m];for(let v=v0[m];v<v0[m+1];v++){LV[v*3]=P[v]*q;LV[v*3+1]=P[nL+v]*q;LV[v*3+2]=P[2*nL+v]*q;let x=N[v]/127,y=N[nL+v]/127,z=1-Math.abs(x)-Math.abs(y);if(z<0){const a=x;x=(1-Math.abs(y))*(x<0?-1:1);y=(1-Math.abs(a))*(y<0?-1:1)}const l=1/Math.hypot(x,y,z);LN[v*3]=x*l;LN[v*3+1]=y*l;LN[v*3+2]=z*l;LU[v*2]=U[v];LU[v*2+1]=U[nL+v]}v2idx(I,tL,t0[m],t0[m+1]-t0[m],LX,t0[m]*3)}
  await br();for(let m=0;m<nl;m++){const o=v0[m];for(let t=t0[m]*3;t<t0[m+1]*3;t+=3){const a=LX[t]+o,b=LX[t+1]+o,c=LX[t+2]+o;if(!rel(LV,3,LU,2,a,b,c,O))continue;for(const i of [a,b,c])for(let j=0;j<6;j++)LB[i*6+j]=O[j]}}}
 await br();
 // copies
 const iA=S('iA'),iT=S('iT'),iO=S('iO'),iL=S('iL'),nM=Q('iL'),i1=S('i1'),n1=Q('i1'),iV=S('iV'),nV=Q('iV'),cv=new Int32Array(ni),cd=new Int8Array(ni),A=new Float64Array(12),tc=new Float64Array(9);let w=nA,vi=0,o1=0;
 for(let k=0;k<ni;k++){const m=iB[k],cl=iB[ni+k],mode=iB[2*ni+k],lx=iB[3*ni+k],n=lib[m],a0=v0[m];cv[k]=w;for(let j=0;j<12;j++)A[j]=iA[j*ni+k];const [a,b,c,X,d,e,f,Y,g,h_,i_,Z]=A,c0=e*i_-f*h_,c1=f*g-d*i_,c2=d*h_-e*g,c3=c*h_-b*i_,c4=a*i_-c*g,c5=b*g-a*h_,c6=b*f-c*e,c7=c*d-a*f,c8=a*e-b*d,det=a*c0+b*c1+c*c2,sg=det<0?-1:1,sc=1/Math.cbrt(Math.abs(det));cd[k]=sg;
  const mx=(a*sx+d*sy+g*sz)*sc*127,my=(b*sx+e*sy+h_*sz)*sc*127,mz=(c*sx+f*sy+i_*sz)*sc*127,ux=Math.round(iO[k]*512),uy=Math.round(iO[ni+k]*512);for(let j=0;j<9;j++)tc[j]=iT[(j%3)*ni+k]/196*(j<3?1:iT[j*ni+k]/196);
  const C=mode==0?[0,1,2,3,4,5,6,7,8,9,10,11].map(j=>iL[j*nM+lx]):null,B0=cl*6;
  for(let v=0;v<n;v++,w++){const l=a0+v,p=l*3,x=LV[p],y=LV[p+1],z=LV[p+2],wx=a*x+b*y+c*z+X,wy=d*x+e*y+f*z+Y,wz=g*x+h_*y+i_*z+Z,o=w*8,B_=w*32,s=w*16;F[o]=wx;F[o+1]=wy;F[o+2]=wz;if(wx<bb[B0])bb[B0]=wx;if(wy<bb[B0+1])bb[B0+1]=wy;if(wz<bb[B0+2])bb[B0+2]=wz;if(wx>bb[B0+3])bb[B0+3]=wx;if(wy>bb[B0+4])bb[B0+4]=wy;if(wz>bb[B0+5])bb[B0+5]=wz;
   const nx=LN[p],ny=LN[p+1],nz=LN[p+2];let qx=(c0*nx+c1*ny+c2*nz)*sg,qy=(c3*nx+c4*ny+c5*nz)*sg,qz=(c6*nx+c7*ny+c8*nz)*sg;const s1=127/(Math.abs(qx)+Math.abs(qy)+Math.abs(qz)||1);qx*=s1;qy*=s1;if(qz<0){const t=qx;qx=(127-Math.abs(qy))*(qx<0?-1:1);qy=(127-Math.abs(t))*(qy<0?-1:1)}I8[B_+12]=Math.round(qx);I8[B_+13]=Math.round(qy);
   const r=l*6;I8[B_+14]=LB[r]*mx+LB[r+1]*my+LB[r+2]*mz;I8[B_+15]=LB[r+3]*mx+LB[r+4]*my+LB[r+5]*mz;I16[s+8]=LU[l*2]+ux;I16[s+9]=LU[l*2+1]+uy;
   if(C){const u=C[0]*wx+C[1]*wy+C[2]*wz+C[3],q=C[4]*wx+C[5]*wy+C[6]*wz+C[7];U16[s+10]=Math.min(C[9],Math.max(C[8],u))*65535;U16[s+11]=Math.min(C[11],Math.max(C[10],q))*65535}
   else if(mode==1){U8[B_+20]=iV[vi];U8[B_+21]=iV[nV+vi];U8[B_+22]=iV[2*nV+vi];U8[B_+23]=iV[3*nV+vi];vi++}
   else{U8[B_+20]=i1[o1];U8[B_+21]=i1[n1+o1];U8[B_+22]=i1[2*n1+o1];U8[B_+23]=i1[3*n1+o1]}
   const j=(lM[nL+l]&3)*3;U8[B_+24]=Math.min(255,lT[l]*tc[j]);U8[B_+25]=Math.min(255,lT[nL+l]*tc[j+1]);U8[B_+26]=Math.min(255,lT[2*nL+l]*tc[j+2]);U8[B_+28]=U8[B_+29]=lM[l];U8[B_+30]=lM[2*nL+l]|(C?0:32);if(lM[nL+l]>3&&!C){U8[B_+27]=lM[nL+l]&252;U8[B_+29]=h.sn}}
  if(mode==2)o1++;if((k&15)==0)await br()}
 // triangles list by list: all solid ones, simpler solid ones for the middle and the far distance, all leaves, leaves for the far distance
 const pre=(a)=>{const p=new Int32Array(nl+1);for(let m=0;m<nl;m++)p[m+1]=p[m]+a(m);return p},FT=fr?[4,5,6].map(j=>pre(m=>lib[j*nl+m])):null,FX=fr?['lJ1','lJ2','lJ3'].map((k,j)=>{const A=S(k),X=new Uint32Array(A.length),p=FT[j];for(let m=0;m<nl;m++)for(let t=p[m]*3,z=p[m+1]*3,x=0;t<z;t++)X[t]=x+=A[t];return X}):null;await br();
 const RO=new Int32Array(nc*10);let q=0;for(const [lf,ro,fx] of fr?[[0,0,-1],[0,4,0],[0,6,1],[1,2,-1],[1,8,2]]:[[0,0,-1],[1,2,-1]]){for(let c=0;c<nc;c++){const s=q,a=ch[c]+(lf?ch[nc+c]:0),n=ch[(lf?2:1)*nc+c];for(let t=a*3;t<(a+n)*3;t++){const v=WI[t],f=v*8,b=c*6;IX[q++]=v;for(let j=0;j<3;j++){const p=F[f+j];if(p<bb[b+j])bb[b+j]=p;if(p>bb[b+3+j])bb[b+3+j]=p}}
   for(let k=ch[3*nc+c],z=k+ch[4*nc+c];k<z;k++){const m=iB[k],o=cv[k],no=lib[nl+m],G=fx<0?LX:FX[fx],T=fx<0?t0[m]+(lf?no:0):FT[fx][m],N=fx<0?lf?lib[2*nl+m]:no:lib[(4+fx)*nl+m];if(cd[k]>0)for(let t=T*3;t<(T+N)*3;t++)IX[q++]=G[t]+o;else for(let t=T*3;t<(T+N)*3;t+=3){IX[q++]=G[t]+o;IX[q++]=G[t+2]+o;IX[q++]=G[t+1]+o}}
   RO[c*10+ro]=s;RO[c*10+ro+1]=q-s}await br()}
 if(!fr)for(let c=0;c<nc;c++)for(let j=0;j<2;j++){RO[c*10+4+j]=RO[c*10+6+j]=RO[c*10+j];RO[c*10+8+j]=RO[c*10+2+j]}
 return{buf,IX,RO,bb,nc,nv,nt,dr:v2doors(h,B,{LV,LN,LB,LU,LX,lT,lM,v0,t0,lib,nl,nL,FX,FT})}}
// bodies in cells of 4 m: turned boxes and slopes (stairs)
function v2body(h,B){const bx=v2sec(h,B,'bx'),nb=h.s.bx[1],rp=v2sec(h,B,'rp'),nr=h.s.rp[1],lv=[];for(const d of h.dor||[])d.k.forEach((_,j)=>lv.push([d,j?-1:1]));const N=nb+nr+lv.length,BX=new Float32Array(N*12),AB=new Float32Array(N*4),RQ=new Float32Array(nr*3),m={BX,RQ,nb,nd:nb+nr,dq:new Uint8Array(lv.length),NL:new Int32Array(4096),S:new Int32Array(N),st:0};let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;
 for(let k=0;k<nb;k++){const g=j=>bx[j*nb+k],x=g(0),z=g(1),a=g(2),b=g(3),c=Math.cos(g(4)),s=Math.sin(g(4)),ex=Math.abs(a*c)+Math.abs(b*s),ez=Math.abs(a*s)+Math.abs(b*c);BX.set([x,z,a,b,c,s,g(5),g(6),0,g(7),g(8),0],k*12);AB.set([x-ex,z-ez,x+ex,z+ez],k*4)}
 for(let r=0;r<nr;r++){const g=j=>rp[j*nr+r],k=nb+r,a=g(0),b=g(1),c=g(2),d=g(3),y0=g(4),y1=g(5),z=g(6);BX.set([(a+c)/2,(b+d)/2,(c-a)/2,(d-b)/2,1,0,Math.max(g(7),Math.min(y0,y1)-6),Math.max(y0,y1),1,0,3,0],k*12);AB.set([a,b,c,d],k*4);const q=(y1-y0)/(z?d-b:c-a);RQ.set([y0-q*(z?b:a),z?0:q,z?q:0],r*3)}
 lv.forEach(([d,e],i)=>{const k=nb+nr+i,x=d.p[0]-e*Math.cos(d.a)*(d.W/2-.03),z=d.p[2]+e*Math.sin(d.a)*(d.W/2-.03),r=d.l+.06;BX.set([x+e*(d.l/2-.028)*Math.cos(d.a),z-e*(d.l/2-.028)*Math.sin(d.a),d.l/2-.002,.03,Math.cos(d.a),Math.sin(d.a),d.p[1],d.p[1]+d.h,0,d.m,3,0],k*12);AB.set([x-r,z-r,x+r,z+r],k*4)});
 for(let k=0;k<N;k++){x0=Math.min(x0,AB[k*4]);z0=Math.min(z0,AB[k*4+1]);x1=Math.max(x1,AB[k*4+2]);z1=Math.max(z1,AB[k*4+3])}
 const X=m.X=Math.floor(x0/4)*4-4,Z=m.Z=Math.floor(z0/4)*4-4,A=m.A=Math.ceil((x1-X)/4)+1,C=m.C=Math.ceil((z1-Z)/4)+1,O=m.CO=new Int32Array(A*C+1),each=f=>{for(let k=0;k<N;k++)for(let i=Math.floor((AB[k*4]-X)/4),i1=Math.floor((AB[k*4+2]-X)/4);i<=i1;i++)for(let j=Math.floor((AB[k*4+1]-Z)/4),j1=Math.floor((AB[k*4+3]-Z)/4);j<=j1;j++)f(i*C+j,k)};each(c=>O[c+1]++);for(let c=0;c<A*C;c++)O[c+1]+=O[c];const w=O.slice(),I=m.CI=new Uint16Array(O[A*C]);each((c,k)=>I[w[c]++]=k);return m}
// grid of the floor, way points between its cells, light for people
function v2nav(h,B,m){const S=k=>v2sec(h,B,k),[x,z,,a,b,l]=h.nav;Object.assign(m,{nx:x,nz:z,na:a,nb_:b,nl:l,nH:S('nH'),nW:S('nW'),pb:S('pb'),pn:h.pb});const W=S('wp'),n=h.s.wp[1],E=S('we'),ne=h.s.we[1],P=m.W=[...Array(n)].map((_,k)=>({x:W[k],y:W[n+k],z:W[2*n+k],e:[]}));for(let k=0;k<ne;k++){const a=E[k],b=E[ne+k],c=E[2*ne+k]/20;P[a].e.push(b,c);P[b].e.push(a,c)}
 const c=S('pC'),nc=h.s.pC[1],V=S('pV'),nb=h.s.pV[2];m.pc=new Map();m.pv=new Uint8Array(nc*nb);m.pw=nb;for(let k=0;k<nc;k++){m.pc.set((c[k]+128)*256+c[nc+k]+128,k);for(let j=0;j<nb;j++)m.pv[k*nb+j]=V[j*nc+k]}}
