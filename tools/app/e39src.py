import re
B='/tmp/claude-0/s/820588600785/scratchpad/bt/src/'
def ed(f,L):
    s=open(B+f,encoding='utf8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(B+f,'w',encoding='utf8').write(s)
ed('app.js',[
 # a sheet may tidy up behind itself
 ("q.classList.add('on');q.querySelector('.sx').onclick=()=>q.classList.remove('on');q.onclick=e=>{if(e.target===q)q.classList.remove('on')};return q}",
  "q.classList.add('on');const off=()=>{q.classList.remove('on');const f=q._x;q._x=null;f&&f()};q.querySelector('.sx').onclick=off;q.onclick=e=>{if(e.target===q)off()};return q}"),
 ("const urlKeep=()=>{if(!SITE||ALONE)return;","const urlKeep=()=>{if(!SITE||ALONE||PC_)return;"),
 ("function appCard(){const b=$('appC');if(!b)return;if(SITE&&ALONE){b.style.display='none';return}b.style.display='';b.querySelector('b').textContent=SITE?'Додай гру на екран':'Постав гру на телефон';b.onclick=appOpen}",
  "function appCard(){const b=$('appC');if(!b)return;if(SITE&&ALONE||PC_){b.style.display='none';return}b.style.display='';b.querySelector('b').textContent=WIN?'Завантаж гру на ПК':SITE?'Додай гру на екран':'Постав гру на телефон';if(WIN)b.querySelector('small').textContent='Програма для Windows, оновлюється сама';b.onclick=WIN?pcGet:appOpen}"),
 ("d.innerHTML=(SITE?'<div class=\"apr\" id=\"dlR\">","d.innerHTML=(SITE&&!PC_?'<div class=\"apr\" id=\"dlR\">"),
 ("s.insertBefore(d,s.children[1]);if(SITE){$('dlR')","s.insertBefore(d,s.children[1]);if(SITE&&!PC_){$('dlR')"),
 ("<small>скіни, гроші, звання</small></span><button id=\"prB\">Код</button>","<small>'+(SITE?'між телефоном і комп’ютером':'скіни, гроші, звання')+'</small></span><button id=\"prB\">'+(SITE?'Відкрити':'Код')+'</button>"),
 (" $('prB').onclick=async()=>{const q=sheet('prS','<h2>Перенести прогрес</h2><p>Це твій код."," $('prB').onclick=()=>SITE?trOpen():prLong(sheet('prS','<h2>Перенести прогрес</h2><div></div>').querySelector('.sb>div'))}\n// the long way: the whole progress as one text\nasync function prLong(q){q.classList.add('prl');q.innerHTML='<p>Це твій код."),
 ("встав у грі на іншому телефоні.","встав у грі на іншому пристрої."),
 ("<small class=\"per\"></small>'),t=q.querySelector('.pc1');t.value=await progCode();","<small class=\"per\"></small>';const t=q.querySelector('.pc1');t.value=await progCode();"),
 ("BOOT.put(o);BOOT.frozen=1;location.reload()}}}\n","BOOT.put(o);BOOT.frozen=1;location.reload()}}\n"),
 ("if(!SITE)return;if('serviceWorker' in navigator)navigator","if(!SITE)return;if('serviceWorker' in navigator&&!PC_)navigator"),
 ("if(ALONE)setTimeout(dlAll,4000);else if(!sessionStorage.shtAsk)","if(PC_)return;if(ALONE)setTimeout(dlAll,4000);else if(touch&&!sessionStorage.shtAsk)"),
])
s=open(B+'app.js',encoding='utf8').read();assert s.count('\nappCard();')==1;s=s.replace('\nappCard();','');open(B+'app.js','w',encoding='utf8').write(s)
s=open(B+'pc.js',encoding='utf8').read().rstrip('\n')+'\nappCard();\n';open(B+'pc.js','w',encoding='utf8').write(s)
ed('acc.js',[
 (" const b=document.createElement('button');b.type='submit';b.textContent=ed?'Зберегти':'Почати гру';rb.append(b);",
  " const b=document.createElement('button');b.type='submit';b.textContent=ed?'Зберегти':'Почати гру';rb.append(b);if(!ed&&SITE){const c=document.createElement('button');c.type='button';c.className='rt';c.textContent=PC_||!touch?'Вже граєш на телефоні? Забери свій прогрес':'Вже маєш акаунт? Забери його з іншого пристрою';c.onclick=()=>trOpen(1);f.append(c)}")])
ed('ml.js',[
 ("[0,'Натисни на рахунок угорі, щоб побачити обидві команди.'],\n [1,'Щоб відчинити двері, просто натисни на них.'],",
  "[0,'Натисни на рахунок угорі, щоб побачити обидві команди.',1],\n [0,'Tab показує рахунок і обидві команди.',2],\n [0,'Колесо миші перемикає зброю, а Q бере попередню.',2],\n [0,'Клавіша 4 обирає, яку гранату кине G.',2],\n [1,'Щоб відчинити двері, просто натисни на них.',1],\n [1,'Двері відчиняє клавіша E.',2],"),
 ("MLF.filter(f=>!f[0]||f[0]==1&&nw||f[0]==2&&gm==0||f[0]==3&&gm==4)","MLF.filter(f=>(!f[2]||(f[2]==1)==touch)&&(!f[0]||f[0]==1&&nw||f[0]==2&&gm==0||f[0]==3&&gm==4))"),
 ("lastN=-1;if(touch)$('ctl').style.display='block';DRW=0;","lastN=-1;if(touch)$('ctl').style.display='block';else plock();DRW=0;"),
 ("say('Час закупівлі: натисни КУПИТИ',1900)","say('Час закупівлі: натисни '+(touch?'КУПИТИ':'B'),1900)"),
 ("<u>Торкнись, щоб пропустити</u>","<u>'+(touch?'Торкнись':'Натисни пробіл')+', щоб пропустити</u>"),
])
ed('on.js',[("on('onUp',()=>{onKeep();location.reload()})","on('onUp',()=>{onKeep();PC_?PC_.update():location.reload()})")])
c=open(B+'boot.css',encoding='utf8').read().rstrip('\n')
c+='''
/* a computer: no phone words, wide maps, the keys beside the settings */
.pc{display:none}.kb .pc{display:inline}.kb .ph,.kb #pSet .act{display:none!important}:where(.kb) *{scrollbar-width:thin;scrollbar-color:#55606d transparent}.kb button{cursor:pointer}.kb button:disabled{cursor:default}.kb #menu button:hover:not(:disabled),.kb .sht button:hover:not(:disabled),.kb .sgo:hover,.kb #onl button:hover:not(:disabled),.kb #buyO button:hover:not(:disabled),.kb #reg button:hover{filter:brightness(1.13)}
.kb #menu .diff.maps{grid-template-columns:repeat(12,1fr);gap:14px;max-width:1500px}.kb #menu .diff.maps button{grid-column:span 3;aspect-ratio:auto;height:clamp(120px,21vh,300px);font-size:19px!important}.kb #menu .diff.maps button:nth-of-type(-n+3){grid-column:span 4;height:clamp(140px,26vh,380px)}.kb #menu .diff.maps button.sel{transform:none;box-shadow:0 0 0 2px #fff,0 10px 26px rgba(0,0,0,.5)!important}
'''+''.join(f'.kb #menu #mapSel button[data-m="{i}"]{{background:linear-gradient(180deg,rgba(0,0,0,0) 52%,rgba(8,12,18,.85)),url(maps/w{i}.jpg?v=5) center/cover}}' for i in range(7))+'''
.kb #pSet.sel{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px 26px;max-width:1160px;margin:0 auto;align-items:start}.kb #pSet>*{grid-column:2;width:auto;max-width:none;margin:0}.kb #pSet #sets{grid-column:1;grid-row:1/span 9;max-width:none;margin:0}
.kls{background:rgba(0,0,0,.28);border-radius:10px;padding:14px 16px}.kls h3{margin:0 0 10px;font:17px 'Russo One',sans-serif;color:#fff}.kls>div{columns:2;column-gap:20px}.kls p{display:flex;align-items:center;gap:10px;margin:0;padding:4px 0;break-inside:avoid;font-size:14px;line-height:1.2;color:#d5dce5}.kls kbd{flex:none;min-width:84px;box-sizing:border-box;text-align:center;font:600 12.5px Rubik,sans-serif;color:#ffd9ae;background:rgba(255,160,70,.13);border:1px solid rgba(255,170,90,.32);border-radius:6px;padding:4px 7px}
#pcX{width:38px;height:38px;border:1px solid rgba(255,255,255,.14);border-radius:8px;background:rgba(255,255,255,.06);color:#c9d3de;display:grid;place-items:center;padding:0;font:600 14px Rubik,sans-serif}#pcX svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round}#pcX.q{width:auto;padding:0 14px;background:#c8362c;border-color:#ff8177;color:#fff}
.kb #reg .rg{width:386px}.kb #reg .ra{flex-wrap:wrap;overflow:visible}#reg .rt{width:100%;min-height:36px;padding:4px 8px;border:0;background:none;box-shadow:none;color:#ffc389;font:500 13px/1.25 Rubik,sans-serif;text-decoration:underline;text-underline-offset:3px}
.sht.hi{z-index:330}.trm{display:flex;gap:8px}.trm button{flex:1;min-height:42px;border:1px solid rgba(255,255,255,.16);border-radius:9px;background:rgba(255,255,255,.06);color:#d5dce5;font:600 14px Rubik,sans-serif}.trm button.sel{background:rgba(255,130,40,.2);border-color:#ff8a2a;color:#fff}.trb,.prl{display:flex;flex-direction:column;gap:9px}.trc{display:block;text-align:center;font:38px/1.1 'Russo One',sans-serif;letter-spacing:.08em;color:#ffb35c}.trs{text-align:center;color:#9fd18a!important}.trs:empty,.tro:empty{display:none}.sht .trn{color:#fff;font-size:16px}.sht .tro{color:#ffb37a}.sht #trS input,.sht .pin input[inputmode]{letter-spacing:.08em;font-size:20px;text-align:center}.sht details summary{font-size:12.5px;color:#93a1b1;padding:4px 0}.sht details>div{margin-top:8px}
.sht .adr{display:block;text-align:center;font:20px 'Russo One',sans-serif;color:#ffb35c;word-break:break-all;-webkit-user-select:text;user-select:text;padding:4px 0}
'''
open(B+'boot.css','w',encoding='utf8').write(c)
p='/tmp/claude-0/s/820588600785/scratchpad/bt/ins.py';s=open(p,encoding='utf8').read();assert s.count("'on.js','ban.js')")==1;s=s.replace("'on.js','ban.js')","'on.js','ban.js','pc.js')");open(p,'w',encoding='utf8').write(s)
