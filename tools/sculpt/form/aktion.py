# Action-Bild fürs Menü: python aktion.py <id,id…> <Breite> <Proben> [Skin…] ; nimmt das feine Tonnetz (<id>_hi.npz), sonst die Spielfigur aus src/fig. Ausgabe bild/<id>[_skin].png, freigestellt
import sys,os,json,struct,time,math,importlib,numpy as np,bpy; sys.path.insert(0,'.'); from mathutils import Vector
from posen import P as POSEN
O='/tmp/claude-0/s/192687091805/scratchpad/sculpt/'; FIG='/home/user/runenturm/src/fig/'; W_=int(sys.argv[2]); SP=int(sys.argv[3]); SK=sys.argv[4:] or ['0']; os.makedirs('bild',exist_ok=True)
COL=dict(gnome='#f0a23a',shield='#5fb4ff',mage='#ff6a3a',knight='#4fe0ff',archer='#a77bff',brokk='#ff9f2e',nia='#ff3f9a',tilda='#6fe04a',oskar='#7fe4ff',rurik='#ffe23a',kaz='#ff5a2a',yuki='#4affd0',grimm='#9bff5a',freya='#ffd24a',zara='#c24aff',bjorn='#ff6a2a')
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])**2.2
def R(e):
    a,b,c=e; X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]); Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]); Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return X@Y@Z
def gelenke(d,po): # Hautmatrizen der Haltung
    M=[];Wd=[]
    for b in d['bones']:
        w=np.array(b['w'],float); p=b['par']; L=np.eye(4); L[:3,:3]=R(po.get(b['n'],(0,0,0))); L[:3,3]=w-(np.array(d['bones'][p]['w']) if p>=0 else 0); g=Wd[p]@L if p>=0 else L; Wd.append(g); B=np.eye(4); B[:3,3]=-w; M.append(g@B)
    return np.array(M)
def netz(name,v,f):
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.c_[v[:,0],-v[:,2],v[:,1]].astype('f4').ravel()); me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index',f.astype('i4').ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype='i4')); me.update(calc_edges=True); me.shade_smooth(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o,me
def stoff(m,art): # gemeinsame Oberfläche
    N=m.node_tree.nodes; B=N['Principled BSDF']
    if art=='haut': B.inputs['Subsurface Weight'].default_value=.16; B.inputs['Subsurface Radius'].default_value=(.06,.025,.02); B.inputs['Coat Weight'].default_value=.10; B.inputs['Coat Roughness'].default_value=.35
    if art=='auge': B.inputs['Coat Weight'].default_value=1; B.inputs['Coat Roughness'].default_value=.02
    if art in('haar','stoff'): B.inputs['Sheen Weight'].default_value=.25
    return B
def pfeil(d,M,sk): # Quill: Sehne bis zur Faust gespannt, Pfeil aufgelegt
    BN=[b['n'] for b in d['bones']]; at=lambda b,*o:(M[BN.index(b)]@np.r_[np.array(d['bones'][BN.index(b)]['w'],float)+o,1])[:3]; J=lambda q:Vector((q[0],-q[2],q[1])); bpy.data.objects.remove(bpy.data.objects['sehne'])
    def strang(P,r,c,gl=0,rr=None):
        cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
        for i,q in enumerate(P): sp.points[i].co=(*J(q),1); sp.points[i].radius=rr[i] if rr else 1
        m=bpy.data.materials.new('s'); B=stoff(m,'glatt'); k=(*hexc(c),1); B.inputs['Base Color'].default_value=k; B.inputs['Emission Color'].default_value=k; B.inputs['Emission Strength'].default_value=gl; B.inputs['Roughness'].default_value=.35; cu.materials.append(m); sc=bpy.context.scene; sc.collection.objects.link(bpy.data.objects.new('s',cu))
    h=at('off',0,0,.05); g=at('wep',.055,.02,.04); u=(g-h)/np.linalg.norm(g-h); n=h-u*.03; strang([at('wep',0,.80,-.105),n,at('wep',0,-.80,-.105)],.0085,'#f2ecff',.3); z=g+u*.22; strang([n,z],.014,'#f0dcb0'); strang([z-u*.03,z,z+u*.045,z+u*.17],.05,'#35ffe0' if sk!='1' else '#ffd24a',.8,[.35,.9,.75,.01])
