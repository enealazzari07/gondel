# Daily operation: automatic sliding doors, belt barriers, waiting lines, guide strips, swing gates and small equipment.
# Executed by moderne_stationen.py after moebel.py.
SCHLANGEN,TUEREN,ABLAUF={},{},[]
KURZ="Tal" if NAME[0]=="T" else "Berg"
ue_=lambda q:[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)]
gier=lambda d:round(-math.degrees(math.atan2(d.y,d.x)),1)
def rahmen(o,u,n): return Matrix.Translation(o)@Matrix((V(u),Z,V(n))).transposed().to_4x4()
# ---------------------------------------------------------------- automatic sliding door
def schiebetuer(p,nr,o,u,n,w,h,t,offen=1.):
    """Two glass leaves on an operator beam behind the wall. o = lower left corner of the opening on the outer face, n = outwards.
    f=0 closed, f=1 open. The leaves stand open in the scene: normal state during the day."""
    o,u,n=V(o),V(u),V(n); d0=-t-.075; hl=h+.02; B=lambda a,b,m,f=.004:p.fbox(o,u,Z,n,a,b,m,f)
    for a,b in (((-.07,0),(0,h+.07)),((w,0),(w+.07,h+.07)),((0,h),(w,h+.07))): B((*a,-t-.02),(*b,.035),"M_Rahmen",.006)            # slim reveal around the opening
    x0,x1=-w/2-.02,w*1.5+.02; B((x0,h+.005,d0-.125),(x1,h+.205,d0+.055),"M_Alublech",.012)                                      # operator housing over the full travel
    B((x0+.03,h+.001,d0-.112),(x1-.03,h+.006,d0-.098),"M_LichtWeiss",0); B((x0+.004,h+.150,d0-.1262),(x1-.004,h+.153,d0-.124),"M_Schwarz",0)
    [B((a,h+.003,d0-.127),(b,h+.207,d0+.057),"M_StahlDunkel",.004) for a,b in ((x0-.012,x0),(x1,x1+.012))]
    B((x0+.04,.0,d0-.032),(x1-.04,.004,d0+.032),"M_Alublech",0); B((x0+.05,.004,d0-.007),(x1-.05,.0046,d0+.007),"M_Schwarz",0)        # flush floor guide
    B((0,.0,-t),(w,.004,.03),"M_Alublech",0); nah(p,lambda:[B((.02,.004,-t+.03+i*.03),(w-.02,.006,-t+.036+i*.03),"M_StahlDunkel",0) for i in range(int((t-.02)/.03))])
    for g,z_ in ((-1,d0-.125),(1,.035)):                                                                                        # radar and presence sensor on both sides
        q=o+u*(w/2)+Z*(h+(.10 if g<0 else .035))+n*z_; p.fbox(q,u,Z,n*g,(-.13,-.030,0),(.13,.030,.045),"M_Schwarz",.012); p.fbox(q,u,Z,n*g,(-.10,-.018,.045),(.10,.010,.0465),"M_GlasDunkel",0); p.cyl(q+u*.112+n*g*.045+Z*.012,q+u*.112+n*g*.0462+Z*.012,.003,10,"M_TasterGruenAn")
    q=o+u*(w+.30 if w<3.5 else w+.22)+n*(d0-.10)+Z*1.05                                                                           # programme switch and emergency opening on a slim post
    p.fbox(o+u*(w+.16)+n*(d0-.10),u,Z,n,(-.035,0,-.03),(.035,1.32,.03),"M_StahlDunkel",.006); m=o+u*(w+.16)+n*(d0-.13); taster(p,m+Z*1.22,-u,Z,-n,"not",k=.9); taster(p,m+Z*1.08,-u,Z,-n,"leucht","Gruen",k=.9,an=True,schild=False)
    p.col_box(*[tuple(o+u*(w+.16+g*.04)+n*(d0-.10+g*.03)+Z*(0 if g<0 else 1.32)) for g in (-1,1)])
    F0=rahmen(o+n*d0,u,n); lw=w/2; hub=w/2-.03
    for s,sn in ((-1,"L"),(1,"R")):
        fn=lambda f,s=s:F0@Matrix.Translation((w/2+s*(lw/2+hub*f),0,0)); q=beweglich(f"SM_{KURZ}_Schiebetuer_{nr}_{sn}",ST,fn(offen),fn); a=lw/2; L=lambda c,e,m,f=.003:q.fbox((0,0,0),X,Y,Z,c,e,m,f)
        for c,e in (((-a,.012),(-a+.045,hl)),((a-.045,.012),(a,hl)),((-a+.045,.012),(a-.045,.11)),((-a+.045,hl-.07),(a-.045,hl))): L((*c,-.021),(*e,.021),"M_Rahmen",.004)
        q.poly([(x,y,0) for x,y in ((-a+.045,.11),(a-.045,.11),(a-.045,hl-.07),(-a+.045,hl-.07))],"M_GlasKlar",Z)
        L((-s*a-(.0 if s>0 else .008),.02,-.012),(-s*a+(.008 if s>0 else 0),hl-.01,.012),"M_Gummi",.003)                             # finger guard on the closing edge
        def klein():
            for y in (1.02,1.52):                                                                                             # safety dots so nobody walks into the glass
                k=int((lw-.14)/.09); [q.cyl(((i-(k-1)/2)*.09,y,g*.0012),((i-(k-1)/2)*.09,y,g*.0020),.017,14,"M_Weiss") for i in range(k) for g in (-1,1)]
            L((-a+.05,.012,-.0235),(a-.05,.09,.0235),"M_Alublech",.001)
            for x in (-a+.16,a-.16): L((x-.05,hl,-.010),(x+.05,hl+.05,.010),"M_Stahl",.003); q.cyl((x,hl+.06,-.014),(x,hl+.06,.014),.028,20,"M_Schwarz")
            [L((x-.02,-.003,-.004),(x+.02,.013,.004),"M_StahlDunkel",.001) for x in (-a+.10,a-.10)]
        nah(q,klein); q.col_box((-a,0,-.03),(a,hl,.03))
    M_=o+u*(w/2)-n*(t/2); TUEREN[f"SCHIEBETUER_{nr}"]=dict(sequenz=f"LS_{KURZ}_Schiebetuer_{nr}",teile=[f"SM_{KURZ}_Schiebetuer_{nr}_{q}" for q in "LR"],zustand="offen" if offen else "zu",punkt=ue_(M_),yaw=gier(-n),breite=round(hub*200),ausloeser=dict(mitte=ue_(M_+Z*1.1),groesse=[340,round(w*100+40),220]))
