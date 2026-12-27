# Real geometry for bricks, slabs, stones and lattice. Every piece is its own chamfered body with its own tone.
def clip2(q,a,b,c):
    """Keep the part of polygon q with a*x+b*y>=c."""
    o=[]
    for p,r in zip(q,q[1:]+q[:1]):
        d,e=a*p[0]+b*p[1]-c,a*r[0]+b*r[1]-c
        if d>=0: o.append(p)
        if d*e<0: f=d/(d-e); o.append((p[0]+(r[0]-p[0])*f,p[1]+(r[1]-p[1])*f))
    return o
def area2(q): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))/2
def ccw(q): return list(q) if area2(q)>0 else list(q)[::-1]
def inset2(q,d):
    r=q
    for a,b in zip(q,q[1:]+q[:1]):
        L=math.hypot(b[0]-a[0],b[1]-a[1])
        if L<1e-6: continue
        nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; r=clip2(r,nx,ny,nx*a[0]+ny*a[1]+d)
        if len(r)<3: return []
    o=[]
    for a in r:
        if not o or math.hypot(a[0]-o[-1][0],a[1]-o[-1][1])>1e-4: o.append(a)
    if len(o)>2 and math.hypot(o[0][0]-o[-1][0],o[0][1]-o[-1][1])<1e-4: o.pop()
    return o
rm=random.Random(5)
def stein(p,o,u,v,n,q,dp,bev,m,kipp=0.):
    """One body: polygon q in the plane (o;u,v), dp high along n, chamfered rim."""
    q2=inset2(q,bev)
    if len(q2)<3 or area2(q2)<1e-4: return
    if len(q2)!=len(q): q=q2; q2=inset2(q,bev*.5)
    if len(q2)!=len(q): return
    p.tone=rm.random(); cx,cy=q[0]; tx,ty=rm.uniform(-kipp,kipp),rm.uniform(-kipp,kipp); hz=lambda a:dp+(a[0]-cx)*tx+(a[1]-cy)*ty; ff=p._f; p._f=1; z0=max(0,dp-(.0125 if dp<.04 else .06))      # nothing is modelled below the joint
    A=p.verts([o+u*a[0]+v*a[1]+n*z0 for a in q]); C_=p.verts([o+u*a[0]+v*a[1]+n*hz(a) for a in q2]); k=len(q)
    for i in range(k): j=(i+1)%k; p.face((A[i],A[j],C_[j],C_[i]),m,(u*(q[j][1]-q[i][1])-v*(q[j][0]-q[i][0])))
    p.face(C_,m,n); p.tone=.5; p._f=ff
FERNMAT={"M_Klinker":"M_KlinkerFern","M_Pflaster":"M_PflasterFern"}
def fernflaeche(p,o,u,v,n,poly,dp,m):
    """One flat polygon stands in for all stones in the far model."""
    w=[V(o)+V(u)*a[0]+V(v)*a[1]+V(n)*dp for a in poly]; k=sum(((a-w[0]).cross(b-w[0]) for a,b in zip(w,w[1:]+w[:1])),V()); w=w if k.dot(V(n))>0 else w[::-1]; p.fern.append(([p.M@q for q in w],w,FERNMAT.get(m,m),False))
