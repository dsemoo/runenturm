# schreibt die Materialklasse jeder Ecke in das freie vierte Normalen-Byte: python klassen.py <id>...   (nur Figuren mit <id>_hi.npz)
import numpy as np, sys, json, struct, os, shutil
from scipy.spatial import cKDTree
D='/tmp/claude-0/s/192687091805/scratchpad/sculpt/';O='/home/user/runenturm/src/fig/'
K={k:i for i,k in enumerate('glatt haut leder holz eisen gold stoff haar horn schuppen glut auge stein'.split())}
def klassen(id):
    h=np.load(D+id+'_hi.npz'); m=np.load(D+id+'_m.npz'); A=np.array(json.load(open(D+id+'.json'))['A']).reshape(-1,4,4).transpose(0,2,1); v=h['v'][::3].astype(float)
    M=np.einsum('vb,bij->vij',h['w'][::3].astype(float),A); v=np.einsum('vij,vj->vi',np.linalg.inv(M),np.c_[v,np.ones(len(v))])[:,:3] # aus der Backhaltung in die Ruhehaltung
    d,i=cKDTree(v).query(m['p'],workers=1); s=h['s']; miss=set(s)-set(K)
    c=np.array([K.get(str(x),0) for x in s],'u1')[h['t'][::3][i]]; return c,d.max(),miss
if __name__=='__main__':
    for id in sys.argv[1:]:
        c,d,miss=klassen(id); f=O+id+'.bin'; b=bytearray(open(f,'rb').read()); n=struct.unpack('<I',b[:4])[0]; j=json.loads(b[4:4+n]); assert j['v']==len(c),id
        o=4+n+j['v']*12; a=np.frombuffer(b,'u1',j['v']*4,o).reshape(-1,4).copy(); a[:,3]=c; b[o:o+j['v']*4]=a.tobytes(); open(f,'wb').write(b)
        print(id,'Abstand',round(float(d),3),'unbekannt',miss,{k:int((c==i).sum()) for k,i in K.items() if (c==i).any()})