def matte(p,o,u,v,w,d):
    """Recessed entrance mat: dark carpet ribs between aluminium profiles. v points into the building."""
    o,u,v=V(o),V(u),V(v); p.fbox(o,u,v,Z*(1 if u.cross(v).z>0 else -1),(0,0,0),(w,d,.004) if u.cross(v).z>0 else (w,d,-.004),"M_Schwarz",0); k=int(d/.055)
    def f():
        for i in range(k): a=o+v*(.02+i*.055); p.fbox(a,u,v,u.cross(v),(.02,0,0),(w-.02,.014,.0075*(1 if u.cross(v).z>0 else -1)),"M_Alublech",0)
    nah(p,f)
    for a,b in (((-.02,-.02),(w+.02,0)),((-.02,d),(w+.02,d+.02)),((-.02,0),(0,d)),((w,0),(w+.02,d))): g=1 if u.cross(v).z>0 else -1; p.fbox(o,u,v,u.cross(v),(*a,0),(*b,.008*g),"M_Alublech",0)
# ---------------------------------------------------------------- belt barriers
_pf=set()
def pfosten(p,q):
    k=(round(q.x,2),round(q.y,2),round(q.z,2))
    if k in _pf: return
    _pf.add(k); fern(p,lambda:p.cyl(q,q+Z*.98,.032,8,"M_StahlDunkel")); ff=p._f; p._f=1
    dreher(p,q,X,Y,Z,[(.168,0),(.168,.006),(.160,.012),(.060,.022),(.034,.030),(.030,.036),(.030,.880),(.0335,.884),(.0335,.968),(.030,.976),(0,.978)],"M_StahlDunkel",32); dreher(p,q,X,Y,Z,[(.0302,.862),(.0318,.864),(.0318,.876),(.0302,.878)],"M_Stahl",32); p.cyl(q+Z*.978,q+Z*.9795,.018,20,"M_Rot"); p._f=ff
