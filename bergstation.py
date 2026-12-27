# Mountain station sunk into the slope: only the portal and the white lattice cladding emerge. Station floor -6.0, roof 0.0.
F=-6.0; C=-.95
def h(x,y):
    sm=lambda a,b,v:(lambda q:q*q*(3-2*q))(min(1,max(0,(v-a)/(b-a))))
    z=-6.35*sm(-3,-30,y); d=max(0,-y-30); z-=.24*d*d/(d+10); d=max(0,y-18); z+=.10*d*d/(d+16)
    if -26.45<x<-8 and y<0: z=min(z,-6.05*sm(-2.6,-13,y))
    return z+.35*sin(x*.05+1)*sm(16,60,abs(x)+max(0,y))+.0
b=part("SM_Berg_Halle",ST); hu=part("SM_Berg_Glashuelle",ST); dg=part("SM_Berg_Gruendach",ST); ho=part("SM_Berg_Eingangshof",ST); inn=part("SM_Berg_Einrichtung",ST); sg=part("SM_Berg_Schilder",ST); ga=part("SM_Berg_Garage",ST); ge=part("SM_Berg_Garagen_Ausstattung",ST)
TU="TUER"; KG="M_GlasKlar"; HH=5.25
# ---- hall x -8..8, y -30..0
[b.floor(*q_,F,.4,"M_Fliesen","M_Beton",side="M_Sichtbeton") for q_ in ((-8,-4.05,-30.2,-12.95),(4.05,8,-30.2,-17),(4.35,8,-17,-12.95),(-8,1.5,-12.95,0),(4.35,8,-12.95,0),(1.5,4.35,-2.15,0))]; b.box((-8,-30.2,-9),(8,-29.8,F-.36),"M_Sichtbeton")
Q=[(-7.9,-33.4,-6.5),(7.9,-33.4,-6.5),(7.9,-30.15,F+GRUBE-.01),(-7.9,-30.15,F+GRUBE-.01)]; Q=[(max(-7.2,min(7.2,x_)),y_,z_) for x_,y_,z_ in Q]; b.slab(Q,(0,0,-1.2),"M_Sichtbeton"); b.col_pts([V(q)+Z*d for q in Q for d in (0,-1.2)])
b.wall((8,-15.8,F),Y,X,15.8,5.2,.35,[(.8,3.4,0,2.7,(1,1),TU)],mat="M_StahlDunkel",inner="M_Sichtbeton"); b.wall((8,0,F),-X,Y,16,5.2,.35,[],mat="M_Sichtbeton",inner="M_Lamellen")
b.floor(-8,8,-30,0,-.14,.66,"M_Beton","M_Sichtbeton",side="M_Sichtbeton"); b.box((-7.65,-13,C-.12),(7.65,-.35,C-.0),"M_Decke")
for y in range(-29,0,4): b.beam((-7.65,y,C-.02),(7.65,y,C-.02),.35,.5,"M_Sichtbeton") if y<-13 else None
b.door((-8.42,-8,F),-Y,-X,3,2.7,t=.30); b.door((8,-15,F),Y,X,2.6,2.7,t=.35)
# glass wedge after the reference: grows out of the slope, front leans outwards, roof falls back to the plateau
fd=part("SM_Berg_Fassadendetails",ST); VT,ZV,ZH,ZU=33.6,5.0,.30,-7.2; GH=[1.2,6.25,8.9]
SEITE=[(0,0),(30.95,0),(VT,ZV-ZU),(0,ZH-ZU)]
glashaut(hu,(-8.45,0,ZU),-Y,Z,-X,SEITE,GH,[[(8,1.2),(11,1.2),(11,3.95),(8,3.95)]],x0=.8); glashaut(hu,(8.45,0,ZU),-Y,Z,X,SEITE,GH,[[(12.4,1.2),(15,1.2),(15,3.95),(12.4,3.95)]],x0=.4)
for s_,D in ((-1,(8,11)),(1,(12.4,15))):
    for p_,q_,z0 in ((0,D[0],-7.4),(D[0],D[1],-3.25),(D[1],31.,-7.4)): hu.col_box((min(s_*8.1,s_*8.5),-q_,z0),(max(s_*8.1,s_*8.5),-p_,.3))
    for a_,b_,c_,d_ in ((D[0]-.08,D[0],1.2,4.03),(D[1],D[1]+.08,1.2,4.03),(D[0],D[1],3.95,4.03)): hu.fbox((s_*8.45,0,ZU),-Y,Z,X*s_,(a_,c_,-.45),(b_,d_,.10),"M_Weiss",.005)
