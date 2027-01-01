# schnelle Vorschau: python schau.py <figur> <aus.png> [grob] [ansicht…]
import sys,time,importlib,numpy as np,bpy,math; sys.path.insert(0,'.'); from mathutils import Vector
t0=time.time(); fg=importlib.import_module(sys.argv[1]); out=sys.argv[2]; q=float(sys.argv[3]); views=sys.argv[4:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def nrm(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); o=np.zeros_like(v); [np.add.at(o,f[:,i],n) for i in range(3)]; return o/(np.linalg.norm(o,axis=1,keepdims=True)+1e-9)
lin=lambda c:np.where(c<=.04045,c/12.92,((np.clip(c,0,None)+.055)/1.055)**2.4)
tot=0
for k,t in fg.S.items():
    v,f=t.mesh(q); n=nrm(v,f); c=fg.mal(k,v.astype(float),n,np.tile(fg.hexc(t.col),(len(v),1))); tot+=len(f)
    if k=='auge': c=fg.auge(v.astype(float))
    v=v-np.array([0,0,4.])*(v[:,2:3]>3) # Waffen und Hände zurück an den Körper
    me=bpy.data.meshes.new(k); me.from_pydata(np.c_[v[:,0],-v[:,2],v[:,1]].tolist(),[],f.tolist()); me.shade_smooth(); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[lin(c),np.ones(len(c))].astype('f4').ravel()); o=bpy.data.objects.new(k,me); sc.collection.objects.link(o)
    m=bpy.data.materials.new(k); B=m.node_tree.nodes['Principled BSDF']; vc=m.node_tree.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; m.node_tree.links.new(vc.outputs[0],B.inputs['Base Color']); B.inputs['Roughness'].default_value=t.rough; B.inputs['Metallic'].default_value=t.metal
    if t.glow: m.node_tree.links.new(vc.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=2
    if k=='haut': B.inputs['Subsurface Weight'].default_value=.12; B.inputs['Subsurface Radius'].default_value=(.05,.03,.04)
    me.materials.append(m)
print('Netz',tot,round(time.time()-t0,1),'s',flush=True)
def light(loc,e,c,s):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector((0,0,.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
light((2.2,-3.2,3.2),260,(1,.9,.78),1.6); light((-3,-2,1.6),70,(.7,.75,1),2.5); light((-2.2,2.8,2.6),330,(.62,.45,1),1.2); light((2.6,2.4,1.5),120,(1,.6,.4),1.2)
w=bpy.data.worlds.new('w'); sc.world=w; w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.28,.42,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.use_denoising=True; sc.render.film_transparent=False; sc.view_settings.view_transform='Khronos PBR Neutral'
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
VW=dict(geist=((1.5,-6.2,2.3),(0,0,1.42),62,700,760),geistk=((.9,-3.4,2.5),(0,0,2.1),70,700,760),geisth=((-2.6,5.6,2.6),(0,0,1.42),62,700,760),mob=((1.3,-4.4,1.55),(0,0,.80),60,620,620),mobh=((-1.6,4.1,1.7),(0,0,.80),60,620,620),mobk=((.45,-2.9,1.15),(0,0,.98),70,620,620),igel=((2.6,-6.2,3.6),(0,0,1.0),50,760,760),igelk=((.9,-4.0,1.7),(0,-.8,.95),58,760,760),vogel=((4.2,-9.5,6.2),(0,.4,1.75),44,900,760),vogelk=((1.1,-4.6,3.9),(0,-.5,2.55),54,760,760),mantak=((1.6,-5.2,3.4),(0,-.25,1.72),50,760,760),krk=((1.2,-6.4,3.6),(0,0,2.25),62,760,900),kolk=((.9,-5.2,2.6),(0,-.2,2.35),62,760,760),drache=((5.2,-10.5,4.2),(0,.3,1.75),46,900,760),drachek=((1.9,-7.4,3.2),(0,-1.7,2.5),60,760,760),dracheh=((-5.0,10.5,5.2),(0,.3,1.6),46,900,760),boss=((2.2,-7.0,2.1),(0,-.2,1.32),50,760,760),bossk=((1.0,-4.4,2.3),(0,-.3,1.95),62,760,760),bossh=((-2.6,8.2,2.6),(0,.1,1.3),50,760,760),kopfh=((.75,-3.0,1.75),(0,-.25,1.42),62,700,640),ganz=((2.2,-6.4,1.7),(0,-.3,.95),50,700,640),vorn=((1.5,-5.2,1.5),(0,-.1,.82),50,700,640),kopf=((.55,-2.6,1.45),(0,-.25,1.27),70,700,640),hinten=((-1.8,4.6,1.9),(0,0,.85),50,560,560),seite=((4.5,-1.6,1.2),(0,-.1,.85),50,560,560),hand=((2.4,-1.9,.9),(1.0,0,.62),75,560,560),spiel=((0,-4.4,5.2),(0,0,.7),50,560,560))
for n in views:
    l,a,fl,X,Y=VW[n]; cam.location=l; cam.data.lens=fl; cam.rotation_euler=(Vector(a)-Vector(l)).to_track_quat('-Z','Y').to_euler(); sc.render.resolution_x=X; sc.render.resolution_y=Y; sc.render.filepath=out.replace('.png','_'+n+'.png'); bpy.ops.render.render(write_still=True)
print('fertig',round(time.time()-t0,1),'s')
