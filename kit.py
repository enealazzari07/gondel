# Shared base for the modern stations; executed by moderne_stationen.py.
import bpy, sys, os, json, math, random
from math import floor
from lib import *
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.unit_settings.system="METRIC"
def coll(n,parent=None):
    c=bpy.data.collections.new(n); (parent or sc.collection).children.link(c); return c
exec(open(ROOT+"/stoffe.py",encoding="utf8").read()); Part.FASE=.006; exec(open(ROOT+"/mauerwerk.py",encoding="utf8").read())
# No atlas signs and no departure screens. The only lettering is UPHILL, DOWNHILL and EXIT (betrieb.py); other screens stay empty for own media.
Part.sign=lambda *a,**k:None
Part.screen=lambda s,i,*a,**k:None if i==0 else bildschirm(f"SM_{NAME[:-7]}_Bildschirm_{sum('Bildschirm' in q.name for q in parts)+1}",a[0],a[1],(a[2] if len(a)>2 else 1.3)*1.25,(a[2] if len(a)>2 else 1.3)*.72)
parts=[]
def part(n,c,o=(0,0,0)): p=Part(n,c,o); parts.append(p); return p
r0=random.Random(21)
# ---------------------------------------------------------------- props
def bench(p,x,y,z,w=2.,ax=0):
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(pi/2*ax,4,"Z")
    for k in range(4): p.box((-w/2,-.22+k*.115,.42),(w/2,-.12+k*.115,.47),"M_Holz")
    for s in (-w*.38,w*.38): p.box((s-.04,-.2,0),(s+.04,.2,.42),"M_StahlDunkel")
    p.col_box((-w/2,-.24,0),(w/2,.24,.47)); p.M=M0
def binn(p,x,y,z):
    for k in range(3): p.box((x-.6+k*.4,y-.18,z),(x-.22+k*.4,y+.18,z+.95),"M_Stahl"); p.box((x-.52+k*.4,y-.19,z+.68),(x-.3+k*.4,y+.19,z+.8),("M_WegBlau","M_WegGruen","M_Schwarz")[k])
    p.col_box((x-.6,y-.18,z),(x+.6,y+.18,z+.95))
def lamp(p,x,y,z,h=5.,a=0):
    p.cyl((x,y,z),(x,y,z+h),.06,10,"M_StahlDunkel",r2=.04); c,s=cos(a),sin(a); p.beam((x,y,z+h),(x+1.1*c,y+1.1*s,z+h+.05),.09,.06,"M_StahlDunkel"); p.box((x+.8*c-.2,y+.8*s-.2,z+h-.05),(x+.8*c+.2,y+.8*s+.2,z+h-.02),"M_LichtWeiss"); p.col_box((x-.07,y-.07,z),(x+.07,y+.07,z+h))
LEUCHTEN=[]
def strip(p,x,y,z,L=2.4,ax=0):
    LEUCHTEN.append((p.M@V((x,y,z-.08)),L,ax))
    a,b=(L/2,.05) if not ax else (.05,L/2); p.box((x-a,y-b,z-.05),(x+a,y+b,z),"M_LichtWeiss"); p.box((x-a-.03,y-b-.03,z-.035),(x+a+.03,y+b+.03,z+.02),"M_StahlDunkel")
GARAGIERUNG=None; BEWEGUNG={}                                                              # part name: [(seconds, 4x4 pose), ...]
# ---- exterior detail helpers; small things are built for the near model only
def schrauben(p,pts,n,r=.012,m="M_Stahl"):
    ff=p._f; p._f=1
    for q in pts: q=V(q); p.cyl(q,q+V(n)*.006,r,6,m)
    p._f=ff
def fussplatte(p,x,y,z,r):
    """Steel collar, base plate and anchor bolts of a round column."""
    p.cyl((x,y,z),(x,y,z+.03),r+.16,28,"M_StahlDunkel"); p.cyl((x,y,z+.03),(x,y,z+.22),r+.018,28,"M_StahlDunkel"); ff=p._f; p._f=1
    for i in range(8): a=i*pi/4; c=(x+cos(a)*(r+.09),y+sin(a)*(r+.09)); p.cyl((*c,z+.03),(*c,z+.055),.022,6,"M_Verzinkt"); p.cyl((*c,z+.055),(*c,z+.085),.011,8,"M_Verzinkt")
    p._f=ff