VF=V((0,-(VT-30.95),ZV-ZU)); VL=VF.length; VF=VF/VL; NF=V((0,-VF.z,VF.y)); vz=lambda z:(z-ZU)/VF.z; PW,PT=7.3,-.45
glashaut(hu,(-8.45,-30.95,ZU),X,VF,NF,[(0,0),(16.9,0),(16.9,VL),(0,VL)],[vz(ZU+q) for q in GH],[[(8.45-PW,-1),(8.45+PW,-1),(8.45+PW,vz(PT)),(8.45-PW,vz(PT))]],bw=2.414,matt=.08)
PX=-33.3                                                                     # deep portal frame
for q0,q1 in (((-PW,PX,-7.0),(-PW+.32,-30.0,PT)),((PW-.32,PX,-7.0),(PW,-30.0,PT)),((-PW+.32,PX,PT-.38),(PW-.32,-30.0,PT))): hu.box(q0,q1,"M_Sichtbeton"); hu.col_box(q0,q1)
for q0,q1 in (((-PW-.06,PX-.06,-7.0),(-PW+.10,PX+.02,PT+.06)),((PW-.10,PX-.06,-7.0),(PW+.06,PX+.02,PT+.06)),((-PW+.10,PX-.06,PT-.10),(PW-.10,PX+.02,PT+.06))): hu.box(q0,q1,"M_Weiss")
for x in (-PW+.33,PW-.37): fd.box((x,-31.2,F),(x+.04,-31.16,PT-.40),"M_LichtWeiss")
fd.box((-PW+.36,-31.2,PT-.42),(PW-.36,-31.16,PT-.385),"M_LichtWeiss")
tf=V((0,-30.95,ZU))+VF*vz(1.75); hu.fbox(tf,X,VF,NF,(-3.7,-.55,.05),(3.7,.55,.13),"M_StahlDunkel",.008); hu.text("BERGSTATION",tf+NF*.135,X,VF,NF,.62,"M_LichtWeiss",FONT)
DU=V((0,-VT,ZV-ZH)); DL=DU.length; DU=DU/DL; glasdach(dg,V((-8.65,.0,ZH+.30)),DU,X,V((0,(ZV-ZH)/VT,1)),DL+.3,17.3); dg.col_pts([(x,y,z+d) for x in (-8.65,8.65) for y,z in ((0,ZH),(-VT-.25,ZV)) for d in (0,.35)])
hu.box((-8.45,-.12,-.14),(8.45,.0,ZH+.05),"M_Weiss"); hu.rail([(-8.5,.12,.05),(8.5,.12,.05)],1.1,"M_Stahl",1.7,4)
PR=lambda x0,x1,y0,y1:dg.slab([(x0,y0,-.14),(x0,y0,.44),(x0,y1-5,.44),(x0,y1,.03),(x0,y1,-.14)],(x1-x0,0,0),"M_Gras")
VPZ=.05; belag(ho,[(-32,0.02),(13,0.02),(13,7),(-32,7)],VPZ); belag(ho,[(-26.45,-2.52),(-8.52,-2.52),(-8.52,0.02),(-26.45,0.02)],VPZ,frei=[[(S0-.3,-2.6),(S1_+.3,-2.6),(S1_+.3,-2.0),(S0-.3,-2.0)]] if 0 else ()); belag(ho,[(8.55,-1.84),(12.45,-1.84),(12.45,0.02),(8.55,0.02)],VPZ)
# ---- sunken entrance court on the left, broad stairs to the plateau
X0,X1,Y0,Y1=-26.,-8.45,-13.,-3.
[platten(ho,(0,0,F-.03),X,Y,Z,q,.8,.4,.006,.03,.004,"M_Pflaster",None,.5,.0012,.0012) for q in ([(X0-.45,Y0-.45),(X1,Y0-.45),(X1,-6),(X0-.45,-6)],[(8.45,-15.4),(12,-15.4),(12,-12.2),(8.45,-12.2)])]; ho.floor(X0-.45,X1,Y0-.45,-6,F-.03,.3,"M_Fuge","M_Beton",side="M_Sichtbeton"); ho.floor(-8.5,-8,-11,-8,F,.3,"M_Stahl","M_Beton")
S0,S1_=-20.2,-16.6                                                           # straight stair between concrete cheeks, dark recesses on both sides
for ea,eb in ((X0-.45,S0-.3),(S1_+.3,X1)):
    m=(ea+eb)/2; ho.wall((ea,-6,F),X,-Y,eb-ea,5.98,.35,[(m-ea-1.3,m-ea+1.3,0,2.9,(1,1),TU)],mat="M_Sichtbeton",inner="M_Schwarz"); ho.box((ea,-3.4,F),(eb,-2.55,-.02),"M_Schwarz"); ho.box((ea,-6,-.35),(eb,-2.55,-.0),"M_Sichtbeton"); ho.col_box((ea,-6,-.35),(eb,-2.55,0)); ho.col_box((ea,-3.4,F),(eb,-2.55,0)); ho.box((ea,-5.6,F),(eb,-3.4,F+.01),"M_Schwarz"); ho.window((m-1.3,-5.55,F),X,Z,-Y,(0,2.6,0,2.9),(2,1),"M_GlasDunkel",depth=0,fw=.07); ho.col_box((m-1.3,-5.6,F),(m+1.3,-5.5,F+2.9)); ho.rail([(ea+.1,-5.85,0),(eb-.1,-5.85,0)],1.1,"M_Stahl",1.6,5)
