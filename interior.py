# Interior fit-out. Executed inside build.py. Levels: E0=0.10 ticket hall, E1=3.00 concourse, 6.80 + 11.20 restaurant, 14.95 roof.
r0=random.Random(12)
gi=part("SM_Basis_Innenausbau",BASE); mo=part("SM_Basis_Moebel",BASE); sg=part("SM_Basis_Schilder",BASE); sd=part("SM_Basis_Skidepot",BASE)
S1,S2,S3=(36,41.2,-4.9,-2.9),(30.8,36,1.6,3.6),(21.6,28,-4.9,-2.9)
# floors and stairs of the wing
gi.floor(20.3,49.7,-5.7,4.7,.10,.3,"M_Fliesen","M_Beton"); gi.floor(20.3,49.7,-5.7,4.7,3.0,.3,"M_Fliesen","M_Decke",[S1,S2],"M_Putz"); gi.floor(27.2,49.7,-5.7,4.7,7.6,.3,"M_Beton","M_Decke",side="M_Putz"); gi.floor(20.3,27.2,-2.1,4.7,7.6,.3,"M_Beton","M_Decke",side="M_Putz")
gi.stairs(36,41.2,-4.9,-2.9,.1,3.0); gi.stairs(30.8,36,1.6,3.6,.1,3.0); gi.stairs(28,21.6,-4.9,-2.9,3.0,6.8)
gi.floor(20.0,21.6,-5.4,-2.2,6.8,.25,"M_Fliesen","M_Decke",side="M_Putz"); gi.rail([(20.35,-2.25,6.8),(21.6,-2.25,6.8),(21.6,-2.85,6.8)],1.05,"M_Stahl",1,3)
gi.box((20.3,-2.1,7.3),(27.35,-1.95,11.4),"M_Putz"); gi.box((27.2,-5.7,7.3),(27.35,-1.95,11.4),"M_Putz"); gi.box((20.3,-5.7,10.3),(27.3,-2,10.4),"M_Decke")
gi.rail([(41.2,-2.85,3),(36,-2.85,3),(36,-4.95,3),(41.2,-4.95,3)],1.05,"M_Stahl",1.3,3); gi.rail([(36,1.55,3),(30.75,1.55,3),(30.75,3.65,3),(36,3.65,3)],1.05,"M_Stahl",1.3,3)
gi.box((20.35,-5.68,3.0),(49.7,-5.60,4.1),"M_Lamellen"); gi.box((49.55,-5.7,.1),(49.7,4.7,2.7),"M_Lamellen")
for x in (36.0,46.0): gi.cyl((x,-1.4,3),(x,-1.4,7.3),.2,20,"M_Putz"); gi.cyl((x,-1.4,3),(x,-1.4,3.25),.23,20,"M_Stahl"); gi.col_box((x-.2,-1.6,3),(x+.2,-1.2,7.3))
for x in (28,38.5,44): gi.cyl((x,-.6,.1),(x,-.6,2.7),.18,20,"M_Putz"); gi.col_box((x-.18,-.78,.1),(x+.18,-.42,2.7))
for z,ys,xs in ((7.3,(-3.9,-.4,3.0),range(29,49,4)),(2.7,(-4.2,0,3.4),range(22,49,4)),(7.1,(-.6,2.6),range(53,69,4))):
    for y in ys:
        for x in xs:
            if z==2.7 and (S1[0]-1.5<x<S1[1]+1 and y<-2 or S2[0]-1.5<x<S2[1]+1 and y>1): continue
            gi.box((x-1.1,y-.09,z-.06),(x+1.1,y+.09,z),"M_LichtWeiss"); gi.box((x-1.14,y-.13,z-.045),(x+1.14,y+.13,z+.0),"M_StahlDunkel")
