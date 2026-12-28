# Valley station: white glass box on stilts above a planted forecourt. Levels: plaza 0, entrance terrace 4, platform 9 (metres).
E,F,C,RT=4.,9.,13.7,15.0; LX,WY=84.,15.
k=part("SM_Tal_Kasten",ST); st=part("SM_Tal_Stuetzen",ST); fo=part("SM_Tal_Eingang",ST); vp=part("SM_Tal_Vorplatz",ST); inn=part("SM_Tal_Einrichtung",ST); sg=part("SM_Tal_Schilder",ST); dg=part("SM_Tal_Gruendach",ST)
S1,S2=(24,32.4,8.4,11.6),(41,49.4,1.6,4.4); TU="TUER"; KG="M_GlasKlar"
# ---- box: floor, ceiling, walls, panel facade
[k.floor(*q_,F,.35,"M_Fliesen","M_Weiss",h_,"M_Weiss") for q_,h_ in (((0,17.05,.3,3.45),[]),((0,17.05,11.55,WY-.3),[]),((17.05,LX,.3,WY-.3),[S1,S2]))];      # the cabin lane is sunken, see fahrspur
k.floor(0,LX,0,WY,8.3,.10,"M_Weiss","M_StahlDunkel",[S1,S2],"M_Weiss",col=False)
fl=lambda a,b,c,d:[(a,-c),(a,-d),(b,-d),(b,-c)]
[platten(k,(0,0,8.2),X,-Y,-Z,fl(*q_),2.4,1.2,.012,.02,.003,"M_Alublech","M_Schwarz",0.) for q_ in ((0,13,0,WY),(13,37,0,1.4),(13,37,13.2,WY),(37,S2[0],0,WY),(S2[0],S2[1],0,S2[2]),(S2[0],S2[1],S2[3],WY),(S2[1],LX,0,WY))]      # soffit from single aluminium sheets
for i in range(17):
    for y in (.7,14.3):
        x=2.4+i*4.8; k.cyl((x,y,8.18),(x,y,8.165),.11,20,"M_StahlDunkel"); k.cyl((x,y,8.165),(x,y,8.160),.085,20,"M_LichtWeiss")
for a,b,c,d in (S1,S2):                                                    # lining of the stair openings
    for q0,q1 in (((a,c-.05,8.18),(b,c,F)),((a,d,8.18),(b,d+.05,F)),((a-.05,c,8.18),(a,d,F)),((b,c,8.18),(b+.05,d,F))): k.box(q0,q1,"M_Weiss")
k.floor(0,LX,.3,WY-.3,14.6,.9,"M_Beton","M_Decke",side="M_Weiss"); 
# ---- glass wedge after the reference: roof rises towards the valley, front leans outwards to a sharp corner
fd=part("SM_Tal_Fassadendetails",ST); VX,ZV,ZH,ZU=-3.2,19.2,15.25,8.0; GH=[1.05,5.7]
SEITE=[(0,0),(LX,0),(LX,ZH-ZU),(VX,ZV-ZU)]
for y,n in ((0.,-Y),(WY,Y)):
    glashaut(k,(0,y,ZU),X,Z,n,SEITE,GH); k.col_box((0,min(y,y-n.y*.3),F-.7),(LX,max(y,y-n.y*.3),14.6))
    fd.fbox((0,y,0),X,Z,n,(.05,ZU-.10,-.06),(LX-.05,ZU-.085,-.01),"M_LichtWeiss",0)                    # light line under the lower edge
glashaut(k,(LX,0,ZU),Y,Z,X,[(0,0),(WY,0),(WY,ZH-ZU),(0,ZH-ZU)],GH,bw=2.5); k.col_box((LX-.3,0,F-.7),(LX,WY,14.6))
VF=V((VX,0,ZV-ZU)); VL=VF.length; VF=VF/VL; NF=V((-VF.z,0,VF.x)); PY0,PY1,PZ0,PZ1=2.5,12.5,8.35,14.25; vz=lambda z:(z-ZU)/VF.z
glashaut(k,(0,WY,ZU),-Y,VF,NF,[(0,0),(WY,0),(WY,VL),(0,VL)],[vz(ZU+q) for q in GH]+[vz(16.6)],[[(WY-PY1,vz(PZ0)),(WY-PY0,vz(PZ0)),(WY-PY0,vz(PZ1)),(WY-PY1,vz(PZ1))]],bw=2.5,matt=.08)
PX=-2.35                                                                     # deep portal frame, raw concrete inside, sharp white edge
for q0,q1 in (((PX,PY0,PZ0),(.3,PY0+.35,PZ1)),((PX,PY1-.35,PZ0),(.3,PY1,PZ1)),((PX,PY0+.35,PZ1-.4),(.3,PY1-.35,PZ1)),((PX,PY0+.35,PZ0),(.0,PY1-.35,F+GRUBE-.03))): k.box(q0,q1,"M_Sichtbeton"); k.col_box(q0,q1)
for q0,q1 in (((PX-.06,PY0-.06,PZ0-.06),(PX+.02,PY0+.10,PZ1+.06)),((PX-.06,PY1-.10,PZ0-.06),(PX+.02,PY1+.06,PZ1+.06)),((PX-.06,PY0+.10,PZ1-.10),(PX+.02,PY1-.10,PZ1+.06)),((PX-.06,PY0+.10,PZ0-.06),(PX+.02,PY1-.10,PZ0+.10))): k.box(q0,q1,"M_Weiss")
for y in (PY0+.36,PY1-.40): fd.box((-.3,y,F),(-.26,y+.04,PZ1-.42),"M_LichtWeiss")
fd.box((-.3,PY0+.4,PZ1-.45),(-.26,PY1-.4,PZ1-.41),"M_LichtWeiss")
for a_,b_ in ((3.0,3.25),(5.8,9.2),(11.75,12.0)): k.rail([(.35,a_,F),(.35,b_,F)],1.1,"M_Stahl",1.5,3)
for a_,b_ in ((.35,PY0+.1),(PY1-.1,WY-.35)): k.rail([(.35,a_,F),(.35,b_,F)],1.1,"M_Stahl",1.2,3)
DU=V((LX+.25-(VX-.25),0,(ZH-ZV)*(LX+.25-(VX-.25))/(LX-VX))); DL=DU.length; DU=DU/DL
glasdach(dg,(VX-.25,-.2,ZV+.30+.25*(ZV-ZH)/(LX-VX)),DU,Y,V((-DU.z,0,DU.x)),DL,WY+.4); dg.col_pts([(x,y,z+d) for x,z in ((VX-.25,ZV),(LX+.25,ZH)) for y in (-.2,WY+.2) for d in (0,.35)])
# ---- base plates, downpipes, cameras, canopy rods, entrance grating
for x in (38.6,51.6,66,80):
    for y in (2.6 if x!=38.6 else 1.2,12.6): saeule(st,x,y,E,7.45)
    fallrohr(fd,x+.45,12.6,E,7.9,-X)
schalung(fd,(12.2,13.6,3.95),-Y,-X,12.2,3.95); kamera(fd,14.2,.6,8.16); kamera(fd,36,.6,8.16); kamera(fd,60,3.4,8.16); kamera(fd,9.5,7.5,8.16)
for x in (19.2,24.8): fd.cyl((x,.25,7.12),(x,.25,7.95),.018,14,"M_Stahl"); fd.cyl((x,.25,7.12),(x,.25,7.135),.06,16,"M_Stahl"); fd.cyl((x,.25,7.94),(x,.25,7.955),.06,16,"M_Stahl")
fd.box((18.56,-.94,6.96),(25.44,-.90,7.14),"M_StahlDunkel"); [fd.box((x-.02,-.94,6.96),(x+.02,1.4,7.14),"M_StahlDunkel") for x in (18.58,25.42)]
fd.box((19.9,.05,E+.002),(24.1,1.38,E+.006),"M_Schwarz"); [fd.box((19.95,.10+i*.05,E+.006),(24.05,.125+i*.05,E+.014),"M_Alublech") for i in range(25)]
wandlampe(fd,(12.2,4.,E+2.5),-Y,-X); wandlampe(fd,(12.2,11.,E+2.5),-Y,-X)
for x,y in ((18.2,14.45),): [fd.cyl((x+d,y,F+2.9),(x+d,y,C),.012,10,"M_Stahl") for d in (-.5,.5)]                # upper screens hang from the ceiling
# ---- stilts: two leaning concrete blades at the valley end, round columns behind
for y in (3.4,11.6):
    s=1 if y<7 else -1; Q=[(4.2,y-s*1.1,-1),(6.6,y-s*1.1,-1),(8.0,y,7.96),(3.6,y,7.96)]; pfeiler(st,(4.2,6.6,y-s*1.1),(3.6,8.0,y),s*.75,.12,7.96); st.box((4.0,min(y-s*1.25,y-s*.15),.12),(6.8,max(y-s*1.25,y-s*.15),.16),"M_StahlDunkel"); [(st.cyl((x_,y-s*1.65,.12),(x_,y-s*1.65,.135),.10,24,"M_Stahl"),st.cyl((x_,y-s*1.65,.135),(x_,y-s*1.65,.139),.075,24,"M_LichtWeiss")) for x_ in (4.7,6.1)]; st.col_pts([V(q)+Y*e for q in Q for e in (0,s*.75)])
