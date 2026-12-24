# strokes of one knife: bash kfs.sh tag skin [frames] [gap]
cd /tmp/claude-0/s/820588600785/scratchpad; timeout 115 node kfilm.js $1 ${3:-9} 480 270 testA.html "$(python3 - $2 ${3:-9} <<'P'
import json,sys
sk=int(sys.argv[1]);n=int(sys.argv[2]);print(json.dumps([[5,sk,136,f"T.knStart({i})",n,2,f"{i}"] for i in range(5)]+[[5,sk,136,"T.stab()",n,4,"5"]]))
P
)"
