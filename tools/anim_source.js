const ANS=t=>Math.sin(Math.PI*Math.min(1,Math.max(0,t))),SSt=t=>t*t*(3-2*t),TAU=Math.PI*2;
// 25 анімацій огляду зброї: [назва, тривалість, f(t,e,s)=>[dx,dy,dz,rx,ry,rz]]
const INSP=[
 ['Класичний',2.4,(t,e)=>[-.08*e,.04*e,.05*e,.1*e,.9*e,.4*e]],
 ['Перекид',2.2,(t,e,s)=>[-.05*e,.05*e,.04*e,0,.3*e,TAU*s]],
 ['Підкидання',1.8,(t,e,s)=>[0,.28*Math.sin(Math.PI*t),.02*e,TAU*s,0,0]],
 ['Погляд зверху',2.2,(t,e)=>[-.06*e,.06*e,.06*e,-.9*e,.3*e,0]],
 ['Погляд знизу',2.2,(t,e)=>[-.05*e,-.02*e,.05*e,.85*e,.2*e,.2*e]],
 ['Лівий бік',2.4,(t,e)=>[-.12*e,.03*e,.05*e,0,-1.2*e,-.2*e]],
 ['Обидва боки',3,(t,e)=>[-.07*e,.03*e,.05*e,.1*e,1.1*Math.sin(TAU*t)*e,.3*Math.sin(TAU*t)*e]],
 ['Вертушка',2,(t,e,s)=>[-.04*e,.04*e,.04*e,0,TAU*s,0]],
 ['Магазин',2.4,(t,e)=>[-.04*e,-.08*e,.04*e,.35*e,.2*e,-.7*e]],
 ['Затвор',2,(t,e)=>[0,.01*e,.06*Math.sin(8*Math.PI*t)*e,.08*e,.25*e,-.15*e]],
 ['Ковбой',1.8,(t,e,s)=>[.05*e,.02*e,0,0,0,-TAU*s]],
 ['Приціл до ока',2.6,(t,e)=>[-.24*e,.07*e,.1*e,0,0,0]],
 ['Хвиля',2.6,(t,e)=>[0,.05*Math.sin(4*Math.PI*t)*e,0,.1*e,.15*e,.3*Math.sin(4*Math.PI*t)*e]],
 ['Маятник',2.6,(t,e)=>[0,-.02*e,.02*e,0,.2*e,.7*Math.sin(3*Math.PI*t)*e]],
 ['Ривок',1.6,(t,e)=>[0,.02*e,-.16*e,-.22*e,0,0]],
 ['На плече',2.6,(t,e)=>[.08*e,.12*e,.04*e,-.8*e,.2*e,.6*e]],
 ['Дзеркало',2.6,(t,e)=>[-.06*e,.03*e,.06*e,0,Math.PI*e,0]],
 ['Пружина',2,(t,e)=>[0,.07*Math.sin(6*Math.PI*t)*(1-t),0,.15*Math.sin(6*Math.PI*t)*(1-t),0,0]],
 ['Спіраль',2.4,(t,e,s)=>[.06*Math.cos(4*Math.PI*t)*e,.06*Math.sin(4*Math.PI*t)*e,.03*e,0,0,TAU*s]],
 ['Нахил',2.2,(t,e)=>[-.03*e,-.05*e,.03*e,.1*e,.2*e,1.2*e]],
 ['Здути пил',2.6,(t,e)=>[-.15*e,.05*e,.08*e,-.2*e,.55*e,.25*e]],
 ['Ліниво',2.6,(t,e)=>[.02*e,-.15*e,.03*e,.45*e,-.2*e,-.15*e]],
 ['Хрест',2.6,(t,e)=>[-.05*e,.03*e,.04*e,.5*Math.sin(TAU*t)*e,.5*Math.cos(TAU*t)*e,0]],
 ['Жонглер',2.2,(t,e,s)=>[0,.2*Math.abs(Math.sin(TAU*t)),.02*e,2*TAU*s,0,0]],
 ['Фінт',1.6,(t,e,s)=>[-.04*e,.03*e,.03*e,0,TAU*s,.4*e]]];