def bild(id,sk):
    t0=time.time(); po=POSEN[id]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; d=json.load(open(O+id+'.json')); M=gelenke(d,po); s='' if sk=='0' else sk
    hi=O+id+'_hi.npz'
    if os.path.exists(hi) and not os.environ.get('GROB'):
        z=np.load(hi); w=z['w'].astype(float); A=np.array(d['A']).reshape(-1,4,4).transpose(0,2,1); H=lambda Q,v:np.einsum('vij,vj->vi',np.einsum('vb,bij->vij',w,Q),np.c_[v,np.ones(len(v))]); v=z['v'].astype(float); q=np.einsum('vb,bij->vij',w,A); q=np.einsum('vij,vj->vi',np.linalg.inv(q),np.c_[v,np.ones(len(v))]); V=np.einsum('vij,vj->vi',np.einsum('vb,bij->vij',w,M),q)[:,:3]
        tv=z['t']; tf=tv[z['f'][:,0]]
        for i,(k,art) in enumerate(zip(z['n'],z['s'])):
            ix=np.nonzero(tv==i)[0]; mp=np.zeros(len(V),int); mp[ix]=np.arange(len(ix)); o,me=netz(str(k),V[ix],mp[z['f'][tf==i]]); m=bpy.data.materials.new(str(k)); B=stoff(m,str(art)); N=m.node_tree.nodes; lk=m.node_tree.links.new
            for an in('C','F'): me.color_attributes.new(an,'FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[z[an+s][ix],np.ones(len(ix))].astype('f4').ravel())
            c=N.new('ShaderNodeVertexColor'); c.layer_name='C'; x=N.new('ShaderNodeVertexColor'); x.layer_name='F'; sp=N.new('ShaderNodeSeparateColor'); lk(x.outputs[0],sp.inputs[0]); lk(c.outputs[0],B.inputs['Base Color']); lk(sp.outputs[1],B.inputs['Roughness']); lk(sp.outputs[2],B.inputs['Metallic']); lk(c.outputs[0],B.inputs['Emission Color']); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.15; lk(sp.outputs[0],mu.inputs[0]); lk(mu.outputs[0],B.inputs['Emission Strength']); me.materials.append(m)
            if str(k).startswith('feuer'): mi=N.new('ShaderNodeMixShader'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=1.0; lk(c.outputs[0],em.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.3; lk(lw.outputs[1],mi.inputs[0]); lk(em.outputs[0],mi.inputs[1]); lk(tr.outputs[0],mi.inputs[2]); lk(mi.outputs[0],N['Material Output'].inputs[0])
    else:
        b=open(FIG+id+'.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); o_=4+n; nv=h['v']
        def rd(t,c): nonlocal o_; a=np.frombuffer(b,t,nv*c,o_).reshape(nv,c); o_+=a.nbytes; return a
        p=np.array(h['lo'])+rd('<u2',4)[:,:3]/65535*(np.array(h['hi'])-h['lo']); uv=rd('<u2',2)/65535; nn=rd('i1',4)[:,:3]/127.; si=rd('u1',4); sw=rd('u1',4)/255.; f=np.frombuffer(b,'<u2',h['i'],o_).reshape(-1,3).astype(int); Mv=np.einsum('vk,vkij->vij',sw/np.maximum(sw.sum(1,keepdims=True),1e-9),M[si]); V=np.einsum('vij,vj->vi',Mv,np.c_[p,np.ones(nv)])[:,:3]; nn=np.einsum('vij,vj->vi',Mv[:,:3,:3],nn); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
        for bn in po.get('ohne',()): i_=[b['n'] for b in d['bones']].index(bn); f=f[~((si==i_)&(sw>.5)).any(1)[f].any(1)]
        V[np.setdiff1d(np.arange(nv),f)]=V[f[0,0]] # unbenutzte Punkte zählen nicht für den Ausschnitt
        o,me=netz(id,V,f); ul=me.uv_layers.new(name='uv'); u=uv[f.ravel()].copy(); u[:,1]=1-u[:,1]; ul.data.foreach_set('uv',u.astype('f4').ravel()); me.normals_split_custom_set_from_vertices(np.c_[nn[:,0],-nn[:,2],nn[:,1]].tolist())
        m=bpy.data.materials.new(id); B=stoff(m,''); N=m.node_tree.nodes; lk=m.node_tree.links.new
        def bi(fn,c):
            i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(fn); i.image.colorspace_settings.name='sRGB' if c else 'Non-Color'; i.interpolation='Cubic'; return i.outputs[0]
        c=bi(FIG+f'{id}_{s}c.webp',1); lk(c,B.inputs['Base Color']); sp=N.new('ShaderNodeSeparateColor'); lk(bi(FIG+f'{id}_{s}o.webp',0),sp.inputs[0]); lk(sp.outputs[1],B.inputs['Roughness']); lk(sp.outputs[2],B.inputs['Metallic']); nm=N.new('ShaderNodeNormalMap'); lk(bi(FIG+id+'_n.webp',0),nm.inputs['Color']); lk(nm.outputs[0],B.inputs['Normal']); lk(c,B.inputs['Emission Color']); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.15; lk(sp.outputs[0],mu.inputs[0]); lk(mu.outputs[0],B.inputs['Emission Strength']); me.materials.append(m)
    if id=='archer': pfeil(d,M,sk)
    G=np.c_[V[:,0],-V[:,2],V[:,1]]; hb=[b['n'] for b in d['bones']].index('head'); kp=(M[hb]@np.r_[np.array(d['bones'][hb]['w'])+[0,.25,.05],1])[:3]; ziel=Vector((kp[0]*.6,-kp[2]*.6,kp[1]*.80))
    a,e=np.radians(po.get('cam',(0,0))); D_=po.get('nah',3.3); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.location=ziel+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*D_; cam.rotation_euler=(ziel-cam.location).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
    im=np.array(cam.matrix_world.inverted()); q=(np.c_[G,np.ones(len(G))]@im.T)[:,:3]; q=q[G[:,2]>po.get('ab',.22)]; sx,sy=q[:,0]/-q[:,2],q[:,1]/-q[:,2]; x0,x1,y0,y1=sx.min(),sx.max(),sy.min(),sy.max(); br=max(x1-x0,(y1-y0))*1.03; cam.data.sensor_width=36; cam.data.lens=36/br; cam.data.shift_x=(x0+x1)/2/br; cam.data.shift_y=(y1+br*.012-br/2)/br
    def light(l,en,c,s_): L=bpy.data.lights.new('l','AREA'); L.energy=en; L.color=c; L.size=s_; ob=bpy.data.objects.new('l',L); ob.location=Vector(l); ob.rotation_euler=(Vector((0,0,.95))-ob.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(ob)
    rc=hexc(COL[id]); rc=tuple(rc*.75+.25*rc.max()); ca,sa=math.cos(a),math.sin(a); wl=lambda x,y,z_:(x*ca-y*sa,x*sa+y*ca,z_)
    light(wl(-2.0,-3.2,3.3),300,(1,.92,.80),1.5); light(wl(3.0,-2.6,1.2),75,(.72,.76,1),2.6); light(wl(2.7,2.3,2.3),620,rc,1.1); light(wl(-2.9,2.2,1.8),420,(.55,.48,1),1.1); light(wl(0,1.5,4.2),160,(1,.95,.9),1.2)
    w=bpy.data.worlds.new('w'); sc.world=w; w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.29,.44,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    sc.render.engine='CYCLES'; sc.cycles.samples=SP; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.view_settings.view_transform='Khronos PBR Neutral'; sc.render.resolution_x=sc.render.resolution_y=W_; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath=os.path.abspath(f'bild/{id}{"_"+s if s else ""}.png'); bpy.ops.render.render(write_still=True)
    kopf=Vector((kp[0],-kp[2],kp[1])); cam.location=kopf+Vector((math.sin(a),-math.cos(a),.10))*3.2; cam.rotation_euler=(kopf-Vector((0,0,.04))-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.shift_x=cam.data.shift_y=0; cam.data.lens=36*3.2/po.get('pw',1.25); sc.render.resolution_x=sc.render.resolution_y=384 if W_>600 else 200; sc.render.filepath=sc.render.filepath.replace('.png','_k.png'); bpy.ops.render.render(write_still=True); print(id,sk,round(time.time()-t0,1),'s',flush=True)
for i in sys.argv[1].split(','):
    for s in SK: bild(i,s)