gi.box((22,-3.95,10.24),(26,-3.8,10.3),"M_LichtWeiss")
# door frames
for o,u,n,w,h in (((43.6,5,3),-X,Y,2,2.2),((48.8,5,.1),-X,Y,2.6,2.4),((20,-2.6,.1),-Y,-X,2.8,2.4)): gi.door(o,u,n,w,h)
for o,u,n,w,h in (((31,5,.1),-X,Y,9,2.5),((61.4,5,3),-X,Y,2.8,2.4),((20,-2.4,6.8),-Y,-X,2.8,2.5)): gi.door(o,u,n,w,h,leaves=False)
hA.M=MA
for a,b_ in ((10,13),(16.8,19.6)): hA.door((b_,6.5,3),-X,Y,b_-a,2.45,leaves=False,t=.38)
hA.M=MB; hB.M=MB; hB.door((19.4,6.3,3),-X,Y,2.8,2.45,leaves=False,t=.38); hB.M=hA.M=Matrix()

def skis(p,x,y,z,c,lean=0,axis=0):
    """Pair of skis standing upright, leaning by lean metres."""
    for d in (-.045,.045):
        a=(x+(d if axis==0 else 0),y+(d if axis else 0),z); b_=(a[0]+(0 if axis==0 else lean),a[1]+(lean if axis==0 else 0),z+1.62); w=(.075,.02) if axis==0 else (.02,.075)
        p.beam(a,b_,w[0],w[1],c); e=V(b_); p.beam(e,e+V((0,.05,.14)),w[0]*.9,w[1],c); m=V(a).lerp(V(b_),.45); p.box(m-V((.045,.05,.12)),m+V((.045,.05,.12)),"M_Schwarz")
SC=("M_Rot","M_WegBlau","M_Orange","M_Weiss","M_WegGruen","M_Schwarz","M_WegLila")
def bench(p,x,y,z,w=2.,ax=0):
    q=lambda a,b_,c,d,e,f,m:p.box((x+a,y+c,z+e),(x+b_,y+d,z+f),m) if ax==0 else p.box((x+c,y+a,z+e),(x+d,y+b_,z+f),m)
    for k in range(4): q(-w/2,w/2,-.22+k*.115,-.22+k*.115+.1,.42,.47,"M_Holz")
    for s in (-w*.38,w*.38): q(s-.03,s+.03,-.2,.2,0,.42,"M_StahlDunkel")
    p.col_box((x-w/2,y-.24,z),(x+w/2,y+.24,z+.47)) if ax==0 else p.col_box((x-.24,y-w/2,z),(x+.24,y+w/2,z+.47))
def plant(p,x,y,z,h=1.5):
    p.cyl((x,y,z),(x,y,z+.5),.22,14,"M_Beton",r2=.3); p.cyl((x,y,z+.5),(x,y,z+.52),.27,14,"M_Holz")
    for k in range(26):
        a=k*2.4; q=.25+.5*r0.random(); t_=V((x+q*cos(a),y+q*sin(a),z+.6+(h-.6)*r0.random())); b_=V((x,y,z+.5)); m=b_.lerp(t_,.6)+Z*.18; sde=V((-sin(a),cos(a),0))*.06
        p.poly([b_,m-sde,t_,m+sde],"M_Gruen",Z); p.poly([b_,m-sde,t_,m+sde],"M_Gruen",-Z)
    p.col_box((x-.28,y-.28,z),(x+.28,y+.28,z+1.2))
def bin_(p,x,y,z):
    for k in range(3): p.box((x-.6+k*.4,y-.18,z),(x-.6+k*.4+.38,y+.18,z+.95),"M_Stahl"); p.box((x-.52+k*.4,y-.185,z+.68),(x-.52+k*.4+.22,y+.185,z+.8),("M_WegBlau","M_WegGruen","M_Schwarz")[k])
    p.col_box((x-.6,y-.18,z),(x+.6,y+.18,z+.95))
