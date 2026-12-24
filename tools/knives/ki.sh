# idle variants of one knife: bash ki.sh tag skin "[[right,up,back,blade up,left,roll,ex,ey,ez],…]"
python3 - "$1" "$2" "$3" > /tmp/claude-0/s/820588600785/scratchpad/_ki_$1.json <<'P'
import sys,json
tag,sk,V=sys.argv[1],int(sys.argv[2]),json.loads(sys.argv[3])
print(json.dumps([[5,sk,137,"{const v=%s,k=T.SK[T.equip[2]].kt||0;T.KNB[k]=v.slice(0,6);if(v.length>6){T.HEL[2][0]=v[6];T.HEL[2][1]=v[7];T.HEL[2][2]=v[8]}for(const j in T.KNT)delete T.KNT[j]}"%json.dumps(v),1,2,' '.join(str(x) for x in v)] for v in V]))
P
node kfilm.js $1 3 580 276 testA.html "$(cat _ki_$1.json)"
