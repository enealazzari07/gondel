"""Crap Sogn Gion (Laax): base game station + purchasable upper cable car add-on.
Run: blender -b --factory-startup -P build.py"""
import bpy, sys, os, json, math, random
ROOT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ROOT)
from lib import *
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.unit_settings.system="METRIC"; random.seed(4)
def coll(n,parent=None):
    c=bpy.data.collections.new(n); (parent or sc.collection).children.link(c); return c
BASE,ADDON,PREV=coll("BASIS_Station"),coll("ADDON_Luftseilbahn_CrapMasegn"),coll("VORSCHAU_nicht_exportieren")
BC,AC=coll("BASIS_Kollision",BASE),coll("ADDON_Kollision",ADDON)

exec(open(ROOT+"/materialien.py",encoding="utf8").read())
parts=[]
def part(n,c,o=(0,0,0)): p=Part(n,c,o); parts.append(p); return p

# ================================================================ BASE: round restaurant
R,N,F0,FH=12.,20,6.5,9.2          # radius, bays, facade foot, facade height
ang=lambda k:2*pi*k/N
r=part("SM_Basis_Rundbau",BASE); ri=part("SM_Basis_Rundbau_Innen",BASE); rd=part("SM_Basis_Rundbau_Dachterrasse",BASE)
for i in range(N):
    a,b=ang(i),ang(i+1); A=V((R*cos(a),R*sin(a),F0)); B=V((R*cos(b),R*sin(b),F0)); u=(B-A).normalized(); n=u.cross(Z); W=(B-A).length
    if abs((a+b)/2-pi)>pi-.42: holes=[(.6,3.2,.30,2.75,(1,1),"TUER"),(.6,3.2,4.70,7.1,(1,1),"TUER")] if i==N-1 else [(1.45,3.5,4.70,7.1,(1,1),"TUER")] if i==0 else []   # bays covered by the wing
    else: holes=[(.2,W-.2,1.45,3.3),(.2,W-.2,5.85,7.7)]
    r.wall(A,u,n,W,FH,.3,holes,uvo=(i*W+(i//8)*11,3+(i//8)*9))
    c,s_=cos(a),sin(a); rad=V((c,s_,0)); tan=V((-s_,c,0))
    r.fbox((0,0,0),tan,Z,rad,(-.17,F0-.05,R-.1),(.17,F0+FH+.22,R+.36),"M_Weiss")
    r.fbox((0,0,0),tan,Z,rad,(-.09,F0+.1,R+.36),(.09,F0+FH+.1,R+.40),"M_Stahl")
r.revolve([(4.1,4.15),(5.2,4.22),(6.6,4.40),(8.2,4.72),(9.8,5.18),(11.2,5.70),(12.2,6.12),(12.62,6.36)],80,"M_CamoUnten",10.186,16,closed_out=1)
r.revolve([(12.62,6.36),(12.7,6.44),(12.7,6.62),(12.62,6.70)],80,"M_Weiss"); r.revolve([(12.62,6.70),(11.6,6.70)],80,"M_Weiss")
r.revolve([(4.1,-5),(4.1,4.16)],48,"M_CamoUnten",5.093,16)
r.col_pts([(rr*cos(ang(k)),rr*sin(ang(k)),z) for k in range(N) for rr,z in ((12.7,6.4),(5,4.2),(12.7,6.7))])
r.col_pts([(4.1*cos(ang(k)),4.1*sin(ang(k)),z) for k in range(N) for z in (-5,4.2)])
# roof terrace
rd.ring(2.8,11.69,14.5,14.95,0,360,60,"M_Putz","M_Dach","M_Decke"); rd.ring(6.2,11.6,14.95,15.03,188,304,24,"M_Holz",col=False)
C=V((-1.2,1.2,0)); n8=16; pr=4.9
for i in range(n8):
    a,b=2*pi*i/n8,2*pi*(i+1)/n8; A=C+V((pr*cos(a),pr*sin(a),14.95)); B=C+V((pr*cos(b),pr*sin(b),14.95)); u=(B-A).normalized(); W=(B-A).length
    rd.wall(A,u,u.cross(Z),W,2.75,.2,[(.12,W-.12,.03,2.35,(1,1),"TUER")] if i==10 else [(.12,W-.12,.5,2.4)] if i%4!=1 else [],mat="M_Weiss",div=(1,1))
    rd.beam(A,A+Z*2.75,.16,.16,"M_Weiss")
rd.cyl(C+Z*17.7,C+Z*18.0,5.9,48,"M_Weiss",capmat="M_Dach"); rd.cyl(C+Z*18.0,C+Z*18.25,5.6,48,"M_Dach",r2=1.4)
rd.cyl(C+Z*18.2,C+Z*18.9,.9,16,"M_StahlDunkel"); rd.cyl(C+Z*18.9,C+Z*19.15,1.2,16,"M_StahlDunkel",r2=.3)
rd.box((3.6,-6.2,14.95),(6.2,-3.8,17.1),"M_Weiss"); rd.box((3.5,-6.3,17.1),(6.3,-3.7,17.22),"M_Dach")
rd.box((6.6,2.2,14.95),(9.4,5.2,16.3),"M_StahlDunkel"); rd.cyl((8,3.7,16.3),(8,3.7,16.5),1.,20,"M_Stahl"); rd.cyl((7.6,6.4,14.95),(7.6,6.4,17.3),.35,12,"M_Stahl")
rd.cyl((5.6,1,14.95),(5.6,1,21.5),.06,8,"M_Stahl")
for z in (18.2,19.4,20.6): rd.beam((5.0,1,z),(6.2,1,z),.04,.04,"M_Stahl")
for i in range(N):                                                        # railing on the parapet
    p,q=[V((11.85*cos(ang(k)),11.85*sin(ang(k)),F0+FH)) for k in (i,i+1)]; rd.beam(p+Z*.42,q+Z*.42,.05,.05,"M_Stahl"); rd.beam(p,p+Z*.42,.05,.05,"M_Stahl")
for i in range(9):                                                        # deck chairs + parasols
    t=radians(196+i*13); rd.M=Matrix.Translation((8.9*cos(t),8.9*sin(t),15.03))@Matrix.Rotation(t+.3,4,"Z")
    rd.box((-.7,-.32,.28),(.35,.32,.34),"M_Orange"); rd.beam((.33,0,.32),(.85,0,.95),.64,.05,"M_Orange")
    for x in (-.6,.3):
        for y in (-.28,.28): rd.box((x-.025,y-.025,0),(x+.025,y+.025,.28),"M_Holz")
    rd.M=Matrix()
for t in (205,238,272): 
    p=V((7.2*cos(radians(t)),7.2*sin(radians(t)),15.03)); rd.cyl(p,p+Z*2.5,.035,8,"M_Stahl"); rd.cyl(p+Z*2.15,p+Z*2.6,1.5,8,"M_Orange",r2=.05)

# ================================================================ BASE: connecting wing + north annex
t=part("SM_Basis_Trakt",BASE); an=part("SM_Basis_Annex",BASE); po=part("SM_Basis_Plakate",BASE)
def block(p,x0,x1,y0,y1,z0,z1,holes={},m="M_Camo",roof=True,par=.55,glass="M_GlasDunkel",uvo=0,skip="",solid=True,inner="M_Innen"):
    """Rectangular building volume with parapet roof. holes per side: s,n,w,e."""
    S={"s":((x0,y0,z0),X,-Y,x1-x0),"n":((x1,y1,z0),-X,Y,x1-x0),"w":((x0,y1,z0),-Y,-X,y1-y0),"e":((x1,y0,z0),Y,X,y1-y0)}
    for k,(o,u,n,W) in S.items():
        if k in skip: continue
        p.wall(o,u,n,W,z1-z0,.3,holes.get(k,[]),m,uvo=(uvo+{"s":x0,"n":-x1+7,"w":13,"e":21}[k],z0),glass=glass,ends=False,inner=inner,col=not solid)
    if roof: p.box((x0+.3,y0+.3,z1-par-.25),(x1-.3,y1-.3,z1-par),"M_Dach")
    if solid: p.col_box((x0,y0,z0),(x1,y1,z1))
    elif roof: p.col_box((x0,y0,z1-par-.25),(x1,y1,z1-par))
def row(xs,w,z,h,div=(2,1),g="M_GlasDunkel"): return [(x,x+w,z,z+h,div,g) for x in xs]
T_="TUER"; KL="M_Glas"
block(t,10.2,20,-6.4,5,5.8,14.6,{"s":row((5.2,),2.6,6.4,1.3,g=KL)+row((2.6,7.6),1.1,1.9,1.1,(1,1),KL),"n":row((1,4.5),2.6,2,1.5,g=KL)+row((1,4.5),2.6,6.4,1.4,g=KL),"e":[(1.2,4.0,1.0,3.5,(1,1),T_)]},uvo=5,skip="w",solid=False,inner="M_Putz")
t.box((10.4,-6.2,5.6),(19.8,4.8,5.82),"M_StahlDunkel")
block(t,20,50,-6,5,-4,12.3,{"s":row((1.2,4.6,7.2,11,14.6,17,21.4,25.2,28),1.7,12.9,1.25)+row((9.4,19.4),.9,14.3,.8,(1,1)),
      "n":row(range(1,29,3),1.9,12.9,1.3)+row(range(1,29,3),1.9,9.3,1.3,g=KL)+[(6.4,8.4,7,9.2,(1,1),T_),(1.2,3.8,4.1,6.5,(1,1),T_),(19,28,4.1,6.6,(1,1),T_)],
      "e":[(.7,10.5,7,11,(1,1),T_)],"w":[(7.6,10.4,4.1,6.5,(1,1),T_),(7.4,10.2,10.8,13.3,(1,1),T_)]},uvo=9,solid=False,inner="M_Putz")
for x in (13,16.8):                                                       # carport under the bridge
    for y in (-5.8,-1): t.box((x-.2,y-.2,-4),(x+.2,y+.2,5.7),"M_Beton")
t.box((10.3,-2.2,-1),(20,-1.9,2.6),"M_StahlDunkel"); t.box((15,1.6,-4),(20,4.6,5.7),"M_Camo")
t.box((22.5,-2.5,11.7),(26.5,1.6,14.2),"M_Weiss"); t.box((22.4,-2.6,14.2),(26.6,1.7,14.3),"M_Dach"); t.box((28,-3,11.7),(30.2,-1,12.9),"M_Stahl"); t.cyl((29,-2,12.9),(29,-2,13.1),.8,16,"M_StahlDunkel")
for x in (33,38,43): t.box((x,-.6,11.7),(x+1.4,.6,12.35),"M_GlasDunkel"); t.cyl((x+2.6,2,11.7),(x+2.6,2,12.9),.18,10,"M_Stahl")
t.cyl((21.2,3.5,14.0),(21.2,3.5,17.5),.05,8,"M_Stahl")
for k in range(7):                                                        # replaceable poster banners
    x=21.4+k*3.75; i=[0,0,5,2,1,4,3][k]; q=((x,1.2),(x+3.6,1.2),(x+3.6,7.4),(x,7.4)); u0=i/6
    po.box((x-.03,-6.1,1.15),(x+3.63,-6.0,7.45),"M_StahlDunkel")
    po.poly([(a,-6.11,b) for a,b in q],"M_Poster",-Y,[(u0,0),(u0+1/6,0),(u0+1/6,1),(u0,1)])
# annex: west gable has 4 windows, panorama board, door, cabinets (photo 1)
nrow=lambda ks:[h for k in ks for h in row((k,),1.9,5.0,1.4,g=KL if k<13 else "M_GlasDunkel")]
block(an,-7.5,20,2.6,12.4,-3,4.15,{"w":[(.9+k*2.25,2.6+k*2.25,5.0,6.4,(2,1)) for k in range(4)],"n":row([1+k*3 for k in range(9)],1.9,5.0,1.4)+row((8,17),1.2,3.2,1.2)},uvo=17,par=.35)
block(an,20,33,5,12.4,-3,4.15,{"n":row((1.5,4.5,7.5,10.5),1.9,5.0,1.4,g=KL),"e":row((2.5,),2.4,5.0,1.4,g=KL)},uvo=4,par=.35,solid=False,inner="M_Putz",skip="sw")
W0=V((-7.5,12.4,0))
def west(y0,y1,z0,z1,d,m): an.fbox(W0,-Y,Z,-X,(y0,z0,0),(y1,z1,d),m)
west(.05,2.6,0,1.9,.03,"M_StahlDunkel"); west(3.0,5.9,.55,2.35,.08,"M_StahlDunkel"); west(6.5,7.8,0,2.1,.05,"M_Rahmen"); west(6.58,7.72,.05,2.02,.07,"M_Weiss")
for y in (8.2,8.95): west(y,y+.68,0,1.15,.5,"M_Stahl")
an.fbox(W0,-Y,Z,-X,(3.05,.6,.08),(5.85,2.3,.09),"M_Rahmen"); q=((3.1,.65),(5.8,.65),(5.8,2.25),(3.1,2.25)); an.poly([W0-Y*a+Z*b-X*.1 for a,b in q],"M_Panorama",-X,[(0,0),(1,0),(1,1),(0,1)])
# black steel staircase on the north side
an.stairs(35.6,40.9,6.2,7.7,.05,3.0,"M_StahlDunkel")
an.floor(40.9,45.5,5,7.7,3.0,.14,"M_Noppen","M_StahlDunkel",side="M_StahlDunkel"); an.rail([(40.9,7.65,3),(45.45,7.65,3),(45.45,5.1,3)],1.05,"M_StahlDunkel",1.5,3); an.rail([(40.9,5.1,3),(40.9,6.2,3)],1.05,"M_StahlDunkel",1.5,3)
for x in (41,45.3): an.beam((x,7.6,-2),(x,7.6,2.86),.14,.14,"M_StahlDunkel")
an.box((40.8,5,5.7),(45.6,7.9,5.82),"M_StahlDunkel"); an.box((45.7,5,2.72),(49.5,7.2,2.84),"M_StahlDunkel")            # canopies
for x in (40.9,45.5): an.beam((x,7.8,3),(x,7.8,5.7),.1,.1,"M_StahlDunkel")

# ================================================================ cable car station hall (used twice)
def hall(p,o,yaw,Wd,zt,back,bx,extra=None,doors=()):
    """Hall in local axes: opening looks to -X, leaning outwards. zt=(front top, back top)."""
    p.M=Matrix.Translation(o)@Matrix.Rotation(radians(yaw),4,"Z"); h=Wd/2; zf,zb=zt; lean=.25; fx=lambda z:-lean*z
    pr=[(fx(-4),-4),(fx(zf),zf),(back,zb),(bx,-4)]
    for s in (-1,1):
        p.pane(s*h,-s*.35,pr,[(a,b_,3,5.45) for a,b_ in doors] if s>0 else [],"M_Camo")
    p.slab([(back,-h,zb),(back,h,zb),(bx,h,-4),(bx,-h,-4)],(-.35,0,0),"M_Camo"); p.col_pts([(x+d,y,z) for x,z in ((back,zb),(bx,-4)) for y in (-h,h) for d in (0,-.35)])
    sl=(zb-zf)/(back-fx(zf)); A=(fx(zf)-.5,zf-sl*.5); Bk=(back+.25,zb+sl*.25)
    p.slab([(A[0],-h-.15,A[1]),(A[0],h+.15,A[1]),(Bk[0],h+.15,Bk[1]),(Bk[0],-h-.15,Bk[1])],(0,0,.3),"M_Dach","M_Weiss"); p.col_pts([(x,y,z+d) for x,z in (A,Bk) for y in (-h,h) for d in (0,.3)])
    # portal frame: white face with black inner lining
    U=V((fx(1),0,1)).normalized(); nrm=V((-U.z,0,U.x)); O=V((0,0,0)); L=zf/U.z
    for s in (-1,1): p.fbox(O,Y,U,nrm,(min(s*h,s*(h-.75)),-3.9,-.1),(max(s*h,s*(h-.75)),L,.45),"M_Weiss"); p.fbox(O,Y,U,nrm,(min(s*(h-.75),s*(h-.87)),2.5,-1.5),(max(s*(h-.75),s*(h-.87)),L-.8,.5),"M_Schwarz")
    p.fbox(O,Y,U,nrm,(-h,L-.8,-.1),(h,L+.1,.45),"M_Weiss"); p.fbox(O,Y,U,nrm,(-h+.8,L-.92,-1.5),(h-.8,L-.8,.5),"M_Schwarz")
    p.fbox(O,Y,U,nrm,(-h+.75,-3.9,-.35),(h-.75,2.6,.1),"M_Camo"); p.fbox(O,Y,U,nrm,(-h+.75,2.5,-.6),(h-.75,2.7,.5),"M_StahlDunkel")
    # dark inner skin
    for s in (-1,1):
        p.pane(s*(h-.35),-s*.03,[(x*.985,z-.2) for x,z in ((fx(2),2),(fx(zf),zf),(back,zb),(bx-3,2))],[(a,b_,3,5.45) for a,b_ in doors] if s>0 else [],"M_Blech",col=False)
    p.poly([(back-.5,-h+.4,zb-.1),(back-.5,h-.4,zb-.1),(bx-2.1,h-.4,2),(bx-2.1,-h+.4,2)],"M_Innen",(-1,0,0))
    p.poly([(A[0]+.6,-h+.4,A[1]-.06),(A[0]+.6,h-.4,A[1]-.06),(Bk[0]-.6,h-.4,Bk[1]-.06),(Bk[0]-.6,-h+.4,Bk[1]-.06)],"M_Schwarz",(0,0,-1))
    # platforms with two docks (track axes at y=+-3.3)
    e=h-.4
    for y0,y1,x0 in ((-1.55,1.55,.3),(-e,-5.05,.3),(5.05,e,.3)):
        if y1-y0>.2: p.box((x0,y0,2.6),(8.6,y1,3),"M_Noppen"); p.col_box((x0,y0,2.6),(8.6,y1,3))
    p.box((8.6,-e,2.6),(bx-2,e,3),"M_Noppen"); p.col_box((8.6,-e,2.6),(bx-2,e,3)); p.box((0,-e,.2),(8.6,e,.4),"M_Beton")
    for g in (-1,1):
        for y in (1.5,5.12): p.rail([(.4,g*y,3),(2.75,g*y,3)],1.1,"M_Stahl",1.2,3); p.rail([(5.05,g*y,3),(8.6,g*y,3)],1.1,"M_Stahl",1.2,3)
        p.rail([(8.65,g*1.55,3),(8.65,g*5.05,3)],1.1,"M_Stahl",1.2,3)
        for a,b_ in ((-1.55,-1.35),(5.05,5.2)): y0,y1=sorted((g*a,g*b_)) if a>0 else sorted((g*-a,g*-b_)); p.box((.3,y0,3),(8.6,y1,3.012),"M_Gelb")
    p.rail([(.4,-1.5,3),(.4,1.5,3)],1.1,"M_Stahl",1.5,3)
    # rope saddles, sheaves, portal steelwork
    for x in (.8,9.5,14):
        zr=zf+sl*(x-fx(zf))
        for y in (-e+.2,0,e-.2): p.beam((x,y,3),(x,y,zr-.1),.32,.32,"M_StahlDunkel"); p.col_box((x-.16,y-.16,3),(x+.16,y+.16,8)); p.box((x-.2,y-.2,3),(x+.2,y+.2,4.1),"M_Gelb")
        p.beam((x,-e,11.2),(x,e,11.2),.35,.5,"M_StahlDunkel"); p.beam((x,-e,zr-.5),(x,e,zr-.5),.3,.5,"M_StahlDunkel")
        for s in (-1,1): p.beam((x,0,11.4),(x,s*(e-.2),zr-.7),.14,.14,"M_Stahl"); p.beam((x,s*(e-.2),11.4),(x,0,zr-.7),.14,.14,"M_Stahl")
    for y in (-3.3,3.3):
        for d in (-.45,.45): p.beam((.2,y+d,12.0),(14.5,y+d,12.0),.22,.7,"M_StahlDunkel"); p.beam((.4,y+d,12.38),(14.3,y+d,12.38),.12,.08,"M_Stahl")
        p.cyl((15.4,y-.16,10.6),(15.4,y+.16,10.6),1.55,32,"M_Rot"); p.cyl((15.4,y-.22,10.6),(15.4,y+.22,10.6),.35,16,"M_Stahl")
        for k in range(6): c,s=cos(k*pi/3),sin(k*pi/3); p.beam((15.4+.3*c,y,10.6+.3*s),(15.4+1.5*c,y,10.6+1.5*s),.36,.1,"M_StahlDunkel")
    p.box((11.5,-1.2,3),(14.8,1.2,4.6),"M_Rot"); p.box((15,-.9,3),(16.6,.9,4.2),"M_StahlDunkel"); p.cyl((14.8,0,3.9),(15,0,3.9),.5,16,"M_Stahl"); p.col_box((11.4,-1.25,3),(16.7,1.25,4.7))
    p.box((bx-6.4,-e+.1,3),(bx-3.6,-e+2.6,5.6),"M_Weiss"); p.window(V((bx-6.4,-e+2.6,3)),X,Z,Y,(.2,2.6,.9,2.3),(2,1),"M_Glas",depth=-.02); p.col_box((bx-6.4,-e+.1,3),(bx-3.6,-e+2.6,5.6))   # operator booth
    for x in (2,5.5,9.5,14,17.5):
        for g in (-1,1): p.box((x-.6,g*(e-.75)-.08,8.2),(x+.6,g*(e-.75)+.08,8.28),"M_LichtWeiss"); p.beam((x,g*(e-.75),8.25),(x,g*(e-.05),8.6),.05,.05,"M_Stahl")
    for k in range(6): p.box((bx-5+.0,e-.45,3.0+k*.42),(bx-4.2,e-.05,3.36+k*.42),"M_Blech")
    for a,b_ in doors: p.box((a,h-.45,2.6),(b_,h+.12,3.0),"M_Noppen"); p.col_box((a,h-.45,2.6),(b_,h+.12,3.0))
    for x in (1,6,11): 
        for y in (-3.3,3.3): p.box((x,y-.9,zf+sl*(x-fx(zf))-1.0),(x+1.6,y+.9,zf+sl*(x-fx(zf))-.92),"M_Licht")
    if extra: extra(p,h)
    p.text("LAAX",O+U*(L-.35)+nrm*.47,-Y,U,nrm,.6,"M_StahlDunkel",FONT)
    M=p.M.copy(); p.M=Matrix(); return M

OA=(50.5,-12.2,0)
def southA(p,h):
    o=V((0,-h,0)); w=lambda r,d=(1,1):p.window(o,X,Z,-Y,r,d,"M_GlasDunkel",depth=-.02)
    w((4.2,7.4,6.2,12.6),(2,5)); w((4.2,7.4,3.4,6.0),(6,3))
    for a,b in ((1.7,11.2),(9.4,9.6),(12.8,12.2),(15.4,8.2),(1.2,4.6)): w((a,a+.9,b,b+.9))
    p.box((8.2,-h-1.5,2.9),(15.2,-h,5.5),"M_Weiss"); p.box((8.0,-h-1.7,5.5),(15.4,-h,5.7),"M_Dach"); p.window(V((8.2,-h-1.5,2.9)),X,Z,-Y,(.3,6.7,1.0,2.3),(5,1),"M_GlasDunkel",depth=-.02)
    p.box((8.6,-h-1.3,-4),(14.8,-h,2.9),"M_Camo"); p.col_box((8.2,-h-1.5,-4),(15.2,-h,5.7))
    w((2,3,.3,1.3)); w((17.5,18.5,1,2.2))
hA=part("SM_Basis_Halle_Talbahn",BASE); MA=hall(hA,OA,12,13,(15.2,17.6),19.5,25.5,southA,[(10,13),(16.8,19.6)])
block(t,50,70,-1.4,5,-4,10.4,{"n":row((1.5,5,8.5,12,15),2,11.2,1.5)+row((1.5,5,15),2,7.4,1.5,g=KL)+[(8.6,11.4,7,9.4,(1,1),T_)]},uvo=2,skip="sw",solid=False,inner="M_Putz")
HY=lambda x:-5.72+(x-50)*.2126                                             # outer face of the rotated hall wall
wedge=lambda a,b_,y=4.7:[(50,HY(50),a),(69.7,HY(69.7),a),(69.7,y,a),(50,y,a)]
t.slab(wedge(9.6,0,-1.1),(0,0,.3),"M_Dach","M_Camo"); t.slab(wedge(2.7,0),(0,0,.3),"M_Fliesen","M_Putz"); t.col_pts([V(q)+Z*d for q in wedge(2.7,0) for d in (0,.3)]); t.slab(wedge(7.1,0),(0,0,.25),"M_Decke","M_Putz")
# low platform building, terrace, ramps
pe=part("SM_Basis_Perron_Terrasse",BASE)
block(pe,73.6,90,-15.5,-.5,-4,4.6,{"s":[(3.4,8.2,6.1,7.4,(5,1)),(10,15.2,5.6,7.6,(4,1))],"e":[(2,7,5.6,7.4,(4,1)),(9,13,5.6,7.4,(3,1))]},uvo=25,par=.2)
pe.box((73.5,-15.8,4.6),(90.4,-.3,4.85),"M_Weiss"); pe.box((73.8,-15.4,4.85),(90,-.7,4.9),"M_Holz"); pe.rail([(76,-15.4,4.9),(90,-15.4,4.9),(90,-.7,4.9)],1.05,"M_Stahl",2,3)
pe.box((86.5,-3.2,4.9),(89.4,-1.6,5.5),"M_StahlDunkel")
for k,(x0,x1,y,z0,z1) in enumerate(((72,92,-18,-3.2,.3),(92,72,-21,-3.4,-3.2),(74,92,-24,-4.5,-3.4))):
    pe.slab([(x0,y,z0),(x1,y,z1),(x1,y+2.4,z1),(x0,y+2.4,z0)],(0,0,-.3),"M_Beton"); pe.rail([(x0,y,z0),(x1,y,z1)],1.1,"M_StahlDunkel",2,3); pe.col_pts([(x,q,z+d) for x,z in ((x0,z0),(x1,z1)) for q in (y,y+2.4) for d in (0,-.3)])
    for f in (0,.33,.66,1): x=x0+(x1-x0)*f; pe.box((x-.12,y+.2,-9),(x+.12,y+.45,z0+(z1-z0)*f-.3),"M_StahlDunkel")
for i in range(4):
    pe.M=Matrix.Translation((79+i*2.7,-6-(i%2)*3.5,4.9)); pe.box((-.9,-.4,.70),(.9,.4,.76),"M_Holz")
    for s in (-.75,.75): pe.box((-.9,s-.15,.42),(.9,s+.15,.47),"M_Holz")
    for x in (-.7,.7): pe.box((x-.04,-.8,0),(x+.04,.8,.42),"M_StahlDunkel"); pe.box((x-.04,-.05,.42),(x+.04,.05,.7),"M_StahlDunkel")
    pe.M=Matrix()
# telecom mast
mp=MA@V((14.5,-11.2,0)); mp.z=0; ms=part("SM_Basis_Sendemast",BASE)
ms.M=Matrix.Translation(mp); ms.box((-2.6,-1.6,-7),(4.6,1.8,-.2),"M_Beton"); ms.box((-2.8,-1.8,-.2),(4.8,2,0),"M_Dach"); ms.lattice((0,0,0),(0,0,37),1.3,.9,26,"M_StahlDunkel",.13); ms.cyl((0,0,0),(0,0,37),.28,10,"M_StahlDunkel"); ms.cyl((0,0,37),(0,0,40.5),.05,8,"M_Stahl")
for k in range(9):
    z=23+k*1.55; a=k*1.9
    for j in range(3): q=a*.3+j*2*pi/3; d=V((cos(q),sin(q),0)); ms.fbox(d*.85+Z*z,Z.cross(d),Z,d,(-.16,-.7,0),(.16,.7,.18),"M_Stahl"); ms.beam(d*.4+Z*z,d*.9+Z*z,.07,.07,"M_StahlDunkel")
for z,q,rr in ((17,.6,.75),(19.5,3.5,.6),(21.2,5,.5),(28,2,.45)): d=V((cos(q),sin(q),0)); ms.cyl(d*.6+Z*z,d*1.05+Z*z,rr,20,"M_Weiss")
ms.col_box((-.7,-.7,0),(.7,.7,37)); ms.col_box((-2.8,-1.8,-7),(4.8,2,0)); ms.M=Matrix()

# ================================================================ ropeway geometry
def ropeway(prefix,c,M,tower_x,slope,ground,end_x,end_dz,cab_t,scale):
    """Towers, ropes and two cabins. Returns path data for engine splines."""
    top=lambda x:12.42+slope*(8-x) if x<.4 else 12.42
    zt=12.42-slope*(tower_x-.4)*-1 if False else 12.42+slope*(.4-tower_x)
    def path(y):
        P=[]
        for k in range(33):
            f=k/32; x=.4+(tower_x-.4)*f; P.append(V((x,y,12.42+(zt-12.42)*f-4*2.2*f*(1-f))))
        for k in range(1,17):
            f=k/16; x=tower_x+(end_x-tower_x)*f; P.append(V((x,y,zt+end_dz*f-4*1.6*f*(1-f))))
        return P
    s=part(f"SM_{prefix}_Seile",c); st=part(f"SM_{prefix}_Stuetze",c); s.M=st.M=M; out=[]
    for y in (-3.3,3.3):
        for d in (-.45,.45): s.tube([p+Y*d for p in path(y)],.032,6,"M_Seil")
        s.tube([p-Z*.75 for p in path(y)],.02,6,"M_Seil"); out.append(path(y))
    g=ground
    st.lattice((tower_x,0,g),(tower_x,0,zt-1.7),6.2,2.6,max(6,int((zt-g)/2.7)),"M_Stahl",.26)
    for a in (-1,1):
        for b in (-1,1): st.box((tower_x+a*3.1-.7,b*3.1-.7,g-2.5),(tower_x+a*3.1+.7,b*3.1+.7,g+.35),"M_Beton")
    for x in (-1,1): st.beam((tower_x+x,-5,zt-1.35),(tower_x+x,5,zt-1.35),.4,.6,"M_Stahl")
    for y in (-3.3,3.3):
        for d in (-.45,.45):
            for k in range(8):
                x0=-2.4+k*.6; q=lambda x:zt-.12-.018*x*x+(-slope if x<0 else -slope)*x*1.
                st.beam((tower_x+x0,y+d,q(x0)),(tower_x+x0+.6,y+d,q(x0+.6)),.16,.2,"M_StahlDunkel")
        for x in (-1,1): st.beam((tower_x+x,y,zt-1.1),(tower_x+x,y,zt-.15),1.1,.16,"M_Stahl")
        st.box((tower_x-1.6,y+(1.0 if y>0 else -1.7),zt-1.05),(tower_x+1.6,y+(1.7 if y>0 else -1.0),zt-1.0),"M_StahlDunkel")
    st.rail([(tower_x-1.6,-5,zt-1.0),(tower_x+1.6,-5,zt-1.0)],1.1); st.rail([(tower_x-1.6,5,zt-1.0),(tower_x+1.6,5,zt-1.0)],1.1)
    st.col_box((tower_x-2.4,-2.4,g),(tower_x+2.4,2.4,zt-1.7)); st.col_box((tower_x-1.6,-5,zt-1.7),(tower_x+1.6,5,zt-1))
    for i,(t_,P) in enumerate(zip(cab_t,out)):
        if t_<=0: pos=V((3.9,P[0].y,12.42))
        else: q=t_*32; k=int(q); pos=P[k].lerp(P[k+1],q-k)
        cabin(f"SM_{prefix}_Kabine_{i+1}",c,M@pos,M,scale)
    return [[list(M@p) for p in [V((3.9,P[0].y,12.42))]+P] for P in out]

def cabin(name,c,pos,M,k):
    """Large reversible cabin; pivot sits on the track rope. Door leaves are separate parts with the same pivot."""
    docked=(M.inverted()@V(pos)).x>3
    p=part(name,c,pos); p.M=Matrix.Translation(pos)@Matrix.Rotation(M.to_euler().z,4,"Z")@Matrix.Scale(k,4); FR=p.M.copy()
    L,B,zb=3.2,1.6/k*1.0,-9.40/k-.32; DW=.95
    def ring(f,z):
        q=[]
        for cx,cy,a0 in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            q+=[(cx*(L-.55)*f+.55*f*cos(radians(a0+j*18)),cy*(B-.55)*f+.55*f*sin(radians(a0+j*18)),zb+z) for j in range(6)]
            if a0==0: q+=[(DW,B*f,zb+z),(-DW,B*f,zb+z)]
            if a0==180: q+=[(-DW,-B*f,zb+z),(DW,-B*f,zb+z)]
        return q
    lv=[(.86,0),(.97,.12),(1,.3),(1,1.18),(.985,2.48),(.95,2.70),(.84,2.86)]; Rg=[p.verts(ring(f,z)) for f,z in lv]; n=len(Rg[0]); inv=p.M.inverted()
    for li,(A,Bb) in enumerate(zip(Rg,Rg[1:])):
        for j in range(n):
            jj=(j+1)%n; o=inv@((p.v[A[j]]+p.v[A[jj]])/2); o.z=0; mid=abs(o.x)<.1 and abs(o.y)>1
            if mid and li in (2,3): continue                              # door opening
            flat=(p.v[A[j]]-p.v[A[jj]]).length>.5*k
            p.face((A[j],A[jj],Bb[jj],Bb[j]),"M_Glas" if li==3 else "M_Kabine",o if li else V((o.x,o.y,-2)),None,not flat)
            if li==2: q=[inv@p.v[i_] for i_ in (A[j],A[jj],Bb[jj],Bb[j])]; p.poly([V((v.x*.985,v.y*.97,v.z)) for v in q],"M_Blech",-o)
    p.poly(ring(.86,0),"M_StahlDunkel",-Z); p.poly(ring(.84,2.86),"M_Kabine",Z); p.poly(ring(.985,.32),"M_Noppen",Z); p.poly(ring(.94,2.66),"M_Weiss",-Z)
    for s in (-1,1):
        for x in (-2.62,-1.82,1.82,2.62): p.beam((x,s*B,zb+1.15),(x,s*(B-.025),zb+2.5),.08,.06,"M_Kabine")
        for x in (-DW-.04,DW+.04): p.beam((x,s*(B-.01),zb+.3),(x,s*(B-.03),zb+2.5),.09,.09,"M_StahlDunkel")
        for z in (.29,2.49): p.box((-1.9,s*B-.05,zb+z),(1.9,s*B+.06,zb+z+.05),"M_Stahl")
        p.box((-DW,min(s*(B-.1),s*(B+.125)),zb+.27),(DW,max(s*(B-.1),s*(B+.125)),zb+.33),"M_Stahl"); p.col_box((-DW,min(s*(B-.1),s*(B+.125)),zb+.05),(DW,max(s*(B-.1),s*(B+.125)),zb+.33))   # door sill bridging the platform gap
        for x in (-2.0,2.0): p.text("LAAX",(x,s*(B+.012),zb+.76),X*-s,Z,Y*s,.46,"M_LogoWeiss",FONT)
        for y in (-1.0,0,1.0): p.beam((s*3.2,y,zb+1.15),(s*3.15,y,zb+2.5),.07,.08,"M_Kabine")
        p.beam((s*3.23,-.35,zb+1.2),(s*3.2,.25,zb+1.75),.03,.03,"M_Schwarz")                                   # wiper
        for y in (-.95,.95): p.cyl((s*3.17,y,zb+.72),(s*3.225,y,zb+.72),.13,14,"M_Licht"); p.cyl((s*3.17,y*.62,zb+.72),(s*3.22,y*.62,zb+.72),.07,12,"M_Rot")
        p.box((s*3.2-.05,-1.0,zb+.32),(s*3.2+.07,1.0,zb+.44),"M_StahlDunkel")
        for x in (-2.2,-1.25,1.25,2.2): p.cyl((x,s*.62,zb+.32),(x,s*.62,zb+2.6),.022,8,"M_Stahl")
        [p.cyl((g*1.45,s*1.05,zb+2.25),(g*2.9,s*1.05,zb+2.25),.018,6,"M_Stahl") for g in (-1,1)]
        for x in (-2.6,-1.9,1.9,2.6): p.box((x-.02,s*1.05-.05,zb+2.05),(x+.02,s*1.05+.05,zb+2.23),"M_Schwarz")
        p.box((min(s*2.62,s*3.0),-.95,zb+.72),(max(s*2.62,s*3.0),.95,zb+.80),"M_Polster"); p.box((min(s*2.7,s*2.95),-.9,zb+.32),(max(s*2.7,s*2.95),.9,zb+.72),"M_Blech")
        p.rail([(-2.6,s*1.0,zb+2.86),(2.6,s*1.0,zb+2.86)],.5,"M_Stahl",1.3,1,col=False)
        p.box((-1.4,s*.55-.06,zb+2.61),(1.4,s*.55+.06,zb+2.66),"M_LichtWeiss")
        p.col_box((-L,min(s*B,s*(B-.1)),zb),(-DW,max(s*B,s*(B-.1)),zb+2.8)); p.col_box((DW,min(s*B,s*(B-.1)),zb),(L,max(s*B,s*(B-.1)),zb+2.8)); p.col_box((min(s*L,s*(L-.1)),-B,zb),(max(s*L,s*(L-.1)),B,zb+2.8))
    p.box((2.35,-.32,zb+.32),(2.6,.32,zb+1.3),"M_StahlDunkel"); p.box((2.3,-.28,zb+1.3),(2.6,.28,zb+1.34),"M_Rot")
    p.col_box((-L,-B,zb),(L,B,zb+.32)); p.col_box((-L,-B,zb+2.62),(L,B,zb+2.84))
    p.box((-1.6,-.75,zb+2.82),(1.6,.75,zb+3.05),"M_StahlDunkel"); p.box((.3,-.3,zb+3.05),(.9,.3,zb+3.1),"M_Stahl")
    a0,a1=zb+3.0,-.75                                                     # trapezoid ladder hanger
    for y in (-.42,.42):
        P=lambda s,f:V((s*(1.25+(.32-1.25)*f),y+(.0-y)*.55*f,a0+(a1-a0)*f))
        for s in (-1,1): p.beam(P(s,0),P(s,1),.13,.13,"M_Stahl")
        for f in (.02,.2,.38,.56,.74,.9): p.beam(P(-1,f),P(1,f),.08,.08,"M_Stahl")
    for f in (.02,.38,.74):
        for s in (-1,1): p.beam((s*(1.25-.93*f),-.42*(1-.55*f),a0+(a1-a0)*f),(s*(1.25-.93*f),.42*(1-.55*f),a0+(a1-a0)*f),.07,.07,"M_Stahl")
    p.cyl((0,-.6,-.62),(0,.6,-.62),.2,14,"M_StahlDunkel")
    for s in (-1,1):
        y=s*.45/k; p.beam((-2.7,y,.34),(2.7,y,.34),.1,.26,"M_StahlDunkel"); p.beam((-.9,y,.3),(0,y,-.62),.1,.2,"M_StahlDunkel"); p.beam((.9,y,.3),(0,y,-.62),.1,.2,"M_StahlDunkel")
        for j in range(8): x=-2.45+j*.7; p.cyl((x,y-.06,.17),(x,y+.06,.17),.14,12,"M_Stahl")
    for x in (-2.6,2.6): p.beam((x,-.45/k,.36),(x,.45/k,.36),.1,.12,"M_StahlDunkel")
    for s,sn in ((1,"A"),(-1,"B")):                                        # sliding leaves; docked cabins are exported open
        for g in (-1,1):
            off=V((g*.88*k if docked else 0,s*.075*k if docked else 0,0)); d=part(f"{name}_Tuer_{sn}{1 if g<0 else 2}",c,V(pos)+FR.to_3x3().normalized()@off); d.M=Matrix.Translation(d.origin-V(pos))@FR
            a,b_=(-DW,0) if g<0 else (0,DW); d.window(V((0,s*(B+.012),zb+.34)),X,Z,Y*s,(a+.01,b_-.01,.82,2.13),(1,1),"M_Glas","M_StahlDunkel",proud=.02,fw=.06)
            d.fbox((0,s*(B+.012),zb+.34),X,Z,Y*s,(a+.01,0,-.05),(b_-.01,.82,.02),"M_Kabine"); d.fbox((0,s*(B+.03),zb+.34),X,Z,Y*s,(g*.12-.02,.9,0),(g*.12+.02,1.3,.03),"M_Stahl")
            d.col_box((a,min(s*(B-.03),s*(B+.03)),zb+.34),(b_,max(s*(B-.03),s*(B+.03)),zb+2.47))

def terrain(x,y):
    sm=lambda a,b,v:(lambda q:q*q*(3-2*q))(min(1,max(0,(v-a)/(b-a))))
    d=max(0,-y-7.5); w=1-.86*sm(26,58,x); z=-1.0*w*(d*d/(d+5))
    z-=.42*max(0,-x-13)**2/(max(0,-x-13)+9)*(1 if y<14 else 1-.55*sm(14,40,y))
    z-=.22*max(0,y-26)**2/(max(0,y-26)+14); z-=1.2*sm(40,70,x)*sm(0,-12,-y*-1)
    z+=.10*max(0,x-105); z-=.42*max(0,x-215)**2/(max(0,x-215)+40); return z+.35*sin(x*.13+y*.09)*sm(14,34,abs(y)+max(0,-x-10))
gl=lambda M,x:min(terrain(*(M@V((x+a,b,0))).xy) for a in (-3,3) for b in (-3,3))
paths={"Basis_Talbahn":ropeway("Basis_Talbahn",BASE,MA,-112,-.10,gl(MA,-112),-190,-24,(.47,0),1.)}

# ================================================================ ADD-ON: upper cable car to Crap Masegn
def sideB(p,h):
    for s in (-1,1):
        n=Y*s; u=X
        for x,z in ((6,8.4),(9,8.4),(12,8.4),(15,8.4))+(((15,4.6),(18,4.6)) if s<0 else ()): p.window(V((0,s*h,0)),X,Z,n,(x,x+1.7,z,z+1.3),(2,1),"M_GlasDunkel",depth=-.02)
    p.window(V((0,h,0)),X,Z,Y,(3.4,4.9,4.6,11.5),(1,5),"M_GlasDunkel",depth=-.02)
hB=part("SM_Addon_Halle_Bergbahn",ADDON); MB=hall(hB,(86,11.7,0),176,12.6,(18.6,14.6),20.,24.5,sideB,[(16.6,19.4)])
hB.M=MB
for k in range(3): hB.box((9+k*3.4,-3.6,16.9-k*.62),(11.4+k*3.4,3.6,17.9-k*.62),"M_Weiss"); hB.box((9.2+k*3.4,-3.4,17.9-k*.62),(11.2+k*3.4,3.4,17.96-k*.62),"M_GlasDunkel")
hB.M=Matrix()
lk=part("SM_Addon_Verbindungsgang",ADDON)                                  # glazed passage docking on the base wing
Q=[(57.4,5.02),(69.9,5.02),(69.9,6.62),(62.1,7.2),(57.4,7.2)]
for z,h_,m1,m2 in ((2.65,.35,"M_Fliesen","M_StahlDunkel"),(6.3,.3,"M_Dach","M_Weiss")): lk.slab([(x,y,z) for x,y in Q],(0,0,h_),m1,m2); lk.col_pts([(x,y,q) for x,y in Q for q in (z,z+h_)])
lk.slab([(x,y,6.1) for x,y in Q],(0,0,.18),"M_Decke")
lk.wall((63.6,7.2,2.65),-X,Y,6.2,3.95,.2,[(2.2,5.8,1.2,3.2,(4,1),KL)],inner="M_Putz"); lk.wall((57.4,7.2,2.65),-Y,-X,2.18,3.95,.2,[(.4,1.8,.6,3.2,(1,2),KL)],inner="M_Putz"); lk.wall((69.9,5.02,2.65),Y,X,1.6,3.95,.2,[(.3,1.4,1.2,3.2,(1,1),KL)],inner="M_Putz",ends=False)
for x in (59,61.4): lk.box((x-.15,5.3,-3),(x+.15,6.9,2.65),"M_Beton")
for x in (58.8,62,65.4,68.6): lk.box((x-.6,5.6,6.04),(x+.6,5.8,6.1),"M_LichtWeiss")
paths["Addon_Bergbahn"]=ropeway("Addon_Bergbahn",ADDON,MB,-98,.13,gl(MB,-98),-180,22,(.36,0),1.)
cv=part("SM_Basis_Addon_Abdeckung",BASE)                                    # shown only while the add-on is not owned
cv.box((57.0,5.0,2.7),(62.8,5.14,7.1),"M_Weiss"); cv.box((58.5,4.62,3),(61.5,4.72,5.5),"M_Lamellen"); cv.col_box((57.0,4.62,2.7),(62.8,5.14,7.1)); cv.fbox((59.9,5.14,0),-X,Z,Y,(-2.5,3,0),(2.5,6.8,.04),"M_StahlDunkel")

exec(open(ROOT+"/interior.py",encoding="utf8").read())
exec(open(ROOT+"/wege.py",encoding="utf8").read())
# ---------------------------------------------------------------- build
OBJ=[p.build(mats,BC if p.col is BASE else AC) for p in parts]
def spec(m):
    b_=next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); g=lambda k:b_.inputs[k].default_value; tx=[n.image.name for n in m.node_tree.nodes if n.type=="TEX_IMAGE"]
    return {"farbe":list(g("Base Color"))[:3],"rauheit":g("Roughness"),"metall":g("Metallic"),"leuchten":g("Emission Strength") if (list(g("Emission Color"))[:3]!=[0,0,0] and g("Emission Strength")>0) else 0,"alpha":g("Alpha"),"textur":tx[0].split("_BC")[0] if tx else None}
json.dump({"material":{k:spec(m) for k,m in mats.items()},"teile":{o.name:{"paket":"Basis" if p.col is BASE else "Addon","ort":[round(o.location.x*100,2),round(-o.location.y*100,2),round(o.location.z*100,2)],"kollision":len(p.ucx),
  "min":[round(min(v[a] for v in p.v),3) for a in range(3)],"max":[round(max(v[a] for v in p.v),3) for a in range(3)]} for o,p in zip(OBJ,parts)}},open(ROOT+"/export/station.json","w"),indent=1)
for n,loc,c in (("SOCKET_Addon",(59.9,5,3),BASE),("SOCKET_Basis",(59.9,5,3),ADDON)):
    e=bpy.data.objects.new(n,None); e.location=loc; e.empty_display_size=2; c.objects.link(e)
json.dump({"hinweis":"Unreal-Koordinaten in cm (X, -Y, Z). Punkt 0 = Dock. Kabinen-Pivot liegt auf dem Tragseil.",
  "bahnen":{k:[[[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)] for q in P] for P in v] for k,v in paths.items()}},open(ROOT+"/export/seilbahn_splines.json","w"),indent=1)
for k,v in paths.items():                                                 # clearance report
    M=MA if 'Tal' in k else MB; sd=M.to_3x3()@Y
    for P in v:
        q=[V(a).lerp(V(b),f/6) for a,b in zip(P,P[1:]) for f in range(6)]
        print("FREIRAUM",k,"Boden unter Kabine min %.1f m"%min(p.z-9.42-max(terrain(*(p+sd*e).xy) for e in (-1.7,0,1.7)) for p in q[8:]),"| Abstand Rundbau min %.1f m"%(min(math.hypot(p.x,p.y) for p in q)-12.7-1.6))
# preview terrain
gm=bpy.data.meshes.new("Gelaende"); ax_=lambda lo,hi,m0,m1:[lo+k*9 for k in range(int((m0-lo)/9))]+[m0+k*1.5 for k in range(int((m1-m0)/1.5))]+[m1+k*9 for k in range(int((hi-m1)/9)+1)]
gx,gy=ax_(-460,490,-60,110),ax_(-440,450,-60,45); nx,ny=len(gx)-1,len(gy)-1; vs=[(x,y) for y in gy for x in gx]
gm.from_pydata([(x,y,terrain(x,y)-.05) for x,y in vs],[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)])
mat("M_Schnee",(.86,.89,.94),.75); T=mats["M_Schnee"].node_tree; ns=T.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=1.3; ns.inputs["Detail"].default_value=12; tco=T.nodes.new("ShaderNodeTexCoord"); T.links.new(tco.outputs["Object"],ns.inputs["Vector"])
bp=T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; T.links.new(ns.outputs[0],bp.inputs["Height"]); T.links.new(bp.outputs[0],next(x for x in T.nodes if x.type=="BSDF_PRINCIPLED").inputs["Normal"])
gm.materials.append(mats["M_Schnee"]); gm.polygons.foreach_set("use_smooth",[True]*len(gm.polygons)); PREV.objects.link(bpy.data.objects.new("Gelaende_Vorschau",gm))
# distant alps above a sea of fog (preview only, as in reference photo 4)
from mathutils import noise as nz
def ring_mesh(n_,rs,f,mt,na=360):
    m=bpy.data.meshes.new(n_); m.from_pydata([(r_*cos(2*pi*k/na),r_*sin(2*pi*k/na),f(r_*cos(2*pi*k/na),r_*sin(2*pi*k/na),r_)) for r_ in rs for k in range(na)],[],[(j*na+k,j*na+(k+1)%na,(j+1)*na+(k+1)%na,(j+1)*na+k) for j in range(len(rs)-1) for k in range(na)])
    m.materials.append(mats[mt]); m.polygons.foreach_set("use_smooth",[True]*len(m.polygons)); PREV.objects.link(bpy.data.objects.new(n_,m))
