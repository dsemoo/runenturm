# karte.py <name> [Lichtproben] [Anteil] [0 Tag, 1 Abend, 2 Nacht] : backt eine begehbare Welt fürs Spiel. Läuft in Blender auf dem PC (pc.py … karte).
# Die Körper kommen in der leichten Fassung aus kit.py, Cycles rechnet Licht und Stoffe auf eine Textur. Der Boden wird aus Blickrichtung der Spielkamera fotografiert.
# Ausgabe out/<name>/: netz.bin (Körper), laub.bin, laub_<zeit>.bin (Farbe je Ecke), boden.bin, weit.bin, koerper_/boden_/weit_<zeit>.webp, plan.json (Laufwege, Höhen, Lampen)
import sys,os,math,json,time,base64,numpy as np,bpy; sys.path[:0]=['.']
from mathutils import Vector; from mathutils.bvhtree import BVHTree; from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,label
import kit as K; from kit import *; from orte import sm,boden
name=sys.argv[1]; SP=int(sys.argv[2]) if len(sys.argv)>2 else 128; AN=float(sys.argv[3]) if len(sys.argv)>3 else 1.; ZEIT=int(sys.argv[4]) if len(sys.argv)>4 else 0; T0=time.time(); sag=lambda *a:print(name,*a,round(time.time()-T0),'s',flush=True)
O=(os.environ.get('RT_MODELLE') or '/tmp/claude-0/s/192687091805/scratchpad/welt')+f'/out/{name}/'; os.makedirs(O,exist_ok=True)
PHI=math.atan2(.81*23-.6,.6*23+.3); BL=np.array([0,-math.cos(PHI),math.sin(PHI)]); AUF=np.array([0,math.sin(PHI),math.cos(PHI)]) # Richtung zur Kamera, oben im Bild
SKAL=1.6 # hellster speicherbarer Wert
# ---- Dörfer: geben Höhe, Wege, Treppen und Körper zurück
def dorf1():
    g,o=1.25,-3.5; X=lambda x:x/g; Y=lambda y:(y-o)/g; w_=lambda p:(p[0]*g,p[1]*g+o,*p[2:]) # Entwurf in kleinem Maß, hier auf Spielgröße
    hh=lambda x,y:1.5*sm(y-.35*x,4.6,5.1)+1.6*sm(y+.3*x,10.4,10.9)+.9*sm(x-.1*y,6.9,7.3)*(1-sm(y,4,5))
    we=lambda x,y:(np.hypot(x,(y+.6))<5.6+.3*np.sin(np.arctan2(y,x)*5))|((np.abs(x+.6-.1*y)<1.6)&(y>2)&(y<12))|((np.abs(y-7.4+.1*x)<1.9)&(np.abs(x)<7.5))|((np.abs(y+.5)<1.5)&(np.abs(x)<8.2))|(np.hypot(x-.6,(y-13.6)*1.2)<3.6); weg=lambda x,y:we(X(x),Y(y))
    T=[(w_(a),w_(b),3.4) for a,b in(((-.75,3.6,0),(-.45,5.6,1.5)),((.2,9.4,1.5),(.45,11.6,3.1)))]
    def stufen(x,y): # je Treppe: Maske und Lage entlang der Treppe, 0 unten, 1 oben
        for a,b,w in T: t=(y-a[1])/(b[1]-a[1]); yield a,b,np.abs(x-(a[0]+(b[0]-a[0])*t))<w/2+.15,t
    def Hh(x,y): # Absätze vor und hinter jeder Treppe eben, auch wenn die Klippe schräg läuft
        h=hh(X(x),Y(y))
        for a,b,m,t in stufen(x,y): h=np.where(m&(t>=1)&(t<1.55),b[2],np.where(m&(t<=0)&(t>-.5),a[2],h))
        return h
    def grund(x,y): # unter den Stufen liegt das Gelände tiefer
        h=Hh(x,y)
        for a,b,m,t in stufen(x,y): h=np.where(m&(t>.05)&(t<1.14),a[2]+(b[2]-a[2])*np.minimum(t,1)-.3,h)
        return h
    z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); k=Kit(); klippen(k,Hh,-21,21,-18,31,34000,'#948a9e',.66)
    k.p={m:[q for q in l if not any(abs(q[0][:,0].mean()-(a[0]+b[0])/2)<w/2+.4 and a[1]-.9<q[0][:,1].mean()<b[1]+1.3 for a,b,w in T)] for m,l in k.p.items()} # keine Felsen auf den Treppen
    for a,b,w in T: treppe(k,a,b,w,'#b8aca0',True); [k.box((b[0]+(i-1.5)*w/4,b[1]+.48,b[2]-.15),(w/4*.97,1.0,.42),'stein',None,.065,hexc('#b8aca0')*U(.85,1.15)) for i in range(4)] # oben eine Plattenreihe als Abschluss
    H=[];R=[] # Hindernisse (x,y,Radius), Schornsteine
    def welt(t,x,y,r,a=0,s=1,dz=0):
        k.nimm(t,rot(0,0,a),(x,y,z(x,y)+dz),s); H.append((x,y,r))
        if getattr(t,'rauch',None): q=rot(0,0,a)@np.array(t.rauch)*s; R.append((x+q[0],y+q[1],z(x,y)+q[2]))
    def setz(t,x,y,*r,**q): welt(t,x*g,y*g+o,*r,**q)
    F=['#c8452e','#3f7fb0','#7a4ab0','#3f8f6a','#d8862e']; L=['#2f7f8a','#8a3a5a','#4a6a2f']
    for x,y,c,l,a,w,s in((-7.3,3.1,'#c8452e',2,.75,3.1,1.25),(7.4,4.0,'#3f7fb0',1,-.55,3.,1.2),(-5.9,10.6,'#7a4ab0',1,.3,2.8,1.2),(6.1,10.9,'#c8452e',2,-.25,3.4,1.25),(-4.9,16.4,'#3f8f6a',2,.2,3,1.25),(5.4,16.8,'#d8862e',1,-.2,2.8,1.25),(-9.3,-3.4,'#d8862e',1,1.5,2.8,1.15)): setz(haus(w,2.6,l,c,laden=L[int(U(0,3))],schild=l>1,licht=5),x,y,w*.62*s,a,s,-.05)
    for i,(x,y,a,l) in enumerate(((-16.5,7.5,.8,1),(16.5,6.5,-.7,2),(-16,15.5,.5,2),(15.5,16.5,-.5,1),(.5,24.5,0,2),(-9.5,25,.3,1),(10,25.5,-.3,2),(-17,-4,1.3,1),(17.5,-3.5,-1.2,1))): welt(haus(3,2.6,l,F[i%5],laden=L[i%3],licht=4),x,y,2.2,a,1.2,-.05)
    setz(rundturm(1.5,4.6,'#4a4fb8',3),8.9,-4.2,2.,s=1.15); setz(brunnen(),3.6,.6,1.3,.4,1.15); setz(stand(),-4.9,-1.6,1.15,1.1); setz(stand('#2f7fb0','#fff0d0',2.2,('#ffd23a','#c86bff','#ff5a7a')),4.6,8.6,1.15,.1)
    for x,y in((5.1,2.2),(5.5,1.6),(-4.2,3.3),(-5.5,-3.3),(6.3,7.6)): setz(fass(),x,y,.45,0,1,.03)
    for x,y,s in((-4.9,2.5,.75),(6.1,-2.4,.8),(5.9,-1.6,.55),(-5.2,8.1,.7)): setz(kiste(s),x,y,s*.6,U(0,1),1,.03)
    for x,y in((-10.6,6),(10.6,6.5),(-9.8,12),(10.4,13.6),(-7.5,-7.4),(7.1,-7.8),(11.2,1),(-11.6,-.5),(0,19),(-9,18),(9.5,19)): setz(baum(U(3,4),U(1.4,1.8),dicht=800,c=('#4f9a34','#9cd04a') if U(0,1)>.35 else('#c8622a','#ffc04a')),x,y,.6)
    frei=lambda x,y,d:not any(weg(np.array([x+d*math.cos(a)]),np.array([y+d*math.sin(a)]))[0] for a in np.arange(0,6.3,.4)) and all(math.hypot(x-a,y-b)>r+d*.7 for a,b,r in H)
    K.GROB=1.6
    for _ in range(400): # Wald ringsum, vorne niedrig, damit er den Blick nicht verstellt
        x=U(-20,20);y=U(-10,30)
        if frei(x,y,2.3) and len(H)<95: welt(baum(U(3,4.2),U(1.4,1.9),dicht=420,c=('#4f9a34','#9cd04a') if U(0,1)>.25 else('#c8622a','#ffc04a')) if U(0,1)>.35 else tanne(U(4,5.5),1.5),x,y,.9)
    K.GROB=1
    k.nimm(zaun([(-9.5,-14,0),(-4,-14.6,0),(1.5,-14.4,0),(8,-14,0)]))
    for _ in range(150):
        x=U(-19,19);y=U(-17,29)
        if frei(x,y,.5): k.nimm(busch(U(.3,.6),bl=['#ff5a8a','#ffd23a','#b07aff',None][int(U(0,4))]),None,(x,y,z(x,y)))
    for x,y in((-2.6,3.1),(1.3,3.2),(-1.9,9.0),(2.5,9.1),(3.6,-5.2),(-4.2,-5.0)): x,y=x*g,y*g+o; k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5); H.append((x,y,.25))
    return dict(H=Hh,grund=grund,ohne=lambda x,y:np.any([m&(t>-.05)&(t<1.42) for _,_,m,t in stufen(x,y)],0),weg=weg,T=T,k=k,hind=H,rauch=R,start=(0,-7.5),mitte=(0,-4),feld=(-14,14,-13.5,22),weit=(-20,20,-17,30),boden=('#5a9a34','#8cc444','#a08a64','#7a7084'),stein='#c0ae90')
