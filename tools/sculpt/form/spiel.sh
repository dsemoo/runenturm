# spiel.sh id… : Figur im echten Spiel-Shader aus sechs Momenten, als Raster
D=/tmp/claude-0/s/192687091805/scratchpad; cd /home/user/runenturm; O=$2; [ -n "$O" ] || O='{"w":3,"W":700,"H":620,"fps":10,"d":6.2,"y":0.95,"at":[0.4,1.8,2.2,3.4,3.7,4.0]}'; timeout 170 bash tools/sculpt/reel.sh "$1" $D/form/r.jpg "$O" | tail -2; rm -f src/_reel*
python3 -I -c "
from PIL import Image
a=Image.open('$D/form/r.jpg');h=a.height//6;o=Image.new('RGB',(a.width*3,h*2))
for i in range(6): o.paste(a.crop((0,i*h,a.width,i*h+h)),((i%3)*a.width,(i//3)*h))
o.thumbnail((2000,2000));o.save('$D/form/z.jpg',quality=92)"
