# Shared material library, executed by build.py and moderne_stationen.py (needs bpy, os, ROOT).
# ---------------------------------------------------------------- materials
mats={}
def mat(n,col=(.8,.8,.8),rough=.6,metal=0,tex=None,emit=0,alpha=1):
    m=bpy.data.materials.new(n); m.use_nodes=True; T=m.node_tree; b=next(x for x in T.nodes if x.type=="BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=emit
    if alpha<1: b.inputs["Alpha"].default_value=alpha; m.surface_render_method="BLENDED"
    def img(k,cs):
        i=T.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(f"{ROOT}/textures/T_{tex}_{k}.png",check_existing=True); i.image.colorspace_settings.name=cs; return i
    if tex:
        T.links.new(img("BC","sRGB").outputs[0],b.inputs["Base Color"])
        if os.path.exists(f"{ROOT}/textures/T_{tex}_N.png"):
            nm=T.nodes.new("ShaderNodeNormalMap"); T.links.new(img("N","Non-Color").outputs[0],nm.inputs["Color"]); T.links.new(nm.outputs[0],b.inputs["Normal"])
            sp=T.nodes.new("ShaderNodeSeparateColor"); T.links.new(img("ORM","Non-Color").outputs[0],sp.inputs[0])
            T.links.new(sp.outputs[1],b.inputs["Roughness"]); T.links.new(sp.outputs[2],b.inputs["Metallic"])
    mats[n]=m
mat("M_Camo",tex="Camo"); mat("M_CamoUnten",tex="CamoUnten"); mat("M_Beton",tex="Beton"); mat("M_Dach",tex="Dach"); mat("M_Holz",tex="Holz")
mat("M_Poster",tex="Poster",rough=.5); mat("M_Panorama",tex="Panorama",rough=.4)
for m_ in ("Fliesen","Lamellen","Decke","Noppen","Putz","Polster","Blech"): mat("M_"+m_,tex=m_)
mat("M_Schilder",tex="Schilder",rough=.4); mat("M_Bildschirm",tex="Bildschirm",rough=.2)
for m_,e_ in (("M_Schilder",1.1),("M_Bildschirm",1.6)):
    T_=mats[m_].node_tree; b_=next(x for x in T_.nodes if x.type=="BSDF_PRINCIPLED"); T_.links.new(next(x for x in T_.nodes if x.type=="TEX_IMAGE").outputs[0],b_.inputs["Emission Color"]); b_.inputs["Emission Strength"].default_value=e_
mat("M_Gelb",(.80,.52,.03),.6); mat("M_Gruen",(.05,.20,.05),.8); mat("M_LichtWeiss",(1,.93,.84),.5,emit=30); mat("M_Flasche",(.05,.16,.07),.1); mat("M_Porzellan",(.85,.85,.83),.25)
mat("M_WegGruen",(.015,.36,.10),.5); mat("M_WegBlau",(.02,.16,.55),.5); mat("M_WegOrange",(.80,.24,.02),.5); mat("M_WegLila",(.26,.08,.48),.5)
mat("M_Weiss",(.74,.76,.78),.5); mat("M_Rahmen",(.05,.055,.065),.4,.6); mat("M_Glas",(.03,.045,.055),.04,0,alpha=.38)
mat("M_GlasDunkel",(.018,.028,.038),.05); mat("M_Stahl",(.42,.44,.46),.38,.9); mat("M_StahlDunkel",(.045,.05,.055),.5,.7)
mat("M_Schwarz",(.012,.013,.015),.7); mat("M_Innen",(.42,.38,.33),.8); mat("M_Rot",(.42,.035,.025),.45); mat("M_Orange",(.75,.23,.03),.6)
mat("M_Vorhang",(.62,.58,.52),.9); mat("M_Kabine",(.055,.062,.072),.28,.35); mat("M_LogoWeiss",(.9,.9,.9),.4); mat("M_Licht",(1,.78,.5),.5,emit=14); mat("M_Seil",(.09,.09,.095),.45,.9)
FONT=bpy.data.fonts.load("C:/Windows/Fonts/ariblk.ttf") if os.path.exists("C:/Windows/Fonts/ariblk.ttf") else bpy.data.fonts.load("<builtin>")
