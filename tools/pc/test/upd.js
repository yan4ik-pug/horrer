// the program fetches its game, keeps it, takes a new version, stands broken files and no internet: xvfb-run node upd.js program port user_data_dir
const {_electron:el}=require('playwright'),fs=require('fs');const [,,EXE,PORT,UD]=process.argv,B='http://127.0.0.1:'+PORT,ctl=async s=>JSON.parse(await (await fetch(B+'/ctl?'+s)).text()),nap=ms=>new Promise(r=>setTimeout(r,ms));fs.rmSync(UD,{recursive:true,force:true});
const LOG=()=>{try{return fs.readFileSync(UD+'/log.txt','utf8')}catch(e){return ''}};let bad=0;const ok=(n,v,x='')=>{if(!v)bad++;console.log(v?'ok  ':'BAD ',n,x)};
async function run(name,f){const from=LOG().length,t0=Date.now(),a=await el.launch({executablePath:EXE,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--user-data-dir='+UD],env:{...process.env,SHT_SITE:B+'/s/',SHT_RAW:B+'/r',SHT_API:B+'/a',HTTPS_PROXY:'',HTTP_PROXY:'',https_proxy:'',http_proxy:''},timeout:30000}),p=await a.firstWindow();
 const o={p,a,log:()=>LOG().slice(from),until:async(re,ms=20000)=>{for(const t=Date.now();Date.now()-t<ms;){const m=re.exec(LOG().slice(from));if(m)return m;await nap(100)}return null},title:()=>p.title().catch(()=>'')};
 try{await f(o)}catch(e){ok(name,0,e.message.slice(0,200))}await a.close().catch(()=>{});if(process.env.V)console.log('--',name,((Date.now()-t0)/1000).toFixed(1)+' s\n'+LOG().slice(from))}
const GAME=/shown game:\/\/shturm\/\n/;
(async()=>{await ctl('v=1&down=1&bad=&raw=1&list=1');
 await run('перший старт без інтернету',async o=>{ok('без інтернету: каже про це',await o.until(/no game yet/));await nap(400);ok('видно кнопку',await o.p.evaluate(()=>getComputedStyle(document.getElementById('e')).display==='flex'));await ctl('down=0');await o.p.click('#r');ok('кнопка «ще раз» відкриває гру',await o.until(GAME),(await o.title()));
  const m=await o.until(/all here (\d+)/,40000);ok('решта докачалась сама',m,m&&m[1]+' файлів')});
 let c=await ctl('');await run('без змін',async o=>{const m=await o.until(/ready in (\d+) ms/);ok('нічого нового: одразу гра',m&&+m[1]<1500&&await o.until(GAME),m&&m[1]+' мс');await nap(5000);c=await ctl('');ok('зайвого не качає',c.n<=2,c.n+' запитів')});
 await ctl('v=2&bad=(index\\.html|maps/0)');await run('нова версія, сайт дає биті файли',async o=>{ok('нова сторінка',await o.until(GAME)&&(await o.title())=='Штурм v2',await o.title());const m=await o.until(/all here (\d+)/,30000);ok('докачала лише змінене',m&&+m[1]<=3,m&&m[1]);const L=JSON.parse(fs.readFileSync(UD+'/full.json')).files,S=new Set(Object.values(L).map(f=>f[0]));await nap(300);ok('старі файли прибрані',fs.readdirSync(UD+'/files').every(f=>S.has(f)));
  ok('файл з диска правильний',await o.p.evaluate(async()=>(await (await fetch('d/new2.json')).json()).v)==2)});
 await ctl('bad=&down=1');await run('без інтернету вдруге',async o=>{const m=await o.until(/ready in (\d+) ms/);ok('без інтернету гра та сама',m&&await o.until(GAME)&&(await o.title())=='Штурм v2',m&&m[1]+' мс')});
 // a new version has begun (only its page has come), then the net is gone: the last whole game is played
 await ctl('down=0&v=3');await run('оновлення обірвалось',async o=>{const g=await o.until(GAME);/* at once: four seconds later the rest is here */await ctl('down=1');ok('почала нову',g&&(await o.title())=='Штурм v3')});
 await run('після обриву',async o=>{ok('грає остання ціла версія',await o.until(GAME)&&(await o.title())=='Штурм v2',await o.title())});
 await ctl('down=0&list=0');await run('сайт без списку',async o=>{ok('без списку гра теж відкривається',await o.until(GAME),(await o.title()));ok('запис про список',/list 404/.test(o.log()))});
 console.log(bad?'ПОМИЛОК: '+bad:'ВСЕ ДОБРЕ')})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
