# Cabin garage below the mountain station: switch at the bullwheel, ramp through the hall floor, storage room with six tracks.
# Local frame as in the hall (OT): x runs into the building, y to the left, rail on the left side of the grip at .30.
SG="M_Verzinkt"; Z0=F+SEIL; DR=6.2; M_ST,TR=.62,5.; XA=16.2; XE=XA+DR/M_ST+TR; F2=Z0-DR-4.5; CG=-6.9; XH=27.85; NG,NP=6,9; XK=tuple(33.4+3*i for i in range(NG)); YE=1.75+NP*2.35-.6; RX0,RX1,RY0,RY1=33.,XK[-1]+4.8,-4.9,YE+.7; WT=radians(12.5); WL=2*2.6*sin(WT/2); LZ=3*WL
def zr(x):
    """Rope-level height of the branch: one soft S-curve from the hall down to the store."""
    L=XE-XA; t=min(max(x-XA,0),L); return Z0-M_ST*(t*t/(2*TR) if t<TR else t-TR/2 if t<L-TR else L-TR-(L-t)**2/(2*TR))
fz=lambda x:zr(x+1.15)-4.5
gr=part("SM_Berg_Garagierung",ST); gs=part("SM_Berg_Garagierung_Schienen",TE); gb=part("SM_Berg_Garagierung_Ausstattung",ST); gr.M=gs.M=gb.M=OT
W_=lambda x,y,z=0.:OT@V((x,y,z)); YA,YI=-4.35,-1.5
# ---- ramp trench
bg=lambda x:-math.sqrt(max(0,4.05**2-(x-13)**2)) if x<16.74 else YI
xs=sorted({13+4.05*sin(pi*i/72) for i in range(28)}|{17.+i*.35 for i in range(47)}|{XH,30.,RX0}); xs=[x for x in xs if x<=RX0]
xg_=sorted({13+4.05*sin(pi*i/24) for i in range(10)}|{17.+i*.7 for i in range(24)}|{XH,30.,RX0}); xg_=[x for x in xg_ if x<=RX0]
for a,b_ in zip(xg_,xg_[1:]): za,zb=fz(a),fz(b_); gr.col_pts([(x,y,z+d) for x,z in ((a,za),(b_,zb)) for y in (YA,YI) for d in (0,-.25)]) if a>16.7 or b_<16.8 and a>13.3 else None
for a,b_ in zip(xs,xs[1:]):
    za,zb=fz(a),fz(b_); gr.poly([(a,YA,za),(b_,YA,zb),(b_,bg(b_),zb),(a,bg(a),za)],"M_Sichtbeton",Z); oben=F if b_<=XH+.01 else -6.4
    gr.slab([(a,YA,za-.3),(b_,YA,zb-.3),(b_,YA,oben),(a,YA,oben)],(0,-.25,0),"M_Sichtbeton")
    if a>=16.7: gr.slab([(a,YI,za-.3),(b_,YI,zb-.3),(b_,YI,oben),(a,YI,oben)],(0,.05 if a<17.05 else .25,0),"M_Sichtbeton")
    else: gr.poly([(a,bg(a),F+GRUBE),(b_,bg(b_),F+GRUBE),(b_,bg(b_),zb),(a,bg(a),za)],"M_Beton",V((a-13,bg(a),0)))
gr.poly([(13,YA,F),(13,-4.05,F),(13,-4.05,F-.35),(13,YA,F-.35)],"M_Beton",X); gr.beam((13,YA+.0,F-.02),(XH,YA,F-.02),.07,.05,"M_Stahl"); gr.beam((17.05,YI,F-.02),(XH,YI,F-.02),.07,.05,"M_Stahl"); gr.beam((XH,YA,F-.02),(XH,YI,F-.02),.07,.05,"M_Stahl")
for y in (YA-.12,YI+.12): gr.col_box((17.05 if y>-3 else 13.,y-.12,F2),(XH,y+.12,F)); gr.col_box((XH,y-.12,F2),(RX0,y+.12,-6.4))
gr.box((30.,YA-.25,-6.4),(RX0,YI+.25,-6.0),"M_Sichtbeton")
gr.rail([(17.37,-1.17,F),(17.42,-1.32,F),(XH+.15,-1.32,F),(XH+.15,-4.52,F),(13.,-4.52,F)],1.1,"M_Stahl",1.5,3)
for y,n in ((YA,1),(YI,-1)):
    L_=[x for x in xs if x>=17.]; [gr.beam((a,y+n*.012,min(fz(a)+.9,F-.3)),(b_,y+n*.012,min(fz(b_)+.9,F-.3)),.02,.03,"M_LichtWeiss") for a,b_ in zip(L_,L_[1:])]          # light line down the ramp