def platten(p,o,u,v,n,poly,w,h,fuge,dp,bev,m,bett="M_Fuge",verband=.5,kipp=0.,streu=0.,frei=(),org=(0,0)):
    """Slabs or bricks w x h over a convex polygon; frei = convex polygons left empty."""
    o,u,v,n=V(o),V(u),V(v),V(n); poly=ccw(poly); x0,x1=min(a[0] for a in poly),max(a[0] for a in poly); y0,y1=min(a[1] for a in poly),max(a[1] for a in poly); E_=[(-(b[1]-a[1]),b[0]-a[0],-(b[1]-a[1])*a[0]+(b[0]-a[0])*a[1]) for a,b in zip(poly,poly[1:]+poly[:1])]
    fernflaeche(p,o,u,v,n,poly,dp,m); p._f=1
    if bett: p.poly([o+u*a[0]+v*a[1]+n*max(0,dp-.009 if dp<.03 else dp-.012) for a in poly],bett,n)
    for j in range(math.floor((y0-org[1])/h),math.ceil((y1-org[1])/h)):
        s=(j%2)*verband*w+org[0]; y=org[1]+j*h
        for i in range(math.floor((x0-s)/w),math.ceil((x1-s)/w)):
            x=s+i*w; q=[(x+fuge/2,y+fuge/2),(x+w-fuge/2,y+fuge/2),(x+w-fuge/2,y+h-fuge/2),(x+fuge/2,y+h-fuge/2)]
            for a,b,c in E_:
                if any(a*z[0]+b*z[1]<c for z in q): q=clip2(q,a,b,c)
                if len(q)<3: break
            if len(q)<3 or area2(q)<.0004: continue
            cx,cy=sum(a[0] for a in q)/len(q),sum(a[1] for a in q)/len(q)
            if any(all((b[0]-a[0])*(cy-a[1])-(b[1]-a[1])*(cx-a[0])>0 for a,b in zip(f,f[1:]+f[:1])) for f in frei): continue
            stein(p,o,u,v,n,q,dp+rm.uniform(-streu,streu),bev,m,kipp)
    p._f=0
def klinker(p,o,u,n,poly,v=Z): platten(p,o,u,v,n,poly,.25,.075,.010,.014,.0035,"M_Klinker","M_Moertel",.5,.004,.0016)
def bruchstein(p,o,u,n,poly,v=Z):
    """Irregular courses of split stone in front of a dark core."""
    o,u,v,n=V(o),V(u),V(v),V(n); poly=ccw(poly); fernflaeche(p,o,u,v,n,poly,.07,"M_Naturstein"); p._f=1; p.poly([o+u*a[0]+v*a[1]+n*.004 for a in poly],"M_Fuge",n); p._f=0; y=min(a[1] for a in poly); y1=max(a[1] for a in poly); x0,x1=min(a[0] for a in poly),max(a[0] for a in poly)
    while y<y1:
        h=rm.uniform(.13,.27); x=x0-rm.random()*.3
        while x<x1:
            w=rm.uniform(.2,.62); g=.008; c=lambda:rm.uniform(0,.030); q=[(x+g+c(),y+g+c()*.6),(x+w-g-c(),y+g+c()*.6),(x+w-g-c(),y+h-g-c()*.6),(x+g+c(),y+h-g-c()*.6)]
            for a,b in zip(poly,poly[1:]+poly[:1]): q=clip2(q,-(b[1]-a[1]),b[0]-a[0],-(b[1]-a[1])*a[0]+(b[0]-a[0])*a[1]) if len(q)>2 else []
            if len(q)>2 and area2(q)>.004: stein(p,o,u,v,n,q,rm.uniform(.045,.10),.016,"M_Naturstein",.05)
            x+=w
        y+=h
def gitter(p,o,u,v,n,W,H,frei=(),s=.20,b=.034,t=.012,m="M_Weiss"):
    """Diagonal metal lattice of flat bars; frei = openings (x0,x1,y0,y1)."""
    o,u,v,n=V(o),V(u),V(v),V(n)
    for g in (1,-1):
        d=(u*g+v).normalized(); e=n.cross(d); k=-H if g>0 else 0.
        while k<(W if g>0 else W+H):
            iv=[(max(0,-k),min(H,W-k))] if g>0 else [(max(0,k-W),min(H,k))]                  # y range, x=k+g*y
            for a0,a1,c0,c1 in frei:
                lo,hi=(a0-k,a1-k) if g>0 else (k-a1,k-a0); lo,hi=max(lo,c0),min(hi,c1); iv=[z for a,c in iv for z in (((a,c),) if hi<=lo or hi<=a or lo>=c else ((a,lo),(hi,c)))]
            for a,c in iv:
                if c-a>.03: p.fbox(o+u*(k+g*a)+v*a+n*(0 if g>0 else t),d,e,n,(0,-b/2,0),((c-a)*2**.5,b/2,t),m,0); p.fernbox(o+u*(k+g*a)+v*a+n*(0 if g>0 else t),d,e,n,(0,-b/2,0),((c-a)*2**.5,b/2,t),m)
            k+=s
