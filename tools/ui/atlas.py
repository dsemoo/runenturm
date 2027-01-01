# Symbole -> ein Streifen: dunkler Umriss wie bei den Knöpfen, 144 px je Bild. Reihenfolge = ICO in src/icons.js
import sys; import numpy as np; from PIL import Image,ImageFilter
N='gem shop quest road chest chest0 chest1 chest2 chest3 forge coop gear news gift xp star lock check skull crown kampf'.split(); S=144; o=Image.new('RGBA',(S*len(N),S))
for i,n in enumerate(N):
    a=Image.new('RGBA',(280,280)); im=Image.open(f'r/{n}.png').convert('RGBA'); a.paste(im,(12,12)); m=a.getchannel('A').point(lambda v:255 if v>90 else 0)
    u=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.6)); d=Image.new('RGBA',a.size,(20,15,32,255)); d.putalpha(u); r=np.asarray(a).astype(float).copy(); r[...,:3]=np.clip((r[...,:3]/255)**.88*1.04,0,1)*255; d.alpha_composite(Image.fromarray(r.astype('u1'),'RGBA')); o.paste(d.resize((S,S),Image.LANCZOS),(i*S,0))
o.save(sys.argv[1],quality=90,method=6); print(len(N))
