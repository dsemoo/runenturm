# Bildhauer-Stufe: verschmilzt Körperteile, vergibt Materialien, backt Farbe, Relief und Rauheit in Texturen
# python sculpt.py <id> [Texturgröße] [Dreiecke der verschmolzenen Haut]
import bpy, sys, json, math, time, numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree
D='/tmp/claude-0/s/192687091805/scratchpad/sculpt/'; ID=sys.argv[1]; TS=int(sys.argv[2]) if len(sys.argv)>2 else 1024; t0=time.time()
d=json.load(open(D+ID+'.json')); cfg=json.load(open(D+'cfg.json')).get(ID,{})
if len(sys.argv)>2 and sys.argv[2]=='512': cfg.setdefault('n',4200); cfg.setdefault('dec',.3); cfg.setdefault('bn',.45) # Gegner kommen in Scharen
P=np.array(d['P']).reshape(-1,3); C=np.array(d['C']).reshape(-1,3); I=np.array(d['I']).reshape(-1,3); S=np.array(d['S']).reshape(-1,4); W=np.array(d['W']).reshape(-1,4)
P=np.stack([P[:,0],-P[:,2],P[:,1]],1) # y-oben -> z-oben
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
KIND={}
KF=cfg.get('kf',{}); HELD='kaz bjorn king gnome shield mage knight archer brokk nia tilda oskar rurik yuki grimm freya zara wyrm'.split()
def kind(p):
    if p.get('k')=='eyew': return 'eyew'
    if p['g']>=.8: return 'glow'
    if p.get('k'): return p['k']
    if p['c'] in KF: return KF[p['c']]
    if p['m']: return 'metal'
    if p['c'] in cfg.get('mat',{}): return cfg['mat'][p['c']]
    # ohne Angabe: nach Farbe und Form raten
    if 'else' in cfg and ID not in HELD and p['t'] in ('S','limb','head','torso','skirt','drop','lock','k','horn') and float(np.ptp(P[p['p0']:p['p1']],axis=0).max())>.16: return cfg['else']
    import colorsys
    R,G,B=(int(p['c'][i:i+2],16)/255 for i in (1,3,5)); h_,s_,v_=colorsys.rgb_to_hsv(R,G,B)
    if v_<.32: return 'eye' if ID in HELD or float(np.ptp(P[p['p0']:p['p1']],axis=0).max())<.3 else 'leather'
    if s_<.32 and v_>.85: return 'bone'
    if .02<h_<.10 and s_>.5 and v_<.62: return 'leather'
    if h_>.93 or h_<.03: return 'cloth'
    return cfg.get('else','skin')
def mesh(name,v,f):
    m=bpy.data.meshes.new(name); m.from_pydata(v.tolist(),[],f.tolist()); m.update(); o=bpy.data.objects.new(name,m); col.objects.link(o); return o
def act(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
SK={k:np.c_[np.array(v['C']).reshape(-1,3),np.array(v['X']).reshape(-1,2)] for k,v in d.get('skins',{}).items()} # je Punkt: Farbe, Leuchten, Metall
def attrs(o,cl,wt,sk={}):
    for k,v in sk.items():
        for nm_,q in (('Col'+k,v[:,:3]),('Fx'+k,np.c_[v[:,3:5],np.zeros(len(v))])): o.data.color_attributes.new(nm_,'FLOAT_COLOR','POINT').data.foreach_set('color',np.c_[q,np.ones(len(q))].astype('f4').ravel())
    a=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[cl,np.ones(len(cl))].astype('f4').ravel())
    for b in range(len(d['bones'])):
        k=np.nonzero(wt[:,b]>.004)[0]
        if len(k):
            g=o.vertex_groups.new(name=str(b)); [g.add([int(i)],float(wt[i,b]),'REPLACE') for i in k]
