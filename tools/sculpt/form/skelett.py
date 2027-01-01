# skelett.py id : Gelenke und Farbteile einer gebauten Figur, als Maß für das neue Modell
import json,numpy as np,collections,sys
d=json.load(open('/tmp/claude-0/s/192687091805/scratchpad/sculpt/%s.json'%sys.argv[1]))
P=np.array(d['P']).reshape(-1,3); A=np.array(d['A']).reshape(-1,4,4).transpose(0,2,1); print(P.min(0).round(2),P.max(0).round(2))
for b,a in zip(d['bones'],A): w=np.ravel(b['w']); w=w if len(w)<5 else (w[-4:-1] if len(w)==16 else w[-3:]); print(b['n'],b['par'],(a@np.r_[w,1])[:3].round(3),'y',a[:3,1].round(2),'z',a[:3,2].round(2))
g=collections.defaultdict(list)
for p in d['parts']: q=P[p['p0']:p['p1']]; g[(d['bones'][p['bone']]['n'],p['c'])].append((q.min(0).round(2).tolist(),q.max(0).round(2).tolist()))
for k,v in g.items():
    if k[0][-1]!='R' or k[0]=='wep': print(k,len(v),v[:3])