def gurt(p,pts,z,step=1.95):
    """Retractable belt between slim posts, with collision so nobody cuts the line."""
    pts=[V((*q[:2],z)) for q in pts]
    for a,b in zip(pts,pts[1:]):
        L=(b-a).length; k=max(1,math.ceil(L/step-1e-6)); d=(b-a)/L; s=Z.cross(d)
        for i in range(k+1): pfosten(p,a+d*L*i/k)
        for i in range(k):
            q0,q1=a+d*(L*i/k+.030),a+d*(L*(i+1)/k-.030); m=(q1-q0).length; p.fbox(q0,d,s,Z,(0,-.0012,.900),(m,.0012,.948),"M_Rot",0); nah(p,lambda:[p.fbox(q0,d,s,Z,(0,-.0015,.905+j*.036),(m,.0015,.907+j*.036),"M_Weiss",0) for j in (0,1)]); nah(p,lambda:p.fbox(q1,d,s,Z,(-.022,-.007,.892),(.004,.007,.956),"M_Schwarz",.002))
        p.col_pts([q+s*g*.03+Z*h_ for q in (a,b) for g in (-1,1) for h_ in (0,.98)])
def schlange(name,typ,pts,z,ziel,step=.85,marken=None):
    """Waiting places along pts (direction of travel). Place 1 is the head of the line."""
    P=[V((*q[:2],z)) for q in pts][::-1]; L=laenge(P); pl=[]
    for i in range(int(L/step)+1): q,d=wo(P,i*step); pl.append((q,-d))
    SCHLANGEN[name]=dict(typ=typ,ziel=ziel,abstand=round(step*100),kapazitaet=len(pl),plaetze=[dict(nr=i+1,punkt=ue_(q),yaw=gier(d)) for i,(q,d) in enumerate(pl)])
    if marken: nah(marken,lambda:[(marken.cyl(q,q+Z*.0025,.045,24,"M_Stahl"),marken.cyl(q+Z*.0025,q+Z*.003,.030,20,"M_StahlDunkel")) for q,_ in pl])
def einsteigen(name,plaetze,z,blick,ziel,marken=None):
    """Places at the platform edge, one per seat; filled from place 1."""
    SCHLANGEN[name]=dict(typ="EINSTIEG",ziel=ziel,abstand=80,kapazitaet=len(plaetze),plaetze=[dict(nr=i+1,punkt=ue_((*q,z)),yaw=gier(V(blick))) for i,q in enumerate(plaetze)])
    if marken: nah(marken,lambda:[(marken.cyl((*q,z),(*q,z+.0025),.075,28,"M_Stahl"),marken.cyl((*q,z+.0025),(*q,z+.003),.058,28,"M_LichtGruen")) for q in plaetze])
# ---------------------------------------------------------------- tactile guide strips on the floor
def leitlinie(p,pts,z,feld=(1,1)):
    """White ribs along a route, fields of studs at the ends and corners: marks the way without any sign."""
    pts=[V((*q[:2],z)) for q in pts]; ff=p._f; p._f=1
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        d=(b-a).normalized(); s=Z.cross(d); L=(b-a).length; k=max(1,round((L-.62)/.60)); S_=(L-.62)/k
        for j in range(k):
            for g in (-1.5,-.5,.5,1.5): p.fbox(a+d*(.31+j*S_)+s*g*.062,d,s,Z,(.008,-.0125,0),(S_-.008,.0125,.004),"M_Weiss",.0015)
    for i,q in enumerate(pts):
        if (i==0 and not feld[0]) or (i==len(pts)-1 and not feld[1]): continue
        d=((pts[i+1]-q) if i<len(pts)-1 else (q-pts[i-1])).normalized(); s=Z.cross(d)
        for a in range(7):
            for b in range(7): c=q+d*(a-3)*.075+s*(b-3)*.075; p.cyl(c,c+Z*.004,.017,10,"M_Weiss",.012)
    p._f=ff