for x in (S0-.3,S1_): ho.slab([(x,-13.0,F-.3),(x,-2.55,F-.3),(x,-2.55,.12),(x,-3.2,.12),(x,-13.0,F+.25)],(.3,0,0),"M_Sichtbeton"); ho.col_pts([(x+d,y,z) for d in (0,.3) for y,z in ((-13,F-.3),(-2.55,F-.3),(-2.55,.12),(-13,F+.25))])
ho.M=Matrix.Translation(((S0+S1_)/2,0,0))@Matrix.Rotation(pi/2,4,"Z"); ho.stairs(-12.8,-2.55,-1.8,1.8,F,0,"M_Sichtbeton"); ho.M=Matrix()
bench(ho,-13.4,-6.5,F,2.) if False else None; binn(ho,-15.6,-6.4,F); lamp(ho,-25.6,-12.6,F,3.4,.5)
ho.box((-8.95,-11.2,F+2.78),(-8.46,-7.8,F+2.9),"M_StahlDunkel")
# ---- exit stairs on the right, stone walls (reference: steps up to the meadow)
A0,A1=8.45,12.
ho.floor(A0,A1,-15.4,-1.9,F-.03,.3,"M_Fuge","M_Beton",side="M_Sichtbeton"); ho.floor(8,A0+.05,-15,-12.4,F,.3,"M_Stahl","M_Beton")
ho.M=Matrix.Translation(((A0+A1)/2,0,0))@Matrix.Rotation(pi/2,4,"Z"); ho.stairs(-12.2,-1.9,-1.65,1.65,F,0,"M_Sichtbeton"); ho.M=Matrix()
ho.box((A1+.02,-15.85,-7),(A1+.45,-1.9,.0),"M_Beton"); ho.box((A0,-15.85,-7),(A1+.45,-15.42,-.6),"M_Beton"); bruchstein(ho,(A1+.02,-1.9,0),-Y,-X,[(0,-6),(13.5,-6),(13.5,-.02),(0,-.02)]); bruchstein(ho,(A1,-15.42,0),-X,Y,[(0,-6),(3.55,-6),(3.55,-.62),(0,-.62)]); ho.col_box((A1,-15.85,-7),(A1+.45,-1.9,0)); ho.col_box((A0,-15.85,-7),(A1+.45,-15.4,-.6)); ho.box((A0,-1.95,-7),(A1+.45,-1.85,-.02),"M_Sichtbeton")
ho.rail([(A1+.2,-15.6,-.0),(A1+.2,-2,0)],1.1,"M_Stahl",2,4); ho.rail([(A0+.2,-15.6,-.6),(A1+.2,-15.6,-.6)],1.1,"M_Stahl",2,4)
# ---- fit-out hall
OT=Matrix.Translation((0,-30,0))@Matrix.Rotation(pi/2,4,"Z"); inn.M=OT; fahrspur(inn,F,abzweig=True); inn.M=Matrix()
te=part("SM_Berg_Seilbahntechnik",TE); te.M=OT; spurtechnik(te,F,C-.05,gef=.12,abzweig=True); te.M=Matrix()
inn.M=Matrix.Translation((0,-12.2,0))@Matrix.Rotation(pi/2,4,"Z"); gates(inn,0,(2.0,3.1,4.2,5.3),F); inn.M=Matrix(); inn.rail([(-1.9,-12.2,F),(1.3,-12.2,F)],1.1,"M_Stahl",1.5,3); inn.rail([(-7.6,-12.2,F),(-5.4,-12.2,F)],1.1,"M_Stahl",1.2,3)
counter(inn,-3.6,1.0,-3.0,-2.2,F,-1,2); inn.screen(0,(0,-.45,F+2.4),-Y,1.4); inn.screen(1,(2,-.45,F+2.4),-Y,1.4); sg.sign("TI",(1,-3.1,F+3.1),-Y,2.4)
bench(inn,5.8,-4.2,F,2.4,1); bench(inn,5.8,-7.2,F,2.4,1); binn(inn,-5.4,-.75,F); kubus(inn,4.6,-2.6,7.6,-.4,F,2.6,(6.05,)); sg.sign("WC",(6.05,-2.7,F+2.35),-Y,1.2)
inn.box((4.95,-15.9,F),(7.6,-15.8,F+.01),"M_Gelb"); leitstand(inn,-7.7,-5.3,-18.4,-15.6,F,-1,"SM_Berg")
for y in (-2,-4.6,-7.2,-9.8,-12.2):
    for x in (-5,0,5): strip(inn,x,y,C-.12,2.4)
for y in range(-28,-14,4):
    for x in (-6.7,6.7): strip(inn,x,y+1.9,C,2.6,1)
