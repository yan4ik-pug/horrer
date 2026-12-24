// moves the big base64 tables of the page into d/N.json (once): node bt/pack.js
const fs=require('fs'),F='/home/user/horrer/index.html',O='/home/user/horrer/d/';let s=fs.readFileSync(F,'utf8');const n0=s.length;
const end=i=>{let d=0,q=0;for(let k=i;;k++){const c=s[k];if(q){if(c=='\\')k++;else if(c==q)q=0;continue}if(c=='"'||c=="'"){q=c;continue}if(c=='{'||c=='[')d++;if(c=='}'||c==']'){d--;if(!d)return k+1}}};
const T={};for(const h of ['PRD','GLM','BGD','CIMG']){const a='const '+h+'=';if(s.split(a).length!=2)throw Error(a);const i=s.indexOf(a)+a.length,j=end(i);T[h]=eval('('+s.slice(i,j)+')');s=s.slice(0,i)+'D.'+h+s.slice(j)}
let c=0;s=s.replace(/CIMG\["(\w+)"\]="(data:image\/jpeg;base64,[^"]+)";/g,(m,k,v)=>{T.CIMG[k]=v;c++;return ''});if(c!=7)throw Error('cimg '+c);
const P=[['GLM',['asn','ak','r870']],['GLM',['aug','m4','m4s']],['GLM',['p90','tpm','xm','g17']],['GLM',['usp','de']],['GLM',['awp','kn0','kn1','kn2','kn3','kn4','kn5','kn6','kuk']],['GLM',['nhe','nsm','nfl','nmo','c4']],['BGD',Object.keys(T.BGD)],['PRD',Object.keys(T.PRD)],['CIMG',Object.keys(T.CIMG)]];
const left=Object.keys(T).flatMap(h=>Object.keys(T[h]).filter(k=>!P.some(p=>p[0]==h&&p[1].includes(k))));if(left.length)throw Error('left '+left);
fs.mkdirSync(O,{recursive:true});const L=[];P.forEach(([h,ks],i)=>{const o={};ks.forEach(k=>o[k]=T[h][k]);const t=JSON.stringify({[h]:o});fs.writeFileSync(O+(i+1)+'.json',t);L.push([i+1,t.length,h,ks.join(' ')])});
fs.writeFileSync(F,s);console.log(n0,'->',s.length);console.log(L.map(x=>x.join(' ')).join('\n'))