SONNE=(-.55,-.25,.62) # wie die Sonne im Spiel, damit die Schatten der Figuren passen
LICHT=[((1,.86,.64),5.,(.52,.62,.95),.8,.7),((1,.60,.38),4.0,(.46,.40,.72),.62,1.6),((.42,.55,1),1.25,(.16,.20,.46),.45,3.)] # Tag, Abend, Nacht: Sonne, Stärke, Himmel, Stärke, Lampen
# ---- Laufplan: Raster mit 25 cm, daraus Abstand zum Rand und Höhe im Halbmeterraster von maps.js
def plan(D):
    W,G,f=21,.5,2; n=int(W*2/G)*f+1; a=np.linspace(-W,W,n); X,Y=np.meshgrid(a,a,indexing='ij'); H=D['H'](X,Y); e=.15; S=np.hypot(D['H'](X+e,Y)-D['H'](X-e,Y),D['H'](X,Y+e)-D['H'](X,Y-e))/2/e; frei=D['weg'](X,Y)&(S<.5); frei&=edt(S<.9)*G/f>.15
    for p,q,w in D['T']: t=np.clip((Y-p[1])/(q[1]-p[1]),0,1); m=(np.abs(X-(p[0]+(q[0]-p[0])*t))<w/2-.05)&(Y>p[1]-.5)&(Y<q[1]+.5); H=np.where(m,p[2]+(q[2]-p[2])*t,H); frei|=m
    for x,y,r in D['hind']: frei&=np.hypot(X-x,Y-y)>r
    l,_=label(frei); i=lambda v:int(round((v+W)*f/G)); frei=l==l[i(D['start'][0]),i(D['start'][1])]; assert frei.sum()>1000,'Startplatz nicht frei'
    i=edt(~frei,return_distances=False,return_indices=True); H=H[i[0],i[1]] # neben dem Weg gilt die Höhe des nächsten Wegs, sonst kippt der Rand an den Klippen
    global FERN; fe=edt(~frei)*G/f; FERN=lambda x,y:fe[np.clip(np.round((x+W)*f/G).astype(int),0,n-1),np.clip(np.round((y+W)*f/G).astype(int),0,n-1)] # Meter bis zum Weg
    d=(edt(~frei)-edt(frei))*G/f; d=np.where(d>0,d-.125,d+.125); b=lambda A,s:base64.b64encode(np.clip(np.round(A[::f,::-1][:,::f].T*s),-127,127).astype('i1').tobytes()).decode() # Zeilen = z im Spiel (−y)
    Image.fromarray((np.dstack([frei*200,np.clip(H*60,0,255),0*H])[:,::-1].transpose(1,0,2)).astype('u1')).save(O+'plan.png'); sag('begehbar',round(float(frei.sum())*(G/f)**2),'m²'); return dict(d=b(d,20),h=b(H,20),start=[D['start'][0],-D['start'][1]],mid=[D['mitte'][0],-D['mitte'][1]])
