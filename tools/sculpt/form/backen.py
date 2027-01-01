# Aus dem Tonmodell wird die Spielfigur: python backen.py <figur> <id> [Textur] [Dreiecke]
# Feines Netz -> Bemalung, Material, Verschattung je Punkt -> schlankes Netz -> Farbe, Relief, Glanz gebacken -> npz für pack.py
import sys,time,importlib,json,numpy as np,bpy; sys.path.insert(0,'.')
from mathutils import Vector; from mathutils.bvhtree import BVHTree
t0=time.time(); say=lambda *a:print(*a,round(time.time()-t0),'s',flush=True)
O='/tmp/claude-0/s/192687091805/scratchpad/sculpt/'; NAME,ID=sys.argv[1:3]; TS=int(sys.argv[3]) if len(sys.argv)>3 else 1024; TRIS=int(sys.argv[4]) if len(sys.argv)>4 else 20000
fg=importlib.import_module(NAME); d=json.load(open(O+ID+'.json')); BN=[b['n'] for b in d['bones']]; nb=len(BN)
lin=lambda c:np.where(c<=.04045,c/12.92,((np.clip(c,0,None)+.055)/1.055)**2.4); srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
# Skins: welche Farbe wird zu welcher, abgelesen an der gebauten Fassung
def tausch(src,k):
    C=np.array(d['skins'][k]['C']).reshape(-1,3); X=np.array(d['skins'][k]['X']).reshape(-1,2); ix=[np.arange(p['p0'],p['p1']) for p in d['parts'] if p['c']==src]
    if not ix: return None
    ix=np.concatenate(ix); return srgb(np.percentile(C[ix],85,axis=0)),X[ix].mean(0)
assert not d.get('skins') or any(tausch(getattr(t,'src',None) or t.col,'1') for t in fg.S.values()),'Skins färben nichts um: .src fehlt im Modell'
_r=np.random.default_rng(3).random((32,32,32)).astype('f4')
def noise(p,s): # weiches Rauschen 0..1
    q=p*s; i=np.floor(q).astype(int); f=q-i; f=f*f*(3-2*f); o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+_r[(i[:,0]+a)&31,(i[:,1]+b)&31,(i[:,2]+c)&31]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
    return o
def nrm(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); o=np.zeros((len(v),3)); [np.add.at(o,f[:,i],n) for i in range(3)]; return o/(np.linalg.norm(o,axis=1,keepdims=True)+1e-12)
def glatt(x,e,n,dg): # über Nachbarn mitteln
    for _ in range(n): z=np.zeros_like(x); np.add.at(z,e[:,0],x[e[:,1]]); np.add.at(z,e[:,1],x[e[:,0]]); x=.5*x+.5*z/dg
    return x
def eben(v,f): # Treppchen des Gitters ausbügeln, ohne zu schrumpfen
    e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0); dg=np.maximum(np.bincount(e.ravel(),minlength=len(v)),1)[:,None]
    for q in (.5,-.52)*2: z=np.zeros_like(v); np.add.at(z,e[:,0],v[e[:,1]]); np.add.at(z,e[:,1],v[e[:,0]]); v=v+q*(z/dg-v)
    return v
