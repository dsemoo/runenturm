import sys,os; from PIL import Image
L=sys.argv[2:]; I=[Image.open(f'out/{n}.png') for n in L]; w=sum(i.width+5 for i in I); o=Image.new('RGB',(w,max(i.height for i in I))); x=0
for i in I: o.paste(i,(x,0)); x+=i.width+5
o.save('out/'+sys.argv[1],quality=92)
