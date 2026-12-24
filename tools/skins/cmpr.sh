#!/bin/bash
# all rows of the new skins beside the user's picture: ./cmpr.sh rows... -> ../qk/c{row}.jpg (left the user's picture, right ours)
cd /tmp/claude-0/s/820588600785/scratchpad/sk
one(){ ./rowp.sh $1 ../qk/n$1.jpg 500 250 >/dev/null 2>&1; python3 - $1 <<'P'
import sys
from PIL import Image
r=int(sys.argv[1]);a=Image.open(f'../ns/r{r}.jpg').convert('RGB').resize((2000,750));b=Image.open(f'../qk/n{r}.jpg').convert('RGB').resize((2000,750));o=Image.new('RGB',(2000,1500))
for j in range(3): o.paste(a.crop((0,j*250,2000,j*250+250)),(0,j*500));o.paste(b.crop((0,j*250,2000,j*250+250)),(0,j*500+250))
o.save(f'../qk/c{r}.jpg',quality=88)
P
}
export -f one
printf '%s\n' "$@" | xargs -P2 -I{} bash -c 'one {}'
