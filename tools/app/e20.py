# steps on the fortress: grass and mud outside the walls, in the moat and in the gardens, stone everywhere else
sub(":STK[mapI];",":mapI==5&&BM.m?(p.z>46||p.y<-1&&p.z>8&&p.z<14.4&&Math.abs(p.x)<34||p.x<-33.4&&p.z<-26&&p.z>-46||Math.abs(p.x)<12.6&&p.z<-34.8&&p.z>-41.2?'stGrass':'stHard'):STK[mapI];")
# pictures of the fortress in the menu
import re as re_
m=re_.search(r"const MBG=\[(.*?)\];",s);L=re_.findall(r"'([^']*)'",m.group(1));assert len(L)==7;L[5]=open('/tmp/claude-0/s/820588600785/scratchpad/bt/mbg5.txt').read();s=s[:m.start()]+"const MBG=["+','.join("'"+b+"'" for b in L)+"];"+s[m.end():]
sub("jpg?v=5","jpg?v=6",9)
