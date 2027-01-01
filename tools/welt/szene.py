# szene.py <name> <Breite> <Höhe> <Proben> : baut eine Welt aus kit.py, stellt echte Helden hinein, rechnet und gradet. Ausgabe out/<name>_<B>x<H>.png
import sys,os,math,time,json,importlib,numpy as np,bpy; sys.path[:0]=['.','../form']; from mathutils import Vector
from scipy.ndimage import gaussian_filter as gf, zoom
name,W,H,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T0=time.time(); O=os.environ['RT_MODELLE']+'/out/' if os.environ.get('RT_MODELLE') else '/tmp/claude-0/s/192687091805/scratchpad/welt/out/'; os.makedirs(O,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
import kit as K; from kit import *
# ---- Helden: die Figuren aus dem Spiel über aktion.py stellen
q=open('../form/aktion.py',encoding='utf-8').read().replace("'src/fig/'","'src/fig/'"); q=q[:q.index("for i in sys.argv[1].split(',')")]; a=q.index("    G=np.c_[V[:,0]"); q=q[:a]+"    return V\n"; q=q.replace("bpy.ops.wm.read_factory_settings(use_empty=True);","").replace("sys.path.insert(0,'.')","pass").replace("W_=int(sys.argv[2]); SP=int(sys.argv[3]); SK=sys.argv[4:] or ['0']; os.makedirs('bild',exist_ok=True)","pass")
A={}; exec(compile(q,'aktion','exec'),A)
def held(id,pos,dreh=0,g=1.,fein=False,po=None,sk='0'):
    os.environ.pop('GROB',None)
    if (not fein or os.environ.get("VOR")) and id!='archer': os.environ['GROB']='1'
    if po is not None: A['POSEN'][id]=po
    elif id not in A['POSEN']: A['POSEN'][id]={}
    vor=set(bpy.data.objects); V=A['bild'](id,sk); e=bpy.data.objects.new('h_'+id,None); sc.collection.objects.link(e)
    for o in set(bpy.data.objects)-vor-{e}: o.parent=e
    e.location=Vector(pos)-Vector((0,0,float(V[:,1].min())*g)); e.rotation_euler=(0,0,dreh); e.scale=(g,)*3; return e
def sonne(d,e,c,w=.03): L=bpy.data.lights.new('s','SUN'); L.energy=e; L.color=c; L.angle=w; o=bpy.data.objects.new('s',L); o.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def flaeche(p,z,e,c,g): L=bpy.data.lights.new('a','AREA'); L.energy=e; L.color=c; L.size=g; o=bpy.data.objects.new('a',L); o.location=p; o.rotation_euler=(Vector(z)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def kamera(p,z,fov,sx=0,sy=0): c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; c.location=p; c.rotation_euler=(Vector(z)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.data.sensor_fit='VERTICAL'; c.data.angle=math.radians(fov); c.data.shift_x=sx; c.data.shift_y=sy; c.data.clip_end=400
def welt(c,e): w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=e
def fbm(h,w,s,sd):
    r=np.random.default_rng(sd); o=np.zeros((h,w)); a=1.
    for i in range(6): f=max(2,int(s*2**i)); g=r.random((f+3,int(f*w/h*.45)+4)); z_=zoom(g,(h/(g.shape[0]-3)*1.0,w/(g.shape[1]-3)),order=3)[:h,:w]; o[:z_.shape[0],:z_.shape[1]]+=a*(z_-.5); a*=.52
    return o
def gpu(): # Grafikkarte nehmen, wenn es eine gibt (RT_GPU=1)
    if not os.environ.get('RT_GPU'): return
    import addon_utils; addon_utils.enable('cycles'); p=bpy.context.preferences.addons['cycles'].preferences; T=os.environ['RT_GPU']; p.compute_device_type=T; p.get_devices()
    for d in p.devices: d.use=d.type==T
    assert any(d.use for d in p.devices),'keine Karte für '+T; sc.cycles.device='GPU'; sc.cycles.denoiser='OPENIMAGEDENOISE'
def rechne(P):
    sc.render.engine='CYCLES'; gpu(); cy=sc.cycles; cy.samples=SP; cy.use_denoising=True; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=6; cy.adaptive_threshold=.03; sc.render.film_transparent=True; sc.render.resolution_x=W; sc.render.resolution_y=H; im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'; sc.view_settings.view_transform='Raw' if 0 else 'Standard'
    def lauf(f): sc.render.filepath=O+f; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(O+f); i.colorspace_settings.name='Non-Color'; a=np.empty(W*H*4,'f4'); i.pixels.foreach_get(a); os.remove(O+f); return a.reshape(H,W,4)[::-1]
    print('bereit',round(time.time()-T0),'s',flush=True); B=lauf(name+'_b.exr'); m=bpy.data.materials.new('z'); N=m.node_tree.nodes; e=N.new('ShaderNodeEmission'); cd=N.new('ShaderNodeCameraData'); m.node_tree.links.new(cd.outputs['View Distance'],e.inputs[0]); m.node_tree.links.new(e.outputs[0],N['Material Output'].inputs[0]); bpy.context.view_layer.material_override=m; cy.samples=4; cy.use_denoising=False; Z=lauf(name+'_z.exr'); np.savez_compressed(O+f'{name}_{W}x{H}.npz',B=B.astype('f2'),Z=Z[...,0].astype('f2')); grade(B,Z[...,0],P)
def neutral(c):
    x=c.min(-1,keepdims=True); o=np.where(x<.08,x-6.25*x*x,.04); c=c-o; p=c.max(-1,keepdims=True); s=.76; d=1-s; n=1-d*d/(p+d-s); g=1-1/(.15*(p-n)+1); r=c*n/np.maximum(p,1e-6); r=r*(1-g)+n*g; return np.where(p<s,c,r)
def himmel(P,h,w):
    y,x=np.mgrid[0:h,0:w]; y=y/h; x=x/w; hx=lambda c:hexc(c) if isinstance(c,str) else np.array(c); st=P['himmel']; ys=np.linspace(0,P.get('horizont',.62),len(st)); S=np.stack([np.interp(y.ravel(),ys,[hx(c)[i] for c in st]) for i in range(3)],-1).reshape(h,w,3)
    sx,sy,sg,scol=P.get('sonne',(.5,.3,0,'#ffffff')); r=np.hypot((x-sx)*w/h,y-sy); f=fbm(h,w,P.get('wg',2.2),P.get('ws',3))
    if P.get('sterne'): q=np.random.default_rng(5).random((h,w)); s=(q>1-P['sterne']/1000)*np.random.default_rng(6).random((h,w))**2; S+=gf(s,max(.6,h/1500))[...,None]*9*(1-np.clip(y/.6,0,1))[...,None]
    cl=np.clip((f+P.get('wm',.0))*3.0,0,1)*P.get('wa',.7); lit=np.clip(.5+(f-np.roll(f,int(h*.02),0))*3.2,0,1)[...,None]; S=S*(1-cl[...,None])+cl[...,None]*(hx(P.get('wd','#8a7ab0'))*(1-lit)+hx(P.get('wh','#ffffff'))*lit)
    S+=hx(scol)*(sg*np.exp(-(r/.16)**1.0)*1.0)[...,None]
    if P.get('mond'): mx,my,mr=P['mond']; d=np.hypot((x-mx)*w/h,y-my)/mr; k=np.clip((1-d)*mr*h/1.5,0,1)[...,None]; S=S*(1-k)+k*np.array([1.5,1.42,1.9])*(.82+.22*f[...,None]); S+=np.exp(-np.maximum(d-1,0)*1.5)[...,None]*np.array([.30,.22,.55])*.6
    return S,r
def dunst(B,Z,P,r): # vormultiplizierte Farbe einer Ebene samt Dunst
    hx=lambda c:hexc(c) if isinstance(c,str) else np.array(c); a=B[...,3:].clip(0,1); d0,d1,ds=P.get('dunst',(20,90,.6)); sg,scol=P.get('sonne',(.5,.3,0,'#ffffff'))[2:]
    t=(np.clip((Z/np.maximum(a[...,0],.05)-d0)/(d1-d0),0,1)**.8*ds)[...,None]; F=hx(P['dunstf']); F=F+hx(scol)*(np.exp(-r/.35)*P.get('dsonne',.5)*(sg>0))[...,None]; return B[...,:3]*(1-t)+F*t*a,a
def feld(C,S,a,P): # Lichthof und Strahlen des ganzen Bildes
    h,w=a.shape[:2]; hx=lambda c:hexc(c) if isinstance(c,str) else np.array(c); sx,sy,sg,scol=P.get('sonne',(.5,.3,0,'#ffffff')); hell=np.maximum(C*P.get('ex',1.)-P.get('bs',1.0),0); o=sum(gf(hell,(h*s,h*s,0))*g for s,g in((.004,.5),(.014,.35),(.045,.35)))*P.get('bloom',.6)
    if sg and P.get('strahlen',0):
        from scipy.ndimage import map_coordinates as mc
        L=np.maximum((S*(1-a)).mean(-1)-P.get('sts',.6),0); R=L*0; yy,xx=np.mgrid[0:h,0:w]
        for i in range(28): k=1-i*.028; R+=mc(L,[sy*h+(yy-sy*h)*k,sx*w+(xx-sx*w)*k],order=1,mode='nearest')*(.94**i)
        o=o+(R/16*P['strahlen'])[...,None]*hx(scol)
    return o
def ton(C,P):
    h,w=C.shape[:2]; y,x=np.mgrid[0:h,0:w]; y=y/h; x=x/w
    C=neutral(np.maximum(C,0)).clip(0,1); C=np.where(C<.0031308,C*12.92,1.055*C**(1/2.4)-.055); l=C.mean(-1,keepdims=True); C=l+(C-l)*P.get('sat',1.12); k=P.get('kontrast',.12); C=C+k*(C-.5)*(1-np.abs(2*C-1))*2; lo,hi=hexc(P.get('tief','#2a1a5a')),hexc(P.get('hell','#ffe0a8')); C=C+(1-l)**3*lo*P.get('split',.10)+l**2*(hi-hi.mean())*P.get('split',.10); v=1-P.get('vig',.28)*np.clip(np.hypot((x-.5)*1.0,(y-.5)*1.0)/.72,0,1)**2.6; C=C*v[...,None]
    return (C.clip(0,1)*255).astype('u1')
def grade(B,Z,P):
    S,r=himmel(P,*Z.shape); C,a=dunst(B,Z,P,r); C=C+S*(1-a); from PIL import Image; Image.fromarray(ton(C*P.get('ex',1.)+feld(C,S,a,P),P)).save(O+f'{name}_{W}x{H}.png'); print('fertig',name,round(time.time()-T0),'s',flush=True)
# ---- Der große Turm: jede Etage eine eigene Welt
def weltenturm(k,at,g=1.):
    t=Kit(); R=6.2; z=0; i=0; tint=['#8f86a8','#9a8fa0','#8f9ab8','#7a6a78','#b0a8c0']
    while z<46:
        r=R*(1-.0085*z)+.9*max(0,1-z/5)**2; e=.85; n=int(2*pi*r/1.35)
        for j in range(n): 
            if U(0,1)<.02 and z>3: continue
            a=(j+(i%2)*.5)/n*2*pi; 
            if math.sin(a)>.35: continue
            t.box((r*math.cos(a),r*math.sin(a),z+e/2),(.7,2*pi*r/n*.975,e*.965),'stein',rot(0,0,a),.14,hexc(tint[min(4,int(z/10))])*U(.72,1.2))
        z+=e;i+=1
    t.dreh((0,0,0),[(R*.97,0),(R*.97*.62,46)],'stein',32,tint=hexc('#3a3450'))
    def rand(z,ro,c,kl=.9): # Sims mit Felsen darunter
        r=R*(1-.0085*z); n=int(2*pi*ro/1.1)
        for j in range(n):
            a=j/n*2*pi
            if math.sin(a)>.5: continue
            t.fels((math.cos(a)*(ro-.6),math.sin(a)*(ro-.6),z-.9),(1.1,1.1,1.3),hexc(c)*U(.75,1.15)); t.fels((math.cos(a)*(ro-1.5),math.sin(a)*(ro-1.5),z-2.2),(1.0,1.0,1.3),hexc(c)*U(.6,.9))
    def boden(z,ro,mat,c): t.dreh((0,0,z),[(0,.1),(ro*.8,.1),(ro-.2,0),(ro,-.35),(ro-.5,-.9)],mat,48,tint=c,wob=.12)
    P=lambda a,r,z:(math.cos(a)*r,math.sin(a)*r,z)
    # Etage 1: Dorf
    rand(11,10.2,'#8a7f94'); boden(11,10.2,'boden',hexc('#6fae3c'))
    for a,c,l in((-2.75,'#c8452e',1),(-2.05,'#3f7fb0',2),(-1.05,'#c8452e',2),(-.35,'#7a4ab0',1)): t.nimm(haus(2.6,2.3,l,c),rot(0,0,a+pi/2),P(a,7.9,11.05),.95)
    for a in(-2.4,-1.45,-.7,-.05,3.1): t.nimm(baum(2.4,1.1,dicht=420),None,P(a,9.0,11.0))
    # Etage 2: Eis
    rand(21.5,8.8,'#8fb0d8'); boden(21.5,8.8,'schnee',np.array([.82,.90,1.0]))
    for a in(-2.9,-2.5,-2.1,-.9,-.5,-.1): t.nimm(tanne(U(2.6,4),1.1,('#1f5a6a','#5fb0b0'),True),None,P(a,7.5,21.5))
    for a in(-1.7,-1.4,-1.25): t.kugel(P(a,7.5,22.3),(.45,.45,U(1.2,2.2)),'kristall',3,rot(U(-.3,.3),U(-.3,.3),0),hexc('#6fd8ff')*.5,0,1,10)
    for j in range(40): a=U(-3.1,0); l=U(.5,1.7); t.dreh(P(a,8.6,21.2-l),[(.01,0),(.1,l*.5),(.2,l)],'kristall',7,tint=hexc('#9fe4ff')*.35)
    # Etage 3: Lava
    rand(31,7.8,'#4a3a42'); boden(31,7.8,'fels',hexc('#4a3a42'))
    for a in(-2.6,-1.75,-1.35,-.4): t.rohr([P(a,6.9,31.15),P(a,7.9,31.0),P(a+.01,8.05,29.8),P(a,8.0,U(25,27.5))],[.35,.4,.34,.1],'lava',9)
    for a in(-2.9,-2.2,-1.55,-.9,-.1): t.fels(P(a,6.9,32),(.8,.8,U(1.5,2.6)),hexc('#4a3a42'))
    # Etage 4: Wolken, Krone mit Portal
    rand(40.5,7.0,'#b0a8d0'); boden(40.5,7.0,'boden',hexc('#8a7ad0'))
    for a in np.linspace(-3.1,0,6): t.nimm(rundturm(.8,2.6,'#6a4ad0',2.4,'#c8c0e0',1,0),rot(0,0,a+pi/2),P(a,5.9,40.5))
    t.kugel((0,0,52.5),(1.7,1.7,3.4),'kristall',3,rot(.1,.1,.3),hexc('#a04aff'),0,1,12)
    for j in range(7): a=j/7*2*pi; t.rohr([P(a,4.3,45.5),P(a,4.6,48),P(a,3.4,50.5),P(a,2.6,51.5)],[.5,.42,.3,.08],'stein',9,hexc('#8a80b0')); t.kugel(P(a+.4,3.6,U(50,56)),(.35,.35,.7),'kristall',2,rot(U(-1,1),U(-1,1),0),hexc('#c86aff')*.8,0,1,8)
    # leuchtende Fenster, Runenbänder, Tor
    for z_,m in((5.5,'rune'),(16.5,'rune'),(27,'runev'),(36.5,'runev')):
        r=R*(1-.0085*z_)+.36; n=int(2*pi*r/1.5)
        for j in range(n): a=j/n*2*pi; M=rot(0,0,a+pi/2); q=np.array(P(a,r,z_)); t.box(q,(.12,.08,.9),m,M@rot(0,U(-.5,.5),0),.02,wob=0); t.box(q+M@np.array([.2,0,U(-.2,.3)]),(.5,.08,.12),m,M@rot(0,U(-.8,.8),0),.02,wob=0)
    for z_ in(8.3,14.3,18.6,25,28.9,34,37.9,44): 
        for a in(-2.4,-1.75,-1.2,-.6): a+=U(-.15,.15); r=R*(1-.0085*z_)+.42; fenster(t,np.array(P(a,r,z_)),rot(0,0,a+pi/2),.9,1.3,None,False)
    M=np.eye(3); bogen(t,np.array([0,-R-1.35,0.]),M,3.2,2.6,.7,'stein','#a89fc0',13); bogen(t,np.array([0,-R-1.75,0.]),M,4.6,2.6,.5,'stein','#8a80a0',15); portal(t,np.array([0,-R-1.25,2.1]),2.35); t.licht.append((np.array([0,-R-2.8,2.5]),70,(.62,.3,1),1.))
    k.nimm(t,None,at,g)
def wolke(k,p,g):
    for i in range(9): k.kugel(np.array(p)+[U(-1.6,1.6)*g,U(-.5,.5)*g,U(-.15,.35)*g],(U(.5,.95)*g,U(.45,.8)*g,U(.35,.6)*g),'wolke',4,None,None,.10,3)
from orte import ORTE
stoffe(); P=ORTE[name](globals())
if os.environ.get('EBENEN'): import ebenen; ebenen.los(globals(),P)
else: rechne(P)