# ---- Körper: unsichtbare Flächen weg, Flächen packen
def sammeln(k,mats):
    V=[];F=[];C=[];M=[];S=[];o=0;st=0
    for m in mats:
        for v,f,c in k.p.get(m,[]): V.append(v);F.append(f+o);C.append(np.broadcast_to(c,(len(v),3)));M+=[m]*len(f);S.append(np.full(len(f),st));o+=len(v);st+=1
    return np.concatenate(V),np.concatenate(F),np.concatenate(C),np.array(M),np.concatenate(S)
def normalen(V,F): n=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); t=F[:,2]==F[:,3]; n[t]=np.cross(V[F[t,1]]-V[F[t,0]],V[F[t,2]]-V[F[t,0]]); return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def sichtbar(V,F,N,alle,doppelt): # von irgendeiner Stelle der Spielkamera aus zu sehen?
    R=[]; X=np.array([1.,0,0])
    for a,b in((0,0),(-.33,0),(.33,0),(-.6,0),(.6,0),(0,.28),(0,-.28),(.4,.2),(-.4,.2),(.4,-.2),(-.4,-.2)): r=BL+X*a+AUF*b; R.append(r/np.linalg.norm(r))
    B=BVHTree.FromPolygons(alle[0].tolist(),[q for f in alle[1].tolist() if len(q:=list(dict.fromkeys(f)))>2]); ok=np.zeros(len(F),bool); m=V[F].mean(1); P=np.concatenate([m[:,None]]+[m[:,None]+(V[F]-m[:,None])*q for q in(.6,.97)],1)
    for r in R:
        w=N@r; v=Vector(r)
        for i in np.nonzero(~ok&((np.abs(w)>.02) if doppelt else (w>.02)))[0]:
            n=N[i]*(.006 if w[i]>0 else -.006)
            for p in P[i]:
                if B.ray_cast(Vector(p+n),v)[0] is None: ok[i]=True; break
    w=np.max([N@r for r in R],0)>.02
    for _ in range(0 if doppelt else 3): e=np.zeros(len(V),bool); e[F[ok]]=True; ok|=e[F].any(1)&w # Nachbarn sichtbarer Flächen bleiben, sonst reißen runde Körper an der Kante auf
    return ok
