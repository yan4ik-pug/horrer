import re
D='/home/user/horrer/tryvoha/';f=open(D+'flight.js').read()
def q(a,b):
  global f
  if b in f:return
  assert f.count(a)==1,(f.count(a),a);f=f.replace(a,b)
q("alarms();moreL=lay()}","alarms();const o=near.c.map(c=>c.i).join();moreL=lay();if(near.c.map(c=>c.i).join()!==o){wl.clear();dirty=true}}")
q("d=Math.hypot(dx,dz);tx=","d=Math.hypot(dx,dz);if(warp>5&&d<s.v*60)setWarp(5);if(warp>1&&d<s.v*18)setWarp(1);tx=")
open(D+'flight.js','w').write(f)
s=open(D+'index.html').read()
def r(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
s=s.replace("#al{position:absolute;left:12px;right:12px;bottom:calc(292px + var(--b))","#al{position:absolute;left:12px;right:12px;top:calc(var(--t) + 172px)");open(D+'index.html','w').write(s)
r('<title>Карта тривог</title>','<title>Карта тривог</title>\n<meta name="claude:search" content="Темна карта України по районах у стилі застосунку повітряних тривог, з вигаданим прикладом тривог. Є 3D-симулятор польоту в масштабі один до одного: FPV-дрон, дрон-крило, крилата ракета й балістика над містами, річками та полями, з ігровою сиреною, джойстиком, ніччю та прискоренням часу.">')
s,n=re.subn(r'\n  <label for="feed">.*?</p>\n','\n',s,flags=re.S);assert n==1
s,n=re.subn(r"\$\('feed'\)\.value=feed;.*?\n.*?\n",'',s);assert n==1
r("let feed=store.get('feed')||FEED,","let feed='',");r("'Повернутися до справжніх даних':'Показати приклад'","'Сховати приклад':'Показати приклад'")
r("'Це приклад, а не справжні тривоги.'","'Це приклад, а не справжні тривоги. Справжні дивись в офіційному застосунку.'")
r("'Дані ще не підключені. Встав адресу посередника в налаштуваннях.'","'Тут немає живих даних. Це не означає, що тривоги немає: дивись офіційний застосунок.'")
r('<button data-go="set">Відкрити налаштування</button>','<button hidden></button>');r("$('msg').lastChild.hidden=demo||!!feed;","");r("Тривоги: siren.pp.ua. Межі","Тривоги на карті: вигаданий приклад. Межі")
r("fit();draw();load();setInterval(load,10000);","fit();tried=true;$('demo').click();");r("document.addEventListener('visibilitychange',()=>{if(!document.hidden)load()});","")
r("const r=await fetch('geo.json');if(!r.ok)throw 0;G=await r.json()","G=JSON.parse($('geo').textContent)")
i=s.index("const s=u=>new Promise");j=s.index("F=Flight(",i);s=s[:i]+s[j:];r("await w.json()","JSON.parse($('wd').textContent)")
r("$('fly').textContent='Завантажую…';","$('fly').textContent='Завантажую…';await new Promise(r=>setTimeout(r,60));")
e=lambda p:open(p).read().replace('</script','<\\/script')
r("<script>\nconst FEED",'<script type="application/json" id="geo">'+e(D+'geo.json')+'</script>\n<script type="application/json" id="wd">'+e(D+'world.json')+"</script>\n<script>"+e(D+'../tools/app/three.min.js')+"</script>\n<script>"+e(D+'flight.js')+"</script>\n<script>\nconst FEED")
open('one/karta-tryvoh.html','w').write(s)

# підказка, якщо код не запускається, і рядок з помилкою на екрані
p='one/karta-tryvoh.html';s=open(p).read();a='<div id="view">';assert s.count(a)==1
s=s.replace(a,"""<noscript><p style="position:fixed;inset:0;z-index:9;margin:0;padding:80px 24px;background:#151a20;font-size:20px">Тут сторінка не працює, бо перегляд файлів не запускає код. Відкрий її в Safari: yan4ik-pug.github.io/horrer/tryvoha/</p></noscript>
<script>addEventListener('error',function(e){if(!e.message)return;var d=document.createElement('p');d.textContent='Помилка: '+e.message+' (рядок '+e.lineno+'). '+navigator.userAgent;d.style.cssText='position:fixed;left:10px;right:10px;bottom:90px;z-index:9;margin:0;padding:10px;background:#7a2f2a;color:#fff;font-size:13px;border-radius:8px';document.body.appendChild(d)})</script>
"""+a);open(p,'w').write(s)