def abwickeln(P,F,s): # UV je Dreiecksecke mit xatlas; s: gewünschte Schärfe je Dreieck (größer = mehr Textur)
    import xatlas; at=xatlas.Atlas(); gr=[np.nonzero(s==x)[0] for x in np.unique(s)]
    for g in gr: u,k=np.unique(F[g],return_inverse=True); at.add_mesh((P[u]*s[g[0]]).astype('f4'),k.reshape(-1,3).astype('u4'))
    po=xatlas.PackOptions(); po.resolution=TS; po.padding=4; at.generate(xatlas.ChartOptions(),po); assert at.atlas_count==1,'UV passt nicht auf ein Bild'
    uv=np.zeros((len(F),3,2),'f4'); m=max(at.width,at.height)
    for n,g in enumerate(gr): _,fi,u=at[n]; assert len(fi)==len(g); uv[g]=(u*[at.width/m,at.height/m])[fi]
    a=(uv*TS).astype(float); e,h=a[:,1]-a[:,0],a[:,2]-a[:,0]; print('Inseln',at.chart_count,'Textur genutzt %.0f %%'%(np.abs(e[:,0]*h[:,1]-e[:,1]*h[:,0]).sum()/2/TS**2*100)); assert 0<=uv.min() and uv.max()<=1; return uv.reshape(-1,2)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def act(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
HI=[];LO=[];SK=['']+[k for k in ('1','2') if d.get('skins')]; ges=sum(t.tris for t in fg.S.values()); inf={} # Bosse und Gegner haben keine Skins
for k,t in fg.S.items():
    v,f=t.mesh(); v=v.astype(float); v=eben(v,f); n=nrm(v,f); e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0); dg=np.maximum(np.bincount(e.ravel(),minlength=len(v)),1)[:,None]
    # Wölbung: + Kante, - Fuge
    dv=v[e[:,1]]-v[e[:,0]]; L=np.linalg.norm(dv,axis=1)+1e-9; cu=np.zeros((len(v),1)); np.add.at(cu,e[:,0],-((n[e[:,0]]*dv).sum(1)/L**2)[:,None]); np.add.at(cu,e[:,1],((n[e[:,1]]*dv).sum(1)/L**2)[:,None]); cu=glatt(cu/dg,e,7,dg)
    m=getattr(t,'stoff',None) or fg.STOFF.get(k,'glatt'); h=np.zeros(len(v)); ton=np.ones((len(v),1)); ro=np.full((len(v),1),float(t.rough))
    if m=='haut': a=noise(v,9)[:,None]; b=noise(v,48)[:,None]; ton=.94+.10*a+.03*b; h=.0007*noise(v,70); ro=ro+.10*(b-.5)
    if m=='leder': a=noise(v,60); b=noise(v,14); h=.0022*a+.0012*noise(v,120); ton=(.80+.22*b+.16*a)[:,None]; ro=ro+.16*(b[:,None]-.5)
    if m=='holz': a=noise(v*np.array([1,1,.09]),75); h=.0045*a; ton=(.62+.62*a)[:,None]
    if m=='eisen': a=noise(v,11); b=noise(v,38); kr=np.clip(noise(v*np.array([1.,.10,.6]),95)-.80,0,1)*5; h=.0006*b-.0005*kr; ton=(.90+.14*a+.10*kr)[:,None]; ro=ro+(.16*(a-.45)+.06*(b-.5))[:,None]
    if m=='gold': a=noise(v,22); h=.0011*a; ton=(.90+.16*a)[:,None]; ro=ro+.16*(a[:,None]-.5)
    if m=='stoff': a=noise(v,85); b=noise(v,12); h=.0009*a; ton=(.90+.10*b+.08*a)[:,None]
    if m=='haar': a=noise(v,34); h=.0010*a; ton=(.90+.18*a)[:,None]
    if m=='schuppen': # gleichmäßige Zellen auf der Fläche: gewölbte Schuppen mit dunklen Fugen
        from scipy.spatial import cKDTree; G=getattr(fg,'SCHUPPE',.030); _,i0=np.unique(np.floor(v/G).astype(int),axis=0,return_index=True); P=v[i0]
        for _ in range(6): i1=cKDTree(P).query(v)[1]; z1=np.bincount(i1,minlength=len(P))[:,None]; P=(np.stack([np.bincount(i1,v[:,j],len(P)) for j in range(3)],1)/np.maximum(z1,1))[z1[:,0]>0]
        d2=cKDTree(P).query(v,2)[0]; a=np.clip((d2[:,1]-d2[:,0])/(G*.55),0,1); a=a*(2-a); h=.0034*G/.030*a; ton=(.66+.40*a)[:,None]; ro=ro+.22*(1-a[:,None])
    if m=='stein': # verwitterter Fels: Flecken, Körnung, feine Risse an unregelmäßigen Zellen
        from scipy.spatial import cKDTree; P=np.random.default_rng(3).uniform(v.min(0),v.max(0),(int(np.prod(np.ptp(v,0))/.21**3)+8,3)); j=v+.035*(np.stack([noise(v+i*3.7,16) for i in range(3)],1)-.5); d2=cKDTree(P).query(j,2)[0]
        a=noise(v,7); b=noise(v,34); g=noise(v,95); riss=np.clip(1-(d2[:,1]-d2[:,0])/.016,0,1)*np.clip((noise(v,5)-.42)*6,0,1); h=.0065*b+.0028*g-.011*riss; ton=((.66+.38*a+.20*b+.10*g)*(1-.45*riss))[:,None]; ro=np.clip(ro+.16+.10*(g[:,None]-.5),0,.97)
    if m=='horn': a=noise(v,30); ton=(.90+.14*a)[:,None]; h=.0008*a
    kante=np.clip((cu-5)/30,0,1); fuge=np.clip((-cu-5)/34,0,1); v2=v+n*h[:,None]; KS={'haut':(.14,.40),'leder':(.42,.50),'holz':(.45,.5),'eisen':(.75,.55),'gold':(.55,.65),'stoff':(.34,.45),'haar':(.40,.34),'horn':(.10,.35),'stein':(.55,.55),'schuppen':(.20,.40)}.get(m,(0,0)); src=getattr(t,'src',None) or t.col
    cols=[];fx=[]
    for s in SK:
        q=tausch(src,s) if s else None; bc=fg.hexc(t.col) if q is None else np.clip(q[0],0,1); mt=max(t.metal,q[1][1] if q is not None else 0); gl=max(t.glow,.12*q[1][0] if q is not None else 0); bc=bc*(1-min(1,q[1][0])*np.array([.42,.10,.12])) if q is not None and not t.glow else bc # leuchtende Skins gedämpft, sonst verschwinden die Formen
        c=fg.mal(k,v,n,np.tile(bc,(len(v),1)),s) if k!='auge' else fg.auge(v)
        c=np.clip(c*ton,0,1); c=c*(1-fuge*KS[1])+c*np.array([.42,.26,.40])*fuge*KS[1]; c=c*(1-kante*KS[0])+np.clip(c*1.35+.16,0,1)*kante*KS[0]
        cols.append(c); fx.append(np.c_[np.full(len(v),gl),np.clip(ro[:,0]*(1-.35*max(0,mt-t.metal))-.10*kante[:,0]*(mt>.5),.04,1),np.full(len(v),mt)])
    P=np.c_[v2[:,0],-v2[:,2],v2[:,1]]; me=bpy.data.meshes.new(k); me.from_pydata(P.tolist(),[],f.tolist()); me.shade_smooth(); o=bpy.data.objects.new(k,me); col.objects.link(o)
    for s,c,x in zip(SK,cols,fx): me.color_attributes.new('C'+s,'FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[lin(c),np.ones(len(c))].astype('f4').ravel()); me.color_attributes.new('F'+s,'FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[x,np.ones(len(c))].astype('f4').ravel())
    me.attributes.new('teil','INT','POINT').data.foreach_set('value',np.full(len(v),len(HI),'i4')); HI.append(o); l=o.copy(); l.data=me.copy(); [l.data.color_attributes.remove(a) for a in list(l.data.color_attributes)]; col.objects.link(l); act(l); md=l.modifiers.new('d','DECIMATE'); md.ratio=min(1,TRIS*t.tris/ges/len(f)); bpy.ops.object.modifier_apply(modifier='d'); LO.append(l)
