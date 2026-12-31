#!/bin/sh
# Bildbogen: ./sheet.sh "Turm Ebene Held" ... -> shots/sheet.png
cd "$(dirname "$0")"; F=""; for a in "$@"; do set -- $a; timeout 200 node shader_shot.js $1 $2 $3 ${4:-2} 2>&1 | grep -v "GPU stall" & F="$F shots/g$1_$2.png"; done; wait
python3 -c "
import sys;from PIL import Image
a=[Image.open(f).convert('RGB') for f in sys.argv[1:]];w,h=a[0].size;r=(len(a)+1)//2
o=Image.new('RGB',(w*2,h*r));[o.paste(x,((i%2)*w,(i//2)*h)) for i,x in enumerate(a)];o.save('shots/sheet.png')" $F
