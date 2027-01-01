# Monolith (Endboss Storm Pinnacle): uralte Wächterstatue, in schwebende Blöcke zerborsten, von Gold und Runenlicht gehalten. Kein Bein, Sturmkristalle als Krone, acht kreisende Runentafeln
from form import *
S={}
def T(n,*a,src=None,**k): S[n]=Ton(n,*a,**k); S[n].src=src; return S[n]
nz=lambda a:a/ln(a); U=V(.811,-.585,0); N=V(.585,.811,0); CO=V(0,1.750,.120); hd=lambda u,n=0,z=0:tuple(V(1.483,1.680,0)+U*u+N*n+V(0,0,z)); RA=rot(0,0,float(np.arctan2(U[1],U[0])))
_r=np.random.default_rng(7); _W=_r.normal(size=(9,3))*np.array([6.,9.,6.]); _F=_r.uniform(0,6.28,9)
def stein(q,d): # gemeißelte, verwitterte Fläche
    n_=np.sin(np.tensordot(q,_W.T,1)+_F).sum(-1); return np.where(np.abs(d)<.12,-.0045*np.clip(n_,-2,3),0).astype(F)
def krist(q,o,L,r,sp=.45,tw=0.):
    q=V(*q); o=nz(V(*o)); t1=nz(np.cross(o,V(.3,.2,1))); t2=np.cross(o,t1)
    def f(p): w=p-q; y=w@o; x=w@t1; z_=w@t2; h_=np.maximum.reduce([np.abs(x*np.cos(a+tw)+z_*np.sin(a+tw)) for a in (0,pi/3,2*pi/3)]); k=np.clip((y-L*(1-sp))/(L*sp),0,1); return np.maximum(h_-r*(1-k)*(1+.10*np.clip(y/L,0,1))-.002,np.maximum(-y-L*.15,y-L))*.72
    return custom(f,tuple(q+o*L*.45),L*.62+r)
def saeule(y0,y1,r0,r1,c=(0,-.05),n=6,tw=0.): # kantiger Kegelstumpf
    def f(p): x=p[...,0]-c[0]; z_=p[...,2]-c[1]; y=p[...,1]; h_=np.maximum.reduce([x*np.cos(a+tw)+z_*np.sin(a+tw) for a in np.arange(n)*2*pi/n]); r=r0+(r1-r0)*np.clip((y-y0)/(y1-y0),0,1); return smax(h_-r,np.maximum(y0-y,y-y1),.030)*.85
    return custom(f,(c[0],(y0+y1)/2,c[1]),(y1-y0)/2+max(r0,r1)*1.1)
# ---------- Stein ----------
s=T('haut','#767a9c',.0150,9500,True,.66,src='#4b4568',tau=.03); s.disp=stein
d=T('dunkelstein','#3d3868',.0150,6500,True,.70,src='#37325a',tau=.03); d.disp=stein
def brust(p):
    x=np.abs(p[...,0]); y=p[...,1]; z_=p[...,2]+.10; t=np.clip((y-1.45)/.75,0,1); t=t*t*(3-2*t); return smax(smax(smax(x-(.48+.30*t),np.abs(z_)-(.34+.10*t),.05),np.maximum(1.440-y,y-2.420),.05),(x+np.abs(z_)-(.66+.34*t))*.7071,.03)*.9
s.add(custom(brust,(0,1.93,-.1),1.05),'body',0).cut(ell(tuple(CO+V(0,0,.14)),(.400,.380,.46)),.05)
s.add(box((.370,2.390,-.10),(.300,.095,.400),.030,rot(0,0,-.16),.05),'body',.02)
d.add(ell((0,1.750,-.28),(.40,.38,.16)),'body',0).add(box((0,1.345,-.10),(.400,.075,.330),.03,None,.06),'body',0)
# Unterleib: schwebende Blöcke, nach unten spitz
s.add(saeule(.960,1.200,.310,.400),'hip',0); d.add(saeule(.690,.905,.225,.300,tw=.3),'hip',0); s.add(saeule(.440,.640,.135,.210,tw=.6),'hip',0)
for q,o,L,r in (((.480,.560,.140),(.3,1,.2),.17,.085),((.360,.820,-.400),(.2,1,-.5),.15,.075),((.300,.360,.330),(.1,1,.3),.13,.060),((.560,1.000,.000),(.3,1,0),.14,.070)): d.add(krist(q,o,L,r,.3,.4),'hip',0)
# Kopf: strenges Steingesicht
def kopf(p):
    x=np.abs(p[...,0]); y=p[...,1]; z_=p[...,2]-.10; t=np.clip((y-2.38)/.5,0,1); return smax(smax(smax(x-(.215+.095*t),np.abs(z_)-.290,.05),np.maximum(2.400-y,y-2.960),.04),(x+np.abs(z_)-(.43+.07*t))*.7071,.03)*.92
