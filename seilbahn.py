# Ropeway parts, executed by moderne_stationen.py: cabin, hanger, line tower, sunken cabin lane with platform edge, control room, screens.
# Cabin frame: origin = rope centre at the grip, X = travel direction, Y = across (doors at -Y), Z up.
SEIL=4.20; GRUBE=-.30                                                         # rope height and lane level relative to the platform
GA,GB,GN,GL=.99,1.075,2.35,1.0; GZ=-3.265                                     # cabin: half width, half height, superellipse exponent, half length, centre height
def zug(p,pts,prof,seit,m,smooth=False,zu=True,skal=None):
    """Sweep of a closed 2D profile (a along seit, b along the third axis) through points."""
    pts=[V(q) for q in pts]; R=[]; seit=V(seit)
    for i,q in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); b=d.cross(seit).normalized(); a=b.cross(d).normalized(); f=skal[i] if skal else 1.
        R.append((p.verts([q+a*x*f+b*y*f for x,y in prof]),q))
    n=len(prof)
    for (A,qa),(B,qb) in zip(R,R[1:]):
        for k in range(n):
            j=(k+1)%n; c=sum((p.l[i] for i in (A[k],A[j],B[j],B[k])),V())/4; p.face((A[k],A[j],B[j],B[k]),m,c-(qa+qb)/2,None,smooth)
    if zu: p.face(R[0][0],m,pts[0]-pts[1]); p.face(R[-1][0],m,pts[-1]-pts[-2])
def rund(r,n=10): return [(r*cos(2*pi*i/n),r*sin(2*pi*i/n)) for i in range(n)]
def eck(a,b,f=.012): return [(-a+f,-b),(a-f,-b),(a,-b+f),(a,b-f),(a-f,b),(-a+f,b),(-a,b-f),(-a,-b+f)]
def EL(t,f=1.):
    c,s=cos(t),sin(t); g=lambda v:math.copysign(abs(v)**(2/GN),v); return (GA*g(c)*f,GZ+GB*g(s)*f)
def haut(p,g0,g1,y0,y1,m,off=0.,dick=.035,seg=5.):
    """Patch of the cabin barrel between two angles in degrees; opaque patches get thickness."""
    n=max(1,round(abs(g1-g0)/seg)); T=[radians(g0+(g1-g0)*i/n) for i in range(n+1)]
    def ring(o,y): return p.verts([(x*(1+o),y,GZ+(z-GZ)*(1+o)) for x,z in (EL(t) for t in T)])
    A,B=ring(off,y0),ring(off,y1); C_,D=(ring(off-dick,y0),ring(off-dick,y1)) if dick else (0,0)
    for i in range(n):
        x,z=EL((T[i]+T[i+1])/2); o=V((x/GA**2,0,(z-GZ)/GB**2)); p.face((A[i],A[i+1],B[i+1],B[i]),m,o,None,True)
        if dick: p.face((C_[i],C_[i+1],D[i+1],D[i]),m,-o,None,True)
TB,TH=.47,.44                                                                 # half doorway width, travel of one door leaf
def kissen(p,o,dx,dz,b,phi,m="M_Polster",r=3.2):
    """Upholstered pad, soft edges on all sides. o = centre, length b along Y, tilted by phi in the XZ plane."""
    q=[]
    for i in range(20):
        t=2*pi*i/20; g=lambda v:math.copysign(abs(v)**(2/r),v); x,z=dx*g(cos(t)),dz*g(sin(t)); q.append((x*cos(phi)-z*sin(phi),-(x*sin(phi)+z*cos(phi))))
    o=V(o); E_=((-.5,.80),(-.485,.93),(-.44,1.),(.44,1.),(.485,.93),(.5,.80)); zug(p,[o+Y*b*u for u,_ in E_],q,X,m,True,True,[f for _,f in E_])
def polster(p,o,a,b,n,w,d,h,teilung=True):
    """Upholstered pad as a real surface: raised side bolsters, sewn channels, welt and single stitches. a = across, b = depth, n = out of the pad."""
    o,a,b,n=V(o),V(a).normalized(),V(b).normalized(),V(n).normalized(); ff=p._f; g=lambda e,q:math.exp(-(e/q)**2)
    sg=lambda x:math.copysign(1,x)
    half=(0,.16,.32,.43,.485,.52,.555,.61,.72,.82,.90,.955,.985,1.) if teilung else (0,.3,.6,.8,.9,.96,1.); qt=(0,.12,.22,.29,.33,.37,.46,.60,.74,.85,.92,.965,.99,1.) if teilung else (0,.3,.6,.8,.9,.96,1.)
    S_=[-x for x in reversed(half[1:])]+list(half); T_=[-x for x in reversed(qt[1:])]+list(qt)
    def hoch(s,t):
        z=h*((1-abs(s)**9)*(1-abs(t)**9))**.5+.010*(1-s*s)*(1-t*t)
        if teilung:
            k=min(1,max(0,(abs(s)-.52)/.2)); z+=.016*k*k*(3-2*k)*(1-abs(s)**9)**.5*(1-abs(t)**9)**.5-.010*g((abs(s)-.52)*w,.0045)*(1-t**8)
            if abs(s)<.53: z-=.007*sum(g((t-q)*d,.0045) for q in (-.33,.33)); z+=.0012*sin(s*w*210+t*3)*g(min(abs(t-.33),abs(t+.33))*d,.02)                    # small puckers along the seams
        return max(z,0.)
    pt=lambda s,t,dz=0.:o+a*w*s*(1-.06*t**6)+b*d*t*(1-.06*s**6)+n*(hoch(s,t)+dz)
    p._f=1; G=[[p.verts([pt(s,t)])[0] for t in T_] for s in S_]
    for i in range(len(S_)-1):
        for j in range(len(T_)-1):
            s,t=(S_[i]+S_[i+1])/2,(T_[j]+T_[j+1])/2; q=((i,j),(i+1,j),(i+1,j+1),(i,j+1)); p.face([G[x][y] for x,y in q],"M_Stoff" if teilung and abs(s)<.52 else "M_StoffSeite",n+a*s*.5+b*t*.5,[(S_[x]*w+.5,T_[y]*d+.5) for x,y in q],True)
    if teilung:
        R=[]
        for i in range(37): t=2*pi*i/36; f=lambda v:sg(v)*abs(v)**.28*.968; R.append(pt(f(cos(t)),f(sin(t)),.0005))
        p.tube(R,.0034,6,"M_StoffSeite")
        def stich(s0,t0,s1,t1):
            q0,q1=pt(s0,t0,.0004),pt(s1,t1,.0004); u=(q1-q0).normalized(); v=n.cross(u).normalized()*.0011; m_=(q0+q1)/2; i0,i1,l,r_,o_=p.verts([q0,q1,m_+v,m_-v,m_+n*.0014])
            for x in ((i0,l,o_),(i0,o_,r_),(i1,o_,l),(i1,r_,o_)): p.face(x,"M_Naht",n)
        L=2*d*.86; k=int(L/.013)
        for s in (-.555,.555):
            for i in range(k): t=-.86+1.72*i/k; stich(s,t,s,t+.0085/d)
        k=int(2*w*.46/.013)
        for q in (-.33,.33):
            for i in range(k): s=-.46+.92*i/k; stich(s,q+.0065/d,s+.0085/w,q+.0065/d)
    p._f=ff; k=(len(p.v),len(p.f),len(p.m)); ls=[p.v,p.l,p.t,p.f,p.m,p.uv,p.sm]; ln=[len(x) for x in ls]; p._f=-1                          # far model: plain block
    p.fbox(o,a,b,n,(-w*.96,-d*.96,0),(w*.96,d*.96,h),"M_StoffSeite",0); p._f=ff
    for x,m in zip(ls,ln): del x[m:]
def schale(p,o,a,b,n,w,d,r,prof,m,form=None,keder=None,naht=None):
    """Upholstery or moulded shell from rounded-rectangle rings. prof = (inset, height); form(u,v) = extra height in metres; keder = inset of the red piping."""
    o,a,b,n=V(o),V(a).normalized(),V(b).normalized(),V(n).normalized(); fest_=form is None; form=form or (lambda u,v:0.)
    def ring(i,z,fein=1):
        hw,hd=w-i,d-i; q=min(max(r-i,.010),hw-.001,hd-.001); P=[]
        for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            E_=[(sx*(hw-q)+q*cos(pi/2*(k+j/6)),sy*(hd-q)+q*sin(pi/2*(k+j/6))) for j in range(7)]; nx=((-1,1),(-1,-1),(1,-1),(1,1))[k]; z_=(nx[0]*(hw-q)+q*cos(pi/2*(k+1)),nx[1]*(hd-q)+q*sin(pi/2*(k+1)))
            P+=E_+[(E_[-1][0]+(z_[0]-E_[-1][0])*j/6,E_[-1][1]+(z_[1]-E_[-1][1])*j/6) for j in range(1,6)]
        return [(o+a*u+b*v+n*(z+form(u,v)),(u,v)) for u,v in P]
    R=[ring(i,z) for i,z in prof]; I=[p.verts([q for q,_ in x]) for x in R]; k_=len(I[0])
    for x,y,rx,ry in zip(I,I[1:],R,R[1:]):
        for j in range(k_):
            l=(j+1)%k_; u,v=rx[j][1]; uv=[(c[1][0]+.5,c[1][1]+.5) for c in (rx[j],rx[l],ry[l],ry[j])]; p.face((x[j],x[l],y[l],y[j]),m,n*.6+a*u/w+b*v/d,uv,True)
    weich=m in ("M_Leder","M_StoffSeite","M_Gummi") or not fest_; p.face(I[-1] if weich else p.verts([q for q,_ in R[-1]]),m,n,[(q[1][0]+.5,q[1][1]+.5) for q in R[-1]],weich)        # hard panels keep a truly flat face
    A,rz=I[0],prof[0][1]; W_=[uv_ for _,uv_ in R[0]]                                                  # closed back, follows the form of the shell
    for g in (.72,.42,.14):
        Q=[(u*g,v*g) for u,v in W_]; B_=p.verts([o+a*u+b*v+n*(rz+form(u,v)) for u,v in Q])
        for j in range(k_): l=(j+1)%k_; p.face((A[j],A[l],B_[l],B_[j]),m,-n,[(c[0]+.5,c[1]+.5) for c in (W_[j],W_[l],Q[l],Q[j])] if g==.72 else None,True)
        A=B_
    p.face(A,m,-n,None,True)
    ff=p._f; p._f=1
    if keder:
        q=[c for c,_ in ring(keder[0],keder[1])]; p.tube(q+q[:1],.0021,6,"M_Naht")
    if naht:
        q=[c for c,_ in ring(naht[0],naht[1])]; L=0.
        for x,y in zip(q,q[1:]+q[:1]):
            e=(y-x).length; t_=e_=(y-x)/max(e,1e-6)
            while L<e: p.beam(x+t_*L,x+t_*min(L+.0055,e),.0011,.0011,"M_StoffSeite"); L+=.0085
            L-=e
    p._f=ff
def sitz(p,y,s,FZ):
    """One seat after the photo: black moulded tray with raised rear lip, thick leather cushion with red piping, separate back pad in its own shell."""
    SW="M_Paneel4"; o=V((s*.672,y,FZ+.365)); b=V((s*.997,0,-.055)); n=V((s*.055,0,.998)); sm=lambda t:(lambda q:q*q*(3-2*q))(min(1,max(0,t)))
    f0=p._f; fern(p,lambda:(p.fbox(o,Y,b,n,(-.165,-.21,-.03),(.165,.21,.065),"M_Leder",0),p.fbox((s*.89,y,FZ+.665),Y,V((s*.12,0,.993)),V((-s*.993,0,.12)),(-.165,-.125,-.02),(.165,.125,.04),"M_StoffSeite",0))); p._f=1
    hin=lambda u,v:.052*sm((v-.135)/.075)-.018*sm((-v-.12)/.10)
    schale(p,o,Y,b,n,.173,.222,.050,[(.030,-.040),(.006,-.030),(0,-.014),(0,.012),(.003,.018),(.009,.020),(.013,.015),(.015,.004)],SW,hin)
    sat=lambda u,v:.010*(1-(u/.165)**2)*(1-(v/.21)**2)-.034*sm((-v-.10)/.11)-.005*math.exp(-(u/.07)**2-((v-.03)/.10)**2)+.030*sm((v-.10)/.10)+.0009*sin(u*55+v*31)*sin(v*47-u*12)
    schale(p,o-b*.004,Y,b,n,.163,.205,.052,[(.010,.0),(.001,.012),(0,.030),(.0015,.045),(.006,.054),(.013,.0585),(.0175,.0580),(.0205,.0555),(.0235,.0585),(.030,.0625),(.045,.066),(.070,.0685),(.100,.070),(.130,.0705),(.153,.0705)],"M_Leder",sat,(.0205,.0582),(.0275,.0617))
    up,vo=V((s*.12,0,.993)),V((-s*.993,0,.12)); q=V((s*.905,y,FZ+.665)); rund_=lambda u,v:-.020*(u/.16)**2
    schale(p,q,Y,up,vo,.1755,.135,.060,[(.030,-.022),(.006,-.016),(0,-.004),(0,.016),(.004,.023),(.011,.025),(.017,.021),(.019,.010)],SW,lambda u,v:rund_(u,v)+.010*sm((v-.07)/.05))
    schale(p,q-up*.004,Y,up,vo,.146,.104,.052,[(.006,.006),(0,.018),(.001,.030),(.005,.037),(.010,.0395),(.0135,.0375),(.0165,.0400),(.024,.0435),(.040,.0465),(.065,.048),(.094,.0485)],"M_StoffSeite",rund_,(.0135,.0392))
    for e in (-.045,0,.045): p.fbox(q-vo*.021,Y,up,-vo,(e-.004,-.075,-.004),(e+.004,.070,.004),SW,.002)
    [schraube(p,q+Y*e+up*g-vo*(.0225+.020*(e/.16)**2),-vo) for e in (-.09,.09) for g in (-.045,.0)]
    ff=f0
    for e in (-.09,.09): p.tube([o+Y*e+b*.10-n*.036,o+Y*e+b*.150-n*.030,o+Y*e+b*.178+n*.01,q+Y*e-up*.12-vo*.024,q+Y*e-up*.03-vo*.026],.011,8,"M_StahlDunkel")          # steel arms from the seat to the back pad
    for e in (-.12,.12): p.cyl(o+Y*e-b*.05-n*.055,o+Y*e-b*.05-n*.040,.014,6,"M_Stahl")
    p._f=ff
def riffelblech(p,x0,x1,y0,y1,z,t=.050):
    """Chequer plate with real raised bars, groups of three turned by 90 degrees."""
    ff=p._f; p._f=1; nx,ny=int((x1-x0)/t),int((y1-y0)/t)
    for i in range(nx):
        for j in range(ny):
            c=V((x0+(i+.5)*t,y0+(j+.5)*t,z)); d=V((1,1,0)).normalized() if (i+j)%2 else V((1,-1,0)).normalized(); q=Z.cross(d)
            if abs(c.x)<SKI_B+.02: continue
            for k in (-1,0,1):
                m=c+q*k*.0125; I=p.verts([m-d*.017,m+q*.0032,m+d*.017,m-q*.0032,m-d*.009+Z*.0018,m+d*.009+Z*.0018])
                for f_,o in (((0,1,4),q),((1,5,4),q),((1,2,5),q),((0,4,3),-q),((3,4,5),-q),((3,5,2),-q)): p.face([I[g] for g in f_],"M_StahlDunkel",o+Z)
    p._f=ff
def aussen(p,LK,SW):
    """Fine exterior: screws of the end rings, roof ribs, body joints, skids under the floor."""
    for x in (-.32,.32): p.fbox((x,0,GZ-GB-.004),X,Y,Z,(-.035,-.86,-.02),(.035,.86,.03),SW,.01)
