# the last new map: pictures in the menu, news
import re as re_
m=re_.search(r"const MBG=\[(.*?)\];",s);L=re_.findall(r"'([^']*)'",m.group(1));assert len(L)==7;L[6]=open('/tmp/claude-0/s/820588600785/scratchpad/bt/mbg6.txt').read();s=s[:m.start()]+"const MBG=["+','.join("'"+b+"'" for b in L)+"];"+s[m.end():]
sub("jpg?v=6","jpg?v=7",9)
sub("{const N=[['c_a','Нова зброя',","{const N=[['6','Нові карти','Усі 7 карт зроблено заново','Великі вулиці, будинки з кімнатами й поверхами, підвали і дахи. Двері відчиняються дотиком і розбиваються кулями. Остання новинка: «Завод».'],['c_a','Нова зброя',")
sub("['6','Кубок світу CS2 2026'","['4','Кубок світу CS2 2026'")
# «Грім» is loaded shell by shell: so it must sound like that too
sub("else if(w.m!='ashot'&&w.t=='shotgun'&&!w.mg){for(let i=0;i<5;i++)A('shell',T*(.14+i*.13),.3,RJ(.05));A('pump',T*.84,.36)}","else if(w.t=='shotgun'&&!w.mg){for(let i=0;i<5;i++)A('shell',T*(.14+i*.13),.3,RJ(.05));w.auto?A('bolt',T*.84,.38,.92):A('pump',T*.84,.36)}")