s.add(custom(kopf,(0,2.68,.10),.58),'head',0)
s.cut(ell((.145,2.650,.420),(.115,.066,.10),rot(0,.1,.30)),.02).add(box((.160,2.752,.372),(.175,.054,.090),.020,rot(0,.18,.34),.02),'head',.015)
s.add(custom(lambda p:smax(np.abs(p[...,0])-(.036+.34*np.clip(2.74-p[...,1],0,.2)*.5),smax(p[...,2]-(.415+.48*np.clip(2.74-p[...,1],0,.17)),np.maximum(2.560-p[...,1],p[...,1]-2.760),.02),.02),(0,2.66,.40),.16),'head',.015)
s.cut(box((0,2.500,.430),(.120,.016,.09),.008),.014).add(ell((.190,2.560,.330),(.075,.085,.060)),'head',.04)
d.add(custom(lambda p:smax(smax(np.abs(p[...,0])-(.185-.5*np.clip(2.455-p[...,1],0,.4)*.55),np.maximum(2.090-p[...,1],p[...,1]-2.440),.02),np.abs(p[...,2]-.400)-.065,.025),(0,2.28,.40),.30),'head',.01)
for y in (2.330,2.210): d.groove(box((0,y,.46),(.2,.001,.05),.001),.016,.014)
d.add(box((.315,2.640,.080),(.050,.190,.150),.02,rot(0,0,-.10),.03),'head',0)
# Arme
SC=V(1.000,2.060,0); s.add(box(tuple(SC),(.335,.300,.360),.04,RA,.11),'arm*',0); d.add(box(tuple(SC+V(-.02,.30,0)),(.215,.085,.270),.03,rot(0,0,-.35),.05),'arm*',.01)
d.add(box((1.300,1.825,0),(.130,.175,.185),.03,RA,.05),'arm*',0)
def unterarm(p): q=p-V(1.483,1.680,0); u=q@U; n_=np.abs(q@N); z_=np.abs(q[...,2]); r=.215+.20*np.clip(u/.55,0,1); return smax(smax(smax(n_-r,z_-r*1.05,.05),(n_+z_-r*1.55)*.7071,.03),np.maximum(-.020-u,u-.520),.04)*.9
s.add(custom(unterarm,hd(.25),.72),'fore*',0); d.add(custom(lambda p:(lambda u,n_,z_:smax(smax(np.maximum(n_,z_)-.300,(n_+z_-.47)*.7071,.03),np.maximum(.555-u,u-.640),.02))((p-V(1.483,1.680,0))@U,np.abs((p-V(1.483,1.680,0))@N),np.abs(p[...,2])),hd(.6),.45),'fore*',0)
faust(s,None,hd(.900),U,N,2.15)
# Risse
for P_ in ([(.560,2.300,.360),(.620,2.180,.380),(.560,2.060,.400),(.640,1.940,.360)],[(1.060,2.240,.370),(1.000,2.120,.380),(1.090,2.000,.380)],[(.090,2.920,.400),(.130,2.850,.400),(.100,2.800,.400)]): s.groove(tube(P_,[.001]*len(P_),9),.024,.018)
# ---------- Gold ----------
g=T('gold','#e4ae45',.0110,6200,True,.26,1,src='#e8b64a',tau=.02)
g.add(reif(tuple(CO+V(0,0,.205)),V(0,0,1),.400,.060,.8),'body',0)
for a in (.52,1.57,2.62): q=V(np.sin(a),np.cos(a),0); g.add(tube([tuple(CO+q*.400+V(0,0,.215)),tuple(CO+q*.34+V(0,0,.34)),tuple(CO+q*.235+V(0,0,.40))],[.040,.032,.006],9),'body',0)
for a in (0,1.05,2.09,3.14): g.add(box(tuple(CO+V(np.sin(a)*.400,np.cos(a)*.400,.235)),(.050,.050,.030),.012,rot(0,0,-a),.015),'body',0)
g.add(custom(lambda p:smax(np.abs(brust(p)/.9-.006)-.020,np.abs(p[...,1]-2.270+.06*0)-.032,.01),(0,2.27,-.1),.95),'body',0).add(reif((0,1.345,-.10),V(0,1,0),.385,.045,.8),'body',0)
for y,r in ((1.085,.395),(.800,.285),(.545,.188)): g.add(saeule(y-.020,y+.020,r+.012,r+.020,tw={1.085:0,.800:.3,.545:.6}[y]),'hip',0)
for u,r in ((.060,.262),(.440,.412)): g.add(custom(lambda p,u=u,r=r:(lambda a,n_,z_:smax(np.abs(smax(smax(n_-r,z_-r*1.05,.05),(n_+z_-r*1.55)*.7071,.03))-.022,np.abs(a-u)-.032,.01))((p-V(1.483,1.680,0))@U,np.abs((p-V(1.483,1.680,0))@N),np.abs(p[...,2])),hd(u),.58),'fore*',0)
g.add(custom(lambda p:smax(np.abs(box(tuple(SC),(.335,.300,.360),.04,RA,.11)[0](p)-.004)-.022,np.abs((p-SC)@U-.155)-.034,.01),tuple(SC),.60),'arm*',0)
g.add(custom(lambda p:smax(np.abs(kopf(p)/.92-.006)-.020,np.abs(p[...,1]-2.880)-.036,.01),(0,2.88,.1),.48),'head',0).add(box((0,2.890,.395),(.060,.080,.030),.012,rot(0,0,pi/4),.02),'head',0)
for x,zz,L in ((.235,.200,.30),(.300,.000,.36)): g.add(tube([(x,2.890,zz),(x*1.18,2.890+L*.55,zz-.03),(x*1.20,2.890+L,zz-.08)],[.052,.036,.004],9),'head',0)
for y in (2.400,2.120): g.add(box((0,y,.445),(.150 if y>2.3 else .085,.018,.040),.010),'head',0)
# ---------- Runenlicht ----------
gl=T('glut','#7d3cff',.0100,3400,True,.25,0,1.0,src='#9a7bff')
def rune(c,R,s_,Q,bo): # Zeichen aus Strichen auf einer Fläche
    for a,b_ in Q: gl.add(cap(tuple(V(*c)+R@V(a[0]*s_,a[1]*s_,0)),tuple(V(*c)+R@V(b_[0]*s_,b_[1]*s_,0)),.0165),bo,0)