st.box((3.2,2.6,7.55),(8.6,12.4,7.97),"M_Sichtbeton"); st.box((3.0,1.3,-1.2),(8,13.7,.12),"M_Sichtbeton"); st.col_box((3,1.3,-1.2),(8,13.7,.12))
for x in (12.6,38.6,51.6,66,80): itraeger(st,(x,.6,7.7),(x,14.4,7.7),.5,.34)
for y in (1.6,7.5,13.4): itraeger(st,(8.5,y,7.82),(83.5,y,7.82),.28,.22,s=2.4)
st.box((12.2,1.4,3.8),(13.0,13.6,7.96),"M_Sichtbeton"); st.col_box((12.2,1.4,3.8),(13,13.6,7.96))
# ---- glazed entrance pavilion below the box
FX0,FX1,FY0,FY1=13.,37.,1.4,13.2; H=3.95
fo.floor(FX0,FX1,FY0,FY1,E+.01,.3,"M_Fliesen","M_Beton"); fo.box((FX0,FY0,7.94),(FX1,S1[2],8.17),"M_Decke"); fo.box((FX0,S1[2],7.94),(S1[0],FY1,8.17),"M_Decke"); fo.box((S1[1],S1[2],7.94),(FX1,FY1,8.17),"M_Decke"); fo.box((S1[0],S1[3],7.94),(S1[1],FY1,8.17),"M_Decke")
fo.wall((FX0,FY0,E),X,-Y,24,H,.18,[(.2,3.2,.1,3.8,(2,1),KG),(3.35,6.6,.1,3.8,(2,1),KG),(7.0,11.0,0,2.9,(1,1),TU),(7.0,11.0,3.0,3.8,(4,1),KG),(11.4,14.6,.1,3.8,(2,1),KG)],mat="M_StahlDunkel",inner="M_Putz")
fo.wall((FX1,FY0,E),Y,X,FY1-FY0,H,.18,[(.4,3.0,.1,3.8,(2,1),KG),(3.4,6.2,0,2.9,(1,1),TU),(6.6,11.4,.1,3.8,(3,1),KG)],mat="M_StahlDunkel",inner="M_Putz")
fo.wall((FX1,FY1,E),-X,Y,24,H,.18,[(.3+i*2.95,3.05+i*2.95,.1,3.8,(1,1),KG) for i in range(8)],mat="M_Weiss",inner="M_Weiss")
schiebetuer(fo,1,(20,FY0,E),X,-Y,4,2.9,.18); schiebetuer(fo,2,(FX1,FY0+3.4,E),Y,X,2.8,2.9,.18); matte(inn,(20.1,FY0+.35,E+.01),X,Y,3.8,2.2); matte(inn,(FX1-.35,FY0+3.5,E+.01),Y,-X,2.6,1.6)
fo.box((18.6,-.9,6.98),(25.4,1.4,7.12),"M_Weiss"); fo.box((18.8,-.75,6.93),(25.2,1.3,6.98),"M_LichtWeiss")                                  # canopy
fo.box((27.72,.74,E),(37.3,1.38,8.0),"M_Schwarz"); fo.box((37.1,1.0,E),(37.33,3.9,8.0),"M_Schwarz"); fo.col_box((27.7,.72,E),(37.35,1.38,8))             # living wall
blattwand(fo,(27.7,.74,E),X,-Y,9.6,3.95); blattwand(fo,(37.33,.72,E),Y,X,3.1,3.95); blattwand(fo,(27.72,1.38,E),-Y,-X,.66,3.95)
# stairs, lift
fo.stairs(24,32.4,8.4,11.6,E,F,"M_Fliesen"); fo.stairs(49.4,41,1.6,4.4,E,F,"M_Fliesen")
fo.beam((24,10,E+1.17),(32.4,10,F+1),.05,.05,"M_Stahl"); [fo.beam((24+8.4*i/5,10,E+.17+4.83*i/5),(24+8.4*i/5,10,E+1.17+4.83*i/5),.05,.05,"M_Stahl") for i in range(6)]
fo.col_pts([(x,y,z+d) for x,z in ((24,E+.17),(32.4,F)) for y in (9.97,10.03) for d in (0,1)])
k.rail([(32.4,8.35,F),(23.95,8.35,F),(23.95,11.65,F),(32.4,11.65,F)],1.1,"M_Stahl",1.5,3); k.rail([(41,1.55,F),(49.45,1.55,F),(49.45,4.45,F),(41,4.45,F)],1.1,"M_Stahl",1.5,3)
for z in (E,F):                                                             # glass lift, doors to -Y
    for q0,q1 in (((34,10.6,z),(34.1,12.8,z+3.9)),((36.1,10.6,z),(36.2,12.8,z+3.9)),((34,12.7,z),(36.2,12.8,z+3.9)),((34,10.6,z+2.3),(36.2,10.7,z+3.9))): fo.box(q0,q1,"M_GlasKlar")
    for x in (34.0,36.2):
        for y in (10.6,12.8): fo.beam((x,y,z),(x,y,z+4),.1,.1,"M_StahlDunkel")
    for a,b in ((34.1,35.08),(35.12,36.1)): fo.box((a,10.62,z),(b,10.68,z+2.28),"M_Stahl")
    fo.box((36.3,10.55,z+1),(36.42,10.6,z+1.25),"M_LichtWeiss"); fo.col_box((34,10.6,z),(36.2,12.8,z+3.9))
# ---- fit-out entrance
counter(inn,14.2,18.8,10.6,11.4,E,-1,3); [inn.screen(i%2,(15.2+i*1.7,FY1-.2,E+2.3),-Y,1.2) for i in range(3)]; sg.sign("TI",(16.5,10.5,E+3.0),-Y,2.4)
for i in range(3): x=14.1; y=3.2+i*1.2; automat(inn,13.55,y,E,X)
bench(inn,31,3.0,E,2.4); bench(inn,34.2,3.0,E,2.4); binn(inn,28.2,12.8,E); inn.screen(0,(29.5,FY1-.2,E+2.2),-Y,1.4)
for x in (15,19,23,27,31,35):
    for y in (3.2,6.6): strip(inn,x,y,7.93)
# ---- fit-out platform level
for x in range(3,61,5):
    for y in (1.7,13.3): strip(inn,x,y,C-.0,3.2)
