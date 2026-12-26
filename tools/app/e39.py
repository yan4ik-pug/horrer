# the game on a computer: mouse, keys, wide menu, the program for Windows
sub("const touch=matchMedia('(pointer:coarse)').matches||'ontouchstart' in window;","// a notebook with a touch screen is still a computer. PC_: the page runs inside the program for Windows (tools/pc)\nconst touch=matchMedia('(pointer:coarse)').matches||'ontouchstart' in window&&!matchMedia('(pointer:fine)').matches,PC_=window.PC||null;document.documentElement.classList.toggle('kb',!touch);")
sub("R.shadowMap.enabled=!touch;","R.shadowMap.enabled=false;")
sub(".pc{display:none}@media (pointer:fine){.pc{display:inline}}","")
# in the program the files lie on the disk already
sub("op=new Promise(r=>{const t=setTimeout(r,900);try{const q=indexedDB","op=new Promise(r=>{if(window.PC)return r();const t=setTimeout(r,900);try{const q=indexedDB")
# words
sub("кнопка $ угорі зліва<span class=\"pc\"> або клавіша B</span>","<span class=\"ph\">кнопка $ угорі зліва</span><span class=\"pc\">клавіша B</span>")
sub("<div class=\"help\">Телефон: ","<div class=\"help\"><span class=\"ph\">Телефон: ")
cut("і натисни ЗАРЯД.<span class=\"pc\">","</span></div>","і натисни ЗАРЯД.</span><span class=\"pc\">WASD: рух, миша: огляд, ліва кнопка: вогонь, права: приціл, колесо або 1 2 3: зброя, G: граната, E: заряд і двері, B: купити. Усі клавіші в налаштуваннях.")
sub("Двері відчиняються дотиком і розбиваються кулями.","Двері відчиняються і розбиваються кулями.")
sub("а ти зможеш крутити модель пальцем.","а ти зможеш крутити модель.")
sub("Крути модель пальцем</div>","Крути модель '+(touch?'пальцем':'мишею')+'</div>")
sub("{const N=[['3','Онлайн',","{const N=[['d/k.jpg?v=1','Програма','Гра тепер і на комп’ютері','Програма для Windows: миша, клавіатура, весь екран. Грай разом із друзями, які на телефонах, а скіни забери з телефона кодом.'],['3','Онлайн',")
sub("if(im[1]!='_')f('maps/'+im+'.jpg?v=7');","if(im[1]=='/'){f(im);d.onclick=PC_?null:pcGet}else if(im[1]!='_')f('maps/'+im+'.jpg?v=7');")
sub("say('Час закупівлі: натисни КУПИТИ',2200)","say('Час закупівлі: натисни '+(touch?'КУПИТИ':'B'),2200)")
sub("Стань поруч і тримай РОЗМ',2800)","Стань поруч і '+(touch?'тримай РОЗМ':'натисни E'),2800)")
sub("'Ти на точці '+st.n+': закладай заряд'","'Ти на точці '+st.n+': закладай заряд'+(touch?'':' (E)')")
sub(":hd?' · '+hd.name+' розміновує':''));",":hd?' · '+hd.name+' розміновує':nearB&&!touch?' · E: знешкодити':''));")
sub("<small>торкнись, щоб продовжити</small>","<small>'+(touch?'торкнись':'натисни пробіл')+', щоб продовжити</small>")
sub("b.innerHTML='$<br><small style","b.innerHTML=(touch?'$':'B')+'<br><small style")
# the chosen grenade is marked: on a computer there is no button that shows it
sub("UT('nades',`Гранати: ${nades} · дим ${smk} · сліп ${fls} · вог ${mol}`);if(nCount(ntype)<=0){const t=[0,1,2,3].find(t=>nCount(t)>0);if(t!=null)ntype=t}","if(nCount(ntype)<=0){const t=[0,1,2,3].find(t=>nCount(t)>0);if(t!=null)ntype=t}UT('nades',touch?`Гранати: ${nades} · дим ${smk} · сліп ${fls} · вог ${mol}`:['граната','дим','сліпуча','вогонь'].map((n,t)=>nCount(t)>0?(t==ntype?'▸ ':'')+n+' '+nCount(t):'').filter(x=>x).join(' · '));")
# the last weapon, for Q
sub("function swap(to){if(!P.alive)return;slot=to==null?(slot+1)%3:to;setW();upd()}","let slotL=1;function swap(to){if(!P.alive)return;const n=to==null?(slot+1)%3:to;if(n!==slot)slotL=slot;slot=n;setW();upd()}")
sub("if(!touch&&state==='play')R.domElement.requestPointerLock?.()}}","if(state==='play')plock()}}")
sub("else R.domElement.requestPointerLock?.();applyLayout()}","else plock();applyLayout()}")
sub("if(touch)$('ctl').style.display='block';else R.domElement.requestPointerLock?.();$('menu').style.display='none';state='play';","if(touch)$('ctl').style.display='block';else plock();$('menu').style.display='none';state='play';")
sub(" else R.domElement.requestPointerLock?.();\n if(gm==5"," else plock();\n if(gm==5")
# keys and mouse
cut("// input: desktop\n","$('score').addEventListener('touchstart'","""// input: desktop
addEventListener('keydown',e=>{const c=e.code;keys[c]=true;if(c=='Escape'){if(!e.repeat)onEsc();return}if((c=='Space'||c=='Enter')&&!e.repeat&&onSkip()){e.preventDefault();return}if(state!=='play')return;
 // in the match Ctrl with a letter must not do anything of the browser's own
 if(!touch&&!/^F\\d/.test(c)&&!e.metaKey)e.preventDefault();if(c=='Tab'){e.preventDefault();showSB(true)}if(e.repeat||TI.on||ML.on)return;
 if(c=='KeyR')reload();if(c=='KeyF')inspStart();if(c=='KeyQ')swap(slotL);{const n=['Digit1','Digit2','Digit3'].indexOf(c);if(n>=0&&n!==slot)swap(n)}if(c=='Digit4')cycleNade();if(c=='KeyG')throwNade();if(c=='KeyE'){startPlant();if(!planting&&!defusing)v2dkey()}if(c=='KeyB')openBuy(!buyOpen);if(c=='KeyP')pause()});
addEventListener('keyup',e=>{keys[e.code]=false;if(e.code=='Tab')showSB(false)});
// another window came to the front: no key stays pressed
addEventListener('blur',()=>{for(const k in keys)keys[k]=false;firing=false;showSB(false)});
""")
cut("addEventListener('keyup',e=>keys[e.code]=false);\n","// input: touch","""R.domElement.addEventListener('mousedown',e=>{if(e.button>0)e.preventDefault();if(touch&&!e.isTrusted)return;if(onSkip()||state!=='play')return;if(document.pointerLockElement!==R.domElement&&!plock.no){plock();return}
 if(e.button==0){firing=true;firedOnce=false}if(e.button==1)cycleNade();if(e.button==2)toggleScope()});
addEventListener('mouseup',e=>{if(e.button==0)firing=false;if(e.button==2&&SET.hold&&scoped&&slot!=2)toggleScope();if(e.button>2)e.preventDefault()});addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('mousemove',e=>{if(document.pointerLockElement===R.domElement||plock.no&&state==='play'&&!buyOpen){const s=.0012*SET.ms*(scoped?SET.aimSens:1)*cam.fov/75;P.yaw-=e.movementX*s;P.pitch-=e.movementY*s*(SET.invY?-1:1)}});
// the wheel takes the next weapon
addEventListener('wheel',e=>{if(touch||state!=='play'||MENUE.style.display!=='none'||buyOpen)return;e.preventDefault();const t=performance.now();if(!e.deltaY||t-(plock.w||0)<90||TI.on||ML.on)return;plock.w=t;swap((slot+(e.deltaY>0?1:2))%3)},{passive:false});
""")
sub("addEventListener('keydown',e=>{if(e.code=='KeyP')pause();if(e.code=='KeyB'&&state==='play')openBuy(!buyOpen);if(e.code=='Escape'&&buyOpen)openBuy(false)});\n","")
# settings
sub("const SET={sens:1,","const SET={sens:1,ms:1,hold:false,")
sub("const SETS=[['sens','Чутливість огляду','r',.3,2.5,.05],","const SETS=[['ms','Чутливість миші','r',.1,4,.05],['sens','Чутливість огляду','r',.3,2.5,.05],")
sub("['invY','Інвертувати вертикаль','t'],","['invY','Інвертувати вертикаль','t'],['hold','Приціл, лише поки тримаєш праву кнопку','t'],['fs','Повний екран','f'],")
sub("function setsUI(){const el=$('sets');el.innerHTML='';SETS.forEach(([k,n,t,a,b,st])=>{if(k=='skl'&&!SET.sklU)return;","// what has no sense on this device is not shown\nfunction setsUI(){const el=$('sets');el.innerHTML='';SETS.forEach(([k,n,t,a,b,st])=>{if(k=='skl'&&!SET.sklU||(touch?['ms','hold','fs']:['sens','bs','bo','aa','af','lh']).includes(k))return;")
sub(" else{const d=document.createElement('div');d.className='diff';a.forEach((x,j)=>{const bt="," else if(t=='f'){const bt=document.createElement('button');(setsUI.f=()=>{const v=isFs();bt.className='tg'+(v?' on':'');bt.textContent=v?'Увімк.':'Вимк.'})();bt.onclick=fsGo;r.append(bt)}\n else{const d=document.createElement('div');d.className='diff';a.forEach((x,j)=>{const bt=")
sub("if(!FP.ok||now<FP.ok)return;FP.st=","if(!touch||!FP.ok||now<FP.ok)return;FP.st=")
sub(" if(SET.af){afT-=dt;"," if(SET.af&&touch){afT-=dt;")
# the new block
sub("//app.js>>\n","//app.js>>\n//<<pc.js\n//pc.js>>\n")