R1=(((0,-1),(0,1)),((0,1),(.6,.4)),((0,.2),(.6,-.4))); R2=(((-.4,-1),(-.4,1)),((-.4,1),(.5,.1)),((.5,.1),(-.4,-.3))); R3=(((0,-1),(0,1)),((-.5,.5),(0,1)),((.5,.5),(0,1)),((-.5,-.2),(.5,.2)))
rune(tuple(SC+V(-.01,0,.362)),RA@rot(0,0,pi/2),.165,R3,'arm*'); rune(hd(.250,0,.338),RA@rot(0,0,pi/2)@rot(-.36,0,0),.130,R2,'fore*'); rune((.560,1.870,.318),rot(0,.0,0),.120,R1,'body')
gl.add(ell((.145,2.650,.372),(.078,.036,.030),rot(0,.1,.30)),'head',0)
for P_ in ([(.560,2.300,.325),(.620,2.180,.335),(.560,2.060,.330),(.640,1.940,.300)],[(1.060,2.240,.340),(1.000,2.120,.345),(1.090,2.000,.345)]): gl.add(tube(P_,[.004,.016,.016,.004][:len(P_)] if len(P_)==4 else [.004,.018,.004],9),'body' if P_[0][0]<.9 else 'arm*',0)
for y,r in ((.930,.235),(.665,.160)): gl.add(ell((0,y,-.05),(r,.055,r)),'hip',0)
gl.add(krist((0,.400,-.05),(0,-1,0),.380,.105,.8),'hip',0)
ke=T('kern','#ffae2e',.0110,1300,False,.2,0,1.5,src='#ffd27a'); ke.add(krist(tuple(CO-V(0,.05,0)),(0,1,0),.300,.170,.85,.3),'core',0).add(krist(tuple(CO+V(0,.05,0)),(0,-1,0),.300,.170,.85,.3),'core',0)
kr=T('kernring','#e8b64a',.0095,1500,False,.26,1,src='#e8b64a'); kr.add(reif(tuple(CO),nz(V(.5,.8,.3)),.275,.026),'core',0).add(reif(tuple(CO),nz(V(-.6,.5,.6)),.315,.024),'core',0)
# ---------- Sturmkristalle ----------
ei=T('sturm','#8a55ff',.0110,4200,False,.10,.1,.22,src='#9a7bff')
for q,o,L,r in (((0,2.930,.040),(0,1,-.05),.70,.100),((.115,2.920,-.060),(.22,1,-.16),.52,.082),((-.125,2.920,-.040),(-.25,1,-.12),.48,.080),((.030,2.920,-.170),(.06,1,-.42),.42,.076)): ei.add(krist(q,o,L,r,.5,r*9),'head',0)
for sd in (1,-1):
    for q,o,L,r in (((.960,2.360,.060),(.10,1,.16),.46 if sd>0 else .30,.100),((1.110,2.300,-.110),(.50,1,-.25),.36 if sd>0 else .42,.085),((.830,2.380,-.140),(-.18,1,-.35),.28,.076)): ei.add(krist((sd*q[0],q[1],q[2]),(sd*o[0],o[1],o[2]),L,r,.5,r*11),'arm'+'LR'[sd<0],0)
    for q,o,L,r in ((hd(.200,.300,-.060),(.35,1,-.3),.26,.066),(hd(.330,.360,.060),(.55,1,.2),.20,.056)): ei.add(krist((sd*q[0],q[1],q[2]),(sd*o[0],o[1],o[2]),L,r,.5,.4),'fore'+'LR'[sd<0],0)
