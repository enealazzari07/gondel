# Tower kit: mast, tilting sheave battery, tilting sheave rocker, curved multi-leg tower. Rope direction X, meshes are made for the track at y=-g (inner side +Y).
# q=+1: rope lies on top of the sheaves (support). q=-1: rope runs below the sheaves (hold-down).
PIN,RS,PB=.72,.215,.477                                                         # rope to battery pin, sheave radius, battery pin to sheave centre
AUFBAU=[]
def rolle(p,x,y,z):
    SG="M_Verzinkt"; ff=p._f; pr=[(.150,-.050),(RS+.004,-.050),(RS+.004,-.036),(RS-.012,-.018),(RS-.012,.018),(RS+.004,.036),(RS+.004,.050),(.150,.050)]; n=32
    p._f=1
    for (a,b),(c,d) in zip(pr,pr[1:]):                                          # grooved rubber tyre
        for k in range(n):
            t0,t1=2*pi*k/n,2*pi*(k+1)/n; f=lambda r,w,t:(x+r*cos(t),y+w,z+r*sin(t)); m=(t0+t1)/2; e=V((0,b,0)).lerp(V((0,d,0)),.5); nn=V((cos(m)*(d-b),-(c-a),sin(m)*(d-b)))
            p.poly([f(a,b,t0),f(a,b,t1),f(c,d,t1),f(c,d,t0)],"M_Gummi",nn)
    p._f=ff; fern(p,lambda:p.cyl((x,y-.05,z),(x,y+.05,z),RS,14,"M_Gummi"))
    p.cyl((x,y-.040,z),(x,y+.040,z),.152,28,SG); p.cyl((x,y-.062,z),(x,y+.062,z),.060,20,"M_StahlDunkel"); p._f=1; p.cyl((x,y-.112,z),(x,y+.112,z),.024,12,"M_Stahl")
    for k in range(6): t=k*pi/3; c=(x+.105*cos(t),z+.105*sin(t)); p.cyl((c[0],y-.046,c[1]),(c[0],y+.046,c[1]),.011,6,"M_StahlDunkel")
    p._f=ff
def platte(p,P,y,t,q,m="M_Verzinkt"):
    P=[(a,b*q) for a,b in P]; P=P if q>0 else P[::-1]; p.slab([(a,y-t/2,b) for a,b in P],(0,t,0),m)
def wippe(p,q=1):
    """Rocker with four sheaves; origin = its pin, tilts around Y."""
    SG="M_Verzinkt"
    for x in (-.75,-.25,.25,.75): rolle(p,x,0,.30*q)
    for xa in (-.5,.5):
        for d in (-.10,.10): platte(p,[(xa-.30,.35),(xa-.30,.25),(xa-.08,.11),(xa+.08,.11),(xa+.30,.25),(xa+.30,.35),(xa+.18,.35),(xa+.07,.23),(xa-.07,.23),(xa-.18,.35)],d,.016,q)
        p.cyl((xa,-.155,.17*q),(xa,.155,.17*q),.035,16,"M_Stahl")
    for d in (-.135,.135): platte(p,[(-.58,.24),(-.58,.11),(-.12,-.07),(.12,-.07),(.58,.11),(.58,.24),(.42,.24),(.10,.09),(-.10,.09),(-.42,.24)],d,.02,q)
    for x in (-1,1): p.fbox((x*.98,0,.30*q),X,Y,Z,(-.012,-.05,-.03),(.012,.05,.03),SG,.003); [platte(p,[(x*.64,.24),(x*.64,.19),(x*1.0,.27),(x*1.0,.33)] if x>0 else [(-1.0,.33),(-1.0,.27),(-.64,.19),(-.64,.24)],d,.012,q) for d in (-.06,.06)]        # rope catchers
    p.cyl((0,-.155,0),(0,.155,0),.045,18,"M_Stahl")
def steg(p,x0,x1,ya,yb,z):
    """Service walkway with grating and railing on the inner side."""
    SG="M_Verzinkt"; ff=p._f; p._f=1; n=int((x1-x0)/.09); [p.box((x0+i*.09,ya,z-.025),(x0+i*.09+.006,yb,z),SG) for i in range(n+1)]; [p.box((x0,c-.004,z-.03),(x1,c+.004,z+.002),SG) for c in (ya+(yb-ya)/3,ya+(yb-ya)*2/3)]; p._f=ff
    fern(p,lambda:p.box((x0,ya,z-.02),(x1,yb,z),SG))
    for c in (ya,yb): p.box((x0-.03,c-.025,z-.12),(x1+.03,c+.025,z+.004),SG)
    p.rail([(x0,ya,z),(x0,yb,z),(x1,yb,z),(x1,ya,z)],1.05,SG,1.1,2,False); p.col_box((x0,ya,z-.1),(x1,yb,z))