say('geformt',sum(len(o.data.polygons) for o in HI),'fein')
def join(L): act(L[0]); [o.select_set(True) for o in L]; bpy.ops.object.join(); return bpy.context.view_layer.objects.active
hi=join(HI); lo=join(LO); hi.name='hi'; lo.name='lo'; act(lo); md=lo.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t'); me=lo.data
# Innenflächen löschen
bv=BVHTree.FromObject(lo,bpy.context.evaluated_depsgraph_get()); rg=np.random.default_rng(1); dr=rg.normal(size=(24,3)); dr/=np.linalg.norm(dr,axis=1,keepdims=True); hid=np.zeros(len(me.polygons),bool); vz=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',vz); vz=vz.reshape(-1,3)
tl=np.empty(len(me.vertices),'i4'); me.attributes['teil'].data.foreach_get('value',tl); off={i for i,k in enumerate(fg.S) if k in getattr(fg,'OFFEN',())}
for p in me.polygons:
    if tl[p.vertices[0]] in off: continue
    nn=np.array(p.normal); vs=vz[list(p.vertices)]; m=vs.mean(0); fr=False
    for q in [m]+[m+(w-m)*.93 for w in vs]:
        c0=Vector(q+nn*.003)
        for r in dr:
            r=r if r@nn>0 else -r
            if bv.ray_cast(c0,Vector(r+nn*.15),.5)[0] is None: fr=True; break
        if fr: break
    hid[p.index]=not fr