def extinguisher(p,x,y,z): p.cyl((x,y,z+.9),(x,y,z+1.38),.08,12,"M_Rot"); p.cyl((x,y,z+1.38),(x,y,z+1.46),.03,8,"M_Schwarz")
# ---- E0 ticket hall
mo.box((42,-5.65,.1),(48.8,-4.75,1.1),"M_Lamellen"); mo.box((41.9,-5.65,1.1),(48.9,-4.6,1.16),"M_Schwarz"); mo.col_box((41.9,-5.7,.1),(48.9,-4.6,1.2))
for x in (43,45.2,47.4):
    mo.window(V((x-.95,-4.72,1.16)),X,Z,Y,(0,1.9,.12,1.1),(1,1),"M_Glas",depth=0,fw=.04); mo.box((x-.3,-5.25,1.16),(x-.05,-5.2,1.5),"M_Schwarz"); mo.box((x+.2,-5.0,1.16),(x+.4,-4.85,1.24),"M_StahlDunkel")
    mo.screen(0 if x<44 else 1,(x,-5.6,2.05),Y,.8); mo.box((x-.8,-5.68,1.62),(x+.8,-5.62,2.48),"M_Lamellen")
for x in (43,45.2): mo.rail([(x+1.05,-3.9,.1),(x+1.05,-2.6,.1)],1.0,"M_Stahl",1.3,1)
for k in range(2):                                                         # self-service ticket machines
    x=39.6+k*1.0; mo.box((x-.35,4.05,.1),(x+.35,4.7,2.0),"M_Rot"); mo.box((x-.24,4.03,1.2),(x+.24,4.06,1.65),"M_Bildschirm"); mo.box((x-.12,4.03,.75),(x+.12,4.06,.85),"M_Schwarz"); mo.col_box((x-.35,4.05,.1),(x+.35,4.7,2))
bench(mo,41,1.2,.1,2.4); plant(mo,49,3.9,.1,1.7); bin_(mo,44.2,4.45,.1); extinguisher(mo,38.4,4.6,.1)
# ---- E1 concourse
for k in range(12):                                                        # lockers on the south wall
    x=29.0+k*.5
    for j in range(3): mo.box((x,-5.6,3.05+j*.62),(x+.48,-5.1,3.65+j*.62),"M_Blech" if (k+j)%4 else "M_Orange"); mo.box((x+.38,-5.1,3.3+j*.62),(x+.42,-5.08,3.42+j*.62),"M_Stahl")
mo.col_box((29,-5.65,3),(35,-5.1,4.95))
mo.box((21,.6,3),(26.6,4.7,5.9),"M_Lamellen"); mo.box((20.95,.55,5.9),(26.65,4.7,6.0),"M_StahlDunkel"); mo.col_box((21,.6,3),(26.6,4.7,6))          # WC core
for x in (22.4,24.9): mo.box((x-.45,.54,3),(x+.45,.6,5.05),"M_Weiss"); mo.box((x+.3,.49,3.95),(x+.36,.54,4.1),"M_Stahl"); mo.cyl((x,.53,4.62),(x,.54,4.62),.12,16,"M_StahlDunkel")
for x in (44.6,47.6): bench(mo,x,-1.4,3,2.2)
bench(mo,31.5,-.15,3,2.2)
for k in range(2): x=37.9+k*1.05; mo.box((x-.48,4.0,3),(x+.48,4.7,4.95),("M_Rot","M_WegBlau")[k]); mo.box((x-.4,3.98,3.7),(x+.15,4.01,4.8),"M_GlasDunkel"); mo.box((x+.22,3.98,4.1),(x+.4,4.01,4.5),"M_LichtWeiss")
mo.col_box((37.4,4.0,3),(39.45,4.7,4.95)); plant(mo,40.4,4.35,3); plant(mo,49.2,4.3,3,1.8); bin_(mo,46.4,4.45,3); extinguisher(mo,41.0,4.62,3); plant(mo,29,4.2,3,1.6)
mo.screen(1,(39,-5.58,5.15),Y,1.5); mo.screen(0,(41.2,-5.58,5.15),Y,1.5); mo.screen(0,(47.8,4.68,4.7),-Y,1.3)
for x in (44.5,47): 
    mo.poly([(x+a,-5.59,b_) for a,b_ in ((-.8,4.4),(.8,4.4),(.8,6.6),(-.8,6.6))],"M_Poster",Y,[(q,w_) for q,w_ in ((.5 if x>45 else .17,.0),(.333 if x>45 else 0,0),(.333 if x>45 else 0,1),(.5 if x>45 else .17,1))]); mo.box((x-.85,-5.61,4.35),(x+.85,-5.595,6.65),"M_StahlDunkel")