def batterie(p,q=1):
    """Main beam with walkway; origin = pin on the mast, tilts around Y. Carries two rockers at x=+-1."""
    SG="M_Verzinkt"
    for d in (-.178,.178): platte(p,[(-1.12,.255),(-1.12,.10),(-.28,-.14),(.28,-.14),(1.12,.10),(1.12,.255),(.88,.255),(.22,.12),(-.22,.12),(-.88,.255)],d,.024,q)
    for x in (-.55,.55): p.box((x-.05,-.168,-.02),(x+.05,.168,.02),SG)
    p.cyl((0,-.196,0),(0,.196,0),.085,24,SG); [p.cyl((x,-.198,.177*q),(x,.198,.177*q),.060,20,SG) for x in (-1,1)]
    zs=-.05 if q>0 else -1.32; ya,yb=.62,1.20
    for x in (-.80,.80):
        zo=.02*q; p.beam((x,.17,.17*q if q<0 else .10),(x,.66,.17*q if q<0 else zs-.07),.07,.07,SG)
        if q<0: p.beam((x,.66,-.13),(x,.66,zs-.10),.07,.07,SG)
        p.beam((x,.62,zs-.07),(x,yb,zs-.07),.07,.07,SG)
    steg(p,-2.0,2.0,ya,yb,zs); p.fbox((-.35,.40 if q<0 else .30,0),X,Y,Z,(-.10,-.05,-.14),(.10,.05,.14),"M_Paneel3",.01) if q<0 else None
def rohr(p,a,b,ra,rb,teile=1,m="M_Verzinkt"):
    """Mast tube between two points with bolted flanges."""
    a,b=V(a),V(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); ff=p._f
    for i in range(teile):
        s,e=i/teile,(i+1)/teile; R=lambda f:ra+(rb-ra)*f; p.cyl(a.lerp(b,s),a.lerp(b,e),R(s),48,m,R(e))
        if i:
            c=a.lerp(b,s); p.cyl(c-d*.03,c+d*.03,R(s)+.075,48,m); p._f=1
            for k in range(24): t=2*pi*k/24; q=c+(u*cos(t)+v*sin(t))*(R(s)+.042); p.cyl(q-d*.05,q+d*.05,.016,6,m)
            p._f=ff
def fuss(p,x,h0,d,r):
    """Concrete foundation with base plate and anchor bolts."""
    p.box((x-1.15,-1.15,h0-1.6),(x+1.15,1.15,h0+.18),"M_Sichtbeton"); p.cyl((x,0,h0+.18),(x,0,h0+.23),r+.26,48,"M_Verzinkt"); ff=p._f; p._f=1
    for k in range(20): t=2*pi*k/20; c=(x+(r+.16)*cos(t),(r+.16)*sin(t)); p.cyl((*c,h0+.23),(*c,h0+.275),.030,6,"M_Verzinkt"); p.cyl((*c,h0+.275),(*c,h0+.33),.016,8,"M_Verzinkt")
    for k in range(10): t=2*pi*(k+.5)/10; e=V((cos(t),sin(t),0)); o=V((x,0,h0+.23)); p.slab([o+e*(r-.02),o+e*(r+.20),o+e*(r-.02)+Z*.42],e.cross(Z)*.018,"M_Verzinkt")
    p._f=ff; p.col_box((x-1.15,-1.15,h0-1.6),(x+1.15,1.15,h0+.18))
def leiter(p,x,z0,z1,r):
    SG="M_Verzinkt"; xl=x-r-.20
    for y in (-.21,.21): p.beam((xl,y,z0+.4),(xl,y,z1),.045,.028,SG)
    ff=p._f; p._f=1; [p.cyl((xl,-.21,z0+.55+i*.28),(xl,.21,z0+.55+i*.28),.013,10,SG) for i in range(int((z1-z0-.6)/.28))]; p._f=ff; p.box((xl-.012,-.018,z0+.4),(xl+.012,.018,z1),"M_Stahl")
    for i in range(int((z1-z0)/2.)): z=z0+1.+i*2.; [p.box((xl,y-.018,z),(x-r+.10,y+.018,z+.04),SG) for y in (-.21,.21)]
