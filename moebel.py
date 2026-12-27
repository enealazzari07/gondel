# Furniture, workshop goods, railings and tower details. Executed by moderne_stationen.py after seilbahn.py and stuetzenbau.py;
# replaces the simple versions of the same names in kit.py. Details are near model only, the far model gets plain boxes.
def nah(p,tu):
    """Runs tu for the near model only."""
    ff=p._f
    if ff==-1: return
    p._f=1; tu(); p._f=ff
def rr(a,b,r,k=5):
    """Rounded rectangle, half sizes a and b."""
    return [(sx*(a-r)+r*cos(t),sy*(b-r)+r*sin(t)) for sx,sy,t0 in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)) for t in [t0+pi/2*i/k for i in range(k+1)]]
def rrkoerper(p,c,a,b,r,Q,m,k=5):
    """Upright body with rounded corners; Q = [(z, scale), ...] from bottom to top."""
    c=V(c); zug(p,[c+Z*z for z,_ in Q],rr(a,b,r,k),X,m,skal=[s for _,s in Q])
def wo(P,l):
    """Point and direction at arc length l of a polyline."""
    for a,b in zip(P,P[1:]):
        d=(b-a).length
        if l<=d: return a.lerp(b,l/max(d,1e-9)),(b-a).normalized()
        l-=d
    return P[-1],(P[-1]-P[-2]).normalized()