import bmesh; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.nonzero(hid)[0]],context='FACES'); bm.to_mesh(me); bm.free(); say('verdeckt',hid.sum(),'bleiben',len(me.polygons))
me.uv_layers.new(name='uv')
nv=len(me.vertices); nl=len(me.loops); vz=np.empty(nv*3,'f4'); me.vertices.foreach_get('co',vz); vz=vz.reshape(-1,3); lv=np.empty(nl,'i4'); me.loops.foreach_get('vertex_index',lv); uv=np.empty(nl*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); te=np.empty(nv,'i4'); me.attributes['teil'].data.foreach_get('value',te); G=np.stack([vz[:,0],vz[:,2],-vz[:,1]],1)
gk=np.array([fg.DICHTE.get(k,1.) for k in fg.S]); s=(gk[te[lv]]*np.where(fg.wichtig(G[lv]),1.55,1.)).reshape(-1,3).max(1).round(3); uv=abwickeln(vz,lv.reshape(-1,3),s); me.uv_layers[0].data.foreach_set('uv',uv.ravel()); say('abgewickelt')
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.use_denoising=False
w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=.22
# Verschattung auf das feine Netz; das schlanke ist dabei ausgeblendet
lo.hide_render=True; hi.data.color_attributes.new('AO','FLOAT_COLOR','POINT'); hi.data.color_attributes.active_color=hi.data.color_attributes['AO']; hi.data.color_attributes.render_color_index=hi.data.color_attributes.active_color_index; act(hi); m0=bpy.data.materials.new('m'); m0.use_nodes=True; hi.data.materials.append(m0); sc.cycles.samples=20; sc.render.bake.target='VERTEX_COLORS'; bpy.ops.object.bake(type='AO'); say('verschattet'); lo.hide_render=False
hn=len(hi.data.vertices); g=lambda n:(lambda a:(hi.data.color_attributes[n].data.foreach_get('color',a),a.reshape(-1,4))[1])(np.empty(hn*4,'f4')); A=np.clip(g('AO')[:,:1],0,1)
for s in SK:
    c=g('C'+s); em=g('F'+s)[:,:1]; f=(1-np.clip((A-.12)/.80,0,1))*(1-em)*.86; c[:,:3]=c[:,:3]*(1-f)+c[:,:3]*np.array(fg.SCHATTEN)*f; hi.data.color_attributes['C'+s].data.foreach_set('color',c.ravel())
# Feines Netz samt Farben, Material und Gewichten für die Action-Bilder (aktion.py)
fv=np.empty(hn*3,'f4'); hi.data.vertices.foreach_get('co',fv); fv=fv.reshape(-1,3); fv=np.stack([fv[:,0],fv[:,2],-fv[:,1]],1); ft=np.empty(len(hi.data.polygons)*3,'i4'); hi.data.polygons.foreach_get('vertices',ft); pt=np.empty(hn,'i4'); hi.data.attributes['teil'].data.foreach_get('value',pt); HW=np.zeros((hn,nb),'f4')
for i,(k,t) in enumerate(fg.S.items()):
    ix=np.nonzero(pt==i)[0]
    for bn,x in t.bones(fv[ix]).items(): HW[ix,BN.index(bn)]+=x