nb=len(d['bones']); fullW=np.zeros((len(P),nb)); [np.add.at(fullW,(np.arange(len(P)),S[:,k]),W[:,k]) for k in range(4)]
objs=[]; used=set()
# Flächen ohne Dicke (Flügel, Umhänge): Vorder- und Rückseite einen halben Zentimeter auseinander, sonst verschmelzen sie
for p in d['parts']:
    if p['t']!='poly': continue
    v0,v1=p['p0'],p['p1']; h=(v1-v0)//2
    for a in (v0,v0+h):
        T_=I[(p['i0']//3)+(0 if a==v0 else (p['i1']-p['i0'])//6):][:h//3]; acc={}
        for t in T_:
            q=np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]]); q=q/(np.linalg.norm(q)+1e-9)
            for j in t: acc.setdefault(tuple(P[j].round(4)),[]).append((j,q))
        for l in acc.values():
            m_=sum(q for _,q in l); m_=m_/(np.linalg.norm(m_)+1e-9)
            for j in {j for j,_ in l}: P[j]=P[j]+m_*.006
def pick(cols,typ=None): return [i for i,p in enumerate(d['parts']) if i not in used and p['c'] in cols and p['m']==0 and p['g']<.05 and p['t'] not in ('k','poly','h') ]
def sub(ids):
    vi=np.concatenate([np.arange(d['parts'][i]['p0'],d['parts'][i]['p1']) for i in ids]); f=np.concatenate([I[d['parts'][i]['i0']//3:d['parts'][i]['i1']//3] for i in ids]); mp=-np.ones(len(P),int); mp[vi]=np.arange(len(vi)); return vi,mp[f]
# Ohne eigene Angabe: jede Farbe mit mindestens fünf weichen Teilen wird zu einem durchgehenden Körper verschmolzen
SOFT={'s','S','limb','head','torso','cuff','y','drop','skirt','k','h','c'}
if 'fuse' not in cfg:
    by={}
    for i,p in enumerate(d['parts']):
        if p['t'] in SOFT and not p['m'] and p['g']<.35 and kind(p) not in ('eye','eyew','iris','pup','slit','glow','bone','metal'): by.setdefault((p['c'],kind(p)),[]).append(i)
    tot=cfg.get('n',11000); big=[(k,v,float(np.ptp(P[np.concatenate([np.arange(d['parts'][i]['p0'],d['parts'][i]['p1']) for i in v])],axis=0).prod()**(1/3))) for k,v in by.items() if len(v)>=5]
    # Abstufungen derselben Farbe gehören zu einem Körper
    rgb=lambda c:np.array([int(c[i:i+2],16)/255 for i in (1,3,5)]); chro=lambda c:rgb(c)/max(.05,rgb(c).max()); big.sort(key=lambda t:-t[2]); mg=[]
    for k,v,t in big:
        h_=next((m for m in mg if m[1]==k[1] and np.abs(chro(m[0][0])-chro(k[0])).max()<.16 and np.abs(rgb(m[0][0])-rgb(k[0])).max()<.4),None)
        if h_: h_[0].append(k[0]); h_[2]=max(h_[2],t)*1.05
        else: mg.append([[k[0]],k[1],t])
    big=[((m[0],m[1]),0,m[2]) for m in mg][:6]; sm=sum(t[2] for t in big) or 1; H_=float(np.ptp(P[:,1])); cfg['fuse']=[dict(c=k[0],k=k[1],n=int(tot*t/sm),v=max(.0085,H_*.0062),s=2 if k[1]=='fur' else 4) for k,_,t in big]
for grp in cfg.get('fuse',[]):
    ids=pick(grp['c']); 
    if not ids: continue
    used|=set(ids); vi,f=sub(ids); o=mesh('fuse',P[vi],f); act(o); vx=grp.get('v',.011)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT')
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vx; m.use_smooth_shade=True; bpy.ops.object.modifier_apply(modifier='r')
    m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=grp.get('s',7); bpy.ops.object.modifier_apply(modifier='s')
    n=len(o.data.polygons)*2; m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1,grp.get('n',6000)/n); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
    kd=KDTree(len(vi)); [kd.insert(P[j],n) for n,j in enumerate(vi)]; kd.balance(); q=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',q); q=q.reshape(-1,3); cl=np.zeros((len(q),3)); sk={k:np.zeros((len(q),5)) for k in SK}; wt=np.zeros((len(q),nb))
    for i,x in enumerate(q):
        nn=kd.find_n(x,14); dist=np.array([z[2] for z in nn]); ix=vi[[z[1] for z in nn]]; w=1/(dist-dist.min()+.012)**2; w/=w.sum(); cl[i]=(C[ix]*w[:,None]).sum(0); [sk[k].__setitem__(i,(SK[k][ix]*w[:,None]).sum(0)) for k in SK]; w=1/(dist-dist.min()+.03)**2; w/=w.sum(); wt[i]=(fullW[ix]*w[:,None]).sum(0)
    # Gewichte über Nachbarn glätten: weiche Ellenbogen und Knie
    e=np.empty(len(o.data.edges)*2,'i4'); o.data.edges.foreach_get('vertices',e); e=e.reshape(-1,2); dg=np.bincount(e.ravel(),minlength=len(q))[:,None]
    for _ in range(grp.get('ws',3)): z=np.zeros_like(wt); np.add.at(z,e[:,0],wt[e[:,1]]); np.add.at(z,e[:,1],wt[e[:,0]]); wt=.5*wt+.5*z/np.maximum(dg,1)
    attrs(o,cl,wt,sk); o['k']=grp.get('k','skin'); objs.append(o)
# Augen: Iris und Pupille werden auf den Augapfel gemalt statt als Kugeln eingesetzt
ew=[i for i,p in enumerate(d['parts']) if p.get('k')=='eyew']; ctr=lambda i:P[d['parts'][i]['p0']:d['parts'][i]['p1']].mean(0)
EY=np.zeros((len(P),4)) # u, v, Schlitz, an
for i in ew:
    p=d['parts'][i]; V=P[p['p0']:p['p1']]; c0=V.mean(0); R=[j for j,q in enumerate(d['parts']) if q.get('k')=='iris']; pu=[j for j,q in enumerate(d['parts']) if q.get('k') in('pup','slit')]; j=min(R or pu,key=lambda j:np.linalg.norm(ctr(j)-c0)); pj=min(pu,key=lambda j:np.linalg.norm(ctr(j)-c0)); ax=ctr(pj)-c0; ax/=np.linalg.norm(ax); u=np.cross([0,0,1.],ax); u/=np.linalg.norm(u); v=np.cross(ax,u); q=V-c0; q/=np.linalg.norm(q,axis=1,keepdims=True); f=q@ax
    EY[p['p0']:p['p1']]=np.c_[np.where(f>0,q@u,2),np.where(f>0,q@v,2),np.full(len(V),1. if d['parts'][pj]['k']=='slit' else 0.),np.ones(len(V))]; IR=C[d['parts'][j]['p0']:d['parts'][j]['p1']].max(0) if R else np.zeros(3)
    used|=set(R)|set(pu)
by={}
for i,p in enumerate(d['parts']):
    if i not in used: by.setdefault(kind(p),[]).append(i)
for k,ids in by.items():
    vi,f=sub(ids); o=mesh(k,P[vi],f); attrs(o,C[vi],fullW[vi],{k:v[vi] for k,v in SK.items()}); a=o.data.attributes.new('Eye','FLOAT_COLOR','POINT'); a.data.foreach_set('color',EY[vi].astype('f4').ravel()); act(o); bpy.ops.object.shade_smooth_by_angle(angle=.7) if hasattr(bpy.ops.object,'shade_smooth_by_angle') else bpy.ops.object.shade_smooth(); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0002) if k!='cloth2' else 0; bpy.ops.object.mode_set(mode='OBJECT'); m=o.modifiers.new('d','DECIMATE'); m.ratio=cfg.get('bn',1) if k in('eye','eyew','bone','glow') else cfg.get('dec',.5); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d'); o['k']=k; objs.append(o)
# ---- Materialien ----
def material(k):
    m=bpy.data.materials.new(k); m.use_nodes=True; T=m.node_tree; N=T.nodes; N.clear(); L=T.links.new
    def n(t,**kw):
        x=N.new('ShaderNode'+t)
        for a,b in kw.items():
            if a.startswith('_'): setattr(x,a[1:],b)
            else: x.inputs[a.replace('__',' ')].default_value=b
        return x
    def math(op,a,b=None,c=False):
        x=N.new('ShaderNodeMath'); x.operation=op; x.use_clamp=c
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L(v,x.inputs[i])
        return x.outputs[0]
    def ramp(v,a,b,lo=0.,hi=1.):
        x=N.new('ShaderNodeMapRange'); x.interpolation_type='SMOOTHSTEP'; L(v,x.inputs[0]); x.inputs[1].default_value=a; x.inputs[2].default_value=b; x.inputs[3].default_value=lo; x.inputs[4].default_value=hi; return x.outputs[0]
    def mix(f,a,b,mode='MIX'):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode
        for s,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): x.inputs[s].default_value=v
            elif isinstance(v,tuple): x.inputs[s].default_value=(*v,1)
            else: L(v,x.inputs[s])
        return x.outputs[2]
    co=n('TexCoord').outputs['Object']
    def noise(s,dt=4,r=.55,stretch=None):
        x=n('TexNoise',Scale=s,Detail=dt,Roughness=r)
        if stretch: mp=n('Mapping'); mp.inputs['Scale'].default_value=stretch; L(co,mp.inputs[0]); L(mp.outputs[0],x.inputs['Vector'])
        else: L(co,x.inputs['Vector'])
        return x.outputs[0]
    def vor(s,f='F1',o='Distance',wob=0):
        x=n('TexVoronoi',Scale=s); x.feature=f; v=co
        if wob: a=n('VectorMath'); a.operation='ADD'; w=n('TexNoise',Scale=s*.8); L(co,w.inputs['Vector']); sc_=n('VectorMath'); sc_.operation='SCALE'; sc_.inputs[3].default_value=wob; L(w.outputs[1],sc_.inputs[0]); L(co,a.inputs[0]); L(sc_.outputs[0],a.inputs[1]); v=a.outputs[0]
        L(v,x.inputs['Vector']); return x.outputs[o]
    vb=n('VertexColor',_layer_name='Col'); vf=n('VertexColor',_layer_name='Fx0'); fs=n('SeparateColor'); L(vf.outputs[0],fs.inputs[0]); base=vb.outputs[0]; ao=n('AmbientOcclusion',Distance=.16); ao.samples=16; A=ao.outputs['AO']
    bevs=n('Bevel',Radius=.012 if k!='glow' else .004); bevs.samples=8; geo=n('NewGeometry'); 
    # Kante: Abweichung zwischen abgerundeter und echter Normale
    dt=n('VectorMath'); dt.operation='DOT_PRODUCT'; L(bevs.outputs[0],dt.inputs[0]); L(geo.outputs['Normal'],dt.inputs[1]); edge=ramp(dt.outputs['Value'],.995,.86); pt=geo.outputs['Pointiness']; conv=ramp(pt,.52,.60); cav=ramp(pt,.49,.42)
    h=0.; rough=.6; metal=0.; em=0.; c=base; bump=.35; fl=noise(7,5)
    if k=='skin':
        st=cfg.get('skin','pores')
        if st=='scales':
            v=vor(26,'DISTANCE_TO_EDGE',wob=.012); h=ramp(v,0,.16); c=mix(ramp(v,0,.10,.55,0),c,mix(1.,c,(.35,.3,.4),'MULTIPLY')); rough=math('ADD',math('MULTIPLY',h,-.18),.62); bump=.5
        else:
            po=vor(58,wob=.01); wr=noise(17,6,.62,(1,1,2.6)); h=math('ADD',math('MULTIPLY',ramp(po,.0,.45),.35),math('MULTIPLY',wr,.9)); wart=math('MULTIPLY',ramp(vor(9.5),.16,.05),cfg.get('wart',0.)); h=math('ADD',h,math('MULTIPLY',wart,.7)); c=mix(math('MULTIPLY',wart,.5),c,mix(1.,c,(1.1,1.0,.55),'MULTIPLY')); rough=math('ADD',math('MULTIPLY',wr,.25),.38); bump=.55
        c=mix(ramp(fl,.40,.66,0,.42),c,mix(1.,c,(.62,.70,.52),'MULTIPLY')); c=mix(ramp(noise(3.1,3),.5,.7,0,.30),c,mix(1.,c,tuple(cfg.get('blush',[1.1,.85,.5])),'MULTIPLY'))
    elif k=='leather':
        v=vor(34,'DISTANCE_TO_EDGE',wob=.02); g=noise(26,8,.7); h=math('ADD',math('MULTIPLY',ramp(v,0,.09),.45),math('MULTIPLY',g,.8)); wear=math('ADD',edge,math('MULTIPLY',ramp(g,.6,.8),.22),True); c=mix(math('MULTIPLY',wear,.34),mix(ramp(fl,.35,.7,0,.6),c,mix(1.,c,(.55,.42,.34),'MULTIPLY')),mix(1.,c,(2.3,1.9,1.5),'MULTIPLY')); rough=math('ADD',math('MULTIPLY',wear,-.15),.62); bump=.6
    elif k=='wood':
        g=noise(9,8,.65,(9,9,1.2)); h=math('MULTIPLY',ramp(g,.32,.68),1.1); c=mix(ramp(g,.40,.62),mix(1.,c,(.42,.36,.34),'MULTIPLY'),mix(1.,c,(1.5,1.35,1.2),'MULTIPLY')); c=mix(math('MULTIPLY',edge,.5),c,mix(1.,c,(2.2,1.9,1.6),'MULTIPLY')); rough=.72; bump=.7
    elif k=='cloth':
        w1=N.new('ShaderNodeTexWave'); w1.inputs['Scale'].default_value=34; w1.inputs['Distortion'].default_value=.6; w1.bands_direction='Z'; L(co,w1.inputs['Vector']); w2=N.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=34; w2.inputs['Distortion'].default_value=.6; w2.bands_direction='X'; L(co,w2.inputs['Vector']); fo=noise(7,3,.5,(1.6,1.6,.5)); h=math('ADD',math('MULTIPLY',math('MULTIPLY',w1.outputs[1],w2.outputs[1]),.3),math('MULTIPLY',fo,1.2)); c=mix(ramp(fo,.38,.62,.55,0),c,mix(1.,c,(.45,.40,.52),'MULTIPLY')); c=mix(math('MULTIPLY',edge,.35),c,mix(1.,c,(1.8,1.7,1.6),'MULTIPLY')); rough=.86; bump=.6
    elif k=='fur':
        g=noise(15,7,.68,(5.,5.,.8)); h=math('MULTIPLY',ramp(g,.3,.7),1.3); c=mix(ramp(g,.36,.66),mix(1.,c,tuple(cfg.get('fd',[.34,.26,.28])),'MULTIPLY'),mix(1.,c,(1.45,1.35,1.2),'MULTIPLY')); rough=.8; bump=.9
    elif k=='pelt': # kurzes Fell oder Gefieder
        g=noise(30,6,.66,(3.2,3.2,.7)); g2=noise(8,4,.6,(2.,2.,.7)); h=math('ADD',math('MULTIPLY',ramp(g,.32,.68),.8),math('MULTIPLY',g2,.6)); c=mix(ramp(g,.36,.62),mix(1.,c,tuple(cfg.get('pd',[.66,.56,.60])),'MULTIPLY'),mix(1.,c,(1.16,1.12,1.06),'MULTIPLY')); c=mix(ramp(g2,.35,.65,.35,0),c,mix(1.,c,(.70,.60,.66),'MULTIPLY')); rough=.7; bump=.6
    elif k=='metal':
        g=noise(34,8,.72); ham=vor(17,wob=.03); scr=noise(20,3,.5,(14,1.4,1.4)); grime=ramp(A,.35,.9,1,0); h=math('ADD',math('MULTIPLY',ham,.7),math('MULTIPLY',ramp(scr,.60,.66),-.25)); c=mix(math('MULTIPLY',grime,.75),mix(ramp(g,.35,.7,0,.35),c,mix(1.,c,(.55,.48,.50),'MULTIPLY')),mix(1.,c,(.22,.16,.18),'MULTIPLY')); c=mix(math('MULTIPLY',edge,.8),c,mix(.55,c,(1,.96,.88))); metal=math('ADD',math('MULTIPLY',grime,-.45),1.); rough=math('ADD',math('ADD',math('MULTIPLY',g,.28),math('MULTIPLY',grime,.35)),.16); bump=.35
    elif k=='bone':
        g=noise(20,7,.65,(3,3,.8)); h=g; c=mix(ramp(A,.4,.95,.8,0),mix(ramp(g,.45,.7,0,.4),c,mix(1.,c,(.80,.66,.42),'MULTIPLY')),mix(1.,c,(.50,.32,.20),'MULTIPLY')); rough=.42; bump=.35
    elif k=='eye': rough=.08; A=1.
    elif k=='eyew':
        a=n('Attribute',_attribute_name='Eye'); sp=n('SeparateColor'); L(a.outputs[0],sp.inputs[0]); u,v,sl=sp.outputs[0],sp.outputs[1],sp.outputs[2]
        ln=lambda x,y: math('SQRT',math('ADD',math('MULTIPLY',x,x),math('MULTIPLY',y,y)))
        q=ln(u,v); pr=ln(math('MULTIPLY',u,math('ADD',math('MULTIPLY',sl,2.4),1.)),math('MULTIPLY',v,math('ADD',math('MULTIPLY',sl,-.35),1.))); I_=tuple(float(x) for x in IR); an=n('TexNoise',Scale=30.,Detail=3.); L(co,an.inputs['Vector'])
        iris=mix(ramp(v,.45,-.45),tuple(x*.35 for x in I_),tuple(min(1.,x*1.35+.015) for x in I_)); iris=mix(math('MULTIPLY',ramp(an.outputs[0],.4,.6),.3),iris,tuple(min(1.,x*1.3+.10) for x in I_)); iris=mix(ramp(q,.50,.585),iris,tuple(x*.12 for x in I_)); wh=mix(ramp(q,.55,1.15),c,mix(1.,c,(.62,.50,.66),'MULTIPLY')); c=mix(ramp(q,.615,.585),wh,iris); c=mix(ramp(pr,.38,.35),c,(.008,.004,.010)); rough=.07; A=1.
    elif k=='glow': em=1.; rough=.5; A=1.
    if k not in ('eye','eyew','glow'):
        hs=n('HueSaturation',Saturation=1.16,Value=.92); L(c,hs.inputs['Color']); c=hs.outputs[0]; c=mix(ramp(A,.15,1.,.92,0),c,mix(1.,c,cfg.get('shade',[.30,.10,.22]) if False else (.30,.12,.24),'MULTIPLY')) # Verdeckung kühl abdunkeln
        if k!='metal': c=mix(math('MULTIPLY',conv,.16),c,mix(1.,c,(2.,1.8,1.5),'MULTIPLY'))
    # Skin: Metall und Leuchten kommen je Punkt dazu
    if k not in ('eyew','glow'): metal=math('MAXIMUM',metal,math('MULTIPLY',fs.outputs[1],math('ADD',math('MULTIPLY',ramp(A,.35,.9,1,0),-.4),1.) if not isinstance(A,float) else 1.)); em=math('MAXIMUM',em,math('MULTIPLY',fs.outputs[0],.55)); rough=math('ADD',rough,math('MULTIPLY',math('MULTIPLY',fs.outputs[1],rough),-.45))
    out=n('OutputMaterial'); E=n('Emission'); nr=bevs.outputs[0]; bs=n('BsdfPrincipled')
    if k not in ('eye','eyew','glow'):
        b=n('Bump',Strength=bump,Distance=.012); L(h,b.inputs['Height']) if not isinstance(h,float) else 0; L(nr,b.inputs['Normal']); L(b.outputs[0],bs.inputs['Normal'])
    cb=n('CombineColor'); 
    for i,v in enumerate((em,rough,metal)): (L(v,cb.inputs[i]) if not isinstance(v,(int,float)) else setattr(cb.inputs[i],'default_value',v))
    im=n('TexImage'); N.active=im; m['h']=1
    return m,dict(out=out,E=E,bs=bs,c=c,orm=cb.outputs[0],im=im,L=L,vb=vb,vf=vf)
