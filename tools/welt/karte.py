# karte.py <name> [Lichtproben] [Anteil] : backt eine begehbare Welt fürs Spiel. Läuft in Blender auf dem PC (pc.py … karte).
# Die Körper kommen in der leichten Fassung aus kit.py, Cycles rechnet Licht und Stoffe auf eine Textur. Der Boden wird aus Blickrichtung der Spielkamera fotografiert.
# Ausgabe out/<name>/: netz.bin (Körper), laub.bin (Farbe je Ecke), boden.bin, koerper.webp, boden.webp, plan.json (Laufwege, Höhen, Lampen)
import sys,os,math,json,time,base64,numpy as np,bpy; sys.path[:0]=['.']
from mathutils import Vector; from mathutils.bvhtree import BVHTree; from PIL import Image
from scipy.ndimage import distance_transform_edt as edt,label
import kit as K; from kit import *; from orte import sm,boden
name=sys.argv[1]; SP=int(sys.argv[2]) if len(sys.argv)>2 else 128; AN=float(sys.argv[3]) if len(sys.argv)>3 else 1.; T0=time.time(); sag=lambda *a:print(name,*a,round(time.time()-T0),'s',flush=True)
O=(os.environ.get('RT_MODELLE') or '/tmp/claude-0/s/192687091805/scratchpad/welt')+f'/out/{name}/'; os.makedirs(O,exist_ok=True)
PHI=math.atan2(.81*23-.6,.6*23+.3); BL=np.array([0,-math.cos(PHI),math.sin(PHI)]); AUF=np.array([0,math.sin(PHI),math.cos(PHI)]) # Richtung zur Kamera, oben im Bild
SKAL=1.6 # hellster speicherbarer Wert
# ---- Dörfer: geben Höhe, Wege, Treppen und Körper zurück
def dorf1():
    Hh=lambda x,y:1.5*sm(y-.35*x,4.6,5.1)+1.6*sm(y+.3*x,10.4,10.9)+.9*sm(x-.1*y,6.9,7.3)*(1-sm(y,4,5))
    weg=lambda x,y:(np.hypot(x,(y+.6))<5.6+.3*np.sin(np.arctan2(y,x)*5))|((np.abs(x+.6-.1*y)<1.6)&(y>2)&(y<12))|((np.abs(y-7.4+.1*x)<1.9)&(np.abs(x)<7.5))|((np.abs(y+.5)<1.5)&(np.abs(x)<8.2))|(np.hypot(x-.6,(y-13.6)*1.2)<3.6)
    T=[((-.75,3.6,0),(-.45,5.6,1.5),2.8),((.2,9.4,1.5),(.45,11.6,3.1),2.8)]; z=lambda x,y:float(Hh(np.array([x]),np.array([y]))[0]); k=Kit(); klippen(k,Hh,-14,14,-11,20,14000,'#948a9e',.62)
    k.p={m:[q for q in l if not any(abs(q[0][:,0].mean()-(a[0]+b[0])/2)<w/2+.35 and a[1]-.6<q[0][:,1].mean()<b[1]+.5 for a,b,w in T)] for m,l in k.p.items()} # keine Felsen auf den Treppen
    for a,b,w in T: treppe(k,a,b,w,'#b8aca0',True)
    H=[] # Hindernisse (x,y,Radius)
    def setz(t,x,y,r,a=0,s=1,dz=0): k.nimm(t,rot(0,0,a),(x,y,z(x,y)+dz),s); H.append((x,y,r))
    for x,y,c,l,a,w,s in((-7.3,3.1,'#c8452e',2,.75,3.1,1.1),(7.4,4.0,'#3f7fb0',1,-.55,3.,1.05),(-5.9,10.6,'#7a4ab0',1,.3,2.8,1.05),(6.1,10.9,'#c8452e',2,-.25,3.4,1.1),(-4.9,16.4,'#3f8f6a',2,.2,3,1.1),(5.4,16.8,'#d8862e',1,-.2,2.8,1.1),(-9.3,-3.4,'#d8862e',1,1.5,2.8,1.)): setz(haus(w,2.6,l,c,laden=['#2f7f8a','#8a3a5a','#4a6a2f'][int(U(0,3))],schild=l>1,licht=5),x,y,w*.62*s,a,s,-.05)
    setz(rundturm(1.5,4.6,'#4a4fb8',3),8.9,-4.2,1.8); setz(brunnen(),3.6,.6,1.15,.4); setz(stand(),-4.9,-1.6,1.1,1.1); setz(stand('#2f7fb0','#fff0d0',2.2,('#ffd23a','#c86bff','#ff5a7a')),4.6,8.6,1.1,.1)
    for x,y in((5.1,2.2),(5.5,1.6),(-4.2,3.3),(-5.5,-3.3),(6.3,7.6)): setz(fass(),x,y,.45,0,1,.03)
    for x,y,s in((-4.9,2.5,.75),(6.1,-2.4,.8),(5.9,-1.6,.55),(-5.2,8.1,.7)): setz(kiste(s),x,y,s*.6,U(0,1),1,.03)
    for x,y in((-10.6,6),(10.6,6.5),(-9.8,12),(10.4,13.6),(-7.5,-7.4),(7.1,-7.8),(11.2,1),(-11.6,-.5),(0,19),(-9,18),(9.5,19)): setz(baum(U(2.8,3.8),U(1.3,1.7),dicht=800,c=('#4f9a34','#9cd04a') if U(0,1)>.35 else('#c8622a','#ffc04a')),x,y,.6)
    k.nimm(zaun([(-7.5,-8.4,0),(-3.4,-8.9,0),(1.2,-8.7,0),(6.4,-8.5,0)]))
    for _ in range(46):
        x=U(-12,12);y=U(-9,20)
        if not weg(np.array([x]),np.array([y]))[0]: k.nimm(busch(U(.3,.5),bl=['#ff5a8a','#ffd23a','#b07aff',None][int(U(0,4))]),None,(x,y,z(x,y)))
    for x,y in((-2.6,3.1),(1.3,3.2),(-1.9,9.0),(2.5,9.1),(3.6,-5.2),(-4.2,-5.0)): k.box((x,y,z(x,y)+1.05),(.16,.16,2.2),'holz',None,.05,hexc('#6a4226')); laterne(k,(x,y,z(x,y)+2.32),8,g=1.5); H.append((x,y,.25))
    return dict(H=Hh,weg=weg,T=T,k=k,hind=H,start=(0,-4.2),mitte=(0,-.6),feld=(-13,13,-10.5,20.5),boden=('#5a9a34','#8cc444','#a08a64','#7a7084'),stein='#c0ae90',sonne=((-.55,-.25,.62),5.,(1,.86,.64)),himmel=((.52,.62,.95),.8))