SKI_B,SKI_D,SKI_T=.135,.19,.125; SKI_Y=[-GL+.07+SKI_D*(i+.5) for i in range(10)]              # half strip width, spacing, socket depth, socket centres
def ski(p):
    """A pair of skis with bindings and poles, standing upright; origin = tails in the socket, bases together."""
    L=1.66; n=30; W=lambda f:.5*(.098-.030*sin(pi*min(1,f/.9))+(.012 if f>.55 else 0)*min(1,(f-.55)/.3))*(1. if .02<f<.93 else max(.12,math.sqrt(max(0,1-((f-.93)/.07)**2))) if f>=.93 else .9); B_=lambda f:.055*max(0,(f-.88)/.12)**2+.006*sin(pi*f)
    for s in (-1,1):
        Q=[(W(i/n),L*i/n,s*(.004+B_(i/n)),.0035+.0085*sin(pi*min(.97,max(.03,i/n)))) for i in range(n+1)]
        for (w0,z0,y0,d0),(w1,z1,y1,d1) in zip(Q,Q[1:]):
            m="M_Rot" if .30<z0/L<.36 or z0/L>.84 else "M_LackSchwarz"; p.poly([(-w0,y0+s*d0,z0),(w0,y0+s*d0,z0),(w1,y1+s*d1,z1),(-w1,y1+s*d1,z1)],m,Y*s); p.poly([(-w0,y0,z0),(w0,y0,z0),(w1,y1,z1),(-w1,y1,z1)],"M_Schwarz",-Y*s)
            for g in (-1,1): p.poly([(g*w0,y0,z0),(g*w0,y0+s*d0,z0),(g*w1,y1+s*d1,z1),(g*w1,y1,z1)],"M_Stahl",X*g)
        for z0,z1,h in ((.50,.62,.040),(.80,.90,.045)): p.fbox((0,s*.020,0),X,Z,Y*s,(-.028,z0,0),(.028,z1,h),"M_Schwarz",.008); p.fbox((0,s*.020,0),X,Z,Y*s,(-.018,z0+.02,h),(.018,z1-.02,h+.008),"M_Rot",.003)
        p.fbox((0,s*.020,0),X,Z,Y*s,(-.022,.46,0),(.022,.92,.006),"M_Stahl",.001)
        x=s*.078; p.cyl((x,0,.0),(x,0,1.10),.0045,12,"M_Alublech",.0085); p.cyl((x,0,1.10),(x,0,1.23),.016,16,"M_Schwarz",.014); p.cyl((x,0,1.23),(x,0,1.245),.021,16,"M_Schwarz"); p.cyl((x,0,.135),(x,0,.143),.028,18,"M_Schwarz")
def ansatzpunkte():
    """Named points of the cabin in Unreal units: ski sockets and seats."""
    FZ=GZ-GB+.20; o=[dict(name=f"SKI_{i+1:02d}",ort=[0.,round(-y*100,1),round((FZ-SKI_T)*100,1)],yaw=0.) for i,y in enumerate(SKI_Y)]
    for i in range(10): s=-1 if i<5 else 1; y=-.69+(i%5)*.36; o.append(dict(name=f"SITZ_{i+1:02d}",ort=[round(s*67.2,1),round(-y*100,1),round((FZ+.43)*100,1)],yaw=0. if s<0 else 180.))
    return o
def innen(p,FZ,SW):
    """Interior: rubber floor, light lining, single upholstered seats, grab rails, ceiling with light lines, intercom, screen."""
    HE,AL="M_Paneel4","M_Alublech"; HW=SKI_B
    [p.box((min(x0,x1),-GL,FZ-.05),(max(x0,x1),GL-.03,FZ),"M_Gummi") for x0,x1 in ((-.585,-HW),(HW,.585))]; p.box((-TB,-GL+.02,FZ),(TB,-GL+.07,FZ+.005),AL)
    ff=p._f; zp=FZ+.003; [p.box((min(x0,x1),-GL+.07,FZ),(max(x0,x1),GL-.03,zp),"M_StahlDunkel") for x0,x1 in ((-.585,-HW-.0012),(HW+.0012,.585))]; riffelblech(p,-.55,.55,-.90,.95,zp)
    fern(p,lambda:p.box((-HW,-GL+.07,FZ),(HW,GL-.03,zp),"M_StahlDunkel")); p._f=1; dy=SKI_D; T_=FZ-SKI_T
    for yc in SKI_Y:                                                             # middle strip: ten ski sockets, one per passenger, rubber-lined with polished rims
        ha,hb=.040,.095; K=[]
        for k in range(40):
            t=2*pi*(k+.5)/40; c,s_=cos(t),sin(t); u,v=(hb-ha)*(1 if c>0 else -1)+ha*c,ha*s_; f=min(HW/max(abs(u),1e-6),(dy/2)/max(abs(v),1e-6)); K.append(((u,yc+v),(u*f,yc+v*f)))
        for a_,b_ in zip(K,K[1:]+K[:1]):
            p.poly([(*a_[0],zp),(*b_[0],zp),(*b_[1],zp),(*a_[1],zp)],"M_StahlDunkel",Z); p.poly([(*a_[0],zp),(*b_[0],zp),(*b_[0],T_),(*a_[0],T_)],"M_Gummi",V((-a_[0][0],yc-a_[0][1],0))); p.poly([(*a_[0],T_),(*b_[0],T_),(0,yc,T_)],"M_Gummi",Z)
        for g in ((-HW,-1),(HW,-1),(-HW,1),(HW,1)): q=sorted(K,key=lambda q:(q[1][0]-g[0])**2+(q[1][1]-yc-g[1]*dy/2)**2)[:2]; p.poly([(*q[0][1],zp),(*q[1][1],zp),(g[0],yc+g[1]*dy/2,zp)],"M_StahlDunkel",Z)
        zug(p,[(*a_[0],zp+.0008) for a_ in K+K[:1]],[(-.0010,-.0055),(.0010,-.0055),(.0022,-.0035),(.0022,.0030),(.0006,.0055),(-.0010,.0055)],Z,"M_Stahl",True,False)
    p._f=ff
    for s in (-1,1):
        w=lambda a,b:(a,b) if s>0 else (180-b,180-a)
        haut(p,*w(-52,-27),-.90,.93,HE,-.040,.012,5.); haut(p,*w(43.5,58),-.90,.93,HE,-.042,.012,5.)                       # side lining, light cove
        haut(p,*w(60.6,63.0),-.86,.90,"M_LichtWeiss",-.058,.008,2.); haut(p,*w(58,60.6),-.90,.93,AL,-.050,.010,2.)
        p.fbox((s*.62,.03,FZ+.300),X,Y,Z,(-.030,-.89,-.022),(.030,.89,.022),"M_StahlDunkel",.006); p.fbox((s*.80,.03,FZ+.300),X,Y,Z,(-.025,-.89,-.022),(.025,.89,.022),"M_StahlDunkel",.006); p.box((min(s*.584,s*.589),-.86,FZ+.290),(max(s*.584,s*.589),.92,FZ+.300),"M_LichtWeiss")
        for y in (-.862,-.15,.21,.922): p.slab([(s*x_,y-.007,FZ+z_) for x_,z_ in ((.575,.278),(.575,.312),(.86,.312),(.82,.20),(.70,.13))],(0,.014,0),"M_StahlDunkel")     # cantilever consoles, floor below stays free
        for i in range(5): p.tone=.42+.16*(i%2); sitz(p,-.69+i*.36,s,FZ); p.tone=.5
        z=GZ+.70; x=s*.56; p.tube([(x+s*.07,-.80,z+.10),(x,-.74,z),(x,.78,z),(x+s*.07,.84,z+.10)],.015,12,"M_Stahl")
        for y in (-.30,.36): p.cyl((x,y,z),(x+s*.03,y,z+.17),.011,10,"M_Stahl")
        for y in (-.12,.16,.54): p._f=1; p.fbox((x,y,z),X,Y,Z,(-.018,-.016,-.10),(.018,.016,.018),SW,.004); torus(p,(x,y,z-.148),Y,Z,.052,.0085,SW); p._f=ff
        p.tube([(s*.505,-.845,FZ+.01),(s*.505,-.845,GZ-.05),(s*.535,-.845,GZ+.45),(s*.60,-.845,GZ+.77)],.016,14,"M_Stahl"); p.cyl((s*.505,-.845,FZ),(s*.505,-.845,FZ+.012),.036,20,"M_Stahl")
        p.fbox((s*(TB+.085),-GL+.035,GZ-.02),X,Z,Y,(-.055,-.80,0),(.055,.62,.018),HE,.008)                                   # door posts
    haut(p,63.0,117.0,-.90,.93,"M_LackSchwarz",-.054,.012,3.); p.tube([(-.84,GL-.075,GZ-.30),(.84,GL-.075,GZ-.30)],.020,16,"M_Stahl")
    zd=GZ+GB*.94-.014; p._f=1; [p.box((-.20,-.30+i*.022,zd-.010),(.20,-.290+i*.022,zd),SW) for i in range(12)]; p._f=ff; p.fbox((0,-.18,zd),X,Y,Z,(-.23,-.15,-.004),(.23,.15,.004),AL,.003); p.cyl((0,.40,zd-.028),(0,.40,zd),.048,24,HE,.055); p.cyl((0,.40,zd-.05),(0,.40,zd-.028),.018,20,SW,.036)
    # intercom beside the door, end wall with screen
    o=V((.555,-GL+.055,GZ+.18)); p.fbox(o,X,Z,Y,(-.045,-.10,0),(.045,.10,.012),SW,.004); taster(p,o+V((0,.012,-.060)),-X,Z,Y,"druck","Rot",1.3,schild=False); taster(p,o+V((0,.012,-.012)),-X,Z,Y,"melde","Gruen",.8,an=True,schild=False); p._f=1; [p.cyl(o+V((-.02+i*.01,.012,.035+j*.01)),o+V((-.02+i*.01,.0128,.035+j*.01)),.003,6,"M_Schwarz") for i in range(5) for j in range(4)]; p._f=ff
    q=[(x,GL-.035,z) for x,z in (EL(2*pi*i/64,.915) for i in range(64)) if z<GZ-.40]; p.poly(q,HE,-Y)
    p.fbox((0,GL-.03,GZ+.62),X,Z,-Y,(-.235,-.14,0),(.235,.14,.03),SW,.012); p.poly([(x,GL-.0612,GZ+.62+z) for x,z in ((-.22,-.125),(.22,-.125),(.22,.125),(-.22,.125))],"M_BildschirmLeer",-Y,[(1,0),(0,0),(0,1),(1,1)])
def kabine(p):
    LK,SW,GT="M_LackSchwarz","M_Schwarz","M_GlasGetoent"
    for s in (0,1):                                                             # both curved sides: roof edge, vents, big window, belt, lower window, floor edge
        w=lambda a,b:(a,b) if s==0 else (180-b,180-a)
        for a,b,y0,y1,m,o,dk in ((-24,53,-.94,.94,GT,.002,0),(53,90,-1.,1.,LK,0,.035),(-90,-24,-1.,1.,LK,0,.035),(-24,53,-1.,-.94,LK,0,.035),(-24,53,.94,1.,LK,0,.035)):
            haut(p,*w(a,b),y0,y1,m,o,dk)
        for a in (-24,53): haut(p,*w(a-.35,a+.35),-.945,.945,"M_Gummi",.004,.010,1.)
    T=[2*pi*i/64 for i in range(65)]; pr=[(-.055,-.02),(-.035,.035),(.0,.05),(.045,.035),(.06,-.005),(.05,-.055),(-.045,-.055)]
    for y in (-GL-.01,GL+.01): zug(p,[(EL(t,1.0)[0],y,EL(t,1.0)[1]) for t in T],pr,Y,LK,True,False)                # glossy end rings
    H=[EL(t,.955) for t in T[:-1]]; p.poly([(x,GL+.012,z) for x,z in H],GT,Y); p.poly([(x,GL-.02,z) for x,z in H if z<GZ-.38],SW,-Y); p.poly([(x,GL+.016,z) for x,z in H if z<GZ-.42],LK,Y)
    # door side: fixed glazing beside the opening, slim portal and one head panel that runs into the end ring; the door guide is hidden behind it
    TX,TU_,TO=TB,GZ-.915,GZ+.86; TS_=TO-.016; HK=[EL(2*pi*i/160,.965) for i in range(160)]
    for s in (-1,1):
        q=[(x,-GL-.012,z) for x,z in H if s*x>TX+.03 and z<TS_]; q.sort(key=lambda v:v[2]); xt=max(x for x,z in HK if z>TS_); z0=q[0][2]; p.poly([(s*(TX+.03),-GL-.012,z0),*q,(s*xt,-GL-.012,TS_),(s*(TX+.03),-GL-.012,TS_)],GT,-Y)
        p.box((s*TX-.030,-GL-.03,TU_),(s*TX+.030,-GL+.05,TS_),LK)
        [p.fbox((s*(GA+.012),q,GZ-.02),X*s,Y,Z,(.030,-.022,-.26),(.052,.022,.26),"M_Gummi",.010) for q in (-GL,GL)]                      # slim guide strips on the end rings
        [schraube(p,(s*TX,-GL-.030,GZ+c),-Y,.0038) for c in (-.80,-.40,0,.40,.78)]
    kp=sorted([(x,z) for x,z in HK if z>TO+.004]); xk=max(x for x,z in HK if z>TO); kp=[(-xk,TO),*kp,(xk,TO)]
    p.slab([(x,-GL-.052,z) for x,z in kp],(0,.040,0),LK); p.box((-xk+.02,-GL+.030,TS_),(xk-.02,-GL+.050,TO+.07),LK)
    p._f=1; p.box((-xk+.01,-GL-.050,TO-.003),(xk-.01,-GL-.020,TO),"M_Gummi"); [schraube(p,(x,-GL-.052,TO+.020),-Y,.0040) for x in (-.54,-.36,.36,.54) if abs(x)<xk-.03]; p._f=0
    p.fbox((0,-GL-.052,TO+.034),X,Z,-Y,(-.075,-.0045,0),(.075,.0045,.0015),"M_LichtGruen",0)
    p.fbox((0,-GL-.02,GZ-GB+.16),X,Y,Z,(-.53,-.085,-.05),(.53,.12,.045),LK,.02); [p.box((-.50,-GL-.082+i*.018,GZ-GB+.205),(.50,-GL-.074+i*.018,GZ-GB+.209),"M_Alublech") for i in range(4)]
    aussen(p,LK,SW); FZ=GZ-GB+.20; innen(p,FZ,SW)
    for g in (-27.5,56.5):
        for w_ in (g,180-g):
            t=radians(w_); x,z=EL(t); nn=V((x/GA**2,0,(z-GZ)/GB**2)).normalized(); [schraube(p,V((x,y,z))+nn*.0005,nn,.0042) for y in (-.84,-.56,-.28,0,.28,.56,.84)]
    [schraube(p,(x,-GL-.105,GZ-GB+.160),-Y,.0045) for x in (-.46,-.23,0,.23,.46)]
    # roof frame: two pressed cross members, four red springs
    zt=GZ+GB
    for x in (-.17,.17):
        pf=[(-.86,zt+.02),(.86,zt+.02),(.86,zt+.07),(.55,zt+.10),(.20,zt+.22),(-.20,zt+.22),(-.55,zt+.10),(-.86,zt+.07)]; p.slab([(x-.012,y,z) for y,z in pf],(.024,0,0),LK)
        for y,r in ((-.42,.030),(-.24,.042),(.24,.042),(.42,.030)): p.cyl((x-.0145,y,zt+.09 if abs(y)>.3 else zt+.12),(x+.0145,y,zt+.09 if abs(y)>.3 else zt+.12),r,16,SW)
    for y in (-.62,.62): p.fbox((0,y,zt+.045),X,Y,Z,(-.46,-.05,-.03),(.46,.05,.03),LK,.008)
    for x in (-.38,.38):
        for y in (-.62,.62):
            p.cyl((x,y,zt+.075),(x,y,zt+.092),.072,24,SW); p.cyl((x,y,zt+.09),(x,y,zt+.25),.024,14,SW); p.cyl((x,y,zt+.245),(x,y,zt+.262),.072,24,SW)
            zug(p,[(x+.050*cos(2*pi*i/12),y+.050*sin(2*pi*i/12),zt+.10+.137*i/54) for i in range(55)],rund(.0105,7),Z,"M_Rot",True)
    for y in (-.62,.62):
        s=1 if y>0 else -1; p.fbox((0,y,zt+.283),X,Y,Z,(-.455,-.055,-.021),(.455,.055,.021),LK,.012)
        for x in (-.10,.10): p.beam((x,y,zt+.283),(x,s*.06,zt+.27),.035,.05,LK)
        for x in (-.38,.38): p.cyl((x,y,zt+.303),(x,y,zt+.314),.017,6,"M_Verzinkt")
    # hanger: box-section C arm around the sheaves, bolted flange, damper
    yo=-.40; B=[(0,-.02,-.17),(0,-.12,-.20),(0,-.26,-.27),(0,-.36,-.42),(0,yo,-.62),(0,yo,-1.25),(0,yo+.03,-1.45),(0,yo+.12,-1.64),(0,yo+.25,-1.78),(0,-.02,zt+.30)]
    from mathutils import geometry as _g
    def glatt(P,k=5):
        P=[V(q) for q in P]; Q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
        for i in range(1,len(Q)-2):
            for j in range(k): t=j/k; a,b,c,d=Q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
        return o+[P[-1]]
    G=glatt(B); zug(p,G,eck(.052,.062,.012),X,LK,False,True,[1.15-.25*abs(2*i/(len(G)-1)-1) if 0 else 1. for i in range(len(G))])
    p.cyl((-.30,0,zt+.24),(.30,0,zt+.24),.045,20,"M_Stahl"); p.fbox((0,0,zt+.24),X,Y,Z,(-.10,-.09,-.08),(.10,.09,.09),LK,.015); [p.cyl((x-.02,0,zt+.24),(x+.02,0,zt+.24),.075,20,SW) for x in (-.19,.19)]
    for z in (-.70,-1.18): p.fbox((0,yo,z),X,Y,Z,(-.075,-.085,-.018),(.075,.085,.018),LK,.005); [p.cyl((x,yo+d,z-.034),(x,yo+d,z+.034),.011,6,"M_Verzinkt") for x in (-.055,.055) for d in (-.068,.068)]
    p.cyl((.09,yo+.06,-1.42),(.09,.30,zt+.14),.028,14,SW); p.cyl((.09,yo+.02,-1.34),(.09,.18,zt+.32),.014,12,"M_Stahl"); p.fbox((.07,yo+.02,-1.34),X,Y,Z,(-.03,-.04,-.05),(.04,.04,.05),LK,.008); p.fbox((.07,.30,zt+.13),X,Y,Z,(-.03,-.04,-.06),(.04,.04,.05),LK,.008)
    p.cyl((-.10,0,-.17),(.10,0,-.17),.032,16,"M_Stahl"); p.fbox((0,-.01,-.17),X,Y,Z,(-.07,-.05,-.055),(.07,.05,.05),LK,.012)
    # collision: hollow shell, so that figures can stand inside
    p.col_box((-.62,-GL,FZ-.10),(.62,GL,FZ)); p.col_box((-.75,-GL,zt-.12),(.75,GL,zt+.05))
    for s in (-1,1): p.col_box((min(s*.86,s*1.0),-GL,FZ),(max(s*.86,s*1.0),GL,zt-.2)); p.col_box((min(s*TB,s*.86),-GL-.03,FZ),(max(s*TB,s*.86),-GL+.04,zt-.2)); p.col_box((min(s*.50,s*.86),-.86,FZ+.1),(max(s*.50,s*.86),.92,FZ+.44))
    p.col_box((-.86,GL-.03,FZ),(.86,GL+.03,zt-.12)); p.col_box((-.06,yo-.07,-1.3),(.06,yo+.07,-.45))