mats={}
for o in objs:
    k=o['k']
    if k not in mats: mats[k]=material(k)
    o.data.materials.append(mats[k][0])
act(objs[0]); [o.select_set(True) for o in objs]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active

# unsichtbare Innenflächen löschen: kein Strahl nach außen kommt frei
from mathutils.bvhtree import BVHTree
me=o.data; bv=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()); rg=np.random.default_rng(1); dr=rg.normal(size=(22,3)); dr/=np.linalg.norm(dr,axis=1,keepdims=True); hid=[]
for p in me.polygons:
    nn=np.array(p.normal); vs=[np.array(me.vertices[i].co) for i in p.vertices]; m=sum(vs)/len(vs); fr=False
    pts=[m]+[m+(v-m)*.93 for v in vs]+[m+((vs[i]+vs[i-1])/2-m)*.9 for i in range(len(vs))]+[m+(v-m)*.5 for v in vs]
    for q in pts:
        c0=Vector(q+nn*.002)
        for r in dr:
            r=r if r@nn>0 else -r
            if bv.ray_cast(c0,Vector(r+nn*.15),.45)[0] is None: fr=True; break
        if fr: break
    if not fr: hid.append(p.index)
print('verdeckt',len(hid),'von',len(me.polygons)); sel=np.zeros(len(me.polygons),bool); sel[hid]=1; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT'); me.polygons.foreach_set('select',sel); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT'); me.polygons.foreach_set('select',sel); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='FACE'); bpy.ops.object.mode_set(mode='OBJECT')
o.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.4,island_margin=.0,area_weight=.3); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
# Kopf bekommt mehr Texturfläche
hb=[i for i,b in enumerate(d['bones']) if b['n']=='head']; me=o.data; nl=len(me.loops); uv=np.empty(nl*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); vz=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',vz); vz=vz.reshape(-1,3); lv=np.empty(nl,'i4'); me.loops.foreach_get('vertex_index',lv); hz=d['bones'][hb[0]]['w'][1]
f=vz[lv].reshape(-1,3,3).mean(1)[:,2]>hz+.02; s=np.where(np.repeat(f,3),1.7,1.); uv*=s[:,None]; me.uv_layers[0].data.foreach_set('uv',uv.ravel())
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT') if False else 0; bpy.ops.uv.pack_islands(margin=3.5/TS,rotate=True,scale=True); bpy.ops.object.mode_set(mode='OBJECT')
print(ID,'Dreiecke',len(me.polygons),'Vorbereitet',round(time.time()-t0),'s',flush=True)
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=12; sc.cycles.use_denoising=False; sc.render.bake.margin=5; sc.render.bake.use_selected_to_active=False; act(o)
def bake(nm,typ,src=None):
    im=bpy.data.images.new(nm,TS,TS,float_buffer=False); im.colorspace_settings.name='sRGB' if nm[-1]=='c' else 'Non-Color'
    for m,g in mats.values():
        g['im'].image=im
        if src: g['L'](g[src],g['E'].inputs[0]); g['L'](g['E'].outputs[0],g['out'].inputs[0])
        else: g['L'](g['bs'].outputs[0],g['out'].inputs[0])
    bpy.ops.object.bake(type=typ,use_clear=True); im.filepath_raw=D+f'{ID}_{nm}.png'; im.file_format='PNG'; im.save(); print(nm,round(time.time()-t0),'s',flush=True)
