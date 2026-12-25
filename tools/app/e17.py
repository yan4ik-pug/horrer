# new pictures of map 3 in the menu
import re as re_
m=re_.search(r"const MBG=\[(.*?)\];",s);L=re_.findall(r"'([^']*)'",m.group(1));L[3]=open('/tmp/claude-0/s/820588600785/scratchpad/bt/mbg3.txt').read();s=s[:m.start()]+"const MBG=["+','.join("'"+b+"'" for b in L)+"];"+s[m.end():]
sub("jpg?v=3","jpg?v=4",9)