def tuer(p,s):
    """One door leaf, closed position; s=-1 left, +1 right."""
    y=-GL-.055; z0,z1=GZ-.90,GZ+.85; a,b=(s*.004,s*(TB+.015)) if s>0 else (s*(TB+.015),s*.004); LK="M_LackSchwarz"
    for q0,q1 in (((a,z0),(a+.045,z1)),((b-.045,z0),(b,z1)),((a+.045,z0),(b-.045,z0+.07)),((a+.045,z1-.05),(b-.045,z1))): p.fbox((0,y,0),X,Z,-Y,(q0[0],q0[1],-.014),(q1[0],q1[1],.014),LK,.004)
    a_,b_=sorted((a,b)); p.poly([(a_+.003,y-.0150,z0+.003),(b_-.003,y-.0150,z0+.003),(b_-.003,y-.0150,z1-.003),(a_+.003,y-.0150,z1-.003)],"M_GlasGetoent",-Y); p.box((s*.0-.006,y-.012,z0+.02),(s*.0+.006,y+.012,z1-.02),"M_Gummi") if s>0 else None
    p._f=1; [(p.box((s*q-.016,y-.006,z1-.004),(s*q+.016,y+.078,z1+.004),"M_Schwarz"),schraube(p,(s*q,y+.014,z1-.030),Y,.0045)) for q in (.06,.17)]; p._f=0          # flat carrier arms under the head panel
    for q0,q1 in (((a+.043,z0+.068),(b-.043,z1-.048)),):             # window gaskets
        for u0,u1 in (((q0[0],q0[1]),(q1[0],q0[1]+.008)),((q0[0],q1[1]-.008),(q1[0],q1[1])),((q0[0],q0[1]),(q0[0]+.008,q1[1])),((q1[0]-.008,q0[1]),(q1[0],q1[1]))): p.box((u0[0],y-.010,u0[1]),(u1[0],y+.010,u1[1]),"M_Gummi")
    p.fbox((s*.026,y+.014,GZ+.05),X,Z,Y,(-.012,-.13,0),(.012,.13,.022),"M_Stahl",.005); p.col_box((a,y-.02,z0),(b,y+.02,z1))
def klemme(p):
    """Detachable grip: body on the rope, jaws, spring pack, running and guide rollers, friction plate. Inner side +Y runs on the station rail."""
    ST_,SW="M_Stahl","M_StahlDunkel"
    p.fbox((0,.02,.0),X,Y,Z,(-.22,-.10,-.11),(.22,.12,-.035),SW,.012); p.fbox((0,.09,.02),X,Y,Z,(-.20,-.035,-.06),(.20,.06,.10),SW,.012); p.fbox((0,-.055,.005),X,Y,Z,(-.13,-.03,-.06),(.13,.022,.035),ST_,.008)
    for x in (-.30,.30): zug(p,[(math.copysign(.20,x),0,-.045),(x*1.15,0,-.040)],eck(.022,.012,.004),Y,ST_)
    for x in (-.09,.09): p.cyl((x,.12,.02),(x,.30,.02),.040,18,"M_Rot"); [p.cyl((x,.13+i*.028,.02),(x,.142+i*.028,.02),.047,18,SW) for i in range(6)]
    p.fbox((0,.31,.02),X,Y,Z,(-.16,-.015,-.06),(.16,.02,.09),SW,.006)
    for x in (-.17,.17): p.cyl((x,.26,.0),(x,.345,.0),.062,24,"M_Gummi"); p.cyl((x,.25,.0),(x,.355,.0),.034,16,ST_)                                                    # running rollers
    p.fbox((0,.28,.135),X,Y,Z,(-.55,-.075,-.008),(.55,.075,.008),"M_Alublech",.004); [p.fbox((x,.22,.09),X,Y,Z,(-.02,-.09,-.03),(.02,.06,.04),SW,.004) for x in (-.15,.15)]
    p.cyl((.24,-.02,-.10),(.24,-.02,-.20),.035,18,"M_Gummi"); p.fbox((0,0,-.16),X,Y,Z,(-.095,-.035,-.06),(-.075,.035,.06),SW,.006); p.fbox((0,0,-.16),X,Y,Z,(.075,-.035,-.06),(.095,.035,.06),SW,.006)
    p.col_box((-.3,-.1,-.11),(.3,.33,.13))
def seillinie(sx,s1,s2):
    """Rope height over local x: slope s1 up to the tower at sx, s2 beyond, rounded over the four metres of the sheaves."""
    n=s1-s2; b=-s1*sx
    def f(x):
        d=x-sx; return b-n/2-(s1+s2)/2*d-n*d*d/8 if abs(d)<2 else (-s1*x if d>0 else b-s2*d)
    return f
def fern(p,tu):
    """Runs tu() for the far model only."""
    ff=p._f; ls=[p.v,p.l,p.t,p.f,p.m,p.uv,p.sm]; ln=[len(x) for x in ls]; p._f=-1; tu(); p._f=ff
    for x,m in zip(ls,ln): del x[m:]
SW_="M_Schwarz"
def weich(pts,cut=.5):
    """Rounds every corner of a polyline with a parabola, so that nothing has a visible kink."""
    P=[V(q) for q in pts]; o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,w=a-b,c-b; lu,lw=u.length,w.length
        if u.normalized().dot(w.normalized())<-.9999999: o.append(b); continue
        k=min(cut,.499*lu,.499*lw); q0,q1=b+u*(k/lu),b+w*(k/lw); m=6 if k>.1 else 2; o+=[q0*(1-t)**2+b*2*t*(1-t)+q1*t*t for t in [h/m for h in range(m+1)]]
    return o+[P[-1]]
def seil(p,pts,r=.0265):
    """Steel rope: one continuous smooth body with six twisted strands along its whole length; far model as round rope."""
    P=weich(pts); D=[0.]
    for a,b in zip(P,P[1:]): D.append(D[-1]+(b-a).length)
    ff=p._f; fern(p,lambda:p.tube([q for k,q in enumerate(P) if k in (0,len(P)-1) or (P[k]-P[k-1]).normalized().dot((P[k+1]-P[k]).normalized())<.9999995],r*.93,8,"M_Seil")); p._f=1
    n=max(2,round(D[-1]/.045)); Q=[]; k=0
    for i in range(n+1):
        l=D[-1]*i/n
        while k<len(P)-2 and D[k+1]<l: k+=1
        Q.append(P[k].lerp(P[k+1],min(1.,(l-D[k])/max(D[k+1]-D[k],1e-9))))
    c,rs=r*.62,r*.38; W_=[radians(f) for f in (-30,-18,-6,6,18)]; prof=[(pi/3*g+f,c*cos(f)+math.sqrt(rs*rs-(c*sin(f))**2)) for g in range(6) for f in W_]; prof=[(t,r-(r-h)*.32) for t,h in prof]; R=[]                    # shallow grooves: reads as a smooth rope from afar
    for i,q in enumerate(Q):
        d=(Q[min(i+1,n)]-Q[max(i-1,0)]).normalized(); a=d.cross(Z).normalized(); b=a.cross(d); w=2*pi*(D[-1]*i/n)/.36; R.append((q,p.verts([q+(a*cos(t+w)+b*sin(t+w))*h for t,h in prof])))
    for (q0,A),(q1,B) in zip(R,R[1:]):
        m=(q0+q1)/2
        for g in range(30): h=(g+1)%30; p.face((A[g],A[h],B[h],B[g]),"M_Seil",(p.l[A[g]]+p.l[B[h]])/2-m,None,True)
    p._f=ff
def loop(r,n=24,W=13.,x0=0.): return [(x0,-r)]+[(W+r*sin(pi*i/n),-r*cos(pi*i/n)) for i in range(n+1)]+[(x0,r)]
def fahrspur(p,F,x0=0.,auf=(3.6,9.6),abzweig=False):
    """Sunken cabin lane: concrete trough, kerbs with steel edge, tactile strip, light line, guide rail, island with gravel. Local frame, opening -X."""
    ra,ri=4.05,1.75; zt=F+GRUBE; A,I=loop(ra,72,13.,x0),loop(ri,72,13.,x0)
    band=lambda P,Q,z,m:[p.poly([(*a,z),(*b,z),(*d,z),(*c,z)],m,Z) for a,b,c,d in zip(P,P[1:],Q,Q[1:])]
    M_=loop(2.9,72,13.,x0); band(A,I,zt,"M_Sichtbeton"); ab=lambda i:abzweig and 1<=i<=27; p.col_box((x0,-4.3,zt-.05),(13.4 if abzweig else 17.3,4.3,zt)); p.col_box((13.4,-1.5,zt-.05),(17.3,4.3,zt)) if abzweig else None
    for P,s,rr in ((A,1,ra),(I,-1,ri)):
        for i,(a,b) in enumerate(zip(P,P[1:])):
            if s>0 and ab(i): continue
            c=V((*a,0))+V((*b,0)); o=V((min(c.x/2,13.),0,0))-c/2; p.poly([(*a,zt),(*b,zt),(*b,F),(*a,F)],"M_Beton",o*s)
        kante=loop(rr+s*.03,72,13.,x0); zug(p,[(*q,F-.012) for q in kante],eck(.045,.018,.004),Z,"M_Stahl") if 0 else [p.beam((*a,F-.02),(*b,F-.02),.07,.05,"M_Stahl") for i,(a,b) in enumerate(zip(kante,kante[1:])) if not(s>0 and ab(i))]
    t0,t1=loop(ra+.10,72,13.,x0),loop(ra+.34,72,13.,x0); band(t0,t1,F+.004,"M_Gelb") if not abzweig else (band(t0[:2],t1[:2],F+.004,"M_Gelb"),band(t0[28:],t1[28:],F+.004,"M_Gelb"))
    for q in range(60):                                                         # tactile studs along the boarding side
        x=auf[0]+(auf[1]-auf[0])*(q+.5)/60
        for s in (-1,1): [p.cyl((x,s*(ra+d),F+.004),(x,s*(ra+d),F+.009),.016,8,"M_Gelb",.011) for d in (.16,.22,.28)]
    for s in (-1,1): p.box((auf[0],min(s*(ra-.004),s*(ra+.004)),F-.12),(auf[1],max(s*(ra-.004),s*(ra+.004)),F-.09),"M_LichtGruen" if s>0 else "M_LichtWeiss")
    # island, corner fillers of the platform
    p.poly([(*q,F-.10) for q in I],"M_Kies",Z); K=loop(ri-.20,72,13.,x0+.0); [p.poly([(*a,F),(*b,F),(*d,F),(*c,F)],"M_Beton",Z) for a,b,c,d in zip(I,I[1:],K,K[1:])]; [p.poly([(*a,F),(*b,F),(*b,F-.10),(*a,F-.10)],"M_Beton",V((min(a[0],13.),0,0))-V((*a,0))) for a,b in zip(K,K[1:])]
    p.col_box((x0,-ri,zt),(13.,ri,F)); p.col_pts([(*q,z) for q in I[1:-1:9] for z in (zt,F)])
    for s in (-1,1):
        R=[(13+ra*sin(pi*i/72),s*ra*cos(pi*i/72)) for i in range(37)]
        if abzweig and s<0: q=R[27:]+[(17.05,R[27][1])]; p.poly([(*c,F) for c in q],"M_Fliesen",Z); p.col_pts([(*c,z) for c in q for z in (F-.3,F)]); continue
        p.poly([(*q,F) for q in R]+[(17.05,s*ra)],"M_Fliesen",Z) if 0 else [p.poly([(*a,F),(*b,F),(17.05,s*ra,F)],"M_Fliesen",Z) for a,b in zip(R,R[1:])]
        [p.col_pts([(*a,z) for a in (R[i],R[i+12],(17.05,s*ra)) for z in (F-.3,F)]) for i in (0,12,24)]
    # galvanised lower guide rail on posts, inner side
    G=loop(ri-.02,72,13.,x0+.4); [p.beam((*a,F+.42),(*b,F+.42),.05,.14,"M_Verzinkt") for a,b in zip(G,G[1:])]; pos=[(x0+1+i*1.7,s*(ri-.10)) for i in range(int((12.5-x0)/1.7)) for s in (-1,1)]+[(13+(ri-.1)*sin(t),(ri-.1)*cos(t)) for t in (.3,.9,1.57,2.2,2.8)]
    for q in pos: p.box((q[0]-.04,q[1]-.04,F),(q[0]+.04,q[1]+.04,F+.46),"M_Verzinkt"); p.box((q[0]-.09,q[1]-.09,F),(q[0]+.09,q[1]+.09,F+.012),"M_Verzinkt")
    # railing where cabins are closed, stop buttons, boarding portal lights
    gl=[(13+4.52*sin(pi*i/12),-4.52*cos(pi*i/12)) for i in range(13)]
    for s in (-1,1): p.rail([(x0+.5,s*4.52,F),(auf[0]-.2,s*4.52,F)],1.1,"M_Stahl",1.5,3); p.rail([(auf[1]+.2,s*4.52,F),(13.,s*4.52,F)],1.1,"M_Stahl",1.5,3)
    p.rail([(*q,F) for q in (gl if not abzweig else gl[5:])],1.1,"M_Stahl",1.4,3)
    for s in (-1,1):
        for x in (auf[0]-.2,auf[1]+.2):
            y=s*4.52; p.fbox((x,y,F),X,Y,Z,(-.09,-.07,0),(.09,.07,1.22),"M_Verzinkt",.012); p.fbox((x,y-s*.072,F+1.06),X,Z,-Y*s,(-.07,-.10,0),(.07,.10,.03),"M_Gelb",.006); taster(p,(x,y-s*.102,F+1.092),X*s,Z,-Y*s,"not",k=1.4); taster(p,(x,y-s*.102,F+1.003),X*s,Z,-Y*s,"leucht","Gruen",k=1.2,an=True,schild=False)
