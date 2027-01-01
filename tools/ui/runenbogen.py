# Runen-Symbole -> Bogen mit 10 Spalten und 13 Zeilen, dunkler Umriss wie bei den Menü-Symbolen. Reihenfolge = SYM in src/icons.js
# python runenbogen.py <bilderordner> <aus.webp>
import re,sys,os; import numpy as np; from PIL import Image,ImageFilter
N=re.search(r"SYM = '([^']+)'",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/icons.js')).read())[1].split(); S=120; o=Image.new('RGBA',(S*10,S*13))
for i,n in enumerate(N):
    a=Image.new('RGBA',(280,280)); im=Image.open(f'{sys.argv[1]}/{n}.png').convert('RGBA'); a.paste(im,(12,12)); m=a.getchannel('A').point(lambda v:255 if v>90 else 0)
    u=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.6)); d=Image.new('RGBA',a.size,(20,15,32,255)); d.putalpha(u); r=np.asarray(a).astype(float).copy(); r[...,:3]=np.clip((r[...,:3]/255)**.88*1.04,0,1)*255; d.alpha_composite(Image.fromarray(r.astype('u1'),'RGBA')); o.paste(d.resize((S,S),Image.LANCZOS),(i%10*S,i//10*S))
o.save(sys.argv[2],quality=86,method=6); print(len(N),os.path.getsize(sys.argv[2])//1024,'KB')
