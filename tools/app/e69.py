# no fire by itself; the makers of the models go to the small window "about the game"
import re
sub("['af','Автовогонь, коли приціл на ворогові','t'],","");sub("aimSens fov af hold","aimSens fov hold");sub("'bs','bo','af','lh'","'bs','bo','lh'")
i=s.index("function assist(dt,w){");j=s.index("let afT_hit=false;",i);s=s[:i]+s[j+len("let afT_hit=false;"):].lstrip("\n")
sub("assist(dt,w);","");s=s.replace("af:false,","",1)
m=re.search(r'<details class="cred"><summary>[^<]*</summary><p>(.*?)</p></details>',s,re.S);open('/tmp/claude-0/s/820588600785/scratchpad/bt/cred.txt','w').write(m[1]);s=s.replace(m[0],'<template id="credT">'+m[1]+'</template>')