for y,n in ((YA,1),(YI,-1)):                                                     # stainless guide tube on consoles along the trench
    L_=[x for x in xs if x>=17.4]; gr.tube([(x,y+n*.075,fz(x)+.55) for x in L_],.021,14,"M_Stahl"); [(gr.cyl((x,y,fz(x)+.55),(x,y+n*.075,fz(x)+.55),.010,10,"M_Stahl"),gr.cyl((x,y,fz(x)+.55),(x,y+n*.008,fz(x)+.55),.040,18,"M_Stahl")) for x in L_[1::4]]
for i in range(26): x=18.+i*.5; gr.beam((x,YA+.12,fz(x)+.004),(x,YI-.12,fz(x)+.004),.05,.016,"M_StahlDunkel") if x<RX0-.6 and x>18 else None      # anti-slip bars
# ---- storage room
gr.box((RX0-.3,RY0-.3,F2-.4),(RX1+.3,RY1+.3,F2),"M_Fliesen"); gr.col_box((RX0-.3,RY0-.3,F2-.4),(RX1+.3,RY1+.3,F2)); gr.box((RX0-.3,RY0-.3,CG),(RX1+.3,RY1+.3,CG+.4),"M_Sichtbeton"); gr.col_box((RX0-.3,RY0-.3,CG),(RX1+.3,RY1+.3,CG+.4))
for q0,q1 in (((RX0-.3,RY0-.3,F2),(RX0,YA,CG)),((RX0-.3,YI,F2),(RX0,RY1+.3,CG)),((RX1,RY0-.3,F2),(RX1+.3,RY1+.3,CG)),((RX0,RY0-.3,F2),(RX1,RY0,CG)),((RX0,RY1,F2),(RX1,RY1+.3,CG))): gr.box(q0,q1,"M_Sichtbeton"); gr.col_box(q0,q1)
gr.box((RX0-.3,YA,CG),(RX0,YI,-6.0),"M_Sichtbeton")
def paneele(o,u,n,L,h=2.7,b=1.2,frei=()):
    """White wall panels with open joints, base strip and a light line on top."""
    k=max(1,round(L/b)); b=L/k; o,u,n=V(o),V(u),V(n)
    for i in range(k):
        if not any(f0<(i+.5)*b<f1 for f0,f1 in frei): gr.fbox(o,u,Z,n,(i*b+.006,.14,.02),((i+1)*b-.006,h,.05),"M_Weiss",.004)
    gr.fbox(o,u,Z,n,(0,0,0),(L,.12,.03),"M_StahlDunkel",.003); gr.fbox(o,u,Z,n,(0,h+.02,.0),(L,h+.05,.045),"M_LichtWeiss",0)
paneele((RX0,YI+.1,F2),Y,X,RY1-YI-.1); paneele((RX1,RY0,F2),Y,-X,RY1-RY0); paneele((RX0,RY0,F2),X,Y,RX1-RX0); paneele((RX0,RY1,F2),X,-Y,RX1-RX0)
for x in (*(34.85+3*i for i in range(NG)),RX1-.6):
    gr.fbox((x,0,0),X,Y,Z,(-.16,RY0,CG-.40),(.16,RY1,CG),"M_Sichtbeton",.02); gr.M=Matrix(); [strip(gr,*W_(x,y,CG-.42),2.6,0) for y in (1.8,6.2,10.6,15.,19.4)]; gr.M=OT
    if 36<x<RX1-1: gr.cyl((x,YE/2,F2),(x,YE/2,CG-.38),.17,32,"M_Sichtbeton"); gr.cyl((x,YE/2,F2),(x,YE/2,F2+1.1),.176,32,"M_Gelb"); gr.cyl((x,YE/2,F2+.0),(x,YE/2,F2+.12),.185,32,"M_StahlDunkel"); gr.col_box((x-.17,YE/2-.17,F2),(x+.17,YE/2+.17,CG))
