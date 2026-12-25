# map 4: sound of steps, new pictures in the menu
import re as re_
sub("p.z<41)?'stHard':STK[mapI];","p.z<41)?'stHard':mapI==4&&BM.m?(p.z>45||p.x>27.4&&p.z>8||p.x<-43.6&&p.z>19?'stGrass':'stHard'):STK[mapI];")
m=re_.search(r"const MBG=\[(.*?)\];",s);L=re_.findall(r"'([^']*)'",m.group(1));L[4]=open('/tmp/claude-0/s/820588600785/scratchpad/bt/mbg4.txt').read();s=s[:m.start()]+"const MBG=["+','.join("'"+b+"'" for b in L)+"];"+s[m.end():]
sub("jpg?v=4","jpg?v=5",9)