sg.sign("EI^",(-8.5,-9.5,F+3.12),-X,2.2); sg.sign("ES^",(-3.65,-11.4,F+3.0),Y,2.4,"KZ"); sg.sign("AU^",(4.9,-15.9,F+3.25),-Y,2.0); sg.sign("AP^",(6.35,-28.6,F+3.1),Y,2.0) ; sg.sign("AU^",(7.6,-13.7,F+3.05),-X,2.0)
b.rail([(-1.6,-29.8,F),(1.6,-29.8,F)],1.1,"M_Stahl",1.5,3); b.rail([(-7.6,-29.8,F),(-4.3,-29.8,F)],1.1,"M_Stahl",1.5,3)
# ---- garage for piste vehicles, x -46..-26.45, y -22..-4, three bays to the slope
G0,G1,GY0,GY1=-47.,-26.45,-22.,-4.
ga.floor(G0,G1,GY0,GY1,F,.4,"M_Sichtbeton","M_Beton",side="M_Sichtbeton"); W=G1-G0
ga.wall((G0,GY0,F),X,-Y,W,5.2,.35,[(.75,6.55,0,4.5,(1,1),TU),(7.35,13.15,0,4.5,(1,1),TU),(13.95,19.75,0,4.5,(1,1),TU)],mat="M_Sichtbeton",inner="M_Sichtbeton"); ga.wall((G1,GY0,F),Y,X,18,5.2,.35,[(9.6,11.6,0,2.4,(1,1),TU)],mat="M_Sichtbeton",inner="M_Sichtbeton"); [bruchstein(ga,(G1,GY0,F),Y,X,ccw(q)) for q in ([(8.6,0),(9.5,0),(9.5,5.2),(8.6,5.2)],[(11.7,0),(18,0),(18,5.2),(11.7,5.2)],[(9.5,2.5),(11.7,2.5),(11.7,5.2),(9.5,5.2)])]; ga.wall((G0,GY1,F),-Y,-X,18,5.2,.35,[],mat="M_Sichtbeton",inner="M_Sichtbeton"); ga.wall((G1,GY1,F),-X,Y,W,5.2,.35,[],mat="M_Sichtbeton",inner="M_Sichtbeton")
ga.floor(-26.45,-26,-12.4,-10.4,F+.002,.3,"M_Stahl","M_Beton"); ga.door((G1,GY0+9.6,F),Y,X,2,2.4,t=.35,leaves=False)
ga.floor(G0,G1,GY0,GY1,-.14,.66,"M_Beton","M_Sichtbeton",side="M_Sichtbeton"); PR(G0-.38,G1+.38,GY0-.38,GY1); dg.col_box((G0,GY0,-.2),(G1,GY1-5,.44))
for x in range(-45,-27,4): ga.beam((x,GY0+.35,-.98),(x,GY1-.35,-.98),.35,.5,"M_Sichtbeton")
glashaut(ga,(G0-.45,GY0-.45,-1.25),X,Z,-Y,[(0,0),(W+.9,0),(W+.9,1.85),(0,1.85)],[],bw=1.79,innen=-.22,w=.12); ga.col_box((G0-.45,GY0-.5,-1.25),(G1+.45,GY0-.2,.6)); ga.box((G0-.5,GY0-.55,-1.35),(G1+.5,GY0,-1.25),"M_Weiss")
glashaut(ga,(G0-.45,GY1,-7),-Y,Z,-X,[(0,0),(18.45,0),(18.45,7.6),(0,7.6)],[1.,5.7],bw=2.3,innen=-.10,w=.14); ga.box((G1+.35,GY0-.5,-7),(G1+.5,GY0-.0,.6),"M_Weiss")
def torbahn(x,j):
    """Section j of the door: vertical in the opening, then around the bend under the ceiling."""
    def f_(f):
        s_=j*.9+.45+f*4.55; R_=.35; H_=4.42; b_=R_*pi/2
        if s_<H_: y,z,w=0,s_,0
        elif s_<H_+b_: w=(s_-H_)/R_; y,z=R_*(1-cos(w)),H_+R_*sin(w)
        else: y,z,w=R_+s_-H_-b_,H_+R_,pi/2
        return Matrix.Translation((x+2.9,GY0+.40+y,F+min(z,4.62)))@Matrix.Rotation(-w,4,"X")
    return f_
for i in range(3):                                                          # sectional doors: every section is a movable part; gate 2 stands open
    x=G0+.75+i*6.6
    for j in range(5):
        fn=torbahn(x,j); dp=beweglich(f"SM_Berg_Garagentor_{i+1}_{j+1}",ST,fn(1. if i==1 else 0.),fn); dp.fbox((0,0,0),X,Y,Z,(-2.95,-.025,-.443),(2.95,.025,.443),"M_Weiss",.006); [dp.box((-2.95,-.028,z-.004),(2.95,-.024,z+.004),"M_StahlDunkel") for z in (-.22,0,.22)] if j!=2 else [dp.fbox((-2.2+q*1.1,0,0),X,Y,Z,(-.48,-.031,-.28),(.48,.031,.28),"M_GlasDunkel",.01) for q in range(5)]
        dp.col_box((-2.95,-.025,-.443),(2.95,.025,.443)); [dp.cyl((g*2.95,.0,-.40),(g*3.03,0,-.40),.025,14,"M_Stahl") for g in (-1,1)]
    for g in (-1,1): ga.box((x+2.9+g*3.03-.03,GY0+.36,F),(x+2.9+g*3.03+.03,GY0+.44,F+4.4),"M_Verzinkt"); ga.box((x+2.9+g*3.03-.03,GY0+.75,F+4.60),(x+2.9+g*3.03+.03,GY0+5.1,F+4.64),"M_Verzinkt")
    ga.box((x+2.4,GY0-.62,-1.6),(x+3.4,GY0-.45,-1.45),"M_LichtWeiss")