def blattwand(p,o,u,n,W,H,dichte=260):
    """Living wall from single folded leaves."""
    o,u,n=V(o),V(u),V(n); fernflaeche(p,o,u,Z,n,[(0,0),(W,0),(W,H),(0,H)],.08,"M_Laub"); p._f=1
    for _ in range(int(W*H*dichte)):
        c=o+u*rm.uniform(0,W)+Z*rm.uniform(0,H)+n*rm.uniform(.01,.13); a=rm.uniform(-1.2,1.2); d=(u*sin(a)-Z*cos(a)*.7+n*rm.uniform(.25,.9)).normalized(); q=d.cross(n).normalized(); L_=rm.uniform(.07,.17); w=L_*rm.uniform(.28,.42); f=d.cross(q).normalized()*w*.35; p.tone=rm.random()
        i=p.verts([c,c+d*L_*.45+q*w+f,c+d*L_-Z*L_*.12,c+d*L_*.45-q*w+f,c+d*L_*.5]); [p.face(k,"M_Laub",n) for k in ((i[0],i[1],i[4]),(i[1],i[2],i[4]),(i[2],i[3],i[4]),(i[3],i[0],i[4]))]
    p.tone=.5; p._f=0
def koerper(p,q,z0,z1,m,side="M_Sichtbeton"): p.slab([V((a,b,z0)) for a,b in q],(0,0,z1-z0),m,side); p.col_pts([V((a,b,z)) for a,b in q for z in (z0,z1)])
def belag(p,q,z,w=.8,h=.4,frei=(),u=X,v=Y): koerper(p,q,z-.35,z-.03,"M_Fuge"); platten(p,(0,0,z-.03),u,v,Z,q,w,h,.006,.03,.004,"M_Pflaster",None,.5,.0012,.0012,frei)
def rinne(p,a,b,z,w=.16):
    """Slot drain with steel grating."""
    a,b=V((*a,z)),V((*b,z)); d=(b-a).normalized(); s_=Z.cross(d); L_=(b-a).length; p.fbox(a,d,s_,Z,(0,-w/2,.0),(L_,w/2,.002),"M_Schwarz",0)
    for g in (-1,1): p.fbox(a,d,s_,Z,(0,g*w/2-.012,0),(L_,g*w/2+.012,.007),"M_StahlDunkel",0)
    for i in range(int(L_/.045)): p.fbox(a,d,s_,Z,(i*.045,-w/2,.002),(i*.045+.012,w/2,.006),"M_StahlDunkel",0)

# ---- glass shell: butt-jointed panes, slim white mullions, white diamond truss behind the glass, sharp edge profiles
def _strecke(poly,frei,a,b):
    """Parts of segment a-b inside the convex polygon and outside the convex openings."""
    def drin(q,t0,t1):
        q=ccw(q)
        for c,d in zip(q,q[1:]+q[:1]):
            nx,ny=-(d[1]-c[1]),d[0]-c[0]; f0=nx*(a[0]-c[0])+ny*(a[1]-c[1]); df=nx*(b[0]-a[0])+ny*(b[1]-a[1])
            if abs(df)<1e-9:
                if f0<0: return None
                continue
            t=-f0/df
            if df>0: t0=max(t0,t)
            else: t1=min(t1,t)
        return (t0,t1) if t1-t0>1e-6 else None
    iv=drin(poly,0.,1.); iv=[iv] if iv else []
    for q in frei:
        h=drin(q,0.,1.)
        if h: iv=[z for s,e in iv for z in ((s,min(e,h[0])),(max(s,h[1]),e)) if z[1]-z[0]>1e-4]
    L=math.hypot(b[0]-a[0],b[1]-a[1]); pt=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    return [(pt(s),pt(e)) for s,e in iv if (e-s)*L>.05]
def leiste(p,o,u,v,n,a,b,w,z0,z1,m,fase=None):
    d=(u*(b[0]-a[0])+v*(b[1]-a[1])); L=d.length; d=d/L; p.fbox(o+u*a[0]+v*a[1],d,n.cross(d),n,(0,-w/2,z0),(L,w/2,z1),m,fase)
