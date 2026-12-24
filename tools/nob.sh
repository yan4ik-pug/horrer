python3 - <<'P'
import re
s=open('/home/user/horrer/index.html',encoding='utf8').read()
open('/tmp/claude-0/s/820588600785/scratchpad/nob5.html','w').write(re.sub(r'[A-Za-z0-9+/=]{400,}','<B64>',s))
P
cd /tmp/claude-0/s/820588600785/scratchpad && bash mk.sh && cp test.html testA.html