mat("M_Nebel",(.93,.95,.98),1); mat("M_Alpen",(.8,.84,.9),.9)
ring_mesh("Nebelmeer",[0.1]+[60*1.045**k for k in range(108)],lambda x,y,r_:-62+13*nz.fractal(V((x/260,y/260,0)),1,2,5)+max(0,r_-1200)*-.01,"M_Nebel")
ring_mesh("Alpen",[4200+k*75 for k in range(50)],lambda x,y,r_:-420+560*max(0,1-abs(r_-6000)/1900)**.8*(.55+.75*nz.ridged_multi_fractal(V((x/1500,y/1500,3)),1,2.1,7,1,2)),"M_Alpen",900)
T=mats["M_Alpen"].node_tree; b_=next(x for x in T.nodes if x.type=="BSDF_PRINCIPLED"); ge=T.nodes.new("ShaderNodeNewGeometry"); sx_=T.nodes.new("ShaderNodeSeparateXYZ"); cr=T.nodes.new("ShaderNodeValToRGB"); T.links.new(ge.outputs["Normal"],sx_.inputs[0]); T.links.new(sx_.outputs[2],cr.inputs[0]); T.links.new(cr.outputs[0],b_.inputs["Base Color"])
cr.color_ramp.elements[0].position=.62; cr.color_ramp.elements[0].color=(.13,.17,.25,1); cr.color_ramp.elements[1].position=.80; cr.color_ramp.elements[1].color=(.80,.85,.93,1)
# light, sky, cameras
su=bpy.data.lights.new("Sonne","SUN"); su.energy=4.2; su.angle=.009; so=bpy.data.objects.new("Sonne",su); so.rotation_euler=(radians(52),0,radians(-38)); PREV.objects.link(so)
w=bpy.data.worlds.new("Himmel"); sc.world=w; w.use_nodes=True; T=w.node_tree; bg=next(x for x in T.nodes if x.type=="BACKGROUND")
gd=T.nodes.new("ShaderNodeValToRGB"); tc=T.nodes.new("ShaderNodeTexCoord"); sx=T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(tc.outputs["Generated"],sx.inputs[0]); T.links.new(sx.outputs[2],gd.inputs[0]); T.links.new(gd.outputs[0],bg.inputs[0])
gd.color_ramp.elements[0].color=(.50,.64,.82,1); gd.color_ramp.elements[1].color=(.035,.11,.33,1); gd.color_ramp.elements[1].position=.6; bg.inputs[1].default_value=.9
def cam(n,loc,look,lens):
    c=bpy.data.cameras.new(n); c.lens=lens; c.clip_end=12000; o=bpy.data.objects.new(n,c); o.location=loc; o.rotation_euler=(V(look)-V(loc)).to_track_quat("-Z","Y").to_euler(); PREV.objects.link(o)
