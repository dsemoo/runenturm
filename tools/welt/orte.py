# orte.py : die Orte für die Vergleichsbilder. Jede Funktion baut alles und gibt die Werte für Himmel und Farbe zurück
import math,numpy as np
ORTE={}; REIHE=[]
def marke(n,f): # alles, was f baut, gehört zur Ebene n
    import bpy; v=set(bpy.data.objects); f(); n in REIHE or REIHE.append(n)
    for o in set(bpy.data.objects)-v: o['eb']=n
def ort(f): ORTE[f.__name__]=f; return f
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def boden(gr1,gr2,weg,mask,fels='#7a7084',H=None):
    from kit import hexc,noise
    def F(x,y,z):
        n=np.clip(noise(np.c_[x,y,0*x],.55,2.)*.5+.5,0,1)[:,None]; c=hexc(gr1)*(1-n)+hexc(gr2)*n; w=mask(x,y).astype(float)[:,None]; c=c*(1-w)+hexc(weg)*w
        if H is not None: e=.15; s=np.hypot(H(x+e,y)-H(x-e,y),H(x,y+e)-H(x,y-e))/2/e; s=np.clip((s-.7)/.6,0,1)[:,None]; c=c*(1-s)+hexc(fels)*s
        return c
    return F
def start(g,art,hoch):
    globals().update({k:v for k,v in g.items() if k not in globals() or k in('K',)}); k=Kit(); seed(11)
    weg=lambda x,y:np.abs(x-1.6*np.sin(y*.16)*sm(y,0,8))<1.7+.25*np.sin(y*1.3)
    Hh=lambda x,y:.9*sm(np.abs(x),2.6,7)*(1+.4*np.sin(y*.5+x))+.055*np.maximum(y,0)+1.5*sm(np.abs(x),7,13)
    gelaende(k,Hh,boden('#4f8a30','#7fb83e','#9a7f58',weg),-26,26,-5,40,.2); pflaster(k,Hh,weg,-4.5,4.5,-4,30,.62,'#b8a890',.12); gras(k,Hh,lambda x,y:~weg(x,y),-14,14,-4,16,60000,.2)
    f=Kit(); weltenturm(f,(0,50,1.5),.94); marke('fern',lambda:bauen(f,bpy.context.scene))
    for x,y,c,l,a in((-6.6,9.5,'#c8452e',2,.55),(6.9,10.5,'#3f7fb0',2,-.5),(-8.6,16,'#7a4ab0',2,.5),(8.8,17.5,'#c8452e',1,-.4)): k.nimm(haus(3,2.6,l,c,licht=9),rot(0,0,a),(x,y,Hh(np.array([x]),np.array([y]))[0]-.1),1.1)
    for x,y in((-10.5,10),(10.6,12),(-12,18),(12.5,20),(-4.6,20),(5,21)): k.nimm(baum(U(3.2,4.4),1.7,dicht=650),None,(x,y,Hh(np.array([x]),np.array([y]))[0]))
    for x,y in((-3.1,2.4),(3.2,3.2),(-2.9,8),(3.4,9)):
        z=Hh(np.array([x]),np.array([y]))[0]; k.box((x,y,z+1.1),(.17,.17,2.4),'holz',rot(U(-.05,.05),U(-.05,.05),0),.05,hexc('#6a4226')); s=-1 if x>0 else 1; k.rohr([(x,y,z+2.2),(x+s*.3,y,z+2.35),(x+s*.5,y,z+2.2)],.045,'eisen',7,hexc('#2c2a38')); laterne(k,(x+s*.5,y,z+1.88),12,g=1.3)
    for _ in range(26):
        x=U(3,8)*(1 if U(0,1)>.5 else -1); y=U(-1,9); z=Hh(np.array([x]),np.array([y]))[0]; (k.fels((x,y,z),(U(.25,.6),)*3,hexc('#8a8098')*U(.8,1.2)) if U(0,1)<.45 else k.nimm(busch(U(.35,.6),bl=['#ff5a8a','#ffd23a','#b07aff',None][int(U(0,4))]),None,(x,y,z)))
    w_=Kit()
    for a,r,z,s in((-1,12,27,2.4),(1,13,19,2.8),(-1,15,13,3.2),(1,11,36,2.2),(-1,11,42,2.2),(1,17,9,3.6),(-1,24,22,3),(1,26,30,3)): wolke(w_,(a*r,52,z),s)
    marke('wolken',lambda:bauen(w_,bpy.context.scene)); marke('mitte',lambda:bauen(k,bpy.context.scene)); return Hh
STUFE=[]
def bande(hoch,H):
    z=lambda x,y:float(H(np.array([x]),np.array([y]))[0])+.08
    # (Held, x, y, Höhe des Felsens, Drehung, Größe); hinten zuerst = Reihenfolge der Ebenen
    L=[('mage',-.45,4.0,3.0,.12,1.15),('bjorn',1.25,3.2,1.9,-.15,1.1),('shield',-1.5,1.6,1.75,.25,1.0),('archer',1.55,1.2,.5,-.3,1.05),('brokk',.30,-.5,0,0,1.0)] if hoch else [('oskar',-.75,2.0,1.15,.1,1.0),('grimm',1.15,2.1,1.15,-.1,1.0),('mage',-2.94,1.3,1.42,.2,1.05),('bjorn',3.3,1.0,.5,-.3,1.05),('shield',-2.55,.3,.25,.22,1.0),('archer',1.9,.1,0,-.25,1.05),('brokk',0,-.5,0,0,1.1)]
    for i,x,y,h,a,s in L: marke(i,lambda:held(i,(x,y,z(x,y)+h),a,s,i=='brokk' or bool(__import__('os').environ.get('FEIN')))); STUFE.append((-3.75,1.3,z(-3.75,1.3),.9) if i=='mage' and not hoch else (x,y,z(x,y),h)) # quer fliegt Ember neben dem Fels, sonst verdeckt der Speer das Gesicht
    q=Kit()
    for x,y,z0,h in STUFE:
        if h: q.fels((x,y,z0+h-.62),(1.0,.9,.7),hexc('#8f86a4'),c=26); q.fels((x-.5,y-.5,z0+h-1.05),(.7,.6,.55),hexc('#857c9a')); q.fels((x+.5,y-.45,z0+h-1.1),(.7,.6,.55),hexc('#857c9a')); q.box((x,y,z0+h-.12),(1.25,1.15,.2),'stein',rot(0,0,U(0,1)),.08,hexc('#a89fba'))
    marke('mitte',lambda:bauen(q,bpy.context.scene))
