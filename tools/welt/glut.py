# glut.py: Leuchtmasken für Startbild und Dorfplatz. Warme, sehr helle Stellen (Fenster, Laternen) und violettes Tor als eigene Ebene glut_<ebene>.webp,
# die das Spiel heller und dunkler werden lässt (style.css .e-glut). Zwei Masken im Wechsel, damit nicht alles im Gleichtakt flackert
import sys,glob,os,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as g,label,zoom
F=sys.argv[1]; aus=[]
for p in sorted(glob.glob(F+'/start/*/')+glob.glob(F+'/platz/*/')):
    for e in('fern','mitte'):
        i=np.asarray(Image.open(p+e+'.webp').convert('RGBA'),float)/255; c,a=i[...,:3],i[...,3]; r,gr,b=c[...,0],c[...,1],c[...,2]; Y=c@[.3,.59,.11]
        warm=np.clip((Y-.66)/.14,0,1)*np.clip((r-b-.16)/.14,0,1)*np.clip((gr-.55)/.1,0,1)*a; m=warm>.5; l,n=label(g(warm,2)>.25); gr_=np.bincount(l.ravel(),m.ravel(),n+1); H=i.shape[0]
        ok=np.zeros(n+1); 
        for k in range(1,n+1):
            y,x=np.nonzero(l==k); f=len(y)/((np.ptp(y)+1)*(np.ptp(x)+1)); ok[k]=(gr_[k]>12)*(np.ptp(x)<i.shape[1]*.14)*(y.mean()<H*(.62 if e=='mitte' else 1))
        print(p.split('fig/')[1],e,n,int(ok.sum())); rng=np.random.default_rng(4); t=rng.integers(0,2,n+1)
        for j in(0,1):
            w=warm*(ok*(t==j))[l]; s=i.shape[1]/1170 if 'hoch' in p else i.shape[1]/2532; q=np.clip(w*.55+g(w,7)*.9+g(w,26)*1.5,0,1); C=np.array([1.,.72,.32])*(1-w[...,None]*.5)+np.array([1,.9,.6])*w[...,None]*.5
            o=np.dstack([C,q]); o=np.stack([zoom(o[...,k],.5,order=1) for k in range(4)],-1); Image.fromarray((o.clip(0,1)*255).astype('u1')).save(p+f'glut_{e}{j}.webp',quality=70,alpha_quality=80,method=6)