def getriebemotor(p,o,d,up,k=1.,m="M_Paneel2",welle=.5):
    """Real geared motor: finned housing with end shields, fan cowl with grille, terminal box, ribbed gear case with split flange and bearing covers. o = flange between gear and motor on the motor axis, motor along d, scale k."""
    o,d,up=V(o),V(d).normalized(),V(up).normalized(); q=d.cross(up).normalized(); P_=lambda x,y,z:o+(d*x+q*y+up*z)*k; ff=p._f; big=k>.5; n=40 if big else 22; SW,ST_="M_Schwarz","M_Stahl"
    D=lambda x,sg,pr,mm=m,c=48:dreher(p,P_(x,0,0),q,up*sg,d*sg,[(a*k,b*k) for a,b in pr],mm,c if big else 24)
    fern(p,lambda:(p.cyl(P_(.02,0,0),P_(1.22,0,0),.33*k,12,m),p.fbox(P_(-.42,0,.02),d,q,up,(-.38*k,-.34*k,-.36*k),(.38*k,.34*k,.36*k),m,0))); p._f=1
    D(0,1,[(.20,0),(.36,0),(.365,.006),(.365,.034),(.36,.040),(.315,.044),(.305,.070),(.292,.090),(.285,.10),(.285,.86),(.292,.87),(.305,.89),(.312,.90),(.312,.935),(.300,.945)])      # flange, body, end shield
    for i in range(n):
        t=2*pi*(i+.5)/n; e=q*cos(t)+up*sin(t)
        if e.dot(up)>.80 : continue                                             # room for the terminal box
        p.fbox(P_(0,0,0)+e*.280*k,d,e.cross(d),e,(.10*k,-.0042*k,0),(.86*k,.0042*k,.052*k),m,.0012*k)
    D(.935,1,[(.318,0),(.334,.006),(.336,.02),(.336,.24),(.330,.262),(.315,.276),(.290,.282),(.270,.283)],"M_StahlDunkel"); D(1.205,1,[(.272,.0),(.0,.0)],SW)
    for R in (.075,.115,.155,.195,.235): D(1.2175,1,[(R-.006,-.004),(R-.004,.0),(R+.004,.0),(R+.006,-.004)],"M_StahlDunkel",40)
    for i in range(8): t=pi*i/4; e=q*cos(t)+up*sin(t); p.fbox(P_(1.212,0,0),e,d.cross(e),d,(.05*k,-.005*k,0),(.272*k,.005*k,.005*k),"M_StahlDunkel",0)
    D(1.213,1,[(.052,.0),(.050,.006),(.040,.009),(0,.010)],"M_StahlDunkel",28)
    schale(p,P_(.40,0,.268),d,q,up,.175*k,.125*k,.030*k,[(0,0),(0,.085*k),(.004*k,.088*k),(.004*k,.093*k),(0,.096*k),(0,.120*k),(.006*k,.130*k),(.018*k,.134*k)],m)                    # terminal box with lid
    for x in (-.15,.15):
        for y in (-.10,.10): p.cyl(P_(.40+x,y,.398),P_(.40+x,y,.408),.010*k,6,ST_)
    for x in (.33,.45): p.cyl(P_(x,.120,.325),P_(x,.165,.325),.026*k,6,SW); p.tube([P_(x,.16,.325),P_(x,.23,.330),P_(x,.27,.38),P_(x,.27,.47)],.015*k,10,"M_Gummi")
    p.fbox(P_(.66,-.289,0) if big else P_(.66,-.334,0),d,up,-q,(-.07*k,-.04*k,.045*k),(.07*k,.04*k,.049*k),"M_Alublech",.001)                                                                  # blank rating plate
    torus(p,P_(.62,0,.335),d,up,.034*k,.009*k,ST_,24,8)                                                                           # lifting eye
    for i in range(12): t=2*pi*i/12+.13; p.cyl(P_(.040,.338*cos(t),.338*sin(t)),P_(.056,.338*cos(t),.338*sin(t)),.012*k,6,ST_)
    for sg in (-1,1): schale(p,P_(-.40,0,.01),d,q,up*sg,.40*k,.335*k,.11*k,[(-.028*k,0),(-.028*k,.022*k),(-.022*k,.028*k),(0,.030*k),(0,.24*k),(.010*k,.285*k),(.035*k,.325*k),(.075*k,.345*k),(.11*k,.350*k)],m)       # cast gear case, two halves
    for x in (-.77,-.59,-.40,-.21,-.03):
        for y in (-.348,.348): p.cyl(P_(x,y,-.030),P_(x,y,.058),.011*k,6,ST_)
    for sg in (-1,1):
        for x in (-.62,-.18): dreher(p,P_(x,sg*.334,-.03),d,up*sg,q*sg,[(a*k,b*k) for a,b in ((.135,0),(.135,.018),(.128,.024),(.100,.026),(.094,.034),(.055,.036),(.050,.030),(0,.030))],m,36 if big else 20); [p.cyl(P_(x+.114*cos(t),sg*.355,-.03+.114*sin(t)),P_(x+.114*cos(t),sg*.368,-.03+.114*sin(t)),.009*k,6,ST_) for t in [pi*i/3+.2 for i in range(6)]]
        for x in (-.40,): p.fbox(P_(x,sg*.33,-.16),d,up,q*sg,(-.012*k,-.12*k,0),(.012*k,.10*k,.030*k),m,.004*k)
    p.cyl(P_(-.72,-.334,.13),P_(-.72,-.352,.13),.026*k,18,ST_); p.cyl(P_(-.72,-.351,.13),P_(-.72,-.354,.13),.018*k,18,"M_GlasDunkel"); p.cyl(P_(-.30,.10,.35),P_(-.30,.10,.41),.022*k,14,ST_); p.cyl(P_(-.30,.10,.41),P_(-.30,.10,.43),.030*k,14,SW)
    D(-.80,-1,[(.19,0),(.19,.020),(.17,.030),(.12,.032),(.11,.065),(.075,.070)]); p._f=ff
    if welle: p.cyl(P_(-.80,0,0),P_(-.80-welle/k,0,0),.055*k,24,ST_)
def antriebsrad(p,o,R):
    """Bullwheel: welded rim with flanges and rubber liner in the rope groove, box spokes with gussets, bolted hub, brake track. R = radius of the rope axis."""
    o=V(o); RO="M_Rot"; ff=p._f; q=R-.026; fern(p,lambda:(zug(p,[o+V((q*cos(2*pi*i/32),q*sin(2*pi*i/32),0)) for i in range(33)],[(-.12,-.06),(.03,-.06),(.03,.06),(-.12,.06)],Z,RO,False,False),[p.beam(o+V((.3*cos(k*pi/4),.3*sin(k*pi/4),0)),o+V(((q-.1)*cos(k*pi/4),(q-.1)*sin(k*pi/4),0)),.14,.10,RO) for k in range(8)],p.cyl(o+Z*-.15,o+Z*.1,.36,16,"M_StahlDunkel"))); p._f=1; D=lambda pr,m,k=48,g=1:dreher(p,o,X,Y,Z*g,pr,m,k)
    D([(q-.155,-.062),(q-.150,-.068),(q-.012,-.068),(q-.004,-.064),(q+.034,-.060),(q+.040,-.054),(q+.040,-.048),(q+.034,-.043),(q-.004,-.036)],RO,96); D([(q-.004,.036),(q+.034,.043),(q+.040,.048),(q+.040,.054),(q+.034,.060),(q-.004,.064),(q-.012,.068),(q-.150,.068),(q-.155,.062),(q-.155,-.062)],RO,96)      # rim
    D([(q-.004,-.036),(q+.016,-.033),(q+.010,-.026),(q+.001,-.014),(q-.001,0),(q+.001,.014),(q+.010,.026),(q+.016,.033),(q-.004,.036)],"M_Gummi",96)                                         # liner, the rope lies in it
    D([(1.50,.069),(1.50,.084),(1.504,.088),(1.736,.088),(1.74,.084),(1.74,.069)],"M_Stahl",96); D([(1.74,.069),(1.50,.069)],"M_Stahl",96,-1) if 0 else None                                   # machined brake track
    for i in range(48): e=V((cos(2*pi*(i+.5)/48),sin(2*pi*(i+.5)/48),0)); [p.cyl(o+e*(q-.030)+Z*g*.066,o+e*(q-.030)+Z*g*.076,.011,6,"M_Verzinkt") for g in (-1,1)]
    for k in range(8):
        t=k*pi/4+.2; e=V((cos(t),sin(t),0)); b=Z.cross(e); P=lambda x,y,z_:o+e*x+b*y+Z*z_
        A,B=[(.36,.105,.075),(q-.15,.070,.052)],0
        for g in (-1,1):                                                        # tapered box spoke: top/bottom plates over side webs
            p.slab([P(.34,-.110,g*.070),P(.34,.110,g*.070),P(q-.150,.075,g*.050),P(q-.150,-.075,g*.050)],Z*g*.010,RO); w0,w1=.088*g,.056*g
            p.slab([P(.34,w0,-.070),P(.34,w0,.070),P(q-.150,w1,.050),P(q-.150,w1,-.050)],b*g*.010,RO)
            p.slab([P(q-.152,g*.066,-.045),P(q-.152,g*.200,-.045),P(q-.30,g*.066,-.045)],Z*.012,RO); p.slab([P(.40,g*.095,-.050),P(.40,g*.210,-.050) if 0 else P(.44,g*.150,-.050),P(.62,g*.088,-.050)],Z*.012,RO)
            p.tube([P(q-.153,g*.070,-.058),P(q-.153,g*.070,.058)],.007,8,RO); p.tube([P(q-.153,-.075,g*.062),P(q-.153,.075,g*.062)],.007,8,RO)                    # weld seams
        p.fbox(P(1.12,0,-.075),e,b,Z,(-.09,-.045,-.004),(.09,.045,0),"M_StahlDunkel",.002); [p.cyl(P(1.12+x,y,-.079),P(1.12+x,y,-.085),.007,6,"M_Verzinkt") for x in (-.07,.07) for y in (-.030,.030)]                # inspection cover
    D([(.40,-.088),(.415,-.080),(.415,.080),(.40,.092),(.20,.095)],RO,56); D([(.40,.088),(.36,.092),(.35,.120),(.335,.126),(.235,.130),(.225,.165),(.215,.172),(.135,.176),(.125,.200),(.0,.204)],"M_StahlDunkel",56,-1)   # hub below with stepped cover
    for n_,r_,z0,s_ in ((20,.300,-.128,.013),(10,.175,-.174,.011)): [p.cyl(o+V((r_*cos(t),r_*sin(t),z0)),o+V((r_*cos(t),r_*sin(t),z0-.014)),s_,6,"M_Verzinkt") for t in [2*pi*i/n_ for i in range(n_)]]
    p.cyl(o+Z*-.204,o+Z*-.222,.012,12,"M_Stahl"); p._f=ff
def deckentechnik(p,z,ceil,W,xm,x0,S_):
    """Machinery above the lane: carrier beams, brake callipers, hydraulic unit with pipes, catwalk, cable ladders, belts between the tyres, sensors. Everything stays inside |y| < 1.8, clear of cabins and rope."""
    SG,ST_,SW="M_Verzinkt","M_Stahl","M_Schwarz"; ff=p._f; IB=[(-.055,-.09),(.055,-.09),(.055,-.080),(.004,-.074),(.004,.074),(.055,.080),(.055,.09),(-.055,.09),(-.055,.080),(-.004,.074),(-.004,-.074),(-.055,-.080)]
    xa,xe=x0+3.2,W+1.75; zb=ceil-.09
    for y in (-1.18,1.18): zug(p,[(xa,y,zb),(xe,y,zb)],[(a,b) for a,b in IB],Y,SG)
    for x in (x0+3.4,x0+5.4,W-4.9,W-2.35,W+1.55): zug(p,[(x,-1.70,zb-.0),(x,-1.235,zb)],IB,X,SG) if 0 else None; zug(p,[(x,-1.175,zb),(x,1.175,zb)],[(a*.8,b*.8) for a,b in IB],X,SG); p._f=1; [p.fbox((x,y,ceil),X,Y,Z,(-.13,-.10,-.012),(.13,.10,0),SG,.002) for y in (-1.18,1.18)]; [p.cyl((x+a,y+b,ceil-.012),(x+a,y+b,ceil-.032),.013,6,ST_) for y in (-1.18,1.18) for a in (-.10,.10) for b in (-.075,.075)]; p._f=ff
    p._f=1
    for t in (.62,-.62,2.2,-2.2):                                               # brake callipers over the machined track
        e=V((cos(t),sin(t),0)); b=Z.cross(e); c=V((W,0,z))+e*1.62; p.fbox(c,e,b,Z,(-.10,-.13,.092),(.10,.13,.150),"M_Gelb",.010); p.fbox(c,e,b,Z,(-.075,-.10,.150),(.075,.10,min(.24,ceil-z-.10)),"M_Paneel2",.010); [p.cyl(c+b*g+Z*.150,c+b*g+Z*(ceil-z),.018,12,ST_) for g in (-.115,.115)]; p.fbox(c+Z*(ceil-z),e,b,Z,(-.09,-.17,-.014),(.09,.17,0),SG,.003)
        h=min(.20,ceil-z-.16); p.tube([c+e*-.075+Z*h,c+e*-.16+Z*h,c+e*-.24+Z*(ceil-z-.05),c+e*-.55+Z*(ceil-z-.05)],.010,8,SW); p.cyl(c+e*-.075+Z*h,c+e*-.105+Z*h,.016,6,ST_)
    # catwalk with grating, toe boards, rail, hung from the ceiling
    xs,xt=x0+3.6,xm-.30; zf=z-1.02; ys=.36; fern(p,lambda:p.box((xs,-ys,zf-.04),(xt,ys,zf),SG))
    for y in (-ys,ys): p.fbox((0,y,zf),X,Y,Z,(xs,-.006,-.05),(xt,.006,.10),SG,.002)
    for i in range(int((xt-xs)/.034)): x=xs+.017+i*.034; p.box((x-.0015,-ys,zf-.030),(x+.0015,ys,zf),SG)
    for i in range(7): y=-ys+.10+i*.093; p.box((xs,y-.003,zf-.006),(xt,y+.003,zf),SG)
    m=max(2,round((xt-xs)/1.25)); K=[xs+.06+(xt-xs-.12)*i/m for i in range(m+1)]
    for x in K:
        p.fbox((x,0,zf-.05),X,Y,Z,(-.025,-ys-.05,-.05),(.025,ys+.05,0),SG,.004)
        for y in (-ys-.03,ys+.03): p.cyl((x,y,zf-.10),(x,y,ceil),.012,10,ST_); p.cyl((x,y,zf-.115),(x,y,zf-.10),.021,6,ST_); p.fbox((x,y,ceil),X,Y,Z,(-.05,-.05,-.008),(.05,.05,0),SG,.002)
    for y in (-ys-.03,ys+.03): [p.tube([(xs+.02,y,zf+h),(xt-.02,y,zf+h)],.013,10,SG) for h in (.50,.95)]
    # hydraulic unit beside the catwalk
    xh=xt-1.0; yh=.82; p.fbox((xh,yh,zf),X,Y,Z,(-.62,-.40,-.06),(.62,.36,-.045),SG,.003); [p.fbox((xh,yh+g,zf-.06),X,Y,Z,(-.62,-.025,-.05),(.62,.025,0),SG,.004) for g in (-.34,.30)]; [(p.cyl((xh+a,yh+b,zf-.11),(xh+a,yh+b,ceil),.012,10,ST_)) for a in (-.58,.58) for b in (.31,)]
    schale(p,(xh-.10,yh,zf-.03),X,Y,Z,.42,.27,.04,[(0,0),(0,.26),(.004,.268),(-.012,.270),(-.012,.282),(-.006,.286)],"M_StahlDunkel"); zt=zf+.256; getriebemotor(p,(xh-.04,yh+.05,zt+.16),X,Z,.30,"M_Paneel2",welle=0) if ceil-zt>.45 else None
    for i in range(2): c=V((xh-.40+0*i,yh-.13+i*.24,zt)); dreher(p,c,X,Y,Z,[(.030,0),(.030,.03),(.056,.05),(.060,.07),(.060,.30),(.052,.335),(.030,.352),(.016,.356),(.016,.385),(0,.387)],"M_Rot",28); torus(p,c+Z*.18,X,Y,.063,.005,ST_,28,8)
    p.fbox((xh+.12,yh-.17,zt),X,Y,Z,(-.16,-.055,0),(.16,.055,.09),"M_Alublech",.004)
    for i in range(4): x=xh+i*.078; p.fbox((x,yh-.17,zt+.09),X,Y,Z,(-.024,-.032,0),(.024,.032,.075),SW,.005); p.cyl((x,yh-.17,zt+.165),(x,yh-.17,zt+.18),.013,14,ST_); yk=yh-.17; p.tube([(x,yk-.055,zt+.045),(x,yk-.12,zt+.045),(x,yk-.15,zt+.09),(x,yk-.15,ceil-.13-i*.028),(x+.02,-.52-i*.030,ceil-.13-i*.028),(W-1.9,-.52-i*.030,ceil-.13-i*.028)],.0085,8,ST_)
    messgeraet(p,V((xh+.24,yh-.232,zt+.045)),X,Z,-Y,.030,.55); p.cyl((xh-.45,yh-.275,zf+.10),(xh-.45,yh-.285,zf+.10),.016,14,"M_GlasDunkel"); schraube(p,(xh+.25,yh-.271,zf+.04),-Y,.014)
    # ladder tray with cables and drops
    for y0,bw in ((1.36,.26),):
        for y in (y0,y0+bw): p.fbox((0,y,ceil-.30),X,Y,Z,(x0+1.0,-.006,-.03),(W+.6,.006,.03),SG,.002)
        [p.box((x0+1.05+i*.25,y0,ceil-.312),(x0+1.08+i*.25,y0+bw,ceil-.302),SG) for i in range(int((W-x0-.5)/.25))]; [p.cyl((x0+1.6+i*1.6,y,ceil-.33),(x0+1.6+i*1.6,y,ceil),.006,8,ST_) for i in range(int((W-x0-1.2)/1.6)) for y in (y0,y0+bw)]
        for i,(r_,f) in enumerate(((.016,"M_Gummi"),(.012,"M_Gummi"),(.012,"M_WegBlau"),(.018,"M_Gummi"),(.010,"M_Gummi"),(.010,"M_Orange"))): p.tube([(x0+1.0,y0+.03+i*.040,ceil-.300+r_),(W+.6,y0+.03+i*.040,ceil-.300+r_)],r_,8,f)
        p.tube([(xh+.3,y0+.03,ceil-.28),(xh+.3,y0-.10,ceil-.30),(xh+.3,yh+.30,zt+.20),(xh+.10,yh+.16,zt+.16)],.011,8,"M_Gummi")
    # belts between the tyre pulleys, sensors at every third tyre
    for (x,y,t),(x1,y1,t1) in [(a,b) for a in S_ for b in S_ if (a[2]==b[2]==0. and a[1]==b[1] and .4<b[0]-a[0]<.5) or (a[2]>0 and b[2]>0 and .1<b[2]-a[2]<.2)]:
        f=lambda x,y,t:(V((x,y,z+.308)),V((0,-1 if y<0 else 1,0)) if t==0. else V((sin(t),-cos(t),0))); (c,ra),(c1,rb)=f(x,y,t),f(x1,y1,t1); off=.128 if int(x*2.17+t*5.7)%2 else .150
        riemen(p,c,ra,c1,rb,off)
    for i,(x,y,t) in enumerate(S_):
        if i%4!=1 or x<x0+1.2: continue
        ra=V((0,-1 if y<0 else 1,0)) if t==0. else V((sin(t),-cos(t),0)); c=V((x,y,z+.42))-ra*.40; b=Z.cross(ra); h=min(.0,ceil-z-.50); p.fbox(c+Z*h,ra,b,Z,(-.004,-.035,-.02),(.004,.035,ceil-z-.42-h),SG,.001); p.fbox(c+Z*h,ra,b,Z,(-.050,-.022,-.030),(-.006,.022,.030),"M_Gelb",.004); p.cyl(c+ra*.004+Z*h,c+ra*.055+Z*h,.009,14,ST_); p.cyl(c+Z*h-ra*.050,c+Z*h-ra*.0508,.004,10,"M_TasterGruenAn")
    p._f=ff
