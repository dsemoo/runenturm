# z.sh figur grob ansichten… : zwei Ansichten gleichzeitig rendern und nebeneinander legen
D=/tmp/claude-0/s/192687091805/scratchpad; cd $D/form; f=$1; g=$2; shift 2; rm -f a_*.png; for v in "$@"; do timeout 280 nice -n 19 $D/bl/bin/python -W ignore schau.py $f a.png $g $v 2>&1 | grep -E "Error|line|fertig" & done; wait
python3 -I -c "
from PIL import Image;import sys
l=[Image.open('$D/form/a_%s.png'%n).convert('RGB') for n in sys.argv[1:]];o=Image.new('RGB',(sum(i.width for i in l),max(i.height for i in l)));x=0
for i in l: o.paste(i,(x,0));x+=i.width
o.save('$D/form/z.jpg',quality=93)" "$@"
