// the few things the page may ask of the program
const {contextBridge,ipcRenderer}=require('electron');
contextBridge.exposeInMainWorld('PC',{v:1,ver:(process.argv.find(a=>a.startsWith('--ver='))||'').slice(6),quit:()=>ipcRenderer.send('quit'),full:()=>ipcRenderer.send('full'),isFull:()=>ipcRenderer.sendSync('isfull'),update:()=>ipcRenderer.send('update'),onFull:f=>{ipcRenderer.on('full',(e,v)=>f(!!v))},onUpd:f=>{ipcRenderer.on('upd',(e,x)=>f({got:+x.got||0,all:+x.all||0,err:x.err?String(x.err):''}))}});
ipcRenderer.on('esc',()=>{const l=!!document.pointerLockElement;(document.activeElement||document.body||document).dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true,cancelable:true}));if(l)setTimeout(()=>{if(document.pointerLockElement)document.exitPointerLock()},0)});
// while somebody plays, nothing is fetched in the background
addEventListener('DOMContentLoaded',()=>document.addEventListener('pointerlockchange',()=>ipcRenderer.send('lock',!!document.pointerLockElement)));