def foerderrad(p,c,e):
    """Conveyor wheel: grooved tyre with round shoulders, dished rim with bolts and openings, axle, bearing block, twin belt pulley. c = centre, e = axis towards the grip."""
    c,e=V(c),V(e).normalized(); b=e.cross(Z).normalized(); u=b.cross(e); ff=p._f; SG,ST_="M_Verzinkt","M_Stahl"; fern(p,lambda:(p.cyl(c-e*.055,c+e*.055,.165,10,"M_Gummi"),p.cyl(c-e*.17,c+e*.056,.085,8,SG))); p._f=1; D=lambda pr,m,k=24,o=0.:dreher(p,c+e*o,b,u,e,pr,m,k)
    h=[(.104,-.046),(.112,-.0525),(.138,-.0555),(.153,-.0515),(.161,-.044),(.1645,-.034),(.165,-.0245)]; m_=[(.1605,-.0235),(.1605,-.0185),(.165,-.0175),(.165,-.0035),(.1605,-.0025)]; q=h+m_; D(q+[(a,-z) for a,z in reversed(q)],"M_Gummi",32)
    D([(.104,-.046),(.099,-.048),(.095,-.040),(.090,-.020),(.0,-.018)][::-1] if 0 else [(.0,.036),(.028,.036),(.031,.033),(.033,.020),(.082,.016),(.090,.020),(.095,.040),(.099,.048),(.104,.046)][::-1],SG); D([(.104,-.046),(.099,-.048),(.095,-.040),(.090,-.020),(.033,-.018)],SG)
    for i in range(5):
        t=2*pi*i/5; w=b*cos(t)+u*sin(t); v=b*cos(t+pi/5)+u*sin(t+pi/5); p.cyl(c+w*.052+e*.018,c+w*.052+e*.026,.0075,6,ST_); p.cyl(c+v*.064+e*.0165,c+v*.064+e*.0180,.0125,8,"M_Schwarz")
    p.cyl(c-e*.205,c-e*.018,.018,10,ST_); D([(.018,-.108),(.066,-.108),(.074,-.110),(.075,-.114),(.070,-.119),(.063,-.128),(.070,-.137),(.075,-.1385),(.075,-.1405),(.070,-.142),(.063,-.150),(.070,-.158),(.075,-.163),(.074,-.167),(.066,-.169),(.018,-.169)],"M_StahlDunkel",20)
    p.fbox(c-e*.192,b,u,e,(-.058,-.012,-.013),(.058,.056,.013),"M_Paneel2",.004); D([(.018,.018),(.034,.018),(.038,.014),(.038,-.014),(.034,-.018),(.018,-.018)],"M_Paneel2",16,-.192); [p.cyl(c-e*.192+b*x+u*.056,c-e*.192+b*x+u*.066,.007,6,ST_) for x in (-.046,.046)]
    p._f=ff
def riemen(p,c0,e0,c1,e1,off):
    """Drive belt loop between the pulleys of two neighbouring wheels."""
    a,b=c0-e0*off,c1-e1*off; d=(b-a).normalized(); n=e0.cross(d).normalized(); [p.beam(a+n*g*.0665,b+n*g*.0665,.015,.007,"M_Gummi") for g in (-1,1)]
def spurtechnik(p,F,ceil,x0=0.,gef=.14,abzweig=False):
    """Overhead equipment matching the grip: rail, tyre conveyor, brackets, bullwheel, drive. Local frame, opening -X."""
    SG="M_Verzinkt"; z=F+SEIL; W=13.; sch=loop(2.9-.30,72,W,x0+.3); tr=loop(2.9-.52,72,W,x0+.3)
    [zug(p,[(*a,z-.085) for a in q],eck(.02,.055,.004),Z,SG) for q in ((sch[:2],sch[16:]) if abzweig else (sch,))]
    zug(p,[(*a,z-.02) for a in tr],eck(.11,.05,.004),Z,SG); zug(p,[(*a,z+.40) for a in tr],eck(.07,.045,.004),Z,SG)
    S_=[]; r_=2.6
    for i in range(int((W-x0-.4)/.46)): S_+=[(x0+.6+i*.46,s*r_,0.) for s in (-1,1)]
    S_+=[(W+r_*sin(pi*(i+.5)/18),-r_*cos(pi*(i+.5)/18),pi*(i+.5)/18) for i in range(18)]
    for x,y,t in S_:                                                            # tyres, axle along the radius
        rad_=V((0,-1 if y<0 else 1,0)) if t==0. else V((sin(t),-cos(t),0)); c=V((x,y,z+.143+.165)); foerderrad(p,c,rad_)
    B=[(x0+1.0+i*2.0,s,0.) for i in range(int((W-x0-1)/2.)+1) for s in (-1,1)]+[(0,0,t) for t in (.5,1.05,1.57,2.1,2.65)]
    for x,s,t in B:                                                             # C brackets from the ceiling
        rd=V((0,s,0)) if t==0. else V((sin(t),-cos(t),0)); o=V((x,0,0)) if t==0. else V((W,0,0)); q=o+rd*2.18
        p.fbox(q,rd,rd.cross(Z),Z,(-.05,-.09,z-.14),(.05,.09,ceil),SG,.004); p.fbox(q,rd,rd.cross(Z),Z,(-.02,-.05,z-.13),(.44,.05,z-.105),SG,.003); p.fbox(q,rd,rd.cross(Z),Z,(-.02,-.04,z+.34),(.24,.04,z+.46),SG,.003); p.fbox(q,rd,rd.cross(Z),Z,(-.16,-.16,ceil-.02),(.16,.16,ceil),SG,.003)
        [p.cyl(q+rd*a+rd.cross(Z)*b+Z*(ceil-.045),q+rd*a+rd.cross(Z)*b+Z*(ceil-.02),.016,6,"M_Stahl") for a in (-.11,.11) for b in (-.11,.11)]
    # cable tray, bullwheel, gearbox and motor
    p.box((x0+.5,-1.72,ceil-.32),(W,-1.42,ceil-.30),SG); [p.box((x0+.5,y-.004,ceil-.32),(W,y+.004,ceil-.25),SG) for y in (-1.72,-1.42)]; [p.cyl((x0+.5,-1.66+i*.05,ceil-.285),(W,-1.66+i*.05,ceil-.285),.014,8,"M_Gummi") for i in range(4)]
    zc=z; antriebsrad(p,(W,0,zc),2.06)
    ff=p._f; hc=min(ceil-.06,zc+.52)-(zc+.10); dreher(p,V((W,0,zc+.10)),X,Y,Z,[(.62,0),(.62,.035),(.60,.045),(.52,.050),(.50,.075),(.50,hc-.10),(.49,hc-.07),(.44,hc-.04),(.30,hc-.03),(.20,hc)],"M_Paneel2",56); p._f=1       # planetary gear on the wheel axis
    for t in [2*pi*i/18 for i in range(18)]: e=V((cos(t),sin(t),0)); p.cyl(V((W,0,zc+.140))+e*.57,V((W,0,zc+.158))+e*.57,.016,6,"M_Stahl"); p.fbox(V((W,0,zc+.15)),e,Z.cross(e),Z,(.485,-.008,0),(.535,.008,hc-.16),"M_Paneel2",.003)
    p._f=ff; za=zc+.10+hc*.52; k_=min(.92,(ceil-.05-za)/.42,.95); xg=W-3.05; getriebemotor(p,(xg,0,za),-X,Z,k_,welle=0)
    dreher(p,V((W-.48,0,za)),Y,Z,-X,[(.17,0),(.17,.05),(.15,.06),(.085,.07),(.085,.13)],"M_Paneel2",36); xa,xb=xg+.86*k_,W-.60                # cardan shaft with couplings
    p.cyl((xa,0,za),(xb,0,za),.050,24,"M_Stahl"); [dreher(p,V((x,0,za)),Y,Z,X*g,[(.052,0),(.105,.004),(.110,.010),(.110,.040),(.105,.046),(.070,.050),(.064,.110),(.050,.118)],"M_StahlDunkel",32) for x,g in ((xa+.02,1),(xb-.02,-1))]
    dreher(p,V(((xa+xb)/2-.10,0,za)),Y,Z,X,[(.05,0),(.155,.0),(.160,.004),(.160,.016),(.155,.020),(.05,.020)],"M_Stahl",48); p.fbox(((xa+xb)/2-.09,0,za+.125),X,Y,Z,(-.055,-.06,-.035),(.055,.06,.050),"M_Rot",.010)      # brake disc and calliper
    for y in (-.30,.30):                                                        # carrier frame with vibration mounts
        yk=y*k_*1.0; p.fbox((xg,yk,ceil-.03),X,Y,Z,(-1.25*k_,-.045,-.03),(.85*k_,.045,.03),SG,.004)
    for x in (xg+.62*k_,xg+.10*k_,xg-.86*k_):
        for g in (-1,1): p.tube([(x,g*.40*k_,za-.02),(x,g*.42*k_,za+.10),(x,g*.42*k_,ceil-.04)],.016,10,"M_Stahl")
        p.fbox((x,0,za-.005),X,Y,Z,(-.03,-.42*k_,-.02),(.03,.42*k_,.012),SG,.003) if x>xg else p.tube([(x,.42*k_*cos(t),za+.42*k_*sin(t)) for t in [pi+pi*i/20 for i in range(21)]],.014,8,SG)
    deckentechnik(p,z,ceil,W,xg-1.22*k_,x0,S_)
    yr=2.06; zr=z-.25                                                          # rope leaves the grip lane downwards, passes under rail and brackets, then runs onto the bullwheel
    SL=lambda s:[(x0,s*2.9,z),*[(x0+.16*k,s*2.9,z-gef*(.16*k)**2/1.6) for k in range(1,6)],(x0+1.3,s*2.89,z-gef*.9),(x0+1.8,s*2.76,z-.215),(3.6,s*2.12,zr),(3.95,s*yr,zr),(5.5,s*yr,zr),(6.2,s*yr,zr+.012),(W-1.2,s*yr,z-.02),(W-.15,s*yr,z)]
    seil(p,SL(1)+[(W+yr*sin(pi*i/48),yr*cos(pi*i/48),z) for i in range(49)]+SL(-1)[::-1])                                  # one endless rope: in, around the bullwheel, out
    for s in (-1,1):
        yi=s*(yr-.13)
        for x in (4.45,4.80,5.15,5.50): c=zr+.026+.15; p.cyl((x,s*yr-.04,c),(x,s*yr+.04,c),.15,28,"M_Gummi"); p.cyl((x,s*yr-.045,c),(x,s*yr+.045,c),.115,24,SG); p.cyl((x,yi,c),(x,s*(yr+.05),c),.024,12,"M_Stahl")
        p.fbox((4.975,yi,zr+.176),X,Y,Z,(-.68,-.012,-.06),(.68,.012,.10),SG,.006); [p.fbox((x,yi-s*.03,0),X,Y,Z,(-.04,-.03,zr+.12),(.04,.03,ceil),SG,.004) for x in (4.6,5.35)]
        yh=s*(yr-.026-.20); p.cyl((3.85,yh,zr-.04),(3.85,yh,zr+.04),.20,32,"M_Gummi"); p.cyl((3.85,yh,zr-.045),(3.85,yh,zr+.045),.155,28,SG); p.cyl((3.85,yh,zr-.07),(3.85,yh,ceil),.035,16,"M_Stahl"); p.fbox((3.85,yh,ceil),X,Y,Z,(-.12,-.12,-.02),(.12,.12,0),SG,.003)
def saeule(p,x,y,z0,z1,r=.30):
    """Round exposed-concrete column: grouted base plate, pour joints, tie holes, steel capital with fins and bearing."""
    SD="M_StahlDunkel"; ff=p._f; p.cyl((x,y,z0),(x,y,z0+.03),r+.20,36,"M_Beton"); p.cyl((x,y,z0+.03),(x,y,z0+.065),r+.17,36,SD); p.cyl((x,y,z0+.065),(x,y,z0+.26),r+.022,36,SD); p._f=1
    for i in range(12): t=2*pi*i/12; c=(x+cos(t)*(r+.105),y+sin(t)*(r+.105)); p.cyl((*c,z0+.065),(*c,z0+.093),.024,6,"M_Verzinkt"); p.cyl((*c,z0+.093),(*c,z0+.13),.012,8,"M_Verzinkt")
    for i in range(6): t=2*pi*(i+.5)/6; d=V((cos(t),sin(t),0)); o=V((x,y,z0+.065)); p.slab([o+d*(r+.02),o+d*(r+.155),o+d*(r+.02)+Z*.17],d.cross(Z)*.014,SD)
    p._f=ff; zk=z1-.62; n=max(1,round((zk-z0-.26)/1.15)); h=(zk-z0-.26)/n
    for i in range(n):
        a=z0+.26+i*h; p.cyl((x,y,a+.006),(x,y,a+h-.006),r,40,"M_Sichtbeton"); p.cyl((x,y,a+h-.006),(x,y,a+h+.006),r-.012,28,"M_Beton"); p._f=1
        for t in (.6,.6+pi): c=V((x+cos(t)*r,y+sin(t)*r,a+h/2)); d=V((cos(t),sin(t),0)); p.cyl(c-d*.01,c+d*.0015,.022,14,"M_Schwarz")
        p._f=ff
    p.cyl((x,y,zk),(x,y,zk+.05),r+.03,40,SD); p.cyl((x,y,zk+.05),(x,y,zk+.44),r-.03,40,SD,r+.12); p.fbox((x,y,zk+.44),X,Y,Z,(-.46,-.46,0),(.46,.46,.045),SD,.006)
    for i in range(8): t=pi*i/4+pi/8; d=V((cos(t),sin(t),0)); o=V((x,y,zk+.05)); p.slab([o+d*(r-.04),o+d*(r+.03),o+d*(r+.17)+Z*.39,o+d*(r+.05)+Z*.39],d.cross(Z)*.018,SD)
    p.box((x-.30,y-.30,zk+.485),(x+.30,y+.30,zk+.545),"M_Gummi"); p.fbox((x,y,zk+.545),X,Y,Z,(-.40,-.40,0),(.40,.40,z1-zk-.545),SD,.005); schrauben(p,[(x+a*.40,y+b*.40,zk+.485) for a in (-1,1) for b in (-1,1)],Z,.022,"M_Verzinkt"); p.col_box((x-r,y-r,z0),(x+r,y+r,z1))
def itraeger(p,a,b,h,w,m="M_StahlDunkel",s=1.6):
    """Rolled I girder with web stiffeners and bolted end plates, axis through the middle."""
    a,b=V(a),V(b); L=(b-a).length; d=(b-a).normalized(); q=Z.cross(d); p.fbox(a,d,q,Z,(0,-.009,-h/2+.02),(L,.009,h/2-.02),m,0); p.fbox(a,d,q,Z,(0,-w/2,-h/2),(L,w/2,-h/2+.026),m,.004); p.fbox(a,d,q,Z,(0,-w/2,h/2-.026),(L,w/2,h/2),m,.004)
    n=max(1,round(L/s)); ff=p._f; p._f=1; [p.fbox(a+d*(L*i/n if 0<i<n else (.008 if i==0 else L-.008)),d,q,Z,(-.007,-w/2+.012,-h/2+.02),(.007,w/2-.012,h/2-.02),m,0) for i in range(n+1)]; p._f=ff