# ---- exterior details: name on the portal, light lines, door frames, guards, formwork pattern, downpipes, roof edge
fd.box((G0-.3,GY0-.44,-1.362),(G1+.3,GY0-.39,-1.35),"M_LichtWeiss")
for i in range(3):
    x=G0+.75+i*6.6
    for a_,b_,c_,d_ in ((-.10,0,0,4.6),(5.8,5.9,0,4.6),(-.10,5.9,4.5,4.6)): ga.fbox((x,GY0,F),X,Z,-Y,(a_,c_,-.10),(b_,d_,.05),"M_StahlDunkel",.006)
    schrauben(fd,[(x+a_,GY0-.05,F+.3+j*.8) for a_ in (-.05,5.85) for j in range(6)],-Y,.014)
for x in (G0+.40,G0+6.95,G0+13.55,G1-.40):                                 # impact guards between the gates
    z=F+.0-.9*.075; fd.cyl((x,GY0-.9,z-.05),(x,GY0-.9,z+1.1),.11,24,"M_Gelb"); fd.cyl((x,GY0-.9,z+1.1),(x,GY0-.9,z+1.14),.11,24,"M_Gelb",.07); [fd.cyl((x,GY0-.9,z+c_),(x,GY0-.9,z+c_+.12),.112,24,"M_Schwarz") for c_ in (.45,.80)]; fd.cyl((x,GY0-.9,z-.02),(x,GY0-.9,z+.012),.17,24,"M_StahlDunkel"); fd.col_box((x-.11,GY0-1.01,z),(x+.11,GY0-.79,z+1.1))
    wandlampe(fd,(x,GY0,F+3.2),X,-Y)
fd.box((G0+.1,GY0-.36,F-.02),(G1-.1,GY0-.14,F+.004),"M_Schwarz"); [fd.box((G0+.1+i*.06,GY0-.35,F+.002),(G0+.13+i*.06,GY0-.15,F+.010),"M_Verzinkt") for i in range(338)]        # drainage channel
schalung(fd,(G1,GY0+.02,F),Y,X,8.4,5.2,[(-.1,.2,-1,9)]); fallrohr(fd,G1+.12,GY0+.9,F,-1.3,X)
for x0,x1 in ((X0-.45,S0-.3),(S1_+.3,X1)): m=(x0+x1)/2-x0; schalung(fd,(x0,-6,F),X,-Y,x1-x0,5.6,[(m-1.5,m+1.5,-1,3.1)]); wandlampe(fd,(x0+m-1.75,-6,F+2.3),X,-Y); wandlampe(fd,(x0+m+1.75,-6,F+2.3),X,-Y)
for x,y in ((-41,-15),(-36,-9),(-31,-15)): fd.cyl((x,y,.42),(x,y,.95),.16,20,"M_Verzinkt"); fd.cyl((x,y,.95),(x,y,1.02),.26,20,"M_Stahl",.05)
kamera(fd,-6.2,-30.5,PT-.38); kamera(fd,G0+10.2,GY0-.25,-1.36)
# concrete drive ramp in front, stone wing walls
RZ=lambda y:F+(y+22)*.075
Q=[(G0,-36,RZ(-36)),(G1,-36,RZ(-36)),(G1,GY0,F),(G0,GY0,F)]; ga.slab(Q,(0,0,-.3),"M_Sichtbeton"); ga.col_pts([V(q)+Z*d for q in Q for d in (0,-.3)])
for k_ in range(20): y=-35.6+k_*.68; ga.box((G0+.2,y,RZ(y)-.01),(G1-.2,y+.07,RZ(y+.07)+.012),"M_Beton")
for x in (G0-.45,G1):
    Q=[(x,-36.5,-8.6),(x,GY0-.5,-8),(x,GY0-.5,h(x,GY0)+.5),(x,-31,h(x,-31)+.45),(x,-36.5,h(x,-36.5)+.25)]; ga.slab(Q,(.45,0,0),"M_Beton"); xi,ni=(G0,X) if x<G0 else (G1,-X)
    for a_,b_ in ((-36.5,-31.),(-31.,GY0-.5)):
        tp=lambda y:h(x,y)+(.25 if y<-36 else .45 if y<-30 else .5)-.02; bruchstein(ga,(xi,0,0),Y,ni,[(a_,RZ(a_)-.1),(b_,RZ(b_)-.1),(b_,tp(b_)),(a_,tp(a_))]); ga.beam((x+.225,a_,tp(a_)+.05),(x+.225,b_,tp(b_)+.05),.60,.10,"M_Beton"); [ga.col_pts([V(Q[i_])+X*d for i_ in I_ for d in (0,.45)]) for I_ in ((0,3,4),(0,1,2,3))]