# ---------------------------------------------------------------- wide gate for wheelchairs, prams and staff
def schwenktor(p,name,o,u,w,z,offen=0.):
    """Glass wing between two steel posts, turns 88 degrees. o = hinge post, u = direction to the closing post."""
    o,u=V((*o,z)),V(u).normalized(); n=u.cross(Z)
    for i,q in enumerate((o,o+u*w)):
        fern(p,lambda:p.cyl(q,q+Z*1.05,.05,8,"M_Stahl")); ff=p._f; p._f=1; dreher(p,q,X,Y,Z,[(.085,0),(.085,.008),(.052,.012),(.050,.016),(.050,1.04),(.046,1.05),(0,1.052)],"M_Stahl",32); p.cyl(q+Z*1.052,q+Z*1.055,.034,28,"M_LichtGruen" if i else "M_LichtWeiss"); p._f=ff; p.col_box(tuple(q-V((.05,.05,0))),tuple(q+V((.05,.05,1.05))))
    F0=rahmen(o,u,n); fn=lambda f:F0@Matrix.Rotation(-f*radians(88),4,"Y"); q=beweglich(f"SM_{KURZ}_{name}",ST,fn(offen),fn); a,b=.085,w-.075
    q.poly([(x,y,0) for x,y in ((a,.16),(b,.16),(b,.96),(a,.96))],"M_GlasKlar",Z); [q.fbox((0,0,0),X,Y,Z,(a-.005,c-.014,-.014),(b+.005,c+.014,.014),"M_Stahl",.006) for c in (.16,.96)]; q.fbox((0,0,0),X,Y,Z,(b-.02,.16,-.012),(b+.008,.96,.012),"M_Stahl",.005)
    for c in (.16,.96): q.cyl((0,c-.03,0),(0,c+.03,0),.0535,28,"M_StahlDunkel"); q.fbox((0,0,0),X,Y,Z,(.04,c-.02,-.010),(a+.02,c+.02,.010),"M_StahlDunkel",.003)
    q.col_box((.06,.12,-.02),(w-.06,1.,.02)); c_=o+u*w/2
    TUEREN[name.upper()]=dict(sequenz=f"LS_{KURZ}_{name}",teile=[f"SM_{KURZ}_{name}"],zustand="offen" if offen else "zu",punkt=ue_(c_),yaw=gier(n),breite=round(w*100-12),ausloeser=dict(mitte=ue_(c_+Z*1.1),groesse=[240,round(w*100),220]))
# ---------------------------------------------------------------- small equipment
def feuerloescher(p,o,n):
    o,n=V(o),V(n); u=Z.cross(n); c=o+n*.10; fern(p,lambda:p.cyl(c+Z*.35,c+Z*.9,.08,8,"M_Rot")); ff=p._f; p._f=1
    p.fbox(o,u,Z,n,(-.05,.50,0),(.05,.86,.018),"M_StahlDunkel",.003); dreher(p,c,X,Y,Z,[(0,.350),(.070,.350),(.078,.358),(.080,.372),(.080,.800),(.070,.842),(.040,.868),(.024,.874),(.024,.900),(0,.900)],"M_Rot",36); dreher(p,c,X,Y,Z,[(.0812,.372),(.0812,.352),(.074,.346),(0,.346)],"M_Schwarz",36)
    for z in (.50,.74): dreher(p,c,X,Y,Z,[(.0806,z),(.0822,z+.002),(.0822,z+.022),(.0806,z+.024)],"M_Stahl",36)
    p.fbox(c+Z*.90,u,Z,n,(-.020,0,-.016),(.020,.045,.016),"M_Stahl",.004); p.fbox(c+Z*.94,u,Z,n,(-.018,0,-.02),(.115,.012,.02),"M_Schwarz",.004); p.fbox(c+Z*.972,u,Z,n,(-.018,0,-.018),(.120,.010,.018),"M_Rot",.004); p.cyl(c+Z*.925+n*.016,c+Z*.925+n*.030,.016,20,"M_Weiss"); p.tube(weich([c+Z*.925-u*.02,c+Z*.925-u*.115,c+Z*.70-u*.125,c+Z*.52-u*.098],.06),.0085,12,"M_Gummi"); p.cyl(c+Z*.53-u*.098,c+Z*.44-u*.092,.011,14,"M_Schwarz",.018); p._f=ff
def defibrillator(p,o,n):
    o,n=V(o),V(n); u=Z.cross(n); p.fbox(o,u,Z,n,(-.19,1.12,0),(.19,1.56,.17),"M_Weiss",.02)
    nah(p,lambda:(p.fbox(o,u,Z,n,(-.150,1.20,.170),(.150,1.52,.174),"M_GlasDunkel",.001),p.fbox(o,u,Z,n,(-.055,1.335,.174),(.055,1.375,.1755),"M_WegGruen",0),p.fbox(o,u,Z,n,(-.020,1.30,.174),(.020,1.41,.1755),"M_WegGruen",0),p.fbox(o,u,Z,n,(-.06,1.150,.170),(.06,1.172,.190),"M_StahlDunkel",.005),p.cyl(o+Z*1.16+u*.15+n*.170,o+Z*1.16+u*.15+n*.172,.006,14,"M_TasterGruenAn")))
