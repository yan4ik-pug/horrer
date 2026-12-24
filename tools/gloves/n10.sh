#!/bin/bash
# n10.sh out part keys… : up to four at once, then one sheet
o=$1;w=$2;shift 2;printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "python3 n10.py {} $w > n/{}$w.log 2>&1";for k in "$@";do tail -3 n/$k$w.log | cut -c1-420;done
[ $w = d ] || [ $w = o ] || python3 - $o $w "$@" <<'P'
import sys
from PIL import Image
I=[Image.open(f'n/{k}{sys.argv[2]}.jpg') for k in sys.argv[3:]];im=Image.new('RGB',(I[0].width,276*len(I)))
for i,a in enumerate(I): im.paste(a,(0,276*i))
im.save(sys.argv[1],quality=86)
P