for i,xk in enumerate(XK):                                                      # floor marking: lane, parking places
    x=xk+2.9
    for d in (-1.28,1.28): gr.box((x+d-.04,.6,F2),(x+d+.04,YE+.1,F2+.004),"M_Gelb")
    for j in range(NP+1): gr.box((x-1.24,1.0+j*2.35-.02,F2),(x+1.24,1.0+j*2.35+.02,F2+.004),"M_Weiss")
    gr.box((x-.10,.8,F2),(x+.10,YE,F2+.003),"M_StahlDunkel"); ff=gr._f; gr._f=1; [gr.box((x-.09,.82+q*.08,F2+.003),(x+.09,.85+q*.08,F2+.009),SG) for q in range(int((YE-.9)/.08))]; gr._f=ff     # drain below every track
# ---- rails: running rail, carrier, tyre beam, hangers. off = distance from the grip line
def linie(P,off):
    """Points shifted to the left of the travel direction."""
    o=[]
    for i,q in enumerate(P):
        d=V(P[min(i+1,len(P)-1)])-V(P[max(i-1,0)]); d.z=0; d.normalize(); o.append(V(q)+Z.cross(d)*off)
    return o
def balken(P,off,dz,w,h,m=SG):
    zug(gs,[q+Z*dz for q in linie(P,off)],eck(h/2,w/2,.004),Z,m)
def halter(q,d,decke):
    """C bracket from the ceiling to rail and carriers."""
    q,d=V(q),V(d); n=Z.cross(d); c=q+n*.72; gs.fbox(c,n,d,Z,(-.05,-.07,-.14),(.05,.07,decke-q.z),SG,.004); gs.fbox(c,n,d,Z,(-.46,-.05,-.13),(.02,.05,-.105),SG,.003); gs.fbox(c,n,d,Z,(-.24,-.04,.34),(.02,.04,.46),SG,.003); gs.fbox(c,n,d,Z,(-.14,-.14,decke-q.z-.02),(.14,.14,decke-q.z),SG,.003); ff=gs._f; gs._f=1; [gs.cyl(c+n*a+d*b_+Z*(decke-q.z-.045),c+n*a+d*b_+Z*(decke-q.z-.02),.014,6,"M_Stahl") for a in (-.10,.10) for b_ in (-.10,.10)]; gs._f=ff
def reifen(q,d,h=0.):
    q,d=V(q),V(d); n=Z.cross(d); c=q+n*.30+Z*(.308+h); foerderrad(gs,c,-n); LR=globals().get("LETZT")
    if LR and .3<(c-LR[0]).length<1.12 and d.dot(LR[1])>.6: ff=gs._f; gs._f=1; riemen(gs,LR[0],-Z.cross(LR[1]),c,-n,LR[2]); gs._f=ff
    globals()["LETZT"]=(c,d,.1505 if LR and LR[2]<.14 else .128)
