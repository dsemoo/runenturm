# EBENEN=1 szene.py … : rechnet Himmel, Turm, Wolken, Boden und jeden Helden einzeln und frei gestellt, damit sich das Startbild bewegen kann
# Embers Feuer (Teile 'feuer…') kommt als eigener Bildstreifen feuer.webp mit BN Bildern, damit es im Startbild lodert
# Ausgabe out/<name>_<hoch|quer>/<ebene>.webp, zugeschnitten, dazu lage.json mit Lage in Prozent und gesamt.png zur Kontrolle
import os,json,time,numpy as np,bpy
from bpy_extras.object_utils import world_to_camera_view as wcv
from PIL import Image
BN=16
def lodern(F0,f): # Flammen wandern von der Wurzel zur Spitze; nach BN Bildern wieder am Anfang
    P=np.concatenate([v for _,v in F0]); m=P.mean(0); d=np.linalg.svd(P-m,full_matrices=False)[2]; h=max(P[:,i].max()-P[:,i].min() for i in range(3)); d0=d[0]*(1 if WURZEL@d[0]<0 else -1); l=P@d0; lo,hi=l.min(),l.max(); q=2*np.pi*f/BN
    for o,v in F0:
        u=((v@d0-lo)/(hi-lo))[:,None]; s_=(v-m)@d[1]/h*5; k=u**1.4*h; w=v+d[1]*k*(.075*np.sin(q-u*7+s_[:,None])+.04*np.sin(2*q-u*12+1.3))+d[2]*k*(.06*np.sin(q-u*6+2.1)+.035*np.sin(2*q-u*11+s_[:,None]*1.5))+d0*k*(.07*np.sin(2*q+s_[:,None]*2.2)+.04*np.sin(3*q-s_[:,None]*3))
        o.data.vertices.foreach_set('co',w.astype('f4').ravel()); o.data.update()
