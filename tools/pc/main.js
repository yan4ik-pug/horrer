// «Штурм: Пустеля» for Windows: the game of the site in a window of its own.
// The program itself is only the window. The game comes from the site at the first start and stays on the disk; later only what changed is fetched, so it plays together with the phones, and without the internet too.
const {app,BrowserWindow,protocol,net,shell,session,ipcMain,Menu}=require('electron');
const fs=require('fs'),fsp=fs.promises,path=require('path'),crypto=require('crypto');
const OWN='yan4ik-pug/horrer',BR='gh-pages',SITE=process.env.SHT_SITE||'https://yan4ik-pug.github.io/horrer/',RAW=process.env.SHT_RAW||'https://raw.githubusercontent.com/'+OWN,API=process.env.SHT_API||'https://api.github.com/repos/'+OWN,HOME='game://shturm/';
app.setName('Shturm');app.setAppUserModelId('ua.shturm.pustelya');if(process.env.LOCALAPPDATA&&!app.commandLine.hasSwitch('user-data-dir'))app.setPath('userData',path.join(process.env.LOCALAPPDATA,'Shturm'));
if(!app.requestSingleInstanceLock())app.exit(0);
const sw=(k,v)=>app.commandLine.appendSwitch(k,v);
sw('force_high_performance_gpu');sw('ignore-gpu-blocklist');sw('enable-unsafe-swiftshader');sw('disable-domain-blocking-for-3d-apis');sw('autoplay-policy','no-user-gesture-required');
// a laptop with a touch screen is still played with the mouse
sw('touch-events','disabled');
// the one who hosts a match may look into another window: the match goes on
sw('disable-renderer-backgrounding');sw('disable-background-timer-throttling');sw('disable-backgrounding-occluded-windows');sw('disable-features','WebRtcHideLocalIpsWithMdns,HardwareMediaKeyHandling,CalculateNativeWinOcclusion,SkiaGraphite');
protocol.registerSchemesAsPrivileged([{scheme:'game',privileges:{standard:true,secure:true,supportFetchAPI:true,stream:true,codeCache:true}}]);
const UD=app.getPath('userData'),STORE=path.join(UD,'files'),NOW=path.join(UD,'game.json'),FULL=path.join(UD,'full.json'),WS=path.join(UD,'window.json');fs.mkdirSync(STORE,{recursive:true});
const readJ=(f,d)=>{try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){return d}},writeJ=(f,o)=>{fs.writeFileSync(f+'.new',JSON.stringify(o));fs.renameSync(f+'.new',f)};
const T0=Date.now(),log=(...a)=>{try{const f=path.join(UD,'log.txt');if(fs.existsSync(f)&&fs.statSync(f).size>2e5)fs.rmSync(f);fs.appendFileSync(f,new Date().toISOString()+' +'+((Date.now()-T0)/1000).toFixed(1)+' '+a.join(' ')+'\n')}catch(e){}},nap=ms=>new Promise(r=>setTimeout(r,ms));
// a video card whose driver falls over again and again or gives no 3D: the program starts once more and draws another way, at last without the card (slow, but it runs). After three days the usual way is tried again
const GP=path.join(UD,'gpu.json'),WAYS=['','gl','swiftshader'];let way=(o=>o&&Date.now()-o.t<2592e5&&WAYS[o.n]?o.n:0)(readJ(GP)),falls=[],no3=0;if(way){sw('use-gl','angle');sw('use-angle',WAYS[way])}
const other=w=>{if(other.on||way>=WAYS.length-1)return;other.on=1;way++;log('3D another way:',WAYS[way],'because',w);try{writeJ(GP,{n:way,t:Date.now()})}catch(e){}app.relaunch({args:process.argv.slice(1)});app.exit(0)};
// some falls are not reported: then the process of the graphics is missing, or it is a new one again and again
const watch=()=>{let pid=0,n=0,at=Date.now();const t=setInterval(()=>{const q=Date.now(),g=app.getAppMetrics().find(x=>x.type==='GPU');if(g){at=q;if(g.pid!==pid){pid=g.pid;n++}}if(n>4||q-at>(way?7000:20000)){clearInterval(t);other(g?'the graphics begin again and again':'no graphics')}else if(q-T0>60000)clearInterval(t)},500)};
// ---- the files: each is kept under the number of its content (as git counts it) ----
// a game is {id,commit,files:{path:[number,size]}}; cur is the present one, full.json names the last one that is here completely
const good=g=>g&&g.files&&g.files['index.html']?g:null,place=f=>path.join(STORE,f[0]),has=f=>fs.existsSync(place(f)),need=(g,q)=>[...new Map(Object.entries(g.files).filter(([p,f])=>(!q||q(p))&&!has(f)).map(([p,f])=>[f[0],[p,f]])).values()];
const CORE=p=>/^(index\.html|three\.min\.js|fonts\/.*|d\/k\.jpg)$/.test(p),use=p=>!/^(sw\.js|\.nojekyll|pc\.json|pc\/.*|app\/s_.*)$/.test(p),blob=b=>crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
let cur=good(readJ(NOW)),lock=false,tick=()=>{};
// gives up only when nothing has come for a while: a slow line is no error
async function get(u,ms,on,o){const c=new AbortController();let t=setTimeout(()=>c.abort(),ms);const more=()=>{clearTimeout(t);t=setTimeout(()=>c.abort(),ms)};try{const r=await net.fetch(u,{signal:c.signal,cache:'no-store',...o});if(!r.ok)throw Error(r.status+' '+u.slice(0,120));const a=[];for await(const x of r.body){a.push(Buffer.from(x));more();on&&on(x.length)}return Buffer.concat(a)}finally{clearTimeout(t)}}
const run=new Map();function fetchFile(p,f){let j=run.get(f[0]);if(!j){j=load(p,f).finally(()=>run.delete(f[0]));run.set(f[0],j)}return j}
async function load(p,f){const e=p.split('/').map(encodeURIComponent).join('/'),rev=cur&&cur.commit||BR;let err;
 for(const u of [SITE+e+'?'+f[0].slice(0,8),RAW+'/'+rev+'/'+e,SITE+e+'?'+Date.now()]){let n=0;try{const b=await get(u,20000,x=>{n+=x;tick(x)});if(blob(b)===f[0]){const q=place(f)+'.'+process.pid;await fsp.writeFile(q,b);await fsp.rename(q,place(f));return b}err=Error('other content: '+p)}catch(x){err=x}tick(-n)}
 throw err}