ga.M=Matrix()
# workshop equipment: real shelves, bench with drawers and tool wall. No vehicles inside, the bays stay free for the game
regal(ge,(-46.4,-5.05,F),0.,3); regal(ge,(-31.2,-5.05,F),0.,2); regal(ge,(G0+1.05,-17.2,F),pi/2,4)
wx=-39.6; ge.box((wx,-5.15,F+.88),(wx+3.6,-4.42,F+.94),"M_Holz"); [ge.box((wx+a,-5.05,F),(wx+a+.06,-4.99,F+.88),"M_StahlDunkel") for a in (.02,3.52)]; [ge.box((wx+a,-4.5,F),(wx+a+.06,-4.44,F+.88),"M_StahlDunkel") for a in (.02,3.52)]
for q in range(2):
    a=wx+.2+q*2.2; ge.box((a,-5.08,F+.08),(a+1.,-4.45,F+.87),"M_StahlDunkel")
    for j in range(5): ge.fbox((a+.5,-5.08,F+.13+j*.148),X,-Y,Z,(-.48,0,0),(.48,.018,.138),"M_Rot",.004); ge.box((a+.12,-5.118,F+.225+j*.148),(a+.88,-5.098,F+.24+j*.148),"M_Stahl")
ge.box((wx,-4.40,F+1.1),(wx+3.6,-4.37,F+2.2),"M_StahlDunkel"); ge.col_box((wx,-5.15,F),(wx+3.6,-4.37,F+.95))
for j in range(9): x=wx+.25+j*.2; L_=.16+j*.022; ge.cyl((x,-4.42,F+2.05-L_),(x,-4.42,F+2.05),.007,10,"M_Stahl"); ge.cyl((x,-4.43,F+2.05),(x,-4.41,F+2.05),.02+j*.001,14,"M_Stahl"); ge.cyl((x,-4.43,F+2.05-L_),(x,-4.41,F+2.05-L_),.018+j*.001,14,"M_Stahl")
for j in range(6): x=wx+2.25+j*.2; ge.cyl((x,-4.42,F+1.95),(x,-4.42,F+2.07),.016,14,("M_Rot","M_Gelb","M_WegBlau")[j%3]); ge.cyl((x,-4.42,F+1.78),(x,-4.42,F+1.95),.005,8,"M_Stahl")
for j in range(3): x=wx+.5+j*.75; ge.beam((x,-4.42,F+1.25),(x,-4.42,F+1.55),.03,.03,"M_Holz"); ge.fbox((x,-4.42,F+1.57),X,Y,Z,(-.07,-.02,-.02),(.07,.02,.025),"M_StahlDunkel",.005)
ge.box((wx+1.55,-4.95,F+.94),(wx+1.85,-4.7,F+.98),"M_StahlDunkel"); ge.fbox((wx+1.7,-4.95,F+1.03),X,Y,Z,(-.09,-.16,-.05),(.09,.02,.06),"M_WegBlau",.01); ge.cyl((wx+1.7,-5.25,F+1.02),(wx+1.7,-5.10,F+1.02),.014,12,"M_Stahl"); ge.cyl((wx+1.6,-5.24,F+1.02),(wx+1.8,-5.24,F+1.02),.008,10,"M_Stahl")
[rad(ge,-34.6,-4.95,F+j*.25,.42,.24) for j in range(4)]; ge.col_box((-35.05,-5.4,F),(-34.15,-4.5,F+1))
for x in (G0+.7,G1-.7): ge.beam((x,GY0+.6,-1.75),(x,GY1-.5,-1.75),.18,.3,"M_Gelb")
ge.beam((G0+.7,-9.5,-1.6),(G1-.7,-9.5,-1.6),.3,.42,"M_Gelb"); ge.box((-31.5,-9.8,-2.35),(-30.7,-9.2,-1.8),"M_Rot"); ge.cyl((-31.1,-9.5,-3.2),(-31.1,-9.5,-2.3),.02,6,"M_Schwarz")
for i in range(3):
    x=G0+3.65+i*6.6; [strip(ge,x+d,y,C-.3,2.8,1) for d in (-1.9,1.9) for y in (-18,-13.5,-8)]
    for d in (-2.4,2.4): ge.box((x+d-.05,-20.5,F),(x+d+.05,-7.5,F+.008),"M_Gelb")