def pfeiler(p,unten,oben,dicke,z0,z1):
    """Leaning concrete blade: chamfered edges, recessed pour joints. unten/oben = (x0,x1,y), dicke = signed thickness along Y."""
    f=.045; n=6; R=[]; T=[0.]
    for i in range(1,n): T+=[i/n-.0018,i/n-.0012,i/n+.0012,i/n+.0018]
    T.append(1.); s=1 if dicke>0 else -1
    def ring(t,e):
        x0,x1,y=[u+(o-u)*t for u,o in zip(unten,oben)]; y0,y1=y,y+dicke; x0+=e; x1-=e; y0+=s*e; y1-=s*e; z=z0+(z1-z0)*t
        return [(x0+f,y0,z),(x1-f,y0,z),(x1,y0+s*f,z),(x1,y1-s*f,z),(x1-f,y1,z),(x0+f,y1,z),(x0,y1-s*f,z),(x0,y0+s*f,z)]
    for i,t in enumerate(T): R.append(ring(t,.016 if i%4 in (2,3) and 0<i<len(T)-1 else 0.))
    for A,B in zip(R,R[1:]):
        c=sum((V(q) for q in A+B),V())/16
        for k in range(8): j=(k+1)%8; m=(V(A[k])+V(A[j])+V(B[k])+V(B[j]))/4; o=m-c; o.z=0; p.poly([A[k],A[j],B[j],B[k]],"M_Sichtbeton",o)
    p.poly(R[-1],"M_Sichtbeton",Z); ff=p._f; p._f=1
    for i in range(n):                                                         # tie holes in both broad faces
        t=(i+.5)/n; x0,x1,y=[u+(o-u)*t for u,o in zip(unten,oben)]; z=z0+(z1-z0)*t
        for x in (x0+.45,x1-.45): p.cyl((x,y+s*.01,z),(x,y-s*.003,z),.022,14,"M_Schwarz"); p.cyl((x,y+dicke-s*.01,z),(x,y+dicke+s*.003,z),.022,14,"M_Schwarz")
    p._f=ff
def bildschirm(name,o,n,w,h,rahmen=.025):
    """Flat screen as its own part: glass front with slim bezel, aluminium rim, domed rear shell with vents and wall bracket. Picture area with UV 0..1: slot M_BildschirmLeer takes a media texture or widget."""
    p=part(name,ST); o,n=V(o),V(n).normalized(); u=Z.cross(n); g=min(1.,w/.9); a,b=w/2+max(.006,rahmen*.42),h/2+max(.006,rahmen*.42); f=min(.012,rahmen)
    fern(p,lambda:p.fbox(o,u,Z,n,(-a,-b,-.04),(a,b,0),"M_Schwarz",0)); p._f=1
    schale(p,o-n*.010,u,Z,n,a,b,f,[(0,0),(0,.0088),(.0012,.0100)],"M_LackSchwarz"); schale(p,o-n*.018,u,Z,n,a+.0018,b+.0018,f+.001,[(.001,0),(0,.001),(0,.0125),(.0008,.0132)],"M_Alublech")
    schale(p,o-n*.018,u,Z,-n,a-.001,b-.001,f,[(0,0),(.004,.006),(.020*g,.010+.006*g),(.075*g,.016+.014*g),(.105*g,.018+.026*g),(.125*g,.018+.030*g),(.15*g,.018+.031*g)],"M_Schwarz")
    zr=.018+.018+.031*g; [p.fbox(o+Z*(h*.27-i*.011*g)-n*(zr-.0005),u,Z,-n,(-w*.22,-.0028*g,0),(w*.22,.0028*g,.0015),"M_StahlDunkel",0) for i in range(6)]                 # vents
    v=.05 if w<1 else .10 if w<2.5 else .20; p.fbox(o-n*zr,u,Z,-n,(-v*1.25,-v*1.25,0),(v*1.25,v*1.25,.004),"M_StahlDunkel",.001); [schraube(p,o+u*x*v+Z*z*v-n*(zr+.004),-n,.005) for x in (-1,1) for z in (-1,1)]
    p.cyl(o+u*(w/2-.03)-Z*(h/2+.0035)+n*.0001,o+u*(w/2-.03)-Z*(h/2+.0035)+n*.0004,.0011,8,"M_TasterGruenAn"); p._f=0
    p.poly([o+u*x*w/2+Z*z*h/2+n*.002 for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))],"M_BildschirmLeer",n,[(0,0),(1,0),(1,1),(0,1)]); return p
def schraube(p,o,n,r=.0045,m="M_Stahl"):
    """Flush countersunk screw with hexagon socket."""
    o,n=V(o),V(n).normalized(); ff=p._f; p._f=1; p.cyl(o-n*.001,o+n*.0009,r,14,m); p.cyl(o+n*.0008,o+n*.0011,r*.52,6,"M_Schwarz"); p._f=ff
def torus(p,c,a,b,R,r_,m,k=40,l=12):
    """Closed round ring in the plane a,b."""
    c,a,b=V(c),V(a).normalized(),V(b).normalized(); n=a.cross(b); G=[]
    for i in range(k): e=a*cos(2*pi*i/k)+b*sin(2*pi*i/k); G.append((e,p.verts([c+e*(R+r_*cos(2*pi*j/l))+n*r_*sin(2*pi*j/l) for j in range(l)])))
    for i in range(k):
        (e,A),(f,B)=G[i],G[(i+1)%k]; g=(e+f).normalized()
        for j in range(l): t=2*pi*(j+.5)/l; h=(j+1)%l; p.face((A[j],A[h],B[h],B[j]),m,g*cos(t)+n*sin(t),None,True)
def dreher(p,o,u,v,n,pr,m,k=40):
    """Turned part: profile [(radius, height)] around the axis n. Round is smooth, profile edges stay crisp."""
    for (a,b),(c,d) in zip(pr,pr[1:]):
        E_=[(u*cos(2*pi*i/k)+v*sin(2*pi*i/k)) for i in range(k)]; A=p.verts([o+e*a+n*b for e in E_]) if a>1e-6 else p.verts([o+n*b]); C=p.verts([o+e*c+n*d for e in E_]) if c>1e-6 else p.verts([o+n*d])
        for i in range(k):
            l=(i+1)%k; e=(E_[i]+E_[l]).normalized(); w=e*(d-b)+n*(a-c); F_=[A[i],A[l],C[l],C[i]] if a>1e-6 and c>1e-6 else [A[i],A[l],C[0]] if a>1e-6 else [A[0],C[l],C[i]]; p.face(F_,m,w,None,True)
