# Roof grass for the mountain station; executed by moderne_stationen.py. Prototypes are single meshes, INST lists where they stand (Unreal: foliage).
PROTO={}; INST={}; FERN=[]; rn=random.Random(77)
def proto(n):
    p=Part(n,UM); PROTO[n]=p; INST[n]=[]; return p
def put(n,x,y,z,yaw=None,s=1.,nrm=None): INST[n].append((x,y,z,rn.uniform(0,6.283) if yaw is None else yaw,s,nrm))
def tuft(n,size,k,h0,h1,m,lean=.35):
    p=proto(n)
    for _ in range(k):
        c=V((rn.uniform(-size,size)/2,rn.uniform(-size,size)/2,-.03)); a=rn.uniform(0,6.283); o=V((cos(a),sin(a),0)); s=V((-o.y,o.x,0)); L=rn.uniform(h0,h1); w=.0075+L*.020; p.tone=rn.random(); l=rn.uniform(.05,lean); m1=c+Z*L*.55+o*L*l*.35; t=c+Z*L*(1-l*.35)+o*L*l
        i=p.verts([c-s*w,c+s*w,m1+s*w*.8,m1-s*w*.8,t]); p.face((i[0],i[1],i[2],i[3]),m,None,None,True); p.face((i[3],i[2],i[4]),m,None,None,True)
[tuft(f"SM_Gras_Wiese_{i}",1.5,230,.16,.52,"M_Halm") for i in (1,2,3)]; [tuft(f"SM_Gras_Rasen_{i}",1.5,300,.05,.15,"M_HalmRasen",.6) for i in (1,2)]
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