# ---- boarding gates between concourse and lower ropeway
for y in (-4.05,-3.0,-1.95,-.9):
    mo.box((54.4,y-.13,3),(55.8,y+.13,4.0),"M_Stahl"); mo.box((54.35,y-.15,4.0),(55.85,y+.15,4.05),"M_Schwarz"); mo.box((54.5,y-.06,4.05),(54.7,y+.06,4.2),"M_WegGruen"); mo.col_box((54.4,y-.13,3),(55.8,y+.13,4.05))
    if y<-1: mo.box((55.05,y+.13,3.45),(55.4,y+.155,3.95),"M_Glas"); mo.box((55.05,y+.895,3.45),(55.4,y+.92,3.95),"M_Glas")
mo.rail([(50.3,-.55,3),(54.4,-.55,3)],1.05,"M_Stahl",1.4,3); mo.rail([(55.8,-.6,3),(63.4,-.6,3)],1.05,"M_Stahl",1.5,3)
bench(mo,57.6,-1.05,3,2.0); mo.screen(0,(69.66,2.4,5.0),-X,1.6); mo.screen(1,(69.66,.5,5.0),-X,1.6); plant(mo,69.1,4.1,3,1.8); bin_(mo,64.6,4.45,3); bench(mo,54.6,4.35,3,2.4); extinguisher(mo,56.8,4.62,3)
gi.box((50.3,4.62,3),(57,4.7,4.1),"M_Lamellen"); gi.box((63,4.62,3),(69.7,4.7,4.1),"M_Lamellen"); gi.box((69.6,HY(69.7)+.1,3),(69.7,4.7,4.1),"M_Lamellen")
# ---- corridor to the restaurant, stairs to the lounge
gi.floor(11.0,19.7,-6.1,4.7,6.795,.3,"M_Holz","M_StahlDunkel"); gi.floor(11.0,19.7,-6.1,4.7,11.195,.3,"M_Holz","M_Decke",[(12.7,18.8,1.4,3.6)],"M_Putz")
gi.stairs(18.8,12.7,1.4,3.6,6.8,11.2,"M_Holz"); gi.rail([(12.7,1.35,11.2),(18.85,1.35,11.2),(18.85,3.65,11.2),(12.7,3.65,11.2)],1.05,"M_Stahl",1.4,3)
gi.box((19.6,-2.2,6.8),(19.7,4.7,9.5),"M_Lamellen"); gi.box((13.2,4.62,6.8),(19.6,4.7,7.75),"M_Lamellen")
for y in (-4.4,-.6): 
    for x in (13.5,17): 
        for z in (10.89,14.0): gi.box((x-.9,y-.07,z-.06),(x+.9,y+.07,z),"M_LichtWeiss")
gi.box((10.4,-6.1,14.0),(19.7,4.7,14.06),"M_Decke")
bench(mo,15,-5.7,6.8,2.4); plant(mo,18.9,-5.6,6.8,1.7); mo.screen(2,(19.58,.2,8.5),-X,1.2); plant(mo,19.1,-5.5,11.2,1.7); bench(mo,15,-5.7,11.2,2.4)
for k in range(5): skis(mo,16.6+k*.22,-5.95,6.8,SC[k],-.0)
# ---- ski depot / rental
sd.floor(20.3,32.7,4.72,12.1,.10,.3,"M_Noppen","M_Beton"); sd.box((20.3,4.7,3.4),(32.7,12.1,3.48),"M_Decke")
sd.wall((20.05,4.7,.1),Y,X,7.4,3.3,.05,mat="M_Lamellen",inner="M_Putz")
for x in (22,25,28,31):
    for y in (7,10): sd.box((x-.9,y-.09,3.34),(x+.9,y+.09,3.4),"M_LichtWeiss")