bake('c','EMIT','c'); bake('o','EMIT','orm'); bake('n','NORMAL')
for k_ in SK:
    for _,g in mats.values(): g['vb'].layer_name='Col'+k_; g['vf'].layer_name='Fx'+k_
    bake(k_+'c','EMIT','c'); bake(k_+'o','EMIT','orm')
# ---- Ausgabe ----
me.uv_layers[0].data.foreach_get('uv',uv:=np.empty(nl*2,'f4')); uv=uv.reshape(-1,2); no=np.empty(nl*3,'f4'); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3); wt=np.zeros((len(me.vertices),nb))
gi={g.index:int(g.name) for g in o.vertex_groups}
for v in me.vertices:
    for g in v.groups: wt[v.index,gi[g.group]]=g.weight
top=np.argsort(-wt,1)[:,:4]; tw=np.take_along_axis(wt,top,1); tw/=np.maximum(tw.sum(1,keepdims=True),1e-6)
key=np.c_[lv,np.round(uv*4096),np.round(no*40)]; _,ui,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); pv=vz[lv[ui]]; nn=no[ui]
A4=np.array(d['A']).reshape(-1,4,4).transpose(0,2,1); bw=wt[lv[ui]]; bw/=bw.sum(1,keepdims=True); Mv=np.einsum('vb,bij->vij',bw,A4); iv=np.linalg.inv(Mv); yp=np.c_[pv[:,0],pv[:,2],-pv[:,1],np.ones(len(pv))]; yp=np.einsum('vij,vj->vi',iv,yp)[:,:3]; yn=np.c_[nn[:,0],nn[:,2],-nn[:,1]]; yn=np.einsum('vji,vj->vi',Mv[:,:3,:3],yn); yn/=np.linalg.norm(yn,axis=1,keepdims=True)
yp=np.nan_to_num(yp); yn=np.nan_to_num(yn)
np.savez(D+ID+'_m.npz',p=yp,n=yn,uv=uv[ui],i=inv.reshape(-1),s=top[lv[ui]],w=tw[lv[ui]]); print('Punkte',len(ui),'fertig',round(time.time()-t0),'s')
