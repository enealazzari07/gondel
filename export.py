"""Exports base and add-on as separate FBX (Unreal) and GLB packages."""
import bpy,os
R=bpy.path.abspath("//export/")
for coll,name in (("BASIS_Station","CrapSognGion_Basis"),("ADDON_Luftseilbahn_CrapMasegn","CrapSognGion_Addon")):
    c=bpy.data.collections[coll]
    for glb in (False,True):
        bpy.ops.object.select_all(action="DESELECT")
        for o in c.all_objects:
            if glb and o.name.startswith("UCX_"): continue
            o.hide_set(False); o.select_set(True)
        if glb: bpy.ops.export_scene.gltf(filepath=R+name+".glb",use_selection=True,export_format="GLB",export_image_format="JPEG",export_apply=True)
        else: bpy.ops.export_scene.fbx(filepath=R+name+".fbx",use_selection=True,object_types={"MESH","EMPTY"},mesh_smooth_type="FACE",use_tspace=False,add_leaf_bones=False,bake_anim=False,bake_space_transform=True,path_mode="RELATIVE")