# ---- Laufplan: Raster mit 25 cm, daraus Abstand zum Rand und Höhe im Halbmeterraster von maps.js
def plan(D):
    W,G,f=21,.5,2; n=int(W*2/G)*f+1; a=np.linspace(-W,W,n); X,Y=np.meshgrid(a,a,indexing='ij'); H=D['H'](X,Y); e=.15; S=np.hypot(D['H'](X+e,Y)-D['H'](X-e,Y),D['H'](X,Y+e)-D['H'](X,Y-e))/2/e; frei=D['weg'](X,Y)&(S<.5); frei&=edt(S<.9)*G/f>.15
    for p,q,w in D['T']: t=np.clip((Y-p[1])/(q[1]-p[1]),0,1); m=(np.abs(X-(p[0]+(q[0]-p[0])*t))<w/2-.05)&(Y>p[1]-.5)&(Y<q[1]+.5); H=np.where(m,p[2]+(q[2]-p[2])*t,H); frei|=m
    for x,y,r in D['hind']: frei&=np.hypot(X-x,Y-y)>r
    l,_=label(frei); i=lambda v:int(round((v+W)*f/G)); frei=l==l[i(D['start'][0]),i(D['start'][1])]; assert frei.sum()>1000,'Startplatz nicht frei'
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
    B=BVHTree.FromPolygons(alle[0].tolist(),[list(dict.fromkeys(f)) for f in alle[1].tolist()]); ok=np.zeros(len(F),bool); m=V[F].mean(1); P=np.concatenate([m[:,None],m[:,None]+(V[F]-m[:,None])*.82],1)
    for r in R:
        w=N@r; v=Vector(r)
        for i in np.nonzero(~ok&((np.abs(w)>.02) if doppelt else (w>.02)))[0]:
            n=N[i]*(.006 if w[i]>0 else -.006)
            for p in P[i]:
                if B.ray_cast(Vector(p+n),v)[0] is None: ok[i]=True; break
    return ok