def joch(p,x,zo,g):
    """Tapered box beam across both ropes, top at zo."""
    SG="M_Verzinkt"
    for a in (-.20,.20): p.slab([(x+a-.012,-g-.25,zo-.24),(x+a-.012,-.5,zo-.62),(x+a-.012,.5,zo-.62),(x+a-.012,g+.25,zo-.24),(x+a-.012,g+.25,zo-.02),(x+a-.012,-g-.25,zo-.02)],(.024,0,0),SG)
    p.box((x-.25,-g-.25,zo-.022),(x+.25,g+.25,zo),SG); [p.slab([(x-.23,s*.5,zo-.62),(x+.23,s*.5,zo-.62),(x+.23,s*(g+.25),zo-.24),(x-.23,s*(g+.25),zo-.24)],(0,0,-.02),SG) for s in (-1,1)]; p.box((x-.23,-.5,zo-.64),(x+.23,.5,zo-.62),SG); [p.box((x-.2,s*(g+.25)-.012,zo-.24),(x+.2,s*(g+.25)+.012,zo),SG) for s in (-1,1)]
def mast(p,boden,kopf,q=1,g=2.9):
    """Clean tubular mast, rope height = kopf. The batteries hang on the two pins at kopf-+PIN."""
    SG="M_Verzinkt"; zo=kopf-1.08; H=zo-.62; L=H-boden; ra=.40+min(.16,L*.012); fuss(p,0,boden,0,ra); rohr(p,(0,0,boden+.23),(0,0,H),ra,.36,max(1,round(L/6.)))
    p.cyl((0,0,H-.05),(0,0,H),.56,48,SG); ff=p._f; p._f=1
    for k in range(20): t=2*pi*k/20; p.cyl((.48*cos(t),.48*sin(t),H-.09),(.48*cos(t),.48*sin(t),H-.05),.018,6,SG)
    p._f=ff; joch(p,0,zo,g); leiter(p,0,boden,zo+.9,ra)
    for s in (-1,1):
        y=s*g
        if q>0:
            for d in (-.225,.225): p.slab([(-.24,y+d-.012,zo),(.24,y+d-.012,zo),(.11,y+d-.012,kopf-PIN+.09),(-.11,y+d-.012,kopf-PIN+.09)],(0,.024,0),SG)
            p.cyl((0,y-.245,kopf-PIN),(0,y+.245,kopf-PIN),.055,24,"M_Stahl")
        else:
            yi=y-s*.48; p.box((-.13,yi-.07,zo),(.13,yi+.07,kopf+PIN+.14),SG); [p.slab([(x,yi-s*.07,zo),(x,yi-s*.30,zo),(x,yi-s*.07,zo+.40)],(.02,0,0),SG) for x in (-.12,.10)]
            for d in (-.225,.225): p.box((-.11,min(yi,y+s*d-.012) if 0 else y+d-.012,kopf+PIN-.10),(.11,y+d+.012,kopf+PIN+.14),SG)
            p.box((-.11,min(yi,y+s*.237),kopf+PIN+.115),(.11,max(yi,y+s*.237),kopf+PIN+.14),SG); p.cyl((0,y-.245,kopf+PIN),(0,y+.245,kopf+PIN),.055,24,"M_Stahl")
    p.rail([(-.24,-1.1,zo),(-.24,1.1,zo)],1.0,SG,1.1,2,False); p.rail([(.24,-1.1,zo),(.24,1.1,zo)],1.0,SG,1.1,2,False)
    p.col_box((-ra,-ra,boden),(ra,ra,H)); p.col_box((-.25,-g-.25,zo-.5),(.25,g+.25,zo))
