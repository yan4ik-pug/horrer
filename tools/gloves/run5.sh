#!/bin/bash
o=$1;shift;printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'python3 grip2.py {} > g/{}b.log 2>&1';for k in "$@";do cut -c1-260 g/${k}b.log;done
python3 - $o "$@" <<'P'
import sys
from PIL import Image
I=[Image.open(f'g/{k}b.jpg') for k in sys.argv[2:]];im=Image.new('RGB',(I[0].width,276*len(I)))
for i,a in enumerate(I): im.paste(a,(0,276*i))
im.save(sys.argv[1],quality=86)
P
