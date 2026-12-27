"""Walks every NPC route: floor under foot, step height, body clearance (radius 0.27 m, height 1.8 m)
against visible meshes and UCX collision. Run: blender -b CrapSognGion_Station.blend -P pruefe_wege.py"""
import bpy,json
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
J=json.load(open(bpy.path.abspath("//export/npc_wege.json"))); O=bpy.data.objects; bpy.context.view_layer.update()
def bvh(names):
    vs,fs,own=[],[],[]
    for o in names:
        k=len(vs); vs+=[o.matrix_world@v.co for v in o.data.vertices]
        for p in o.data.polygons: fs.append([k+i for i in p.vertices]); own.append(o.name)
    return BVHTree.FromPolygons(vs,fs),own
def dock(pre):                                                              # move the travelling cabin into its dock for the test
    a,b=O[pre+"_1"],O[pre+"_2"]; import math
    d=json.load(open(bpy.path.abspath("//export/seilbahn_splines.json")))["bahnen"]["Basis_Talbahn" if "Basis" in pre else "Addon_Bergbahn"][0][0]
    a.location=(d[0]/100,-d[1]/100,d[2]/100)
    for o in O:
        if o.name.startswith("UCX_"+pre+"_1_") and "Tuer" not in o.name: o.location=a.location
dock("SM_Basis_Talbahn_Kabine"); dock("SM_Addon_Bergbahn_Kabine"); bpy.context.view_layer.update()
skip=lambda n:"Wegmarkierung" in n or "Kabine_1_Tuer" in n
bad=0
for addon in (False,True):
    ok=lambda n:not skip(n) and ("_Addon_" not in n.replace("Basis_Addon","") or addon) and not (addon and "Abdeckung" in n)
    vis=bvh([o for o in O if o.name.startswith("SM_") and ok(o.name)]+[O["Gelaende_Vorschau"]]); col=bvh([o for o in O if o.name.startswith("UCX_") and ok(o.name)]+[O["Gelaende_Vorschau"]])
    for name,w in J["wege"].items():
        if w["addon"]!=addon: continue
        P=[V((x/100,-y/100,z/100)) for x,y,z in w["punkte"]]; err={}; L=0
        for i,(p,q) in enumerate(zip(P,P[1:])):
            n=max(1,int((q-p).length/.15)); L+=(q-p).length
            for k in range(n):
                s=p.lerp(q,k/n)
                for tag,(t,own) in (("sicht",vis),("kollision",col)):
                    h=t.ray_cast(s+V((0,0,.8)),V((0,0,-1)),6)
                    if h[0] is None or abs(h[0].z-s.z)>.27: err.setdefault((tag,"BODEN",own[h[2]] if h[0] else "-"),[]).append((i,[round(c,2) for c in s],round(h[0].z-s.z,2) if h[0] else None)); continue
                    for z in (.6,1.0,1.4,1.78):
                        c=t.find_nearest(V((s.x,s.y,h[0].z+z)),.27)
                        if c[0]: err.setdefault((tag,"ENG",own[c[2]]),[]).append((i,[round(a,2) for a in s],z,round(c[3],2),[round(a,2) for a in c[0]])); break
        print("WEG",name,f"{L:.0f} m","OK" if not err else "FEHLER"); bad+=bool(err)
        for e,l in err.items(): print("    ",e,len(l),l[0],l[-1])
print("ERGEBNIS",bad,"Wege mit Fehlern von",len(J["wege"]))