def held_licht(c=(1,.9,.75),e=1.): flaeche((-3.5,-6,4.5),(0,0,1),420*e,c,2.5); flaeche((4,-5,2),(0,0,1),130*e,(.65,.72,1),3)
@ort
def start_a(g): # Abendsonne: Heldenbande vor dem Weltenturm
    hoch=g['H']>g['W']; H_=start(g,'a',hoch); bande(hoch,H_); sonne((-.75,.55,.50),5.2,(1,.62,.32)); sonne((.5,-.7,.6),1.1,(.75,.8,1)); held_licht(); welt((.50,.42,.62),.75)
    kamera((0,-7.6 if hoch else -6.6,1.25),(0,10,6.4 if hoch else 3.6),60 if hoch else 46,0 if hoch else -.17,-.075 if hoch else 0)
    return dict(himmel=['#3a3f9a','#7a5ab8','#e0709a','#ffae6a','#ffdca0'],horizont=.72,sonne=(.16,.44,1.5,'#ffc070'),wm=.05,wd='#a86aa8',wh='#ffd0a0',dunst=(26,110,.55),dunstf='#d98aa8',strahlen=.16,bloom=.75,tief='#3a1a6a',hell='#ffd890',ex=1.0)
@ort
def start_b(g): # Nacht: violettes Tor, Fackeln, Mond
    hoch=g['H']>g['W']; H_=start(g,'b',hoch); bande(hoch,H_); sonne((.6,.5,.65),2.6,(.55,.62,1)); held_licht((1,.72,.42),1.0); flaeche((0,6,5),(0,0,1),700,(.62,.3,1),3); welt((.16,.15,.42),.85)
    kamera((0,-7.6 if hoch else -6.6,1.25),(0,10,6.4 if hoch else 3.6),60 if hoch else 46,0 if hoch else -.17,-.075 if hoch else 0)
    return dict(himmel=['#0c0a3a','#1c1a6a','#3f2f9a','#7a4ac0','#b070d8'],horizont=.75,sterne=1.6,mond=(.80 if hoch else .74,.17,.07 if hoch else .10),sonne=(.5,.62,.5,'#a060ff'),wm=-.05,wa=.55,wd='#2a2470',wh='#8a78d8',dunst=(26,110,.5),dunstf='#4a35a0',dsonne=.3,bloom=1.0,tief='#1a1a7a',hell='#ffd0a0',ex=1.25,sat=1.15)
@ort
def start_c(g): # Heller Tag, ein Held riesig, die anderen stürmen hinterher
    hoch=g['H']>g['W']; H_=start(g,'c',hoch); z=lambda x,y:float(H_(np.array([x]),np.array([y]))[0])+.08
    for i,x,y,a,s in ([('brokk',.1,-3.0,.05,1.25),('shield',-1.45,.6,.3,1.05),('bjorn',1.5,.9,-.3,1.05),('rurik',-.5,3.2,.1,1.0),('kaz',1.3,4.0,-.1,1.0)] if hoch else [('brokk',.0,-2.6,.05,1.25),('shield',-2.3,.2,.35,1.1),('bjorn',2.4,.4,-.35,1.1),('rurik',-4.2,1.5,.35,1.1),('kaz',4.3,1.6,-.3,1.1)]): held(i,(x,y,z(x,y)),a,s,i=='brokk')
    sonne((-.6,-.35,.75),4.6,(1,.93,.78)); sonne((.7,.6,.4),2.2,(.5,.75,1)); held_licht((1,.95,.85),.5); welt((.50,.68,1.),.85)
    kamera((0,-7.6 if hoch else -6.4,.75),(0,10,6.6 if hoch else 3.6),62 if hoch else 48)
    return dict(himmel=['#1f6ad8','#3f9af0','#7fc8ff','#c8ecff','#fff4dc'],horizont=.72,sonne=(.2,.1,.5,'#fff0c0'),wm=.1,wa=.85,wd='#9ac0e8',dunst=(28,120,.55),dunstf='#a8d4f8',strahlen=.05,bloom=.45,sat=1.16,tief='#1a3a8a',hell='#fff0c0',ex=.95)
