# bilder.sh "<ids>" [Skins] : fertige Action-Bilder (_a) und Porträts (_p) je Skin nach src/fig, zwei Prozesse
D=/tmp/claude-0/s/192687091805/scratchpad; cd $D/form; S=${2:-0 1 2}
a=$(echo $1 | tr ' ' '\n' | awk 'NR%2' | paste -sd,); b=$(echo $1 | tr ' ' '\n' | awk 'NR%2==0' | paste -sd,)
for l in $a $b; do nice -n 15 $D/bl/bin/python -W ignore aktion.py $l 900 48 $S 2>&1 | grep -E "Error|line [0-9]| s$" & done; wait
python3 -I - "$1" "$S" <<'PY'
import sys; from PIL import Image
F='/home/user/runenturm/src/fig/'
for i in sys.argv[1].split():
    for s in sys.argv[2].split():
        t='' if s=='0' else s; u='_'+t if t else ''; im=Image.open(f'bild/{i}{u}.png').convert('RGBA'); im.crop(im.getchannel('A').point(lambda v:255*(v>8)).getbbox()).save(f'{F}{i}_a{t}.webp',quality=88,method=6); Image.open(f'bild/{i}{u}_k.png').convert('RGBA').save(f'{F}{i}_p{t}.webp',quality=90,method=6)
PY
