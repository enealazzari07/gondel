# Plants, cars and background; executed by kit.py. Prototypes are single meshes, INST lists where they stand (Unreal: foliage).
PROTO={}; INST={}; FERN=[]                                       # FERN: background plants, never exported
if 1: rn=random.Random(77)
def cardmat(n,tex,tl=.35,rough=.6):
    mat(n,tex=tex,rough=rough); T=mats[n].node_tree; b=next(x for x in T.nodes if x.type=="BSDF_PRINCIPLED"); im=next(x for x in T.nodes if x.type=="TEX_IMAGE"); out=next(x for x in T.nodes if x.type=="OUTPUT_MATERIAL"); L=T.links.new
    hs=T.nodes.new("ShaderNodeHueSaturation"); oi=T.nodes.new("ShaderNodeObjectInfo"); mr=T.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value=.72; mr.inputs[4].default_value=1.25; L(oi.outputs["Random"],mr.inputs[0]); L(mr.outputs[0],hs.inputs["Value"]); L(im.outputs[0],hs.inputs["Color"]); L(hs.outputs[0],b.inputs["Base Color"])
    tr=T.nodes.new("ShaderNodeBsdfTranslucent"); mx=T.nodes.new("ShaderNodeMixShader"); tp=T.nodes.new("ShaderNodeBsdfTransparent"); m2=T.nodes.new("ShaderNodeMixShader"); L(hs.outputs[0],tr.inputs[0]); mx.inputs[0].default_value=tl; L(b.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(im.outputs[1],m2.inputs[0]); L(tp.outputs[0],m2.inputs[1]); L(mx.outputs[0],m2.inputs[2]); L(m2.outputs[0],out.inputs[0]); b.inputs["Specular IOR Level"].default_value=.25
for n_ in ("Zweig","Zweig2","Tanne","Bluete"): cardmat("M_"+n_,n_)
mat("M_Rinde",tex="Rinde"); TILE["M_Rinde"]=1.6
def blade(n,c,c2):
    mat(n,c,.55); T=mats[n].node_tree; b=next(x for x in T.nodes if x.type=="BSDF_PRINCIPLED"); L=T.links.new; out=next(x for x in T.nodes if x.type=="OUTPUT_MATERIAL")
    ge=T.nodes.new("ShaderNodeNewGeometry"); rp=T.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color=(*c,1); rp.color_ramp.elements[1].color=(*c2,1); L(ge.outputs["Random Per Island"],rp.inputs[0]); L(rp.outputs[0],b.inputs["Base Color"]); tr=T.nodes.new("ShaderNodeBsdfTranslucent"); mx=T.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value=.4; L(rp.outputs[0],tr.inputs[0]); L(b.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0])
blade("M_Halm",(.17,.22,.075),(.46,.46,.22)); blade("M_HalmRasen",(.11,.20,.035),(.26,.34,.085))
def proto(n):
    p=Part(n,UM); PROTO[n]=p; INST[n]=[]; return p
def put(n,x,y,z,yaw=None,s=1.,nrm=None): INST[n].append((x,y,z,rn.uniform(0,6.283) if yaw is None else yaw,s,nrm))
def cardq(p,c,up,side,w,h,m,bend=0):
    """Leaf card growing from c along up; bend adds a droop with a second segment."""
    up,side=up.normalized(),side.normalized()
    if not bend: p.face(p.verts([c-side*w/2,c+side*w/2,c+side*w/2+up*h,c-side*w/2+up*h]),m,None,[(0,0),(1,0),(1,1),(0,1)],True); return
    a=c+up*h*.5; u2=(up+V((0,0,-bend))).normalized(); e=a+u2*h*.5; i=p.verts([c-side*w/2,c+side*w/2,a+side*w/2,a-side*w/2,e+side*w/2,e-side*w/2]); p.face((i[0],i[1],i[2],i[3]),m,None,[(0,0),(1,0),(1,.5),(0,.5)],True); p.face((i[3],i[2],i[4],i[5]),m,None,[(0,.5),(1,.5),(1,1),(0,1)],True)
rv=lambda: V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized()
def decid(n,H,m,spread=.62,dens=1.):
    p=proto(n); tips=[]
    def grow(q,d,L,r,l):
        k=5 if l<2 else 3; pts=[q]
        for i in range(k): d=(d+rv()*(.10 if l==0 else .22)+Z*(.05 if l else .0)).normalized(); q=q+d*L/k; pts.append(q)
        for i,(a,b) in enumerate(zip(pts,pts[1:])): f=lambda t:r*(1-.55*t); p.cyl(a,b,f(i/k),12 if l==0 else 7 if l<3 else 4,"M_Rinde",r2=f((i+1)/k),caps=False)
        if l>=3: tips.extend((a,d) for a in pts[1:]); return
        nb=(6,5,4)[l]
        for j in range(nb):
            t=(.42 if l==0 else .3)+(.58 if l==0 else .7)*(j+rn.random()*.7)/nb; i=min(k-1,int(t*k)); a=pts[i].lerp(pts[i+1],t*k-i); o=d.orthogonal().normalized(); o=Matrix.Rotation(j*2.4+rn.random(),3,d)@o; grow(a,(d*(1-spread)+o*spread+Z*.12).normalized(),L*rn.uniform(.5,.68),r*.45,l+1)
        grow(pts[-1],d,L*.55,r*.42,l+1)
    grow(V((0,0,-.3)),Z.copy(),H*.52,H*.021,0)
    for a,d in tips:
        for _ in range(max(1,int(8*dens))): u=(d+rv()*1.1+Z*.15).normalized(); s=rn.uniform(.42,.74)*H/9; cardq(p,a,u,u.cross(rv()),s*.95,s,m)
    p.col_box((-H*.02,-H*.02,0),(H*.02,H*.02,H*.4)); return p