H_=lambda a,b_,s=.2:[(a+(b_-a)*i/max(1,round((b_-a)/s)),-2.9,zr(a+(b_-a)*i/max(1,round((b_-a)/s)))) for i in range(max(1,round((b_-a)/s))+1)]
starts=[13.,*XK[:-1]]
for a,e in zip(starts,XK): balken(H_(a+LZ+.008,e-.004,.2),.30,-.085,.11,.04); balken(H_(a+2.6,e,.2),.52,-.02,.10,.22)
balken(H_(14.6,XK[-1],.2),.52,.40,.09,.14)
for x in (15.7,17.9,20.1,22.3,24.5,26.7): halter((x,-2.9,zr(x)),X,C-.05)
for x in (28.9,31.3): halter((x,-2.9,zr(x)),X,-6.4)
for xk in XK[:-1]: halter((xk+2.8,-2.9,zr(xk)),X,CG)
halter((XK[0]-.25,-2.9,zr(33.)),X,CG)
x=15.2
while x<XK[-1]+.2: reifen((x,-2.9,zr(x)),X,.308*(math.sqrt(1+((zr(x+.1)-zr(x-.1))/.2)**2)-1)); x+=.62 if x<33 else .98
zg=zr(40.); GL_=[]
for i,xk in enumerate(XK):
    bo=lambda t0:[(xk+2.9*sin(t),-2.9*cos(t),zg) for t in [t0+(pi/2-t0)*j/36 for j in range(37)]]; ger=[(xk+2.9,y,zg) for y in (0,YE*.5,YE)]
    balken(bo(3*WT+.003 if i<NG-1 else 0.)+ger[1:],.30,-.085,.11,.04); balken(bo(.03)+ger[1:],.52,-.02,.10,.22); balken(bo(.03)+ger[1:],.52,.40,.09,.14)
    halter((xk+2.9*sin(1.05),-2.9*cos(1.05),zg),(cos(1.05),sin(1.05),0),CG); [halter((xk+2.9,.5+j*2.4,zg),Y,CG) for j in range(int((YE-.5)/2.4)+1)]
    [reifen((xk+2.9*sin(t),-2.9*cos(t),zg),(cos(t),sin(t),0)) for t in (.55,.9,1.25)]; [reifen((xk+2.9,.3+j*1.0,zg),Y) for j in range(int(YE-.3)+1)]
    gs.fbox((xk+2.9,YE,zg),X,Y,Z,(-.42,-.02,-.16),(-.18,.10,.12),"M_Gelb",.01); gs.cyl((xk+2.6,YE-.02,zg+.02),(xk+2.6,YE-.12,zg+.02),.045,18,"M_Gummi"); gs.fbox((xk+2.9,YE+.04,zg),X,Y,Z,(-.36,-.05,.10),(-.24,.05,CG-zg),SG,.004)      # end stop