def laenge(P): return sum((b-a).length for a,b in zip(P,P[1:]))
# ---------------------------------------------------------------- railing: round posts with floor flange, bent handrail, thin bars
_rail=Part.rail
def rail(s,pts,h=1.05,mat="M_Stahl",step=2.,bars=2,col=True):
    pts=[V(q) for q in pts]
    if col:
        for a,b in zip(pts,pts[1:]): sd=(b-a).cross(Z).normalized()*.04; s.col_pts([q+sd*e+Z*z for q in (a,b) for e in (-1,1) for z in (0,h)])
    ff=s._f
    if ff!=1: s._f=-1; _rail(s,pts,h,mat,step,bars,False)
    if ff==-1: s._f=ff; return
    s._f=1; P=weich(pts,.10); s.tube([q+Z*h for q in P],.0215,14,mat); n=bars+2
    for i in range(1,n): s.tube([q+Z*(.10+(h-.12)*i/n) for q in P],.0075,8,mat)
    L_=[[pts[0]]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        L_[-1].append(b)
        if (b-a).normalized().dot((c-b).normalized())<.87: L_.append([b])
    L_[-1].append(pts[-1])
    for j,R in enumerate(L_):
        L=laenge(R); e0=.03 if j==0 else .13; e1=.03 if j==len(L_)-1 else .13
        if L<e0+e1+.05: e0=e1=L*.5
        k=max(1,round((L-e0-e1)/step)) if e0+e1<L-.01 else 0
        for i in range(k+1):
            o,_=wo(R,e0+(L-e0-e1)*(i/k if k else 0)); dreher(s,o,X,Y,Z,[(.052,0),(.052,.006),(.048,.009),(.026,.010),(.0245,.024),(.0212,.026),(.0212,h-.014)],mat,16)
            for q in range(3): t=2*pi*q/3; s.cyl(o+V((cos(t)*.038,sin(t)*.038,.009)),o+V((cos(t)*.038,sin(t)*.038,.014)),.0055,6,mat)
    for q,d in ((P[0],P[0]-P[1]),(P[-1],P[-1]-P[-2])): d=d.normalized(); s.cyl(q+Z*h,q+Z*h+d*.006,.0215,14,mat,r2=.012)
    s._f=ff
Part.rail=rail
# ---------------------------------------------------------------- seating and tables
def bench(p,x,y,z,w=2.,ax=0):
    """Station bench: curved seat and back of oiled oak slats on bent flat steel, armrests with wooden pads. Front is local +Y."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(pi/2*ax,4,"Z")
    K=weich([V((0,a,b)) for a,b in ((.232,.398),(.222,.432),(.165,.444),(.05,.428),(-.07,.412),(-.165,.414),(-.215,.445),(-.245,.52),(-.270,.62),(-.295,.74),(-.312,.835))],.05); L=laenge(K); n=round((L-.004)/.0665); tl=(L-.004)/n; xf=[-w/2+.26,w/2-.26]+([0.] if w>2.2 else [])
    for i in range(n):
        o,t=wo(K,.002+tl*(i+.5)); nn=t.cross(X).normalized(); p.tone=r0.random(); p.fbox(o,X,t,nn,(-w/2,-.028,0),(w/2,.028,.021),"M_Holz",.0055); p.tone=.5
        nah(p,lambda:[schraube(p,o+X*(a+g)+nn*.021,nn,.0048) for a in xf for g in (-.014,.014)])
    for a in xf:
        zug(p,[V((a,q.y,q.z))-Z*.004 for q in K],eck(.026,.004,.0015),X,"M_LackSchwarz")
        zug(p,weich([(a,.175,.428),(a,.205,.05),(a,.195,.006),(a,-.215,.006),(a,-.232,.05),(a,-.135,.402)],.045),eck(.030,.0055,.002),X,"M_LackSchwarz")
        nah(p,lambda:[(p.cyl((a,c,.0115),(a,c,.0135),.014,16,"M_Stahl"),p.cyl((a,c,.0135),(a,c,.020),.0085,6,"M_Stahl")) for c in (.14,-.16)])
    for a in xf[:2]:
        zug(p,weich([(a,.175,.44),(a,.19,.63),(a,.165,.655),(a,-.25,.655),(a,-.284,.66)],.05),eck(.022,.0045,.0015),X,"M_LackSchwarz"); p.fbox((a,-.03,.6595),X,Y,Z,(-.026,-.17,0),(.026,.17,.018),"M_Holz",.006)
    p.col_box((-w/2,-.32,0),(w/2,.24,.47)); p.col_box((-w/2,-.32,.47),(w/2,-.20,.85)); p.M=M0
def cafestuhl(p,x,y,z,yaw):
    """Bent plywood shell chair on four steel legs, front is local +Y."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,"Z")
    K=weich([(0,.205,.425),(0,.185,.449),(0,.02,.446),(0,-.135,.436),(0,-.185,.462),(0,-.212,.55),(0,-.245,.80)],.07); zug(p,K,eck(.205,.0055,.002),X,"M_Holz"); p.fbox((0,.03,.4515),X,Y,Z,(-.165,-.13,0),(.165,.13,.018),"M_Stoff",.008)
    for s in (-1,1):
        p.tube(weich([(s*.195,.205,.006),(s*.150,.150,.405),(s*.140,.10,.432),(s*.140,-.09,.426),(s*.150,-.145,.400),(s*.200,-.235,.006)],.05),.0105,12,"M_Stahl"); [p.cyl((s*a,b,0),(s*a,b,.016),.014,12,"M_Gummi") for a,b in ((.195,.205),(.200,-.235))]
    for b in (.09,-.08): p.cyl((-.140,b,.428),(.140,b,.428),.008,10,"M_Stahl")
    nah(p,lambda:[schraube(p,(a,b,.4515),Z,.006) for a in (-.185,.185) for b in (.10,-.09)]); p.M=M0
def cafetisch(p,x,y,z):
    o=V((x,y,z)); dreher(p,o,X,Y,Z,[(0,.712),(.370,.712),(.392,.722),(.400,.731),(.400,.737),(.396,.741),(0,.741)],"M_Holz",56); dreher(p,o,X,Y,Z,[(.03,.02),(.03,.66),(.045,.69),(.14,.703),(.14,.712)],"M_LackSchwarz",28); dreher(p,o,X,Y,Z,[(.225,0),(.225,.006),(.215,.010),(.06,.020),(.034,.045),(.034,.075),(.03,.078)],"M_LackSchwarz",40)
    for s in (-1,1): cafestuhl(p,x+s*.62,y,z,pi/2 if s>0 else -pi/2)
    p.col_box((x-.88,y-.3,z),(x+.88,y+.3,z+.8))
# ---------------------------------------------------------------- reception desk with round corners
def counter(p,x0,x1,y0,y1,z,front,n=2):
    """Reception desk: round front corners, oak battens on a dark body, recessed plinth with light line, solid ledge, lower worktop behind. front=+1/-1 is the public side in Y."""
    D=y1-y0; yb=y1 if front<0 else y0; R=min(.62,D-.06); S=[(x0,0.,-1.,0.),(x0,D-R,-1.,0.)]+[(x0+R-R*cos(t),D-R+R*sin(t),-cos(t),sin(t)) for t in [pi/2*i/14 for i in range(1,15)]]
    S+=[(x1+x0-a,b,-c,d) for a,b,c,d in reversed(S)]; pf=lambda o,h:[V((a+c*o,yb+front*(b+d*o),z+h)) for a,b,c,d in S]
    zug(p,pf(-.10,.055),eck(.055,.02,.002),Z,"M_StahlDunkel"); zug(p,pf(-.035,.56),eck(.44,.022,.003),Z,"M_LackSchwarz"); zug(p,pf(-.045,.112),eck(.004,.010,.001),Z,"M_LichtWeiss"); zug(p,pf(.018,1.013),eck(.004,.008,.001),Z,"M_LichtWeiss"); zug(p,pf(-.115,1.042),eck(.022,.185,.009),Z,"M_Weiss")
    W_=pf(-.013,0.); L=laenge(W_); k=round(L/.047)
    for i in range(k):
        o,t=wo(W_,L*(i+.5)/k); nn=t.cross(Z).normalized(); m=V(((x0+x1)/2,yb,o.z)); nn=nn if nn.dot(o-m)>0 else -nn; p.tone=r0.random(); p.fbox(o,t,Z,nn,(-.0155,.125,0),(.0155,1.004,.020),"M_Holz",.005)
    p.tone=.5; A=pf(-.055,.745); p.poly(A,"M_Weiss",Z); p.poly([q-Z*.03 for q in A],"M_Weiss",-Z); p.fbox((x0+.055,yb,z+.715),X,Y*front,Z,(0,-.004,0),(x1-x0-.11,.006,.03),"M_Weiss",.003)
    f_=Y*front                                                                 # f_ points to the public, staff side is -f_
    for k in range(n):
        x=x0+(x1-x0)*(k+.5)/n; o=V((x,yb,z)); T=o+f_*.30+Z*.745
        dreher(p,T,X,Y,Z,[(.115,0),(.115,.006),(.110,.009),(.022,.012),(.018,.02),(.016,.20)],"M_StahlDunkel",28); p.fbox(T+Z*.235,X,Z,-f_,(-.27,-.075,-.012),(.27,.235,.010),"M_Schwarz",.004); p.poly([T+Z*.235-f_*.0104+X*a+Z*b for a,b in ((-.262,-.066),(.262,-.066),(.262,.228),(-.262,.228))],"M_BildschirmLeer",-f_,[(0,0),(1,0),(1,1),(0,1)])
        p.fbox(o+f_*.12+Z*.745,X,f_,Z,(-.21,-.065,0),(.21,.065,.012),"M_StahlDunkel",.004); nah(p,lambda:[p.fbox(o+f_*(.12+(r-2)*.022)+X*((q-9.5)*.0202)+Z*.757,X,f_,Z,(-.0086,-.0094,0),(.0086,.0094,.0045),"M_Schwarz",.0015) for r in range(5) for q in range(20)])
        p.fbox(o+f_*.12+X*.29+Z*.745,X,f_,Z,(-.03,-.052,0),(.03,.052,.028),"M_Schwarz",.012)
        a=o+f_*(D-.115)+X*.42+Z*1.064; u=(f_*-.94+Z*.34).normalized(); w=X.cross(u); w=w if w.z>0 else -w; p.fbox(a+Z*.022,X,u,w,(-.042,-.085,-.02),(.042,.085,.012),"M_Schwarz",.007); p.fbox(a+Z*.022,X,u,w,(-.034,.018,.012),(.034,.072,.0128),"M_GlasDunkel",0); nah(p,lambda:[p.fbox(a+Z*.022,X,u,w,(-.031+q*.022,-.068+r*.019,.012),(-.013+q*.022,-.054+r*.019,.015),("M_StahlDunkel" if r else ("M_Rot","M_Gelb","M_WegGruen")[q]),.0015) for r in range(4) for q in range(3)])
        c=o+X*(-.62)+f_*.30; p.fbox(c,X,f_,Z,(-.21,-.27,.05),(.21,.25,.70),"M_LackSchwarz",.006); [(p.fbox(c-f_*.27,X,Z,-f_,(-.205,.06+q*.158,0),(.205,.213+q*.158,.016),"M_Paneel2",.004),p.fbox(c-f_*.286,X,Z,-f_,(-.07,.185+q*.158,0),(.07,.196+q*.158,.014),"M_Stahl",.003)) for q in range(4)]
    p.col_box((x0-.07,y0-.07,z),(x1+.07,y1+.07,z+1.065))
# ---------------------------------------------------------------- recycling station
def binn(p,x,y,z):
    for k,m in enumerate(("M_WegBlau","M_WegGruen","M_Gelb")):
        c=V((x-.40+k*.40,y,z)); rrkoerper(p,c,.168,.158,.045,[(0,1.),(.05,1.)],"M_Schwarz"); rrkoerper(p,c,.186,.176,.05,[(.05,1.),(.845,1.)],"M_Stahl"); rrkoerper(p,c,.186,.176,.05,[(.853,.99),(.905,.99),(.925,.955),(.932,.90)],"M_StahlDunkel")
        dreher(p,c,X,Y,Z,[(.108,.9315),(.108,.940),(.103,.945),(.090,.945),(.084,.940),(.080,.925)],m,36); dreher(p,c,X,Y,Z,[(.0835,.934),(0,.9335)],"M_Schwarz",30)
        def tuer_(s):
            f=Y*s; o=c+f*.176; u=X*s; [p.fbox(o,u,Z,f,a,b,"M_Schwarz",0) for a,b in (((-.128,.10,-.001),(-.125,.80,.0006)),((.125,.10,-.001),(.128,.80,.0006)),((-.128,.797,-.001),(.128,.80,.0006)),((-.128,.10,-.001),(.128,.103,.0006)))]
            p.fbox(o,u,Z,f,(-.05,.735,0),(.05,.748,.014),"M_StahlDunkel",.003); p.cyl(o+u*.095+Z*.74,o+u*.095+Z*.74+f*.004,.010,18,"M_StahlDunkel"); p.fbox(o,u,Z,f,(-.045,.56,0),(.045,.65,.002),m,.001)
        nah(p,lambda:[tuer_(s) for s in (-1,1)])
    p.col_box((x-.6,y-.18,z),(x+.6,y+.18,z+.95))
# ---------------------------------------------------------------- shelf goods
_kiste=kiste
def kiste(p,x,y,z,w,d,h,m):
    _kiste(p,x,y,z,w,d,h,m); o=(x,y,z)
    def f():
        [p.cyl((x+a*(w/2-.004),y+b*(d/2-.004),z),(x+a*(w/2-.004),y+b*(d/2-.004),z+h),.010,12,m) for a in (-1,1) for b in (-1,1)]
        for g in (-1,1):
            for q in range(5): a=-w/2+w*(q+.5)/5; p.fbox((x+a,y+g*d/2,z),X,Y*g,Z,(-.004,0,.012),(.004,.006,h*.48),m,.001)
            p.fbox((x,y+g*d/2,z),X,Y*g,Z,(-w/2,0,h*.48),(w/2,.007,h*.52),m,.002); p.fbox((x+g*w/2,y,z),Y,X*g,Z,(-.055,0,h*.60),(.055,.002,h*.60+.032),"M_Schwarz",.001); [p.fbox((x+g*w/2,y+a,z),Y,X*g,Z,(-.004,0,.012),(.004,.006,h*.52),m,.001) for a in (-d*.32,0,d*.32)]
    nah(p,f)
def karton(p,x,y,z,w,d,h):
    p.tone=r0.random(); p.fbox((x,y,z),X,Y,Z,(-w/2,-d/2,0),(w/2,d/2,h),"M_Karton",.004); p.tone=.5
    def f():
        p.box((x-w/2+.004,y-.0012,z+h-.0002),(x+w/2-.004,y+.0012,z+h+.0004),"M_StahlDunkel"); p.box((x-w/2+.001,y-.024,z+h+.0002),(x+w/2-.001,y+.024,z+h+.0009),"M_Spanplatte")
        for g in (-1,1): p.box((min(x+g*(w/2+.0008),x+g*w/2),y-.024,z+h-.07),(max(x+g*(w/2+.0008),x+g*w/2),y+.024,z+h-.003),"M_Spanplatte"); p.box((x-w*.30,y+g*d/2-.0008,z+h*.42),(x-w*.30+.10,y+g*d/2+.0008,z+h*.42+.07),"M_Weiss"); p.fbox((x+w*.18,y+g*d/2,z+h*.66),X,Y*g,Z,(-.035,-.001,-.011),(.035,.0007,.011),"M_StahlDunkel",0)
    nah(p,f)
def kanister(p,x,y,z,m):
    """Moulded jerrycan with bridge handle, ribs and screw cap."""
    c=V((x,y,z)); rrkoerper(p,c,.120,.088,.028,[(0,.93),(.012,1.),(.235,1.),(.262,.95),(.282,.80),(.290,.62)],m); p.tube(weich([(x-.015,y,z+.270),(x-.005,y,z+.338),(x+.085,y,z+.330),(x+.104,y,z+.255)],.03),.0135,12,m)
    dreher(p,c+V((-.070,0,.262)),X,Y,Z,[(.030,0),(.030,.018),(.024,.022),(.024,.032)],m,20); dreher(p,c+V((-.070,0,.294)),X,Y,Z,[(.027,0),(.0285,.002),(.0285,.022),(.026,.025),(0,.025)],"M_Schwarz",18)
    nah(p,lambda:[p.fbox(c+Y*g*.088,X,Y*g,Z,(-.085,-.002,.045+q*.028),(.085,.003,.056+q*.028),m,.0015) for g in (-1,1) for q in range(6)])
def dose(p,x,y,z,m,r=.085,h=.24):
    """Tin with rolled rims, lid and wire handle."""
    c=V((x,y,z)); dreher(p,c,X,Y,Z,[(r-.004,0),(r+.002,.002),(r+.002,.007),(r-.002,.010),(r-.002,h-.012),(r+.002,h-.009),(r+.002,h-.002),(r-.004,h),(r-.010,h-.007),(r-.022,h-.007),(r-.026,h-.003),(0,h-.003)],"M_Stahl",30); dreher(p,c,X,Y,Z,[(r-.0008,.030),(r-.0008,h-.035)],m,30)
    nah(p,lambda:(p.tube([(x+(r+.006)*cos(t),y-.018-.05*sin(t),z+h*.80-(r*.95)*sin(t)) for t in [pi*i/14 for i in range(15)]],.0018,6,"M_Stahl"),[p.cyl((x+g*(r-.003),y,z+h*.80),(x+g*(r+.008),y,z+h*.80),.008,12,"M_Stahl") for g in (-1,1)]))
def rad(p,x,y,z,R=.32,b=.21):
    """Lying tyre with tread grooves, side wall ring and disc rim."""
    c=V((x,y,z)); s=[(R*.60,b*.10),(R*.63,.004),(R*.72,.0),(R*.80,.004),(R*.90,.002),(R*.965,.012),(R,b*.20)]; g=[]
    for q in range(4): h=b*(.27+.15*q); g+=[(R,h),(R-.008,h+.003),(R-.008,h+.010),(R,h+.013)]
    dreher(p,c,X,Y,Z,s+g+[(a,b-h) for a,h in reversed(s)],"M_Gummi",40); dreher(p,c,X,Y,Z,[(R*.60,b*.10),(R*.57,b*.12),(R*.54,b*.30),(R*.30,b*.42),(R*.16,b*.42)],"M_Stahl",32); dreher(p,c,X,Y,Z,[(R*.16,b*.60),(R*.30,b*.60),(R*.50,b*.66),(R*.57,b*.88),(R*.60,b*.90)][::-1],"M_Stahl",32); dreher(p,c,X,Y,Z,[(R*.17,b*.40),(R*.17,b*.62)],"M_StahlDunkel",20)
    nah(p,lambda:[p.cyl(c+V((R*.24*cos(t),R*.24*sin(t),b*.60)),c+V((R*.24*cos(t),R*.24*sin(t),b*.60+.003)),R*.026,10,"M_Schwarz") for t in [2*pi*q/5 for q in range(5)]])
def regal(p,o,ax,felder=2,b=1.8,t=.6,h=2.5):
    """Heavy-duty shelf: punched C-posts with foot plates, bracing, step beams with hook plates and safety pins, boards and goods. o = front left foot, back at +Y."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation(o)@Matrix.Rotation(ax,4,"Z"); W=felder*b; SG="M_Verzinkt"
    for i in range(felder+1):
        x=i*b
        for y,g in ((.03,-1),(t-.03,1)):
            p.fbox((x,y,0),X,Y*g,Z,(-.032,.016,.004),(.032,.026,h),SG,.003); [p.fbox((x+q*.032,y,0),Y*g,X*q,Z,(-.030,-.004,.004),(.026,0,h),SG,.001) for q in (-1,1)]; p.fbox((x,y,0),X,Y,Z,(-.06,-.05,0),(.06,.05,.006),SG,.002)
            nah(p,lambda:([p.fbox((x+q*.013,y+g*.026,0),X,Z,Y*g,(-.004,.07+j*.05,-.001),(.004,.092+j*.05,.0004),"M_Schwarz",0) for j in range(int((h-.1)/.05)) for q in (-1,1)],[p.cyl((x+q*.045,y,.006),(x+q*.045,y,.016),.009,6,"M_Stahl") for q in (-1,1)]))
        zz=[.12+.55*j for j in range(5)]
        for j,(a,c) in enumerate(zip(zz,zz[1:])): p.beam((x,.05 if j%2 else t-.05,a),(x,t-.05 if j%2 else .05,c),.020,.030,SG); nah(p,lambda:[p.cyl((x-.018,(.05 if (j%2)==e else t-.05),v),(x+.018,(.05 if (j%2)==e else t-.05),v),.007,6,"M_Stahl") for e,v in ((1,a),(0,c))])
    for i in range(felder):
        for l,z in enumerate((.12,.72,1.32,1.92)):
            for y,g in ((.022,-1),(t-.022,1)):
                p.fbox((i*b,y,z),X,Y*g,Z,(.034,-.020,-.095),(b-.034,.020,-.012),"M_Orange",.006); p.fbox((i*b,y,z),X,Y*g,Z,(.034,-.002,-.012),(b-.034,.020,.004),"M_Orange",.003)
                for a in (.036,b-.036): s=1 if a<1 else -1; p.fbox((i*b+a,y,z),X*s,Y*g,Z,(-.002,-.024,-.135),(.004,.026,.045),"M_Orange",.0015); nah(p,lambda:(p.fbox((i*b+a,y,z),X*-s,Y*g,Z,(-.004,.024,-.13),(.050,.0275,.04),"M_Orange",.001),p.cyl((i*b+a-s*.03,y+g*.0275,z+.01),(i*b+a-s*.03,y+g*.032,z+.01),.006,10,"M_Stahl")))
            p.tone=r0.random(); p.fbox((i*b,0,z),X,Y,Z,(.036,.004,.004),(b-.036,t-.004,.022),"M_Spanplatte",.001); p.tone=.5; zz=z+.022; art=(i*3+l*2)%5
            if art==0: [kiste(p,i*b+.36+q*.54,t/2,zz,.46,.42,.26,("M_WegBlau","M_StahlDunkel","M_Rot")[q%3]) for q in range(3)]
            elif art==1:
                x=i*b+.10
                while x<i*b+b-.42: w=r0.uniform(.28,.46); karton(p,x+w/2,t/2+r0.uniform(-.03,.03),zz,w,r0.uniform(.34,.46),r0.uniform(.18,.40)); x+=w+r0.uniform(.02,.07)
            elif art==2: [kanister(p,i*b+.25+q*.30,t/2+r0.uniform(-.05,.05),zz,("M_Rot","M_WegBlau","M_Gelb")[(q+i)%3]) for q in range(5)]
            elif art==3: [rad(p,i*b+.45+q*.78,t/2+.0,zz+r*.18,.28,.175) for q in range(2) for r in range(2)]
            elif art==4: karton(p,i*b+.38,t/2,zz,.5,.44,.30); karton(p,i*b+.36,t/2,zz+.30,.36,.34,.16); [dose(p,i*b+.85+q*.2,t/2+r0.uniform(-.04,.04),zz,("M_WegBlau","M_Weiss","M_Gelb")[q%3]) for q in range(4)]
    p.col_box((-.03,0,0),(W+.03,t,h)); p.M=M0
def leicht(tu,box):
    """Full detail near, one plain box in the far model. box(args) = (corner a, corner b, material)."""
    def f(p,x,y,z,*r,**k):
        if p._f==0: A,B_,m=box(*r,**k); fern(p,lambda:p.box((x+A[0],y+A[1],z+A[2]),(x+B_[0],y+B_[1],z+B_[2]),m))
        nah(p,lambda:tu(p,x,y,z,*r,**k))
    return f
kiste=leicht(kiste,lambda w,d,h,m:((-w/2,-d/2,0),(w/2,d/2,h*.9),m)); karton=leicht(karton,lambda w,d,h:((-w/2,-d/2,0),(w/2,d/2,h),"M_Karton")); kanister=leicht(kanister,lambda m:((-.12,-.085,0),(.12,.085,.29),m))
dose=leicht(dose,lambda m,r=.085,h=.24:((-r*.9,-r*.9,0),(r*.9,r*.9,h),m)); rad=leicht(rad,lambda R=.32,b=.21:((-R*.88,-R*.88,0),(R*.88,R*.88,b),"M_Gummi"))
# ---------------------------------------------------------------- workbench
def schraubschluessel(p,o,L):
    """Combination spanner hanging down from o (on the wall, normal -Y)."""
    o=V(o); r=.010+L*.045; torus(p,o-Y*.006,X,Z,r,.0042,"M_Stahl",22,8); p.fbox(o,X,Z,-Y,(-.0065,-L+r,.003),(.0065,-r,.009),"M_Stahl",.002); c=o-Z*(L+.002); [p.fbox(c,(X+Z*.27).normalized(),(Z-X*.27).normalized(),-Y,(g*r*.52-.0042,-r*1.25,.002),(g*r*.52+.0042,r*.30,.010),"M_Stahl",.002) for g in (-1,1)]; p.fbox(c,X,Z,-Y,(-r*.85,r*.10,.002),(r*.85,r*.72,.010),"M_Stahl",.003)
def schraubstock(p,o,f):
    """Bench vice, jaws open towards f."""
    o=V(o); s=f.cross(Z); dreher(p,o,X,Y,Z,[(.085,0),(.085,.016),(.078,.020),(.055,.024),(.050,.050)],"M_WegBlau",30); p.fbox(o,s,f,Z,(-.055,-.14,.045),(.055,.03,.115),"M_WegBlau",.012); p.fbox(o,s,f,Z,(-.034,.02,.052),(.034,.17,.090),"M_WegBlau",.005)
    p.fbox(o,s,f,Z,(-.065,-.005,.085),(.065,.032,.155),"M_WegBlau",.010); p.fbox(o,s,f,Z,(-.065,.075,.052),(.065,.115,.155),"M_WegBlau",.010); [p.fbox(o,s,f,Z,(-.066,a,.128),(.066,b,.156),"M_Stahl",.002) for a,b in ((.032,.040),(.067,.075))]; p.fbox(o,s,f,Z,(-.045,-.14,.115),(.045,-.06,.128),"M_Stahl",.004)
    p.cyl(o+f*.11+Z*.075,o+f*.225+Z*.075,.013,18,"M_Stahl"); p.cyl(o+f*.195+Z*.075,o+f*.222+Z*.075,.019,20,"M_Stahl"); h=o+f*.209+Z*.075; p.cyl(h-s*.11,h+s*.11,.0055,10,"M_Stahl"); [p.cyl(h+s*g*.108,h+s*g*.122,.0095,12,"M_Stahl") for g in (-1,1)]
def werkzeug(p,y,yw):
    """Tools on the perforated wall."""
    for j in range(9): x=.16+j*.095; schraubschluessel(p,(x,y,1.98),.13+j*.016); p.cyl((x,yw,1.982),(x,yw-.022,1.982),.003,8,"M_Stahl")
    x0=1.12
    for j in range(6):
        x=x0+j*.075; c=V((x,yw-.032,1.98)); m=("M_Rot","M_Gelb","M_WegBlau")[j%3]; dreher(p,c,X,Y,-Z,[(0,-.004),(.009,-.003),(.0135,.004),(.0150,.02),(.0125,.045),(.0145,.075),(.0105,.098),(.0045,.102),(.0032,.106),(.0032,.20+j*.012),(0,.203+j*.012)],m if j else "M_Schwarz",14); p.fbox((x,yw,1.905),X,Y,Z,(-.018,-.034,0),(.018,0,.003),"M_Stahl",.001)
    for j,(h_,g) in enumerate(((.30,.055),(.34,.065),(.27,.045))):
        x=.24+j*.24; c=V((x,yw-.028,1.62)); p.fbox(c,X,Z,-Y,(-.012,-h_,-.009),(.012,.01,.009),"M_Holz",.006); p.fbox(c,X,Z,-Y,(-g,-.004,-.013),(g*.55,.028,.013),"M_StahlDunkel",.005); dreher(p,c+V((g*.55,0,.012)),Y,Z,X,[(.0115,0),(.0115,.004),(.0155,.008),(.0155,.022),(.0130,.025),(0,.025)],"M_StahlDunkel",16); [p.cyl((x+e*.022,yw,1.612),(x+e*.022,yw-.05,1.612),.0035,8,"M_Stahl") for e in (-1,1)]
    for j in range(3):                                                         # pliers
        c=V((1.16+j*.13,yw-.016,1.60)); m=("M_Rot","M_WegBlau","M_Orange")[j]; p.cyl(c+Y*.007,c-Y*.007,.013,18,"M_Stahl")
        for g in (-1,1): p.tube(weich([c+V((g*.004,0,-.008)),c+V((g*.020,0,-.05)),c+V((g*.026,0,-.10)),c+V((g*.018,0,-.155))],.03),.0068,10,m); p.fbox(c,(X-Z*g*.10).normalized(),(Z+X*g*.10).normalized(),-Y,(g*.0055-.0055,.004,-.006),(g*.0055+.0055,.058-.006*j,.006),"M_Stahl",.002)
def werkbank(p,o,ax,w,sch=1):
    """Workbench with beech top, drawer cabinets, vice and a perforated tool wall. o = front left corner, back at local +Y."""
    M0=p.M.copy(); p.M=M0@Matrix.Translation(o)@Matrix.Rotation(ax,4,"Z"); T=.72; yw=T+.03; DK="M_LackSchwarz"
    p.fbox((0,0,.86),X,Y,Z,(0,0,0),(w,T,.045),"M_Holz",.005); p.fbox((0,0,.82),X,Y,Z,(.03,.03,0),(w-.03,.07,.04),DK,.003); p.fbox((0,0,.82),X,Y,Z,(.03,T-.07,0),(w-.03,T-.03,.04),DK,.003)
    for a in (.035,w-.085):
        for c in (.03,T-.08): p.fbox((a,c,0),X,Y,Z,(0,0,.012),(.05,.05,.82),DK,.004); p.cyl((a+.025,c+.025,0),(a+.025,c+.025,.014),.032,18,"M_Gummi")
        p.fbox((a,0,.14),X,Y,Z,(.005,.08,0),(.045,T-.08,.04),DK,.003)
    p.fbox((0,T-.06,.14),X,Y,Z,(.085,0,0),(w-.085,.03,.04),DK,.003)
    for q in range(sch):
        a=.16 if q==0 else w-.86; p.fbox((a,.05,.20),X,Y,Z,(0,0,0),(.70,T-.12,.62),DK,.005)
        for j,(z0_,h_) in enumerate(((.012,.150),(.168,.150),(.324,.096),(.426,.080),(.512,.080))): p.fbox((a,.05,.20),X,Z,-Y,(.012,z0_,0),(.688,z0_+h_-.006,.018),"M_Rot",.004); p.fbox((a,.032,.20),X,Z,-Y,(.05,z0_+h_-.026,0),(.65,z0_+h_-.014,.012),"M_Stahl",.004)
        nah(p,lambda:p.cyl((a+.66,.030,.775),(a+.66,.026,.775),.010,16,"M_Stahl"))
    p.fbox((0,yw,1.06),X,Z,-Y,(0,0,-.02),(w,1.06,0),"M_Paneel2",.004); nah(p,lambda:[p.fbox((i*.05+.05,yw,1.11+j*.05),X,Z,-Y,(-.0045,-.0045,0),(.0045,.0045,.0004),"M_Schwarz",0) for i in range(int((w-.06)/.05)) for j in range(20)]); y=yw-.006
    nah(p,lambda:werkzeug(p,y,yw)); schraubstock(p,(w-.42,.16,.905),-Y)
    kiste(p,.42,.50,.905,.34,.24,.13,"M_WegBlau"); p.fbox((1.02,.46,.905),X,Y,Z,(-.13,-.06,0),(.13,.06,.09),"M_Rot",.010); p.fbox((1.02,.46,.995),X,Y,Z,(-.125,-.055,.002),(.125,.055,.030),"M_Rot",.010); p.tube(weich([(.94,.46,1.022),(.95,.46,1.062),(1.09,.46,1.062),(1.10,.46,1.022)],.02),.006,10,"M_Schwarz"); nah(p,lambda:[p.fbox((1.02+g*.085,.40,.99),X,Z,-Y,(-.012,-.02,0),(.012,.02,.006),"M_Stahl",.002) for g in (-1,1)])
    p.col_box((0,0,0),(w,yw,.95)); p.col_box((0,yw-.05,.95),(w,yw+.02,2.12)); p.M=M0
# ---------------------------------------------------------------- line towers: fabrication details, lifting frames, service hatch, cable duct
_joch,_mast=joch,mast
def joch(p,x,zo,g):
    _joch(p,x,zo,g); SG="M_Verzinkt"
    def f():
        for a in (-1,1):
            for y in (-2.35,-1.75,-1.15,1.15,1.75,2.35):
                zu=zo-.62+(abs(y)-.5)/(g-.25)*.38; p.fbox((x+a*.212,y,0),X*a,Y,Z,(0,-.005,zu+.012),(.036,.005,zo-.022),SG,.001)
            p.fbox((x+a*.212,0,zo-.33),Y,Z,X*a,(-.34,-.24,0),(.34,.24,.012),SG,.002); [p.cyl((x+a*.224,b,zo-.33+c),(x+a*.236,b,zo-.33+c),.015,6,SG) for b in (-.28,-.17,.17,.28) for c in (-.18,-.06,.06,.18)]
        for s in (-1,1): [p.cyl((x+a,s*g+b,zo),(x+a,s*g+b,zo+.014),.014,6,SG) for a in (-.21,.21) for b in (-.17,.17)]
    nah(p,f)
def mast(p,boden,kopf,q=1,g=2.9):
    _mast(p,boden,kopf,q,g); SG="M_Verzinkt"; zo=kopf-1.08; H=zo-.62; ra=.40+min(.16,(H-boden)*.012); r=lambda z:ra+(.36-ra)*(z-boden-.23)/(H-boden-.23)
    if q>0:                                                                    # lifting frames above the sheave batteries for changing the rollers
        for s in (-1,1):
            yp=s*(g-.42); zug(p,weich([(0,yp,zo),(0,yp,kopf+1.42),(0,s*(g+.16),kopf+1.42)],.28),eck(.045,.062,.008),X,SG); p.fbox((0,yp,zo),X,Y,Z,(-.11,-.11,0),(.11,.11,.016),SG,.003)
            nah(p,lambda:([p.cyl((a,yp+b,zo+.016),(a,yp+b,zo+.032),.013,6,SG) for a in (-.085,.085) for b in (-.085,.085)],[p.slab([(a*.045,yp-.006,zo+.016),(a*.105,yp-.006,zo+.016),(a*.045,yp-.006,zo+.16)],(0,.012,0),SG) for a in (-1,1)],p.fbox((0,s*g,kopf+1.358),X,Y,Z,(-.035,-.006,-.075),(.035,.006,0),SG,.002),torus(p,(0,s*g,kopf+1.262),X,Z,.030,.008,"M_Stahl",20,10)))
    def f():
        ring_=lambda z,h_,o:dreher(p,V((0,0,z)),X,Y,Z,[(r(z)-.002,-h_),(r(z)+o,-h_*.2),(r(z)+o,h_*.2),(r(z)-.002,h_)],SG,48); ring_(boden+.245,.014,.010); ring_(H-.062,.012,.009)
        z=boden+1.35; R=r(z); e=Y; p.fbox((0,R-.022,z),X,Z,e,(-.17,-.27,0),(.17,.27,.026),SG,.012); p.fbox((0,R+.004,z),X,Z,e,(-.145,-.245,0),(.145,.245,.012),SG,.010); [p.cyl((a*.120,R+.016,z+b*.21),(a*.120,R+.024,z+b*.21),.011,6,"M_Stahl") for a in (-1,1) for b in (-1,0,1)]; p.fbox((0,R+.016,z),X,Z,e,(-.05,-.010,0),(.05,.010,.018),"M_StahlDunkel",.004)      # service hatch
        a=radians(38); u=V((cos(a),sin(a),0)); w=V((-sin(a),cos(a),0)); p.tube([V((0,0,z_))+u*(r(z_)+.045) for z_ in (boden+.55,(boden+H)/2,H-.35)],.021,12,"M_Verzinkt")                                       # cable duct with clamps
        for i in range(max(2,int((H-boden-1.)/1.4))): z_=boden+.8+i*1.4; c=V((0,0,z_))+u*(r(z_)+.045); p.fbox(c,w,Z,u,(-.034,-.016,-.05),(.034,.016,-.022),SG,.002); p.fbox(c,w,Z,u,(-.034,-.012,.020),(.034,.012,.026),SG,.002); [p.cyl(c+w*g_*.028+u*.026,c+w*g_*.028+u*.033,.006,6,"M_Stahl") for g_ in (-1,1)]
        c=V((0,0,boden+.62))+u*(r(boden+.6)+.05); p.fbox(c,w,Z,u,(-.10,-.13,-.035),(.10,.13,.075),"M_Paneel2",.010); p.fbox(c+u*.075,w,Z,u,(-.086,-.116,0),(.086,.116,.006),"M_Paneel2",.003); [schraube(p,c+u*.081+w*x_*.074+Z*y_*.104,u,.007) for x_ in (-1,1) for y_ in (-1,1)]
        v=V((cos(-.9),sin(-.9),0)); zug(p,weich([v*(r(boden+.55)+.004)+Z*(boden+.55),v*(ra+.012)+Z*(boden+.34),v*(ra+.34)+Z*(boden+.24),v*(ra+.42)+Z*(boden+.184)],.06),eck(.018,.0022,.0006),Z.cross(v),"M_Stahl"); p.cyl(v*(ra-.0)+Z*(boden+.50),v*(ra+.022)+Z*(boden+.50),.010,6,"M_Stahl")    # earthing strap
        c=V((-.24,1.1,zo+1.0)); p.cyl(c,c+Z*.62,.014,12,SG); dreher(p,c+Z*.62,X,Y,Z,[(.020,0),(.020,.05),(.012,.056),(0,.056)],"M_StahlDunkel",16)                                      # wind gauge
        for i in range(3):
            t=2*pi*i/3; d=V((cos(t),sin(t),0)); h_=c+Z*.655; p.cyl(h_,h_+d*.075,.0028,8,"M_Stahl"); s_=d.cross(Z); dreher(p,h_+d*.098,d,Z,s_,[(.026,0),(.0245,-.009),(.019,-.018),(.010,-.0245),(0,-.026)],"M_Schwarz",16); dreher(p,h_+d*.098,d,Z,s_,[(.026,0),(.022,-.010),(0,-.022)][::-1],"M_Schwarz",16)
    nah(p,f)
def lichtmast(p,x,y,z,arme,h_=7.):
    """Tapered steel lamp post with flush service door and slim LED heads with cooling fins."""
    o=V((x,y,z)); dreher(p,o,X,Y,Z,[(.19,0),(.19,.016),(.185,.02),(.092,.022),(.088,.05),(.086,.06),(.052,h_-.02),(.046,h_),(0,h_+.004)],"M_LackSchwarz",26); p.col_box((x-.1,y-.1,z),(x+.1,y+.1,z+h_))
    def f():
        for i in range(4): t=pi/4+pi/2*i; c=o+V((.143*cos(t),.143*sin(t),.02)); p.cyl(c,c+Z*.005,.024,18,"M_Stahl"); p.cyl(c+Z*.005,c+Z*.022,.015,6,"M_Stahl"); p.cyl(c+Z*.022,c+Z*.040,.0085,10,"M_Stahl")
        p.fbox((x,y-.074,z+.82),X,Z,-Y,(-.034,-.17,0),(.034,.17,.012),"M_LackSchwarz",.004); [p.cyl((x,y-.086,z+.82+q),(x,y-.089,z+.82+q),.009,16,"M_Stahl") for q in (-.14,.14)]
    nah(p,f)
    for d in arme:
        d=V((*d,0)); s=Z.cross(d); a=o+Z*(h_-.10); p.tube(weich([a,a+d*.28+Z*.07,a+d*.78+Z*.10],.2),.024,14,"M_LackSchwarz"); c=a+d*.72+Z*.10; p.fbox(c,d,s,Z,(0,-.045,-.028),(.14,.045,.030),"M_LackSchwarz",.010); p.fbox(c,d,s,Z,(.10,-.15,-.024),(.74,.15,.014),"M_LackSchwarz",.010); p.fbox(c,d,s,Z,(.14,-.125,-.0265),(.70,.125,-.023),"M_LichtWeiss",0)
        nah(p,lambda:[p.fbox(c,d,s,Z,(.16,-.12+i*.024,.014),(.68,-.115+i*.024,.034),"M_LackSchwarz",.001) for i in range(11)])
