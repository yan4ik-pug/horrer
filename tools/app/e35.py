# the map that was picked last is loaded first and stands picked in the menu
sub("return O}\nbuildMap(0);\n","return O}\n// the map that was picked last is loaded first\nlet M0=0;try{const q=JSON.parse(localStorage.getItem('shturm')||'{}').set;if(q&&MAPS[q.mp])M0=+q.mp}catch(e){}\nbuildMap(M0);\n")
sub("pick('mapSel',b=>{buildMap(+b.dataset.m);needNew=true;agPre()});","pick('mapSel',b=>{buildMap(+b.dataset.m);SET.mp=+b.dataset.m;save();needNew=true;agPre()});if(M0)$('mapSel').querySelectorAll('button').forEach(x=>x.classList.toggle('sel',+x.dataset.m===M0));")