for y0_ in (7.2,9.4):                                                       # double racks
    for x0_ in (21.4,28.6):
        for z in (.5,1.35): sd.box((x0_,y0_-.05,z),(x0_+3.0,y0_+.05,z+.06),"M_StahlDunkel")
        for x in (x0_,x0_+3): sd.box((x-.04,y0_-.32,.1),(x+.04,y0_+.32,.16),"M_StahlDunkel"); sd.box((x-.03,y0_-.03,.1),(x+.03,y0_+.03,1.5),"M_StahlDunkel")
        sd.col_box((x0_-.05,y0_-.3,.1),(x0_+3.05,y0_+.3,1.75))
        for k in range(12):
            if r0.random()<.85: skis(sd,x0_+.15+k*.245,y0_-.26,.1,SC[r0.randrange(7)],.18)
            if r0.random()<.8: skis(sd,x0_+.15+k*.245,y0_+.26,.1,SC[r0.randrange(7)],-.18)
sd.box((25,11.0,.1),(28.4,11.7,1.1),"M_Lamellen"); sd.box((24.9,10.95,1.1),(28.5,11.75,1.16),"M_Schwarz"); sd.box((26,11.3,1.16),(26.5,11.35,1.5),"M_Schwarz"); sd.col_box((24.9,10.95,.1),(28.5,11.75,1.16))
for k in range(7):                                                         # helmet and boot shelf
    for j in range(3):
        x=29.6+k*.42; sd.box((29.4,11.65,.5+j*.5),(32.4,12.05,.54+j*.5),"M_Holz") if k==0 else None
        if j<2: sd.box((x-.06,11.7,.54+j*.5),(x+.06,11.98,.66+j*.5),SC[(k+j)%7]); sd.box((x-.06,11.86,.66+j*.5),(x+.06,11.98,.88+j*.5),SC[(k+j)%7])
        else: sd.cyl((x,11.85,1.54),(x,11.85,1.66),.13,12,SC[k]); sd.cyl((x,11.85,1.66),(x,11.85,1.74),.13,12,SC[k],r2=.05)
sd.col_box((29.4,11.65,.1),(32.4,12.1,1.8))
# ---- restaurant shells
for z in (6.8,11.2): ri.ring(3.1,11.68,z-.12,z,0,360,40,"M_Holz",under="M_Decke",col=False); ri.col_pts([(11.7*cos(ang(k)),11.7*sin(ang(k)),q) for k in range(N) for q in (z-.12,z)])
ri.ring(0,3.2,11.08,11.2,0,360,32,"M_Holz",under="M_Decke",col=False); ri.ring(2.9,3.1,6.8,11.0,0,360,32,"M_Lamellen",col=False); ri.col_pts([(3.1*cos(ang(k)),3.1*sin(ang(k)),q) for k in range(N) for q in (6.8,11.0)])
ri.ring(2.9,3.1,11.2,14.5,-72,252,30,"M_Lamellen"); ri.ring(2.9,3.1,13.5,14.5,252,288,4,"M_Lamellen")                                        # core with door to the spiral stair
for a in (252,288): c_,s_=cos(radians(a)),sin(radians(a)); ri.beam((3.0*c_,3.0*s_,11.2),(3.0*c_,3.0*s_,13.5),.24,.1,"M_Rahmen")
ri.cyl((0,0,11.2),(0,0,16.0),.12,16,"M_Stahl"); NS=22; RS=3.75/NS
for k in range(NS):
    a0,a1=285+k*270/NS,285+(k+1)*270/NS+(1 if k<NS-1 else 0); z=11.2+(k+1)*RS; ri.ring(.12,2.75,z-.05,z,a0,a1,1,"M_Holz",col=False); a=radians(a0+1)
    ri.col_pts([(q*cos(radians(b_)),q*sin(radians(b_)),h) for q in (.12,2.88) for b_ in (a0,a1) for h in (z-.17,z)])
    ri.beam((2.68*cos(a),2.68*sin(a),z),(2.68*cos(a),2.68*sin(a),z+1),.025,.025,"M_Stahl")
    if k<NS-1: b_=radians(285+(k+1)*270/NS+1); ri.beam((2.68*cos(a),2.68*sin(a),z+1),(2.68*cos(b_),2.68*sin(b_),z+1+RS),.045,.045,"M_Holz")