def packen(V,F,S,N,mats,B): # jede Kastenseite ein Rechteck, runde Teile aus Blickrichtung; liefert Ecken je Fläche
    inseln=[]
    o=np.argsort(S,kind='stable'); g=np.split(o,np.nonzero(np.diff(S[o]))[0]+1)
    for ids in g:
        f=F[ids]; kasten=len(np.unique(f))==4*len(ids) and len(ids)<=6
        ri=N[ids]; ax=np.abs(ri).argmax(1); ax=ax*2+(ri[np.arange(len(ids)),ax]>0) # runde Teile nach sechs Richtungen teilen, sonst liegen umgeklappte Flächen übereinander
        for q in ([[i] for i in ids] if kasten else [ids[ax==j] for j in np.unique(ax)]):
            q=np.asarray(q)
            if kasten: p=V[F[q[0]]]; u=p[1]-p[0]; u/=max(np.linalg.norm(u),1e-9); w=np.cross(N[q[0]],u)
            else: r=N[q].mean(0); r/=max(np.linalg.norm(r),1e-9); u=np.cross([0,0,1],r); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.05 else np.array([1.,0,0]); w=np.cross(r,u)
            p=V[F[q]].reshape(-1,3); a=np.c_[p@u,p@w]; a=(a-a.min(0))*np.clip(1-(FERN(*p.mean(0)[:2])-2.5)/12,.38,1); gr=a.max(0) # Fernes bekommt weniger Bildpunkte
            if gr[1]>gr[0]: a=a[:,::-1]; gr=gr[::-1]
            inseln.append((gr,q,a))
    G=np.array([i[0] for i in inseln]); R=np.argsort(-G[:,1]); rand=2
    def legen(d,setzen=False):
        x=y=h=0
        for i in R:
            b,hh=math.ceil(G[i,0]*d)+rand*2,math.ceil(G[i,1]*d)+rand*2
            if x+b>B: x=0;y+=h;h=0
            if setzen: gr,q,a=inseln[i]; UV[q]=((a*d+[x+rand,y+rand])/B).reshape(-1,4,2)
            x+=b;h=max(h,hh)
        return y+h
    lo,hi=10.,130.
    for _ in range(14): m=(lo+hi)/2; lo,hi=(m,hi) if legen(m)<=B else (lo,m)
    UV=np.zeros((len(F),4,2)); legen(lo,True); sag('Punkte je Meter',round(lo),'Inseln',len(inseln)); return UV