# ---- Lobby: Platz für den Helden in der Mitte frei
@ort
def lobby_a(g): # Dorfplatz im Abendlicht
    globals().update(g); k=Kit(); seed(5); pl=lambda x,y:np.hypot(x,(y-2)*.9)<5.2+.3*np.sin(np.arctan2(y-2,x)*5); gasse=lambda x,y:pl(x,y)|((np.abs(x-.15*(y-6))<1.5)&(y>4)); Hh=lambda x,y:.10*np.maximum(y-6,0)+.8*sm(np.hypot(x,y-2),9,16)
    gelaende(k,Hh,boden('#5a9434','#86bc42','#94805e',gasse),-20,20,-7,34,.2); pflaster(k,Hh,gasse,-7,8,-6,22,.56,'#b6a690',.11); gras(k,Hh,lambda x,y:~gasse(x,y),-14,14,-6,16,45000,.18)
    for x,y,c,l,a,w in((-4.6,6.4,'#c8452e',2,.62,3.1),(4.9,6.6,'#3f7fb0',2,-.62,3.1),(-3.6,11.5,'#7a4ab0',2,.3,2.8),(4.5,12.4,'#c8452e',2,-.3,3),(-7.6,3.2,'#3f8f6a',1,1.05,3),(7.8,3.0,'#d8862e',1,-1.05,3),(-3.3,17,'#3f7fb0',1,.2,2.7),(5.2,18,'#7a4ab0',2,-.2,2.8)): k.nimm(haus(w,2.6,l,c,laden=['#2f7f8a','#8a3a5a','#4a6a2f'][int(U(0,3))],schild=x<-4,licht=9),rot(0,0,a),(x,y,float(Hh(np.array([x]),np.array([y]))[0])-.05),1.08)
    k.nimm(rundturm(1.5,6,'#4a4fb8',3.4),None,(-.9,21,1.2),1.25); k.nimm(brunnen(),rot(0,0,.3),(-3.15,3.1,0),1.05); k.nimm(stand(),rot(0,0,-.75),(3.9,3.1,0),.95)
    for x,y in((2.5,4.9),(-2.6,5.1),(4.9,1.3)): k.nimm(fass(1.0),rot(0,0,U(0,6)),(x,y,.05))
    for x,y,s in((-4.9,1.6,.75),(-4.5,1.0,.55),(3.1,5.1,.7)): k.nimm(kiste(s),rot(0,0,U(0,1)),(x,y,.06))
    for x,y in((-9.5,7.5),(9.7,7.8),(-7.2,13),(8.4,14)): k.nimm(baum(4,1.8,dicht=750,c=('#c8622a','#ffc04a') if x<0 else('#4f9a34','#8cc63e')),None,(x,y,.3))
    P=[(-4.3,5.0,3.9),(-2,4.4,3.3),(0,4.2,3.15),(2,4.5,3.35),(4.5,5.1,4.0)]; k.rohr(unterwegs(P,.2),.02,'holz',5,hexc('#3a2a20'))
    for i,p in enumerate(unterwegs(P,.62)):
        if i%2: k.licht.append((p-[0,0,.16],1.6,(1,.7,.35),.06)); k.kugel(p-[0,0,.14],(.085,.085,.11),'flamme',2)
        else: k.add(np.array([p+[-.2,0,0],p+[.2,0,0],p+[0,.02,-.42]]),np.array([[0,2,1,1]]),'stoff',hexc(['#d8432e','#ffd23a','#2f9ab8','#8a4ac0'][(i//2)%4]))
    for x,y in((-1.9,6.3),(1.9,6.4)): k.box((x,y,1.2),(.16,.16,2.5),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,2.62),14,g=1.5)
    bauen(k,bpy.context.scene); weltenturm_fern(); held('tilda',(-2.0,7.6,.25),.4,1.); held('gnome',(3.0,2.75+1.2,.1),-.7,.95)
    sonne((-.55,.35,.55),4.6,(1,.66,.36)); sonne((.4,-.8,.6),1.5,(.85,.8,1)); flaeche((-4,-6,5),(0,2,1),260,(1,.85,.65),3); welt((.52,.44,.66),.8); lob(g)
    return dict(himmel=['#3f4aa8','#8a62b8','#f0809a','#ffb878','#ffe0a8'],horizont=.62,sonne=(.2,.36,1.1,'#ffc078'),wm=.05,wd='#a86aa8',wh='#ffd0a0',dunst=(10,60,.5),dunstf='#e09aa0',strahlen=.12,bloom=.7,tief='#3a1a6a',hell='#ffd890')
def weltenturm_fern(): q=Kit(); weltenturm(q,(3.5,62,-3),1.0); bauen(q,bpy.context.scene)
def lob(g): hoch=g['H']>g['W']; kamera((0,-7.4,2.1) if hoch else (0,-5.6,1.9),(0,6,2.75 if hoch else 2.2),60 if hoch else 46)
def platz(g,nacht): # lobby_a als Ebenen: Himmel, Turm, Wolken, Platz und zwei Dorfbewohner einzeln
    hoch=g['H']>g['W']; globals().update(g); import kit,bpy; echt=g['bauen']; D=None
    def bau(k,s): nonlocal D; marke('mitte' if D is None else 'fern',lambda:echt(k,s)); D=k
    globals().update(bauen=bau,held=lambda *a,**k:None,sonne=lambda *a,**k:None,flaeche=lambda *a,**k:None,welt=lambda *a,**k:None); P=lobby_a({**g,**{n:globals()[n] for n in('bauen','held','sonne','flaeche','welt')}}); globals().update(g)
    w_=Kit(); seed(4)
    for a,z,s in((-9,30,2.6),(-15,23,3.2),(16,26,2.8),(-3,38,2.2),(19,36,2.6),(-24,33,3),(28,29,3)): wolke(w_,(a,56,z),s)
    marke('wolken',lambda:bauen(w_,bpy.context.scene)); marke('tilda',lambda:held('tilda',(-2.3,7.6,5.9) if hoch else (-1.95,4.6,3.7),.45,1.1 if not hoch else 1.3,True)); marke('gnome',lambda:held('gnome',(2.0,4.3,.1) if hoch else (2.1,3.3,.1),-.5,1.0,True))
    if not nacht: sonne((-.55,.35,.55),4.6,(1,.66,.36)); sonne((.4,-.8,.6),1.5,(.85,.8,1)); flaeche((-4,-6,5),(0,2,1),260,(1,.85,.65),3); welt((.52,.44,.66),.8); return P
    sonne((-.5,.4,.65),2.4,(.55,.62,1)); sonne((.4,-.8,.6),.5,(.6,.65,1)); flaeche((-4,-6,5),(0,2,1),200,(1,.74,.45),3); welt((.16,.15,.42),.9)
    return dict(himmel=['#0c0a3a','#1c1a6a','#3f2f9a','#7a4ac0','#b070d8'],horizont=.66,sterne=1.6,mond=(.17 if hoch else .36,.25 if hoch else .2,.06 if hoch else .09),sonne=(.5,.6,.4,'#a060ff'),wm=-.05,wa=.5,wd='#2a2470',wh='#8a78d8',dunst=(12,70,.5),dunstf='#4a35a0',dsonne=.3,bloom=1.0,tief='#1a1a7a',hell='#ffd0a0',ex=1.25,sat=1.15)
@ort
def platz_a(g): return platz(g,False)
@ort
def platz_b(g): return platz(g,True)
@ort
def lobby_b(g): # Terrasse hoch über den Wolken am Turm
    globals().update(g); k=Kit(); seed(8); pl=lambda x,y:np.hypot(x,y-1)<6.3
    for i in range(13): # Plattenkreise
        r=.55+i*.52; n=max(5,int(2*pi*r/.85))
        for j in range(n): a=(j+(i%2)*.5)/n*2*pi; k.box((r*math.cos(a),1+r*math.sin(a),-.1+U(-.015,.015)),(.5,2*pi*r/n*.97,.24),'runev' if i==5 and j%5==0 else 'stein',rot(0,0,a),.06,hexc('#b0a4c4' if i%4 else '#7a86c0')*U(.8,1.15))
    k.dreh((0,1,0),[(0,-.16),(7,-.16),(7.1,-.8),(5.5,-3),(3,-6)],'fels',48,tint=hexc('#6a6080'),wob=.2)
    for j in range(64): a=j/64*2*pi; k.fels((7*math.cos(a),1+7*math.sin(a),-1.-U(0,1.2)),(.7,.7,.9),hexc('#7a7090')*U(.7,1.2))
    n=30
    for j in range(n): # Brüstung mit Säulen
        a=j/n*2*pi; x,y=6.7*math.cos(a),1+6.7*math.sin(a)
        if y<-3: continue
        if abs(x)<1.5 and y>4: continue
        k.dreh((x,y,0),[(.24,0),(.24,.1),(.13,.16),(.19,.4),(.11,.7),(.2,.78),(.2,.86)],'stein',14,tint=hexc('#c4b8d4')); k.box((x,y,.95),(.36,2*pi*6.7/n*1.0,.18),'stein',rot(0,0,a),.06,hexc('#cfc4dc')*U(.9,1.1))
        if j%5==0: k.box((x,y,.6),(.62,.62,1.5),'stein',rot(0,0,a),.1,hexc('#a89cc0')); k.dreh((x,y,1.35),[(.0,0),(.2,0),(.34,.3),(.38,.34),(.3,.36),(0,.3)],'gold',18); [k.kugel((x+U(-.1,.1),y+U(-.1,.1),1.78+q*.15),(.2-q*.045,.2-q*.045,.26-q*.03),'flamme',3,None,None,.15,3) for q in range(4)]; k.licht.append((np.array([x*.94,1+(y-1)*.94,2.0]),22,(1,.6,.25),.2))
    treppe(k,(0,7.4,0),(0,13.5,3.2),3.,'#b0a4c4',True); bogen(k,np.array([0,14.3,3.2]),np.eye(3),3.2,2.8,.7,'stein','#b8a8d0',13); portal(k,np.array([0,14.45,5.6]),2.5); k.licht.append((np.array([0,12.6,5.5]),70,(.62,.3,1),.8))
    for x in(-1,1): k.nimm(rundturm(1.25,5.2,'#4a3ab8',3,'#b8acd0'),None,(x*4.2,13.6,1.4),1.); k.nimm(tanne(3.2,1.1,('#3a5aa0','#8ac8e8')),None,(x*5.4,8.6,0)); k.nimm(baum(3.2,1.4,('#b04a8a','#ffa8d0'),dicht=800),None,(x*5.1,5.2,0)); k.kugel((x*3.1,6.6,1.9),(.34,.34,.8),'kristall',2,rot(.2,x*.2,0),hexc('#4ad0ff')*.7,0,1,8); k.dreh((x*3.1,6.6,0),[(.5,0),(.5,.15),(.32,.25),(.28,.8),(.45,.95),(.45,1.05),(0,1.05)],'stein',8,tint=hexc('#a89cc0'))
    for a,b,c,s in((-9,20,-3,4),(8,24,-4,5),(-15,34,-2,6),(14,40,0,6),(0,48,-5,8),(-26,55,4,7),(26,58,6,7),(-8,9,-4.5,3),(9,10,-4.6,3)): wolke(k,(a,b,c),s)
    for x,y,z,s in((-7.5,32,15,1.),(8.5,40,21,1.2),(-16,38,9,1.1),(19,36,11,1.1),(-4,60,33,1.3)): # schwebende Inseln mit Haus
        k.dreh((x,y,z),[(0,.1),(2.6*s,.1),(3*s,-.2),(2.1*s,-1.6*s),(1*s,-3*s),(0,-4*s)],'fels',20,tint=hexc('#8a7f9a'),wob=.35); k.dreh((x,y,z+.1),[(0,.12),(2.5*s,.12),(3.05*s,-.15)],'boden',24,tint=hexc('#7ac04a'),wob=.15); k.nimm(haus(2.8,2.4,2,'#c8452e'),rot(0,0,-x*.03),(x,y,z+.2),1.1); k.nimm(baum(2.8,1.2,dicht=450),None,(x+1.9*s,y-.8,z+.1))
    bauen(k,bpy.context.scene); sonne((.55,.5,.42),5.,(1,.62,.42)); sonne((-.5,-.7,.6),1.5,(.75,.78,1)); flaeche((-4,-6,5),(0,2,1),260,(1,.85,.75),3); welt((.48,.44,.78),.85); lob(g)
    return dict(himmel=['#2f3aa0','#6a5ac8','#c878c8','#ffa898','#ffe0b0'],horizont=.62,sonne=(.82,.36,1.2,'#ffb080'),wm=.02,wa=.6,wd='#8a6ab8',wh='#ffc8b8',dunst=(16,70,.5),dunstf='#c898d0',strahlen=.14,bloom=.8,tief='#2a1a7a',hell='#ffd8b0')
@ort
def lobby_c(g): # Lager bei Nacht: Feuer, Zelte, Schmiede
    globals().update(g); k=Kit(); seed(9); pl=lambda x,y:np.hypot(x,y-1.5)<3.9+.4*np.sin(np.arctan2(y-1.5,x)*4); Hh=lambda x,y:1.6*sm(np.hypot(x,y-2),7.5,13)
    gelaende(k,Hh,boden('#3f7a3a','#5f9a44','#8a6a48',pl),-20,20,-7,30,.2); pflaster(k,Hh,lambda x,y:np.hypot(x,y-1)<2.4,-3,3,-3,5,.6,'#a89a90',.1); gras(k,Hh,lambda x,y:~pl(x,y),-14,14,-6,16,50000,.22)
    def zelt(p,a,c1,c2,s=1.):
        q=Kit(); n=14
        for i in range(n):
            for j in range(7):
                t0,t1=j/7,(j+1)/7; r=lambda t:1.75*(1-t)**.75+.06; z=lambda t:.1+2.9*t; A0,A1=i/n*2*pi+.05-pi/2,(i+1)/n*2*pi+.05-pi/2
                if (i==0 or i==n-1) and j<4: continue
                f=lambda A,t:np.array([r(t)*math.cos(A),r(t)*math.sin(A),z(t)]); B=.94
                V=np.array([f(A0,t0),f((A0+A1)/2,t0)*[B,B,1],f(A1,t0),f(A0,t1),f((A0+A1)/2,t1)*[B,B,1],f(A1,t1)]); q.add(V,np.array([[0,1,4,3],[1,2,5,4]]),'stoff',hexc(c1 if i%2 else c2))
        q.rohr([(0,0,2.6),(0,0,3.6)],.05,'holz',7,hexc('#6a4226')); q.add(np.array([[0,0,3.55],[0,0,3.2],[.75,.1,3.35]]),np.array([[0,1,2,2]]),'stoff',hexc('#ffd23a')); q.licht.append((np.array([0,0,1.]),10,(1,.6,.3),.2)); k.nimm(q,rot(0,0,a),p,s)
    zelt((-3.9,5.2,0),.5,'#b8362e','#f0d8a8',1.15); zelt((4.1,5.6,0),-.5,'#3a5ab8','#f0d8a8',1.15); zelt((-.2,9.4,.2),0,'#6a3ab0','#ffd890',1.3)
    for i in range(9): a=i/9*2*pi; k.fels((-2.35+.62*math.cos(a),3.1+.62*math.sin(a),.1),(.2,.2,.2),hexc('#8a8098'))
    for i in range(6): a=i/6*2*pi; k.rohr([(-2.35+.42*math.cos(a),3.1+.42*math.sin(a),.08),(-2.35,3.1,.62)],.075,'rinde',8,hexc('#5a3820'))
    for i in range(12): a=U(0,6.3);r=U(0,.25); h=U(.25,.55); k.kugel((-2.35+r*math.cos(a),3.1+r*math.sin(a),.35+h*.9),(.13,.13,h),'lava' if i%2 else 'flamme',3,None,None,.25,3)
    k.licht.append((np.array([-2.35,2.9,1.1]),75,(1,.5,.18),.3))
    k.box((3.,3.2,.3),(.75,.75,.6),'rinde',None,.1,hexc('#6a4630')); k.box((3.,3.2,.82),(1.05,.45,.28),'eisen',None,.07,hexc('#6a6a80'),tap=-.25); k.box((3.,3.2,.67),(.5,.36,.2),'eisen',None,.05,hexc('#5a5a70')); k.rohr([(3.2,2.9,1.02),(3.75,3.1,1.12)],.035,'holz',7,hexc('#8a5a30')); k.box((3.15,2.88,1.05),(.2,.34,.2),'eisen',rot(0,0,.3),.04,hexc('#8a8aa0'))
    for x,y in((4.1,2.3),(3.9,1.6),(-4.4,2.4)): k.nimm(fass(),None,(x,y,0))
    for x,y,s in((-4.9,1.6,.7),(4.7,1.9,.6)): k.nimm(kiste(s),rot(0,0,U(0,1)),(x,y,0))
    for x in(-1.35,1.5): k.box((x,6.6,1.2),(.16,.16,2.5),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,6.6,2.62),14,g=1.5)
    for i in range(26): a=U(-.15,pi+.15); r=U(9.5,17); k.nimm(tanne(U(4.5,7.5),U(1.5,2.2),('#1a4a5a','#3f9080')),None,(r*math.cos(a)*1.1,2+r*math.sin(a),1.4))
    for _ in range(20): x=U(3.6,8)*(1 if U(0,1)>.5 else -1); y=U(-2,7); k.nimm(busch(U(.3,.55),('#2f6a3a','#5fa04a'),['#6ad0ff','#c88aff',None][int(U(0,3))]),None,(x,y,float(Hh(np.array([x]),np.array([y]))[0])))
    for _ in range(40): k.kugel((U(-7,7),U(0,10),U(.4,4)),.022,'flamme',1)
    bauen(k,bpy.context.scene); weltenturm_fern(); held('rurik',(3.4,4.3,.05),-.5,1.); held('grimm',(-3.4,4.0,.05),.5,1.)
    sonne((.5,.3,.7),2.2,(.5,.6,1)); flaeche((-4,-6,5),(0,2,1),200,(1,.75,.5),3); welt((.15,.16,.42),.9); lob(g)
    return dict(himmel=['#0a0c38','#1a2070','#34389a','#6a50b8','#a070c8'],horizont=.62,sterne=1.6,mond=(.24,.13,.06),wa=.5,wm=-.05,wd='#2a2470',wh='#8a78d8',dunst=(12,70,.55),dunstf='#3a3a98',bloom=1.0,tief='#1a1a7a',hell='#ffd0a0',ex=1.3)
# ---- Karten aus Spielsicht
def sicht(g,z,D=23,w=50): hoch=g['H']>g['W']; D=D*(1 if hoch else .74); a=math.radians(w); kamera((z[0],z[1]-D*math.cos(a),z[2]+D*math.sin(a)),z,40)
def kampf(L,H):
    for i,x,y,a,s in L: held(i,(x,y,float(H(np.array([x]),np.array([y]))[0])+.07),a,s)
def warn(k,x,y,z,r=1.5): k.dreh((x,y,z),[(r-.1,.0),(r,.0)],'lava',48); 
@ort
def karte_a(g): # Dorf am Hang: Platz, Treppen, Häuser auf drei Höhen
    globals().update(g); k=Kit(); seed(21)
    Hh=lambda x,y:1.5*sm(y-.35*x,4.6,5.1)+1.6*sm(y+.3*x,10.4,10.9)+.9*sm(x-.1*y,6.9,7.3)*(1-sm(y,4,5))-3.5*sm(-y+.1*x,7.2,8.2)
    weg=lambda x,y:(np.hypot(x,(y+.6))<4.7+.3*np.sin(np.arctan2(y,x)*5))|((np.abs(x+.6-.1*y)<1.5)&(y>2)&(y<13))|((np.abs(y-7.3+.1*x)<1.3)&(np.abs(x)<9))|((np.abs(y+.5)<1.3)&(np.abs(x)<9))
    gelaende(k,Hh,boden('#5a9a34','#8cc444','#a08a64',weg,'#7a7084',Hh),-16,16,-13,22,.16); pflaster(k,Hh,lambda x,y:weg(x,y)&(np.hypot(Hh(x+.3,y)-Hh(x-.3,y),Hh(x,y+.3)-Hh(x,y-.3))<.2),-10,10,-8,15,.58,'#c0ae90',.1); klippen(k,Hh,-14,14,-11,18,14000,'#948a9e',.62); gras(k,Hh,lambda x,y:~weg(x,y),-14,14,-9,20,60000,.2)
    z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0])
    treppe(k,(-.75,3.6,0),(-.45,5.6,1.5),2.8,'#b8aca0',True); treppe(k,(.2,9.4,1.5),(.45,11.6,3.1),2.8,'#b8aca0',True)
    for x,y,c,l,a,w,s in((-5.9,3.0,'#c8452e',2,.75,3.1,1.1),(5.3,4.3-.6,'#3f7fb0',1,-.55,3.,1.05),(-4.6,9.6,'#7a4ab0',1,.3,2.8,1.05),(5.4,9.2+.6,'#c8452e',2,-.25,3.4,1.1),(-5.5,14.5,'#3f8f6a',2,.2,3,1.1),(4.6,15.2,'#d8862e',1,-.2,2.8,1.1),(-7.8,-3.4,'#d8862e',1,1.5,2.8,1.)): k.nimm(haus(w,2.6,l,c,laden=['#2f7f8a','#8a3a5a','#4a6a2f'][int(U(0,3))],schild=l>1,licht=5),rot(0,0,a),(x,y,z(x,y)-.05),s)
    k.nimm(rundturm(1.5,4.6,'#4a4fb8',3),None,(7.9,-3.6,z(7.9,-3.6))); k.nimm(brunnen(),rot(0,0,.4),(3.2,-.1,0)); k.nimm(stand(),rot(0,0,1.1),(-4.3,-1.3,0)); k.nimm(stand('#2f7fb0','#fff0d0',2.2,('#ffd23a','#c86bff','#ff5a7a')),rot(0,0,.1),(3.2,7.9,1.5))
    for x,y in((4.4,1.7),(4.7,1.1),(-3.2,2.9),(2.2,7.1),(-5.1,-3)): k.nimm(fass(),None,(x,y,z(x,y)+.03))
    for x,y,s in((-3.7,2.2,.75),(5.2,-1.8,.8),(5.0,-1.1,.55),(-2.2,7.9,.7)): k.nimm(kiste(s),rot(0,0,U(0,1)),(x,y,z(x,y)+.03))
    for x,y in((-8.8,6),(8.8,6.5),(-8.6,12),(8.9,13.6),(-6.5,-5.9),(6.1,-6.1),(9.6,1)): k.nimm(baum(U(2.8,3.8),U(1.3,1.7),dicht=800,c=('#4f9a34','#9cd04a') if U(0,1)>.35 else('#c8622a','#ffc04a')),None,(x,y,z(x,y)))
    k.nimm(zaun([(-5.6,-6.2,0),(-2.4,-6.5,0),(1.2,-6.3,0),(4.4,-6.3,0)]))
    for _ in range(34): x=U(-10,10);y=U(-6.5,17); (None if weg(np.array([x]),np.array([y]))[0] else k.nimm(busch(U(.3,.5),bl=['#ff5a8a','#ffd23a','#b07aff',None][int(U(0,4))]),None,(x,y,z(x,y))))
    for x,y in((-2.3,3.1),(1.0,3.2),(-1.4,9.0),(2.2,9.1),(2.6,-4.6),(-3.6,-4.3)): k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5)
    warn(k,-1.,1.2,.17,1.3); bauen(k,bpy.context.scene); kampf([('brokk',.3,-1.7,2.6,1.),('tilda',-2.0,-2.3,2.9,1.),('gob',-1.0,1.25,.2,1.),('gob',1.7,1.0,-.5,1.),('orc',-.6,6.7,0,1.),('bowman',1.2,7.2,-.2,1.)],Hh)
    sonne((-.55,-.25,.62),5.,(1,.86,.64),.05); welt((.52,.62,.95),.8); sicht(g,(0,2.6,1.),25)
    return dict(himmel=['#7fc8ff','#c8ecff'],dunst=(22,46,.35),dunstf='#a8c8e8',bloom=.4,sat=1.14,tief='#2a2a7a',hell='#ffe8b0',ex=.95)
