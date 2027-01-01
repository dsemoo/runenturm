# logo.py <Breite> <Proben> : Schriftzug RUNE TOWER als Relief aus Abstandsfeldern, gerechnet in Cycles. Ausgabe logo.png (freigestellt)
import sys,os,math,numpy as np,bpy; from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf, binary_fill_holes as voll, label
HIER=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HIER+'/../welt',os.environ.get('KIT',HIER)]
BR,SP=int(sys.argv[1]),int(sys.argv[2]); W,H,Q=2600,1560,2; E=420.
hx=lambda c:(lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4))(np.array([int(c[i:i+2],16) for i in(1,3,5)])/255.)
def buchstabe(z,cx,cy,h,br,dr): # Mitte, Höhe, Breitenfaktor, Drehung
    f=ImageFont.truetype(HIER+'/skranji.ttf',900); b=f.getbbox(z); i=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40)); ImageDraw.Draw(i).text((20-b[0],20-b[1]),z,font=f,fill=255)
    s=h*Q/(b[3]-b[1]); i=i.resize((int(i.width*s*br),int(i.height*s)),Image.LANCZOS).rotate(dr,Image.BICUBIC,expand=True); o=Image.new('L',(W*Q,H*Q)); o.paste(i,(int(cx*Q-i.width/2),int(cy*Q-i.height/2))); m=np.array(o)>127; return m if z in 'RO' else voll(m) # Skranji hat im W ein winziges Loch