// ---- the newest game: the site names all its files; if it does not, GitHub does ----
async function newest(){for(const u of [SITE+'pc.json?'+Date.now(),RAW+'/'+BR+'/pc.json'])try{const m=JSON.parse(await get(u,6000)),g={id:m.id,commit:'',files:{}};for(const p in m.files)if(use(p))g.files[p]=m.files[p];if(good(g)&&g.id)return g}catch(e){log('list',e.message)}
 const J=async u=>JSON.parse(await get(u,8000)),b=await J(API+'/branches/'+BR),t=await J(API+'/git/trees/'+b.commit.commit.tree.sha+'?recursive=1'),g={id:'t'+t.sha,commit:b.commit.sha,files:{}};if(t.truncated)throw Error('list cut');for(const e of t.tree)if(e.type==='blob'&&use(e.path))g.files[e.path]=[e.sha,e.size];if(!good(g))throw Error('no game');return g}
// at the start only the page itself has to be here; its pictures and maps come when it asks for them and by and by in the background
async function renew(say){const n=await newest(),L=need(n,CORE),all=L.reduce((s,[,f])=>s+f[1],0);let got=0,last=0;if(L.length){say({got,all});tick=x=>{got+=x;const t=Date.now();if(t-last>80){last=t;say({got:Math.max(0,got),all})}};const old=cur;try{await Promise.all(L.map(([p,f])=>fetchFile(p,f)))}finally{tick=()=>{};cur=old}say({got:all,all})}
 if(!cur||cur.id!==n.id){cur=n;writeJ(NOW,cur);log('game',n.id.slice(0,8),L.length,'files first')}
 get(API+'/commits/'+BR,8000,null,{headers:{accept:'application/vnd.github.sha'}}).then(b=>{const c=String(b).trim();if(/^[0-9a-f]{40}$/.test(c)&&cur===n)cur.commit=c}).catch(()=>{})}