def fallrohr(p,x,y,z0,z1,n,r=.05):
    n=V(n); p.cyl((x,y,z0),(x,y,z1),r,16,"M_Verzinkt")
    for i in range(max(2,round((z1-z0)/1.3))):
        z=z0+.25+i*1.3
        if z<z1: p.cyl((x,y,z),(x,y,z+.035),r+.010,16,"M_Stahl"); p.beam(V((x,y,z+.017)),V((x,y,z+.017))-n*(r+.06),.02,.02,"M_Stahl")
def schalung(p,o,u,n,W,H,frei=(),b=1.25,h=2.5):
    """Exposed concrete: panel joints and tie holes on a wall face."""
    o,u,n=V(o),V(u),V(n); ff=p._f; p._f=1; ok=lambda a,c:not any(q[0]<a<q[1] and q[2]<c<q[3] for q in frei)
    kx=max(1,round(W/b)); kz=max(1,round(H/h)); b,h=W/kx,H/kz
    for i in range(1,kx):
        for j in range(kz):
            if ok(i*b,(j+.5)*h) and ok(i*b,j*h+.1) and ok(i*b,j*h+h-.1): p.fbox(o,u,Z,n,(i*b-.004,j*h,0),(i*b+.004,j*h+h,.0015),"M_Beton",0)
    for j in range(1,kz):
        for i in range(kx):
            if ok((i+.5)*b,j*h): p.fbox(o,u,Z,n,(i*b,j*h-.004,0),(i*b+b,j*h+.004,.0015),"M_Beton",0)
    for i in range(kx):
        for j in range(kz):
            for a in (.25,.75):
                for c in (.2,.8):
                    if ok((i+a)*b,(j+c)*h): q=o+u*((i+a)*b)+Z*((j+c)*h); p.cyl(q,q+n*.002,.024,12,"M_StahlDunkel")
    p._f=ff
def wandlampe(p,o,u,n):
    o=V(o); p.fbox(o,u,Z,n,(-.05,-.16,0),(.05,.16,.09),"M_StahlDunkel",.006); p.fbox(o,u,Z,n,(-.036,-.165,.015),(.036,-.158,.075),"M_LichtWeiss",0); p.fbox(o,u,Z,n,(-.036,.158,.015),(.036,.165,.075),"M_LichtWeiss",0)
def kamera(p,x,y,z): p.cyl((x,y,z),(x,y,z-.05),.075,20,"M_Weiss"); p.cyl((x,y,z-.05),(x,y,z-.10),.058,20,"M_GlasDunkel",.03)
def beweglich(name,c,pose,bahn):
    """Movable part, modelled around its own pivot. bahn(f) = pose for f=0..1."""
    p=part(name,c); p.pose=pose; BEWEGUNG[name]=bahn; return p
def gates(p,x,ys,z,ax=1):
    """Modern tripod turnstiles, passage along X between consecutive ys. Each rotor is its own part, local Z = turning axis."""
    A=V((0,1,-2**.5)).normalized(); R=Matrix((X,A.cross(X),A)).transposed()
    for i,y in enumerate(ys):
        p.fbox((x,y,z),X,Y,Z,(-.56,-.075,0),(.56,.075,.07),"M_Schwarz",.004); p.fbox((x,y,z),X,Y,Z,(-.60,-.10,.07),(.60,.10,.985),"M_Stahl",.022); p.fbox((x,y,z),X,Y,Z,(-.615,-.112,.985),(.615,.112,1.012),"M_GlasDunkel",.008)
        for g in (-1,1): p.box((x-.52,y+g*.1005-.002,z+.80),(x+.52,y+g*.1005+.002,z+.815),"M_LichtGruen"); p.box((x-.40,y+g*.101-.0015,z+.18),(x+.40,y+g*.101+.0015,z+.62),"M_StahlDunkel")
        p.fbox((x-.40,y,z+1.012),X,Y,Z,(-.11,-.075,0),(.11,.075,.012),"M_Schwarz",.004); p.cyl((x-.40,y,z+1.024),(x-.40,y,z+1.027),.052,28,"M_LichtGruen"); p.cyl((x-.40,y,z+1.027),(x-.40,y,z+1.029),.042,28,"M_GlasDunkel"); p.box((x+.22,y-.06,z+1.012),(x+.46,y+.06,z+1.016),"M_LichtWeiss")
        p.col_box((x-.61,y-.11,z),(x+.61,y+.11,z+1.03))
        if i==len(ys)-1: continue
        ps=p.M@Matrix.Translation((x,y+.135,z+.90))@R.to_4x4(); Ri=R.transposed(); q=beweglich(f"SM_{'Tal' if NAME[0]=='T' else 'Berg'}_Drehkreuz_{i+1}",ST,ps,lambda f,ps=ps:ps@Matrix.Rotation(f*2*pi/3,4,"Z"))
        q.cyl((0,0,-.055),(0,0,.03),.078,32,"M_StahlDunkel"); q.cyl((0,0,.03),(0,0,.045),.06,32,"M_Stahl",r2=.04)
        for d in (V((0,1,0)),V((1,0,-1)).normalized(),V((-1,0,-1)).normalized()):
            e=Ri@d; L_=(ys[i+1]-y)-.31; q.cyl(e*.05,e*L_,.0175,20,"M_Stahl"); q.cyl(e*L_,e*(L_+.012),.0175,20,"M_Stahl",r2=.009); q.cyl(e*.05,e*.10,.026,20,"M_StahlDunkel")
        for d in (V((0,1,0)),): p.fbox((x,y+.10,z+.90),X,Y,Z,(-.10,0,-.12),(.10,.035,.09),"M_StahlDunkel",.012)