for a0,a1 in ((222,360+150),):                                              # guard rail around the roof opening
    Q_=[(2.86*cos(radians(a0+(a1-a0)*k/18)),2.86*sin(radians(a0+(a1-a0)*k/18)),14.95) for k in range(19)]; ri.rail(Q_,1.05,"M_Stahl",1,3)
ri.ring(.12,2.8,14.90,14.95,195,222,2,"M_Holz")
# bars, back shelves, stools
def bar(z,a0,a1,stools):
    ri.ring(4.35,4.75,z,z+1.08,a0,a1,24,"M_Lamellen",col=False); ri.ring(4.25,4.95,z+1.08,z+1.14,a0,a1,24,"M_Schwarz",col=False); ri.ring(4.76,4.80,z+.15,z+.19,a0,a1,24,"M_Stahl",col=False)
    m=12
    for k in range(m): ri.col_pts([(q*cos(radians(a0+(a1-a0)*j/m)),q*sin(radians(a0+(a1-a0)*j/m)),h) for q in (4.25,4.95) for j in (k,k+1) for h in (z,z+1.14)])
    for j in range(4): ri.ring(3.1,3.38,z+.95+j*.42,z+.98+j*.42,a0+10,a1-10,20,"M_Holz",col=False)
    ri.ring(3.1,3.55,z,z+.9,a0+10,a1-10,20,"M_Stahl",col=False)
    for j in range(4):
        for k in range(26):
            if r0.random()<.22: continue
            a=radians(a0+13+(a1-a0-26)*k/25); x,y=3.25*cos(a),3.25*sin(a); q=z+.98+j*.42; h=.2+.07*r0.random(); m_=r0.choice(("M_Flasche","M_Flasche","M_GlasDunkel","M_Rot","M_Weiss")); ri.cyl((x,y,q),(x,y,q+h*.65),.036,7,m_); ri.cyl((x,y,q+h*.65),(x,y,q+h),.014,6,m_)
    for k in range(3):
        a=radians(a0+(a1-a0)*(.25+.25*k)); ri.M=Matrix.Rotation(a,4,"Z")@Matrix.Translation((4.5,0,z+1.14)); ri.cyl((0,0,0),(0,0,.42),.035,10,"M_Stahl"); ri.beam((0,-.18,.4),(0,.18,.4),.06,.06,"M_Stahl")
        for y in (-.14,0,.14): ri.beam((.02,y,.4),(.10,y,.32),.02,.02,"M_Stahl"); ri.beam((0,y,.42),(-.03,y,.56),.025,.025,"M_Schwarz")
        ri.M=Matrix.Rotation(a+.25,4,"Z")@Matrix.Translation((4.5,0,z+1.14)); ri.box((-.22,-.32,0),(.18,.32,.42),"M_Stahl"); ri.box((.18,-.28,.1),(.2,.28,.36),"M_Schwarz"); ri.M=Matrix()
    for k in range(stools):
        a=radians(a0+8+(a1-a0-16)*k/(stools-1)); x,y=5.35*cos(a),5.35*sin(a); ri.cyl((x,y,z+.72),(x,y,z+.79),.18,16,"M_Polster"); ri.cyl((x,y,z),(x,y,z+.72),.028,8,"M_Stahl",caps=False); ri.cyl((x,y,z),(x,y,z+.025),.2,16,"M_Stahl"); ri.cyl((x,y,z+.25),(x,y,z+.27),.14,12,"M_Stahl"); ri.col_box((x-.17,y-.17,z),(x+.17,y+.17,z+.79))
    for k in range(9): a=radians(a0+(a1-a0)*(k+.5)/9); x,y=4.6*cos(a),4.6*sin(a); ri.cyl((x,y,z+2.15),(x,y,z+2.36),.17,14,"M_StahlDunkel",r2=.05); ri.cyl((x,y,z+2.13),(x,y,z+2.15),.15,14,"M_Licht"); ri.cyl((x,y,z+2.36),(x,y,z+3.2),.008,4,"M_Schwarz",caps=False)