def los(g,P):
    O,W,H,SP,name=(g[k] for k in('O','W','H','SP','name')); sc=bpy.context.scene; cam=sc.camera; D=O+f"{name}_{'hoch' if H>W else 'quer'}/"; os.makedirs(D,exist_ok=True)
    sc.render.engine='CYCLES'; g['gpu'](); cy=sc.cycles; cy.samples=SP; cy.use_denoising=True; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=6; cy.adaptive_threshold=.03; sc.render.use_persistent_data=bool(os.environ.get("HALTEN")); sc.render.film_transparent=True; sc.render.resolution_x=W; sc.render.resolution_y=H; im=sc.render.image_settings; im.file_format='OPEN_EXR'; im.color_mode='RGBA'; im.color_depth='16'
    M=[o for o in bpy.data.objects if o.type in('MESH','CURVE')]; from orte import REIHE; L=['fern','wolken','mitte']; L+=[e for e in REIHE if e not in L] # hinten zuerst
    assert all(o.get('eb') for o in M),[o.name for o in M if not o.get('eb')]
    def lauf(f):
        sc.render.filepath=D+f; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(D+f); i.colorspace_settings.name='Non-Color'; a=np.empty(W*H*4,'f4'); i.pixels.foreach_get(a); bpy.data.images.remove(i); os.remove(D+f); return a.reshape(H,W,4)[::-1].copy()
    z=bpy.data.materials.new('z'); N=z.node_tree.nodes; e=N.new('ShaderNodeEmission'); cd=N.new('ShaderNodeCameraData'); z.node_tree.links.new(cd.outputs['View Distance'],e.inputs[0]); z.node_tree.links.new(e.outputs[0],N['Material Output'].inputs[0]); dg=bpy.context.evaluated_depsgraph_get(); B={}
    feuer=[o for o in M if o.name.startswith('feuer')]; nur=bool(os.environ.get('FEUER')); FB=[]
    for l in L:
        cy.samples=SP if not nur or l=='mage' else 24
        for o in feuer: o.visible_camera=False
        fig=l not in('fern','wolken','mitte'); X=[]
        for o in M:
            da=o['eb']==l; o.visible_camera=da and o not in feuer or fig and o['eb']=='mitte'; o.is_holdout=fig and o['eb']=='mitte'
            if da and fig and o.type=='MESH': v=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3)[::7]; X+=[wcv(sc,cam,o.matrix_world@g['Vector'](p))[:2] for p in v]
        r=sc.render; r.use_border=bool(X)
        if X: X=np.array(X); r.border_min_x,r.border_min_y=np.maximum(X.min(0)-.02,0); r.border_max_x,r.border_max_y=np.minimum(X.max(0)+.02,1)
        b=lauf(l+'.exr'); Z=b[...,3]*(7. if fig else 60.)
        if l in('fern','mitte'): vl=bpy.context.view_layer; vl.material_override=z; cy.samples=4; cy.use_denoising=False; Z=lauf('z.exr')[...,0]; vl.material_override=None; cy.samples=SP; cy.use_denoising=True
        B[l]=(b,Z)
        if l=='mage' and feuer:
            global WURZEL
            F0=[]
            for o in feuer: v=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); F0.append((o,v.reshape(-1,3).astype(float)))
            K_=[o for o in M if o['eb']=='mage' and o not in feuer]; c=[]
            for o in K_: v=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',v); c.append(v.reshape(-1,3))
            WURZEL=np.concatenate(c).mean(0)-np.concatenate([v for _,v in F0]).mean(0) # zeigt von der Flamme zum Körper
            r.border_min_x,r.border_min_y=max(0,r.border_min_x-.05),max(0,r.border_min_y-.05); r.border_max_x,r.border_max_y=min(1,r.border_max_x+.05),min(1,r.border_max_y+.05)
            for o in K_: o.is_holdout=True
            for o in feuer: o.visible_camera=True
            for f in range(BN): lodern(F0,f); b=lauf('f.exr'); FB.append((b,b[...,3]*7.))
            for o,v in F0: o.data.vertices.foreach_set('co',v.astype('f4').ravel()); o.data.update(); o.visible_camera=False
            for o in K_: o.is_holdout=False
        print(name,l,round(time.time()-g['T0']),'s',flush=True)
    S,r=g['himmel'](P,H,W); C=S.copy(); frei=np.ones((H,W,1)); E={}
    for l,(b,Z) in B.items(): c,a=g['dunst'](b,Z,P,r); E[l]=(c,a); C=c+C*(1-a); frei=frei*(1-a)
    F=g['feld'](C,S,1-frei,P); ex=P.get('ex',1.); Image.fromarray(g['ton'](C*ex+F,P)).save(D+'gesamt.png'); Image.fromarray(g['ton'](S*ex+F,P)).save(D+'himmel.webp',quality=90,method=6); lage=[]
    if FB:
        T=[]
        for b,Z in FB: c,a=g['dunst'](b,Z,P,r); T.append(np.dstack([g['ton'](c/np.maximum(a,1e-3)*ex+F,P),(a[...,0]*255+.5).astype('u1')]))
        y,x=np.nonzero(np.max([t[...,3] for t in T],0)>2); fx0,fx1,fy0,fy1=x.min(),x.max()+1,y.min(),y.max()+1; Image.fromarray(np.concatenate([t[fy0:fy1,fx0:fx1] for t in T],1)).save(D+'feuer.webp',quality=86,alpha_quality=92,method=6)
    for l,(c,a) in E.items():
        R=g['ton'](c/np.maximum(a,1e-3)*ex+F,P); A=(a[...,0]*255+.5).astype('u1'); y,x=np.nonzero(A>2); x0,x1,y0,y1=x.min(),x.max()+1,y.min(),y.max()+1
        Image.fromarray(np.dstack([R,A])[y0:y1,x0:x1]).save(D+l+'.webp',quality=88,alpha_quality=95,method=6); lage.append([l,*[round(float(v)*100,2) for v in(x0/W,y0/H,(x1-x0)/W,(y1-y0)/H)]]); l=='mage' and FB and lage[-1].append([round(float(v)*100,2) for v in((fx0-x0)/(x1-x0),(fy0-y0)/(y1-y0),(fx1-fx0)/(x1-x0),(fy1-fy0)/(y1-y0))])
    json.dump(lage,open(D+'lage.json','w')); print('fertig',name,round(time.time()-g['T0']),'s',flush=True)
