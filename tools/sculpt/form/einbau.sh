# einbau.sh <modell> <id> <Name> <Held-Index> <Turm1> <Turm2> : Werkzeuge sichern, bauen, Porträts, Figurentest, Spielbilder, Vergleichsbild <modell>_neu.jpg
D=/tmp/claude-0/s/192687091805/scratchpad; cd /home/user/runenturm; export NODE_PATH=/opt/node22/lib/node_modules
cp $D/form/{form,$1,backen,schau}.py $D/form/{alles,einbau,z}.sh $D/form/skelett.py tools/sculpt/form/; grep -q "TON = new Set(.*'$2'" fig_test.mjs || sed -i "s/\(TON = new Set(\[[^]]*\)\])/\1, '$2'])/" fig_test.mjs
./build.sh; bash $D/form/bilder.sh $2; node fig_test.mjs 2>&1 | grep -E "OK|statt|Error"
(timeout 200 node $D/refh.js $5 2 $4 $D/q/b1.png 3 | tail -1 | cut -c1-100) & (timeout 200 node $D/refh.js $6 2 $4 $D/q/b2.png 2 | tail -1 | cut -c1-100) & wait
python3 -I - $1 $2 <<'PY'
import sys; from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/192687091805/scratchpad/'; m,i=sys.argv[1:3]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28);o=Image.new('RGB',(2105,900),(44,36,78));d=ImageDraw.Draw(o)
for k,(q,t) in enumerate(((D+f'figalt/{i}_p.webp','Vorher'),(f'src/fig/{i}_p.webp','Neu'),(f'src/fig/{i}_p1.webp','Royal Gold'),(f'src/fig/{i}_p2.webp','Starfire'))):
    im=Image.open(q).convert('RGBA').resize((384,384)); x,y=15+(k%2)*400,50+(k//2)*440; o.paste(im,(x,y),im); d.text((x+6,y-38),t,font=f,fill=(255,214,120))
for k in(0,1): o.paste(Image.open(D+f'q/b{k+1}.png').convert('RGB').resize((393,850)),(840+k*410,45))
z=Image.open(D+'form/z.jpg');w,h=z.width//3,z.height//2
for k,(a,b) in enumerate(((0,0),(1,1))): o.paste(z.crop((a*w,b*h,a*w+w,b*h+h)).resize((420,420)),(1670,45+k*430))
d.text((840,8),'Im Spiel',font=f,fill=(255,214,120)); d.text((1670,8),'In Bewegung',font=f,fill=(255,214,120)); o.save(D+m+'_neu.jpg',quality=93)
PY