bar(6.8,40,320,15); bar(11.2,-55,195,12)
for z,zc in ((6.8,11.06),(11.2,14.5)):                                      # radial timber ceiling + light ring
    for k in range(60): a=2*pi*k/60; ri.beam((5.2*cos(a),5.2*sin(a),zc-.14),(11.45*cos(a),11.45*sin(a),zc-.14),.07,.2,"M_Holz")
    ri.ring(7.3,7.42,zc-.34,zc-.28,0,360,60,"M_LichtWeiss",col=False); ri.ring(5.1,5.2,zc-.3,zc,0,360,48,"M_Schwarz",col=False)
def chair(p,x,y,z,s,m):
    p.box((x-.22,y-.22,.43),(x+.22,y+.22,.485),m); p.beam((x+s*.2,y,.5),(x+s*.27,y,.92),.42,.035,m)
    for a in (-.18,.18):
        for b_ in (-.18,.18): p.beam((x+a*1.15,y+b_*1.1,0),(x+a,y+b_,.43),.03,.03,"M_Holz")
for fl,z in enumerate((6.8,11.2)):
    for i in range(N):
        t_=ang(i+.5)
        if min(t_,2*pi-t_)<.45: continue
        ri.M=Matrix.Rotation(t_,4,"Z")@Matrix.Translation((9.75,0,z))
        if fl and i%2==0:                                                   # lounge corner
            for y,g in ((-1.0,-1),(1.0,1)): ri.box((-.75,y-.38,.12),(.95,y+.38,.42),"M_Polster"); ri.box((-.75,y+g*.2-.12,.42),(.95,y+g*.2+.12,.86),"M_Polster"); ri.box((-.75,y-.38,.42),(-.6,y+.38,.62),"M_Holz"); ri.box((.8,y-.38,.42),(.95,y+.38,.62),"M_Holz")
            ri.box((-.35,-.3,.32),(.55,.3,.38),"M_Holz"); ri.box((-.3,-.25,0),(.5,.25,.05),"M_StahlDunkel"); ri.box((.05,-.04,.05),(.13,.04,.32),"M_StahlDunkel"); ri.cyl((.1,0,.38),(.1,0,.46),.05,10,"M_Licht"); ri.col_box((-.75,-1.4,0),(.95,-.6,.86)); ri.col_box((-.75,.6,0),(.95,1.4,.86)); ri.col_box((-.35,-.3,0),(.55,.3,.4))
        else:
            ri.box((-.42,-.95,.71),(.42,.95,.755),"M_Holz"); ri.col_box((-.95,-.95,0),(.95,.95,.9))
            for y in (-.6,.6): ri.box((-.05,y-.05,.04),(.05,y+.05,.71),"M_StahlDunkel"); ri.box((-.3,y-.05,0),(.3,y+.05,.04),"M_StahlDunkel")
            for y in (-.55,.55):
                for s in (-1,1):
                    chair(ri,s*.68,y,0,s,"M_Orange" if (i+fl)%4==0 else "M_Holz" if i%2 else "M_Polster")
                    ri.cyl((s*.25,y,.755),(s*.25,y,.77),.12,16,"M_Porzellan",r2=.135); ri.cyl((s*.12,y+.19,.755),(s*.12,y+.19,.87),.03,8,"M_Glas",r2=.036)
            ri.cyl((0,0,.755),(0,0,.82),.04,10,"M_Licht"); ri.box((-.12,.12,.755),(-.1,.26,.95),"M_StahlDunkel")
        ri.cyl((0,0,1.78),(0,0,2.02),.24,16,"M_StahlDunkel",r2=.07); ri.cyl((0,0,1.765),(0,0,1.78),.21,16,"M_Licht"); ri.cyl((0,0,2.02),(0,0,3.15),.008,4,"M_Schwarz",caps=False)
        if (i*7+fl)%5<2:                                                    # gathered curtains
            for y0_ in (-1.72,1.3):
                for k in range(7): ri.cyl((1.72,y0_+k*.065,1.0),(1.72,y0_+k*.065,3.0),.04,6,"M_Vorhang",caps=False)
        ri.M=Matrix()