def kiste(p,x,y,z,w,d,h,m):
    """Open storage crate with rim, handles and contents."""
    t=.012; p.fbox((x,y,z),X,Y,Z,(-w/2,-d/2,0),(w/2,d/2,t),m,.002)
    for a,b in (((-w/2,-d/2,0),(w/2,-d/2+t,h)),((-w/2,d/2-t,0),(w/2,d/2,h)),((-w/2,-d/2,0),(-w/2+t,d/2,h)),((w/2-t,-d/2,0),(w/2,d/2,h))): p.fbox((x,y,z),X,Y,Z,a,b,m,.002)
    for g in (-1,1): p.fbox((x,y+g*d/2,z),X,Y,Z,(-w/2-.008,-.012,h-.03),(w/2+.008,.012,h),m,.003); p.fbox((x,y+g*d/2,z),X,Y,Z,(-.06,-.014,h*.55),(.06,.014,h*.55+.03),"M_Schwarz",.003); [p.fbox((x+q*w/4,y+g*d/2,z),X,Y,Z,(-.006,-.007,0),(.006,.007,h-.03),m,.001) for q in (-1,1)]
    for _ in range(5): r=r0.uniform(.02,.045); a=V((x+r0.uniform(-w/2+.08,w/2-.08),y+r0.uniform(-d/2+.07,d/2-.07),z+h*.4)); p.cyl(a,a+V((r0.uniform(-.05,.05),r0.uniform(-.05,.05),h*r0.uniform(.35,.75))),r,12,r0.choice(("M_Stahl","M_Rot","M_Gummi","M_Orange")))
def karton(p,x,y,z,w,d,h):
    p.tone=r0.random(); p.fbox((x,y,z),X,Y,Z,(-w/2,-d/2,0),(w/2,d/2,h),"M_Karton",.004); p.box((x-w/2-.001,y-.025,z+h-.0005),(x+w/2+.001,y+.025,z+h+.001),"M_Spanplatte"); [p.box((x-.04+g*w*.0,y+g*d/2-.001,z+h*.35),(x+.07,y+g*d/2+.001,z+h*.7),"M_Weiss") for g in (-1,1)]; p.tone=.5
def kanister(p,x,y,z,m):
    p.fbox((x,y,z),X,Y,Z,(-.12,-.09,0),(.12,.09,.30),m,.025); p.cyl((x-.06,y,z+.30),(x-.06,y,z+.335),.028,16,"M_Schwarz"); p.tube([(x-.01,y,z+.295),(x-.0,y,z+.345),(x+.08,y,z+.345),(x+.10,y,z+.295)],.012,10,m); p.box((x-.08,y-.0915,z+.08),(x+.08,y-.09,z+.2),"M_Weiss")
def rad(p,x,y,z,R=.32,b=.21):
    """Lying tyre with rim."""
    pr=[(R*.60,0),(R*.93,0),(R,.03),(R,b-.03),(R*.93,b),(R*.60,b)]; p.revolve([(a,z+c) for a,c in pr],32,"M_Gummi",c=(x,y)); p.cyl((x,y,z+b*.35),(x,y,z+b*.6),R*.6,28,"M_Stahl"); p.cyl((x,y,z+b*.6),(x,y,z+b*.66),R*.2,20,"M_StahlDunkel")