def symbol(p,o,u,v,n,art,g,m):
    """Engraved symbol of size g instead of lettering."""
    q=lambda P:p.poly([o+u*x*g+v*y*g for x,y in P],m,n); R=lambda x0,y0,x1,y1:q([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    def ring(a,b,t0=0.,t1=2*pi,k=24): [q([(a*cos(x),a*sin(x)),(b*cos(x),b*sin(x)),(b*cos(y),b*sin(y)),(a*cos(y),a*sin(y))]) for x,y in ((t0+(t1-t0)*i/k,t0+(t1-t0)*(i+1)/k) for i in range(k))]
    if art=="ein": R(-.13,-.62,.13,.62)
    elif art=="aus": ring(.42,.64)
    elif art in ("auf","ab","li","re"):
        T={"auf":lambda x,y:(x,y),"ab":lambda x,y:(-x,-y),"li":lambda x,y:(-y,x),"re":lambda x,y:(y,-x)}[art]; q([T(*a) for a in ((-.58,.05),(.58,.05),(0,.68))]); q([T(*a) for a in ((-.18,-.62),(.18,-.62),(.18,.05),(-.18,.05))])
    elif art=="halt": R(-.45,-.45,.45,.45)
    elif art=="pause": R(-.42,-.52,-.12,.52); R(.12,-.52,.42,.52)
    elif art=="licht": ring(.0,.30); [q([(cos(t)*.44-sin(t)*.06,sin(t)*.44+cos(t)*.06),(cos(t)*.44+sin(t)*.06,sin(t)*.44-cos(t)*.06),(cos(t)*.70+sin(t)*.06,sin(t)*.70-cos(t)*.06),(cos(t)*.70-sin(t)*.06,sin(t)*.70+cos(t)*.06)]) for t in (pi*k/4 for k in range(8))]
    elif art=="achtung": [q([(cos(a)*.72,sin(a)*.72),(cos(b)*.72,sin(b)*.72),(cos(b)*.54,sin(b)*.54),(cos(a)*.54,sin(a)*.54)]) for a,b in ((pi/2,pi*7/6),(pi*7/6,pi*11/6),(pi*11/6,pi*5/2))]; R(-.05,-.10,.05,.26); R(-.05,-.24,.05,-.15)
    elif art=="kreis": ring(.42,.62,.5,2*pi-.3); q([(.30,.16),(.80,.16),(.55,.52)])
    elif art=="tuer": R(-.55,-.55,-.08,.55); R(.08,-.55,.55,.55)
    elif art=="gondel": ring(.0,.42,pi,2*pi); R(-.42,-.02,.42,.18); R(-.05,.18,.05,.60); R(-.62,.58,.62,.68)
    elif art=="schluessel": ring(.14,.32,0,2*pi) ; R(.30,-.07,.85,.07); R(.62,-.28,.74,-.07)
SYM={"Gruen":"ein","Rot":"aus","Gelb":"achtung","Weiss":"licht","Blau":"kreis","Schwarz":"auf"}
def taster(p,o,u,v,n,art="druck",f="Gruen",k=1.,an=False,schild=True,sym=None):
    """22 mm industrial control element: knurled chrome bezel, legend plate with symbol and the real operating part. f = colour, an = lit."""
    o,u,v,n=V(o),V(u),V(v),V(n); ff=p._f; p._f=1; D=lambda pr,m,c=40:dreher(p,o,u,v,n,[(a*k,b*k) for a,b in pr],m,c); B_=lambda a,b,m,w=0.:p.fbox(o,u,v,n,[q*k for q in a],[q*k for q in b],m,w*k); L_="M_Taster"+f; AN=L_+"An" if an else L_; sym=sym or {"dreh":"kreis","schluessel":"schluessel"}.get(art,SYM.get(f,"ein"))
    if art=="not":                                                              # emergency stop: yellow shroud, black bellows, red mushroom head with turn arrows
        B_((-.036,-.036,0),(.036,.036,.0045),"M_TasterGelb",.0018); [p.cyl(o+(u*x+v*y)*.0305*k+n*.0045*k,o+(u*x+v*y)*.0305*k+n*.0056*k,.0024*k,14,"M_Stahl") for x in (-1,1) for y in (-1,1)]
        D([(.0325,.0045),(.0325,.0100),(.0318,.0112),(.0305,.0118),(.0262,.0118),(.0250,.0108),(.0236,.0070),(.0170,.0070)],"M_TasterGelb",56); D([(.0172,.0060),(.0172,.0105),(.0160,.0118),(.0172,.0131),(.0172,.0150),(.0160,.0163),(.0172,.0176),(.0172,.0225)],"M_TasterSchwarz")
        D([(.0160,.0216),(.0212,.0218),(.0228,.0226),(.0236,.0240),(.0239,.0258),(.0239,.0296),(.0236,.0318),(.0229,.0338),(.0216,.0354),(.0196,.0367),(.0165,.0378),(.0120,.0387),(.0060,.0392),(0,.0393)],"M_TasterRot",56)
        H=lambda R:.0393-.0006*(R/.012)**2-.0009*max(0,(R-.012)/.0045) +.0002; Q=lambda t,R:o+(u*cos(t)+v*sin(t))*R*k+n*H(R)*k
        for i in range(3):
            t0=2*pi*i/3; K=[t0+1.15*j/9 for j in range(10)]; [p.poly([Q(a,.0128),Q(b,.0128),Q(b,.0148),Q(a,.0148)],"M_TasterWeiss",n) for a,b in zip(K,K[1:])]; p.poly([Q(t0,.0110),Q(t0,.0166),Q(t0-.34,.0138)],"M_TasterWeiss",n)
        p._f=ff; return
    if schild: B_((-.0175,-.0175,0),(.0175,.0300,.0014),"M_Schwarz",.0005); symbol(p,o+v*.0232*k+n*.00155*k,u,v,n,sym,.0044*k,"M_TasterWeiss")
    D([(.0152,.0012),(.0152,.0030),(.0147,.0044),(.0136,.0054),(.0124,.0056),(.0116,.0050),(.0113,.0040),(.0113,.0028)],"M_Stahl",44)
    for i in range(44): t=2*pi*i/44; e=u*cos(t)+v*sin(t); p.fbox(o+e*.0152*k,n.cross(e),n,e,(-.0004*k,.0014*k,0),(.0004*k,.0029*k,.0004*k),"M_Stahl",0)       # knurled ring
    if art=="druck":
        D([(.0110,.0028),(.0110,.0060),(.0107,.0068),(.0100,.0072),(.0092,.0071),(.0084,.0066),(.0060,.0062),(0,.0060)],L_); symbol(p,o+n*.00635*k,u,v,n,sym,.0062*k,"M_TasterSchwarz" if f in ("Weiss","Gelb") else "M_TasterWeiss")
    elif art in ("leucht","melde"):                                             # ribbed lens, the lamp glows from the middle
        h=lambda R:(.0100 if art=="leucht" else .0074+.0056*math.sqrt(max(0,1-(R/.0112)**2))); RR=[.0104,.0098,.0092,.0086,.0080,.0074,.0068,.0062,.0056,.0050,.0044,.0038,.0030,.0020]; pr=[(.0110,.0028),(.0110,h(.0110)-.0006),(.0108,h(.0108))]+[(R,h(R)-(.00035 if i%2 else 0.)) for i,R in enumerate(RR)]+[(0,h(0))]
        z=11 if an else len(pr); D(pr[:z],L_); 
        if an: D(pr[z-1:],L_+"Glimm"); D([(.0044,h(.0044)+.00012),(.0030,h(.0030)+.00015),(0,h(0)+.0002)],AN,28)
    elif art=="dreh":
        D([(.0110,.0028),(.0110,.0078),(.0106,.0086),(.0098,.0090),(0,.0090)],"M_TasterSchwarz"); a=.7 if an else -.7; e=u*sin(a)+v*cos(a); q=e.cross(n); p.fbox(o,q,e,n,(-.0040*k,-.0108*k,.0088*k),(.0040*k,.0138*k,.0205*k),"M_TasterSchwarz",.0016*k); p.fbox(o,q,e,n,(-.0008*k,.0020*k,.0205*k),(.0008*k,.0128*k,.0207*k),"M_TasterWeiss",0); p.fbox(o,q,e,n,(-.0008*k,.0138*k,.0100*k),(.0008*k,.0140*k,.0190*k),"M_TasterWeiss",0)
    elif art=="schluessel":
        D([(.0110,.0028),(.0110,.0066),(.0104,.0076),(.0094,.0080),(.0074,.0080),(.0070,.0072),(0,.0072)],"M_Stahl"); B_((-.0009,-.0046,.0072),(.0009,.0046,.0075),"M_TasterSchwarz")
        if an: B_((-.0009,-.0040,.0074),(.0009,.0040,.0200),"M_Alublech",.0002); D([(.0,.0195),(.0,.0196)],"M_Stahl",4) if 0 else None; B_((-.0016,-.0105,.0195),(.0016,.0105,.0380),"M_TasterSchwarz",.0014); torus(p,o+n*.0405*k,v,n,.0058*k,.0008*k,"M_Stahl",24,8)
    p._f=ff
def messgeraet(p,o,u,v,n,b=.036,wert=.6):
    """Analogue panel meter: black bezel, white dial with scale, needle."""
    o,u,v,n=V(o),V(u),V(v),V(n); ff=p._f; p._f=1; p.fbox(o,u,v,n,(-b,-b,0),(b,b,.010),"M_Schwarz",.0025); p.fbox(o,u,v,n,(-b*.86,-b*.86,.010),(b*.86,b*.86,.0104),"M_TasterWeiss",0); c=o+u*b*.62-v*b*.62+n*.0106
    for i in range(21):
        t=pi/2+pi/2*i/20; d=u*cos(t)+v*sin(t); q=n.cross(d)*(.0009 if i%5 else .0014)*b/.036; r0_,r1_=b*(1.16 if i%5 else 1.08),b*1.27; p.poly([c+d*r0_-q*.5,c+d*r1_-q*.5,c+d*r1_+q*.5,c+d*r0_+q*.5],"M_TasterRot" if i<4 else "M_Schwarz",n)
    t=pi-pi/2*wert; d=u*cos(t)+v*sin(t); q=n.cross(d)*b*.022; p.poly([c-q+n*.0006,c+d*b*1.18+n*.0006,c+q+n*.0006],"M_Schwarz",n); p.cyl(c,c+n*.0022,b*.13,20,"M_Schwarz"); p._f=ff
def stuhl(p):
    """Operator chair: five-star base with twin castors, gas spring, moulded seat, tall back, headrest, armrests. Faces +Y, origin on the floor."""
    SW,ST_="M_Schwarz","M_StahlDunkel"; ff=p._f
    for i in range(5):
        t=2*pi*i/5+pi/2; d=V((cos(t),sin(t),0)); q=Z.cross(d); p.slab([d*.03+q*.028+Z*.075,d*.03-q*.028+Z*.075,d*.33-q*.014+Z*.070,d*.33+q*.014+Z*.070],Z*.035,"M_Alublech"); p.cyl(d*.315+Z*.05,d*.315+Z*.085,.011,10,"M_Stahl"); [p.cyl(d*.315+q*e+Z*.030,d*.315+q*(e+math.copysign(.018,e))+Z*.030,.030,18,SW) for e in (-.008,.008)]
    p.cyl((0,0,.07),(0,0,.13),.040,20,ST_); p.cyl((0,0,.13),(0,0,.30),.027,18,SW); p.cyl((0,0,.30),(0,0,.41),.016,16,"M_Stahl"); p.fbox((0,-.01,.40),X,Y,Z,(-.10,-.15,0),(.10,.13,.045),ST_,.012); p.cyl((.10,.02,.42),(.25,.03,.415),.006,8,"M_Stahl"); p.fbox((.26,.03,.415),X,Y,Z,(-.025,-.014,-.005),(.03,.014,.006),SW,.004)
    sm=lambda t:(lambda q:q*q*(3-2*q))(min(1,max(0,t)))
    schale(p,(0,.02,.445),X,Y,Z,.245,.240,.085,[(.040,-.004),(.008,.004),(0,.016),(.004,.026),(.018,.030)],"M_Paneel4")
    schale(p,(0,.02,.462),X,Y,Z,.243,.238,.090,[(.012,0),(.002,.014),(0,.034),(.003,.052),(.010,.062),(.018,.066),(.022,.0625),(.026,.066),(.045,.072),(.08,.076),(.13,.078),(.20,.079),(.228,.079)],"M_StoffSeite",lambda u,v:-.030*sm((v-.10)/.13)+.018*(u/.24)**4-.010*math.exp(-(u/.1)**2-((v+.03)/.12)**2),(.022,.0655))
    up,vo=V((0,-.17,.985)),V((0,.985,.17)); q=V((0,-.245,.86)); w_=lambda u,v:.030*math.exp(-((v+.17)/.11)**2)+.045*(u/.23)**2-.012
    schale(p,q-vo*.012,X,up,vo,.232,.325,.10,[(.05,-.030),(.010,-.022),(0,-.006),(.004,.006),(.016,.010)],"M_Paneel4",lambda u,v:.045*(u/.23)**2)
    schale(p,q,X,up,vo,.226,.318,.10,[(.010,0),(.001,.012),(0,.030),(.004,.046),(.012,.054),(.050,.056),(.054,.0525),(.058,.056),(.075,.061),(.11,.064),(.16,.066),(.21,.066)],"M_StoffSeite",w_,(.054,.0555))
    k=q+up*.435+vo*.03; [p.cyl(q+up*.30+X*e+vo*.004,k+X*e-up*.03,.007,10,"M_Stahl") for e in (-.05,.05)]; schale(p,k,X,up,vo,.135,.070,.050,[(.012,-.026),(0,-.012),(0,.018),(.006,.030),(.014,.034),(.03,.038),(.06,.040)],"M_Leder",lambda u,v:.020*(u/.13)**2,(.014,.0345))
    p.tube([(0,-.12,.425),(0,-.27,.43),(0,-.315,.50),(0,-.315,.70)],.020,12,ST_); p.fbox((0,-.305,.70),X,Y,Z,(-.07,-.02,-.09),(.07,.02,.09),ST_,.008)
    for s in (-1,1):
        p.tube([(s*.12,.0,.43),(s*.27,.0,.435),(s*.300,-.005,.47),(s*.300,-.01,.68)],.016,12,ST_); p.fbox((s*.300,-.01,.62),X,Y,Z,(-.022,-.035,-.07),(.022,.035,.07),SW,.008)
        schale(p,(s*.295,.02,.690),X,Y,Z,.045,.130,.040,[(.008,-.010),(0,0),(0,.014),(.004,.022),(.012,.026),(.025,.027),(.034,.027)],"M_Gummi")
    p.col_box((-.24,-.30,.05),(.24,.26,.53))
def leitstand(p,x0,x1,y0,y1,z,u,name):
    """Operator cabin: panels with joints, glazing on three sides, hinged glass door, inclined control desk, monitors, chair. u = side with the desk (+-Y); the door opens on the +X side."""
    H=2.55; SW,LK,SD="M_Paneel4","M_LackSchwarz","M_StahlDunkel"; W,D=x1-x0,y1-y0; M0=p.M.copy(); ML=M0@Matrix.Translation(((x0+x1)/2,(y0+y1)/2,z))@Matrix.Rotation(0 if u>0 else pi,4,"Z"); p.M=ML; a,b=W/2,D/2; sd=u; ff=p._f
    p.box((-a,-b,0),(a,b,.012),"M_Gummi"); p.fbox((0,0,H),X,Y,Z,(-a-.10,-b-.10,0),(a+.10,b+.10,.16),SW,.02); p.box((-a+.05,-b+.05,H-.012),(a-.05,b-.05,H),"M_Decke"); p.box((-a-.104,-b-.104,H+.03),(a+.104,b+.104,H+.042),"M_LichtWeiss")
    T0,T1,TH_=-b+.09,-b+.99,2.10
    for x in (-a,a):
        for y in (-b,b): p.fbox((x,y,0),X,Y,Z,(-.045,-.045,0),(.045,.045,H),SW,.008)
    def wand(o,r,n,L,voll=False,ab=0.):
        """Wall field from ab to L along r: sill panel, glass with gaskets, head rail."""
        o,r,n=V(o),V(r),V(n); k=max(1,round((L-ab)/1.15)); w=(L-ab)/k
        for i in range(k):
            q=ab+i*w; top=H if voll else .92
            for c0,c1 in (((.03,.45),(.47,.90)) if not voll else ((.03,.62),(.64,1.26),(1.28,1.90),(1.92,H-.02))): p.fbox(o,r,Z,n,(q+.006,c0,-.030),(q+w-.006,c1,.030),SW,.005)
            p.fbox(o,r,Z,n,(q,.0,-.024),(q+w,top,.024),SD,0)
            if not voll:
                p.fbox(o,r,Z,n,(q,.92,-.045),(q+w,.955,.045),"M_Alublech",.005); p.fbox(o,r,Z,n,(q,H-.07,-.035),(q+w,H,.035),SW,.004); p.poly([o+r*x+Z*c for x,c in ((q+.02,.955),(q+w-.02,.955),(q+w-.02,H-.07),(q+.02,H-.07))],"M_GlasKlar",n)
                if i: p.fbox(o,r,Z,n,(q-.022,.955,-.035),(q+.022,H-.07,.035),SW,.004)
                p._f=1; [p.fbox(o,r,Z,n,c,d,"M_Gummi",0) for c,d in (((q+.02,.955,-.010),(q+w-.02,.967,.010)),((q+.02,H-.082,-.010),(q+w-.02,H-.07,.010)))]; p._f=ff
        p.col_pts([o+r*x+n*g+Z*c for x in (ab,L) for g in (-.04,.04) for c in (0,H)])
    wand((-a+.045,b,0),X,Y,W-.09); wand((-a+.045,-b,0),X,-Y,W-.09,True); wand((-sd*a,-b+.045,0),Y,X*-sd,D-.09); wand((sd*a,-b,0),Y,X*sd,D-.045,False,T1-T0+.13+.0)
    # door: frame in the wall, leaf as its own part around the hinge
    xs=sd*a; p.fbox((xs,0,0),X,Y,Z,(-.045,T0-.05,0),(.045,T0,H),SW,.005); p.fbox((xs,0,0),X,Y,Z,(-.045,T1,0),(.045,T1+.05,H),SW,.005); p.fbox((xs,0,0),X,Y,Z,(-.035,T0,TH_+.01),(.035,T1,H),SW,.005); p.box((xs-.045,T0,.012),(xs+.045,T1,.020),"M_Stahl"); p.col_pts([(xs+g,y,c) for g in (-.04,.04) for y in (T0,T1) for c in (TH_+.01,H)])
    ps=ML@Matrix.Translation((xs,T0+.006,0)); d=beweglich(name+"_Leitstand_Tuer",ST,ps,lambda f,ps=ps:ps@Matrix.Rotation(sd*f*radians(88),4,"Z")); B=T1-T0-.012
    for c0,c1 in (((0,.02),(.075,TH_)),((B-.075,.02),(B,TH_)),((.075,.02),(B-.075,.22)),((.075,TH_-.085),(B-.075,TH_))): d.fbox((0,0,0),Y,Z,X*sd,(*c0,-.022),(*c1,.022),SW,.005)
    d.poly([(0,y,c) for y,c in ((.07,.21),(B-.07,.21),(B-.07,TH_-.08),(.07,TH_-.08))],"M_GlasKlar",X*sd); d.fbox((0,0,0),Y,Z,X*sd,(.09,.05,-.0235),(B-.09,.19,.0235),"M_Stahl",.002)
    for g in (-1,1):
        d.fbox((g*.022,B-.040,1.03),Y,Z,X*g,(-.018,-.10,0),(.018,.10,.006),"M_Stahl",.002); d.cyl((g*.026,B-.040,1.06),(g*.070,B-.040,1.06),.010,14,"M_Stahl"); d.tube([(g*.068,B-.040,1.06),(g*.070,B-.060,1.06),(g*.070,B-.165,1.06)],.0095,12,"M_Stahl"); d.cyl((g*.026,B-.040,.98),(g*.031,B-.040,.98),.013,16,SD)
    for c in (.25,1.05,1.85): d.cyl((sd*-.026,.0,c-.05),(sd*-.026,.0,c+.05),.011,14,"M_Stahl")
    d.fbox((-sd*.022,.16,TH_-.045),Y,Z,X*-sd,(-.12,-.028,0),(.12,.028,.045),"M_Alublech",.006); d.box((-.018,.03,.004),(.018,B-.03,.022),"M_Gummi"); d.col_box((-.022,0,.02),(.022,B,TH_))
    # desk with inclined control panel
    yv=b-.05; p.fbox((0,yv,.72),X,Y,Z,(-a+.06,-.86,0),(a-.06,0,.035),"M_Holz",.008); p.fbox((0,yv,.70),X,Y,Z,(-a+.08,-.83,-.03),(a-.08,-.80,.02),SD,.004); p.col_box((-a+.05,yv-.86,0),(a-.05,yv,.95))
    for x in (-a+.30,a-.30):
        p.fbox((x,yv-.42,.02),X,Y,Z,(-.21,-.36,0),(.21,.36,.68),SW,.008); p._f=1; [(p.fbox((x,yv-.78,c),X,Y,Z,(-.19,-.012,0),(.19,.004,.205),SD,.004),p.fbox((x,yv-.795,c+.165),X,Y,Z,(-.07,-.012,0),(.07,0,.012),"M_Stahl",.003)) for c in (.045,.265,.485)]; p._f=ff
    e=V((0,.94,.34)).normalized(); n=X.cross(e); o=V((0,yv-.50,.765)); L=.34; p.slab([(-a+.09,yv-.50,.755),(-a+.09,yv-.50,.768),(-a+.09,yv-.50+L*e.y,.768+L*e.z),(-a+.09,yv-.10,.768+L*e.z),(-a+.09,yv-.10,.755)],(W-.18,0,0),SW); p.fbox(o,X,e,n,(-a+.10,.008,0),(a-.10,L-.008,.006),"M_Alublech",.002)
    p._f=1; pt=lambda x,y,h=.006:o+X*x+e*y+n*h
    F4=(W-.20)/4; y1,y2,y3=L*.80,L*.53,L*.23; TS=lambda x,y,*q,**w:taster(p,pt(x,y,.008),X,e,n,*q,**w)
    for i in range(4):                                                          # drive | operation | doors and barriers | auxiliary: grouped like a real desk
        c=(-a+.10)+F4*(i+.5); sp=(F4-.07)/6; p.fbox(pt(c,L/2),X,e,n,(-F4/2+.008,-L/2+.016,0),(F4/2-.008,L/2-.016,.002),SD,.001); K=[c-sp*2.5+sp*j for j in range(6)]
        for g0,g1 in ((L*.05,L*.055),(L*.945,L*.95)): p.fbox(pt(c,0,.008),X,e,n,(-F4/2+.02,g0,0),(F4/2-.02,g1,.0004),"M_Alublech",0)
        if i in (0,2):
            [TS(K[j],y1,"leucht",f,an=q,sym=w_) for j,(f,q,w_) in enumerate((("Gruen",1,"gondel"),("Gruen",1,"tuer"),("Weiss",1,"licht"),("Weiss",0,"kreis"),("Gelb",0,"achtung"),("Rot",0,"halt")))]
            [TS(K[j],y2,"druck",f,sym=q) for j,(f,q) in enumerate((("Gruen","ein"),("Schwarz","li"),("Schwarz","re"),("Schwarz","auf"),("Schwarz","ab"),("Rot","aus")))]
            [TS(K[j],y3,t,an=q) for j,(t,q) in ((2,("dreh",0)),(3,("dreh",1)),(4,("dreh",0)),(5,("schluessel",i==0)))]
        else:
            [messgeraet(p,pt(K[0 if i==1 else 3]+.02+j*.088,L*.68,.008),X,e,n,.038,w_) for j,w_ in enumerate((.62,.38))]; [TS(K[(3 if i==1 else 0)+j]+(.018 if i==1 else -.012),y,t,f,an=q) for j,y,t,f,q in ((0,y1,"melde","Gruen",1),(1,y1,"melde","Gelb",0),(2,y1,"melde","Rot",0),(0,y2,"leucht","Weiss",1),(1,y2,"leucht","Blau",0),(2,y2,"leucht","Weiss",0))]
            [TS(K[j],y3,t,f,an=q) for j,t,f,q in ((0,"druck","Gruen",0),(1,"druck","Rot",0),(2,"druck","Schwarz",0),(3,"dreh","",1),(4,"dreh","",0),(5,"druck","Schwarz",0)) if not(i==3 and j==5)]
    for x in (-a+.17,a-.17): taster(p,pt(x,L*.24,.008),X,e,n,"not",k=1.15)
    for x in (-.13,.13): p.fbox((x*1.9,yv-.60,.755),X,Y,Z,(-.045,-.045,0),(.045,.045,.018),SD,.006); p.cyl((x*1.9,yv-.60,.773),(x*1.9,yv-.60,.795),.026,18,"M_Gummi",.014); p.cyl((x*1.9,yv-.60,.79),(x*1.9,yv-.605,.86),.007,10,"M_Stahl"); p.cyl((x*1.9,yv-.605,.852),(x*1.9,yv-.607,.895),.014,16,"M_Schwarz",.018)
    p.fbox((0,yv-.68,.755),X,Y,Z,(-.19,-.065,0),(.19,.065,.012),"M_Schwarz",.004); [p.fbox((-.172+i*.0246,yv-.725+j*.0235,.767),X,Y,Z,(-.0100,-.0095,0),(.0100,.0095,.004),SD,.0015) for i in range(15) for j in range(5)]; schale(p,(.30,yv-.76,.755),X,Y,Z,.029,.050,.026,[(0,0),(0,.010),(.004,.020),(.012,.027),(.024,.030)],"M_Schwarz")
    p.tube([(-.42,yv-.56,.78),(-.42,yv-.57,.95),(-.40,yv-.63,1.04),(-.38,yv-.70,1.06)],.005,8,"M_StahlDunkel"); p.cyl((-.38,yv-.70,1.06),(-.375,yv-.73,1.063),.011,12,"M_Schwarz")
    q=V((a-.36,yv-.70,.755)); p.fbox(q,X,Y,Z,(-.09,-.10,0),(.09,.10,.035),"M_Schwarz",.008); p.fbox(q+V((-.055,0,.045)),X,Y,Z,(-.022,-.10,-.010),(.022,.10,.020),"M_Schwarz",.010); [p.fbox(q+V((.005+i*.026,-.05+j*.026,.035)),X,Y,Z,(-.009,-.009,0),(.009,.009,.004),"M_Alublech",.002) for i in range(3) for j in range(4)]
    q=V((-a+.40,yv-.72,.755)); p.cyl(q,q+Z*.092,.040,24,"M_Weiss"); p.cyl(q+Z*.088,q+Z*.0925,.036,24,"M_Holz"); p.tube([q+V((-.038,0,.075)),q+V((-.066,0,.070)),q+V((-.066,0,.030)),q+V((-.038,0,.022))],.005,8,"M_Weiss")
    p._f=ff
    # rear: cabinet, shelf with folders, coat hooks, bin, ceiling lights
    xc=-sd*(a-.56); schrank(p,xc,-b+.28,0,Y); p.box((xc-.45,-b+.06,2.08),(xc+.45,-b+.36,2.105),"M_Holz"); p._f=1; [p.fbox((xc-.40+i*.062,-b+.20,2.105),X,Y,Z,(-.027,-.12,0),(.027,.12,.29),("M_WegBlau","M_Schwarz","M_Rot","M_Paneel4","M_Weiss")[(i*3)%5],.003) for i in range(11)]
    q=V((sd*(a-.95) if W>2.6 else sd*.02,-b+.035,1.65)); p.fbox(q,X,Z,Y,(-.16,-.025,0),(.16,.025,.014),"M_Holz",.004); [p.tube([q+V((x,.014,0)),q+V((x,.055,-.012)),q+V((x,.062,.022))],.0055,8,"M_Stahl") for x in (-.11,0,.11)]; p._f=ff
    p.cyl((-sd*(a-.20),b-1.15,.012),(-sd*(a-.20),b-1.15,.32),.10,20,SD,.12); p.M=M0
    c=ML.to_translation(); [strip(p,c.x,c.y+g,z+H-.012,min(1.4,W-.8)) for g in (-D*.22,D*.22)] if M0==Matrix() else None
    st_=part(name+"_Leitstand_Stuhl",ST); st_.pose=ML@Matrix.Translation((0,b-1.42,.012))@Matrix.Rotation(.22,4,"Z"); stuhl(st_)
    w=min(.62,(W-.5)/3); Q=ML.to_3x3()
    for i in range(3):
        x=(i-1)*(w+.03); g=(i-1)*-.22; n_=V((sin(g),-cos(g),0)); o=V((x,yv-.13-.0+(-.05 if i!=1 else 0),1.27)); p.M=ML; yk=V((-n_.x,-n_.y,0)); qh=o+yk*.090; p.cyl((o.x,yv-.055,.88),(o.x,yv-.055,.892),.052,28,SD); p.cyl((o.x,yv-.055,.892),(o.x,yv-.055,1.30),.015,20,"M_Alublech"); p.cyl((o.x,yv-.055,1.20),(o.x,yv-.055,1.245),.024,20,SD); p.beam((o.x,yv-.055,1.2225),qh+V((0,0,-.0475)),.026,.034,SD); p.cyl(qh+V((0,0,-.075)),qh+V((0,0,.03)),.017,18,SD); p.fbox(o+yk*.070,Z.cross(yk),Z,yk,(-.055,-.055,0),(.055,.055,.012),SD,.004); p.tube([o+yk*.075+Z*-.07,o+yk*.085+Z*-.13,(o.x+.02,yv-.05,1.05),(o.x+.018,yv-.05,.89)],.004,8,"M_Gummi"); p.M=M0
        bildschirm(f"{name}_Leitstand_{i+1}",ML@o,Q@n_,w-.03,(w-.03)*.5625,.010)
def schrank(p,x,y,z,n):
    """Two-door control cabinet: recessed plinth, folded housing, separate door leaves with radius edges, hinges, swing handle, louvres, rain edge."""
    n=V(n); u=Z.cross(n); o=V((x,y,z)); G_="M_Paneel2"; ff=p._f; fern(p,lambda:p.fbox(o,u,Z,n,(-.445,.0,-.22),(.445,2.0,-.0),G_,0)); p._f=1
    p.fbox(o,u,Z,n,(-.43,0,-.205),(.43,.10,-.035),"M_Schwarz",.004); p.fbox(o,u,Z,n,(-.445,.10,-.22),(.445,1.985,-.024),G_,.010); p.fbox(o,u,Z,n,(-.45,1.975,-.225),(.45,2.0,-.004),G_,.008); p.fbox(o,u,Z,n,(-.437,.108,-.026),(.437,1.968,-.019),"M_Gummi",0)
    for g in (-1,1):
        schale(p,o+u*g*.2205+Z*1.038-n*.020,u,Z,n,.2165,.927,.012,[(0,0),(0,.0150),(.0015,.0185),(.005,.0200)],G_)
        for c in (.30,1.04,1.78): p.cyl(o+u*g*.443+Z*(c-.045)-n*.012,o+u*g*.443+Z*(c+.045)-n*.012,.008,14,"M_Stahl")
        for c0 in (.20,): p.fbox(o+u*g*.22+Z*c0,u,Z,n,(-.115,0,0),(.115,.150,.003),G_,.001); [p.slab([o+u*(g*.22+a_)+Z*(c0+.016+i*.021+b_)+n*c_ for a_,b_,c_ in ((-.10,0,.003),(.10,0,.003),(.10,.004,.012),(-.10,.004,.012))],Z*.0022,"M_StahlDunkel") for i in range(6)]; [schraube(p,o+u*(g*.22+a_)+Z*(c0+b_)+n*.003,n,.0042) for a_ in (-.108,.108) for b_ in (.008,.142)]
        w_=o+u*g*.445-n*.12; [p.fbox(w_,n,Z,u*g,(-.075,c0,0),(.075,c1,.0022),G_,.001) for c0,c1 in ((.18,.98),(1.02,1.90))]                                             # pressed side panels
    p._f=ff
    p.fbox(o,u,Z,n,(-.345,1.09,0),(-.055,1.70,.006),"M_Alublech",.002); T=lambda x,z_,*q,**w:taster(p,o+u*(-.20+x*.082)+Z*z_+n*.006,u,Z,n,*q,k=1.35,**w); messgeraet(p,o-u*.262+Z*1.632+n*.006,u,Z,n,.045,.55); messgeraet(p,o-u*.138+Z*1.632+n*.006,u,Z,n,.045,.30)
    [T(x,1.515,"melde",f,an=q) for x,f,q in ((-1,"Gruen",1),(0,"Weiss",1),(1,"Rot",0))]; [T(x,1.425,"druck",f,sym=w_) for x,f,w_ in ((-1,"Gruen","ein"),(0,"Schwarz","tuer"),(1,"Rot","aus"))]; [T(x,1.335,t,an=q) for x,t,q in ((-1,"dreh",0),(0,"dreh",1),(1,"schluessel",0))]; T(0,1.205,"not"); p._f=1; [p.cyl(o+u*x+Z*z_+n*.006,o+u*x+Z*z_+n*.0085,.006,12,"M_Stahl") for x in (-.333,-.067) for z_ in (1.102,1.688)]; p._f=0
    p._f=1; h_=o+u*.052+Z*1.04; p.fbox(h_,u,Z,n,(-.016,-.105,0),(.016,.105,.006),"M_Schwarz",.003); p.fbox(h_,u,Z,n,(-.011,-.070,.006),(.011,.085,.020),"M_StahlDunkel",.005); p.cyl(h_+Z*-.086+n*.006,h_+Z*-.086+n*.011,.0095,20,"M_Stahl"); p.fbox(h_-Z*.086,u,Z,n,(-.001,-.005,.011),(.001,.005,.0113),"M_Schwarz",0)
    q=o+u*.22+Z*1.52+n*.0; p.slab([q+u*a_+Z*b_ for a_,b_ in ((-.040,-.034),(.040,-.034),(0,.036))],n*.0012,"M_Gelb"); p.fbox(q,u,Z,n,(-.0030,-.012,.0012),(.0030,.014,.0018),"M_Schwarz",0); p.fbox(q,u,Z,n,(-.0030,-.022,.0012),(.0030,-.017,.0018),"M_Schwarz",0); p._f=ff
def automat(p,x,y,z,n):
    """Self-service terminal for tickets: slim column with sloped touch screen, card reader, output tray and light line."""
    n=V(n); u=Z.cross(n); o=V((x,y,z)); SW="M_LackSchwarz"; ff=p._f; fern(p,lambda:p.fbox(o,u,Z,n,(-.34,0,-.42),(.34,1.86,-.02),"M_Rot",0)); p._f=1
    p.fbox(o,u,Z,n,(-.40,0,-.46),(.40,.03,.02),"M_StahlDunkel",.008)
    P=[(-.40,.03),(-.05,.03),(-.03,.05),(-.03,.93),(-.05,.985),(-.20,1.80),(-.23,1.84),(-.37,1.84),(-.40,1.81)]; p.slab([o-u*.325+n*a_+Z*b_ for a_,b_ in P],u*.65,"M_Rot"); [p.slab([o+u*g*.325+n*(a_*1.0+(.008 if a_>-.3 else -.008))+Z*(b_+(.010 if b_>1 else 0)) for a_,b_ in P],u*g*.020,SW) for g in (-1,1)]
    e=V(n*-.150+Z*.815).normalized(); f=u.cross(e).normalized(); q=o+n*-.125+Z*1.392; schale(p,q,u,e,f,.285,.345,.018,[(0,0),(0,.006),(.002,.009)],SW); p.poly([q+u*a_+e*b_+f*.0096 for a_,b_ in ((-.262,-.225),(.262,-.225),(.262,.322),(-.262,.322))],"M_BildschirmLeer",f,[(0,0),(1,0),(1,1),(0,1)])
    t=q-e*.285+f*.009; p.fbox(t+u*.15,u,e,f,(-.050,-.030,0),(.050,.030,.010),"M_Schwarz",.004); p.fbox(t+u*.15,u,e,f,(-.036,-.004,.010),(.036,.004,.0104),"M_TasterGruenGlimm",0); p.fbox(t-u*.10,u,e,f,(-.095,-.030,0),(.095,.030,.006),"M_Alublech",.002); p.fbox(t-u*.10,u,e,f,(-.075,-.004,.006),(.075,.004,.0063),"M_Schwarz",0)
    w=o+n*-.03+Z*.70; schale(p,w,u,Z,n,.17,.085,.020,[(0,0),(0,.006),(.004,.010),(.016,.010),(.020,.004)],"M_Alublech"); p.fbox(w,u,Z,n,(-.145,-.060,.003),(.145,.060,.005),"M_Schwarz",0); p.fbox(o,u,Z,n,(-.26,.12,-.031),(.26,.56,-.024),"M_Rot",.003); p.cyl(o+u*.225+Z*.35-n*.024,o+u*.225+Z*.35-n*.020,.012,18,"M_Stahl"); p.fbox(o,u,Z,n,(-.32,.034,-.028),(.32,.042,-.025),"M_LichtWeiss",0); p._f=ff; p.col_pts([o+u*a_+n*b_+Z*c for a_ in (-.35,.35) for b_ in (-.42,0) for c in (0,1.86)])
def kubus(p,x0,y0,x1,y1,z,h,tueren=()):
    """Room inside the hall: recessed plinth, vertical real battens on a dark back, rounded corner posts, light line below the top edge. tueren = door centres (x) on the -Y side."""
    ff=p._f; fern(p,lambda:p.box((x0,y0,z),(x1,y1,z+h),"M_Lamellen")); p._f=1; r_=.05; p.box((x0+.05,y0+.05,z),(x1-.05,y1-.05,z+.09),"M_Schwarz"); p.box((x0+.035,y0+.035,z+.09),(x1-.035,y1-.035,z+h-.02),"M_Schwarz"); p.box((x0-.012,y0-.012,z+h-.07),(x1+.012,y1+.012,z+h),"M_Schwarz"); p.box((x0-.002,y0-.002,z+h-.088),(x1+.002,y1+.002,z+h-.072),"M_LichtWeiss")
    [p.cyl((x,y,z+.09),(x,y,z+h-.09),r_,20,"M_Holz") for x in (x0+r_,x1-r_) for y in (y0+r_,y1-r_)]; T=.052
    for (a,b,c,d_,nn) in ((x0,x1,y0,0,-Y),(x0,x1,y1,0,Y),(y0,y1,x0,1,-X),(y0,y1,x1,1,X)):
        k=int((b-a-4*r_)/T); s0=(a+b)/2-(k-1)*T/2
        for i in range(k):
            g=s0+i*T
            if nn==-Y and any(abs(g-t)<.585 for t in tueren): continue
            q=V((g,c,z)) if not d_ else V((c,g,z)); v_=Z.cross(nn); p.fbox(q,v_,Z,nn,(-.018,.09,-.036),(.018,h-.09,0),"M_Holz",0)
    for t in tueren:                                                            # flush door with aluminium frame, lever and kick plate
        o=V((t,y0,z)); p.fbox(o,X,Z,-Y,(-.56,.09,-.036),(.56,h-.09,-.012),"M_Paneel4",.003)
        for a,b in (((-.50,0),(-.45,2.15)),((.45,0),(.50,2.15)),((-.45,2.10),(.45,2.15))): p.fbox(o,X,Z,-Y,(*a,-.03),(*b,.006),"M_Alublech",.003)
        p.fbox(o,X,Z,-Y,(-.446,.008,-.03),(.446,2.096,-.004),"M_Weiss",.003); p.fbox(o,X,Z,-Y,(-.41,.03,-.004),(.41,.20,-.002),"M_Stahl",.0008); p.cyl(o+V((.37,.004,1.05)),o+V((.37,-.006,1.05)),.026,24,"M_Stahl"); p.tube([o+V((.37,-.004,1.05)),o+V((.37,-.050,1.05)),o+V((.355,-.058,1.05)),o+V((.25,-.058,1.05))],.0095,12,"M_Stahl"); p.cyl(o+V((.37,.004,.96)),o+V((.37,-.004,.96)),.024,24,"M_Stahl"); p.fbox(o+V((.37,-.004,.96)),X,Z,-Y,(-.010,-.004,0),(.010,.004,.0006),"M_TasterGruenGlimm",0); [p.cyl(o+V((-.448,-.008,c-.05)),o+V((-.448,-.008,c+.05)),.008,12,"M_Stahl") for c in (.25,1.05,1.85)]
    p._f=ff; p.col_box((x0,y0,z),(x1,y1,z+h))
# ---- cabin course: closed test loop through the station and out over the line, keys with time
def bahn(F,x0,steig,draussen=46.,v_s=.35,v_l=3.6):
    """[(t,x,y,z,yaw)] in the local station frame. Cabins enter on y=-2.9, leave on y=+2.9; steig(x) = rope height above F+SEIL for x<x0."""
    P=[]; g=2.9; W=13.; z0=F+SEIL; xe=x0-draussen
    n=int(draussen/1.5); P+=[(xe+(x0-xe)*i/n,-g,0.) for i in range(n)]+[(x0+(W-x0)*i/10,-g,0.) for i in range(10)]+[(W+g*sin(pi*i/20),-g*cos(pi*i/20),pi*i/20) for i in range(20)]+[(W-(W-x0)*i/10,g,pi) for i in range(10)]+[(x0-(x0-xe)*i/n,g,pi) for i in range(n)]+[(xe-g*sin(pi*i/20),g*cos(pi*i/20),pi+pi*i/20) for i in range(21)]
    t=0.; o=[]
    for i,(x,y,w) in enumerate(P):
        if i: q=P[i-1]; d=math.hypot(x-q[0],y-q[1]); xm=(x+q[0])/2; f=min(1,max(0,(x0+3.-xm)/22.)); f=f*f*(3-2*f); w_=min(1,max(0,(xm-xe)/14.)); f=min(f,.24+.76*w_*w_*(3-2*w_)); t+=d/(v_s+(v_l-v_s)*f if xm>xe else v_s+(v_l-v_s)*.24)
        o.append((t,x,y,z0+(steig(x) if x<x0 else 0.),w))
    return o
def bahn_ort(B,t):
    T=B[-1][0]; t%=T
    for a,b in zip(B,B[1:]):
        if a[0]<=t<=b[0]: f=(t-a[0])/max(b[0]-a[0],1e-6); return [p_+(q_-p_)*f for p_,q_ in zip(a[1:],b[1:])]
    return list(B[-1][1:])
GONDELN=None
def gondeln(B,M,anzahl=4,zeigen=()):
    """Stores the course for the importer and puts preview cabins at the given times."""
    global GONDELN
    ro=M.to_euler().z; W_=[]
    for t,x,y,z,w in B: q=M@V((x,y,z)); W_.append([round(t,3),round(q.x*100,1),round(-q.y*100,1),round(q.z*100,1),round(-math.degrees(w+ro),2)])
    GONDELN={"anzahl":anzahl,"dauer":round(B[-1][0],3),"bahn":W_,"tueren":[[round(min(T),2),round(max(T),2)] for T in ([q[0] for q in B if 3.4<q[1]<9.8 and q[2]*s>2.8] for s in (-1,1))]}
    for i,(t,auf) in enumerate(zeigen):
        x,y,z,w=bahn_ort(B,t); L=M@Matrix.Translation((x,y,z))@Matrix.Rotation(w,4,"Z"); p=part(f"Vorschau_Gondel_{i}",PREV); p.vorschau=1; p.kc=PREV; p.M=L; klemme(p); kabine(p)
        for s in (-1,1): p.M=L@Matrix.Translation((s*TH*auf,-.075*(auf>0),0)); tuer(p,s)
        p.M=Matrix()
def zeit(B,x,s):
    """Time at which the course passes local x on side s."""
    return min((abs(q[1]-x)+(0 if q[2]*s>2 else 99),q[0]) for q in B)[1]
def stele(name,x,y,z,n,p):
    n=V(n); u=Z.cross(n); p.fbox((x,y,z),u,Z,n,(-.62,0,-.09),(.62,2.45,.09),"M_Paneel4",.015); p.fbox((x,y,z),u,Z,n,(-.75,-.05,-.22),(.75,.02,.22),"M_StahlDunkel",.01); p.col_box((x-.62*abs(u.x)-.1,y-.62*abs(u.y)-.1,z),(x+.62*abs(u.x)+.1,y+.62*abs(u.y)+.1,z+2.45))
    for i,s in enumerate((1,-1)): bildschirm(f"{name}_{'ab'[i]}",V((x,y,z+1.42))+n*s*.115,n*s,1.02,1.80,.03)
