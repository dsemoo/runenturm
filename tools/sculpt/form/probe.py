# probe.py modell... : billiger Selbsttest ohne Rendern
import sys,importlib,numpy as np
for n in sys.argv[1:]:
    m=importlib.import_module(n)
    for k,t in m.S.items():
        P=np.array([o[1][1] for o in t.o],'f4'); t.field(P[:,None,None,:]); t.bones(P); m.mal(k,P.astype(float),np.tile([0,1,0.],(len(P),1)),np.ones((len(P),3))*.5)
    print(n,'ok',len(m.S),sum(t.tris for t in m.S.values()))