def glashaut(p,o,u,v,n,poly,ebenen,frei=(),bw=2.4,x0=0.,matt=.14,rand=True,w=.20,innen=-.34):
    """Curtain wall on a convex polygon in (u,v); ebenen = heights of the horizontal bands, frei = openings as convex polygons."""
    o,u,v,n=V(o),V(u).normalized(),V(v).normalized(),V(n).normalized(); poly=ccw(poly); frei=[ccw(list(q)) for q in frei]; rg=random.Random(int(abs(o.x*7+o.y*13+o.z*3)*10)+len(poly))
    X0,X1=min(q[0] for q in poly),max(q[0] for q in poly); Y0,Y1=min(q[1] for q in poly),max(q[1] for q in poly); E_=[Y0]+[e for e in ebenen if Y0+.2<e<Y1-.2]+[Y1]
    i0=math.floor((X0-x0)/bw); i1=math.ceil((X1-x0)/bw)
    for i in range(i0,i1+1):
        x=x0+i*bw
        for a,b in _strecke(poly,frei,(x,Y0-1),(x,Y1+1)): leiste(p,o,u,v,n,a,b,.05,-.12,.045,"M_Weiss",.004)
        if i==i1: break
        for c,d in zip(E_,E_[1:]):
            q=[(x,c),(x+bw,c),(x+bw,d),(x,d)]
            for a,b in zip(poly,poly[1:]+poly[:1]): L=math.hypot(b[0]-a[0],b[1]-a[1]); nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; q=clip2(q,nx,ny,nx*a[0]+ny*a[1]) if len(q)>2 else []
            T=[q] if len(q)>2 else []
            for h in frei:                                                      # subtract the convex opening
                N=[]
                for t in T:
                    r=t
                    for a,b in zip(h,h[1:]+h[:1]):
                        if len(r)<3: break
                        L=math.hypot(b[0]-a[0],b[1]-a[1]); nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; k=nx*a[0]+ny*a[1]; out=clip2(r,-nx,-ny,-k); r=clip2(r,nx,ny,k)
                        if len(out)>2 and area2(out)>1e-3: N.append(out)
                T=N
            m="M_Milchglas" if rg.random()<matt else "M_GlasKlar"; tx,ty=rg.uniform(-.0016,.0016),rg.uniform(-.0016,.0016)      # panes are never perfectly parallel, reflections break slightly
            for t in T:
                t=inset2(t,.012)
                if len(t)>2: p.poly([o+u*a[0]+v*a[1]+n*(.03+(a[0]-x)*tx+(a[1]-c)*ty) for a in t],m,n)
            if d-c>1.2:                                                         # truss: one diamond over two panes
                g=(i%2==0); s=((x,c),(x+bw,d)) if g else ((x,d),(x+bw,c)); s2=((x,d),(x+bw,c)) if g else ((x,c),(x+bw,d))
                for (a,b),r in ((s,0),(s2,1)):
                    for a_,b_ in _strecke(poly,frei,a,b): leiste(p,o,u,v,n,a_,b_,w,innen-.16-r*.004,innen+r*.004,"M_Weiss",.008)
    for c in E_[1:-1]:
        for a,b in _strecke(poly,frei,(X0-1,c),(X1+1,c)): leiste(p,o,u,v,n,a,b,.07,-.14,.05,"M_Weiss",.004); leiste(p,o,u,v,n,a,b,.20,innen-.18,innen+.02,"M_Weiss",.008)
    if rand:
        for a,b in zip(poly,poly[1:]+poly[:1]): leiste(p,o,u,v,n,a,b,.16,-.18,.075,"M_Weiss",.006)
def glasdach(p,o,u,v,n,W,H,dick=.28):
    """Sloped roof: white edge, dark glass plates (glass-glass photovoltaics) with open joints."""
    o,u,v,n=V(o),V(u).normalized(),V(v).normalized(),V(n).normalized(); p.fbox(o,u,v,n,(0,0,-dick),(W,H,-.03),"M_Weiss",.01)
    platten(p,o-n*.03,u,v,n,[(.25,.25),(W-.25,.25),(W-.25,H-.25),(.25,H-.25)],2.4,1.2,.018,.05,.003,"M_GlasDunkel",None,0.,.0006,.0006)
    for a,b in (((0,0),(W,0)),((W,0),(W,H)),((W,H),(0,H)),((0,H),(0,0))): leiste(p,o,u,v,n,a,b,.18,-dick-.04,.07,"M_Weiss",.006)
