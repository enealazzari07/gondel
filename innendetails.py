# Interior close-up details. Everything in NAHTEILE is its own package (PKG_Innendetail), split into zones of about ten metres:
# Unreal shows a zone only when the player is near. Executed by moderne_stationen.py before the station file.
NAHTEILE=[]
def zone(name): p=part(f"SM_{KURZ}_Nah_{name}",ND); NAHTEILE.append(p); return p
rd=random.Random(77)
def an(p,x,y,z,yaw=0.):
    """Moves the frame of p, returns the old one."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,"Z"); return M0
# ---------------------------------------------------------------- building services, always visible
def luftrohr(p,a,b,z,decke,r=.20):
    """Spiral duct with seams, couplings, hangers and slot outlets."""
    a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); L=(b-a).length; s=Z.cross(d); fern(p,lambda:p.cyl(a,b,r,10,"M_Verzinkt")); ff=p._f; p._f=1; pr=[(0,0),(r-.02,0),(r,.02)]; k=int(L/.30)
    for i in range(1,k): t=L*i/k; w=.006 if i%5 else .014; g=.0035 if i%5 else .010; pr+=[(r,t-w),(r+g,t-w*.5),(r+g,t+w*.5),(r,t+w)]
    dreher(p,a,s,Z,d,pr+[(r,L-.02),(r-.02,L),(0,L)],"M_Verzinkt",28); n=max(2,round(L/2.4))
    for i in range(n):
        q=a+d*L*(i+.5)/n; torus(p,q,s,Z,r+.008,.008,"M_StahlDunkel",28,6); [p.cyl(q+s*g*(r+.01),V((*(q+s*g*(r+.01))[:2],decke)),.005,8,"M_Stahl") for g in (-1,1)]
        if i<n-1:
            m=q+d*L*.5/n; e=(s*.0-Z).normalized(); p.fbox(m+e*(r-.02),d,s,e,(-.30,-.055,0),(.30,.055,.045),"M_Alublech",.004); p.fbox(m+e*(r+.0255),d,s,e,(-.28,-.038,0),(.28,.038,.001),"M_Schwarz",0); [p.fbox(m+e*(r+.024),d,s,e,(-.28+j*.07,-.038,0),(-.274+j*.07,.038,.006),"M_Alublech",0) for j in range(1,8)]
    p._f=ff
def kabelbahn(p,a,b,z,decke,w=.22):
    """Ladder tray with cables."""
    a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); L=(b-a).length; s=Z.cross(d); fern(p,lambda:p.fbox(a,d,s,Z,(0,-w/2,0),(L,w/2,.05),"M_Verzinkt",0)); ff=p._f; p._f=1
    for g in (-1,1): p.fbox(a,d,s,Z,(0,g*w/2-.0015,0),(L,g*w/2+.0015,.055),"M_Verzinkt",0)
    [p.fbox(a,d,s,Z,(i*.30+.1,-w/2,.003),(i*.30+.125,w/2,.012),"M_Verzinkt",0) for i in range(int((L-.2)/.30))]
    for j,(o,r,m) in enumerate(((-.075,.013,"M_Schwarz"),(-.045,.010,"M_Schwarz"),(-.018,.012,"M_StahlDunkel"),(.012,.009,"M_Orange"),(.038,.011,"M_Schwarz"),(.070,.014,"M_StahlDunkel"))):
        k=int(L/.7); p.tube([a+d*(L*i/k)+s*(o+rd.uniform(-.005,.005))+Z*(.012+r) for i in range(k+1)],r,7,m)
    for i in range(max(2,round(L/2.))): q=a+d*L*(i+.5)/max(2,round(L/2.)); p.fbox(q,d,s,Z,(-.015,-w/2-.04,-.022),(.015,w/2+.04,0),"M_Verzinkt",.002); [p.cyl(q+s*g*(w/2+.025),V((*(q+s*g*(w/2+.025))[:2],decke)),.005,8,"M_Stahl") for g in (-1,1)]
    p._f=ff
def uhr(p,c,n,r=.32,h=10,m=9,decke=None):
    """Plain analogue clock, twelve bars and two hands."""
    c,n=V(c),V(n).normalized(); 
    for b in ((n,-n) if decke else (n,)):
        u=Z.cross(b); dreher(p,c,u,Z,b,[(r,0),(r,.045),(r-.006,.052),(r-.016,.052),(r-.018,.044),(0,.044)],"M_Alublech",56); dreher(p,c,u,Z,b,[(r-.018,.0445),(0,.0445)],"M_Weiss",56)
        for i in range(60):
            t=pi*i/30; e=u*sin(t)+Z*cos(t); g=i%5==0; p.fbox(c+b*.0447,b.cross(e),e,b,(-(.010 if g else .003),r*(.72 if g else .84),0),((.010 if g else .003),r*.90,.0006),"M_Schwarz",0)
        for t,l,w in ((2*pi*(h+m/60)/12,.55,.016),(2*pi*m/60,.82,.011)): e=u*sin(t)+Z*cos(t); p.fbox(c+b*.047,b.cross(e),e,b,(-w,-.06,0),(w,r*l,.002),"M_Schwarz",0)
        t=2.4; e=u*sin(t)+Z*cos(t); p.fbox(c+b*.050,b.cross(e),e,b,(-.003,-.07,0),(.003,r*.70,.0012),"M_Rot",0); p.cyl(c+b*.050,c+b*.0525,.016,20,"M_Rot")
    if decke: p.cyl(c+Z*r,V((*c[:2],decke)),.014,14,"M_Stahl")
def schliessfaecher(p,o,u,n,k=6,z_=4,b=.38,h=.44,t=.50):
    """Lockers: dark body, coloured doors with vents, lock with status light."""
    o,u,n=V(o),V(u),V(n); W,H=k*b,z_*h+.12; fern(p,lambda:p.fbox(o,u,Z,n,(0,0,0),(W,H,t),"M_Paneel4",0)); ff=p._f; p._f=1; p.fbox(o,u,Z,n,(.02,0,.03),(W-.02,.08,t-.04),"M_Schwarz",0); p.fbox(o,u,Z,n,(0,.08,0),(W,H+.02,t-.02),"M_Paneel4",.004)
    for i in range(k):
        for j in range(z_):
            q=o+u*(i*b)+Z*(.10+j*h)+n*(t-.02); zu_=(i*5+j*3)%7<3; p.fbox(q,u,Z,n,(.006,.006,0),(b-.006,h-.006,.020),"M_Holz" if (i+j*2)%5==0 else "M_Weiss",.003); [p.fbox(q,u,Z,n,(b*.3,h-.06-c*.014,.020),(b*.7,h-.055-c*.014,.0205),"M_Schwarz",0) for c in range(3)]
            p.fbox(q,u,Z,n,(b-.075,h*.42,.020),(b-.030,h*.66,.034),"M_StahlDunkel",.004); p.cyl(q+u*(b-.052)+Z*h*.50+n*.034,q+u*(b-.052)+Z*h*.50+n*.042,.012,18,"M_Stahl"); p.cyl(q+u*(b-.052)+Z*h*.61+n*.034,q+u*(b-.052)+Z*h*.61+n*.0345,.004,10,"M_TasterRotAn" if zu_ else "M_TasterGruenAn")
    p._f=ff; p.col_pts([o+u*x+Z*y+n*c for x in (0,W) for y in (0,H) for c in (0,t)])
# ---------------------------------------------------------------- close-up goods
def tasse(p,x,y,z,kaffee=True,unter=True):
    o=V((x,y,z)); dz=.007 if unter else 0
    if unter: dreher(p,o,X,Y,Z,[(.030,0),(.052,.002),(.074,.011),(.073,.013),(.050,.0055),(0,.005)],"M_Weiss",28)
    q=o+Z*dz; dreher(p,q,X,Y,Z,[(.022,0),(.030,.010),(.038,.032),(.041,.058),(.0385,.058),(.035,.032),(.026,.012),(0,.010)],"M_Weiss",28); a=rd.uniform(0,6.28); e=V((cos(a),sin(a),0)); p.tube(weich([q+e*.036+Z*.048,q+e*.062+Z*.048,q+e*.058+Z*.018,q+e*.033+Z*.020],.014),.0042,8,"M_Weiss")
    if kaffee: dreher(p,q,X,Y,Z,[(.0365,.046),(0,.046)],"M_Bitumen",24)
    if unter: f=V((-sin(a),cos(a),0)); p.fbox(o+f*.056+Z*.013,e,f,Z,(-.055,-.004,0),(.04,.004,.002),"M_Stahl",.0008)
def becher(p,x,y,z,m="M_Karton"): o=V((x,y,z)); dreher(p,o,X,Y,Z,[(.028,0),(.030,.002),(.039,.105),(0,.105)],m,24); dreher(p,o,X,Y,Z,[(.0415,.103),(.0415,.110),(.036,.113),(.035,.120),(0,.119)],"M_Schwarz",24)
def flasche(p,x,y,z,m,h=.29,r=.037): dreher(p,V((x,y,z)),X,Y,Z,[(r-.004,0),(r,.004),(r,h*.58),(r*.80,h*.68),(.014,h*.80),(.013,h*.93),(.0155,h*.935),(.0155,h),(0,h)],m,22); dreher(p,V((x,y,z)),X,Y,Z,[(r+.0006,h*.20),(r+.0006,h*.50)],"M_Weiss",22)
def buch(p,x,y,z,w,d,h,m,yaw=0.): c,s=cos(yaw),sin(yaw); u,v=V((c,s,0)),V((-s,c,0)); p.fbox((x,y,z),u,v,Z,(-w/2,-d/2,0),(w/2,d/2,h),"M_Weiss",.0004); p.fbox((x,y,z+h),u,v,Z,(-w/2-.001,-d/2-.001,-.0003),(w/2+.001,d/2+.001,.0008),m,0)
BUNT=("M_WegBlau","M_Rot","M_WegGruen","M_Orange","M_Paneel3","M_Gelb","M_Paneel2")
def prospekt(p,x,y,z,yaw):
    """Leaflet stand: sloped steel pockets with folded leaflets, no lettering. Front is local +Y."""
    M0=an(p,x,y,z,yaw); p.fbox((0,0,0),X,Y,Z,(-.30,-.20,0),(.30,.20,.012),"M_StahlDunkel",.003); [p.fbox((g*.27,-.10,0),X,Y,Z,(-.012,-.02,.012),(.012,.02,1.62),"M_StahlDunkel",.003) for g in (-1,1)]; p.fbox((0,-.10,0),X,Y,Z,(-.27,-.006,.45),(.27,.006,1.60),"M_Weiss",.002)
    for j in range(4):
        z0=.50+j*.28; v=V((0,-.26,.97)).normalized(); n=X.cross(v); o=V((0,.03,z0)); p.fbox(o,X,v,n,(-.26,0,-.004),(.26,.20,0),"M_Alublech",.001); p.fbox(o,X,v,n,(-.26,-.003,-.004),(.26,0,.045),"M_Alublech",.001); p.fbox(o,X,v,n,(-.26,0,.041),(.26,.055,.045),"M_GlasKlar",0)
        for i in range(4):
            if (i*3+j)%7==6: continue
            m=BUNT[(i*2+j*3)%7]; t=rd.uniform(.008,.034); a=-.255+i*.128; p.fbox(o,X,v,n,(a+.008,.002,.001),(a+.110,.212,.001+t),"M_Weiss",.0004); p.fbox(o,X,v,n,(a+.008,.002,.001+t),(a+.110,.212,.0014+t),m,0); p.fbox(o,X,v,n,(a+.016,.10,.0014+t),(a+.102,.165,.0017+t),BUNT[(i+j*2+3)%7],0); [p.fbox(o,X,v,n,(a+.016,.176+q*.009,.0014+t),(a+(.09 if q else .075),.180+q*.009,.0017+t),"M_Weiss",0) for q in range(3)]
    p.M=M0
def pflanze(p,x,y,z,h=1.5):
    """Planter with a large-leaved plant."""
    o=V((x,y,z)); dreher(p,o,X,Y,Z,[(.17,0),(.18,.01),(.225,.40),(.225,.42),(.205,.42),(.200,.36),(0,.36)],"M_Paneel4",36); dreher(p,o,X,Y,Z,[(.201,.365),(0,.372)],"M_Fuge",20)
    for i in range(17):
        a=i*2.4+rd.uniform(-.3,.3); e=V((cos(a),sin(a),0)); s=Z.cross(e); f=i/16; H_=h*(.45+.55*f)*rd.uniform(.9,1.05); w_=(.16+.42*(1-f))*rd.uniform(.85,1.1); P=weich([o+Z*.36+e*.03,o+Z*(.36+H_*.45)+e*(.05+w_*.25),o+Z*H_+e*w_],.3); p.tube(P,.0055,6,"M_Laub"); b=P[-1]; d=(e*.9-Z*rd.uniform(.15,.7)).normalized(); up=s.cross(d); up=up if up.z>0 else -up; L_=rd.uniform(.26,.40); B_=L_*.30; p.tone=rd.random()
        K=[(0,.02),(.14,.62),(.34,1.),(.58,.88),(.80,.50),(1.,.0)]; R=[p.verts([b+d*L_*t+s*g*B_*w+up*(abs(g)*w*B_*.35-t*t*.10*L_) for g in (-1,-.5,0,.5,1)]) for t,w in K]
        for A,C in zip(R,R[1:]): [p.face((A[j],A[j+1],C[j+1],C[j]),"M_Laub",up,None,True) for j in range(4)]
    p.tone=.5
def rucksack(p,x,y,z,yaw,m="M_WegBlau"):
    M0=an(p,x,y,z,yaw); rrkoerper(p,(0,0,0),.155,.085,.05,[(0,.90),(.03,1.),(.30,1.),(.40,.90),(.455,.62),(.47,.30)],m,6); rrkoerper(p,(0,.085,.03),.115,.045,.035,[(0,.92),(.02,1.),(.20,1.),(.235,.80),(.245,.5)],m,5); p.tube(weich([(-.03,-.02,.455),(-.03,-.02,.51),(.03,-.02,.51),(.03,-.02,.455)],.02),.006,8,"M_Schwarz")
    for g in (-1,1): zug(p,weich([V((g*.075,-.075,.42)),V((g*.085,-.155,.34)),V((g*.10,-.125,.12)),V((g*.12,-.080,.05))],.08),eck(.026,.006,.002),X,"M_Schwarz")
    p.tube([(-.10,.1315,.215),(-.05,.1325,.218),(.05,.1325,.218),(.10,.1315,.215)],.0022,6,"M_Stahl"); p.fbox((.095,.133,.200),X,Z,Y,(-.004,-.022,0),(.004,.012,.004),"M_Stahl",.001); p.M=M0
def helm(p,x,y,z,m="M_Weiss",yaw=0.):
    M0=an(p,x,y,z,yaw); o=V((0,0,0)); K=[(.128*cos(t)**.8 if t<1.5 else 0,.045+.125*sin(t)) for t in [pi/2*i/9 for i in range(10)]]; dreher(p,o,X*1.12,Y*.92,Z,[(.112,.004),(.124,.0),(.129,.012)]+K,m,36); dreher(p,o,X*1.12,Y*.92,Z,[(.112,.004),(.104,.05),(.06,.11),(0,.13)],"M_Schwarz",28)
    zug(p,[(.152*cos(t),.124*sin(t),.062) for t in [-.75+1.5*i/12 for i in range(13)]],eck(.032,.010,.004),Z,"M_GlasDunkel"); [p.fbox((0,g*.05,.158),X,Y,Z,(-.05,-.005,-.006),(.03,.005,.0035),"M_Schwarz",.001) for g in (-1,0,1)]; p.M=M0
def handschuh(p,x,y,z,yaw,m="M_Schwarz"):
    M0=an(p,x,y,z,yaw); rrkoerper(p,(0,0,0),.048,.055,.03,[(0,.92),(.012,1.),(.028,.96),(.036,.7)],m,5); rrkoerper(p,(-.075,0,0),.040,.050,.02,[(0,.95),(.02,1.),(.040,.9)],"M_StahlDunkel",4); [p.tube(weich([(.03,g*.026,.018),(.085,g*.029,.020),(.115+(.012 if abs(g)<1 else 0),g*.031,.012)],.03),.0125,10,m) for g in (-1.5,-.5,.5,1.5)]; p.tube([(-.01,.05,.016),(.03,.082,.016),(.055,.088,.013)],.0125,10,m); p.M=M0
def steckdose(p,o,n,k=2):
    o,n=V(o),V(n); u=Z.cross(n); p.fbox(o,u,Z,n,(-.041*k,-.041,0),(.041*k,.041,.009),"M_Weiss",.003)
    for i in range(k): q=o+u*((i-(k-1)/2)*.080)+n*.009; p.fbox(q,u,Z,n,(-.030,-.030,0),(.030,.030,.0012),"M_InnenHell",.0004); [p.cyl(q+u*a+Z*b+n*.0012,q+u*a+Z*b+n*.0016,.0027,10,"M_Schwarz") for a,b in ((-.0095,0),(.0095,0),(0,-.005))]
def sockel(p,a,b,n,z,h=.08): a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); p.fbox(a,d,Z,V(n),(0,0,0),((b-a).length,h,.012),"M_StahlDunkel",.002)
def konvektor(p,a,b,z,w=.20):
    """Floor convector below the glass: aluminium frame with cross bars."""
    a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); s=Z.cross(d); L=(b-a).length; p.fbox(a,d,s,Z,(0,0,0),(L,w,.002),"M_Schwarz",0); [p.fbox(a,d,s,Z,(0,c,0),(L,c+.012,.007),"M_Alublech",0) for c in (0,w-.012)]; [p.fbox(a,d,s,Z,(i*.024,.012,.002),(i*.024+.007,w-.012,.0065),"M_Alublech",0) for i in range(int(L/.024))]
def streukiste(p,x,y,z,yaw):
    M0=an(p,x,y,z,yaw); rrkoerper(p,(0,0,0),.36,.25,.05,[(.0,.90),(.04,.93),(.42,1.)],"M_Gelb",5); p.fbox((0,0,.42),X,Y,Z,(-.39,-.28,0),(.39,.28,.035),"M_Schwarz",.012); p.slab([(-.36,-.25,.455),(-.36,.25,.455),(-.36,.18,.53),(-.36,-.18,.53)],(.72,0,0),"M_Gelb"); p.fbox((0,.285,.44),X,Y,Z,(-.07,-.01,-.03),(.07,.012,.01),"M_StahlDunkel",.003); p.col_box((-.36,-.25,0),(.36,.25,.53)); p.M=M0
def stiel(p,q,n,art,m="M_Holz"):
    """Broom or snow shovel leaning against a wall with normal n."""
    q,n=V(q),V(n); u=Z.cross(n); a=q+n*.30; b=q+n*.035+Z*1.40; d=(b-a).normalized(); p.cyl(a+d*.25,b,.0135,14,m)
    if art=="besen": p.fbox(a,u,(d.cross(u)),d,(-.20,-.028,.10),(.20,.028,.15),"M_Holz",.006); [p.cyl(a+u*(-.185+i*.0195)+d.cross(u)*g*.016+d*.10,a+u*(-.192+i*.0202)+d.cross(u)*g*.022+d*.005,.0075,6,"M_Rot",.0095) for i in range(20) for g in (-1,1)]
    else: v=d.cross(u); K=[a+u*x+d*.32+v*(.05-.55*x*x) for x in (-.24,-.16,-.08,0,.08,.16,.24)]; zug(p,K,[(-.0,-.002),(.0,.002),(.33,.002),(.33,-.002)] if 0 else eck(.17,.0025,.001),d,"M_WegBlau"); p.fbox(b,u,v,d,(-.055,-.012,0),(.055,.012,.025),"M_Schwarz",.006); p.fbox(a+d*.34,u,v,d,(-.025,-.005,0),(.025,.045,.16),"M_WegBlau",.006)
def thekendetails(p,x0,x1,y0,y1,z,front,n=2,cafe=False):
    """What people leave and use on a desk; staff chairs behind."""
    D=y1-y0; yb=y1 if front<0 else y0; f=front; q=lambda a,b:(a,yb+f*b); W=z+1.0645; T=z+.7475
    for k in range(n):
        x=x0+(x1-x0)*(k+.5)/n; tasse(p,*q(x+.36,.22),T,True,k%2==0); [buch(p,x-.40,yb+f*.17,T+i*.0032,.21,.297,.003,"M_Weiss",rd.uniform(-.05,.05)) for i in range(4)]; o=V((*q(x-.12,D-.12),W)); 
        if not cafe:
            p.fbox(o,X,Y,Z,(-.16,-.085,0),(.10,.085,.004),"M_StahlDunkel",.001); p.cyl(o+V((-.03,.02,.0055)),o+V((.09,-.01,.0055)),.0032,8,"M_WegBlau")
            g=V((*q(x-.55,D-.12),W)); p.fbox(g,X,Y*f,Z,(-.055,-.03,0),(.055,.045,.004),"M_GlasKlar",0); v=V((0,-.30*f,.95)).normalized(); [p.fbox(g+Y*f*(.02-i*.006)+Z*.004,X,v,X.cross(v),(-.0495,0,-.0012),(.0495,.17,.0012),BUNT[k*3%7] if i==0 else "M_Weiss",0) for i in range(5)]
            c=V((*q(x+.52,.34),T)); dreher(p,c,X,Y,Z,[(.036,0),(.038,.004),(.038,.095),(.035,.095),(.034,.01),(0,.01)],"M_StahlDunkel",22); [p.cyl(c+V((cos(i*1.7)*.012,sin(i*1.7)*.012,.012)),c+V((cos(i*1.7)*.030,sin(i*1.7)*.030,.145+.008*(i%3))),.0037,8,("M_WegBlau","M_Rot","M_Schwarz","M_Gelb","M_Stahl")[i]) for i in range(5)]
            M0=an(p,x+rd.uniform(-.1,.1),yb-f*.55,z,rd.uniform(-.4,.4)+(0 if f<0 else pi)); stuhl(p); p.M=M0
            w=V((*q(x+.62,.16),z)); dreher(p,w,X,Y,Z,[(.105,.0),(.115,.006),(.14,.30),(.136,.30),(.110,.012),(0,.010)],"M_Schwarz",28)
    e=V((*q(x1-.42,D-.13),W)); dreher(p,e,X,Y,Z,[(.030,0),(.032,.004),(.032,.12),(.012,.145),(.012,.165),(0,.165)],"M_Weiss",22); p.tube([e+Z*.16,e+Z*.185,e+Z*.186-X*.035],.004,8,"M_Schwarz")
def ladentisch(p,x0,x1,y,z,n=-1):
    """Back bar of the cafe: cupboards, stone top, coffee machine, grinder, cups, bottles on wall boards. y = wall line, front towards n*Y."""
    f=Y*n; o=V((x0,y,z)); L=x1-x0; B=lambda a,b,m,w=.003:p.fbox(o,X,f,Z,a,b,m,w); B((.02,.02,0),(L-.02,.46,.08),"M_Schwarz"); B((0,0,.08),(L,.50,.88),"M_Paneel4"); B((-.02,0,.88),(L+.02,.54,.915),"M_Beton",.004); k=round(L/.6); w=L/k
    for i in range(k): B((i*w+.004,.50,.085),(i*w+w-.004,.518,.875),"M_Holz",.002); B((i*w+w*.25,.518,.82),(i*w+w*.75,.534,.832),"M_Stahl",.002)
    m=o+X*.72+Z*.915+f*.26; p.fbox(m,X,f,Z,(-.36,-.21,.04),(.36,.20,.40),"M_Alublech",.018); [p.cyl(m+V((a,0,0))+f*b,m+V((a,0,.04))+f*b,.022,16,"M_Schwarz") for a in (-.3,.3) for b in (-.15,.14)]; p.fbox(m,X,f,Z,(-.34,.12,.12),(.34,.215,.27),"M_Schwarz",.004); p.fbox(m,X,f,Z,(-.33,.10,.055),(.33,.29,.075),"M_Stahl",.003); p.fbox(m,X,f,Z,(-.34,.2005,.29),(.34,.204,.37),"M_GlasDunkel",.001)
    for a in (-.17,.17):
        g=m+X*a+f*.235+Z*.235; p.cyl(g,g+Z*.05,.034,24,"M_Stahl"); p.cyl(g-Z*.018,g,.031,24,"M_Stahl"); p.tube([g+f*.03-Z*.006,g+f*.10-Z*.012,g+f*.17-Z*.020],.011,12,"M_Schwarz"); tasse(p,*(g-Z*.16)[:3],True,False); taster(p,m+X*a+f*.204+Z*.33,X*-n,Z,f,"leucht","Weiss",k=.7,an=True,schild=False)
    [tasse(p,m.x-.30+i*.10,m.y+n*(-.12+j*.10),m.z+.40,False,False) for i in range(7) for j in range(3) if (i+j)%6]
    g=o+X*1.32+f*.24+Z*.915; p.fbox(g,X,f,Z,(-.075,-.10,0),(.075,.11,.30),"M_StahlDunkel",.012); dreher(p,g,X,Y,Z,[(.055,.30),(.085,.42),(.085,.44),(.05,.455),(0,.455)],"M_GlasGetoent",28); dreher(p,g,X,Y,Z,[(.052,.302),(.074,.38),(0,.39)],"M_Holz",24)
    s=o+X*(L-1.0)+f*.27+Z*.915; p.fbox(s,X,f,Z,(-.27,-.19,-.002),(.27,.19,.003),"M_Stahl",.002); p.fbox(s,X,f,Z,(-.24,-.16,.003),(.24,.16,.0035),"M_StahlDunkel",0); p.tube(weich([s-f*.17,s-f*.17+Z*.30,s+f*.02+Z*.30,s+f*.02+Z*.22],.08),.012,14,"M_Stahl")
    for j,h in enumerate((1.42,1.80)):
        for a,b in ((.25,1.45),(L-1.45,L-.25)):
            B((a,0,h),(b,.21,h+.028),"M_Holz"); 
            for i in range(int((b-a-.1)/.095)):
                t=o+X*(a+.08+i*.095)+f*.11+Z*(h+.028)
                if (i+j)%8==7: continue
                flasche(p,*t,("M_WegGruen","M_Orange","M_GlasDunkel","M_Rot","M_Paneel3")[(i//3+j)%5],.25+.03*((i//3)%2)) if a<1 or j else tasse(p,*t,False,False)
    p.col_pts([o+X*a+f*b+Z*c for a in (0,L) for b in (0,.52) for c in (0,.92)])
def vitrine(p,x,y,z,n=-1,w=1.):
    """Glass display on the counter with pastry."""
    f=Y*n; o=V((x,y,z)); p.fbox(o,X,f,Z,(-w/2,-.14,0),(w/2,.13,.025),"M_StahlDunkel",.003); [p.poly([o+X*a+f*b+Z*c for a,b,c in q],"M_GlasKlar",nn) for q,nn in (([(-w/2,.13,.025),(w/2,.13,.025),(w/2,.06,.30),(-w/2,.06,.30)],f),([(-w/2,.06,.30),(w/2,.06,.30),(w/2,-.14,.30),(-w/2,-.14,.30)],Z),([(-w/2,.13,.025),(-w/2,.06,.30),(-w/2,-.14,.30),(-w/2,-.14,.025)],-X),([(w/2,.13,.025),(w/2,.06,.30),(w/2,-.14,.30),(w/2,-.14,.025)],X))]
    p.fbox(o,X,f,Z,(-w/2+.02,-.13,.155),(w/2-.02,.055,.161),"M_GlasKlar",0); p.fbox(o,X,f,Z,(-w/2+.01,.045,.292),(w/2-.01,.058,.299),"M_LichtWeiss",0)
    for l,zz in enumerate((.026,.162)):
        for i in range(int(w/.115)):
            c=o+X*(-w/2+.08+i*.115)+f*(-.035)+Z*zz; p.tone=rd.random()
            if (i//3+l)%3==0: zug(p,[c+X*(.045*cos(t))+f*(.035*sin(t))+Z*.018 for t in [.2+2.7*j/8 for j in range(9)]],rund(.020,8),Z,"M_Karton",True,True,[.35,.7,.9,1.,1.1,1.,.9,.7,.35])
            elif (i//3+l)%3==1: dreher(p,c,X,Y,Z,[(.022,0),(.030,.022),(.036,.030),(.030,.048),(0,.056)],"M_Holz",20)
            else: p.fbox(c,X,f,Z,(-.040,-.05,0),(.040,.05,.032),"M_Spanplatte",.006); p.fbox(c,X,f,Z,(-.040,-.05,.032),(.040,.05,.040),"M_Weiss",.004)
    p.tone=.5
def gedeck(p,x,y,z,i):
    """Things on a cafe table."""
    a=i*1.3; tasse(p,x+.20*cos(a),y+.20*sin(a),z); (tasse if i%2 else lambda p,*q:becher(p,*q,"M_Weiss"))(p,x-.18*cos(a+.4),y-.18*sin(a+.4),z); c=V((x+.05*sin(a),y+.05*cos(a),z)); dreher(p,c,X,Y,Z,[(.030,0),(.032,.003),(.032,.075),(.012,.095),(.012,.108),(0,.108)],"M_GlasGetoent",20); [buch(p,x-.05+.02*q,y+.24*(-1)**i,z+q*.0012,.12,.12,.001,"M_Weiss",a+q*.1) for q in range(3)]
