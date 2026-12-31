# verpackt Netz und Texturen kompakt: python pack.py <id>...  -> src/fig/<id>.bin + _c/_n/_o.webp
import numpy as np, json, sys, struct, os
from PIL import Image
D='/tmp/claude-0/s/192687091805/scratchpad/sculpt/';O='/home/user/runenturm/src/fig/';os.makedirs(O,exist_ok=True)
for id in sys.argv[1:]:
    z=np.load(D+id+'_m.npz'); p=z['p']; lo=p.min(0); hi=p.max(0); q=np.round((p-lo)/(hi-lo)*65535).astype('<u2'); n=np.round(z['n']*127).astype('i1'); uv=np.round(np.clip(z['uv']*[1,-1]+[0,1],0,1)*65535).astype('<u2'); w=np.round(z['w']*255).astype(int); w[:,0]+=255-w.sum(1); four=lambda a:np.pad(a,((0,0),(0,4-a.shape[1])))
    b=np.c_[n,np.zeros(len(n),'i1')].tobytes(); h=json.dumps({'v':len(p),'i':len(z['i']),'lo':lo.round(5).tolist(),'hi':hi.round(5).tolist()}).encode(); h+=b' '*(-len(h)%4)
    q4=np.c_[q,np.zeros(len(q),'<u2')].tobytes(); open(O+id+'.bin','wb').write(struct.pack('<I',len(h))+h+q4+uv.tobytes()+b+four(z['s']).astype('u1').tobytes()+four(w).astype('u1').tobytes()+z['i'].astype('<u2').tobytes())
    for k,ql in (('c',86),('n',88),('o',70),('1c',86),('1o',70),('2c',86),('2o',70)):
        if len(k)==1 or os.path.exists(D+f'{id}_{k}.png'): Image.open(D+f'{id}_{k}.png').convert('RGB').save(O+f'{id}_{k}.webp',quality=ql,method=6)
    print(id,{f:os.path.getsize(O+f)//1024 for f in os.listdir(O) if f.startswith(id)})