const INS={t:-1,i:0};
function inspStart(){if(!P.alive||state!=='play'||scoped||reloadT>0||EMO.on)return;INS.i=SET.insp||0;INS.t=0}
function inspApply(dt){if(INS.t<0)return;const a=INSP[INS.i]||INSP[0];INS.t+=dt/a[1];if(INS.t>=1||scoped||reloadT>0||!P.alive){INS.t=-1;return}const t=INS.t,v=a[2](t,ANS(t),SSt(t));gun.position.x+=v[0];gun.position.y+=v[1];gun.position.z+=v[2];gun.rotation.x+=v[3];gun.rotation.y+=v[4];gun.rotation.z+=v[5]}
// 25 емоцій/танців: f(m,T) -> швидкість обертання
const EMOS=[
 ['Привіт',(m,T,S,A)=>{m.arms.rotation.x=-1.4;m.arms.rotation.z=.3*S(T*9);m.head.rotation.y=.2*S(T*2)}],
 ['Салют',(m,T,S,A)=>{m.arms.rotation.x=-1.1;m.arms.rotation.y=-.5;m.head.rotation.x=-.1;m.body.rotation.x=-.05}],
 ['Хитання',(m,T,S,A,Q)=>{Q(.15+.1*S(T*8),.3*S(T*4),0);m.body.rotation.z=.25*S(T*4);m.head.rotation.z=-.15*S(T*4)}],
 ['Стрибки',(m,T,S,A,Q)=>{Q(0,0,.35*A(S(T*6)));m.arms.rotation.x=-1.6*A(S(T*6))}],
 ['Присідання',(m,T,S,A,Q)=>{Q(.45+.45*S(T*4-1.57),0,0);m.arms.rotation.x=-1.4}],
 ['Оберт',(m,T,S,A)=>{m.arms.rotation.z=.6;m.head.rotation.x=-.2;return 6}],
 ['Поклон',(m,T,S,A)=>{const e=Math.min(1,T*1.5)*(T>3.2?Math.max(0,1-(T-3.2)*1.5):1);m.body.rotation.x=.8*e;m.head.rotation.x=.3*e;m.arms.rotation.x=.3*e}],
 ['Перемога',(m,T,S,A,Q)=>{Q(0,0,.08*A(S(T*5)));m.arms.rotation.x=-2.8;m.head.rotation.x=-.3}],
 ['Сміх',(m,T,S,A)=>{m.body.rotation.x=.25+.06*S(T*25);m.head.rotation.x=-.3+.1*S(T*25);m.arms.rotation.x=-.3}],
 ['Робот',(m,T,S,A)=>{const st=S(T*3)>0?1:-1;m.body.rotation.y=.5*st;m.head.rotation.y=-.5*st;m.arms.rotation.x=S(T*3+1)>0?-1.5:0}],
 ['Диско',(m,T,S,A,Q)=>{Q(.2,.3*S(T*8),0);m.arms.rotation.x=S(T*4)>0?-2.2:-.4;m.arms.rotation.z=.5*S(T*4);m.body.rotation.y=.4*S(T*4)}],
 ['Гопак',(m,T,S,A,Q)=>{Q(.8,.9*S(T*8),0);m.arms.rotation.x=-1.2;m.arms.rotation.y=.3*S(T*8)}],
 ['Хвиля тілом',(m,T,S,A,Q)=>{Q(.2+.15*S(T*5-1),0,0);m.body.rotation.x=.2*S(T*5);m.head.rotation.x=-.2*S(T*5+1)}],
 ['Кивок',(m,T,S,A)=>{m.head.rotation.x=.35*A(S(T*5))}],
 ['Ні-ні',(m,T,S,A)=>{m.head.rotation.y=.6*S(T*7);m.arms.rotation.z=.15*S(T*7)}],
 ['Відпочинок',(m,T,S,A,Q)=>{Q(1,0,0);m.body.rotation.x=-.3;m.arms.rotation.x=.4;m.head.rotation.y=.3*S(T*.8)}],
 ['Біг на місці',(m,T,S,A,Q)=>{Q(0,.7*S(T*10),.04*A(S(T*10)));m.arms.rotation.x=-.4+.4*S(T*10)}],
 ['Боксер',(m,T,S,A,Q)=>{Q(.15,0,.03*S(T*12));m.arms.rotation.x=-1.3+.35*S(T*12);m.arms.rotation.y=.3*S(T*6);m.body.rotation.y=.2*S(T*6)}],
 ['Чемпіон',(m,T,S,A,Q)=>{Q(0,0,.05*A(S(T*8)));m.arms.rotation.x=-2.5+.5*S(T*8);m.head.rotation.x=-.35}],
 ['Розминка',(m,T,S,A)=>{m.body.rotation.z=.5*S(T*2.5);m.arms.rotation.x=-2.4;m.arms.rotation.z=.4*S(T*2.5)}],
 ['Гітара',(m,T,S,A)=>{m.arms.rotation.x=-.9;m.arms.rotation.y=.7;m.arms.rotation.z=.15*S(T*14);m.head.rotation.x=.2+.1*S(T*7);m.body.rotation.z=.08*S(T*3.5)}],
 ['Барабанщик',(m,T,S,A,Q)=>{Q(.1,0,.02*S(T*14));m.arms.rotation.x=-.8+.35*A(S(T*14));m.head.rotation.x=.15*S(T*7)}],
 ['Флос',(m,T,S,A,Q)=>{Q(0,.2*S(T*8),0);m.body.rotation.z=.25*S(T*8);m.arms.rotation.y=.9*S(T*8+1.5);m.arms.rotation.z=-.4*S(T*8)}],
 ['Твіст',(m,T,S,A,Q)=>{Q(.35,.25*S(T*6),0);m.body.rotation.y=.7*S(T*6);m.arms.rotation.x=-.8;m.arms.rotation.y=-.5*S(T*6)}],
 ['Зомбі',(m,T,S,A,Q)=>{Q(.1,.35*S(T*2.5),0);m.arms.rotation.x=-1.5;m.head.rotation.z=.3*S(T*1.5);m.body.rotation.x=.15;return .3*Math.cos(T*1.2)}]];