for x in range(22,61,5): strip(inn,x,7.5,C,3.2)
gates(inn,21,(8.0,9.1,10.2,11.3),F); inn.rail([(21,7.15,F),(21,7.9,F)],1.1,"M_Stahl",1.2,3); inn.rail([(21,12.75,F),(21,14.4,F)],1.1,"M_Stahl",1.5,3); schwenktor(inn,"Schwenktor",(21,12.65),-Y,1.15,F)
# waiting lines: tickets below, turnstiles above, two lanes to the cabins; the exit runs along the other side of the hall
sp=part("SM_Tal_Absperrung",ST); le=part("SM_Tal_Leitlinien",ST); wg=part("SM_Tal_Wegweiser",ST); EB=E+.01
for q_ in ([(15.,7.3),(15.,5.3),(20.6,5.3)],[(20.6,8.3),(20.6,6.3),(16.1,6.3)],[(15.,7.3),(19.5,7.3)],[(16.1,8.3),(20.6,8.3)]): gurt(sp,q_,EB)
for q_ in ([(32.6,6.05),(24.8,6.05)],[(32.6,6.05),(32.6,8.25)],[(21.15,7.15),(23.6,7.15),(31.4,7.15)],[(32.45,11.75),(32.45,14.3)],[(10.,13.02),(13.7,13.02)]): gurt(sp,q_,F)
gurt(sp,[(23.6,7.15),(23.6,4.95),(32.6,4.95)],F)                                   # light belts keep waiting line and exit apart, the hall stays open
leitlinie(le,[(22.,4.0),(22.,9.4),(23.55,9.4)],EB); leitlinie(le,[(22.,4.75),(21.,4.75)],EB,(0,0)); leitlinie(le,[(32.95,9.2),(34.2,9.2),(34.2,5.5),(33.0,5.5)],F); leitlinie(le,[(9.9,2.4),(17.5,2.4),(22.,3.2),(38.5,3.2),(40.6,3.0)],F)
tafel(wg,(22.,8.1,E+3.05),-Y,"UPHILL","auf",7.94); tafel(wg,(34.0,7.3,F+2.75),Y,"UPHILL","auf",C); tafel(wg,(21.,9.65,F+2.75),X,"UPHILL","auf",C)
tafel(wg,(21.,2.6,F+2.75),-X,"EXIT","auf",C); tafel(wg,(39.9,3.0,F+2.75),-X,"EXIT","ab",C); plakat(wg,10.9,1.0,F,-X,"EXIT"); plakat(wg,35.9,9.4,F,-X,"UPHILL"); plakat(wg,18.0,.3,E,-Y,"UPHILL")
kubus(inn,53.5,8.6,61.6,14.4,F,3.1,(55,57.4))
sg.sign("WC",(56.2,8.5,F+2.6),-Y,1.6); counter(inn,42.5,47.5,11.2,12.0,F,-1,2); kubus(inn,42.5,14.0,47.5,14.45,F,2.4); inn.screen(2,(45,13.98,F+1.7),-Y,1.2)
for i in range(4):
    cafetisch(inn,37.2+(i%2)*2.4,9.6+(i//2)*2.4,F)
bench(inn,30,1.2,F,2.4); bench(inn,36,1.2,F,2.4); bench(inn,57,1.3,F,2.4); binn(inn,39.2,.75,F); inn.screen(0,(33,.52,F+2.2),Y,1.4); inn.screen(1,(18.2,14.45,F+2.2),-Y,1.4)
leitstand(inn,16.6,19.4,12.2,14.4,F,-1,"SM_Tal")       # operator booth
feuerloescher(inn,(13.0,8.4,E),X); defibrillator(inn,(13.0,9.1,E),X); feuerloescher(inn,(61.8,3.2,F),-X); defibrillator(inn,(53.488,11.4,F),-X)
deckenteile(inn,[(x,y) for x in (17,21,25,29,33) for y in (4.9,)],7.935); deckenteile(inn,[(x,y) for x in range(20,61,5) for y in (4.4,10.6)],C)
skistaender(inn,29.6,.62,E,3.0,0.) if 0 else None; skistaender(vp,15.6,-.55,E,3.0,0.,[(1,1),(2,-1),(4,1),(7,-1),(9,1),(12,1)]); skistaender(vp,27.2,-3.9,E,3.0,0.,[(0,1),(3,1),(5,-1),(8,1)]) if 0 else None; hecke(vp,40.5,-.3,E,3.); hecke(vp,44.5,-.3,E,3.)
OT=Matrix.Translation((0,7.5,0)); inn.M=OT; fahrspur(inn,F); inn.M=Matrix()
te=part("SM_Tal_Seilbahntechnik",TE); te.M=OT; spurtechnik(te,F,C,gef=.16); te.M=Matrix()
for i in range(2): schrank(inn,14.4+i*.95,14.25,F,-Y)
for i,(x,y,n,w) in enumerate(((3.2,14.2,-Y,2.0),(3.2,.8,Y,2.0),(23.4,12.6,X,1.8))): bildschirm(f"SM_Tal_Bildschirm_Halle_{i+1}",(x,y,F+2.95),n,w,w*.5625); u_=Z.cross(n); [inn.cyl(V((x,y,F+2.9+w*.28))+u_*d-n*.03,V((x,y,C))+u_*d-n*.03,.014,10,"M_Stahl") for d in (-w*.35,w*.35)]
bildschirm("SM_Tal_Bildschirm_Aussen_1",(12.12,7.5,E+2.15),-X,4.2,2.36,.05); stele("SM_Tal_Bildschirm_Stele",12.1,-1.2,E,(-.35,-.94,0),fo)
# ---- building services and close-up details
ht=part("SM_Tal_Haustechnik",ST); luftrohr(ht,(18.6,5.35),(61.,5.35),C-.42,C); kabelbahn(ht,(18.6,11.45),(53.,11.45),C-.30,C); uhr(ht,(29.5,9.65,F+3.2),X,.34,decke=C); uhr(ht,(13.0,6.9,E+2.75),X,.30); schliessfaecher(inn,(61.8,9.6-1.2,F),-Y,-X,8)
z1=zone("Foyer_Tickets"); thekendetails(z1,14.2,18.8,10.6,11.4,EB,-1,3); prospekt(z1,13.32,7.6,EB,-pi/2); pflanze(z1,13.55,12.55,EB,1.6); pflanze(z1,19.7,12.4,EB,1.5); sockel(z1,(13.18,1.6),(13.18,13.0),X,EB); [steckdose(z1,(13.18,y,EB+.32),X) for y in (2.4,6.4,10.2)]; [handschuh(z1,17.2+i*.06,10.72+i*.02,EB+1.066,.6+i*.7) for i in range(2)]; konvektor(z1,(13.4,12.72),(19.2,12.72),EB)
z2=zone("Foyer_Baenke"); rucksack(z2,30.4,3.02,EB+.45,.1); helm(z2,31.4,3.0,EB+.455,"M_Weiss",.6); becher(z2,34.9,2.98,EB+.455); handschuh(z2,33.6,3.05,EB+.45,1.2); handschuh(z2,33.72,2.98,EB+.45,.7); buch(z2,34.3,3.0,EB+.455,.21,.29,.004,"M_WegBlau",.4); pflanze(z2,36.35,2.2,EB,1.7); streukiste(z2,28.6,12.4,EB,pi) if 0 else None; rucksack(z2,32.75,2.95,EB,-.2,"M_Rot"); konvektor(z2,(25.,12.72),(33.6,12.72),EB); konvektor(z2,(25.,1.68),(35.8,1.68),EB)
z3=zone("Cafe"); ladentisch(z3,42.6,47.4,13.98,F); thekendetails(z3,42.5,47.5,11.2,12.0,F,-1,2,True); vitrine(z3,44.0,11.32,F+1.0645,-1,1.2); [gedeck(z3,37.2+(i%2)*2.4,9.6+(i//2)*2.4,F+.741,i) for i in range(4)]; pflanze(z3,41.4,13.4,F,1.6); pflanze(z3,48.6,13.4,F,1.8); [becher(z3,46.6+i*.085,11.33,F+1.0645+j*.0,"M_Weiss") for i in range(4) for j in (0,)]; rucksack(z3,36.3,8.9,F,.5,"M_StahlDunkel"); konvektor(z3,(36.8,14.35),(42.2,14.35),F)
z4=zone("Halle_Baenke"); rucksack(z4,29.4,1.22,F+.45,0.,"M_Orange"); helm(z4,30.6,1.2,F+.455,"M_Schwarz",.3); becher(z4,36.8,1.18,F+.455); buch(z4,35.6,1.2,F+.455,.21,.29,.004,"M_Rot",-.3); handschuh(z4,35.2,1.22,F+.45,.9); pflanze(z4,33.0,.85,F,1.5); konvektor(z4,(24.,.42),(40.5,.42),F); konvektor(z4,(24.,14.35),(33.,14.35),F)
z5=zone("Halle_Hinten"); rucksack(z5,56.4,1.32,F+.45,.15); becher(z5,57.8,1.28,F+.455); pflanze(z5,59.4,.95,F,1.8); pflanze(z5,61.2,4.4,F,1.7); prospekt(z5,52.6,8.3,F,pi) if 0 else prospekt(z5,50.6,.75,F,0.); sockel(z5,(61.8,.6),(61.8,14.4),-X,F); [steckdose(z5,(61.788,y,F+.32),-X) for y in (2.2,4.9,11.)]; konvektor(z5,(50.,.42),(60.8,.42),F)
z6=zone("Bahnsteig"); streukiste(z6,1.1,13.9,F,pi); stiel(z6,(1.75,14.34,F),-Y,"besen"); stiel(z6,(2.25,14.34,F),-Y,"schaufel"); konvektor(z6,(3.,14.35),(13.6,14.35),F); konvektor(z6,(3.,.42),(14.,.42),F); handschuh(z6,8.9,1.4,F,2.2)
# line tower, ropes, cabin course
STX,ST1,ST2=-14.,0.,.10; steig=seillinie(STX,ST1,ST2)
sz=part("SM_Tal_Einfahrtsstuetze",TE); sz.M=Matrix.Translation((STX,7.5,0)); KH=kopfhoehe(F+SEIL+steig(STX)+(ST1-ST2)/2*0,ST1,ST2); mast(sz,0.,KH,-1); sz.M=Matrix(); rollen("Tal",Matrix.Translation((STX,7.5,0)),KH,-ST2,-ST1,-1)
sl=part("SM_Tal_Seil",TE); sl.M=OT; [seil(sl,[(x,s*2.9,F+SEIL+steig(x)) for x in (0,STX+3.2,*(STX+3-.25*k for k in range(25)),STX-3.2,-46,-90)]) for s in (-1,1)]; sl.M=Matrix()
B_=bahn(F,0.,steig); gondeln(B_,OT,4,[(zeit(B_,6.6,1),1.),(zeit(B_,6.0,-1),1.),(zeit(B_,-8.,1),0.),(zeit(B_,-27.,-1),0.)])
sg.sign("EI^",(22.2,1.2,E+3.35),-Y,2.0); 
sg.sign("EB^",(23.6,9.1,E+3.2),-X,2.4); sg.sign("EB^",(22.0,9.65,F+3.0),X,2.4,"KZ"); sg.sign("AU^",(36,3.0,F+3.0),-X,2.4); sg.sign("PA>",(52,1.6,E+2.9),-X,2.2); sg.sign("VO^",(52,4.2,E+2.9),-X,2.2)
inn.box((61.8,.5,F),(62,14.5,C),"M_Putz"); inn.col_box((61.8,.5,F),(62,14.5,C))
# ---- low plant building below the rear end of the box
nb=part("SM_Tal_Nebenbau",ST); nb.box((62,4.2,E),(82.5,13.8,E+3.3),"M_Blech"); nb.box((61.8,4,E+3.3),(82.7,14,E+3.5),"M_StahlDunkel"); nb.col_box((62,4.2,E),(82.5,13.8,E+3.5))
for i in range(5): nb.box((63.2+i*3.9,4.12,E),(66.2+i*3.9,4.2,E+2.7),"M_StahlDunkel" if i%2 else "M_Blech"); [nb.box((63.2+i*3.9,4.09,E+.3+j*.3),(66.2+i*3.9,4.12,E+.32+j*.3),"M_Stahl") for j in range(8)]
# ---- forecourt and car park in their own frame: u across, v along the ramp towards the station
RF=Matrix.Translation((8,-8,0))@Matrix.Rotation(radians(-28),4,"Z"); RI=RF.inverted(); P=lambda u,v,z=0: RF@V((u,v,z)); loc=lambda x,y:tuple(RI@V((x,y,0)))[:2]; O0=V((0,0,0)); vp.M=RF; UB=-16.; PU,PV0,PV1=75.,-39.5,0.
rz=lambda v:E*(v+44)/44
# ramp: slabs on a concrete body, clinker walls both sides
LR=math.hypot(44,E); rv=V((0,44/LR,E/LR)); rn_=V((0,-E/LR,44/LR)); Q=[(-2.7,-44,0),(2.7,-44,0),(2.7,0,E),(-2.7,0,E)]
vp.slab([V(q)-Z*.33 for q in Q],(0,0,.3),"M_Fuge","M_Sichtbeton"); vp.col_pts([V(q)-Z*d for q in Q for d in (0,.33)]); platten(vp,(0,-44,-.03),X,rv,rn_,[(-2.7,0),(2.7,0),(2.7,LR),(-2.7,LR)],.8,.4,.006,.03,.004,"M_Pflaster",None,.5,.0012,.0012)
wl=part("SM_Tal_Klinkermauern",ST); wl.M=RF
def mauer(p,a,b,z0,za,zb,t=.24,s=1,kopf=.10,sicht=(1,1),zu=None):
    """Clinker wall from a to b (u,v); za/zb = top at the ends, s = side of the thickness, zu = other lower edge at b."""
    a,b=V((*a,0)),V((*b,0)); L_=(b-a).length; d=(b-a).normalized(); n=Z.cross(d)*s; zu=z0 if zu is None else zu
    pg=[(0,z0),(L_,zu),(L_,zb),(0,za)]; c_=[a+d*x+Z*z for x,z in pg]; p.slab([q+n*.02 for q in c_],n*(t-.04),"M_Moertel"); p.col_pts([q+n*e for q in c_ for e in (0,t)])
    if sicht[0]: klinker(p,a+n*.014,d,-n,pg)
    if sicht[1]: klinker(p,a+n*(t-.014),d,n,pg)
    q0,q1=a+Z*za,b+Z*zb; dd=(q1-q0).normalized(); m_=n*(t/2); up=(dd.cross(n)); up=up if up.z>0 else -up
    k_=max(1,round((q1-q0).length/1.5)); S_=(q1-q0).length/k_
    for i in range(k_): p.tone=rm.random(); p.fbox(q0+m_,dd,n.normalized(),up,(i*S_+.003,-t/2-.03,0),((i+1)*S_-.003,t/2+.03,kopf),"M_Beton",.008)
    p.tone=.5
mauer(wl,(-2.7,-44),(-2.7,-13.4),-.3,.12,rz(-13.4)+.12); mauer(wl,(-2.7,-13.4),(-2.7,-6.8),-.3,rz(-13.4)+.12,rz(-6.8)+.12); mauer(wl,(-2.7,-6.8),(-2.7,0),-.3,rz(-6.8)+.12,E+.12,sicht=(0,1),zu=E-.3)
mauer(wl,(2.7,-46.4),(2.7,-44),-.3,.5,.5,.3,-1); mauer(wl,(2.7,-44),(2.7,-.0),-.3,.5,E+.5,.3,-1)
mauer(wl,(-6.2,-6.8),(-6.2,24.0),-.3,E+.02,E+.02,.3,1,sicht=(0,1)); mauer(wl,(-6.2,-6.8),(-2.95,-6.8),-.3,E-.10,E-.10,.24,1,.08,sicht=(1,0))
gl=lambda a,b,za,zb,st=1.6: vp.rail([(*a,za),(*b,zb)],1.0,"M_Stahl",st,5)
gl((-2.82,-44),(-2.82,-13.4),.22,rz(-13.4)+.22,2); gl((-2.82,-13.4),(-2.82,-6.8),rz(-13.4)+.22,rz(-6.8)+.22); gl((-2.82,-6.8),(-2.82,-.2),rz(-6.8)+.22,E+.2); vp.rail([(2.85,-44,.6),(2.85,-5,rz(-5)+.6)],.6,"M_Stahl",2,3)
gl((-6.35,-6.8),(-6.35,8.5),E+.12,E+.12,2); gl((-6.35,8.5),(-6.35,23.9),E+.12,E+.12,2)
vp.M=RF@Matrix.Translation((-4.5,0,0))@Matrix.Rotation(pi/2,4,"Z"); vp.stairs(-13.4,-6.8,-1.6,1.6,0,E,"M_Sichtbeton"); vp.M=RF
belag(vp,[(-6.2,-6.8),(-2.94,-6.8),(-2.94,0),(-6.2,0)],E)
belag(vp,[(UB,-50),(2.7,-50),(2.7,-44),(UB,-44)],0); belag(vp,[(UB,-44),(-2.94,-44),(-2.94,-13.4),(UB,-13.4)],0); belag(vp,[(UB,-13.4),(-6.5,-13.4),(-6.5,24),(UB,24)],0); belag(vp,[(-6.5,-13.4),(-2.94,-13.4),(-2.94,-6.95),(-6.5,-6.95)],0)
for a,b in (((UB,-50),(2.7,-50)),((UB,-50),(UB,24))):
    n_=round(math.dist(a,b)); d=V((b[0]-a[0],b[1]-a[1],0)).normalized()
    for i in range(n_): vp.tone=rm.random(); vp.fbox(V((*a,0)),d,Z.cross(d),Z,(i+.004,-.08,-.3),(i+.996,.08,.004),"M_Beton",.01)
vp.tone=.5; rinne(vp,(-2.6,-44.3),(2.6,-44.3),.0)
# terrace in front of the station, slabs parallel to the building
vp.M=Matrix(); W2=lambda u,v:tuple(P(u,v))[:2]; PAV=[(13.02,1.42),(36.98,1.42),(36.98,13.18),(13.02,13.18)]
belag(vp,ccw([W2(-6.2,0),W2(45,0),(60,-6),(60,16.5),W2(-6.2,24.2)]),E,frei=[PAV]); belag(vp,[(60,-6),(88,-6),(88,16.5),(60,16.5)],E,frei=[[(62,4.2),(82.5,4.2),(82.5,13.8),(62,13.8)]]); rinne(vp,(13,.9),(27.6,.9),E); vp.M=RF
for i in range(9): x,y=-3.4-i*1.45,-49.2; vp.cyl((x,y,0),(x,y,.92),.055,18,"M_Stahl"); vp.cyl((x,y,.92),(x,y,.935),.05,18,"M_StahlDunkel",r2=.03); vp.cyl((x,y,.78),(x,y,.83),.0565,18,"M_Weiss"); vp.cyl((x,y,0),(x,y,.012),.10,18,"M_Stahl")
for i in range(6): y=-41-i*.9; vp.tube([(-14.6,y,.0),(-14.6,y,.72),(-14.52,y,.8),(-13.98,y,.8),(-13.9,y,.72),(-13.9,y,.0)],.024,12,"M_Stahl"); [vp.cyl((x,y,0),(x,y,.01),.06,14,"M_Stahl") for x in (-14.6,-13.9)]
for u,v,z,a in ((-15.4,-32,0,0),(-15.4,-14,0,0),(-15.4,6,0,0)): lamp(vp,u,v,z,5.2,a)
for v in (-36,-28,-22): bench(vp,-14.9,v,0,2.4,1)
binn(vp,-14.4,-46.5,0); vp.tone=.5
# ---- car park on the upper level: 78 bays, one-way loop, barriers at the right edge
pk=part("SM_Tal_Parkplatz",ST); pm=part("SM_Tal_Parkplatz_Markierung",ST); pa=part("SM_Tal_Parkplatz_Ausstattung",ST)
for q_ in (pk,pm,pa): q_.M=RF
AR=[(3.1,-40),(PU-.04,-40),(PU-.04,-5),(3.1,-5)]; koerper(pk,AR,-.6,E-.02,"M_Asphalt"); belag(pk,[(3.0,-5),(PU-.04,-5),(PU-.04,0),(3.0,0)],E+.10); pk.col_box((3,-5,E-.3),(PU,0,E+.1))
pk.slab([(45,0,E-.4),(PU,0,E-.4),(PU,0,E+.08),(45,0,E+.08)],(0,.2,0),"M_Beton")
for i in range(28): pk.tone=rm.random(); pk.box((3.0+i*1.5+.003,0,E-.1),(4.5+i*1.5-.003,.35,E+.05),"M_Beton"); pk.box((3.0+i*1.5+.003,.35,E-.1),(4.5+i*1.5-.003,.70,E+.004),"M_Beton") if i<0 else None      # low step to the terrace
pk.tone=.5; EA_=E-.02
def bord(p,a,b,z,h_=.12,w=.15):
    a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); L_=(b-a).length; k_=max(1,round(L_)); S_=L_/k_
    for i in range(k_): p.tone=rm.random(); p.fbox(a,d,Z.cross(d),Z,(i*S_+.003,-w/2,-.2),((i+1)*S_-.003,w/2,h_),"M_Beton",.015)
    p.tone=.5
bord(pk,(3.0,-5),(PU,-5),EA_)
mauer(wl,(3.0,-40.3),(PU,-40.3),E-.12,E+.95,E+.95,.3,1); koerper(wl,[(3.0,-40.28),(PU,-40.28),(PU,-39.99),(3.0,-39.99)],-.6,E-.12,"M_Sichtbeton"); mauer(wl,(3.0,-40.),(3.0,-5.2),.4,E+.95,E+.95,.24,-1,zu=3.9); wl.col_box((3,-40.3,0),(PU,-40,E+.95))
IS=(10.5,61.,-23.,-21.5); koerper(pk,[(IS[0],IS[2]),(IS[1],IS[2]),(IS[1],IS[3]),(IS[0],IS[3])],E-.3,E+.07,"M_Fuge"); platten(pk,(0,0,E+.07),X,Y,Z,[(IS[0],IS[2]),(IS[1],IS[2]),(IS[1],IS[3]),(IS[0],IS[3])],.12,.12,.010,.03,.006,"M_Naturstein",None,.5,.02,.004)
for a,b in (((IS[0],IS[2]),(IS[1],IS[2])),((IS[1],IS[3]),(IS[0],IS[3])),((IS[0],IS[3]),(IS[0],IS[2])),((IS[1],IS[2]),(IS[1],IS[3]))): bord(pk,a,b,EA_)
for x0,x1,y0,y1 in ((14,19.5,-31.5,-29.2),(33,44,-14.6,-12.9),(52,55,-36,-33.1)): pk.box((x0,y0,EA_),(x1,y1,EA_+.003),"M_AsphaltNeu"); [pk.box(*q,"M_Bitumen") for q in (((x0-.03,y0-.03,EA_),(x1+.03,y0+.03,EA_+.004)),((x0-.03,y1-.03,EA_),(x1+.03,y1+.03,EA_+.004)),((x0-.03,y0,EA_),(x0+.03,y1,EA_+.004)),((x1-.03,y0,EA_),(x1+.03,y1,EA_+.004)))]
for sx_,sy_,a,n_ in ((22,-34,.12,60),(6.2,-27,1.45,46),(47,-15.8,.05,50),(63,-32,1.7,44)):          # sealed cracks
    q=V((sx_,sy_,EA_+.0022)); L_=[]
    for i in range(n_): a+=rm.gauss(0,.16); a=a*.97+(.03*.1 if a<.8 else .03*1.55); d=V((cos(a),sin(a),0)); w=rm.uniform(.014,.028); L_.append(pk.verts([q-Z.cross(d)*w,q+Z.cross(d)*w])); q=q+d*rm.uniform(.12,.25)
    [pk.face((a_[0],a_[1],b_2[1],b_2[0]),"M_Bitumen",Z) for a_,b_2 in zip(L_,L_[1:])]
rinne(pk,(11,-31.25),(60.5,-31.25),EA_); rinne(pk,(11,-13.25),(60.5,-13.25),EA_)
# bays: number, type, centre, driving-in direction
SYM=bpy.data.fonts.load(next(q for q in ("C:/Windows/Fonts/seguisym.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(q))); SLOTS=[]; ML=lambda a,b,m="M_Linie":pm.box((a[0],a[1],EA_),(b[0],b[1],EA_+.003),m)
def bucht(x,w,y0,y1,s,typ):
    """Bay between x and x+w; s=+1 drives in towards +v. y0 = open side."""
    nr=len(SLOTS)+1; m={"behindert":"M_LinieGelb","laden":"M_LinieGruen"}.get(typ,"M_Linie"); ya,yb=min(y0,y1),max(y0,y1); ML((x-.06,ya),(x+.06,yb),m); ML((x+w-.06,ya),(x+w+.06,yb),m)
    c=((x+w/2),y0+s*2.55); yk=y1-s*.62
    pa.tone=rm.random(); pa.fbox((c[0],yk,EA_),X,Y,Z,(-.85,-.075,0),(.85,.075,.105),"M_Beton",.025); [pa.fbox((c[0]+d,yk,EA_),X,Y,Z,(-.10,-.078,.02),(.10,.078,.108),"M_Gelb",.022) for d in (-.6,.6)]; pa.col_box((c[0]-.85,yk-.075,EA_),(c[0]+.85,yk+.075,EA_+.105)); pa.tone=.5
    if typ=="behindert": pm.text("\u267f",(c[0],y0+s*2.5,EA_+.0035),X*s,Y*s,Z,1.35,m,SYM)
    if typ=="laden": pm.poly([V((c[0],y0+s*2.6,EA_+.0035))+X*s*a+Y*s*b for a,b in ((.12,.85),(-.38,-.08),(-.04,-.08),(.0,-.02))],m,Z); pm.poly([V((c[0],y0+s*2.6,EA_+.0035))+X*s*a+Y*s*b for a,b in ((-.12,-.85),(.38,.08),(.04,.08),(-.0,.02))],m,Z)
    SLOTS.append(dict(nr=nr,typ=typ,mitte=P(*c,EA_),richtung=math.degrees(math.atan2(s*cos(radians(-28)),s*-sin(radians(-28)))),breite=w,laenge=5.,einfahrt=P(c[0],y0-s*3.2,EA_),aussteigen=[P(c[0]+g*(w/2-.15),y0+s*2.2,EA_) for g in (-1,1)],gehweg=P(c[0],y0-s*.8,EA_)))
X0_=10.5
for i in range(20): bucht(X0_+i*2.5,2.5,-34.5,-39.5,-1,"normal")
for i in range(20): bucht(X0_+i*2.5,2.5,-28.,-23.,1,"normal")
for i in range(20): bucht(X0_+i*2.5,2.5,-16.5,-21.5,-1,"normal")
for i in range(4): bucht(X0_+i*3.5,3.5,-10.,-5.,1,"behindert")
for i in range(14): bucht(X0_+14+i*2.5,2.5,-10.,-5.,1,"laden" if i<6 else "normal")
def pfeil(x,y,d,L_=2.6):
    """Painted arrow on the lane."""
    c,d=V((x,y,EA_+.003)),V((*d,0)).normalized(); s=Z.cross(d); pm.poly([c-d*L_/2+s*.075,c-d*L_/2-s*.075,c+d*(L_/2-.95)-s*.075,c+d*(L_/2-.95)+s*.075],"M_Linie",Z); pm.poly([c+d*(L_/2-.95)-s*.32,c+d*(L_/2-.95)+s*.32,c+d*L_/2],"M_Linie",Z)
[pfeil(x,-32.8,(-1,0)) for x in (56,38,20)]; [pfeil(x,-11.8,(1,0)) for x in (15,33,51)]; [pfeil(6.8,y,(0,1)) for y in (-27,-18.5)]
for y in (-34.5,-28,-16.5,-10): [ML((x,y-.05),(x+1.,y+.05)) for x in ()]
for j in range(7): ML((3.6+j*.95,-9.6),(4.1+j*.95,-5.6),"M_LinieGelb")                                        # crossing to the footway
# barriers: entry lower lane, exit upper lane
SCHR={}
for nm,y,d in (("EINFAHRT",-31.25,-1),("AUSFAHRT",-13.25,1)):
    x=69.; yi=y+2.1; koerper(pk,[(x-2.6,yi),(x+2.6,yi),(x+2.6,yi+.9),(x-2.6,yi+.9)],E-.2,E+.10,"M_Beton"); [bord(pk,(x-2.6,yy),(x+2.6,yy),EA_,.135) for yy in (yi,yi+.9)]
    pa.fbox((x,yi+.45,E+.10),X,Y,Z,(-.17,-.14,0),(.17,.14,1.05),"M_Weiss",.02); pa.fbox((x,yi+.45,E+.10),X,Y,Z,(-.175,-.145,.86),(.175,.145,.92),"M_WegBlau",.01); pa.col_box((x-.2,yi+.3,E),(x+.2,yi+.6,E+1.2))
    ps=RF@Matrix.Translation((x,yi+.27,E+1.0)); b0=beweglich(f"SM_Tal_Schranke_{nm.title()}",ST,ps,lambda f,ps=ps:ps@Matrix.Rotation(-f*radians(88),4,"X"))
    for j in range(8): b0.box((-.02,-(j+1)*.45,-.045),(.02,-j*.45,.045),"M_Rot" if j%2 else "M_Weiss")
    b0.cyl((-.03,0,0),(.03,0,0),.07,24,"M_StahlDunkel"); b0.box((-.021,-3.6,-.052),(.021,-.15,-.046),"M_LichtGruen")
    pa.fbox((x-d*1.7,yi+.42,E+.10),X,Y,Z,(-.13,-.12,0),(.13,.12,1.25),"M_StahlDunkel",.02); pa.fbox((x-d*1.7,yi+.30,E+.10),X,Y,Z,(-.08,-.004,.95),(.08,.0,1.12),"M_GlasDunkel",0) if 0 else pa.box((x-d*1.7-.08,yi+.292,E+1.02),(x-d*1.7+.08,yi+.302,E+1.2),"M_LichtWeiss"); pa.box((x-d*1.7-.05,yi+.288,E+.86),(x-d*1.7+.05,yi+.302,E+.93),"M_WegGruen")
    ML((x-2.2 if d>0 else x+1.9,yi-3.6),(x-1.9 if d>0 else x+2.2,yi-.1)); SCHR[nm]=P(x,y,E); pfeil(72.6 if d<0 else 65.4,y+.2,(d,0))
    for yy in (yi-4.15,): pa.cyl((x,yy,EA_),(x,yy,E+.9),.07,18,"M_Gelb"); pa.cyl((x,yy,E+.55),(x,yy,E+.65),.072,18,"M_Schwarz"); pa.col_box((x-.07,yy-.07,E),(x+.07,yy+.07,E+.9))
mauer(wl,(PU,-40),(PU,-35.2),E-.12,E+.45,E+.45,.24,1); mauer(wl,(PU,-27.6),(PU,-17.4),E-.12,E+.45,E+.45,.24,1); mauer(wl,(PU,-9.6),(PU,0),E-.02,E+.45,E+.45,.24,1)
# lights, chargers, pay station, signs
for x in (18,35.5,53): lichtmast(pa,x,-22.25,E+.10,((0,1),(0,-1)))
for x in (12,35,58): lichtmast(pa,x,-2.2,E+.10,((0,-1),))
for x in (7,68): lichtmast(pa,x,-39.7,E-.02,((0,1),))
for i in range(3):
    x=X0_+14+2.5+i*5; pa.fbox((x,-4.45,E+.1),X,Y,Z,(-.24,-.15,0),(.24,.15,1.65),"M_Weiss",.03); pa.fbox((x,-4.45,E+.1),X,Y,Z,(-.18,-.156,1.12),(.18,-.15,1.42),"M_Schwarz",0); pa.fbox((x,-4.45,E+.1),X,Y,Z,(-.245,-.155,1.5),(.245,.155,1.56),"M_WegGruen",.01); pa.col_box((x-.25,-4.6,E),(x+.25,-4.3,E+1.75))
    for g in (-1,1): pa.box((x+g*.29-.05,-4.52,E+.95),(x+g*.29+.05,-4.38,E+1.2),"M_StahlDunkel"); pa.tube([(x+g*.29,-4.45,E+.97),(x+g*.36,-4.45,E+.55),(x+g*.42,-4.45,E+.32),(x+g*.44,-4.45,E+.55),(x+g*.30,-4.45,E+1.0)],.014,10,"M_Gummi")
x=8.2; pa.fbox((x,-2.6,E+.1),X,Y,Z,(-.32,-.22,0),(.32,.22,1.75),"M_StahlDunkel",.03); pa.box((x-.22,-2.826,E+1.2),(x+.22,-2.82,E+1.55),"M_LichtWeiss"); pa.box((x-.2,-2.83,E+.85),(x+.2,-2.82,E+1.08),"M_Stahl"); pa.col_box((x-.32,-2.82,E),(x+.32,-2.38,E+1.85))
for nm,y in (("P  EINFAHRT",-31.25),("P  AUSFAHRT",-13.25)):
    xx=73.6; [pa.cyl((xx,y+g*3.75,EA_ if 0 else E-.02),(xx,y+g*3.75,E+4.),.09,16,"M_StahlDunkel") for g in (-1,1)]; pa.box((xx-.08,y-3.9,E+3.84),(xx+.08,y+3.9,E+4.0),"M_StahlDunkel"); [pa.col_box((xx-.1,y+g*3.75-.1,E),(xx+.1,y+g*3.75+.1,E+4)) for g in (-1,1)]
vp.M=Matrix()
UE_=lambda q:[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)]
SP=dict(hinweis="Unreal-Koordinaten in cm. mitte = Mitte der Bucht auf dem Asphalt, yaw = Fahrtrichtung beim Vorwaertseinparken (Fahrzeugfront zeigt entlang +X des Autos), einfahrt = Punkt auf der Fahrgasse, aussteigen = links und rechts neben dem Auto, gehweg = Fusspunkt vor der Bucht.",anzahl=len(SLOTS),
 slots=[dict(id=f"P{s['nr']:03d}",typ=s["typ"],mitte=UE_(s["mitte"]),yaw=round(-s["richtung"],2),breite=round(s["breite"]*100),laenge=round(s["laenge"]*100),einfahrt=UE_(s["einfahrt"]),aussteigen=[UE_(q) for q in s["aussteigen"]],gehweg=UE_(s["gehweg"]),belegt=False) for s in SLOTS],
 fahrspur={k_:[UE_(P(a,b,EA_)) for a,b in v_] for k_,v_ in {"RUNDKURS":[(80,-31.25),(69,-31.25),(60,-31.25),(12,-31.25),(7.4,-29.5),(6.8,-25),(6.8,-17),(8.5,-13.6),(13,-13.25),(60,-13.25),(69,-13.25),(80,-13.25)],"QUERGASSE":[(60,-13.25),(64,-15),(64.4,-22),(64,-29),(60,-31.25)]}.items()},schranken={k_:UE_(v_) for k_,v_ in SCHR.items()},eingang=UE_((21.6,1.4,E)))
json.dump(SP,open(f"{ROOT}/export/Talstation_parkplatz.json","w"),indent=1)
# ---- neutral ground, preview only (the game supplies its own terrain)
sm=lambda a,b,v:(lambda q:q*q*(3-2*q))(min(1,max(0,(v-a)/(b-a))))
def hl(u,v):
    if v<-40.3: return -.06+(E-.0)*sm(48,82,u)
    if u<=-6.6: return -.06+E*sm(26,44,v)*sm(-34,-6.6,u)
    return E-.08
vb=part("Vorschau_Boden",PREV); parts.remove(vb); vb.M=RF; ps=[]
gu=sorted({*span(-320,-60,20),*span(-60,120,4),*span(120,420,20),-16,-6.6,3,PU}); gv=sorted({*span(-300,-60,20),*span(-60,60,4),*span(60,400,20),-50,-44,-40.3,0,24}); I_={(a,b):vb.verts([(a,b,hl(a,b))])[0] for a in gu for b in gv}
for a,c in zip(gu,gu[1:]):
    for b_,d in zip(gv,gv[1:]):
        um_,vm_=(a+c)/2,(b_+d)/2
        if (3<um_<PU and -40.3<vm_<0) or (-16<um_<3 and -50<vm_<0) or (-16<um_<-6.6 and vm_<24 and vm_>0): continue
        vb.face((I_[a,b_],I_[c,b_],I_[c,d],I_[a,d]),"M_Gras",Z,None,True)
vb.vorschau=1; parts.append(vb)
# ---- routes and cameras
p3=lambda u,v,z:tuple(P(u,v,z)); TK=[14.97,16.5,18.03]; GY=[8.55,9.65,10.75]                       # desks, turnstile lanes
w_=lambda z,*q:[(a,b,z) for a,b in q]
Q_T=[(20.9,5.8),(15.55,5.8),(15.55,6.8),(20.05,6.8),(20.05,7.8),(15.55,7.8)]; Q_D=[(33.7,5.5),(24.2,5.5),(24.2,6.6),(32.,6.6),(32.,7.75),(23.2,7.75)]; Q_A,Q_B=[(13.6,12.5),(10.2,12.5)],[(13.6,13.55),(10.2,13.55)]
schlange("TICKETS","WARTEN",Q_T,EB,"SCHALTER_1..3",.85); schlange("DREHKREUZE","WARTEN",Q_D,F,"DREHKREUZ_1..3",.85); schlange("GONDEL_SPUR_A","WARTEN",Q_A,F,"GONDEL_EINSTIEG",.8,le); schlange("GONDEL_SPUR_B","WARTEN",Q_B,F,"GONDEL_EINSTIEG",.8,le)
einsteigen("GONDEL_EINSTIEG",[(4.7+i*.9,y) for y in (12.25,13.05) for i in range(5)],F,-Y,"Gondel, Platz SITZ_01..10",le)
hin=[(21.6,1.4,E),(21.6,4.4,EB)]; ab=w_(F,(6.5,3.6),(6.5,2.4),(17.5,2.4),(22,3.2),(38.5,3.2),(40.2,3.0),(41,3.0))+[(49.4,3.0,E),(50.4,3.0,E)]
ROUTES={"EINGANG_1_Rampe":("EINGANG",[p3(-1.2,-52,.03),p3(-1.2,-44,.02),p3(-1.2,0,E),(17.5,-3.4,E),(20.8,-2.0,E)]+hin),
 "EINGANG_2_Freitreppe":("EINGANG",[p3(-4.5,-30,.03),p3(-4.5,-13.4,.02),p3(-4.5,-6.8,E),p3(-4.5,-.4,E),(16.4,-2.3,E),(20.7,-1.4,E),(20.9,3.4,EB),(21.6,4.4,EB)]),
 "EINGANG_3_Parkplatz":("EINGANG",[p3(6.8,-22,E),p3(6.8,-8,E),p3(6.8,-3.6,E+.1),p3(6.8,1.5,E),(21.9,-2.2,E)]+hin),
 "SCHLANGE_Tickets":("WARTEN",[(21.6,4.4,EB)]+w_(EB,*Q_T)),
 **{f"SCHALTER_{i+1}_hin":("EINGANG",w_(EB,(15.55,7.8),(15.5,9.1),(x,9.1),(x,9.85)) if i else w_(EB,(15.55,7.8),(15.5,9.1),(x,9.85))) for i,x in enumerate(TK)},
 **{f"SCHALTER_{i+1}_zur_Treppe":("EINSTIEG",w_(EB,(x,9.85),(x+.5,9.1),(21.2,9.1),(23.0,10.8),(24,10.8))) for i,x in enumerate(TK)},
 "AUTOMAT_zur_Treppe":("EINGANG",w_(EB,(21.6,4.4),(14.6,4.4),(21.2,4.75),(22.4,5.4),(22.4,8.2),(23.2,9.2),(24,9.2))),
 "MIT_TICKET_zur_Treppe":("EINSTIEG",w_(EB,(21.6,4.4),(22.6,5.4),(22.6,8.2),(23.2,9.2),(24,9.2))),
 "TREPPE_1_links":("EINSTIEG",[(24,9.2,EB),(32.4,9.2,F),(33.3,8.9,F),(33.7,5.5,F)]),"TREPPE_2_rechts":("EINSTIEG",[(24,10.8,EB),(32.4,10.8,F),(33.2,10.2,F),(33.7,5.5,F)]),
 "SCHLANGE_Drehkreuze":("WARTEN",w_(F,*Q_D)),
 **{f"DREHKREUZ_{i+1}":("EINSTIEG",w_(F,(23.2,7.75),(22.3,y),(19.9,y),(17.6,11.35),(15.9,11.95),(14.5,12.5 if i%2==0 else 12.9),(13.6,12.5 if i%2==0 else 13.55))) for i,y in enumerate(GY)},
 "EINSTIEG_Spur_A":("EINSTIEG",w_(F,*Q_A,(8.4,12.5),(6.5,12.4),(6.5,11.4))),"EINSTIEG_Spur_B":("EINSTIEG",w_(F,*Q_B,(8.4,13.4),(6.5,13.05),(6.5,11.4))),
 "BARRIEREFREI_1_zum_Lift":("EINSTIEG",w_(EB,(21.6,4.4),(23.6,6.6),(34.5,7.0),(35.1,8.2),(35.1,10.1))),"BARRIEREFREI_2_ab_Lift":("EINSTIEG",w_(F,(35.1,10.1),(34.4,9.9),(33.4,10.2),(33.4,8.9),(33.7,5.5))),
 "AUSGANG_1_Parkplatz":("AUSGANG",ab+[(50.8,-2,E),p3(37,2,E),p3(37,-3.2,E+.1),p3(61.7,-3.2,E+.1),p3(61.7,-8,E)]),
 "AUSGANG_2_Vorplatz":("AUSGANG",ab+[(50.8,.4,E),(48,-3.4,E),(26.5,-4.6,E),p3(1.4,0,E),p3(1.4,-44,.02),p3(1.4,-54,.03)])}
ABLAUF+=[dict(schritt=i+1,name=n_,schlange=s_,wege=list(r_),regel=t_) for i,(n_,s_,r_,t_) in enumerate((
 ("Ankommen",None,[q for q in ROUTES if q.startswith("EINGANG_")],"einen Weg zufaellig waehlen"),("Ticket kaufen","TICKETS",["SCHLANGE_Tickets"]+[q for q in ROUTES if q.startswith("SCHALTER")],"hinten anstellen, an den ersten freien Schalter; mit Ticket Schritt ueberspringen: MIT_TICKET_zur_Treppe"),
 ("Treppe hoch",None,["TREPPE_1_links","TREPPE_2_rechts"],"mit Kinderwagen oder Rollstuhl BARRIEREFREI_1 und _2"),("Drehkreuz","DREHKREUZE",["SCHLANGE_Drehkreuze","DREHKREUZ_1","DREHKREUZ_2","DREHKREUZ_3"],"Drehkreuz 1 und 3 fuehren in Spur A, 2 in Spur B"),
 ("Auf Gondel warten","GONDEL_SPUR_A",["EINSTIEG_Spur_A","EINSTIEG_Spur_B"],"beide Spuren abwechselnd leeren, hoechstens 10 Personen je Gondel, danach Plaetze GONDEL_EINSTIEG"),("Aussteigen und gehen",None,["AUSGANG_1_Parkplatz","AUSGANG_2_Vorplatz"],"nur in Pfeilrichtung, nie durch die Drehkreuze zurueck")))]
ZO={"GONDEL_EINSTIEG":((6.5,11.4,F),"EINSTIEG"),"GONDEL_AUSSTIEG":((6.5,3.6,F),"AUSGANG"),"EINGANG":((21.6,1.4,E),"EINGANG"),"AUSGANG_1":((50.4,1.5,E),"AUSGANG"),"AUSGANG_2":(p3(1.4,0,E),"AUSGANG"),**{f"SCHALTER_{i+1}":((x,9.85,EB),"WARTEN") for i,x in enumerate(TK)},**{f"AUTOMAT_{i+1}":((14.6,3.2+i*1.2,EB),"WARTEN") for i in range(3)},**{f"DREHKREUZ_{i+1}":((21,y,F),"WARTEN") for i,y in enumerate(GY)},"LIFT_UNTEN":((35.1,10.1,EB),"EINSTIEG"),"LIFT_OBEN":((35.1,10.1,F),"EINSTIEG"),"SEILBAHN_ANSCHLUSS":((0,7.5,F),"TECHNIK")}
routes(ROUTES,"SM_Tal_Wegmarkierung",ST,ZO)
CAMS=[("Innen_Tal_Nah_Theke",(17.6,12.7,E+1.75),(16.2,10.8,E+.85),24),("Innen_Tal_Nah_Cafe",(41.2,10.3,F+1.65),(45.2,13.4,F+1.1),24),("Innen_Tal_Nah_Bank",(29.2,5.2,E+1.35),(32.2,2.8,E+.4),28),("Tal_Schiebetuer",(24.6,-4.6,E+1.65),(21.4,1.6,E+1.45),24),("Innen_Tal_Schiebetuer",(24.2,6.9,E+1.7),(21.6,1.4,E+1.5),20),("Innen_Tal_Warten_Tickets",(23.2,3.6,E+2.1),(16.5,8.2,E+.8),22),("Innen_Tal_Warten_Drehkreuze",(35.2,4.2,F+2.3),(24.5,8.4,F+.7),22),("Innen_Tal_Ausgang",(8.6,3.4,F+1.75),(24,2.7,F+1.5),20),("Innen_Tal_Spuren",(16.2,11.6,F+1.8),(7.5,13.0,F+.7),20),("Innen_Tal_Theke",(41.0,7.6,F+1.75),(45.2,11.4,F+.65),24),("Innen_Tal_Bank",(32.6,3.2,F+1.35),(30.2,1.1,F+.42),26),("Innen_Tal_Cafe",(34.8,8.0,F+1.55),(38.4,11.0,F+.5),26),("Innen_Tal_Recycling",(38.4,2.6,F+1.35),(39.2,.75,F+.55),32),("Tal_Mastkopf",(-19.5,1.5,14.2),(-13,6.5,13.6),32),("Innen_Tal_Antrieb",(7.0,9.6,11.6),(11.6,7.2,12.95),19),("Innen_Tal_Monitore",(18.3,13.55,10.35),(17.9,12.3,10.2),24),("Innen_Tal_Automat",(16.2,2.6,5.7),(13.4,4.6,5.0),28),("Innen_Tal_Schrank_ganz",(15.9,11.7,10.6),(14.8,14.2,10.0),28),("Innen_Tal_WC",(50.6,4.9,10.7),(56.5,8.9,10.4),24),("Innen_Tal_Taster",(17.95,12.98,10.55),(17.5,12.35,9.83),24),("Innen_Tal_Schaltschrank",(14.4,13.1,10.5),(14.2,14.25,10.42),45),("Innen_Tal_Leitstand",(19.15,14.1,10.95),(17.4,12.4,9.95),15),("Innen_Tal_Einstieg",(16.6,13.2,10.75),(3.5,9.2,10.3),20),("Tal_Stuetze",(-29,-8,3),(-13,7,11.5),30),("Tal_Fassade",(27,-13,6.2),(47,1,9.6),24),("Tal_Stelzen",(-10,-9,1.7),(9,4,8.4),24),("Tal_Gesamt",tuple(P(-22,-74,17)),tuple(P(16,-6,5)),27),("Tal_Parkplatz",tuple(P(66,-36.5,E+5.2)),tuple(P(24,-10,E+.6)),24),("Tal_Parkplatz_Detail",tuple(P(4.6,-15,E+1.7)),tuple(P(26,-6.2,E+.5)),26),("Tal_Eingang",(10.5,-9,E+1.7),(25,1.4,E+2.2),24),("Tal_Seite",(-16,-29,2.0),(12,3,7.6),23),("Tal_Klinker",tuple(P(-8.4,-22,1.5)),tuple(P(-2.9,-15,1.9)),30),("Tal_Schranke",tuple(P(83,-38,E+3)),tuple(P(60,-24,E+.8)),28),("Innen_Tal_Drehkreuz",(18.7,11.9,10.55),(21.2,9.2,9.75),24),("Innen_Tal_Foyer",(35.8,2.4,5.7),(17,9.5,5.6),20),("Innen_Tal_Halle",(35,2.2,10.7),(8,8.6,10.6),20)]; SUN=(52,0,-48)
LOOK=dict(sonne=5.2,weich=.009,farbe=(1,.90,.76),wolken=(3.1,1.4,0),horizont=(.74,.84,.96),zenit=(.07,.21,.58),w0=.52,himmel=.9,belichtung=.0,kontrast="AgX - Medium High Contrast",dunst=[6000,.80,.85,.90])