def deckenteile(p,pts,z):
    """Smoke detector, loudspeaker and sprinkler in turn on a flat ceiling."""
    def f():
        for i,q in enumerate(pts):
            o=V((*q,z)); d=lambda pr,m,k=32:dreher(p,o,X,-Y,-Z,pr,m,k)
            if i%3==0: d([(.052,0),(.052,.012),(.046,.020),(.034,.022),(.034,.034),(.028,.044),(0,.046)],"M_Weiss"); p.cyl(o+V((.040,0,-.020)),o+V((.040,0,-.0225)),.003,8,"M_TasterRotAn")
            elif i%3==1: d([(.115,0),(.115,.004),(.108,.007),(.098,.007)],"M_Weiss",40); d([(.098,.005),(0,.005)],"M_Schwarz",40); [p.cyl(o+V((r*cos(t),r*sin(t),-.0050)),o+V((r*cos(t),r*sin(t),-.0056)),.0045,6,"M_Alublech") for r,k in ((.028,8),(.052,16),(.076,24)) for t in [2*pi*j/k for j in range(k)]]
            else: d([(.036,0),(.034,.006),(.012,.008),(.010,.030),(.006,.034),(.006,.052),(.020,.054),(.020,.056),(0,.056)],"M_Stahl",20); p.cyl(o-Z*.032,o-Z*.050,.0030,8,"M_TasterRot")
    nah(p,f)
def skistaender(p,x,y,z,w,yaw=0.,paare=()):
    """Ski rack: two bent hoops, slotted beam with rubber lips, foot channel; paare = occupied slots."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,"Z"); H_=1.02
    for g in (-w/2,w/2): p.tube(weich([(g,-.34,.0),(g,-.30,.20),(g,-.05,H_),(g,.05,H_),(g,.30,.20),(g,.34,.0)],.08),.021,14,"M_Stahl"); [p.cyl((g,c,0),(g,c,.010),.055,18,"M_Stahl") for c in (-.34,.34)]
    p.fbox((0,0,H_-.02),X,Y,Z,(-w/2,-.022,-.03),(w/2,.022,.03),"M_StahlDunkel",.006); k=int(w/.17); xs_=[(i-(k-1)/2)*.17 for i in range(k)]
    for s in (-1,1): p.fbox((0,s*.27,.05),X,Y,Z,(-w/2,-.055,-.012),(w/2,.055,.004),"M_StahlDunkel",.003); nah(p,lambda:[(p.fbox((a,s*.055,H_-.02),X,Y,Z,(-.006,-.05,-.010),(.006,.05,.010),"M_Gummi",.003)) for a in xs_])
    for i,s in paare:
        if i>=k-1: continue
        a=xs_[i]+.085; b=V((a,s*.27,.055)); d=(V((a,s*.075,H_))-b).normalized(); v_=X.cross(d); m=("M_Rot","M_WegBlau","M_Weiss","M_Orange","M_LackSchwarz")[(i*3+s)%5]
        for e in (-1,1):
            zug(p,[b+v_*(e*.012+.020*abs(1-l/.12) *e if l<.12 else e*.012)+d*l for l in (0,.06,.12,.7,1.3)]+[b+v_*e*.020+d*1.52,b+v_*e*.048+d*1.64],eck(.034,.005,.002),X,m); p.fbox(b+d*.72+v_*e*.018,X,v_*e,d,(-.030,0,-.12),(.030,.035,.10),"M_Schwarz",.006)
    p.col_box((-w/2,-.34,0),(w/2,.34,H_+.1)); p.M=M0
def hecke(p,x,y,z,w,yaw=0.,b=.52):
    """Planter trough with a clipped hedge."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,"Z"); p.fbox((0,0,.03),X,Y,Z,(-w/2,-b/2,0),(w/2,b/2,.46),"M_StahlDunkel",.012); p.fbox((0,0,0),X,Y,Z,(-w/2+.04,-b/2+.04,0),(w/2-.04,b/2-.04,.03),"M_Schwarz",0); p.fbox((0,0,.49),X,Y,Z,(-w/2+.09,-b/2+.09,-.01),(w/2-.09,b/2-.09,.52),"M_Schwarz",.03)
    a,c=w/2-.09,b/2-.09
    for o,u,n,W_ in (((-a,-c,.47),X,-Y,2*a),((a,c,.47),-X,Y,2*a),((a,-c,.47),Y,X,2*c),((-a,c,.47),-Y,-X,2*c)): blattwand(p,o,u,n,W_,.56)
    M1=p.M; p.M=M1@Matrix.Translation((-a,-c,1.0))@Matrix.Rotation(-pi/2,4,"X"); blattwand(p,(0,0,0),X,-Y,2*a,2*c); p.M=M1; p.col_box((-w/2,-b/2,0),(w/2,b/2,1.08)); p.M=M0