def regal(p,o,ax,felder=2,b=1.8,t=.6,h=2.5):
    """Heavy-duty shelf: punched posts, bracing, beams, boards and goods. o = front left foot, back at +Y."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation(o)@Matrix.Rotation(ax,4,"Z"); W=felder*b
    for i in range(felder+1):
        x=i*b
        for y in (.03,t-.03):
            p.box((x-.03,y-.025,0),(x+.03,y+.025,h),"M_Verzinkt"); p.box((x-.055,y-.045,0),(x+.055,y+.045,.008),"M_Stahl"); f=y-.0258 if y<.1 else y+.0258
            for j in range(int(h/.10)): p.box((x-.009,f-.0006,.06+j*.1),(x+.009,f+.0006,.085+j*.1),"M_Schwarz")
        zz=[.12+.55*j for j in range(5)]
        for j,(a,c) in enumerate(zip(zz,zz[1:])): p.beam((x,.05 if j%2 else t-.05,a),(x,t-.05 if j%2 else .05,c),.022,.022,"M_Verzinkt")
    EB=[.12,.72,1.32,1.92]
    for i in range(felder):
        for l,z in enumerate(EB):
            for y in (.025,t-.025): p.box((i*b+.03,y-.022,z-.10),(i*b+b-.03,y+.022,z),"M_Orange"); [p.box((i*b+g,y-.027,z-.13),(i*b+g+.012,y+.027,z+.02),"M_Orange") for g in (.03,b-.042)]
            p.box((i*b+.035,.01,z),(i*b+b-.035,t-.01,z+.022),"M_Spanplatte"); zz=z+.022; art=(i*3+l*2)%5
            if art==0: [kiste(p,i*b+.36+q*.54,t/2,zz,.46,.42,.26,("M_WegBlau","M_StahlDunkel","M_Rot")[q%3]) for q in range(3)]
            elif art==1: x=i*b+.10; 
            if art==1:
                while x<i*b+b-.42: w=r0.uniform(.28,.46); karton(p,x+w/2,t/2+r0.uniform(-.03,.03),zz,w,r0.uniform(.34,.46),r0.uniform(.18,.40)); x+=w+r0.uniform(.02,.07)
            elif art==2: [kanister(p,i*b+.25+q*.30,t/2+r0.uniform(-.05,.05),zz,("M_Rot","M_WegBlau","M_Gelb")[(q+i)%3]) for q in range(5)]
            elif art==3: [rad(p,i*b+.45+q*.78,t/2+.0,zz+r*.215,.28) for q in range(2) for r in range(2)]
            elif art==4: karton(p,i*b+.38,t/2,zz,.5,.44,.30); karton(p,i*b+.36,t/2,zz+.30,.36,.34,.16); [p.cyl((i*b+.85+q*.2,t/2,zz),(i*b+.85+q*.2,t/2,zz+.24),.085,22,("M_Stahl","M_Weiss","M_Gelb")[q%3]) for q in range(4)]
    p.col_box((-.03,0,0),(W+.03,t,h)); p.M=M0
def counter(p,x0,x1,y0,y1,z,front,n=2):
    """Counter along X; front=+1/-1 is the public side in Y."""
    p.box((x0,y0,z),(x1,y1,z+1.05),"M_Lamellen"); p.box((x0-.06,y0-.06,z+1.05),(x1+.06,y1+.06,z+1.11),"M_Schwarz"); p.col_box((x0-.06,y0-.06,z),(x1+.06,y1+.06,z+1.11))
    for k in range(n): x=x0+(x1-x0)*(k+.5)/n; y=(y0+y1)/2; p.box((x-.28,y-.02,z+1.16),(x+.28,y+.02,z+1.5),"M_Schwarz"); p.box((x-.04,y-.04,z+1.11),(x+.04,y+.04,z+1.2),"M_StahlDunkel"); p.box((x+.4,y-.1,z+1.11),(x+.62,y+.12,z+1.18),"M_StahlDunkel")
def tech(p,F,ceil,n0=0):
    """Ropeway machinery without cabins: rail loop, bullwheel, tyre conveyors, drive. Opening towards -X, tracks at y=+-2.9."""
    z=F+4.15; g=2.9; W=13.
    path=[(x,-g) for x in range(1,14)]+[(W+g*sin(a),-g*cos(a)) for a in [pi*k/16 for k in range(1,16)]]+[(x,g) for x in range(13,0,-1)]
    for a,b in zip(path,path[1:]): p.beam((*a,z),(*b,z),.30,.14,"M_Verzinkt"); p.beam((*a,z+.34),(*b,z+.34),.16,.5,"M_Weiss")
    for i,(a,b) in enumerate(zip(path,path[1:])):
        a,b=V((*a,0)),V((*b,0)); L=(b-a).length; d=(b-a).normalized(); s=Z.cross(d); s=s if s.dot(V((W,0,0))-a if a.x>W else V((0,-a.y,0)))>0 else -s
        for k in range(max(1,int(L/.5))): c=a.lerp(b,(k+.5)/max(1,int(L/.5)))+s*.36; p.cyl(c+Z*(z+.12)-s*.06,c+Z*(z+.12)+s*.06,.2,12,"M_Schwarz"); p.cyl(c+Z*(z+.12)-s*.07,c+Z*(z+.12)+s*.07,.09,8,"M_Stahl")
    zc=z+.05; p.cyl((W,0,zc-.1),(W,0,zc+.1),.42,20,"M_StahlDunkel"); 
    p.ring(2.2,2.52,zc-.12,zc+.12,0,360,48,"M_Rot",col=False,c=(W,0))
    for k in range(8): c,s=cos(k*pi/4),sin(k*pi/4); p.beam((W+.4*c,.4*s,zc),(W+2.25*c,2.25*s,zc),.2,.16,"M_Rot")
    for x in (.5,4,8,12): 
        p.beam((x,-g-.4,ceil-.2),(x,g+.4,ceil-.2),.24,.32,"M_StahlDunkel")
        for s in (-1,1): p.beam((x,s*g,z+.55),(x,s*g,ceil-.3),.14,.14,"M_StahlDunkel")
    for x in (W-1.2,W+1.2): p.beam((x,-1.5,ceil-.2),(x,1.5,ceil-.2),.3,.36,"M_StahlDunkel")
    p.cyl((W,0,zc),(W,0,ceil-.1),.2,16,"M_Stahl"); p.box((8.6,-.6,z+.05),(11,.6,min(z+.95,ceil-.3)),"M_StahlDunkel"); p.cyl((7.4,0,z+.5),(8.6,0,z+.5),.38,18,"M_Rot"); p.beam((8,0,z+.8),(8,0,ceil-.1),.2,.2,"M_StahlDunkel"); p.beam((10.6,0,z+.8),(10.6,0,ceil-.1),.2,.2,"M_StahlDunkel")
def track_marks(p,F):
    """Yellow safety lines of the cabin lane on the platform."""
    for r_ in (1.75,4.05):
        for s in (-1,1): p.box((0,s*r_-.06,F),(13,s*r_+.06,F+.008),"M_Gelb")
        for k in range(24): a,b=-pi/2+pi*k/24,-pi/2+pi*(k+1)/24; q=lambda r,t:(13+r*cos(t),r*sin(t),F+.008); p.poly([q(r_-.06,a),q(r_+.06,a),q(r_+.06,b),q(r_-.06,b)],"M_Gelb",Z)
def terrain_part(name,c,h,xs,ys,holes,matf,M=None):
    """Ground mesh with exact rectangular cut-outs (x0,x1,y0,y1) so buildings can sit inside the slope."""
    p=part(name,c); p.M=M or Matrix(); xs=sorted({*xs,*[v for q in holes for v in q[:2]]}); ys=sorted({*ys,*[v for q in holes for v in q[2:]]}); I={}
    def vid(x,y):
        if (x,y) not in I: I[x,y]=p.verts([(x,y,h(x,y))])[0]
        return I[x,y]
    for a,b in zip(xs,xs[1:]):
        for d,e in zip(ys,ys[1:]):
            xm,ym=(a+b)/2,(d+e)/2
            if any(q[0]<xm<q[1] and q[2]<ym<q[3] for q in holes): continue
            p.face((vid(a,d),vid(b,d),vid(b,e),vid(a,e)),matf(xm,ym),Z,None,True)
    p.gelaende=True; return p
def span(a,b,s): n=max(1,round((b-a)/s)); return [a+(b-a)*k/n for k in range(n+1)]
# ---------------------------------------------------------------- routes, markings, figures, check
COL={"AUSGANG":"M_WegGruen","EINGANG":"M_WegBlau","EINSTIEG":"M_WegBlau","WARTEN":"M_WegBlau","PERSONAL":"M_WegOrange","FAHRZEUG":"M_WegOrange"}
def routes(R_,name,c,zones):
    m=part(name,c); placed=[]; NC=coll("NPC_WEGE_nur_Ansicht")
    for k,(t_,pts) in R_.items():
        acc=1.
        for p,q in zip(pts,pts[1:]):
            p,q=V(p),V(q); d=q-p; L=d.length
            if L<.05: continue
            d.normalize(); s=Z.cross(d).normalized(); steep=abs(d.z)>.13
            if L>.9 and not steep and t_!="FAHRZEUG":
                n=max(1,int(L/1.6)); nn=s.cross(d)*-1 if s.cross(d).z<0 else s.cross(d); nn=d.cross(s) if d.cross(s).z>0 else -d.cross(s)
                for j in range(n):
                    o=p+d*L*(j+.5)/n
                    if any((o-w).length<.9 for w in placed): continue
                    placed.append(o.copy()); o=o+nn*.012
                    for g in (-1,1): m.poly([o+d*.30,o+d*.12,o-d*.18+s*g*.24,o+s*g*.24],COL[t_],Z)
        cu=bpy.data.curves.new("NPC_"+k,"CURVE"); cu.dimensions="3D"; cu.bevel_depth=.05; sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1)
        for i_,q in enumerate(pts): sp.points[i_].co=(q[0],q[1],q[2]+.12,1)
        cu.materials.append(mats[COL[t_]]); o_=bpy.data.objects.new("NPC_"+k,cu); o_.hide_render=True; NC.objects.link(o_)
    ue=lambda q:[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)]
    json.dump({"hinweis":"Unreal-Koordinaten in cm, Punkte liegen auf dem Boden.","wege":{k:{"typ":t_,"addon":False,"punkte":[ue(q) for q in p]} for k,(t_,p) in R_.items()},"zonen":{k:{"typ":t_,"addon":False,"punkt":ue(q)} for k,(q,t_) in zones.items()},"ablauf":ABLAUF,"warteschlangen":SCHLANGEN,"tueren":TUEREN},open(f"{ROOT}/export/{NAME}_npc_wege.json","w"),indent=1)
used_fern=set()
def finish(cams,sun=(48,0,-35)):
    global OBJ
    parts[:]=[p for p in parts if p.f]
    for p in parts: p.ucx=list({tuple(sorted(tuple(round(c,3) for c in V(q)) for q in h)):h for h in p.ucx}.values())      # no doubled collision hulls
    for p in [p for p in parts if not getattr(p,"vorschau",0)]:                  # glass as separate parts: Nanite needs opaque meshes
        gi={i for i,m in enumerate(p.mats) if m in GLAS}
        if not gi or len(gi)==len(p.mats): continue
        q=Part(p.name+"_Glas",p.col,p.origin); q.kc=p.kc; q.pose=getattr(p,'pose',None); BEWEGUNG.update({q.name:BEWEGUNG[p.name]} if p.name in BEWEGUNG else {}); keep=[]; ge={}
        for i,(f,m) in enumerate(zip(p.f,p.m)):
            if m not in gi: keep.append(i); continue
            g=[]                                                                # curved panes keep shared vertices, so their reflections stay smooth
            for j in f:
                if not p.sm[i] or j not in ge:
                    if p.sm[i]: ge[j]=len(q.v)
                    g.append(len(q.v)); q.v.append(p.v[j]); q.l.append(p.l[j]); q.t.append(p.t[j])
                else: g.append(ge[j])
            q.f.append(g); q.m.append(q._mat(p.mats[m])); q.uv.append(p.uv[i]); q.sm.append(p.sm[i])
        p.f,p.m,p.uv,p.sm=[[z[i] for i in keep] for z in (p.f,p.m,p.uv,p.sm)]; ren={}; p.m=[ren.setdefault(m,len(ren)) for m in p.m]; p.mats=[p.mats[m] for m in ren]; used=sorted({j for f in p.f for j in f}); mp={j:i for i,j in enumerate(used)}; p.v,p.l,p.t=[[z[j] for j in used] for z in (p.v,p.l,p.t)]; p.f=[[mp[j] for j in f] for f in p.f]; parts.append(q)
    FE=coll("Fernmodelle",ST); global FERNOBJ; FERNOBJ={}
    for p in parts:                                                              # far model where the near one is clearly heavier
        nah=sum(len(f)-2 for f in p.f); fl=[z for z in p.fern if z[2] not in GLAS]; weit=sum(len(z[0])-2 for z in fl)
        if getattr(p,"vorschau",0) or nah<1500 or not fl or weit>.6*nah: continue
        q=Part(p.name+"_FERN",FE); 
        for w,l,m,g in fl: k=len(q.v); q.v+=[V(a) for a in w]; q.l+=l; q.t+=[.5]*len(w); q.f.append(list(range(k,k+len(w)))); q.m.append(q._mat(m)); q.uv.append(None); q.sm.append(False)
        o=q.build(mats,FE); o.hide_render=True; FERNOBJ[p.name]=(o,nah,weit); used_fern.update(q.mats)
    for p in parts:
        if getattr(p,"vorschau",0):
            o_=p.build(mats,p.kc)
            for i,d in enumerate(globals().get("KOPIEN",{}).get(p.name,[])): c_=o_.copy(); c_.name=f"{p.name}_{i+1}"; c_.location=o_.location+V(d); [k_.objects.link(c_) for k_ in o_.users_collection]
    parts[:]=[p for p in parts if not getattr(p,"vorschau",0)]
    OBJ=[p.build(mats,p.kc) for p in parts]; PO=build_plants()
    for o in OBJ:
        if "Wegmarkierung" in o.name: o.hide_render=True
    UQ=lambda M_:[*[round(c,2) for c in (M_.translation.x*100,-M_.translation.y*100,M_.translation.z*100)],*(lambda q:[round(c,6) for c in (-q.x,q.y,-q.z,q.w)])(M_.to_quaternion())]      # Unreal: x,y,z in cm, quaternion x,y,z,w
    for o,p in zip(OBJ,parts):
        if getattr(p,"pose",None): p.welt=[p.pose@v for v in p.v]; o.matrix_world=p.pose
    used={m for p in parts+[PROTO[n] for n in PO] for m in p.mats}|used_fern|{"M_Verzinkt","M_Gummi","M_Stahl","M_StahlDunkel","M_Paneel3"}
    json.dump({"material":{k:STOFF[k] for k in STOFF if k in used},"teile":{o.name:{"paket":p.col.name.split("_",1)[1],"ort":(UQ(p.pose)[:3] if getattr(p,"pose",None) else [round(o.location.x*100,2),round(-o.location.y*100,2),round(o.location.z*100,2)]),"kollision":len(p.ucx),"fern":p.name in FERNOBJ,"dreiecke":[sum(len(f)-2 for f in p.f),FERNOBJ[p.name][2] if p.name in FERNOBJ else None],"rot":UQ(p.pose)[3:] if getattr(p,"pose",None) else None,"bewegung":[UQ(BEWEGUNG[p.name](i/24)) for i in range(25)] if p.name in BEWEGUNG else None,"gelaende":bool(getattr(p,"gelaende",0)),
      "min":[round(min(v[a] for v in getattr(p,'welt',p.v)),3) for a in range(3)],"max":[round(max(v[a] for v in getattr(p,'welt',p.v)),3) for a in range(3)]} for o,p in zip(OBJ,parts)},"leuchten":[[round(q.x*100,1),round(-q.y*100,1),round(q.z*100,1),L_*100,ax] for q,L_,ax in LEUCHTEN],"gondeln":GONDELN,"garagierung":GARAGIERUNG,"ansatzpunkte":ansatzpunkte() if NAME=="Gondel" else None,"aufbau":[dict(name=a["name"],mesh=a["mesh"],lage=UQ(a["M"]),eltern=a["eltern"],bewegung=[UQ(a["bahn"](i/24)) for i in range(25)] if a["bahn"] else None) for a in globals().get("AUFBAU",[])],"instanzen":{n:[[round(x*100,1),round(-y*100,1),round(z*100,1),round(-math.degrees(w),1),round(k,3),[round(nm.x,4),round(-nm.y,4),round(nm.z,4)] if nm else None] for x,y,z,w,k,nm in INST[n]] for n in PO}},open(f"{ROOT}/export/{NAME}_station.json","w"),indent=1)
    su=bpy.data.lights.new("Sonne","SUN"); su.energy=LOOK["sonne"]; su.angle=LOOK["weich"]; su.color=LOOK["farbe"]; so=bpy.data.objects.new("Sonne",su); so.rotation_euler=[radians(a) for a in sun]; PREV.objects.link(so)
    w=bpy.data.worlds.new("Himmel"); sc.world=w; w.use_nodes=True; T=w.node_tree; bg=next(x for x in T.nodes if x.type=="BACKGROUND"); L=T.links.new; N_=T.nodes.new
    tc=N_("ShaderNodeTexCoord"); sx=N_("ShaderNodeSeparateXYZ"); gd=N_("ShaderNodeValToRGB"); mp=N_("ShaderNodeMapping"); ns=N_("ShaderNodeTexNoise"); cr=N_("ShaderNodeValToRGB"); mx=N_("ShaderNodeMixRGB")
    dv=N_("ShaderNodeVectorMath"); dv.operation="DIVIDE"; ad=N_("ShaderNodeMath"); ad.inputs[1].default_value=.16; cb=N_("ShaderNodeCombineXYZ")          # clouds on a flat layer: natural perspective towards the horizon
    L(tc.outputs["Generated"],sx.inputs[0]); L(sx.outputs[2],gd.inputs[0]); L(sx.outputs[2],ad.inputs[0]); [L(ad.outputs[0],cb.inputs[k]) for k in range(3)]; L(tc.outputs["Generated"],dv.inputs[0]); L(cb.outputs[0],dv.inputs[1]); L(dv.outputs[0],mp.inputs[0]); mp.inputs["Location"].default_value=LOOK["wolken"]; L(mp.outputs[0],ns.inputs["Vector"]); ns.inputs["Scale"].default_value=.75; ns.inputs["Detail"].default_value=12; ns.inputs["Roughness"].default_value=.58; L(ns.outputs[0],cr.inputs[0]); L(cr.outputs[0],mx.inputs[0]); L(gd.outputs[0],mx.inputs[1]); mx.inputs[2].default_value=(1.02,1.0,.97,1); L(mx.outputs[0],bg.inputs[0])
    e=gd.color_ramp.elements; e[0].color=(*LOOK["horizont"],1); e[1].color=(*LOOK["zenit"],1); e[1].position=.30; cr.color_ramp.elements[0].position=LOOK["w0"]; cr.color_ramp.elements[1].position=LOOK["w0"]+.24; bg.inputs[1].default_value=LOOK["himmel"]
    for n,loc,look,lens,*sh in cams:
        c=bpy.data.cameras.new(n); c.lens=lens; c["format"]=sh[0] if sh else 16/9; c.shift_x,c.shift_y=(sh[1:3] if len(sh)>1 else (0,0)); c.clip_end=8000; o=bpy.data.objects.new("Cam_"+n,c); o.location=loc; o.rotation_euler=(V(look)-V(loc)).to_track_quat("-Z","Y").to_euler(); PREV.objects.link(o)
    sc.camera=bpy.data.objects["Cam_"+cams[0][0]]; sc.view_settings.exposure=LOOK["belichtung"]; sc["dunst"]=LOOK["dunst"]; sc.view_settings.look=LOOK["kontrast"]
    bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=f"{ROOT}/{NAME}.blend",relative_remap=True)
    for p in parts: print("  ",p.name,sum(len(f)-2 for f in p.f),"Dreiecke, fern",FERNOBJ.get(p.name,(0,0,"-"))[2],"Kollision",len(p.ucx))
def export():
    for o,p in zip(OBJ,parts):
        if getattr(p,'pose',None): o.matrix_world=Matrix()                                             # mesh leaves in its own frame around the origin, pose comes from the JSON
    bpy.context.view_layer.update()
    for c in PKG:
        f_=f"{ROOT}/export/{NAME}_{c.name.split('_',1)[1]}.fbx"
        if os.path.exists(f_): os.remove(f_)                                 # own output of an earlier run
        if not any(o.type=="MESH" and not o.name.startswith("Inst_") for o in c.all_objects): continue
        bpy.ops.object.select_all(action="DESELECT")
        for o in c.all_objects:
            if not o.name.startswith("Inst_"): o.hide_set(False); o.select_set(True)
        bpy.ops.export_scene.fbx(filepath=f"{ROOT}/export/{NAME}_{c.name.split('_',1)[1]}.fbx",use_selection=True,object_types={"MESH"},mesh_smooth_type="FACE",colors_type="LINEAR",prioritize_active_color=True,add_leaf_bones=False,bake_anim=False,path_mode="RELATIVE",bake_space_transform=True)
