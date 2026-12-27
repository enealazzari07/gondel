"""blender -b <Station>.blend -P render.py -- Cam1,Cam2 samples percent [ohne]   Second pass adds distance haze."""
import bpy,sys,os,math,numpy as np
a=sys.argv[sys.argv.index("--")+1:]; sc=bpy.context.scene; sc.render.engine="CYCLES"; p=bpy.context.preferences.addons["cycles"].preferences
p.compute_device_type="OPTIX"; p.get_devices(); [setattr(d,"use",d.type=="OPTIX") for d in p.devices]
sc.cycles.device="GPU"; sc.cycles.samples=int(a[1]); sc.cycles.use_denoising=True; sc.cycles.max_bounces=10; sc.cycles.transparent_max_bounces=24; sc.render.resolution_y=900; sc.render.resolution_percentage=int(a[2]); sc.render.use_persistent_data=True
O=bpy.data.objects
if "ohne" in a: bpy.data.collections["ADDON_Luftseilbahn_CrapMasegn"].hide_render=True
elif "SM_Basis_Addon_Abdeckung" in O: O["SM_Basis_Addon_Abdeckung"].hide_render=True
ex=sc.view_settings.exposure; tmp=os.environ.get("TEMP",".")+"/csg_dist.exr"; vl=sc.view_layers[0]
D=bpy.data.materials.new("Dist"); D.use_nodes=True; T=D.node_tree; T.nodes.clear(); cd=T.nodes.new("ShaderNodeCameraData"); em=T.nodes.new("ShaderNodeEmission"); ou=T.nodes.new("ShaderNodeOutputMaterial"); T.links.new(cd.outputs["View Distance"],em.inputs["Color"]); T.links.new(em.outputs[0],ou.inputs[0])
bw=bpy.data.worlds.new("Leer"); bw.use_nodes=True; next(n for n in bw.node_tree.nodes if n.type=="BACKGROUND").inputs[0].default_value=(0,0,0,1); w0=sc.world
def shot(path,fmt): sc.render.image_settings.file_format=fmt; sc.render.filepath=path; bpy.ops.render.render(write_still=True)
for c in a[0].split(","):
    plan=c.startswith("Plan"); inside=c.startswith("Innen")
    for o in O:
        if o.name.startswith("NPC_"): o.hide_render=not plan; o.data.bevel_depth=.11
    if "Figuren_Vorschau" in O: O["Figuren_Vorschau"].hide_render=True
    for q in ("Gelaende_Vorschau","Nebelmeer","Alpen","Sonne"):
        if q in O: O[q].hide_render=plan
    cam=O["Cam_"+c]; sc.camera=cam; sc.render.resolution_x=int(900*cam.data.get("format",16/9)); sc.view_settings.exposure=ex+(1.1 if inside else 1.6 if plan else 0)
    out=bpy.path.abspath("//renders/"+c+("_ohne_Addon" if "ohne" in a else "")+".png"); shot(out,"PNG")
    if "dunst" in sc and not inside:
        L,r,g,b=sc["dunst"]; s0=sc.cycles.samples; vl.material_override=D; sc.world=bw; sc.cycles.samples=8; sc.cycles.use_denoising=False; shot(tmp,"OPEN_EXR"); vl.material_override=None; sc.world=w0; sc.cycles.samples=s0; sc.cycles.use_denoising=True
        load=lambda f:(lambda i:(np.array(i.pixels[:],dtype=np.float32).reshape(i.size[1],i.size[0],-1),i))(bpy.data.images.load(f,check_existing=False))
        d,i1=load(tmp); px,i2=load(out); k=(1-np.exp(-d[...,:1]/L))*.93; px[...,:3]=px[...,:3]*(1-k)+np.array((r,g,b))*k; i2.pixels[:]=px.ravel(); i2.filepath_raw=out; i2.file_format="PNG"; i2.save(); bpy.data.images.remove(i1); bpy.data.images.remove(i2)