let rests=0;async function rest(){const me=++rests,g=cur,L=g?need(g):[];if(!g)return;let bad=0,k=0;await nap(4000);
 await Promise.all([1,2,3,4].map(async()=>{while(k<L.length&&me===rests){while(lock&&me===rests)await nap(700);if(me!==rests)return;const [p,f]=L[k++];if(has(f))continue;try{await fetchFile(p,f)}catch(e){bad++;log('later',p,e.message);await nap(4000)}}}));if(me!==rests)return;
 if(need(g).length){if(bad<L.length)setTimeout(()=>me===rests&&rest(),30000);return}
 const o=readJ(FULL);if(!o||o.id!==g.id){writeJ(FULL,g);log('all here',L.length,'files fetched')}const keep=new Set(Object.values(g.files).map(f=>f[0]));for(const f of fs.readdirSync(STORE))if(!keep.has(f))fs.rmSync(path.join(STORE,f),{force:true})}
// ---- the page gets its files from the disk, what is not there yet from the site ----
const MIME={html:'text/html; charset=utf-8',js:'text/javascript; charset=utf-8',json:'application/json',webmanifest:'application/manifest+json',jpg:'image/jpeg',png:'image/png',webp:'image/webp',woff2:'font/woff2'},no=s=>new Response('',{status:s});
async function serve(q){const u=new URL(q.url);let p;try{p=decodeURIComponent(u.pathname).replace(/^\/+/,'')||'index.html'}catch(e){return no(404)}if(u.host!=='shturm'||p.includes('..'))return no(404);
 let b;try{if(/^wait(\.html$|\/[\w.-]+$)/.test(p))b=await fsp.readFile(path.join(__dirname,p));else{const f=cur&&Object.prototype.hasOwnProperty.call(cur.files,p)&&cur.files[p];if(!f)return no(404);b=await fsp.readFile(place(f)).catch(()=>fetchFile(p,f))}}catch(e){log('lost',p,e.message);return no(503)}
 return new Response(b,{headers:{'content-type':MIME[p.split('.').pop()]||'application/octet-stream','content-length':String(b.length),'cache-control':'no-store'}})}
// ---- the window ----
let win=null,ws={full:true,w:1280,h:720,...readJ(WS,{})};const save=()=>{try{writeJ(WS,ws)}catch(e){}},tell=(k,x)=>{if(win&&!win.isDestroyed())win.webContents.send(k,x)};
// the picture is laid out for a height of 720 points and grows with the screen
const fit=()=>{if(!win)return;const [w,h]=win.getContentSize();if(w>0&&h>0)win.webContents.setZoomFactor(Math.max(.6,Math.min(5,h/720,w/1180)))};
const full=v=>{if(!win)return;v=v==null?!win.isFullScreen():v;win.setFullScreen(v);ws.full=v;save();tell('full',v)};
let going=null;const start=()=>going||(going=begin().catch(e=>log('start',e.message)).finally(()=>{going=null}));
async function begin(){if(!win)return;rests++;lock=false;await win.loadURL(HOME+'wait.html').catch(e=>log('wait',e.message));const t=Date.now();let err='';
 if(net.isOnline())try{await renew(x=>tell('upd',x))}catch(e){err=e.message;log('update',err)}else err='offline';
 // without the internet: the last game that is here completely
 if(err&&(!cur||need(cur).length)){const o=good(readJ(FULL));if(o&&!need(o).length)cur=o;else if(!cur||need(cur,CORE).length){tell('upd',{err});log('no game yet');return}}
 log('ready in',Date.now()-t,'ms');if(!win)return;await win.loadURL(HOME).catch(e=>log('page',e.message));rest()}
