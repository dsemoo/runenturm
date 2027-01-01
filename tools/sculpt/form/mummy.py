# Mummy (Gegner): schlecht gewickelte Mumie. Ein Glubschauge zwischen den Binden, eins glüht im Dunkeln; Goldkragen, Skarabäus-Amulett, lose Enden
from mob import *
S,T=neu(); EB=(.594,.885,0); H=(.800,.738,0); U,N=arm(EB,H); SH=(.345,1.055,0); E=V(.096,1.405,.205); ER=.062
k=T('haut','#3e8a8c',.0078,3600,True,.55,src='#b0a078',tau=.03) # verdorrte Haut unter den Binden
k.add(ell((0,1.400,-.005),(.222,.215,.210)),'head').add(ell((0,.930,0),(.315,.270,.225)),'body').add(ell((0,.720,.010),(.265,.210,.215)),'body',.10).add(cap((0,1.1,0),(0,1.24,0),.120),'body',.04)
k.add(ell(SH,(.120,.115,.118)),'arm*',.05).add(cap(SH,EB,.094,.082),'arm*',.05).add(cap(EB,tuple(V(*H)-U*.06),.082,.072),'fore*',.03); faust(k,None,H,U,N,.62)
k.add(tube([(.146,.540,0),(.178,.400,.010),(.187,.284,0)],[.120,.100,.088],7),'leg*',.05).add(cap((.187,.29,0),(.190,.10,0),.086,.076),'shin*',.03).add(tube([(.190,.060,-.060),(.198,.055,.080),(.208,.048,.200)],[.078,.088,.090],8,((0,1,0),.64)),'shin*',.02)
for x in (-.052,0,.052): k.add(ell((.208+x,.040,.262-abs(x)*.4),(.028,.028,.048)),'shin*',.01)
k.cut(ell((-.0+.096,1.405,.235),(.082,.074,.08)),.014)
b=T('binde','#f2dcae',.0066,15000,False,.8,src='#e4d8b8'); b2=T('binde2','#d9b582',.0066,7000,False,.8,src='#d0c098')
# Kopf: schräge Lagen, Augenschlitz bleibt frei
def kopf(y0,h,kx,kz,t=.016,r=1.): # Lage um den Kopf, folgt dem Schädel
    C=V(0,1.400,-.005)
    def f(p): q=(p-C)/V(.222,.215,.210); l=np.sqrt((q*q).sum(-1)); return smax(np.abs(l-1.05*r)*.21-t,np.abs(p[...,1]-y0-kx*p[...,0]-kz*p[...,2])-h,.007)*.8
    return custom(f,(0,y0,0),.30)
for i,(y_,h,kx,kz,w) in enumerate(((1.585,.040,.30,.05,b),(1.540,.036,-.22,.10,b2),(1.505,.034,.16,.06,b),(1.285,.034,-.18,-.05,b),(1.245,.034,.22,.10,b2),(1.205,.034,-.12,.0,b))): w.add(kopf(y_,h,kx,kz),'head',.003)
b.add(smaxp:=kopf(1.395,.15,0,0,.014),'head',.003); b.cut(box((0,1.400,.24),(.215,.062,.20),.03,rot(0,0,.06)),.012); b.cut(ell((.03,1.300,.25),(.085,.020,.10),rot(0,0,.15)),.008)
b2.add(custom(lambda p:smax(np.abs(np.sqrt((((p-V(0,1.4,-.005))/V(.222,.215,.210))**2).sum(-1))-1.13)*.21-.013,np.abs(p[...,1]-1.43-.95*p[...,0])-.030,.007)*.6,(0,1.4,0),.32),'head',.003); b2.cut(ell((-.096,1.400,.25),(.074,.050,.09)),.012)
auge_=T('auge','#fff8ee',.0050,700,False,.05,0,.3); EE=V(.096,1.405,.205); auge_.add(ell(tuple(EE),.066),'head'); k.add(lid(EE,.066,1,.022,(-.35,1,0),.016),'head',.008).add(lid(EE,.066,0,.050,None,.016),'head',.008)
g=T('glut','#3af2dc',.0056,500,False,.1,0,1.,src='#4af0e0'); g.add(ell((-.098,1.400,.196),(.040,.032,.026)),'head',0); T('dunkel','#101a2c',.0064,400,False,.6,src='#1a121e').add(ell((-.098,1.402,.165),(.070,.052,.045)),'head',0)
z=T('zahn','#fff2c8',.0052,400,False,.3,src='#ffffff')
for x,h in ((-.035,.018),(.005,.022),(.050,.016),(.085,.020)): z.add(box((x,1.300+.15*(x-.03)+.006,.212-.3*abs(x)),(.013,h,.010),.005,rot(0,0,.1)),'head',0)
# Rumpf und Glieder
for i,y_ in enumerate((1.150,1.085,1.015,.945,.875,.805,.735,.665)):
    R_=.335-.9*(y_-.93)**2-(.10 if i==0 else 0); (b if i%3 else b2).add(band((0,y_,.002),R_,R_*.735,.040,.016,((.22 if i%2 else -.18),.06*(-1)**i)),'body',.003)
