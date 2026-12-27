"""Small mesh helper library. Units: metres, Z up."""
import bpy, math
from math import sin, cos, pi, radians
from mathutils import Vector as V, Matrix

TILE = {"M_Camo":32, "M_CamoUnten":16, "M_Beton":4, "M_Dach":8, "M_Holz":2.4,"M_Fliesen":2.4,"M_Lamellen":1.2,"M_Decke":2.4,"M_Noppen":1,"M_Putz":4,"M_Polster":1,"M_Blech":3}
X, Y, Z = V((1,0,0)), V((0,1,0)), V((0,0,1))

class Part:
    FASE = 0.                                        # chamfer of box edges in metres, set by kit.py
    tone = .5
    def __init__(s, name, col, origin=(0,0,0)):
        s.fern, s._f = [], 0                         # simple far model: (points, local points, material, smooth); _f: 0 both, 1 near only
        s.l, s.t = [], []                            # local coordinates (for UVs) and tone per vertex
        s.name, s.col, s.origin = name, col, V(origin)
        s.v, s.f, s.m, s.uv, s.sm, s.mats = [], [], [], [], [], []
        s.M = Matrix(); s.ucx = []
    def _mat(s, n):
        if n not in s.mats: s.mats.append(n)
        return s.mats.index(n)
    def verts(s, pts):
        k = len(s.v); pts = [V(p) for p in pts]; s.v += [s.M @ p for p in pts]; s.l += pts; s.t += [s.tone]*len(pts); return list(range(k, k+len(pts)))
    def face(s, idx, mat, out=None, uv=None, smooth=False):
        """out: local vector the face should look towards."""
        idx = list(idx)
        if out is not None:
            n = V(); p = [s.v[i] for i in idx]
            for a, b in zip(p, p[1:]+p[:1]): n += (a-p[0]).cross(b-p[0])
            if n.dot(s.M.to_3x3() @ V(out)) < 0:
                idx.reverse(); uv = uv[::-1] if uv else uv
        if s._f != 1 and s.FASE: s.fern.append(([s.v[i] for i in idx],[s.l[i] for i in idx],mat,smooth))
        s.f.append(idx); s.m.append(s._mat(mat)); s.uv.append(uv); s.sm.append(smooth)
    def poly(s, pts, mat, out=None, uv=None): s.face(s.verts(pts), mat, out, uv)
    def fbox(s, o, u, v, n, a, b, mat, fase=None):
        """Box in the frame (o;u,v,n) from local corner a to local corner b, edges chamfered."""
        lo = [min(p,q) for p,q in zip(a,b)]; hi = [max(p,q) for p,q in zip(a,b)]; w = min(s.FASE if fase is None else fase, .22*min(q-p for p,q in zip(lo,hi)))
        dm = sorted(q-p for p,q in zip(lo,hi)); ff = s._f
        if ff == -1: return s.fernbox(o,u,v,n,lo,hi,mat)
        s._f = 1
        if s.FASE and not ff and dm[1] > .035: s.fernbox(o,u,v,n,lo,hi,mat)
        try: s._fbox(o,u,v,n,a,b,mat,lo,hi,w)
        finally: s._f = ff
    def fernbox(s, o, u, v, n, lo, hi, mat):
        o = V(o); c = [o+u*x+v*y+n*z for z in (lo[2],hi[2]) for y in (lo[1],hi[1]) for x in (lo[0],hi[0])]; C = sum(c,V())/8
        for q in ((0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)):
            p = [c[i] for i in q]; k = (p[1]-p[0]).cross(p[2]-p[0])
            if k.dot(sum(p,V())/4-C) < 0: p.reverse()
            s.fern.append(([s.M@i for i in p],p,mat,False))
    def _fbox(s, o, u, v, n, a, b, mat, lo, hi, w):
        if w > .0008:
            o = V(o); I = {}; K = [(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)]; F = (u,v,n)
            for ax in range(3):
                pts = []
                for c in K: q = [(hi if c[d] else lo)[d]+(0 if d == ax else -w if c[d] else w) for d in range(3)]; pts.append(o+u*q[0]+v*q[1]+n*q[2])
                for c, i in zip(K, s.verts(pts)): I[ax,c] = i
            up = lambda c, d: tuple(1 if e == d else x for e, x in enumerate(c))
            for ax in range(3):
                d, e = [k for k in range(3) if k != ax]
                for g in (0,1):
                    c = tuple(g if k == ax else 0 for k in range(3)); s.face((I[ax,c],I[ax,up(c,d)],I[ax,up(up(c,d),e)],I[ax,up(c,e)]), mat, F[ax]*(1 if g else -1))
                for g in (0,1):
                    for h in (0,1):
                        c = [0,0,0]; c[d] = g; c[e] = h; c = tuple(c); s.face((I[d,c],I[d,up(c,ax)],I[e,up(c,ax)],I[e,c]), mat, F[d]*(1 if g else -1)+F[e]*(1 if h else -1))
            for c in K: s.face((I[0,c],I[1,c],I[2,c]), mat, sum((F[k]*(1 if c[k] else -1) for k in range(3)), V()))
            return
        o = V(o); c = [(x,y,z) for z in (a[2],b[2]) for y in (a[1],b[1]) for x in (a[0],b[0])]
        P = [o+u*x+v*y+n*z for x,y,z in c]; i = s.verts(P)
        for q, d in (((0,1,3,2),-n),((4,5,7,6),n),((0,1,5,4),-v),((2,3,7,6),v),((0,2,6,4),-u),((1,3,7,5),u)):
            s.face([i[k] for k in q], mat, d)
    def box(s, a, b, mat): s.fbox((0,0,0), X, Y, Z, a, b, mat)
    def beam(s, p, q, w, h, mat):
        p, q = V(p), V(q); d = q-p; L = d.length; d.normalize()
        side = d.cross(Z) if abs(d.z) < .99 else V((0,1,0)).cross(d); side.normalize(); up = side.cross(d)
        s.fbox(p, d, side, up, (0,-w/2,-h/2), (L,w/2,h/2), mat)
    def cyl(s, p, q, r, n, mat, r2=None, caps=True, capmat=None):
        if s.FASE and not s._f:
            s._f = 1; s.cyl(p,q,r,n,mat,r2,caps,capmat); s._f = 0
            if r < .03: return
            k = (len(s.v),len(s.f),len(s.m)); ls = [s.v,s.l,s.t,s.f,s.m,s.uv,s.sm]; ln = [len(x) for x in ls]; s._f = -1; s.cyl(p,q,r,min(n,8 if r<.5 else 14),mat,r2,caps,capmat); s._f = 0
            for x,m in zip(ls,ln): del x[m:]
            return
        p, q = V(p), V(q); d = (q-p).normalized(); r2 = r if r2 is None else r2
        a = d.orthogonal().normalized(); b = d.cross(a)
        ds = [a*cos(2*pi*k/n)+b*sin(2*pi*k/n) for k in range(n)]
        A = s.verts([p+e*r for e in ds]); B = s.verts([q+e*r2 for e in ds])
        for k in range(n):
            j = (k+1) % n; s.face((A[k],A[j],B[j],B[k]), mat, ds[k]+ds[j], None, n > 7)
        if caps:
            s.poly([p+e*r for e in ds], capmat or mat, -d); s.poly([q+e*r2 for e in ds], capmat or mat, d)
    def tube(s, pts, r, n, mat):
        """Continuous rope through the points."""
        if s.FASE and not s._f:
            s._f = 1; s.tube(pts,r,n,mat); s._f = 0; return
        pts = [V(p) for p in pts]; rings = []
        for i, p in enumerate(pts):
            d = (pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            a = d.cross(Z).normalized(); b = a.cross(d)
            rings.append((s.verts([p+(a*cos(2*pi*k/n)+b*sin(2*pi*k/n))*r for k in range(n)]), a, b))
        for (A,a,b), (B,_,_) in zip(rings, rings[1:]):
            for k in range(n):
                j = (k+1) % n; t = 2*pi*(k+.5)/n
                s.face((A[k],A[j],B[j],B[k]), mat, a*cos(t)+b*sin(t), None, True)
    def revolve(s, prof, n, mat, uvR=None, tile=16, c=(0,0), closed_out=1):
        """Surface of revolution; prof = [(r,z)...]. uvR gives arc-length mapping."""
        rows = [s.verts([(c[0]+r*cos(2*pi*k/n), c[1]+r*sin(2*pi*k/n), z) for k in range(n)]) for r, z in prof]
        L = 0
        for (r0,z0),(r1,z1),A,B in zip(prof, prof[1:], rows, rows[1:]):
            dl = math.hypot(r1-r0, z1-z0)
            for k in range(n):
                j = (k+1) % n; t = 2*pi*(k+.5)/n; nr, nz = (z1-z0)/dl, -(r1-r0)/dl
                out = V((nr*cos(t), nr*sin(t), nz))*closed_out; uv = None
                if uvR: 
                    f = lambda q, l: (2*pi*q/n*uvR/tile, l/tile); uv = [f(k,L), f(k+1,L), f(k+1,L+dl), f(k,L+dl)]
                s.face((A[k],A[j],B[j],B[k]), mat, out, uv, True)
            L += dl
    def slab(s, pts, th, mat, side=None):
        """Extrude a planar polygon by vector th."""
        pts = [V(p) for p in pts]; th = V(th); c = sum(pts, V())/len(pts)
        s.poly(pts, mat, -th); s.poly([p+th for p in pts], mat, th)
        for a, b in zip(pts, pts[1:]+pts[:1]): 
            e = (b-a).cross(th)
            if e.dot((a+b)/2-c) < 0: e = -e
            s.poly([a, b, b+th, a+th], side or mat, e)
    def window(s, o, u, v, n, r, div=(1,1), glass="M_Glas", frame="M_Rahmen", depth=0., fw=.07, proud=.06):
        """Framed glazing in rect r=(u0,u1,v0,v1), glass plane at n=-depth."""
        u0,u1,v0,v1 = r; o = V(o); a, b = -depth-.05, -depth+proud
        B = lambda x0,x1,y0,y1: s.fbox(o,u,v,n,(x0,y0,a),(x1,y1,b),frame)
        B(u0,u1,v0,v0+fw); B(u0,u1,v1-fw,v1); B(u0,u0+fw,v0+fw,v1-fw); B(u1-fw,u1,v0+fw,v1-fw)
        for k in range(1,div[0]): x=u0+(u1-u0)*k/div[0]; B(x-fw/2,x+fw/2,v0+fw,v1-fw)
        for k in range(1,div[1]): y=v0+(v1-v0)*k/div[1]; B(u0+fw,u1-fw,y-fw/2,y+fw/2)
        g = -depth; P=[o+u*x+v*y+n*g for x,y in ((u0+fw,v0+fw),(u1-fw,v0+fw),(u1-fw,v1-fw),(u0+fw,v1-fw))]
        s.poly(P, glass, n)
        if glass == "M_Glas": s.poly([p-n*.02 for p in P], glass, -n)
    def wall(s, o, u, n, W, H, t, holes=(), mat="M_Camo", inner="M_Innen", uvo=(0,0), div=(2,1), glass="M_Glas", v=Z, ends=True, col=True):
        """Wall with real openings. o = lower left corner seen from outside."""
        o = V(o); T = TILE.get(mat, 4); us = sorted({0,W,*[h[0] for h in holes],*[h[1] for h in holes]})
        vs = sorted({0,H,*[h[2] for h in holes],*[h[3] for h in holes]})
        P = lambda x,y,d: o+u*x+v*y-n*d
        for x0,x1 in zip(us,us[1:]):
            for y0,y1 in zip(vs,vs[1:]):
                xm,ym=(x0+x1)/2,(y0+y1)/2
                if any(h[0]<xm<h[1] and h[2]<ym<h[3] for h in holes): continue
                q=((x0,y0),(x1,y0),(x1,y1),(x0,y1))
                s.poly([P(x,y,0) for x,y in q], mat, n, [((x+uvo[0])/T,(y+uvo[1])/T) for x,y in q])
                s.poly([P(x,y,t) for x,y in q], inner, -n)
        def rim(r, sg, sides=True):
            a,b,c,d=r
            for p,q,e in (((a,c),(b,c),-v),((a,d),(b,d),v),((a,c),(a,d),-u),((b,c),(b,d),u))[:4 if sides else 2]:
                s.poly([P(*p,0),P(*q,0),P(*q,t),P(*p,t)], "M_Weiss", e*sg)
        rim((0,W,0,H),1,ends)
        for h in holes:
            
            rim(h[:4],-1); g=h[5] if len(h)>5 else glass
            if g != "TUER": s.window(o,u,v,n,h[:4],h[4] if len(h)>4 else div,g,depth=t*.55)
        if col:
            D=[h for h in holes if len(h)>5 and h[5]=="TUER"]; cu=sorted({0,W,*[h[0] for h in D],*[h[1] for h in D]})
            for a,b in zip(cu,cu[1:]):
                k=[(0,H)]
                for h in D:
                    if h[0]<(a+b)/2<h[1]: k=[(0,h[2]),(h[3],H)] if len(k)==1 else [(k[0][0],min(k[0][1],h[2])),(min(h[3],k[0][1]+99),h[2]),(max(h[3],k[-1][0]),H)]
                for c,d in k:
                    if d-c>.02: s.col_pts([P(x,y,e) for x in (a,b) for y in (c,d) for e in (0,t)])
    def rail(s, pts, h=1.05, mat="M_Stahl", step=2., bars=2, col=True):
        for a, b in zip(pts, pts[1:]):
            a, b = V(a), V(b)
            if col: sd=(b-a).cross(Z).normalized()*.04; s.col_pts([q+sd*e+Z*z for q in (a,b) for e in (-1,1) for z in (0,h)])
            L=(b-a).length; k=max(1,round(L/step))
            for i in range(k+1): p=a.lerp(b,i/k); s.beam(p,p+Z*h,.05,.05,mat)
            for i in range(1,bars+1): s.beam(a+Z*h*i/bars,b+Z*h*i/bars,.045,.045,mat)
    def lattice(s, base, top, w0, w1, n, mat, t=.12):
        """Square lattice mast between two points."""
        base, top = V(base), V(top); lv=[]
        for i in range(n+1):
            f=i/n; c=base.lerp(top,f); w=(w0+(w1-w0)*f)/2
            lv.append([c+V((a*w,b*w,0)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))])
        for A,B in zip(lv,lv[1:]):
            for k in range(4):
                j=(k+1)%4; s.beam(A[k],B[k],t,t,mat); s.beam(A[k],B[j],t*.55,t*.55,mat); s.beam(A[j],B[k],t*.55,t*.55,mat); s.beam(B[k],B[j],t*.6,t*.6,mat)
    def text(s, txt, o, u, v, n, h, mat, font):
        """Flat text centred at o."""
        c=bpy.data.curves.new("t","FONT"); c.body=txt; c.font=font; c.align_x="CENTER"; c.align_y="CENTER"; c.size=h/.72; c.resolution_u=3
        ob=bpy.data.objects.new("t",c); me=ob.to_mesh()
        i=s.verts([V(o)+u*p.co.x+v*p.co.y+n*p.co.z for p in me.vertices])
        for f in me.polygons: s.face([i[k] for k in f.vertices],mat,n)
        ob.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.curves.remove(c)
    def floor(s, x0,x1,y0,y1, top, th, mat, under="M_Decke", holes=(), side="M_Beton", col=True):
        """Horizontal slab with rectangular openings (x0,x1,y0,y1) and collision."""
        xs=sorted({x0,x1,*[h[0] for h in holes],*[h[1] for h in holes]}); ys=sorted({y0,y1,*[h[2] for h in holes],*[h[3] for h in holes]})
        for a,b in zip(xs,xs[1:]):
            for c,d in zip(ys,ys[1:]):
                if any(h[0]<(a+b)/2<h[1] and h[2]<(c+d)/2<h[3] for h in holes): continue
                s.poly([(a,c,top),(b,c,top),(b,d,top),(a,d,top)],mat,Z); s.poly([(a,c,top-th),(b,c,top-th),(b,d,top-th),(a,d,top-th)],under,-Z)
                if col: s.col_box((a,c,top-th),(b,d,top))
        for k,(a,b,c,d) in enumerate([(x0,x1,y0,y1),*holes]):
            g=1 if k==0 else -1
            for p,q,e in (((a,c),(b,c),-Y),((a,d),(b,d),Y),((a,c),(a,d),-X),((b,c),(b,d),X)):
                s.poly([(*p,top-th),(*q,top-th),(*q,top),(*p,top)],side,e*g)
    def stairs(s, x0,x1,y0,y1,z0,z1, mat="M_Fliesen", rails=(1,1), side="M_StahlDunkel"):
        """Straight flight along X from (x0,z0) up to (x1,z1), with nosings, soffit, handrails, ramp collision."""
        n=round((z1-z0)/.168); rs=(z1-z0)/n; ru=(x1-x0)/n; g=1 if x1>x0 else -1
        for k in range(n):
            a,b=x0+k*ru,x0+(k+1)*ru; z=z0+(k+1)*rs; lo,hi=min(a,b),max(a,b)
            s.box((lo,y0+.06,z-rs-.02),(hi,y1-.06,z),mat); s.box((min(a,a+g*.05),y0+.06,z-.03),(max(a,a+g*.05),y1-.06,z+.004),"M_Gelb")
        s.slab([(x0,y0+.06,z0-.02),(x1,y0+.06,z1-rs-.02),(x1,y1-.06,z1-rs-.02),(x0,y1-.06,z0-.02)],(0,0,-.16),"M_Putz")
        for y in (y0+.03,y1-.03): s.beam((x0,y,z0+.05),(x1,y,z1-.05),.06,.42,side)
        for y,on in ((y0+.05,rails[0]),(y1-.05,rails[1])):
            if on: s.rail([(x0,y,z0+rs),(x1,y,z1)],1.0,"M_Stahl",1.4,3)
        s.col_pts([(x,y,z) for x,q in ((x0,z0),(x1,z1)) for y in (y0,y1) for z in (q,q-.35)])
    def ring(s, r0,r1,z0,z1, a0,a1,n, mat, top=None, under=None, col=True, c=(0,0)):
        """Closed annular sector (angles in degrees)."""
        full=abs(a1-a0-360)<1e-6; A=[radians(a0+(a1-a0)*k/n) for k in range(n+1)]
        P=lambda r,a,z:(c[0]+r*cos(a),c[1]+r*sin(a),z)
        for a,b in zip(A,A[1:]):
            m=(a+b)/2; o=V((cos(m),sin(m),0))
            s.poly([P(r1,a,z0),P(r1,b,z0),P(r1,b,z1),P(r1,a,z1)],mat,o); s.poly([P(r0,a,z0),P(r0,b,z0),P(r0,b,z1),P(r0,a,z1)],mat,-o)
            s.poly([P(r0,a,z1),P(r1,a,z1),P(r1,b,z1),P(r0,b,z1)],top or mat,Z); s.poly([P(r0,a,z0),P(r1,a,z0),P(r1,b,z0),P(r0,b,z0)],under or mat,-Z)
            if col: s.col_pts([P(r,t,z) for r in (r0,r1) for t in (a,b) for z in (z0,z1)])
        if not full:
            for a,g in ((A[0],-1),(A[-1],1)): s.poly([P(r0,a,z0),P(r1,a,z0),P(r1,a,z1),P(r0,a,z1)],mat,V((-sin(a),cos(a),0))*g)
    def pane(s, y, th, poly, holes, mat, col=True):
        """Vertical plate in the local XZ plane at y with rectangular door holes (x0,x1,z0,z1); poly convex."""
        def clip(q,ax,lim,sg):
            o=[]
            for a,b in zip(q,q[1:]+q[:1]):
                da,db=(a[ax]-lim)*sg,(b[ax]-lim)*sg
                if da>=0: o.append(a)
                if da*db<0: f=da/(da-db); o.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f))
            return o
        xs=[-99]+sorted(v for h in holes for v in h[:2])+[99]
        for a,b in zip(xs,xs[1:]):
            st=clip(clip(poly,0,a,1),0,b,-1); h=next((h for h in holes if h[0]<=(a+b)/2<=h[1]),None)
            for q in ([st] if not h else [clip(st,1,h[2],-1),clip(st,1,h[3],1)]):
                if len(q)<3: continue
                P=[(x,y,z) for x,z in q]; s.slab(P,(0,th,0),mat)
                if col: s.col_pts(P+[(x,y+th,z) for x,z in q])
    def sign(s, key, c, n, w=2.4, back=None):
        """Illuminated sign centred at c, readable from the side n points to."""
        from signs import uv
        c,n=V(c),V(n).normalized(); u=Z.cross(n); h=w/6.4; s.fbox(c,u,Z,n,(-w/2-.03,-h/2-.03,-.05),(w/2+.03,h/2+.03,.05),"M_StahlDunkel")
        for k,g in ((key,1),(back,-1)):
            if not k: continue
            a,b,d,e=uv(k); s.poly([c+u*g*x*w/2+Z*z*h/2+n*g*.056 for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))],"M_Schilder",n*g,[(a,d),(b,d),(b,e),(a,e)])
    SCREEN="M_Bildschirm"
    def screen(s, i, c, n, w=1.3):
        c,n=V(c),V(n).normalized(); u=Z.cross(n); s.fbox(c,u,Z,n,(-w/2-.03,-w/2-.03,-.06),(w/2+.03,w/2+.03,0),"M_Schwarz")
        s.poly([c+u*x*w/2+Z*z*w/2+n*.006 for x,z in ((-1,-1),(1,-1),(1,1),(-1,1))],s.SCREEN,n,[(0,0),(1,0),(1,1),(0,1)])
    def door(s, o, u, n, w, h, mat="M_Rahmen", leaves=True, t=.3):
        """Frame with open sliding glass leaves; o = lower left corner of the opening on the outer face."""
        o=V(o)
        for a,b,c,d in ((-.09,0,0,h+.09),(w,w+.09,0,h+.09),(-.09,w+.09,h,h+.09)): s.fbox(o,u,Z,n,(a,c,-t-.03),(b,d,.03),mat)
        s.fbox(o,u,Z,n,(0,-.01,-t-.02),(w,.012,.02),"M_Stahl")
        if leaves:
            for a,b in ((-w*.42,.1),(w-.1,w*1.42)): s.window(o-n*(t+.07),u,Z,n,(a,b,.02,h),(1,2),"M_Glas",proud=.0,fw=.05)
    def col_box(s, a, b):
        s.ucx.append([s.M@V((x,y,z)) for x in (a[0],b[0]) for y in (a[1],b[1]) for z in (a[2],b[2])])
    def col_pts(s, pts): s.ucx.append([s.M@V(p) for p in pts])
    def build(s, mats, colcol):
        import bmesh
        me=bpy.data.meshes.new(s.name); me.from_pydata([p-s.origin for p in s.v],[],s.f)
        for m in s.mats: me.materials.append(mats[m])
        me.polygons.foreach_set("material_index",s.m); me.polygons.foreach_set("use_smooth",s.sm)
        L=me.uv_layers.new(name="UVMap").data; A=me.color_attributes.new("Ton","FLOAT_COLOR","POINT"); A.data.foreach_set("color",[c for t in s.t for c in (t,t,t,1.)])
        for p,uv,mi in zip(me.polygons,s.uv,s.m):
            T=TILE.get(s.mats[mi],4); W=[s.l[i] for i in p.vertices]; n=sum(((a-W[0]).cross(b-W[0]) for a,b in zip(W,W[1:]+W[:1])),V()); n=n.normalized() if n.length>0 else Z; ax=max(range(3),key=lambda k:abs(n[k])+(.05 if k==2 else 0))
            for c,li in enumerate(p.loop_indices):
                if uv: L[li].uv=uv[c]
                else:
                    q=s.l[me.loops[li].vertex_index]
                    L[li].uv=((q.y,q.z) if ax==0 else (q.x,q.z) if ax==1 else (q.x,q.y)); L[li].uv/=T
        ob=bpy.data.objects.new(s.name,me); ob.location=s.origin; s.col.objects.link(ob)
        for k,pts in enumerate(s.ucx,1):
            bm=bmesh.new(); [bm.verts.new(p-s.origin) for p in pts]
            r=bmesh.ops.convex_hull(bm,input=bm.verts)
            bmesh.ops.delete(bm,geom=list({g for g in r["geom_interior"]+r["geom_unused"] if isinstance(g,bmesh.types.BMVert)}),context="VERTS")
            m=bpy.data.meshes.new("c"); bm.to_mesh(m); bm.free()
            c=bpy.data.objects.new(f"UCX_{s.name}_{k:02d}",m); m.name=c.name; c.location=s.origin; c.display_type="WIRE"; c.hide_render=True; colcol.objects.link(c)
        return ob