UE_=lambda q:[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)]
json.dump(dict(hinweis="Leere Stellplaetze in der Garage, Unreal-Koordinaten in cm. yaw = Fahrzeugfront zum Tor.",anzahl=3,slots=[dict(id=f"G{i+1:02d}",typ="garage",mitte=UE_((G0+3.65+i*6.6,-13.6,F)),yaw=90.,breite=480,laenge=1000,einfahrt=UE_((G0+3.65+i*6.6,-30,RZ(-30))),tor=i+1,belegt=False) for i in range(3)]),open(f"{ROOT}/export/Bergstation_parkplatz.json","w"),indent=1)
# ---- terrain with exact openings: the building sits below the surface, no landscape hole needed above the mesh
holes=[(-32,13,0,7),(-26.45,-8.45,-2.55,0),(8.45,12.45,-1.85,0),(-8.45,8.45,-31,0),(X0-.45,X1,Y0-.45,Y1+.45),(A0,A1+.45,-15.85,-1.85),(G0-.45,G1+.45,GY0-.45,GY1),(G0,G1,-36,GY0)]
def mt(x,y): return "M_Gras" if (0<=y<12 and -34<x<31) or (-20.6<x<-16.2 and -2.6<y<2) or (-41<x<-32.5 and -62<y<-36) or (0<=y<2.4 and -32<x<14) else "M_Gras"
um=terrain_part("SM_Berg_Gelaende",UM,h,span(-130,110,2.5)+[-26.45,-8.45,-32,14,31,-34,-20.6,-16.2,-24.6,-21.4,-41,-32.5,13],span(-130,90,2.5)+[2.4,0,12,7],holes,mt)
INB=[(-32.8,13.8,-2.8,7.8),(-8.9,8.9,-34,.2),(X0-.6,X1,Y0-.6,Y1+.6),(A0,A1+.6,-16,-1.7),(G0-.6,G1+.6,-37,GY1+.1)]
fr=lambda x,y: not any(a<x<b and c<y<d for a,b,c,d in INB) and mt(x,y)=="M_Gras" and not (abs(x)<1.3 and -42.4<y<-39.6)
um.vorschau=1; um.kc=PREV; um.col=PREV
for _ in range(9000):                                                       # meadow around the station: preview only, never exported
    x,y=rn.uniform(-66,36),rn.uniform(-64,30)
    if all(fr(x+a,y+b_) for a,b_ in ((.9,0),(-.9,0),(0,.9),(0,-.9))): FERN.append((f"SM_Gras_Wiese_{rn.randint(1,3)}",x,y,h(x,y),rn.uniform(.8,1.3)))
dk=lambda x,y:(-8.3<x<8.3 and -30.8<y<-.3 and not(-5.2<x<5.4 and y>-19.4) and not(-1.6<x<5 and -24<y<-19)) or (G0<x<G1 and GY0<y<GY1)
scatter("Wiese",G0-1,G1+1,GY0-1,0,.62,lambda x,y:.44 if x<G1+1 and y<GY1-5 or x>-9 and y<-5 else .2,dk,(.45,.8)); scatter("Rasen",G0-1,G1+1,GY0-1,0,1.0,lambda x,y:.44 if x<G1+1 and y<GY1-5 or x>-9 and y<-5 else .2,dk,(.8,1.3))
# hall equipment, screens, line tower, ropes, cabin course
for i in range(2): schrank(inn,7.35,-20.2-i*.95,F,-X)
for i,(x,y,n,w) in enumerate(((-7.2,-23,X,2.0),(7.2,-26,-X,2.0),(0,-10.6,Y,2.2))): bildschirm(f"SM_Berg_Bildschirm_Halle_{i+1}",(x,y,F+3.0),n,w,w*.5625); u_=Z.cross(n); [inn.cyl(V((x,y,F+2.95+w*.28))+u_*d-n*.03,V((x,y,C))+u_*d-n*.03,.014,10,"M_Stahl") for d in (-w*.35,w*.35)]
bildschirm("SM_Berg_Bildschirm_Aussen_1",(-9.75,-6.05,F+2.1),-Y,1.7,.96,.04); stele("SM_Berg_Bildschirm_Stele",-13.5,3.6,VPZ,(-.3,.954,0),ho)
STX,ST1,ST2=-11.,0.,-.14; steig=seillinie(STX,ST1,ST2)
sz=part("SM_Berg_Einfahrtsstuetze",TE); sz.M=OT@Matrix.Translation((STX,0,0)); KH=kopfhoehe(F+SEIL+steig(STX),ST1,ST2); mast(sz,h(0,-30+STX),KH,1); sz.M=Matrix(); rollen("Berg",OT@Matrix.Translation((STX,0,0)),KH,-ST2,-ST1,1)
sl=part("SM_Berg_Seil",TE); sl.M=OT; [seil(sl,[(x,s_*2.9,F+SEIL+steig(x)) for x in (0,STX+3.2,*(STX+3-.25*k for k in range(25)),STX-3.2,-46,-90)]) for s_ in (-1,1)]; sl.M=Matrix()
B_=bahn(F,0.,steig); gondeln(B_,OT,4,[(zeit(B_,6.6,1),1.),(zeit(B_,6.0,-1),1.),(zeit(B_,-6.5,1),0.),(zeit(B_,-27.,-1),0.)])
exec(open(ROOT+"/garagierung.py",encoding="utf8").read())
# ---- routes. Cabin lanes at x=-2.9 (boarding) and x=2.9 (leaving)
ab=[(3.4,-23,F),(5.3,-23,F)]
ROUTES={"EINGANG_Plateau_Tickets":("EINGANG",[(-18.4,6,h(-18.4,6)),(-18.4,-2.55,0),(-18.4,-12.8,F),(-14,-12.4,F),(-9.6,-9.4,F),(-6.6,-9.2,F),(-2.6,-5.2,F),(0,-3.9,F)]),
 "EINSTIEG_zur_Gondel":("EINSTIEG",[(-.4,-3.9,F),(-3.65,-8,F),(-3.65,-14.0,F),(-4.55,-15.2,F),(-4.75,-19.0,F),(-6.1,-20.5,F),(-6.1,-23,F),(-3.4,-23,F)]),
 "AUSGANG_1_Treppe_Plateau":("AUSGANG",ab+[(5.9,-16.2,F),(6.6,-13.8,F),(9.6,-13.8,F),(10.2,-12.2,F),(10.2,-1.9,0),(10.2,2,0),(10.2,9,h(10.2,9))]),
 "AUSGANG_2_Piste":("AUSGANG",ab+[(6.2,-25,F),(6.3,-30.15,F),(6.3,-33.4,-6.5),(8.5,-37,h(8.5,-37)),(12,-46,h(12,-46))]),
 "PERSONAL_Hof_zur_Garage":("EINGANG",[(-10.5,-9.6,F),(-14,-12.8,F),(-17,-13.3,F),(-22,-12.8,F),(-24.6,-11.4,F),(-27.35,-11.4,F)]),
 "FAHRZEUG_Ausfahrt_Tor2":("FAHRZEUG",[(G0+10.25,-10.5,F),(G0+10.25,-22,F),(G0+10.25,-36,RZ(-36)),(G0+10.25,-52,h(G0+10.25,-52))])}