def fir(n,H):
    p=proto(n); p.cyl((0,0,-.3),(0,0,H*.98),H*.017,9,"M_Rinde",r2=.015,caps=False); z=H*.05; k=0
    while z<H*.97:
        f=z/H; R=H*.235*(1-f)**.85+.18; nb=8 if f<.8 else 6
        for j in range(nb):
            a=j*2*pi/nb+k*.7+rn.uniform(-.25,.25); L=R*rn.uniform(.78,1.15); o=V((cos(a),sin(a),.10+.55*f)); sd=V((-sin(a),cos(a),rn.uniform(-.25,.25))); cardq(p,V((0,0,z+rn.uniform(-.12,.12))),o,sd,L*.72,L,"M_Tanne",.55*(1-f)+.12)
            if f<.85: q=V((cos(a)*L*.35,sin(a)*L*.35,z-.02)); cardq(p,q,V((cos(a+.5),sin(a+.5),-.35)),sd,L*.4,L*.6,"M_Tanne",.3)
        z+=.17+.30*(1-f)*H/11; k+=1
    for a in (0,1.05,2.1): cardq(p,V((0,0,H*.93)),Z,V((cos(a),sin(a),0)),.28,H*.07+.25,"M_Tanne")
    p.col_box((-.2,-.2,0),(.2,.2,2.5)); return p
def bush(n,R,m,k=520,m2=None):
    p=proto(n)
    for i in range(k):
        d=rv(); d.z=abs(d.z); q=V((d.x*R,d.y*R,d.z*R*.85))*rn.uniform(.45,.86); u=(d+rv()*.45+Z*.25).normalized(); s=rn.uniform(.24,.40)*R**.5; cardq(p,q,u,u.cross(rv()),s,s,m2 if m2 and rn.random()<.35 else m)
def tuft(n,size,k,h0,h1,m,lean=.35):
    p=proto(n)
    for _ in range(k):
        c=V((rn.uniform(-size,size)/2,rn.uniform(-size,size)/2,-.03)); a=rn.uniform(0,6.283); o=V((cos(a),sin(a),0)); s=V((-o.y,o.x,0)); L=rn.uniform(h0,h1); w=.0045+L*.012; l=rn.uniform(.05,lean); m1=c+Z*L*.55+o*L*l*.35; t=c+Z*L*(1-l*.35)+o*L*l
        i=p.verts([c-s*w,c+s*w,m1+s*w*.8,m1-s*w*.8,t]); p.face((i[0],i[1],i[2],i[3]),m,None,None,True); p.face((i[3],i[2],i[4]),m,None,None,True)
for i,(H,m) in enumerate(((9.5,"M_Zweig"),(8,"M_Zweig2"),(11,"M_Zweig"),(6.5,"M_Zweig")),1): decid(f"SM_Baum_Laub_{i}",H,m,(.62,.55,.6,.66)[i-1])
for i,H in enumerate((11,9,13),1): fir(f"SM_Baum_Tanne_{i}",H)
bush("SM_Strauch_1",1.,"M_Zweig2"); bush("SM_Strauch_2",1.4,"M_Zweig",700); bush("SM_Strauch_Bluete",1.1,"M_Bluete",560)
[tuft(f"SM_Gras_Wiese_{i}",1.5,750,.16,.52,"M_Halm") for i in (1,2,3)]; [tuft(f"SM_Gras_Rasen_{i}",1.5,1100,.05,.15,"M_HalmRasen",.6) for i in (1,2)]
def trees(kind,x,y,z,s=1.): put(rn.choice([k for k in PROTO if k.startswith("SM_Baum_"+kind)]),x,y,z-.05,None,s*rn.uniform(.85,1.12))
def scatter(kind,x0,x1,y0,y1,step,hf,ok,s=(.8,1.2),M=None):
    """Grass patches on the terrain; ok(x,y) must hold on the whole patch."""
    ks=[k for k in PROTO if k.startswith("SM_Gras_"+kind)]; ny=int((y1-y0)/step)
    for i in range(int((x1-x0)/step)):
        for j in range(ny):
            x,y=x0+(i+rn.random())*step,y0+(j+rn.random())*step
            if not all(ok(x+a,y+b) for a,b in ((0,0),(.8,0),(-.8,0),(0,.8),(0,-.8))): continue
            e=.5; nm=V((hf(x-e,y)-hf(x+e,y),hf(x,y-e)-hf(x,y+e),2*e)).normalized(); q=V((x,y,hf(x,y))); 
            if M: q=M@q; nm=M.to_3x3()@nm
            put(rn.choice(ks),*q,None,rn.uniform(*s),nm)
