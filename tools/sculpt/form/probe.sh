# probe.sh "<ids>" <Breite> <Proben> : Action-Bilder in zwei Prozessen, Übersicht in bild/_.jpg
D=/tmp/claude-0/s/192687091805/scratchpad; cd $D/form; set -- "$1" ${2:-420} ${3:-16}
a=$(echo $1 | tr ' ' '\n' | awk 'NR%2' | paste -sd,); b=$(echo $1 | tr ' ' '\n' | awk 'NR%2==0' | paste -sd,)
for l in $a $b; do nice -n 10 $D/bl/bin/python -W ignore aktion.py $l $2 $3 2>&1 | grep -E "Error|line [0-9]| s$" & done; wait
python3 -I - $1 <<'PY'
import sys; from PIL import Image
l=sys.argv[1:]; n=min(4,len(l)); w=480 if len(l)>2 else 900; o=Image.new('RGB',(n*w,-(-len(l)//n)*w),(38,40,92))
for i,k in enumerate(l): im=Image.open(f'bild/{k}.png').convert('RGBA').resize((w,w)); o.paste(im,(i%n*w,i//n*w),im)
o.save('bild/_.jpg',quality=90)
PY