def feld(m): d=(edt(m)-edt(~m))/Q; return gf(d,Q*.9)[Q//2::Q,Q//2::Q] # innen positiv, in Punkten
def reihe(zeilen,mitte,luft): # Buchstaben dicht, aber immer mit gleichem Abstand setzen
    M=[buchstabe(z,W/2,cy,h,br,d) for z,cy,h,br,d in zeilen]; P=[]; x=0
    for i,m in enumerate(M):
        da=m.any(1); li=np.where(da,m.argmax(1),10**6); re=np.where(da,W*Q-1-m[:,::-1].argmax(1),-10**6)
        if i: n=luft*Q; breit=lambda v,f:f(np.stack([np.roll(v,k) for k in range(-n,n+1,6)]),0); x=int((breit(vor,np.max)-breit(li,np.min))[da|vda].max())+n+4
        else: x=-int(li.min())
        P.append(x); vor=re+x; vda=da
    lo=min(int(np.where(m.any(0))[0].min())+p for m,p in zip(M,P)); hi=max(int(np.where(m.any(0))[0].max())+p for m,p in zip(M,P)); v=int(mitte*Q-(lo+hi)/2); print(zeilen[0][0],'Breite',(hi-lo)//Q); return [np.roll(m,p+v,1) for m,p in zip(M,P)]
MR=reihe([('R',520,400,.94,6),('U',474,400,.94,2),('N',474,400,.92,-2),('E',520,400,.94,-6)],W/2,20)
MT=reihe([('T',985,600,.84,3.5),('O',1011,520,.86,0),('W',1031,520,.80,0),('E',1011,520,.84,0),('R',985,600,.80,-3.5)],W/2,22); print('Buchstaben',flush=True); r=np.logical_or.reduce(MR); t=np.logical_or.reduce(MT); loch=voll(MT[1])&~MT[1]
dr,dt,dl,dp=feld(r),feld(t),feld(loch),feld(voll(edt(~(r|t))<46*Q)); dr=np.maximum(dr,-60)
yy,xx=np.mgrid[0:H,0:W].astype(float); sm=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); mix=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
rund=lambda d,b:np.sqrt(np.clip(1-(1-np.clip(d/b,0,1))**2,0,1))
def profil(d): return 78*rund(d,13)-20*sm(d,23,30)+15*sm(d,36,50) # Kante, Fuge, gewölbte Fläche
hp=70*rund(dp,16)-22*sm(dp,20,27); hT=np.where(dt>0,64+profil(dt)+12,0); hR=np.where(dr>0,50+profil(dr),0)
# TOWER liegt vor RUNE: kleiner Schattenrand, wo sich beide treffen
frei=edt(~t)[::Q,::Q]/Q; hR=np.where(frei<15,np.minimum(hR,58),hR); h=np.maximum(np.maximum(hp,hT),hR); h=np.where(dl>0,40-26*rund(dl,30),h)
verl=lambda o,u,a,b:mix(np.broadcast_to(hx(o),(H,W,3)),np.broadcast_to(hx(u),(H,W,3)),sm(yy,a,b)); C=np.empty((H,W,3)); G=np.zeros((H,W,3)); Me=np.zeros((H,W)); Ro=np.full((H,W),.45)
C[:]=verl('#3a2a86','#1c1250',200,1300); gold=verl('#ffe27a','#f09a1a',650,1330); rand=(dp>3)&(dp<22); C[rand]=verl('#ffd968','#c9741a',250,1350)[rand]; Me[rand]=.75; Ro[rand]=.26
ist=hT>=h-.5; ist&=dt>0; C[ist]=verl('#ffdf4a','#ff8a12',740,1290)[ist]; Me[ist]=.22; Ro[ist]=.38; k=ist&(dt<25); C[k]=verl('#fff0a8','#ffb52e',740,1290)[k]; Me[k]=.55; f=ist&(dt>25)&(dt<37); C[f]=hx('#b8480a')
isr=(hR>=h-.5)&(dr>0)&~ist; C[isr]=verl('#ffffff','#bcd2fa',230,690)[isr]; Me[isr]=.18; Ro[isr]=.36; k=isr&(dr<25); C[k]=verl('#ffffff','#8fb0ea',230,690)[k]; Me[k]=.5
f=isr&(frei>18); glut=np.exp(-((dr-30.5)/3.8)**2); G+=np.where(f,glut,0)[...,None]*hx('#16d8ff')*1.6; C=np.where((f&(dr>25)&(dr<36))[...,None],hx('#1387c8'),C)
# Portal im O
lx,ly=np.nonzero(dl>0); cy,cx=lx.mean(),ly.mean(); rr=np.hypot((xx-cx)*1.25,yy-cy); an=np.arctan2(yy-cy,(xx-cx)*1.25); sp=.5+.5*np.sin(an*3+rr*.11); q=dl>0; G[q]=(mix(np.broadcast_to(hx('#5a14d8'),(H,W,3)),np.broadcast_to(hx('#ff9cff'),(H,W,3)),sp**2*np.exp(-rr/120))*(1.0+1.6*np.exp(-rr/38))[...,None])[q]; C[q]=hx('#2a0a6a')
print('Relief',flush=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
m=h>.5; ix=np.full((H,W),-1); ix[m]=np.arange(m.sum()); V=np.c_[(xx[m]-W/2)/E,-h[m]/E,(H/2-yy[m])/E]; a,b,c,d=ix[:-1,:-1],ix[:-1,1:],ix[1:,1:],ix[1:,:-1]; k=(a>=0)&(b>=0)&(c>=0)&(d>=0); F=np.c_[a[k],d[k],c[k],b[k]]
me=bpy.data.meshes.new('l'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f4').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype('i4').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4')); me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
for n,A in(('C',C),('G',G),('P',np.dstack([Me,Ro,Me*0]))): me.color_attributes.new(n,'FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[A[m],np.ones(m.sum())].astype('f4').ravel())
o=bpy.data.objects.new('l',me); sc.collection.objects.link(o); M=bpy.data.materials.new('l'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links.new; B=next(n for n in N if n.type=='BSDF_PRINCIPLED'); vc=lambda n:(lambda x:(setattr(x,'layer_name',n),x.outputs[0])[1])(N.new('ShaderNodeVertexColor'))
L(vc('C'),B.inputs['Base Color']); L(vc('G'),B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=1; s=N.new('ShaderNodeSeparateColor'); L(vc('P'),s.inputs[0]); L(s.outputs[0],B.inputs['Metallic']); L(s.outputs[1],B.inputs['Roughness']); B.inputs['Coat Weight'].default_value=.25; B.inputs['Coat Roughness'].default_value=.2; me.materials.append(M)
# Krone des Turms: Kristall zwischen steinernen Hörnern
import kit as K; K.stoffe(); k_=K.Kit(); K.seed(3); z0=(H/2-215)/E; x0=0
zack=lambda p,r,l,c,d:k_.nimm((lambda q:(q.dreh((0,0,0),[(r*.72,0),(r,l*.62),(r*.5,l*.86),(.004,l)],'kristall',6,tint=c),q)[1])(K.Kit()),K.rot(0,d,0),p); zack((0,.12,z0-.35),.25,1.28,hx('#b03cff')*1.1,0); zack((-.16,.0,z0-.3),.13,.72,hx('#d06aff')*1.1,-.16); zack((.17,.02,z0-.3),.12,.62,hx('#8a3cff')*1.2,.2)
for s_ in(-1,1):
    k_.rohr([(s_*.95,.12,z0-.30),(s_*.86,.10,z0+.12),(s_*.66,.08,z0+.42),(s_*.36,.05,z0+.62)],[.19,.16,.10,.012],'gold',16,hx('#ffbe32')); zack((s_*.36,.04,z0-.3),.10,.66,hx('#18c8ff')*.9,s_*.3)
K.bauen(k_,sc)
def fl(p,e,c,g): L_=bpy.data.lights.new('a','AREA'); L_.energy=e; L_.color=c; L_.size=g; q=bpy.data.objects.new('a',L_); q.location=p; q.rotation_euler=(Vector((0,0,0))-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
fl((-1.4,-3.6,7.5),900,(1,.95,.86),3); fl((4.5,-5,1),120,(.85,.87,1),3); fl((-4.5,-5,1),120,(1,.93,.85),3); fl((0,-3.5,-4.5),110,(1,.55,.85),3)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.74,.71,.82,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
c=bpy.data.cameras.new('c'); q=bpy.data.objects.new('c',c); sc.collection.objects.link(q); sc.camera=q; q.location=(0,-13,-.9); q.rotation_euler=(Vector((0,0,.0))-q.location).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='HORIZONTAL'; c.angle=2*math.atan(W/E/2*1.03/13); c.shift_y=.03
sc.render.engine='CYCLES'; cy_=sc.cycles; cy_.samples=SP; cy_.use_denoising=True; cy_.max_bounces=4; cy_.sample_clamp_indirect=5; cy_.adaptive_threshold=.02; sc.render.film_transparent=True; sc.render.resolution_x=BR; sc.render.resolution_y=int(BR*.74); im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'
out=os.environ.get('AUS',HIER)+'/'; sc.render.filepath=out+'l.exr'; print('rechnet',flush=True); bpy.ops.render.render(write_still=True); i=bpy.data.images.load(out+'l.exr'); i.colorspace_settings.name='Non-Color'; w_,h_=i.size; A=np.empty(w_*h_*4,'f4'); i.pixels.foreach_get(A); os.remove(out+'l.exr'); A=A.reshape(h_,w_,4)[::-1]; al=A[...,3:].clip(0,1); X=A[...,:3]/np.maximum(al,1e-3)
hell=np.maximum(X*al-1,0); X=X+sum(gf(hell,(w_*s,w_*s,0))*g for s,g in((.004,.5),(.014,.4))); p=X.max(-1,keepdims=True); n=1-.24**2/np.maximum(p+.24-.76,.24); X=np.where(p<.76,X,X*n/np.maximum(p,1e-6)*.92+n*.08); X=X.clip(0,1); X=np.where(X<.0031308,X*12.92,1.055*X**(1/2.4)-.055); l=X.mean(-1,keepdims=True); X=(l+(X-l)*1.14).clip(0,1); X=(X+.16*(X-.5)*(1-np.abs(2*X-1))*2).clip(0,1)
I=Image.fromarray((np.dstack([X,al])*255+.5).astype('u1')); I.crop(I.getchannel('A').point(lambda v:255*(v>3)).getbbox()).save(out+'logo.png'); print('fertig',flush=True)
