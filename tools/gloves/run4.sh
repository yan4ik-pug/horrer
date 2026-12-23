#!/bin/bash
# run4.sh out keys... : up to 4 at once, then one sheet
o=$1;shift;printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'python3 grips.py {} > g/{}.log 2>&1';for k in "$@";do cat g/$k.log;done
python3 - $o "$@" <<'P'
import sys
from PIL import Image
I=[Image.open(f'g/{k}.jpg') for k in sys.argv[2:]];im=Image.new('RGB',(I[0].width,276*len(I)))
for i,a in enumerate(I): im.paste(a,(0,276*i))
im.save(sys.argv[1],quality=86)
P
