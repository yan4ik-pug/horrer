#!/bin/bash
# pictures of models of the steel works: bash shx6.sh "arcf();ladle()" cols size [modules]
cd /tmp/claude-0/s/820588600785/scratchpad/mk
L=$(python3 - "$1" <<'P'
import sys
o=[]
for i,q in enumerate(x for x in sys.argv[1].split(';') if x.strip()):
    p=q.split('@');v=p[1].split(',') if len(p)>1 else []
    y=float(v[0]) if v else 30;t=float(v[1]) if len(v)>1 else 14;o.append((p[0].strip(),{'yaw':y,'pitch':t,'zoom':1.0}))
print(o)
P
)
timeout 100 python3 shx.py "$L" $2 $3 $4 2>&1 | tail -2 | cut -c1-500