function emoReset(m){m.body.rotation.set(0,0,0);m.head.rotation.set(0,0,0);m.arms.rotation.set(0,0,0)}
function emoApply(m,i,T){emoReset(m);let q=0;const Q=(c,s,b)=>{q=1;poseM(m,c,s,b)};const e=EMOS[i]||EMOS[0];const r=e[1](m,T,Math.sin,Math.abs,Q);if(!q)poseM(m,0,0,0);if(m.glb)m.arms.rotation.x*=.4;return r||0}
const EMO={on:false,T:0,i:0,g:null,m:null,ai:-1};
function emoStart(){if(EMO.on){emoStop();return}if(!P.alive||(state!=='play'&&state!=='end'))return;INS.t=-1;if(scoped){scoped=false}const ai=SK[equip[3]].ag;if(!EMO.g){EMO.g=new THREE.Group();scene.add(EMO.g)}if(EMO.ai!==ai){EMO.g.clear();EMO.m=buildModel(EMO.g,AG[ai]);EMO.ai=ai}if(!EMO.g.parent)scene.add(EMO.g);EMO.i=SET.emo||0;EMO.T=0;EMO.on=true;EMO.g.visible=true}
function emoStop(){EMO.on=false;if(EMO.g)EMO.g.visible=false}
const EV1=new THREE.Vector3(),EV2=new THREE.Vector3(),ERC=new THREE.Raycaster();
function emoCam(dt){EMO.T+=dt;if(!P.alive||EMO.T>5||(Math.abs(fx_)+Math.abs(fz_))>.1||(state!=='play'&&state!=='end')){emoStop();return}const g=EMO.g;g.position.set(P.x,P.y,P.z);g.rotation.y=P.yaw;const r=emoApply(EMO.m,EMO.i,EMO.T);if(r)g.rotation.y+=EMO.T*r;
 const a=P.yaw+.5*Math.sin(EMO.T*.6);EV1.set(P.x,P.y+1.2,P.z);EV2.set(-Math.sin(a),.18,-Math.cos(a)).normalize();ERC.set(EV1,EV2);ERC.far=3.4;const h=ERC.intersectObjects(walls);const d=h.length?Math.max(.6,h[0].distance-.25):3.4;cam.position.copy(EV1).addScaledVector(EV2,d);cam.lookAt(EV1)}
