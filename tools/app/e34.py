# the first start loads less: things of the old maps (d/8) only when a new map cannot be shown
sub("const PRD=D.PRD;","let PRD=D.PRD;const oldSt=()=>PRD?Promise.resolve():FF('d/8.json',1,{p:0}).then(b=>{PRD=JSON.parse(new TextDecoder().decode(b)).PRD});")
sub("function buildMap(i){WBX=null;if(v2on(i)){v2build(i);return}v2off();RSD=9301+i*7919;_buildMap(i)}","function buildMap(i){WBX=null;if(v2on(i)){v2build(i);return}if(!PRD){oldSt().then(()=>{if(mapI===i||!BM.m){buildMap(i);resetRound()}});return}v2off();RSD=9301+i*7919;_buildMap(i)}")
