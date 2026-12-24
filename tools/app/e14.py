# the 120 skins of the ten new weapons, five cases
J,C=open('/tmp/claude-0/s/820588600785/scratchpad/sk/n120.js.txt',encoding='utf8').read().split('@@')
a="// agents: side 0 = Спецназ, 1 = Бойовики\n";sub(a,J+a)
a="CASES.forEach(c=>c.p*=4);\n";sub(a,a+"const NCS=CASES.length;"+C)
# thumbnails: three more sheets
sub("'srj','trn','isk','rys'],THI={}","'srj','trn','isk','rys',...Array(19).fill(null),...[...Array(120)].map((_,i)=>304+i)],THI={}")
sub("THK.forEach((k,i)=>{THI[k]=i})","THK.forEach((k,i)=>{if(k!==null)THI[k]=i})")
sub("[0,1,2,'gl',3,4,'ag',5].forEach(thAt);","[0,1,2,'gl',3,4,'ag',5,6,7,8].forEach(thAt);")
# files with three skins in one
sub("function skPic(b,cb,er){const l=new Blob([b],{type:'image/jpeg'})","// (from 304 on: three skins in one file, six pictures one after the other)\nconst skF=f=>+f>=304?'sk/x'+((f-304)/3|0)+'.webp':'sk/'+f+'.jpg';\nfunction skPic(b,cb,er){const l=new Blob([b],{type:new Uint8Array(b,0,1)[0]==82?'image/webp':'image/jpeg'})")
sub("function skLoad(e){let n=0;const bad=()=>{FF.del('sk/'+e.f+'.jpg');if(n++<6&&!e.dead)setTimeout(go,600*n)},go=()=>FF('sk/'+e.f+'.jpg',2,{p:2}).then(b=>{const q=new Uint8Array(b);let p=q.length;do p=q.lastIndexOf(216,p-1);while(p>3&&(q[p-1]!=255||q[p-2]!=217||q[p-3]!=255));if(p<4)throw 0;\n [b.slice(0,p-1),b.slice(p-1)].forEach(",
"function skLoad(e){let n=0;const P=skF(e.f),bad=()=>{FF.del(P);if(n++<6&&!e.dead)setTimeout(go,600*n)},go=()=>FF(P,2,{p:2}).then(b=>{const q=new Uint8Array(b);let p=q.length,X;\n if(q[0]==82){const D=new DataView(b),O=[0],k=(e.f-304)%3*2;for(let o=0;o+8<p;)O.push(o+=8+D.getUint32(o+4,true));if(O.length<7||O[6]!=p)throw 0;X=[b.slice(O[k],O[k+1]),b.slice(O[k+1],O[k+2])]}\n else{do p=q.lastIndexOf(216,p-1);while(p>3&&(q[p-1]!=255||q[p-2]!=217||q[p-3]!=255));if(p<4)throw 0;X=[b.slice(0,p-1),b.slice(p-1)]}\n X.forEach(")
# pictures of the five cases come in one sheet
sub("function caseArt(cs){if(CIMG[cs.art]){const im=new Image();im.src=CIMG[cs.art];","function caseArt(cs){if(CIMG[cs.art]||cs.art[1]=='_'){const im=new Image();if(CIMG[cs.art])im.src=CIMG[cs.art];else(CSW[cs.art]=CSW[cs.art]||[]).push(u=>{im.src=u});")
# the new cases stand first
sub("function shopCases(){donShop();const q=$('cases');CASES.forEach((cs,fi)=>{if(DON.some(d=>d[0]==cs.n))return;const fr=freeC[fi]>0,c=caseCard(","function shopCases(){donShop();const q=$('cases');[...CASES.slice(NCS),...CASES.slice(0,NCS)].forEach(cs=>{if(DON.some(d=>d[0]==cs.n))return;const fi=CASES.indexOf(cs),fr=freeC[fi]>0,c=caseCard(")
sub("()=>openCase(cs));if(!c.parentNode)q.append(c);caseBtn(","()=>openCase(cs));if(!c.parentNode){if(fi>=NCS)c.classList.add('nwc');q.append(c)}caseBtn(")
sub(".case b{display:block;font:15px 'Russo One',sans-serif}",".case.nwc{position:relative}.case.nwc:before{content:'НОВЕ';position:absolute;z-index:1;left:6px;top:6px;padding:2px 7px;border-radius:5px;background:var(--acc);color:#1b0f05;font:700 11px Rubik,sans-serif}\n.case b{display:block;font:15px 'Russo One',sans-serif}")
# news
sub("['3','Оновлення карт','Нове світло на всіх картах','Тіні, відбите світло й небо запечені в Blender. Пісок підсвічує стіни, кути темніші, сонце сяє над обрієм.'],\n","")
sub("{const N=[['6','Кубок світу CS2 2026'","{const N=[['c_a','Нова зброя','10 нових зброй і 120 скінів','По п’ять зброй для Спецназу і Бойовиків. Скіни лежать у п’яти нових кейсах, перше відкриття кожного безкоштовне.'],['6','Кубок світу CS2 2026'")
sub("d.querySelector('i').style.backgroundImage='url(maps/'+im+'.jpg?v=3)';","{const i=d.querySelector('i'),f=u=>{i.style.backgroundImage='url('+u+')'};if(im[1]!='_')f('maps/'+im+'.jpg?v=3');else{d.style.cursor='pointer';d.onclick=()=>document.querySelector('#tabs [data-p=pCases]').click();CIMG[im]?f(CIMG[im]):(CSW[im]=CSW[im]||[]).push(f)}}")
sub("const CIMG=D.CIMG;\n","")
sub("// news + inspect\n","// pictures of the cases; those of the five newest come in one sheet\nconst CIMG=D.CIMG;const CSW={};FU('th/cs.webp',1,{p:2}).then(u=>{const m=new Image();m.onload=()=>['c_a','c_b','c_c','c_d','c_e'].forEach((k,i)=>{const c=document.createElement('canvas');c.width=400;c.height=387;c.getContext('2d').drawImage(m,-400*i,0);CIMG[k]=c.toDataURL('image/jpeg',.92);c.width=0;(CSW[k]||[]).forEach(f=>f(CIMG[k]))});m.src=u},()=>0);\n// news + inspect\n")
# every new case opens once for free
sub("gift7,gift8,gift9}))}catch(e){}","gift7,gift8,gift9,gift10}))}catch(e){}")
a="if([43,44,45,46].includes(equip[3]))equip[3]=78;gift9=1}\n";sub(a,a+"let gift10=0;try{gift10=JSON.parse(localStorage.getItem('shturm')||'{}').gift10||0}catch(e){}if(!gift10){for(let i=NCS;i<CASES.length;i++)freeC[i]=(freeC[i]||0)+1;gift10=1}\n")