// рухи ботів: 5 бігу, 5 стійки, 5 перезарядки, 8 смертей, нахил при стрейфі, присід у русі
const DEATHN=['Назад','Вперед','Вліво','Вправо','Оберт','На коліна','Відкид','Осідання'];
function deathAnim(b,f){const k=f*f,g=b.g,d=b.dk||0;g.rotation.x=0;g.rotation.z=0;g.position.y=.15*k;
 if(d==0)g.rotation.x=-Math.PI/2*k;else if(d==1)g.rotation.x=Math.PI/2*k;else if(d==2)g.rotation.z=Math.PI/2*k;else if(d==3)g.rotation.z=-Math.PI/2*k;
 else if(d==4){g.rotation.y=(b.dy0||0)+k*3;g.rotation.x=-Math.PI/2*k}
 else if(d==5){if(b.body)poseM(b,Math.min(1,f*2),0,0);const k2=Math.max(0,f*2-1);g.rotation.x=Math.PI/2*k2*k2;g.position.y=.1*k2}
 else if(d==6){g.rotation.x=-Math.PI/2*k;const s=.7*Math.sqrt(f),nx=(b.dx0||g.position.x)+Math.sin(b.dy0||0)*s,nz=(b.dz0||g.position.z)+Math.cos(b.dy0||0)*s;if(!inBox(nx,nz,.5)){g.position.x=nx;g.position.z=nz}}
 else{if(b.body)poseM(b,Math.min(1,f*1.5),0,0);g.rotation.z=Math.PI/2*Math.max(0,f*1.6-.6)**2*.7;g.rotation.x=-.4*k}}
function moveAnim(b,dt){const p=b.g.position,id=Math.max(dt,1e-3),vx=(p.x-(b._px??p.x))/id,vz=(p.z-(b._pz??p.z))/id;b._px=p.x;b._pz=p.z;const sp=Math.min(6,Math.hypot(vx,vz));b._sp=(b._sp||0)+(sp-(b._sp||0))*Math.min(1,dt*8);const mv=b._sp>.4;
 if(!b.ms)b.ms=[Math.random()*5|0,Math.random()*5|0,Math.random()*5|0];b.aph=(b.aph||0)+dt*(mv?3+b._sp*1.6:1);const ph=b.aph,S=Math.sin,t=performance.now()/1000+b.ms[1]*3.1,ak=b.glb?.35:1;
 if(mv){const s=b.ms[0];if(s==0)b.body.rotation.x+=.08;else if(s==1){b.body.rotation.x+=.18;b.arms.rotation.x+=.25*S(ph)*ak}else if(s==2){b.body.position.y+=.03*Math.abs(S(ph));b.body.rotation.z+=.05*S(ph)}else if(s==3){b.body.rotation.x+=.12;b.head.rotation.x-=.1}else{b.body.rotation.z+=.08*S(ph);b.head.rotation.z+=.06*S(ph+1)}
  const yw=b.g.rotation.y,lat=vx*Math.cos(yw)-vz*Math.sin(yw);b.body.rotation.z+=Math.max(-.14,Math.min(.14,-lat*.035));if(b.crv>.5)b.body.position.y+=.025*Math.abs(S(ph*1.5))}
 else if(!(b.target&&b.target.alive)&&!(b.rl>0)){const s=b.ms[1];if(s==0)b.body.rotation.x+=.02*S(t*2);else if(s==1)b.head.rotation.y+=.5*S(t*.7);else if(s==2)b.body.rotation.z+=.05*S(t*.9);else if(s==3){const c=t%8;if(c<1.5){const e=Math.sin(c/1.5*Math.PI);b.head.rotation.x+=.4*e;b.arms.rotation.y+=.3*e*ak}}else b.body.rotation.y+=.1*S(t*1.3)}
 if(b.rl>0){const s=b.ms[2],r=b.rl;if(s==0)b.arms.rotation.x=(-.35+S(r*6)*.12)*ak;else if(s==1){b.arms.rotation.x=-.5*ak;b.arms.rotation.z=.3*S(r*8)*ak}else if(s==2){b.arms.rotation.y=.6*S(r*4)*ak;b.head.rotation.y=.4}else if(s==3){b.arms.rotation.x=(.2+.15*S(r*10))*ak;b.head.rotation.x=.3}else{b.arms.rotation.x=-.35*ak;b.body.rotation.z+=.15;b.head.rotation.z=.2}}}