def netz(nm,V,F,C,mats,UV=None):
    me=bpy.data.meshes.new(nm); tri=F[:,2]==F[:,3]; n=np.where(tri,3,4); behalten=~(np.repeat(tri,4)&np.tile([0,0,0,1],len(F)).astype(bool)); fl=F.ravel()[behalten]; me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f4').ravel()); me.loops.add(len(fl)); me.loops.foreach_set('vertex_index',fl.astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.r_[0,np.cumsum(n)[:-1]].astype('i4')); u,i=np.unique(mats,return_inverse=True)
    for m in u: me.materials.append(bpy.data.materials[m])
    me.polygons.foreach_set('material_index',i.astype('i4')); me.update(calc_edges=True); me.shade_smooth(); me.color_attributes.new('C','FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[C.clip(0,1.5),np.ones(len(C))].astype('f4').ravel())
    if UV is not None: me.uv_layers.new(name='U').data.foreach_set('uv',UV.reshape(-1,2)[behalten].astype('f4').ravel())
    o=bpy.data.objects.new(nm,me); bpy.context.scene.collection.objects.link(o); return o
srgb=lambda x:np.where(x<.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
def bild(a,f): Image.fromarray((srgb((a/SKAL).clip(0,1))*255+.5).astype('u1')).save(O+f,quality=88,method=6)
ecken=lambda F:F[:,[0,1,2,0,2,3]].reshape(-1,6)
def schreib(f,teile,idx): # Kopf: Zahl der Ecken, Zahl der Indizes; dann Felder hintereinander
    open(O+f,'wb').write(np.array([len(teile[0]),idx.size],'u4').tobytes()+b''.join(t.tobytes() for t in teile)+idx.astype('u4').tobytes())
spiel=lambda V:np.c_[V[:,0],V[:,2],-V[:,1]].astype('f4')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; K.LEICHT=True; stoffe(); seed(21); D={'dorf1':dorf1}[name](); P=plan(D); x0,x1,y0,y1=D['feld']; k=D['k']
WEICH=('laub','gras','bluete','frucht','flamme'); hart=[m for m in k.p if m not in WEICH]; V,F,C,M,S=sammeln(k,hart); A=sammeln(k,list(k.p)); N=normalen(V,F); sag('Flächen',len(F))
b=Kit(); FB=boden(D['boden'][0],D['boden'][1],D['boden'][2],D['weg'],D['boden'][3],D['H']); K.LEICHT=False
g_=Kit(); gelaende(g_,D['grund'],FB,D['weit'][0]-2,D['weit'][1]+2,D['weit'][2]-2,D['weit'][3]+2,.16); gv,gf,_=g_.p['boden'][0]; pf=lambda x,y:D['weg'](x,y)&~D['ohne'](x,y)&(np.hypot(D['H'](x+.3,y)-D['H'](x-.3,y),D['H'](x,y+.3)-D['H'](x,y-.3))<.2); pflaster(g_,D['H'],pf,-13,13,-13,20,.58,D['stein'],.1); gras(g_,D['H'],lambda x,y:~D['weg'](x,y),*D['weit'],190000,.2)
alle=(np.concatenate([A[0],gv]),np.concatenate([A[1],gf+len(A[0])])); ok=sichtbar(V,F,N,A,False); sag('sichtbar (ohne Boden: der ist im Spiel gröber)',int(ok.sum())); V2,F2,C2,M2,S2,N2=V,F[ok],C,M[ok],S[ok],N[ok]
B=int(3584*AN); UV=packen(V2,F2,S2,N2,M2,B); ob=netz('koerper',V2,F2,C2,M2,UV)
# der Rest bleibt für Schatten und Licht stehen, ist aber selbst nicht zu sehen
rest=netz('rest',V,F[~ok],C,M[~ok]); l=sammeln(k,[m for m in k.p if m in WEICH]); ln=normalen(l[0],l[1]); lo=sichtbar(l[0],l[1],ln,alle,True); u,inv=np.unique(l[1][lo],return_inverse=True); lv,lf,lm=l[0][u],inv.reshape(-1,4),l[3][lo]; laub=netz('laub',lv,lf,l[2][u],lm); sag('Laub',len(lf)); g_.licht=k.licht; vor=set(bpy.data.objects); bauen(g_,sc); bo=[o for o in set(bpy.data.objects)-vor if o.type=='MESH']
c,e,hc,he,lf_=LICHT[ZEIT]; L=bpy.data.lights.new('s','SUN'); L.energy=e; L.color=c; L.angle=.05; q=bpy.data.objects.new('s',L); q.rotation_euler=(-Vector(SONNE)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=(*hc,1); n.inputs[1].default_value=he
for q in bpy.data.lights:
    if q.type=='POINT': q.energy*=lf_
sc.render.engine='CYCLES'
if os.environ.get('RT_GPU'):
    import addon_utils; addon_utils.enable('cycles'); p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=os.environ['RT_GPU']; p.get_devices()
    for d in p.devices: d.use=d.type==os.environ['RT_GPU']
    sc.cycles.device='GPU'
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SP; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; cy.use_denoising=False
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.rotation_euler=Vector(-BL).to_track_quat('-Z','Y').to_euler(); cam.data.type='ORTHO'; cam.data.clip_end=200; cam.data.sensor_fit='HORIZONTAL'
# ---- Boden fotografieren: Körper werfen Schatten, verdecken aber nichts
for o in(ob,rest,laub): o.visible_camera=False
cy.samples=min(SP,128); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'
def foto(nm,f,RX,st,loch=None):
    x0,x1,y0,y1=f; m=np.array([(x0+x1)/2,(y0+y1)/2,1.]); BX=x1-x0; BY=(y1-y0)*math.sin(PHI)+3.5*math.cos(PHI); RX=int(RX*AN); RY=int(RX*BY/BX); cam.data.ortho_scale=BX; cam.location=Vector(m+BL*60); sc.render.resolution_x=RX; sc.render.resolution_y=RY; sc.render.filepath=O+'b.exr'; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(O+'b.exr'); i.colorspace_settings.name='Non-Color'; a=np.empty(RX*RY*4,'f4'); i.pixels.foreach_get(a); bpy.data.images.remove(i); os.remove(O+'b.exr'); bild(a.reshape(RY,RX,4)[::-1,:,:3],f'{nm}_{ZEIT}.webp')
    X,Y=np.meshgrid(np.linspace(x0,x1,int((x1-x0)/st)+1),np.linspace(y0,y1,int((y1-y0)/st)+1),indexing='ij'); x,y=X.ravel(),Y.ravel(); G=np.c_[x,y,D['grund'](x,y)+.05]; uv=np.c_[(x-x0)/BX,((G-m)@AUF)/BY+.5]; n,mm=X.shape; g=np.arange(n*mm).reshape(n,mm); q=np.c_[g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel()]
    if loch: c=G[q][:,:,:2]; q=q[~((c[:,:,0]>=loch[0])&(c[:,:,0]<=loch[1])&(c[:,:,1]>=loch[2])&(c[:,:,1]<=loch[3])).all(1)]; G[:,2]-=.03
    schreib(nm+'.bin',[spiel(G),uv.astype('f4')],ecken(q)); sag(nm,RX,RY)
foto('boden',D['feld'],2660,.33); foto('weit',D['weit'],1400,.5,D['feld'])
# ---- Körper backen
for o in(ob,rest,laub): o.visible_camera=True
cam.location=Vector(np.array([0,3,1.])+BL*40); cam.data.type='PERSP'; cy.samples=SP; cy.use_denoising=False; im_=bpy.data.images.new('T',B,B,float_buffer=True); im_.colorspace_settings.name='Non-Color'
for mt in ob.data.materials: t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im_; mt.node_tree.nodes.active=t
def waehl(o): [q.select_set(False) for q in bpy.data.objects]; o.select_set(True); bpy.context.view_layer.objects.active=o
waehl(ob); bk=sc.render.bake; bk.margin=2; bk.use_clear=True; bk.view_from='ACTIVE_CAMERA'; bpy.ops.object.bake(type='COMBINED'); a=np.empty(B*B*4,'f4'); im_.pixels.foreach_get(a); bild(a.reshape(B,B,4)[::-1,:,:3],f'koerper_{ZEIT}.webp'); sag('Körper',B)
waehl(laub); at=laub.data.color_attributes.new('B','FLOAT_COLOR','POINT'); laub.data.color_attributes.active_color=at; bpy.ops.object.bake(type='COMBINED',target='VERTEX_COLORS'); a=np.empty(len(lv)*4,'f4'); at.data.foreach_get('color',a); a=(srgb((a.reshape(-1,4)[:,:3]/SKAL).clip(0,1))*255).astype('u1'); schwank=np.isin(lm,('laub','gras')); w=np.zeros(len(lv),'u1'); w[np.unique(lf[schwank])]=255; schreib('laub.bin',[spiel(lv)],ecken(lf)); open(O+f'laub_{ZEIT}.bin','wb').write(np.c_[a,w].tobytes()); sag('Laub gebacken')
t=F2[:,2]==F2[:,3]; E=F2.reshape(-1); pos=V2[E]; uv=UV.reshape(-1,2); idx=np.arange(len(E)).reshape(-1,4); tr=np.r_[idx[:,[0,1,2]],idx[~t][:,[0,2,3]]]; R=np.c_[np.round(pos,3),np.round(uv,5)]; u,iv=np.unique(R,axis=0,return_inverse=True); schreib('netz.bin',[spiel(u[:,:3]),u[:,3:].astype('f4')],iv.ravel()[tr]); P['gl']=[[round(float(v),2) for v in(p[0],p[2],-p[1])] for p,*_ in k.licht]; P['rauch']=[[round(float(v),2) for v in(p[0],p[2],-p[1])] for p in D['rauch']]; json.dump(P,open(O+'plan.json','w')); sag('fertig, Ecken',len(u),'Dreiecke',len(tr))
