# Cabin as its own package: grip, cabin with hanger, two sliding door leaves. Origin = rope centre at the grip.
klemme(part("SM_Gondel_Klemme",ST)); kabine(part("SM_Gondel_Kabine",ST))
for i,s in enumerate((-1,1)):
    f_=lambda f,s=s:Matrix.Translation((s*TH*max(0,(f-.2)/.8),-.075*min(1,f/.2),0)); tuer(beweglich(f"SM_Gondel_Tuer_{i+1}",ST,f_(0.),f_),s)
FZ_=GZ-GB+.20; sk=part("SM_Gondel_Ski",ST); sk.pose=Matrix.Translation((0,SKI_Y[6],FZ_-SKI_T)); ski(sk)                                     # example pair, standing in socket 7
for i in (8,): q=part(f"Vorschau_Ski_{i}",PREV); q.vorschau=1; q.kc=PREV; q.M=Matrix.Translation((0,SKI_Y[i],FZ_-SKI_T)); ski(q); q.M=Matrix()
bo=part("Vorschau_Boden",PREV); bo.vorschau=1; bo.kc=PREV; bo.box((-14,-14,-4.75),(14,14,-4.62),"M_Sichtbeton"); [strip(bo,x,y,3.4,3.,1) for x in (-3,0,3) for y in (-3,3)]
CAMS=[("Gondel_Ringe",(.12,.25,-2.72),(.56,-.10,-2.72),30),("Gondel_Tuerkopf",(-.9,-2.5,-2.15),(.05,-1.0,-2.45),30),("Gondel_Ruecken",(3.2,-1.6,-2.7),(.9,.1,-3.35),40),("Gondel_Ski",(-.10,-.95,-2.62),(.02,.45,-3.75),17),("Gondel_Boden",(0,-.85,-2.75),(0,.15,-4.14),24),("Gondel_Sitz",(.10,-.42,-3.02),(.80,.10,-3.55),26),("Gondel_Innen",(-.05,-.98,-2.75),(.10,.9,-3.35),15),("Gondel_Innen_Tuer",(-.22,.90,-2.80),(-.12,-1.,-3.35),15),("Gondel_Offen",(-1.5,-3.6,-2.9),(0,0,-3.2),32),("Gondel_Schraeg",(-4.3,-5.0,-2.75),(0,-.1,-2.55),29),("Gondel_Seite",(-6.6,0,-2.9),(0,0,-2.45),32),("Gondel_Klemme",(-1.7,-1.5,-.55),(0,-.1,-.75),32)]; SUN=(50,0,-60)
LOOK=dict(sonne=4.8,weich=.01,farbe=(1,.96,.90),wolken=(.4,2.2,0),horizont=(.76,.84,.94),zenit=(.10,.25,.60),w0=.50,himmel=1.05,belichtung=-.05,kontrast="AgX - Medium High Contrast",dunst=[2500,.90,.91,.90])