# ---------------------------------------------------------------- parked cars
for n_,c_ in (("Weiss",(.72,.73,.74)),("Silber",(.38,.40,.42)),("Schwarz",(.012,.013,.016)),("Rot",(.36,.012,.015)),("Gruen",(.42,.52,.03)),("Blau",(.02,.06,.20))):
    mat("M_Lack"+n_,c_,.25,.35 if n_ in("Silber","Blau") else 0); next(x for x in mats["M_Lack"+n_].node_tree.nodes if x.type=="BSDF_PRINCIPLED").inputs["Coat Weight"].default_value=1
mat("M_AutoGlas",(.012,.016,.02),.04); mat("M_Reifen",(.015,.015,.016),.85); mat("M_Felge",(.45,.46,.48),.3,.9); mat("M_Ruecklicht",(.35,.01,.01),.2); mat("M_Scheinwerfer",(.8,.82,.85),.1)
def car(n,paint):
    p=proto(n)
    def loft(st,m,n_=20,ex=.42,top=None):
        rows=[]
        for y,wb,wt,z0,z1 in st:
            q=[]
            for k in range(n_):
                a=2*pi*k/n_; c,s=cos(a),sin(a); cx=math.copysign(abs(c)**ex,c); sz=math.copysign(abs(s)**ex,s); f=(sz+1)/2; q.append((cx*(wb+(wt-wb)*f),y,z0+(z1-z0)*f))
            rows.append(p.verts(q))
        for r1,r2,s1 in zip(rows,rows[1:],st):
            for k in range(n_): j=(k+1)%n_; a=2*pi*(k+.5)/n_; p.face((r1[k],r1[j],r2[j],r2[k]),top if top and sin(a)>.55 and -.62<s1[0]<.72 else m,(cos(a),0,sin(a)),None,True)
        for r_,o in ((rows[0],-Y),(rows[-1],Y)): p.face(r_,m,o,None,True)
    loft([(-2.18,.62,.58,.38,.62),(-2.10,.80,.72,.30,.70),(-1.7,.88,.80,.24,.80),(-1.0,.90,.83,.24,.92),(-.3,.90,.85,.24,.96),(.9,.90,.85,.24,.98),(1.7,.89,.82,.24,.99),(2.06,.84,.78,.30,.95),(2.16,.70,.68,.40,.86)],"M_Lack"+paint)
    loft([(-1.12,.70,.68,.86,.90),(-.62,.78,.64,.88,1.28),(-.25,.80,.60,.88,1.43),(.4,.80,.60,.88,1.47),(1.1,.79,.58,.88,1.42),(1.55,.76,.58,.88,1.24),(1.98,.70,.66,.88,.96)],"M_AutoGlas",20,.5,"M_Lack"+paint)
    for s in (-1,1):
        for y in (-1.36,1.36): p.cyl((s*.70,y,.32),(s*.915,y,.32),.325,22,"M_Reifen"); p.cyl((s*.90,y,.32),(s*.925,y,.32),.21,16,"M_Felge"); p.cyl((s*.60,y,.36),(s*.905,y,.36),.385,22,"M_Schwarz")
        p.box((s*.62-.16,-2.17,.60),(s*.62+.16,-2.0,.71),"M_Scheinwerfer"); p.box((s*.64-.14,2.02,.72),(s*.64+.14,2.14,.86),"M_Ruecklicht"); p.box((s*.98-.1,-.72,.94),(s*.98+.1,-.56,1.06),"M_Lack"+paint)
        for y in (-.1,.95): p.beam((s*.79,y,.92),(s*.62,y,1.42),.02,.07,"M_Lack"+paint)
    p.box((-.5,-2.2,.34),(.5,-2.1,.5),"M_Schwarz"); p.col_box((-.9,-2.2,0),(.9,2.2,1.45))
for c_ in ("Weiss","Silber","Schwarz","Rot","Gruen","Blau"): car("SM_Auto_"+c_,c_)
def build_plants():
    """Hidden prototypes in the package plus linked instances for viewing."""
    IC=coll("Instanzen",UM); out={}
    for n,p in PROTO.items():
        if not INST[n]: continue
        p.kc=None; o=p.build(mats,KC[UM]); o.hide_render=True; o.hide_set(True); out[n]=o
        for k,(x,y,z,yaw,s,nm) in enumerate(INST[n]):
            q=bpy.data.objects.new(f"Inst_{n}_{k}",o.data); R=Matrix.Rotation(yaw,4,"Z"); R=(Z.rotation_difference(nm).to_matrix().to_4x4()@R) if nm else R; q.matrix_world=Matrix.Translation((x,y,z))@R@Matrix.Scale(s,4); IC.objects.link(q)
    for k,(n,x,y,z,s) in enumerate(FERN):
        if n in out: q=bpy.data.objects.new(f"Fern_{k}",out[n].data); q.location=(x,y,z); q.rotation_euler[2]=k*1.7; q.scale=(s,)*3; PREV.objects.link(q)
    return out