ZO={"GONDEL_EINSTIEG":((-3.4,-23,F),"EINSTIEG"),"GONDEL_AUSSTIEG":((3.4,-23,F),"AUSGANG"),"EINGANG":((-8.2,-9.2,F),"EINGANG"),"AUSGANG_1":((10.2,-1.9,0),"AUSGANG"),"AUSGANG_2_PISTE":((6.3,-30,F),"AUSGANG"),"TICKETS":((0,-3.9,F),"WARTEN"),"DREHKREUZE":((-3.65,-12.2,F),"WARTEN"),"GARAGE_TOR_1":((G0+3.65,-22,F),"FAHRZEUG"),"GARAGE_TOR_2":((G0+10.25,-22,F),"FAHRZEUG"),"GARAGE_TOR_3":((G0+16.85,-22,F),"FAHRZEUG"),"SEILBAHN_ANSCHLUSS":((0,-30,F),"TECHNIK")}
routes(ROUTES,"SM_Berg_Wegmarkierung",ST,ZO)
CAMS=[("Innen_Berg_Antrieb",(1.7,-19.6,-3.1),(.2,-14.0,-1.55),24),("Innen_Berg_Garagierung",(-22.3,3.6,-8.9),(-5,17.5,-10.7),17),("Innen_Berg_Gleise",(4.3,22.5,-9.5),(-9,9.0,-10.6),18),("Innen_Berg_Weiche",(4.9,-13.2,-3.5),(2.3,-16.6,-2.0),24),("Innen_Berg_Weiche_unten",(1.2,3.6,-9.4),(2.4,6.2,-8.0),26),("Innen_Berg_Rampe",(6.9,-3.4,-3.4),(1.6,-13.5,-5.6),20),("Innen_Berg_Leitstand",(-5.55,-15.95,-3.95),(-7.0,-18.0,-5.05),15),("Innen_Berg_Stuhl",(-7.45,-16.2,-4.5),(-6.35,-17.1,-5.3),24),("Innen_Berg_Leitstand_aussen",(-3.2,-14.2,-4.2),(-6.2,-17.0,-4.8),24),("Innen_Berg_Einstieg",(6.9,-14.0,-4.2),(1.4,-25,-4.4),20),("Berg_Keil",(-34,-62,1.5),(-2,-22,-1.0),30),("Berg_Tore",(-47.5,-33.5,-5.2),(-36,-21,-3.4),24),("Berg_Vorlage",(-16.29,-57.06,9.25),(-16.29+.398*50,-57.06+.848*50,9.25-.350*50),31.65,516/387),("Berg_Garage",(-52,-58,3),(-33,-20,-3.2),30),("Berg_Gesamt",(-22,-80,19),(-19,-14,-3),30),("Berg_Portal",(-13,-47,-4.6),(0,-24,-3.0),24),("Berg_Eingang",(-29,9,7),(-13,-8,-4),24),("Innen_Berg_Halle",(6.8,-3.6,-3.9),(-2,-24,-4.4),19),("Innen_Berg_Garage",(-28.4,-19.6,-3.9),(-42,-7,-4.5),20),("Innen_Berg_Regal",(-42.6,-8.6,-4.5),(-44.6,-4.8,-4.9),26)]; SUN=(38,0,-40)
LOOK=dict(sonne=4.8,weich=.01,farbe=(1,.96,.90),wolken=(.4,2.2,0),horizont=(.76,.84,.94),zenit=(.10,.25,.60),w0=.50,himmel=1.05,belichtung=-.05,kontrast="AgX - Medium High Contrast",dunst=[2500,.90,.91,.90])