# ---- switches: three articulated rail links each. f=0 normal, f=1 thrown
def weiche(nr,x,z,normal_kurve):
    B=OT@Matrix.Translation((x,-2.6,z))
    def pose(k,g):
        P=V((0,0,0))
        for j in range(k): w=(j+.5)*WT*g; P+=V((WL*cos(w),WL*sin(w),0))
        return B@Matrix.Translation(P)@Matrix.Rotation((k+.5)*WT*g,4,"Z")
    ruck=lambda f:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,(f-.2)/.6))); lage=lambda f:1-ruck(f) if normal_kurve else ruck(f)      # unlock, swing softly, dock, lock
    for k in range(3):
        fn=lambda f,k=k:pose(k,lage(f)); q=beweglich(f"SM_Berg_Weiche_{nr}_{k+1}",TE,fn(0.),fn)
        q.fbox((0,0,-.085),X,Y,Z,(.004,-.055,-.02),(WL-.004,.055,.02),"M_Stahl",.004); q.cyl((0,0,-.128),(0,0,-.104),.058,24,"M_StahlDunkel"); q.cyl((0,0,-.140),(0,0,-.127),.020,6,"M_Stahl"); q.fbox((WL/2,0,-.105),X,Y,Z,(-.16,-.03,-.022),(.16,.03,0),"M_Gelb",.004)
        if k==2: q.fbox((WL,0,-.105),X,Y,Z,(-.07,-.075,-.020),(.0,.075,0),"M_StahlDunkel",.004); q.fbox((WL,0,-.125),X,Y,Z,(-.058,-.024,-.040),(-.012,.024,0),"M_StahlDunkel",.004); dreher(q,V((WL-.0118,0,-.143)),Y,Z,X,[(.0165,0),(.0165,.0008),(.0130,.0010),(.0130,-.004),(0,-.004)],"M_Stahl",20)
    # docking points at both end positions: stop with rubber buffer, holder and a bolt that locks the rail end
    M1=gs.M.copy()
    for j,ende in enumerate((1,0) if normal_kurve else (0,1)):
        D=pose(2,ende)@Matrix.Translation((WL,0,0)); s=1 if ende else -1; gs.M=D
        gs.fbox((0,0,0),X,Y,Z,(.03,-.040,-.120),(.17,.040,-.106),"M_StahlDunkel",.003); gs.fbox((0,s*.098,0),X,Y,Z,(-.095,-.007,-.168),(.10,.007,-.088),"M_StahlDunkel",.003); gs.fbox((0,0,0),X,Y,Z,(.055,min(0,s*.10),-.118),(.10,max(0,s*.10),-.107),"M_StahlDunkel",.002)
        nah(gs,lambda:([gs.cyl((x_,s*.091,-.112),(x_,s*.080,-.112),.013,18,"M_Gummi") for x_ in (-.065,-.012)],[gs.cyl((x_,y_,-.120),(x_,y_,-.126),.006,6,"M_Stahl") for x_ in (.045,.155) for y_ in (-.030,.030)]))
        dreher(gs,V((.028,0,-.143)),Y,Z,X,[(.0145,0),(.021,.001),(.0225,.004),(.0225,.012),(.0195,.015),(.0195,.105),(.0225,.108),(.0225,.128),(.018,.133),(0,.133)],"M_Alublech",24); nah(gs,lambda:([dreher(gs,V((.050+q*.011,0,-.143)),Y,Z,X,[(.0195,0),(.0222,.001),(.0222,.0045),(.0195,.0055)],"M_Alublech",24) for q in range(7)],gs.tube(weich([(.158,0,-.143),(.19,0,-.143),(.215,s*.03,-.125),(.24,s*.045,-.10)],.02),.0042,8,"M_Gummi"),gs.cyl((.146,-s*.0195,-.143),(.146,-s*.0245,-.143),.0045,12,"M_TasterGruenAn")))
        hub=lambda f,j=j,D=D:D@Matrix.Translation((.052*(min(1,f/.18) if j==0 else 1-min(1,max(0,(f-.82)/.18))),0,0))
        q=beweglich(f"SM_Berg_Weiche_{nr}_{4+j}",TE,hub(0.),hub); dreher(q,V((.040,0,-.143)),Y,Z,-X,[(.0125,0),(.0125,.078),(.0085,.088),(0,.089)],"M_Stahl",20)
    gs.M=M1
    # drive below the first hinge, bracket to the carrier, position lamps
    o=V((x,-2.6,z)); gs.cyl(o+Z*-.30,o+Z*-.142,.030,16,"M_Stahl"); getriebemotor(gs,o+V((-.10,.03,-.385)),-X,Z,.225,welle=0); gs.cyl(o+V((0,0,-.32)),o+V((0,0,-.285)),.050,24,"M_StahlDunkel"); gs.fbox(o+V((-.02,.26,0)),X,Y,Z,(-.05,-.09,-.36),(.05,-.06,-.12),SG,.003); gs.fbox(o+V((-.02,.24,-.36)),X,Y,Z,(-.05,-.09,-.012),(.05,.02,.012),SG,.003); gs.fbox(o+V((-.12,.10,-.13)),X,Y,Z,(-.05,-.12,-.012),(.05,.17,.008),SG,.003)
    gs.fbox(o+V((-.17,.21,-.24)),X,Y,Z,(-.035,-.03,-.10),(.035,.03,.10),"M_Schwarz",.006); [taster(gs,o+V((-.17,.18,-.24+d)),X,Z,-Y,"druck",f,1.3,schild=False) for d,f in ((.045,"Gruen"),(-.045,"Rot"))]