# ---------------------------------------------------------------- wayfinding in international wording: UPHILL / DOWNHILL / EXIT, nothing else
SCHRIFT=bpy.data.fonts.load(next(q for q in ("C:/Windows/Fonts/segoeuib.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf") if os.path.exists(q)))
def pfeilbild(p,o,u,v,n,g,m):
    """Plain arrow of size g, pointing along v."""
    for P in ([(-.07,-.5),(.07,-.5),(.07,.34),(-.07,.34)],[(0,.5),(-.40,.10),(-.30,.0),(0,.30)],[(0,.5),(.40,.10),(.30,.0),(0,.30)]): p.poly([V(o)+u*x*g+v*y*g for x,y in P],m,n)
def tafel(p,c,n,wort,richtung="auf",decke=None,rueck=None):
    """Hanging panel, matt black with bright lettering. c = centre, decke = ceiling height; richtung: auf, ab, li, re. rueck = (word, direction) of the back."""
    c,n=V(c),V(n).normalized(); u=Z.cross(n); w,h=.62+.245*len(wort),.46; gr=wort=="EXIT"
    p.fbox(c,u,Z,n,(-w/2,-h/2,-.028),(w/2,h/2,.028),"M_Paneel4",.010); p.fbox(c,u,Z,n,(-w/2+.02,-h/2-.006,-.010),(w/2-.02,-h/2,.010),"M_TasterGruenAn" if gr else "M_TasterWeissAn",0)
    for g,q in ((1,(wort,richtung)),(-1,rueck)):
        if not q: continue
        a,b=u*g,n*g; m="M_TasterGruenAn" if q[0]=="EXIT" else "M_TasterWeissAn"; o=c+b*.0290; r={"auf":Z,"ab":-Z,"re":a,"li":-a}[q[1]]; pfeilbild(p,o-a*(w/2-.27),r.cross(b),r,b,.27,m); p.text(q[0],o+a*.20,a,Z,b,.20,"M_TasterWeissAn",SCHRIFT)
    if decke: [(p.cyl(c+u*g*(w/2-.15)+Z*h/2,V((*(c+u*g*(w/2-.15))[:2],decke)),.008,10,"M_Stahl"),p.cyl(V((*(c+u*g*(w/2-.15))[:2],decke-.012)),V((*(c+u*g*(w/2-.15))[:2],decke)),.035,18,"M_Stahl")) for g in (-1,1)]
def plakat(p,x,y,z,n,wort,richtung="auf"):
    """Free-standing panel, 0.80 x 2.30 m, one large vertical word and an arrow, both sides alike."""
    n=V(n).normalized(); u=Z.cross(n); o=V((x,y,z)); gr=wort=="EXIT"; m="M_TasterGruenAn" if gr else "M_TasterWeissAn"; p.fbox(o,u,Z,n,(-.50,0,-.20),(.50,.014,.20),"M_StahlDunkel",.004); p.fbox(o,u,Z,n,(-.40,.014,-.035),(.40,2.30,.035),"M_Paneel4",.012)
    p.fbox(o,u,Z,n,(-.404,.03,-.006),(-.399,2.285,.006),m,0); p.fbox(o,u,Z,n,(.399,.03,-.006),(.404,2.285,.006),m,0)
    for g in (-1,1):
        a,b=u*g,n*g; r=Z if richtung in("auf","ab") else a*(1 if richtung=="re" else -1)*g; q=o+b*.0362; pfeilbild(p,q+Z*2.00,r.cross(b),r,b,.34,m); p.text(wort,q+Z*(.98),Z,-a,b,.30 if len(wort)<7 else .255,"M_TasterWeissAn",SCHRIFT)
    p.col_box(tuple(min(s,t) for s,t in zip(o-u*.42-n*.06,o+u*.42+n*.06)),tuple(max(s,t) for s,t in zip(o-u*.42-n*.06,o+u*.42+n*.06+Z*2.3)))