b.add(band((0,.600,.005),.262,.222,.050,.018,(.10,0)),'hip',.003).add(band((0,.530,.005),.250,.210,.040,.016,(-.14,.05)),'hip',.003)
for sd in (-1,1):
    L='LR'[sd<0]; m=lambda q:(sd*q[0],q[1],q[2]); wickel(b,m((.37,1.037,0)),m(EB),.120,.098,4,'arm'+L,ph=sd); wickel(b2 if sd<0 else b,m(tuple(V(*EB)+U*.02)),m(tuple(V(*H)-U*.07)),.096,.084,3,'fore'+L,ph=sd+2)
    wickel(b,m((.155,.500,.004)),m((.184,.310,.004)),.128,.104,3,'leg'+L); wickel(b2 if sd>0 else b,m((.187,.290,0)),m((.190,.120,0)),.102,.092,3,'shin'+L)
    b.add(custom(lambda p,sd=sd:smax(np.abs(np.sqrt(((p[...,0]-sd*.200)/.104)**2+((p[...,1]-.055)/.074)**2)-1)*.085-.012,np.abs(p[...,2]-.100-.3*(p[...,1]-.05))-.050,.007)*.85,(sd*.20,.06,.1),.16),'shin'+L,.003)
# lose Enden
for q,o,bo,L,n_ in (((-.64,.79,-.05),(-.25,-1,-.3),'foreR',.34,(0,.2,1)),((.66,.80,-.04),(.10,-1,-.35),'foreL',.26,(0,.2,1)),((.10,1.55,-.18),(.35,-.55,-1),'head',.34,(1,.2,.3)),((-.22,.58,-.16),(-.3,-1,-.5),'hip',.34,(.3,0,1)),((.06,.86,.262),(.25,-1,.35),'body',.22,(0,.2,1))):
    q=V(*q); o=nz(V(*o)); nn=nz(V(*n_)); (b if L>.3 else b2).add(tube([tuple(q),tuple(q+o*L*.35+nn*.03),tuple(q+o*L*.7-nn*.02),tuple(q+o*L+nn*.03)],[.034,.040,.038,.020],10,(tuple(nn),.28)),bo,.004)
# Goldkragen und Amulett
go=T('gold','#ffc63a',.0068,3400,False,.22,1,src='#ffc84a'); bl=T('lapis','#2a78ff',.0060,1100,False,.15,0,.15,src='#2ac8b8')
def kr(p): a=np.arctan2(p[...,0]/.34,p[...,2]/.26); l=np.sqrt((p[...,0]/.34)**2+((p[...,2])/.26)**2); y_=1.200-.155*np.clip(l-.52,0,1); return smax(np.abs(p[...,1]-y_)-.014-.006*np.cos(l*46),smax(l-1.08,.50-l,.02)*.26,.008)*.8
go.add(custom(kr,(0,1.15,0),.42),'body',0)
for i in range(13): a=i/13*2*pi; bl.add(ell((np.sin(a)*.318,1.148,np.cos(a)*.243),(.024,.018,.022)),'body',0)
q=V(0,.985,.268); go.add(ell(tuple(q),(.076,.086,.022)),'body',0); bl.add(ell(tuple(q+V(0,-.008,.018)),(.046,.054,.024)),'body',0).add(ell(tuple(q+V(0,.050,.016)),(.030,.020,.016)),'body',.004).groove(cap(tuple(q+V(0,.04,.045)),tuple(q+V(0,-.07,.040)),.004),.006,.004)
for sd in (-1,1): go.add(feder(tuple(q+V(sd*.05,.0,0)),(sd,.35,-.15),(0,0,1),.15,.034,.35,.1),'body',.006); go.add(reif(tuple(V(sd*H[0],H[1],0)-V(sd*U[0],U[1],0)*.085),(sd*U[0],U[1],0),.090,.018),'fore'+'LR'[sd<0],0)
def mal(n,p,no,c,skin=''):
    y=p[:,1:2]; up=no[:,1:2]; q=np.clip(up*.5+.5,0,1); x=np.abs(p[:,:1]); z_=p[:,2:3]
    if n in('binde','binde2'): c=lay(c,(1-q)*.45,(.66,.56,.62)); k=np.clip(np.sin(p[:,:1]*19+1)*np.sin(y*23)*np.sin(z_*21+2)*2.4-.6,0,1); c=lay(c,k*.5,(.62,.50,.42)); c=lay(c,np.clip(np.sin(y*330),0,1)*.10,(.7,.62,.6))
    elif n=='haut': c=lay(c,(1-q)*.4,(.6,.55,.7))
    elif n=='zahn': c=lay(c,(1-q)*.3,(.8,.6,.4))
    return c
auge=lambda p:augen(p,EE,.066,'#2ad8c0',(-.05,-.05,1),.14)
OFFEN={'binde','binde2','gold'}
STOFF=dict(haut='haut',binde='stoff',binde2='stoff',glut='glut',dunkel='haut',zahn='horn',gold='gold',lapis='glatt')
DICHTE=dict(auge=1.5,dunkel=.5)
wichtig=lambda p:(p[:,1]>1.26)&(p[:,1]<1.52)&(np.abs(p[:,0])<.20)&(p[:,2]>.10)
SCHATTEN=(.16,.10,.20)