// 25 анімованих скінів
const ANSK=[['Неоновий пульс',0,3,'#120a24','#c040ff'],['Веселковий потік',0,4,'#202020','#ff4080'],['Жива лава',0,4,'#1a0c08','#ff5a10','#ffd040'],['Електрошок',0,3,'#0a1020','#40c8ff'],['Біжучі смуги',1,3,'#141414','#ffb020'],
 ['Мерехтливі зорі',0,3,'#070a1a','#6070c0','#ffffff'],['Цифровий дощ',0,4,'#020a04','#30ff60'],['Сканер',1,3,'#10161c','#3a5a70','#60f0ff'],['Хамелеон',0,3,'#1a5a3a','#6a2a8a'],['Плазма',0,4,'#1a0a2a','#ff40c0'],
 ['Вогняний вихор',2,4,'#140806','#ff4010','#ffc030'],['Блиск діамантів',1,3,'#1a2a3a','#5a8ab8','#ffffff'],['Голограма',0,4,'#020810','#40e0ff'],['Токсичні бульбашки',1,3,'#0a1a08','#40b020','#d8ff40'],['Серцебиття',0,3,'#1a0608','#e01830'],
 ['Полярне сяйво',0,4,'#040c18','#20e0a0','#a040ff'],['Глітч',1,3,'#101014','#ff2060','#20f0ff'],['Золота хвиля',2,4,'#3a2a08','#c8952a','#fff0b0'],['Галактика',0,4,'#050414','#6a30c0','#ffffff'],['Рухома шахівниця',1,3,'#111111','#e8e8e8'],
 ['Гіпноз',0,3,'#100818','#ff60a0'],['Пульсари',2,3,'#08101a','#30a0ff'],['Нічна злива',0,3,'#0a0e16','#203040','#a0d0ff'],['Живий камуфляж',0,3,'#3a4228','#6a5a3a','#22261a'],['Прапор, що майорить',1,4,'#1d5fd0','#ffd500']];