for a in (32,328): 
    for z in (6.8,11.2): plant(ri,10.9*cos(radians(a)),10.9*sin(radians(a)),z,1.9)
# roof pavilion bar
rd.ring(3.3,3.8,14.95,16.0,20,120,8,"M_Lamellen","M_Schwarz",c=(-1.2,1.2)); rd.ring(.3,4.6,17.55,17.6,0,360,24,"M_Decke",c=(-1.2,1.2),col=False)
for a in (60,150,240,330): rd.box((-1.2+3.9*cos(radians(a))-.3,1.2+3.9*sin(radians(a))-.3,17.5),(-1.2+3.9*cos(radians(a))+.3,1.2+3.9*sin(radians(a))+.3,17.55),"M_LichtWeiss")
# ---- signage: hanging signs read in walking direction
def hang(p,k,c,n,back=None,w=2.4,top=None):
    p.sign(k,c,n,w,back)
    if top: u=Z.cross(V(n).normalized()); [p.beam(V(c)+u*s*w*.4+Z*w/12.8,V((*(V(c)+u*s*w*.4).xy,top)),.025,.025,"M_StahlDunkel") for s in (-1,1)]
hang(sg,"AN^",(62.8,2.9,5.95),X,"CM^",2.2,7.1); hang(sg,"AP^",(62.8,.5,5.95),X,None,2.2,7.1); hang(sg,"CM>",(65.4,1.7,6.45),X,None,2.0,7.1)
hang(sg,"AN>",(45.8,3.0,5.95),X,"CM^",2.2,7.3); hang(sg,"AP^",(45.8,.6,5.95),X,None,2.2,7.3); hang(sg,"RE^",(45.8,-1.9,5.95),X,None,2.2,7.3); hang(sg,"ES^",(49.2,-3.4,5.9),-X,None,2.4,7.3)
hang(sg,"APv",(36.7,2.6,5.6),X,None,2.2,7.3); hang(sg,"RE^",(29.2,-3.9,5.7),X,None,2.2,7.3)
hang(sg,"AN>",(42.6,4.66,5.45),-Y,None,1.9); hang(sg,"CM^",(60,4.66,5.75),-Y,None,2.2); hang(sg,"WC",(23.7,.5,5.45),-Y,None,1.6)
hang(sg,"ES^",(53.9,-2.5,5.5),-X,"KZ",2.8,7.1); hang(sg,"AP^",(22.2,-3.3,2.48),X,None,1.7,2.7); hang(sg,"AP<",(29.6,2.6,2.45),X,None,1.8,2.7); hang(sg,"SD^",(26.5,4.6,2.42),-Y,None,1.8,2.7)
hang(sg,"TI",(45.2,-4.55,2.52),Y,None,2.0,2.7); hang(sg,"ES^",(35.2,-3.9,2.48),-X,None,1.8,2.7); hang(sg,"ES>",(43.8,1.6,2.45),Y,None,1.8,2.7)
hang(sg,"EI^",(47.5,5.09,2.62),Y,None,1.0); hang(sg,"AN^",(42.6,5.1,5.42),Y,None,1.4); hang(sg,"EI^",(19.92,-4.7,2.62),-X,None,1.0); hang(sg,"AP^",(19.92,-3.3,2.62),-X,None,1.0)
hang(sg,"RE^",(12.6,-1.8,9.75),X,"AP^",2.0,10.89); hang(sg,"TE^",(2.88*cos(radians(270)),-3.18,13.75),-Y,None,1.4)
LA=lambda x,y,z:MA@V((x,y,z)); nA=MA.to_3x3()@Y
sg.sign("AP^",LA(18.2,6.0,5.75),-nA,2.0); sg.sign("KZ",LA(11.5,6.0,5.75),-nA,1.6); sg.sign("ES^",LA(11.5,6.62,5.75),nA,2.2); sg.sign("KZ",LA(18.2,6.62,5.75),nA,1.6)
sa=part("SM_Addon_Schilder",ADDON); LB=lambda x,y,z:MB@V((x,y,z)); nB=MB.to_3x3()@Y; sa.sign("AP^",LB(18,5.82,5.75),-nB,2.0,"CM^")
