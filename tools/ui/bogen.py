# Übersicht: python bogen.py aus.png bild…
import sys; from PIL import Image
L=[Image.open(f).convert('RGBA') for f in sys.argv[2:]]; n=6; W=270; H=270; r=-(-len(L)//n); o=Image.new('RGB',(n*W,r*H+70),(58,50,92))
for i,a in enumerate(L):
    a.thumbnail((256,256)); o.paste(a,(i%n*W+7,i//n*H+7),a); b=a.resize((int(a.width*.16),int(a.height*.16)),3); o.paste(b,(i*60+8,r*H+12),b)
o.save(sys.argv[1])