@ort
def karte_b(g): # Bergpfad: schmale Felsterrassen, Treppen, Wasserfall, nach oben immer verschneiter
    globals().update(g); k=Kit(); seed(33); T=[(0,-3.5,4.4,3.5,0.),(3.6,4.4,3.7,3.,2.1),(-3.6,10.2,4.2,3.3,4.2),(2.6,17.5,5,3.6,6.6)]
    def Hh(x,y):
        h=-6+.0*x
        for a,b,rx,ry,z in T: d=np.hypot((x-a)/rx,(y-b)/ry)+.07*np.sin(np.arctan2(y-b,x-a)*5+a); h=np.maximum(h,-6+(z+6)*(1-sm(d,.97,1.13)))
        return np.maximum(h,(-5+.55*(y+6)+1.4*np.sin(x*.7)*np.cos(y*.5))*sm(np.abs(x+.5),6.5,8.5)+h*(1-sm(np.abs(x+.5),6.5,8.5)))
    z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); schnee=lambda y:np.clip((y-5)/8,0,1)
    fl=boden('#5a9a44','#86bc4a','#a08a64',lambda x,y:0*x>1,'#6f6a84',Hh)
    def F(x,y,zz): c=fl(x,y,zz); s=(schnee(y)*(zz>-3)*np.clip(1.3-np.hypot(Hh(x+.15,y)-Hh(x-.15,y),Hh(x,y+.15)-Hh(x,y-.15))/.3,0,1))[:,None]; return c*(1-s)+np.array([.84,.91,1.])*s
    gelaende(k,Hh,F,-15,15,-12,27,.16); klippen(k,Hh,-13,13,-10,25,30000,'#a096ac',.58); pf=lambda x,y:np.any([np.hypot((x-a)/rx,(y-b)/ry)<.72 for a,b,rx,ry,_ in T],0); pflaster(k,Hh,pf,-9,9,-8,23,.66,'#b0a8b4',.11); gras(k,Hh,lambda x,y:~pf(x,y)&(y<9)&(Hh(x,y)>-1),-13,13,-9,10,50000,.2)
    treppe(k,(1.3,-.5,0),(2.8,2.2,2.1),2.3,'#b8aec0',True); treppe(k,(1.3,6.3,2.1),(-.9,8.4,4.2),2.3,'#b8aec0',True); treppe(k,(-2.,13.,4.2),(.1,15.2,6.6),2.4,'#c8c4dc',True)
    for a in np.linspace(-.85,.85,16): c=(.35,.68,.95) if int(a*40)%2 else (.75,.92,1.); k.rohr(unterwegs([(-3.9+a*.8,8.6,4.32),(-3.9+a,7.2,4.28),(-3.9+a*1.02,6.35,3.9),(-3.9+a*1.05,5.9,2.4),(-3.9+a*1.15,5.6,-4.8)],.25),.11+.03*math.sin(a*19),'wasser',7,c) 
    k.dreh((-6.5,3,-4.6),[(0,0),(7,0)],'wasser',32,tint=(.12,.45,.65)); k.dreh((6,-6,-4.6),[(0,0),(9,0)],'wasser',32,tint=(.12,.45,.65))
    for _ in range(26): k.kugel((-3.9+U(-1.5,1.5),5.1+U(-.5,.6),-4.6+U(0,.5)),U(.25,.5),'wolke',3,None,None,.1,3)
    k.nimm(haus(2.7,2.3,1,'#3f7fb0',licht=6),rot(0,0,-.6),(5.3,5.7,2.1)); k.nimm(haus(3,2.5,2,'#7a4ab0',licht=6),rot(0,0,.5),(-5.9,12.0,4.2)); k.nimm(rundturm(1.5,4.5,'#4a4fb8',3),None,(5.3,19.0,6.6)); k.nimm(haus(2.8,2.4,1,'#c8452e',licht=6),rot(0,0,.1),(1.4,19.6,6.6))
    for x,y,s in((-3.4,-4.2,0),(-3.1,-5.6,0),(3.3,-5.2,0),(6.6,3.4,.1),(-6.9,9.,.5),(-.6,11.9,.7),(-1.6,18.4,1),(6.5,16.6,1),(-9.5,2,.1),(9.5,-2,0),(9.8,9,.4),(-10.5,8,.4),(-10,16,1),(10,15,1),(-9.5,-4,0),(10.5,3,0)): k.nimm(tanne(U(2.6,4.6),U(1.,1.5),('#1f6a4a','#6fb85a') if s<.3 else('#1f5a6a','#5fa8a8'),s>.3),None,(x,y,z(x,y)-.05))
    for x,y in((-2.6,-1.4),(.1,-.6),(1.8,1.9),(6.6,2.2),(1.7,7.2),(-.2,8.6),(-3.3,13.2),(5.5,15)): zz=z(x,y); k.box((x,y,zz+1.),(.16,.16,2.1),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,zz+2.2),8,g=1.5)
    for p in([(-4,-1.6,0),(-4.2,-3.4,0)],[(6.9,4.2,2.1),(6.6,2.7,2.1),(5.2,1.9,2.1)]): k.nimm(zaun(p))
    for x,y,s in((3.1,-2.4,.7),(-2.8,-6,.65),(-1.9,9,.7)): k.nimm(kiste(s),rot(0,0,.4),(x,y,z(x,y)+.04))
    warn(k,3.4,4.3,2.28,1.3); bauen(k,bpy.context.scene); kampf([('brokk',.4,-3.2,3.0,1.),('yuki',-1.5,-4.2,2.8,1.),('wolf',3.3,4.3,-.2,1.),('bones',4.9,3.9,-.4,1.),('hexer',-3.4,9.6,.2,1.),('golem',2.9,16.6,0,1.)],Hh)
    sonne((-.6,-.45,.62),6.0,(1,.86,.66),.05); welt((.50,.62,1.),.95); sicht(g,(0,3.4,1.2),27)
    return dict(himmel=['#7fc8ff','#c8ecff'],dunst=(23,50,.5),dunstf='#a8c8f0',bloom=.45,sat=1.14,tief='#2a2a8a',hell='#ffe8c0',ex=.95)