np.savez(O+ID+'_hi.npz',v=fv,f=ft.reshape(-1,3),t=pt,w=(HW/np.maximum(HW.sum(1,keepdims=True),1e-9)).astype('f2'),n=list(fg.S),s=[fg.STOFF.get(k,'auge' if k=='auge' else 'glut' if x.glow else 'glatt') for k,x in fg.S.items()],**{'C'+s:g('C'+s)[:,:3].astype('f2') for s in SK},**{'F'+s:g('F'+s)[:,:3].astype('f2') for s in SK}); say('fein gesichert')
import os
if os.environ.get('NURHI'): sys.exit()
N=m0.node_tree.nodes; N.clear(); lk=m0.node_tree.links.new; out=N.new('ShaderNodeOutputMaterial'); E=N.new('ShaderNodeEmission'); vc=N.new('ShaderNodeVertexColor'); lk(vc.outputs[0],E.inputs[0]); lk(E.outputs[0],out.inputs[0]); B=N.new('ShaderNodeBsdfPrincipled')
m1=bpy.data.materials.new('l'); m1.use_nodes=True; im_=m1.node_tree.nodes.new('ShaderNodeTexImage'); m1.node_tree.nodes.active=im_; lo.data.materials.clear(); lo.data.materials.append(m1)
# Explosionszeichnung: jedes Teil rückt weit weg vom nächsten, damit die Strahlen beim Backen nur das eigene Teil treffen
ht=np.empty(hn,'i4'); hi.data.attributes['teil'].data.foreach_get('value',ht); hv=np.empty(hn*3,'f4'); hi.data.vertices.foreach_get('co',hv); hv=hv.reshape(-1,3); hv[:,0]+=ht*5.; hi.data.vertices.foreach_set('co',hv.ravel()); hi.data.update(); vx=vz.copy(); vx[:,0]+=te*5.; me.vertices.foreach_set('co',vx.ravel()); me.update()
bpy.ops.object.select_all(action='DESELECT'); hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active=lo; b=sc.render.bake; b.target='IMAGE_TEXTURES'; b.use_selected_to_active=True; b.cage_extrusion=.012; b.max_ray_distance=.03; b.margin=6
def bake(nm,layer=None):
    im=bpy.data.images.new(nm,TS,TS); im.colorspace_settings.name='sRGB' if nm[-1]=='c' else 'Non-Color'; im_.image=im
    if layer: vc.layer_name=layer; lk(E.outputs[0],out.inputs[0]); sc.cycles.samples=6
    else: lk(B.outputs[0],out.inputs[0]); sc.cycles.samples=8
    bpy.ops.object.bake(type='EMIT' if layer else 'NORMAL',use_clear=True); im.filepath_raw=O+f'{ID}_{nm}.png'; im.file_format='PNG'; im.save(); say(nm)
for s in SK: bake(s+'c','C'+s); bake(s+'o','F'+s)
bake('n')
for me_,x in ((lo.data,vz),): me_.vertices.foreach_set('co',x.ravel()); me_.update()
# Gewichte aus den Formen, dann Rückrechnung in die Ruhehaltung des Skeletts
W=np.zeros((nv,nb))
for i,(k,t) in enumerate(fg.S.items()):
    ix=np.nonzero(te==i)[0]
    if len(ix):
        for bn,x in t.bones(G[ix].astype('f4')).items(): W[ix,BN.index(bn)]+=x
me.uv_layers[0].data.foreach_get('uv',uv:=np.empty(nl*2,'f4')); uv=uv.reshape(-1,2); no=np.empty(nl*3,'f4'); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3)
top=np.argsort(-W,1)[:,:4]; tw=np.take_along_axis(W,top,1); tw/=np.maximum(tw.sum(1,keepdims=True),1e-9); bw=np.zeros_like(W); np.put_along_axis(bw,top,tw,1)
key=np.c_[lv,np.round(uv*4096),np.round(no*40)]; _,ui,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); vi=lv[ui]
A4=np.array(d['A']).reshape(-1,4,4).transpose(0,2,1); Mv=np.einsum('vb,bij->vij',bw[vi],A4); iv=np.linalg.inv(Mv); yp=np.einsum('vij,vj->vi',iv,np.c_[G[vi],np.ones(len(vi))])[:,:3]; nn=no[ui]; yn=np.c_[nn[:,0],nn[:,2],-nn[:,1]]; yn=np.einsum('vji,vj->vi',Mv[:,:3,:3],yn); yn/=np.linalg.norm(yn,axis=1,keepdims=True)+1e-9
np.savez(O+ID+'_m.npz',p=yp,n=yn,uv=uv[ui],i=inv.reshape(-1),s=top[vi],w=tw[vi]); say('Punkte',len(ui),'Dreiecke',len(me.polygons),'FERTIG')