const ANGL=`else if(st>=30){int a=st-30;float T=uTm;
if(a==0){float g=smoothstep(.45,.5,fbm(P*1.5));float pu=.5+.5*sin(T*3.);pc=mix(uC1,uC2,g);sEm=g*(.3+1.4*pu);}
else if(a==1){float h=fract(q.x*1.2-T*.25+n*.2);pc=.5+.5*cos(6.2832*(h+vec3(0.,.33,.67)));sEm=.35;sMet=.5;sRgh=.25;}
else if(a==2){float f=fbm(P*1.3+vec3(0.,-T*.35,T*.1));float c=smoothstep(.45,.75,f);pc=mix(uC1,mix(uC2,uC3,c),smoothstep(.35,.5,f));sEm=c*1.6;}
else if(a==3){float l=smoothstep(.05,0.,abs(fbm(P*2.+vec3(T*1.7,0.,T*.5))-.5));float fl=step(.3,fract(sin(floor(T*12.)*43.7)*91.3));pc=mix(uC1,uC2,l);sEm=l*2.5*fl;}
else if(a==4){float s=sin(q.x*uS*6.-T*4.);pc=mix(uC1,uC2,smoothstep(-.2,.2,s));sEm=smoothstep(.6,1.,s)*.6;}
else if(a==5){pc=uC1*(.6+.4*fbm(P*.7))+uC2*.3*smoothstep(.5,.8,fbm(P*.5+2.));float h=h3(floor(P*9.));float tw=step(.94,h)*(.5+.5*sin(T*(2.+h*6.)+h*30.));pc+=uC3*tw*1.5;sEm=tw*2.+.1;}
else if(a==6){vec2 p=q.xy*uS*vec2(6.,3.);float cl=floor(p.x);float sp=.6+h3(vec3(cl,1.,2.))*1.4;float y=fract(p.y*.25+T*sp*.3+h3(vec3(cl,3.,4.)));float ch=step(.5,h3(vec3(cl,floor(p.y*2.),floor(T*6.))));float tr=pow(y,6.);pc=uC1+uC2*tr*(.4+.6*ch);sEm=tr*1.8;}
else if(a==7){float b=smoothstep(.06,0.,abs(fract(q.x*.8-T*.4)-.5));pc=mix(uC1,uC2,.3+.2*n)+uC3*b;sEm=b*2.;sMet=.6;}
else if(a==8){float k=.5+.5*sin(T*1.5);pc=mix(uC1,uC2,clamp(mix(n,k,.7),0.,1.));sEm=k*.3;sMet=.6;sRgh=.25;}
else if(a==9){float v=sin(q.x*uS*3.+T)+sin(q.y*uS*4.-T*1.3)+sin((q.x+q.y)*uS*2.+T*.7)+sin(length(q.xy*uS*3.)-T*2.);pc=.5+.5*cos(v*1.2+vec3(0.,2.,4.));pc=mix(pc,uC2,.3);sEm=.5;}
else if(a==10){float f=fbm(vec3(q.x*uS*2.,q.y*uS*3.-T*1.6,q.z*uS)+uSeed);float fl=f-ty*.4+.15;float k=smoothstep(.35,.6,fl);pc=mix(uC1,mix(uC2,uC3,smoothstep(.55,.8,fl)),k);sEm=k*1.5;}
else if(a==11){pc=mix(uC1,uC2,fbm(P*.9));float g=h3(floor(P*20.)+floor(T*4.));float sp=step(.97,g);pc+=sp*uC3*2.;sEm=sp*3.;sMet=.8;sRgh=.2;}
else if(a==12){float sl=.5+.5*sin(q.y*uS*40.-T*6.);float fl=.85+.15*sin(T*23.)*sin(T*7.);pc=uC2*(.4+.6*sl)*fl+uC1;sEm=.9*sl*fl;sRgh=.1;sMet=.1;}
else if(a==13){vec2 v=vor(P*1.6+vec3(0.,-T*.5,0.));float bub=smoothstep(.12,.0,v.x);pc=mix(uC1,uC2,fbm(P+T*.1));pc=mix(pc,uC3,bub);sEm=bub*1.5+.2;}
else if(a==14){float ph=fract(T*1.1);float hb=exp(-ph*18.)+.6*exp(-max(0.,ph-.18)*18.)*step(.18,ph);pc=mix(uC1,uC2,smoothstep(.4,.6,fbm(P*1.2)));pc+=uC2*hb*.4;sEm=hb*2.;}
else if(a==15){float w=sin(q.x*uS*2.+fbm(P*.6+vec3(T*.2))*6.);float b=smoothstep(.3,1.,w);pc=mix(uC1,mix(uC2,uC3,.5+.5*sin(T+q.x*3.)),b);sEm=b*1.1;}
else if(a==16){vec2 bl=floor(q.xy*uS*vec2(3.,8.));float r=h3(vec3(bl,floor(T*5.)));vec3 bs=mix(uC1,uC2,step(.5,fbm(P)));pc=r>.88?uC3:r>.8?vec3(1.)-bs:bs;sEm=step(.8,r)*1.4;}
else if(a==17){float sw=smoothstep(.08,0.,abs(fract(q.x*.6+q.y*.3-T*.3)-.5));pc=mix(uC1,uC2,fbm(P*1.5)*.6)+uC3*sw;sEm=sw*1.5;sMet=.9;sRgh=.18;}
else if(a==18){vec2 d=fract(q.xy*uS*.35)-.5;float r=length(d);float an=atan(d.y,d.x);float sw=sin(an*3.+r*18.-T*2.);pc=mix(uC1,uC2,smoothstep(.2,1.,sw)*max(0.,1.-r*1.6));float s=step(.985,h3(floor(P*14.)));pc+=s*uC3;sEm=.3+s*2.+smoothstep(.5,1.,sw)*.5;}
else if(a==19){vec2 p=q.xy*uS*4.+vec2(T*.8,T*.4);float ch=mod(floor(p.x)+floor(p.y),2.);pc=mix(uC1,uC2,ch);sEm=ch*.2;}
else if(a==20){float r=length(q.xy*uS*2.-vec2(uS));float ri=.5+.5*sin(r*8.-T*4.);pc=mix(uC1,uC2,smoothstep(.3,.7,ri));sEm=ri*.5;}
else if(a==21){vec2 p=q.xy*uS*5.;vec2 f=fract(p)-.5;float h=h3(vec3(floor(p),1.));float pu=.5+.5*sin(T*3.+h*6.28);float d=smoothstep(.25*pu+.06,.05*pu,length(f));pc=mix(uC1,uC2,d);sEm=d*1.6*pu;}
else if(a==22){vec2 p=q.xy*uS*vec2(10.,2.);float cl=floor(p.x);float y=fract(p.y+T*(1.5+h3(vec3(cl,5.,1.)))+h3(vec3(cl,2.,2.)));float dr=smoothstep(.0,.12,y)*smoothstep(.3,.12,y)*step(.5,h3(vec3(cl,7.,3.)));pc=mix(uC1,uC2,.25+.2*n)+uC3*dr;sEm=dr*1.2;}
else if(a==23){float a1=fbm(P*.9+vec3(T*.15)),b1=fbm(P*1.3+5.-vec3(T*.12));pc=mix(uC1,uC2,smoothstep(.46,.5,a1));pc=mix(pc,uC3,smoothstep(.55,.59,b1));sRgh=.6;}
else{float w=q.y/max(.001,uH)+.08*sin(q.x*uS*3.-T*3.);pc=w>.5?vec3(.1,.37,.82):vec3(1.,.84,0.);pc*=.85+.15*sin(q.x*uS*3.-T*3.+1.);sEm=.12;}
}
`;
function animsUI(){const el=$('anims');if(!el)return;const row=(h,L,cur,cb)=>`<div class="anh">${h}</div><div class="anr">`+L.map((a,i)=>`<button data-k="${cb}" data-i="${i}" class="${i==cur?'sel':''}">${a[0]}</button>`).join('')+'</div>';
 el.innerHTML=row('Огляд зброї (F / кнопка ОГЛ у грі)',INSP,SET.insp||0,'i')+row('Емоція (T / кнопка ЕМО у грі)',EMOS,SET.emo||0,'e');
 el.querySelectorAll('button').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;if(b.dataset.k=='i')SET.insp=i;else{SET.emo=i;PV.emo={i,t0:performance.now()}}save();animsUI()})}