@ort
def karte_c(g): # Hafenstadt bei Abend: Stege, Brücken, Pfahlhäuser, Boote, Leuchtturm
    globals().update(g); k=Kit(); seed(44); hz='#a8753f'; I=[(0,-3.2,4.2,3.0,0.),(-4.9,5.2,3.4,2.9,.5),(4.7,6.2,3.6,3.1,1.0),(-.3,13.8,5.4,3.2,1.6)]
    def steg(a,b,w=2.1,bo=0.):
        a,b=np.array(a,float),np.array(b,float); e=b-a; L=math.hypot(e[0],e[1]); n=int(L/.27); an=math.atan2(e[1],e[0]); M=rot(0,0,an)
        for i in range(n):
            t=(i+.5)/n; p=a+e*t+[0,0,bo*math.sin(pi*t)]; sl=(e[2]+bo*pi*math.cos(pi*t))/L; k.box(p+M@np.array([0,U(-.07,.07),-.06]),(.25,w+U(-.1,.16),.11),'holz',M@rot(0,-math.atan(sl),U(-.02,.02)),.03,hexc(hz)*U(.72,1.2))
        for s in(-1,1):
            Q=[a+e*t+[0,0,bo*math.sin(pi*t)]+M@np.array([0,s*w/2,0]) for t in np.linspace(0,1,max(3,int(L/1.3)))]
            for p in Q: k.rohr([p+[0,0,-2.6],p+[0,0,.85]],.11,'holz',9,hexc('#7a5030')); k.dreh(p+[0,0,.42],[(.13,-.07),(.15,0),(.13,.07)],'stoff',9,tint=hexc('#e8d8b0'))
            for p,q_ in zip(Q[:-1],Q[1:]): m=(p+q_)/2; k.rohr([p+[0,0,.75],m+[0,0,.52],q_+[0,0,.75]],.035,'stoff',6,hexc('#d8c090'))
    def Hh(x,y):
        h=-3+0*x
        for a,b,rx,ry,z in I: d=(np.abs((x-a)/rx)**4+np.abs((y-b)/ry)**4)**.25; h=np.maximum(h,np.where(d<1,z,-3))
        return h
    for a,b,rx,ry,z in I: # gepflasterte Kaimauern
        for r in range(6):
            n=int(4*(rx+ry)/1.0)
            for j in range(n): t=(j+(r%2)*.5)/n*2*pi; c,s=math.cos(t),math.sin(t); u=(abs(c)**4+abs(s)**4)**-.25; x,y=a+rx*c*u,b+ry*s*u; nx,ny=np.sign(c)*abs(c)**3*u**3/rx,np.sign(s)*abs(s)**3*u**3/ry; k.box((x,y,z-.2-r*.42),(.55,1.0,.41),'stein',rot(0,0,math.atan2(ny,nx)),.1,hexc('#a89a94' if r else '#cabda8')*U(.75,1.2))
        pflaster(k,Hh,lambda x,y:(np.abs((x-a)/rx)**4+np.abs((y-b)/ry)**4)<.93,a-rx,a+rx,b-ry,b+ry,.56,'#c8b498',.1); k.dreh((a,b,z-.06),[(0,0),(1,0)],'boden',40,np.diag([rx*.99,ry*.99,1]),hexc('#8a7860'))
    steg((-2.4,-.7,.02),(-3.6,2.9,.5),2.2,.35); steg((2.4,-.7,.02),(3.6,3.5,1.),2.2,.35); steg((-1.9,5.6,.5),(1.5,6.,1.),2.,.7); steg((-4.2,7.8,.5),(-3.1,11.2,1.6),2.1,.3); steg((4.,9.,1.),(3.,11.4,1.6),2.1,.2); steg((-4.,-3.6,0),(-8.2,-4.2,-.1),1.7); steg((4,-3.2,0),(8.4,-2.4,-.1),1.7)
    X=np.arange(-26,26,.25);Y=np.arange(-18,40,.25); A_,B_=np.meshgrid(X,Y,indexing='ij'); k.add(np.c_[A_.ravel(),B_.ravel(),-1.75+.09*noise(np.c_[A_.ravel(),B_.ravel(),0*A_.ravel()],1.5)],(lambda g_:np.c_[g_[:-1,:-1].ravel(),g_[1:,:-1].ravel(),g_[1:,1:].ravel(),g_[:-1,1:].ravel()])(np.arange(A_.size).reshape(A_.shape)),'wasser',(.03,.30,.42))
    for x,y,z,c,l,a,w in((-6.4,6.4,.5,'#c8452e',2,.7,2.8),(6.6,7.2,1.,'#3f8f9a',2,-.7,2.9),(-3.4,15.2,1.6,'#d8862e',2,.25,3.),(.6,15.6,1.6,'#3f7fb0',2,0,3.),(-9.6,-4.2,-.1,'#7a4ab0',1,1.3,2.6),(9.9,-2.,-.1,'#c8452e',1,-1.3,2.6)): 
        k.nimm(haus(w,2.3,l,c,laden=['#2f7f8a','#8a3a5a','#e8d8b0'][int(U(0,3))],schild=l>1,licht=8),rot(0,0,a),(x,y,z),1.02)
        if abs(x)>9: [k.rohr([(x+i,y+j,-2.6),(x+i,y+j,0)],.13,'holz',9,hexc('#7a5030')) for i in(-1.1,1.1) for j in(-1.1,1.1)]; [k.box((x+i*.28,y,-.08),(.26,3.3,.12),'holz',None,.03,hexc(hz)*U(.75,1.2)) for i in range(-6,7)]
    q=Kit(); zz=0
    for i in range(20):
        r=1.35-.022*i; n=int(2*pi*r/.6)
        for j in range(n): a=(j+(i%2)*.5)/n*2*pi; q.box((r*math.cos(a),r*math.sin(a),zz+.19),(.3,2*pi*r/n*.98,.365),'stein',rot(0,0,a),.06,hexc('#f0e4d4' if (i//4)%2 else '#d84a38')*U(.85,1.1))
        zz+=.38
    q.dreh((0,0,zz),[(1.3,0),(1.3,.16),(.75,.16),(.75,1.2),(0,1.2)],'holz',20,tint=hexc('#6a4226')); q.kugel((0,0,zz+.75),(.72,.72,.5),'flamme',3); kegel(q,zz+1.2,1.15,1.1,'#d84a38'); tuer(q,np.array([0,-1.45,0.]),np.eye(3),.75,.9); q.licht.append((np.array([0,-1.2,zz+.7]),60,(1,.7,.35),.4)); k.nimm(q,None,(3.9,15.,1.6),.95)
    def boot(p,a,c):
        q=Kit(); n=13
        for s in(-1,1):
            for r in range(4): P=[(x:=(-1.7+3.4*i/(n-1)),s*(.35+.18*r)*(1-abs(x/1.75)**2.6)**.5*1.05,.05+r*.19+.16*abs(x/1.7)**3) for i in range(n)]; q.rohr(P,.1,'holz',7,hexc(c if r==3 else '#9a6634')*U(.85,1.15))
        for x in(-.8,0,.8): q.box((x,0,.42),(.28,1.1,.08),'holz',None,.03,hexc('#b8854a'))
        q.dreh((0,0,.06),[(0,0),(1,0)],'holz',24,np.diag([1.6,.6,1]),hexc('#6a4226')); q.rohr([(.1,0,.1),(.1,0,3.2)],.06,'holz',8,hexc('#7a5030')); V=[];m=8
        for i in range(m+1):
            for j in range(m+1): u,v=i/m,j/m; V.append((.1-.45*math.sin(pi*u)*math.sin(pi*v),(u-.5)*1.7*(1-.25*v),1.0+2.0*v))
        g_=np.arange((m+1)**2).reshape(m+1,m+1); q.add(np.array(V),np.c_[g_[:-1,:-1].ravel(),g_[1:,:-1].ravel(),g_[1:,1:].ravel(),g_[:-1,1:].ravel()],'stoff',hexc('#f4e4c0')); k.nimm(q,rot(0,0,a),p)
    boot((-6.3,-.6,-1.75),.5,'#d8432e'); boot((7.,1.6,-1.75),2.4,'#3f7fb0'); boot((-9.2,9.5,-1.75),1.2,'#ffc23a'); boot((1.2,-8.,-1.75),.2,'#3f8f6a')
    for x,y in((-3.4,-1.8),(3.2,-5.2),(-3.3,-5.1),(2.4,5.),(6.9,4.6),(-2.9,3.4)): k.nimm(fass(),None,(x,y,float(Hh(np.array([x]),np.array([y]))[0])+.05))
    for x,y,s in((3.5,-4.4,.75),(-3.2,-4.4,.7),(-6.9,3.6,.75),(7.2,5.4,.7),(-.3,11.6,.7)): k.nimm(kiste(s),rot(0,0,U(0,1)),(x,y,float(Hh(np.array([x]),np.array([y]))[0])+.05))
    k.nimm(stand('#d8432e','#fff0d0',2.1,('#ff9a7a','#9ab8d8','#ffd23a')),rot(0,0,.15),(-.2,12.9+1.0,1.65),.9)
    for x,y in((-1.5,-.9),(1.5,-.9),(-5.6,2.9),(5.8,3.6),(-2.6,7.5),(2.2,8.6),(-3.5,-6),(3.6,-5.9)): zz=float(Hh(np.array([x]),np.array([y]))[0]); k.box((x,y,zz+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,zz+2.32),13,g=1.5)
    for _ in range(24): a=U(0,6.3); r=U(10,15); k.fels((r*math.cos(a),4+r*math.sin(a),-1.9),(U(.5,1.2),U(.5,1.2),U(.4,1.1)),hexc('#8a7a88')*U(.8,1.2))
    warn(k,1.2,-2.3,.18,1.2); bauen(k,bpy.context.scene); kampf([('brokk',-.6,-4.1,2.5,1.),('nia',-2.0,-3.0,2.4,1.),('crab',1.2,-2.3,-.5,1.),('fishman',2.5,-3.6,-1.2,1.),('fishman',-4.4,4.4,.2,1.),('puffer',4.2,5.4,-.2,1.)],Hh)
    sonne((-.7,.15,.50),4.6,(1,.66,.40),.05); sonne((.3,-.8,.6),1.1,(.8,.8,1)); welt((.50,.48,.82),.85); sicht(g,(0,3.,.4),24)
    return dict(himmel=['#7fc8ff','#c8ecff'],dunst=(23,48,.35),dunstf='#d8a0b8',bloom=.6,sat=1.14,tief='#3a1a7a',hell='#ffd8a0',ex=1.)