def packen(V,F,S,N,mats,B): # jede Kastenseite ein Rechteck, runde Teile aus Blickrichtung; liefert Ecken je Fläche
    inseln=[]
    o=np.argsort(S,kind='stable'); g=np.split(o,np.nonzero(np.diff(S[o]))[0]+1)
    for ids in g:
        f=F[ids]; kasten=len(np.unique(f))==4*len(ids) and len(ids)<=6
        for q in ([[i] for i in ids] if kasten else [ids]):
            q=np.asarray(q)
            if kasten: p=V[F[q[0]]]; u=p[1]-p[0]; u/=max(np.linalg.norm(u),1e-9); w=np.cross(N[q[0]],u)
            else: r=N[q].mean(0); r/=max(np.linalg.norm(r),1e-9); u=np.cross([0,0,1],r); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.05 else np.array([1.,0,0]); w=np.cross(r,u)
            p=V[F[q]].reshape(-1,3); a=np.c_[p@u,p@w]; a-=a.min(0); gr=a.max(0)
            if gr[1]>gr[0]: a=a[:,::-1]; gr=gr[::-1]
            inseln.append((gr,q,a))
    G=np.array([i[0] for i in inseln]); R=np.argsort(-G[:,1]); rand=3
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
g_=Kit(); gelaende(g_,D['H'],FB,x0-6,x1+6,y0-4,y1+6,.16); gv,gf,_=g_.p['boden'][0]; pf=lambda x,y:D['weg'](x,y)&(np.hypot(D['H'](x+.3,y)-D['H'](x-.3,y),D['H'](x,y+.3)-D['H'](x,y-.3))<.2); pflaster(g_,D['H'],pf,-10,10,-9,18,.58,D['stein'],.1); gras(g_,D['H'],lambda x,y:~D['weg'](x,y),x0-1,x1+1,y0-1,y1+2,90000,.2)
alle=(np.concatenate([A[0],gv]),np.concatenate([A[1],gf+len(A[0])])); ok=sichtbar(V,F,N,alle,False); sag('sichtbar',int(ok.sum())); V2,F2,C2,M2,S2,N2=V,F[ok],C,M[ok],S[ok],N[ok]
B=int(3072*AN); UV=packen(V2,F2,S2,N2,M2,B); ob=netz('koerper',V2,F2,C2,M2,UV)
# der Rest bleibt für Schatten und Licht stehen, ist aber selbst nicht zu sehen
rest=netz('rest',V,F[~ok],C,M[~ok]); l=sammeln(k,[m for m in k.p if m in WEICH]); ln=normalen(l[0],l[1]); lo=sichtbar(l[0],l[1],ln,alle,True); u,inv=np.unique(l[1][lo],return_inverse=True); lv,lf,lm=l[0][u],inv.reshape(-1,4),l[3][lo]; laub=netz('laub',lv,lf,l[2][u],lm); sag('Laub',len(lf)); g_.licht=k.licht; vor=set(bpy.data.objects); bauen(g_,sc); bo=[o for o in set(bpy.data.objects)-vor if o.type=='MESH']
d,e,c=D['sonne']; L=bpy.data.lights.new('s','SUN'); L.energy=e; L.color=c; L.angle=.05; q=bpy.data.objects.new('s',L); q.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes['Background']; n.inputs[0].default_value=(*D['himmel'][0],1); n.inputs[1].default_value=D['himmel'][1]
sc.render.engine='CYCLES'
if os.environ.get('RT_GPU'):
    import addon_utils; addon_utils.enable('cycles'); p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=os.environ['RT_GPU']; p.get_devices()
    for d in p.devices: d.use=d.type==os.environ['RT_GPU']
    sc.cycles.device='GPU'
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=SP; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transparent_max_bounces=8; cy.sample_clamp_indirect=4; cy.use_denoising=False
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; m=np.array([(x0+x1)/2,(y0+y1)/2,1.]); cam.location=Vector(m+BL*60); cam.rotation_euler=Vector(-BL).to_track_quat('-Z','Y').to_euler(); cam.data.type='ORTHO'; cam.data.clip_end=200
# ---- Boden fotografieren: Körper werfen Schatten, verdecken aber nichts
BX=x1-x0; BY=(y1-y0)*math.sin(PHI)+3.5*math.cos(PHI); cam.data.sensor_fit='HORIZONTAL'; cam.data.ortho_scale=BX; RX=int(2600*AN); RY=int(RX*BY/BX); cam.location=Vector(m+BL*60); sc.render.resolution_x=RX; sc.render.resolution_y=RY; im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'
for o in(ob,rest,laub): o.visible_camera=False
cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; sc.render.filepath=O+'b.exr'; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(O+'b.exr'); i.colorspace_settings.name='Non-Color'; a=np.empty(RX*RY*4,'f4'); i.pixels.foreach_get(a); os.remove(O+'b.exr'); bild(a.reshape(RY,RX,4)[::-1,:,:3],'boden.webp'); sag('Boden',RX,RY)
st=.33; X,Y=np.meshgrid(np.arange(x0,x1+st,st),np.arange(y0,y1+st,st),indexing='ij'); x,y=X.ravel().clip(x0,x1),Y.ravel().clip(y0,y1); G=np.c_[x,y,D['H'](x,y)+.05]; uv=np.c_[(x-x0)/BX,((G-m)@AUF)/BY+.5]; n,mm=X.shape; g=np.arange(n*mm).reshape(n,mm); q=np.c_[g[:-1,:-1].ravel(),g[1:,:-1].ravel(),g[1:,1:].ravel(),g[:-1,1:].ravel()]; schreib('boden.bin',[spiel(G),uv.astype('f4')],ecken(q))
# ---- Körper backen
for o in(ob,rest,laub): o.visible_camera=True
cam.location=Vector(m+BL*40); cam.data.type='PERSP'; cy.use_denoising=False; im_=bpy.data.images.new('T',B,B,float_buffer=True); im_.colorspace_settings.name='Non-Color'
for mt in ob.data.materials: t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im_; mt.node_tree.nodes.active=t
def waehl(o): [q.select_set(False) for q in bpy.data.objects]; o.select_set(True); bpy.context.view_layer.objects.active=o
waehl(ob); bk=sc.render.bake; bk.margin=3; bk.use_clear=True; bk.view_from='ACTIVE_CAMERA'; bpy.ops.object.bake(type='COMBINED'); a=np.empty(B*B*4,'f4'); im_.pixels.foreach_get(a); bild(a.reshape(B,B,4)[::-1,:,:3],'koerper.webp'); sag('Körper',B)
waehl(laub); at=laub.data.color_attributes.new('B','FLOAT_COLOR','POINT'); laub.data.color_attributes.active_color=at; bpy.ops.object.bake(type='COMBINED',target='VERTEX_COLORS'); a=np.empty(len(lv)*4,'f4'); at.data.foreach_get('color',a); a=(srgb((a.reshape(-1,4)[:,:3]/SKAL).clip(0,1))*255).astype('u1'); schwank=np.isin(lm,('laub','gras')); w=np.zeros(len(lv),'u1'); w[np.unique(lf[schwank])]=255; schreib('laub.bin',[spiel(lv),np.c_[a,w]],ecken(lf)); sag('Laub gebacken')
t=F2[:,2]==F2[:,3]; E=F2.reshape(-1); pos=V2[E]; uv=UV.reshape(-1,2); idx=np.arange(len(E)).reshape(-1,4); tr=np.r_[idx[:,[0,1,2]],idx[~t][:,[0,2,3]]]; R=np.c_[np.round(pos,3),np.round(uv,5)]; u,iv=np.unique(R,axis=0,return_inverse=True); schreib('netz.bin',[spiel(u[:,:3]),u[:,3:].astype('f4')],iv.ravel()[tr]); P['gl']=[[round(float(v),2) for v in(p[0],p[2],-p[1])] for p,*_ in k.licht]; json.dump(P,open(O+'plan.json','w')); sag('fertig, Ecken',len(u),'Dreiecke',len(tr))