weiche(1,13.,Z0,True)
for i,xk in enumerate(XK[:-1]): weiche(i+2,xk,zg,False)
# ---- fit-out: switch cabinet, shelves, bench, bins, exit door
gb.M=OT; schrank(gb,RX0+.30,.2,F2,X); schrank(gb,RX0+.30,1.15,F2,X); regal(gb,(RX0+.08+.6,2.2,F2),pi/2,3); regal(gb,(RX0+.08+.6,13.2,F2),pi/2,3); o=V((RX0,8.2,F2))
werkbank(gb,(RX0+.80,8.2,F2),pi/2,2.6)
[rad(gb,RX0+.45,11.6,F2+j*.088,.165,.085) for j in range(5)]; gb.fbox((RX1,RY0+1.2,F2),Y,Z,-X,(0,0,.05),(1.0,2.1,.08),"M_StahlDunkel",.006); gb.fbox((RX1,RY0+1.2,F2),Y,Z,-X,(-.07,0,.05),(1.07,2.17,.065),"M_Stahl",.003); gb.tube([(RX1-.08,RY0+1.32,F2+1.05),(RX1-.14,RY0+1.32,F2+1.05),(RX1-.14,RY0+1.46,F2+1.05)],.010,10,"M_Stahl"); gb.fbox((RX1,RY0+1.45,F2+2.3),Y,Z,-X,(0,0,.05),(.5,.16,.09),"M_LichtGruen",.004)
gr.M=gs.M=gb.M=Matrix()
# ---- data for the game: grip course per track with the switch positions, parking places
ro=OT.to_euler().z; ue=lambda x,y,z,w:[*(lambda q:(round(q.x*100,1),round(-q.y*100,1),round(q.z*100,1)))(OT@V((x,y,z))),round(-math.degrees(w+ro),2)]
gl_,pl_=[],[]; GPFAD={}; BEL=(6,5,3,5,2,3)                                             # parked example cabins per track
for i,xk in enumerate(XK):
    n=round((xk-13.)/.5); P=[(13.+(xk-13.)*j/n,-2.9,zr(13.+(xk-13.)*j/n),0.) for j in range(n)]+[(xk+2.9*sin(t),-2.9*cos(t),zg,t) for t in [pi/2*j/10 for j in range(10)]]+[(xk+2.9,j*.5,zg,pi/2) for j in range(int((YE-1.3)/.5)+1)]; GPFAD[i+1]=P
    gl_.append(dict(id=i+1,weichen={"LS_Berg_Weiche_1":1,**{f"LS_Berg_Weiche_{j+2}":int(j==i) for j in range(min(i+1,NG-1))}},punkte=[ue(*q) for q in P]))
    for j in range(NP): y=YE-1.3-j*2.35; b_=j<BEL[i]; pl_.append(dict(id=f"{i+1}{j+1}",gleis=i+1,platz=j+1,ort=ue(xk+2.9,y,zg,pi/2),yaw=ue(0,0,0,pi/2)[3],belegt=b_))
GARAGIERUNG=dict(hinweis="Klemmenkurs ab Umlenkrad, Unreal-Koordinaten in cm: X, Y, Z, Drehung. weichen: 0 = Grundstellung, 1 = umgestellt (Ende der Sequenz). Platz 1 liegt am Gleisende.",gleise=gl_,plaetze=pl_)
p=part("Vorschau_Parkiert",PREV); p.vorschau=1; p.kc=PREV; p.M=OT@Matrix.Translation((XK[0]+2.9,YE-1.3,zg))@Matrix.Rotation(pi/2,4,"Z"); klemme(p); kabine(p); tuer(p,-1); tuer(p,1); p.M=Matrix()
KOPIEN={"Vorschau_Parkiert":[OT.to_3x3()@V((3*i,-2.35*j,0)) for i in range(NG) for j in range(BEL[i]) if i or j]}      # linked copies for the preview
json.dump({str(k):[[*(OT@V(q[:3])),q[3]+ro] for q in P] for k,P in GPFAD.items()},open(f"{os.environ.get('TEMP','.')}/csg_garage.json","w"))