# ---------- kreisende Runentafeln ----------
ta=T('tafel','#565480',.0125,3800,False,.68,src='#37325a'); ta.disp=stein; tg=T('tafelgold','#e4ae45',.0100,2000,False,.26,1,src='#ffd27a'); tr=T('tafelrune','#7d3cff',.0090,1600,False,.25,0,1.0,src='#9a7bff')
for i in range(8):
    a=i*pi/4; o=V(np.sin(a),0,np.cos(a)); R=rot(0,a,.10*(-1)**i); c=V(0,1.750+.05*(-1)**i,0)+o*1.740; k=1. if i%2==0 else .82
    ta.add(custom(lambda p,R=R,c=c,k=k:(lambda q:smax(smax(poly2(q[...,0],q[...,1],[(-.19,-.26),(.17,-.28),(.20,.16),(.02,.33),(-.18,.20)]),np.abs(q[...,2])-.060,.02),(poly2(q[...,0],q[...,1],[(-.19,-.26),(.17,-.28),(.20,.16),(.02,.33),(-.18,.20)])+np.abs(q[...,2])-.030)*.7071,.01))(((p-c)@R)/k)*k,tuple(c),.42*k),'ring',0)
    for t_ in (R1,R2,R3,R2)[i%4]: tr.add(cap(tuple(c+R@V(t_[0][0]*.13*k,t_[0][1]*.15*k,.066*k)),tuple(c+R@V(t_[1][0]*.13*k,t_[1][1]*.15*k,.066*k)),.019),'ring',0)
    tg.add(tube([tuple(c+R@V(x*k,y*k,.050*k)) for x,y in ((-.18,-.20),(0,-.235),(.165,-.215))],[.026]*3,6),'ring',0)
# Kopf um ein Viertel größer: ausdrucksstark auch aus der Spielkamera
KP=V(0,2.400,.060); KG=1.25
for t in S.values():
    for i,(op,(f,c,R),k,b_) in enumerate(t.o):
        if b_=='head' or (op in '-g' and c[1]>2.45 and abs(c[0])<.25 and c[2]>0): t.o[i]=(op,(lambda p,f=f:f((p-KP)/KG+KP)*KG,(c-KP)*KG+KP,R*KG),k,b_)
# ---------- Bemalung ----------
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1)
    if n in('haut','dunkelstein','tafel'): c=lay(c,np.clip(up,0,1)*.50,(1.45,1.42,1.28)); c=lay(c,np.clip(-up,0,1)*.50,(.52,.48,.74)); c=lay(c,blob(p,tuple(CO+V(0,0,.1)),(.55,.55,.5),0)*.55,(1.75,1.35,.95)); c=lay(c,blob(p,(.181,2.712,.45),(.16,.10,.12))*.5,(1.0,.8,1.6))
    elif n in('gold','kernring','tafelgold'): c=lay(c,np.clip(up,0,1)*.35,(1.08,1.2,1.6)); c=lay(c,np.clip(-up,0,1)*.5,(.76,.50,.45))
    elif n=='sturm': h_=np.clip((np.sin(p@V(9,5,7))*.25+.25)[:,None]+up*.4,0,1); c=lay(c,h_,(1.5,1.6,1.05)); c=lay(c,np.clip(up,0,1)*.5,(1.35,1.3,1.1)); c=lay(c,np.clip(-up,0,1)*.45,(.55,.50,.95))
    return c
OFFEN={'haut','dunkelstein','tafel'}
STOFF=dict(haut='stein',dunkelstein='stein',tafel='stein',gold='gold',kernring='gold',tafelgold='gold',glut='glut',kern='glut',tafelrune='glut',sturm='glatt')
DICHTE=dict(tafel=.7,dunkelstein=.85,kern=.6,kernring=.6)
wichtig=lambda p:(p[:,1]>2.08)&(p[:,1]<3.1)&(np.abs(p[:,0])<.44)&(p[:,2]>.20)&(p[:,2]<.8)
SCHATTEN=(.14,.10,.30)