function open(){win=new BrowserWindow({width:ws.w,height:ws.h,minWidth:760,minHeight:430,fullscreen:ws.full,show:false,backgroundColor:'#07090c',title:'Штурм: Пустеля',icon:path.join(__dirname,'icon.png'),autoHideMenuBar:true,webPreferences:{preload:path.join(__dirname,'preload.js'),contextIsolation:true,nodeIntegration:false,sandbox:true,backgroundThrottling:false,spellcheck:false,additionalArguments:['--ver='+app.getVersion()],devTools:!app.isPackaged||!!process.env.SHT_DEV}});
 const c=win.webContents;log('window');const see=w=>{if(!win||win.isVisible()||process.env.SHT_HIDE)return;log('show',w);win.show();win.focus();log('seen')};win.once('ready-to-show',()=>see('ready'));setTimeout(()=>see('late'),3000);win.on('closed',()=>{win=null;rests++});
 win.on('resize',()=>{fit();if(!win.isFullScreen()&&!win.isMaximized()){[ws.w,ws.h]=win.getSize();clearTimeout(open.t);open.t=setTimeout(save,500)}});c.on('did-navigate',fit);c.on('dom-ready',fit);c.on('did-finish-load',()=>{fit();log('shown',c.getURL())});
 // Esc lets the mouse go and opens the pause at once, without the browser's delay before it can be caught again
 c.on('before-input-event',(e,i)=>{if(i.type!=='keyDown')return;if(i.key==='F11'||i.key==='Enter'&&i.alt){e.preventDefault();if(!i.isAutoRepeat)full()}else if(i.key==='Escape'){e.preventDefault();if(!i.isAutoRepeat)c.send('esc')}});
 c.setWindowOpenHandler(({url})=>{if(/^https:\/\//.test(url))shell.openExternal(url);return{action:'deny'}});c.on('will-navigate',(e,u)=>{if(!u.startsWith(HOME)){e.preventDefault();if(/^https:\/\//.test(u))shell.openExternal(u)}});
 let n=0;c.on('render-process-gone',(e,d)=>{log('page fell',d.reason,d.exitCode);if(d.reason!=='clean-exit'&&n++<3)setTimeout(()=>win&&win.loadURL(HOME),400)});c.on('console-message',e=>{if(e.level!=='error')return;const m=String(e.message);log('page:',m.slice(0,300));if(/^THREE\.WebGLRenderer: .*creating WebGL/.test(m)&&++no3>2)other('no WebGL')});start()}
app.on('second-instance',()=>{if(win){if(win.isMinimized())win.restore();win.focus()}});app.on('window-all-closed',()=>app.quit());app.on('child-process-gone',(e,d)=>{log('fell:',d.type,d.reason,d.exitCode);if(d.type!=='GPU'||d.reason==='clean-exit'||d.reason==='killed')return;const t=Date.now();falls=falls.filter(x=>t-x<30000);if(falls.push(t)>2)other('the driver fell')});
ipcMain.on('quit',()=>app.quit());ipcMain.on('full',()=>full());ipcMain.on('isfull',e=>{e.returnValue=!!win&&win.isFullScreen()});ipcMain.on('update',()=>start());ipcMain.on('lock',(e,v)=>{lock=!!v});
app.whenReady().then(()=>{Menu.setApplicationMenu(null);protocol.handle('game',serve);const ok=new Set(['pointerLock','fullscreen','clipboard-sanitized-write','clipboard-read','keyboardLock']),S=session.defaultSession;S.setSpellCheckerEnabled(false);S.setPermissionRequestHandler((w,p,cb)=>cb(ok.has(p)));S.setPermissionCheckHandler((w,p)=>ok.has(p));log('start',app.getVersion(),process.versions.electron,process.platform,cur?cur.id.slice(0,8):'no game',WAYS[way]);open();watch()});
