# Action-Haltungen für die Menübilder: Gelenk -> Drehung (x,y,z) in Radiant, wie im Spiel. Arm x- = nach vorn heben, z+ = links nach außen, Ellenbogen x- = anwinkeln, Kopf x- = hoch, hip y+ = dreht zur eigenen Linken
# cam: (seitlich, Höhe) in Grad, nah: Kameraabstand (kleiner = mehr Tiefe), ab: unterhalb dieser Höhe darf das Bild abschneiden, pw: Ausschnitt des Porträts
P=dict(
gnome=dict(hip=(.10,.40,-.16),body=(.14,.20,-.06),head=(-.12,-.42,.20),armR=(-.95,.05,-.62),foreR=(-.35,0,0),wep=(1.00,-.28,0),armL=(-2.1,0,.70),foreL=(-.9,0,0),legL=(-.85,0,.22),shinL=(.75,0,0),legR=(.45,0,-.28),shinR=(.25,0,0),cam=(14,-3)),
 shield=dict(wep=(.35,.1,0),hip=(.10,.50,.06),body=(.14,.30,0),head=(-.12,-.60,.08),armL=(-1.25,.1,.30),foreL=(-.65,0,0),armR=(-1.95,0,-.85),foreR=(-.35,0,0),legL=(-.7,0,.1),shinL=(.6,0,0),legR=(.5,0,-.2),cam=(6,-2)),
 mage=dict(hip=(.15,.20,.10),body=(.15,.10,0),head=(-.42,.42,-.12),armL=(-.7,0,1.35),foreL=(-.6,0,0),armR=(-.5,0,-1.35),foreR=(-.7,0,0),wingL=(0,-.35,.35),wingR=(0,.35,-.35),legL=(-.9,0,.25),shinL=(1.0,0,0),legR=(.2,0,-.25),shinR=(.9,0,0),tl=(.1,-.9,0),tl2=(.3,-.6,0),cam=(-4,0)),
 knight=dict(wep=(-.10,-.35,0),hip=(.08,-.45,-.05),body=(.20,-.30,.05),head=(-.14,.60,-.08),armR=(-2.15,0,-.85),foreR=(-.35,0,0),armL=(-1.15,-.1,.40),foreL=(-.55,0,0),legL=(-.65,0,.15),shinL=(.5,0,0),legR=(.5,0,-.2),cape=(.60,0,.25),cape2=(.45,0,.2),cam=(-6,-5)),
 archer=dict(wep=(1.55,0,.25),hip=(.05,-.95,.04),body=(.02,-.20,0),head=(.02,.80,-.08),armL=(-1.45,.55,.70),foreL=(-1.9,0,0),off=(0,0,0),armR=(-1.5,.10,-.10),foreR=(-.05,0,0),legL=(-.3,0,.1),legR=(.3,0,-.1),cam=(-2,2)),
 brokk=dict(wep=(0,-.2,0),hip=(.10,.35,.06),body=(.22,.40,-.05),head=(-.12,-.60,.12),armR=(-2.35,0,-.75),foreR=(-.55,0,0),armL=(-1.45,-.1,.25),foreL=(-.20,0,0),legL=(-.7,0,.2),shinL=(.5,0,0),legR=(.5,0,-.2),cam=(2,-5)),
 nia=dict(hip=(.15,.30,.14),body=(.20,.15,.05),head=(-.10,-.35,-.14),armL=(-1.9,.1,.55),foreL=(-.3,0,0),armR=(-1.0,0,-.75),foreR=(-1.0,0,0),sp0L=(-.5,0,.5),sp0R=(-.25,0,-.3),cam=(8,0)),
 tilda=dict(hip=(.10,-.35,.16),body=(.05,-.10,.08),head=(-.02,.3,-.18),armR=(-1.5,.1,-.30),foreR=(-.15,0,0),armL=(-.5,0,1.3),foreL=(-.7,0,0),wingL=(0,-.35,.15),wingR=(0,.10,-.15),legL=(-.7,0,0),shinL=(1.3,0,0),legR=(.3,0,0),shinR=(.9,0,0),cam=(-12,0)),
 oskar=dict(hip=(.06,.3,.05),body=(-.05,.25,0),head=(-.10,-.45,.08),armL=(-2.3,0,.75),foreL=(-.4,0,0),armR=(-1.45,.1,-.25),foreR=(-.15,0,0),legL=(-.6,0,.2),shinL=(.5,0,0),legR=(.4,0,-.2),cam=(6,-5)),
 rurik=dict(wep=(-.35,.25,0),hip=(.08,-.30,-.06),body=(.10,-.20,0),head=(-.05,.45,0),armR=(-1.05,0,-.75),foreR=(-.55,0,0),armL=(-1.5,-.1,.25),foreL=(-.15,0,0),legL=(-.6,0,.15),shinL=(.5,0,0),legR=(.45,0,-.15),cam=(-6,-4)),
 kaz=dict(hip=(.05,.35,.12),body=(.08,.25,.05),head=(-.05,-.50,.16),armR=(-2.3,0,-.85),foreR=(-.45,0,0),armL=(-1.35,0,.45),foreL=(-.35,0,0),legL=(-1.1,0,.1),shinL=(1.0,0,0),legR=(.35,0,-.1),cam=(8,-2)),
 yuki=dict(hip=(.20,-.45,.08),body=(.30,-.15,0),head=(-.34,.55,-.10),armR=(-1.55,.1,-.35),foreR=(-.15,0,0),armL=(.2,0,1.1),foreL=(-.9,0,0),legL=(-1.0,0,.1),shinL=(.8,0,0),legR=(.7,0,-.1),shinR=(.5,0,0),tl=(.5,.3,0),cam=(-10,-2)),
 grimm=dict(hip=(0,-.25,.06),body=(.18,-.15,.08),head=(-.10,.35,-.10),armR=(-1.5,.1,-.35),foreR=(-.10,0,0),armL=(-1.9,.1,.80),foreL=(-.7,0,0),cam=(-10,0)),
 freya=dict(wep=(0,-.2,0),hip=(.08,.40,.05),body=(.14,.30,0),head=(-.14,-.60,.08),armR=(-2.3,0,-.80),foreR=(-.5,0,0),armL=(-1.4,0,.30),foreL=(-.25,0,0),legL=(-.65,0,.15),shinL=(.5,0,0),legR=(.5,0,-.2),cape=(.5,0,.2),cape2=(.35,0,.15),cam=(4,-4)),
 zara=dict(hip=(.0,.40,.16),body=(.0,.2,.08),head=(-.03,-.50,-.05),armL=(-1.5,-.05,.25),foreL=(-.15,0,0),armR=(.35,0,-.65),foreR=(-1.7,0,0),legL=(-1.5,0,.35),shinL=(.35,0,0),legR=(.15,0,-.1),shinR=(.25,0,0),tl=(.2,.5,0),cam=(8,-2)),
 bjorn=dict(wep=(0,-.25,0),hip=(.08,-.35,-.05),body=(.22,-.30,0),head=(-.12,.50,-.08),armR=(-2.05,0,-1.15),foreR=(-.30,0,0),armL=(-1.35,0,.35),foreL=(-.30,0,0),legL=(-.65,0,.2),shinL=(.5,0,0),legR=(.5,0,-.2),cam=(-5,-5)),
)