def bogen(p,boden,kopf,q=1,winkel=24.,R=34.,g=2.9):
    """Curved tower on three legs, the rope turns by `winkel` degrees. q=+1 downwards over the edge, q=-1 upwards."""
    SG="M_Verzinkt"; w=radians(winkel); n=round(R*w/2.05); ort=lambda t,h=0.:Matrix.Translation((0,0,kopf))@Matrix.Translation((R*sin(t),0,q*(R*cos(t)-R)))@Matrix.Rotation(q*t,4,"Y")@Matrix.Translation((0,0,h)); M0=p.M.copy(); T=[-w/2+w*(i+.5)/n for i in range(n)]
    for s in (-1,1):
        for t in T: p.M=M0@ort(t,-.543*q)@Matrix.Translation((0,s*g,0)); wippe(p,q)
        p.M=M0; K=[-w/2-.012+(w+.024)*i/36 for i in range(37)]
        for d in (-.215,.215): zug(p,[ort(t,-.62*q)@V((0,s*g+d,0)) for t in K],eck(.030,.13,.004),Y,SG)       # twin girders follow the curve
        for t in [a for a in T]: c=ort(t,-.543*q); p.cyl(c@V((0,s*g-.245,0)),c@V((0,s*g+.245,0)),.05,18,"M_Stahl")
        ya,yb=s*(g-.62),s*(g-1.20); zs=-.80 if q>0 else -.62; ff=p._f
        for y in (ya,yb): zug(p,[ort(t,zs-.06)@V((0,y,0)) for t in K],eck(.022,.06,.003),Y,SG)
        p._f=1; m=int(R*w/.09)
        for i in range(m): c=ort(-w/2+w*(i+.5)/m,zs); p.beam(c@V((0,ya,-.012)),c@V((0,yb,-.012)),.006,.024,SG)
        p._f=ff; fern(p,lambda:[p.beam(ort(a,zs-.01)@V((0,(ya+yb)/2,0)),ort(b,zs-.01)@V((0,(ya+yb)/2,0)),.56,.02,SG) for a,b in zip(K[::4],K[4::4])])
        for h_ in (.52,1.05): p.tube([ort(t,zs+h_)@V((0,yb,0)) for t in K],.019,10,SG)
        for i in range(n+1):
            t=-w/2+w*i/n; c=ort(t,zs); p.beam(c@V((0,yb,0)),c@V((0,yb,1.05)),.035,.035,SG); p.beam(c@V((0,s*(g-.20),-.62*q-zs if q>0 else .62-zs)),c@V((0,ya,-.62*q-zs if q>0 else .62-zs)),.05,.06,SG); p.beam(c@V((0,ya,-.62*q-zs if q>0 else .62-zs)),c@V((0,ya,-.06)),.05,.05,SG)
    for t in (-w*.40,0.,w*.40):                                                 # legs stand at right angles to the rope
        if q>0: c=ort(t,-.76); p.M=M0@c; joch(p,0,0,g); a=c@V((0,0,-.62))
        else:
            c=ort(t,1.38); p.M=M0@c; joch(p,0,0,g); a=c@V((0,0,-.62)); p.M=M0
            for s in (-1,1): [p.beam(c@V((x,s*g+d,-.42)),c@V((x,s*g+d,-.72)),.03,.10,SG) for x in (-.15,.15) for d in (-.215,.215)]
        p.M=M0; d=((M0@ort(t)).to_3x3()@V((0,0,-1))); d=M0.to_3x3().inverted()@d; L=(a.z-boden-.23)/-d.z; b=a+d*L; fuss(p,b.x,boden,0,.50); rohr(p,b,a,.50,.40,max(1,round(L/5.)))
        p.col_pts([a+V((x,y,0)) for x in (-.4,.4) for y in (-.4,.4)]+[b+V((x,y,0)) for x in (-.5,.5) for y in (-.5,.5)])
    p.M=M0
BAUTEIL={"SM_Stuetze_Batterie_Trag":lambda p:batterie(p,1),"SM_Stuetze_Batterie_Nieder":lambda p:batterie(p,-1),"SM_Stuetze_Wippe_Trag":lambda p:wippe(p,1),"SM_Stuetze_Wippe_Nieder":lambda p:wippe(p,-1)}
def setze(name,mesh,M,eltern=None,bahn=None):
    """Places a shared kit part: preview in Blender, actor in Unreal."""
    AUFBAU.append(dict(name=name,mesh=mesh,M=M.copy(),eltern=eltern,bahn=bahn)); p=part("Vorschau_"+name,PREV); p.vorschau=1; p.kc=PREV; p.M=M; BAUTEIL[mesh](p); p.M=Matrix()
def rollen(name,M,kopf,s1,s2,q=1,g=2.9):
    """Two batteries with two rockers each, set to the rope slopes s1 (before) and s2 (behind the mast)."""
    art="Trag" if q>0 else "Nieder"; a=(s1+s2)/2; n=s1-s2
    for s in (-1,1):
        F_=Matrix.Rotation(pi if s>0 else 0.,4,"Z"); B0=lambda w,s=s:M@Matrix.Translation((0,s*g,kopf-PIN*q))@Matrix.Rotation(-math.atan(a)-w,4,"Y"); e=f"{name}_Rollenbatterie_{1 if s<0 else 2}"
        setze(e,"SM_Stuetze_Batterie_"+art,B0(0.)@F_,None,lambda f,B0=B0,F_=F_:B0(radians(20)*sin(2*pi*f))@F_)
        for i,x in enumerate((-1,1)): setze(f"{e}_Wippe_{i+1}","SM_Stuetze_Wippe_"+art,B0(0.)@Matrix.Translation((x,0,.177*q))@Matrix.Rotation(-(math.atan(a-n/4*x)-math.atan(a)),4,"Y")@F_,e)
def kopfhoehe(z,s1,s2): return z-(s1-s2)*.164                                # rope apex to mast head, so that every sheave touches the rope