cam("Cam_Luft",(6,-112,36),(35,0,9),34); cam("Cam_Rundbau",(-22,-34,1.5),(3,0,8),30); cam("Cam_Nord",(-27,24,1.7),(4,3,7.6),25)
cam("Cam_Piste",(0,-62,terrain(0,-62)+3),(26,-6,3),30); cam("Cam_Addon",(128,52,20),(74,4,8),32); cam("Cam_Kabine",(-34,-42,-6),(-3,-23,-3),42); cam("Cam_Halle",(22,-34,6),(52,-10,8),35)
cam("Cam_Innen_Bahnsteig",MA@V((21,4.6,5.0)),MA@V((3,-.6,4.3)),20); cam("Cam_Innen_Drehkreuze",(50.6,3.4,5.0),(63,-1.6,4.1),20); cam("Cam_Innen_Halle",(49.2,1.4,5.1),(33,-.6,4.3),20)
cam("Cam_Innen_Tickets",(37.5,3.4,2.0),(47.5,-3.4,1.1),20); cam("Cam_Innen_Skidepot",(21,5.2,2.1),(29,10,1.0),20); cam("Cam_Innen_Restaurant",pol(8.4,-48,8.55),pol(5.0,110,7.7),19); cam("Cam_Innen_Lounge",pol(8.6,-118,12.95),pol(3.5,20,12.2),19)
cam("Cam_Innen_Kabine",MA@V((1.3,2.75,4.75)),MA@V((6.6,3.6,4.1)),17); cam("Cam_Ausgang_Nord",(27,22,3.2),(43,5,2.6),30); cam("Cam_Ausgang_Piste",(9,-17,.2),(20,-2,1.6),28); cam("Cam_Terrasse",(-9.4,-6.6,17.0),(2,1,15.8),22); cam("Cam_Bahnsteig",MA@V((-9,-1.2,6.5)),MA@V((8,0,4.5)),28)
for n_,x_,y_,z_,w_ in (("Plan_Erdgeschoss",33,-1,2.35,58),("Plan_Obergeschoss",46,1,5.6,86),("Plan_Restaurant",8,0,9.3,42)):
    cam("Cam_"+n_,(x_,y_,60),(x_,y_,0),50); o=bpy.data.objects["Cam_"+n_]; o.rotation_euler=(0,0,0); o.data.type="ORTHO"; o.data.ortho_scale=w_; o.data.clip_start=60-z_
sc.camera=bpy.data.objects["Cam_Luft"]; sc.view_settings.exposure=.0; sc.view_settings.look="AgX - Medium High Contrast"
bpy.ops.wm.save_as_mainfile(filepath=ROOT+"/CrapSognGion_Station.blend",relative_remap=True)
for c in (BASE,ADDON): print(c.name,sum(len(p.vertices)-2 for o in c.objects if o.type=="MESH" for p in o.data.polygons),"tris")
for o in list(BASE.objects)+list(ADDON.objects):
    if o.type=="MESH": print("  ",o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
