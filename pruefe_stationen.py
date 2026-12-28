"""Walks every route and waiting place of a modern station: floor under foot, step height, body clearance (radius 0.25 m, height 1.8 m) against
visible meshes and UCX collision; reports places where the exit crosses another route. Run: blender -b Talstation.blend -P pruefe_stationen.py"""
import bpy,json,sys,os
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
if not bpy.data.filepath: bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[-1]))
N=os.path.basename(bpy.data.filepath)[:-6]; J=json.load(open(bpy.path.abspath(f"//export/{N}_npc_wege.json"),encoding="utf8")); O=bpy.data.objects; bpy.context.view_layer.update()
frei=lambda n:any(q in n for q in ("Wegmarkierung","Drehkreuz","Schwenktor","_FERN","Leitlinien"))                                       # turning parts give way, strips are flat
def bvh(L):
    vs,fs,own=[],[],[]
    for o in L:
        M=o.matrix_world
        if o.name.startswith("UCX_") and o.name[4:].rsplit("_",1)[0] in O: M=O[o.name[4:].rsplit("_",1)[0]].matrix_world@M
        k=len(vs); vs+=[M@v.co for v in o.data.vertices]
        for p in o.data.polygons: fs.append([k+i for i in p.vertices]); own.append(o.name)
    return BVHTree.FromPolygons(vs,fs),own
m=[o for o in O if o.type=="MESH" and not frei(o.name)]; T=dict(sicht=bvh([o for o in m if o.name.startswith("SM_") and "Gondel" not in o.name or "Vorschau" in o.name]),kollision=bvh([o for o in m if o.name.startswith("UCX_")]))
m3=lambda q:V((q[0]/100,-q[1]/100,q[2]/100)); bad=0
dock=[m3(z["punkt"]) for k,z in J["zonen"].items() if k in ("GONDEL_EINSTIEG","GONDEL_AUSSTIEG")]
def punkt(s,err,i,nur=("sicht","kollision")):
    if any((s-d).length<1.05 for d in dock): return                                             # step into the cabin
    for tag in nur:
        t,own=T[tag]; h=t.ray_cast(s+V((0,0,.7)),V((0,0,-1)),6)
        if h[0] is None and tag=="kollision": continue                                              # natural ground, comes with the game
        if h[0] is None or abs(h[0].z-s.z)>.27: err.setdefault((tag,"BODEN",own[h[2]] if h[0] else "-"),[]).append((i,[round(c,2) for c in s],round(h[0].z-s.z,2) if h[0] else None)); continue
        for z in (.6,1.,1.4,1.75):
            c=t.find_nearest(V((s.x,s.y,h[0].z+z)),.25)
            if c[0]: err.setdefault((tag,"ENG",own[c[2]]),[]).append((i,[round(a,2) for a in s],round(c[3],2),[round(a,2) for a in c[0]])); break
def melde(n,err,z=""):
    global bad; print("WEG",n,z,"OK" if not err else "FEHLER"); bad+=bool(err)
    for e,l in err.items(): print("     (",*e,")",len(l),l[0],l[-1])
WEGE={k:[m3(q) for q in w["punkte"]] for k,w in J["wege"].items()}
for k,P in WEGE.items():
    if k.startswith("FAHRZEUG"): continue
    err={}; L=0
    for i,(p,q) in enumerate(zip(P,P[1:])):
        n=max(1,int((q-p).length/.15)); L+=(q-p).length
        for j in range(n+(i==len(P)-2)): punkt(p.lerp(q,j/n),err,i)
    melde(k,err,f"{L:.0f} m")
for k,s in J["warteschlangen"].items():
    err={}; pl=[m3(q["punkt"]) for q in s["plaetze"]]; [punkt(q,err,i+1) for i,q in enumerate(pl)]
    d=min((a-b).length for i,a in enumerate(pl) for b in pl[:i]); 
    if d<.55: err[("ABSTAND",)]=[round(d,2)]
    melde("PLAETZE_"+k,err,f"{len(pl)} Plaetze")
def kreuz(a,b,c,d):
    o=lambda p,q,r:(q.x-p.x)*(r.y-p.y)-(q.y-p.y)*(r.x-p.x)
    if o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0: t=o(c,d,a)/(o(c,d,a)-o(c,d,b)); s=a.lerp(b,t); u=o(a,b,c)/(o(a,b,c)-o(a,b,d)); return s if abs(s.z-c.lerp(d,u).z)<1.5 else None
for a in [k for k,w in J["wege"].items() if w["typ"]=="AUSGANG"]:
    for b in [k for k,w in J["wege"].items() if w["typ"]!="AUSGANG"]:
        for p,q in zip(WEGE[a],WEGE[a][1:]):
            for r,s in zip(WEGE[b],WEGE[b][1:]):
                x=kreuz(p,q,r,s)
                if x: print("KREUZUNG",a,b,[round(c,1) for c in x])
print("ERGEBNIS",bad,"mit Fehlern von",len(WEGE)+len(J["warteschlangen"]))
