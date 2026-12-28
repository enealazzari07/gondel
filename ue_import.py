"""Unreal Engine 5: imports valley and mountain station with node-based materials (no photo textures), Nanite, one level per station,
parking slots and animations for turnstiles, barriers and garage doors.
In the editor: Tools > Execute Python Script > this file (keep export/ and textures/ next to it)."""
import unreal, json, os
ROOT=os.path.dirname(os.path.abspath(__file__)).replace("\\","/"); DST="/Game/CrapSognGion"; STATIONEN=("Gondel","Stuetzen","Talstation","Bergstation")                # cabin and tower kit come first, both station levels use them
lade=lambda n:json.load(open(f"{ROOT}/export/{n}.json",encoding="utf8"))
AT=unreal.AssetToolsHelpers.get_asset_tools(); EAL=unreal.EditorAssetLibrary; MEL=unreal.MaterialEditingLibrary; MP=unreal.MaterialProperty
def versuch(f,was):
    try: return f()
    except Exception as e: unreal.log_warning(f"CSG uebersprungen: {was}: {e}")
def task(f,dst,opt=None):
    t=unreal.AssetImportTask(); t.filename=f; t.destination_path=dst; t.automated=True; t.replace_existing=True; t.save=False
    if opt: t.options=opt
    AT.import_asset_tasks([t])
STOFF={k:v for n in STATIONEN for k,v in lade(n+"_station")["material"].items()}
# ---------------------------------------------------------------- materials: one graph per kind, every surface is an instance with its own numbers
HLSL='''
struct FS{
 float R(int3 i){uint3 v=uint3(i+int3(100000,100000,100000));v=v*1664525u+1013904223u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;v^=v>>16u;v.x+=v.y*v.z;return float(v.x&0xffffffu)/16777215.0;}
 float N(float3 x){x=float3(dot(x,float3(.80,.60,0)),dot(x,float3(-.36,.48,.80)),dot(x,float3(.48,-.64,.60)));int3 i=int3(floor(x));float3 f=frac(x);f=f*f*(3-2*f);
  return lerp(lerp(lerp(R(i),R(i+int3(1,0,0)),f.x),lerp(R(i+int3(0,1,0)),R(i+int3(1,1,0)),f.x),f.y),lerp(lerp(R(i+int3(0,0,1)),R(i+int3(1,0,1)),f.x),lerp(R(i+int3(0,1,1)),R(i+int3(1,1,1)),f.x),f.y),f.z);}
 float B(float3 x,int o){float s=0,a=.5,t=0;for(int k=0;k<o;k++){s+=a*N(x);t+=a;a*=.5;x=x*2.03+17.1;}return s/t;}
 float Fein(float3 p){return N(p);}
};
FS q; float3 p=P*0.01; float3 st=Typ>1.5&&Typ<2.5?float3(1,1,.03):Typ>2.5&&Typ<3.5?float3(.06,1,1):float3(1,1,1);
float weit=saturate(1.6-D*0.01*0.0022*FeinN); float c=q.B((Typ>2.5&&Typ<3.5?p*st:p)*Grob,3); float3 pf=p*st*FeinN; float h0=.5; [branch] if(weit>0.01) h0=q.Fein(pf); float f=lerp(.5,h0,weit);
float w=(Typ>.5&&Typ<1.5)?.16:.55; float fac=(c*w+f*(1-w)-.5)*Kontrast*1.25+.5; if(Typ>3.5) fac=(f*.65+c*.35-.56)*9; fac=saturate(fac);
float3 col=lerp(A,B2,fac)*(1-Ton+2*Ton*V); float ru=lerp(RauA,RauB,fac);
if(Fuge.z>0){float2 m=abs(frac(UV/Fuge.xy)); m=min(m,1-m)*Fuge.xy; float br=max(Fuge.z*.5,D*0.01*0.0006); float j=step(min(m.x,m.y),br)*saturate(Fuge.z*.5/br+.15); col=lerp(col,FugeF,j); ru=lerp(ru,.85,j);}
float3 n=normalize(N0); 
[branch] if(Relief>0&&weit>0.02){float e=.35/FeinN; float3 t=normalize(abs(n.z)<.9?cross(n,float3(0,0,1)):cross(n,float3(1,0,0))); float3 b=cross(n,t);
 float hx=q.Fein((p+t*e)*st*FeinN),hy=q.Fein((p+b*e)*st*FeinN); n=normalize(n-(t*(hx-h0)+b*(hy-h0))*(Relief*0.001/e)*weit);}
Rau=ru; Norm=n; return col;'''
def ex(m,k,x,y,**p):
    e=MEL.create_material_expression(m,getattr(unreal,"MaterialExpression"+k),x,y)
    for a,b in p.items(): e.set_editor_property(a,b)
    return e
def neu(n):
    p=f"{DST}/Materialien/{n}"
    if EAL.does_asset_exist(p): EAL.delete_asset(p)
    return AT.create_asset(n,DST+"/Materialien",unreal.Material,unreal.MaterialFactoryNew())
def sk(m,n,v,y): return ex(m,"ScalarParameter",-1400,y,parameter_name=n,default_value=float(v))
def vk(m,n,y): return ex(m,"VectorParameter",-1400,y,parameter_name=n,default_value=unreal.LinearColor(.5,.5,.5,1))
def fest(n,lack):
    m=neu(n); m.set_editor_property("tangent_space_normal",False)
    if lack: m.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_CLEAR_COAT)
    c=ex(m,"Custom",-600,0); F1,F3=unreal.CustomMaterialOutputType.CMOT_FLOAT1,unreal.CustomMaterialOutputType.CMOT_FLOAT3
    names=["P","N0","V","D","UV","A","B2","FugeF","Fuge","Grob","FeinN","Kontrast","RauA","RauB","Relief","Ton","Typ"]
    def inp(k): i=unreal.CustomInput(); i.set_editor_property("input_name",k); return i
    def outp(k,t): o=unreal.CustomOutput(); o.set_editor_property("output_name",k); o.set_editor_property("output_type",t); return o
    c.set_editor_property("inputs",[inp(k) for k in names]); c.set_editor_property("additional_outputs",[outp("Rau",F1),outp("Norm",F3)]); c.set_editor_property("output_type",F3); c.set_editor_property("code",HLSL); c.set_editor_property("description","CSG Oberflaeche")
    wp=ex(m,"WorldPosition",-1900,0); tp=ex(m,"TransformPosition",-1650,0,transform_source_type=unreal.MaterialPositionTransformSource.TRANSFORMPOSSOURCE_WORLD,transform_type=unreal.MaterialPositionTransformSource.TRANSFORMPOSSOURCE_LOCAL); MEL.connect_material_expressions(wp,"",tp,"")
    vn=ex(m,"VertexNormalWS",-1900,150); tn=ex(m,"Transform",-1650,150,transform_source_type=unreal.MaterialVectorCoordTransformSource.TRANSFORMSOURCE_WORLD,transform_type=unreal.MaterialVectorCoordTransform.TRANSFORM_LOCAL); MEL.connect_material_expressions(vn,"",tn,"")
    Q={"P":(tp,""),"N0":(tn,""),"V":(ex(m,"VertexColor",-1650,300),"R"),"D":(ex(m,"PixelDepth",-1650,450),""),"UV":(ex(m,"TextureCoordinate",-1650,550),"")}
    for i,k in enumerate(("A","B2","FugeF","Fuge")): Q[k]=(vk(m,k,700+i*200),"")
    for i,k in enumerate(names[9:]): Q[k]=(sk(m,k,1,1500+i*90),"")
    for k,(e,o) in Q.items(): 
        if not MEL.connect_material_expressions(e,o,c,k): unreal.log_error(f"CSG Verbindung {n} {k}")
    MEL.connect_material_property(c,"return",MP.MP_BASE_COLOR) or MEL.connect_material_property(c,"",MP.MP_BASE_COLOR)
    MEL.connect_material_property(c,"Rau",MP.MP_ROUGHNESS); bn=ex(m,"Transform",-250,300,transform_source_type=unreal.MaterialVectorCoordTransformSource.TRANSFORMSOURCE_LOCAL,transform_type=unreal.MaterialVectorCoordTransform.TRANSFORM_WORLD); MEL.connect_material_expressions(c,"Norm",bn,""); MEL.connect_material_property(bn,"",MP.MP_NORMAL)
    MEL.connect_material_property(sk(m,"Metall",0,2400),"",MP.MP_METALLIC); MEL.connect_material_property(sk(m,"Glanz",.5,2500),"",MP.MP_SPECULAR)
    if lack: MEL.connect_material_property(sk(m,"Lack",1,2600),"",MP.MP_CUSTOM_DATA0); MEL.connect_material_property(sk(m,"LackRau",.03,2700),"",MP.MP_CUSTOM_DATA1)
    MEL.recompile_material(m); return m
STOFF_HLSL='''
struct FS{float R(float2 v){uint3 u=uint3(int3(floor(v.x)+100000,floor(v.y)+100000,7));u=u*1664525u+1013904223u;u.x+=u.y*u.z;u.y+=u.z*u.x;u.z+=u.x*u.y;u^=u>>16u;u.x+=u.y*u.z;return float(u.x&0xffffffu)/16777215.0;}
 float N(float2 x){float2 i=floor(x),f=frac(x);f=f*f*(3-2*f);return lerp(lerp(R(i),R(i+float2(1,0)),f.x),lerp(R(i+float2(0,1)),R(i+float2(1,1)),f.x),f.y);}
 float H(float2 q,out float ob){float2 i=floor(q),f=sin(frac(q)*3.14159);float d=i.x-i.y;d-=4*floor(d/4);ob=d<2?1:0;return ob>.5?f.x*(.6+.4*f.y):f.y*(.6+.4*f.x);}
};
FS s; float2 q=UV*1000/Faden; float px=max(length(ddx(q)),length(ddy(q))); float nah=saturate(1.5-px*2.2); float ob,o2; float h=s.H(q,ob); float2 i=floor(q);
float fac=.45*s.R(float2(ob>.5?i.x:i.y,ob*9))+.55*s.R(i); float3 c=lerp(lerp(A,B2,.31),lerp(A,B2,fac*(.35+.65*h)),nah);
float e=.12; float2 g=float2(s.H(q+float2(e,0),o2)-h,s.H(q+float2(0,e),o2)-h)/e*(Relief/Faden)*nah; float2 w=UV*26; float w0=s.N(w); g+=float2(s.N(w+float2(.1,0))-w0,s.N(w+float2(0,.1))-w0)/.1*26*Falten*.004*.5;
Norm=normalize(float3(-g.x,g.y,1)); return c;'''
def stoff():
    '''Woven seat fabric: real twill threads computed from the UVs (metres), cloth shading with fuzz.'''
    m=neu("M_CSG_Stoff"); m.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_CLOTH); c=ex(m,"Custom",-600,0); names=["UV","A","B2","Faden","Relief","Falten"]; F3=unreal.CustomMaterialOutputType.CMOT_FLOAT3; L=[]
    for k in names: i=unreal.CustomInput(); i.set_editor_property("input_name",k); L.append(i)
    o=unreal.CustomOutput(); o.set_editor_property("output_name","Norm"); o.set_editor_property("output_type",F3)
    c.set_editor_property("inputs",L); c.set_editor_property("additional_outputs",[o]); c.set_editor_property("output_type",F3); c.set_editor_property("code",STOFF_HLSL); c.set_editor_property("description","CSG Gewebe")
    Q={"UV":ex(m,"TextureCoordinate",-1400,0),"A":vk(m,"A",150),"B2":vk(m,"B2",350),"Faden":sk(m,"Faden",2,550),"Relief":sk(m,"Relief",.4,650),"Falten":sk(m,"Falten",.6,750)}
    for k,e in Q.items():
        if not MEL.connect_material_expressions(e,"",c,k): unreal.log_error(f"CSG Verbindung Stoff {k}")
    MEL.connect_material_property(c,"return",MP.MP_BASE_COLOR) or MEL.connect_material_property(c,"",MP.MP_BASE_COLOR); MEL.connect_material_property(c,"Norm",MP.MP_NORMAL); MEL.connect_material_property(sk(m,"Rauheit",.85,850),"",MP.MP_ROUGHNESS); MEL.connect_material_property(sk(m,"Glanz",.3,950),"",MP.MP_SPECULAR)
    MEL.connect_material_property(vk(m,"Flaum",1050),"",MP.MP_SUBSURFACE_COLOR); MEL.connect_material_property(sk(m,"FlaumStaerke",.35,1250),"",MP.MP_CUSTOM_DATA0); MEL.recompile_material(m); return m
def glas():
    m=neu("M_CSG_Glas"); m.set_editor_property("blend_mode",unreal.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property("translucency_lighting_mode",unreal.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING); m.set_editor_property("two_sided",True)
    MEL.connect_material_property(vk(m,"Farbe",0),"",MP.MP_BASE_COLOR)
    for i,(k,v,q) in enumerate((("Rauheit",.02,MP.MP_ROUGHNESS),("Spiegelung",1.,MP.MP_SPECULAR),("Metall",1.,MP.MP_METALLIC))): MEL.connect_material_property(sk(m,k,v,200+i*100),"",q)
    f=ex(m,"Fresnel",-900,500,exponent=4.,base_reflect_fraction=0.); l=ex(m,"LinearInterpolate",-500,500); MEL.connect_material_expressions(sk(m,"Deckung",.12,450),"",l,"A"); MEL.connect_material_expressions(sk(m,"DeckungRand",.85,600),"",l,"B"); MEL.connect_material_expressions(f,"",l,"Alpha"); MEL.connect_material_property(l,"",MP.MP_OPACITY)      # flat angles mirror more
    MEL.recompile_material(m); return m
def blatt():
    m=neu("M_CSG_Blatt"); m.set_editor_property("two_sided",True); m.set_editor_property("shading_model",unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); l=ex(m,"LinearInterpolate",-400,0); v=ex(m,"VertexColor",-700,400)
    for a,b,c_ in ((vk(m,"A",0),"","A"),(vk(m,"B2",200),"","B"),(v,"R","Alpha")): MEL.connect_material_expressions(a,b,l,c_)
    MEL.connect_material_property(l,"",MP.MP_BASE_COLOR); MEL.connect_material_property(l,"",MP.MP_SUBSURFACE_COLOR); MEL.connect_material_property(sk(m,"Rauheit",.5,500),"",MP.MP_ROUGHNESS); MEL.recompile_material(m); return m
def leucht(n,tex=None):
    m=neu(n); u=ex(m,"Multiply",-400,0); s=sk(m,"Staerke",1,300)
    q=ex(m,"TextureSampleParameter2D",-800,0,parameter_name="Bild",texture=EAL.load_asset(tex)) if tex else vk(m,"Farbe",0)
    MEL.connect_material_expressions(q,"RGB" if tex else "",u,"A"); MEL.connect_material_expressions(s,"",u,"B"); MEL.connect_material_property(u,"",MP.MP_EMISSIVE_COLOR); MEL.connect_material_property(q,"RGB" if tex else "",MP.MP_BASE_COLOR); MEL.connect_material_property(sk(m,"Rauheit",.2,400),"",MP.MP_ROUGHNESS); MEL.recompile_material(m); return m
for s in STOFF.values():
    if s["art"]=="bild": task(f"{ROOT}/textures/{s['textur']}_BC.png",DST+"/Schilder")                       # lettering and screens only
bild=next((f"{DST}/Schilder/{s['textur']}_BC" for s in STOFF.values() if s["art"]=="bild"),None)
HAUPT={"fest":fest("M_CSG_Oberflaeche",False),"lack":fest("M_CSG_Lack",True),"glas":glas(),"stoff":stoff(),"blatt":blatt(),"licht":leucht("M_CSG_Licht"),**({"bild":leucht("M_CSG_Bild",bild)} if bild else {})}; M={}
for n,s in STOFF.items():
    art="lack" if s.get("coat",0)>0 else s["art"]; p=f"{DST}/Materialien/MI_{n[2:]}"
    if EAL.does_asset_exist(p): M[n]=EAL.load_asset(p); MEL.set_material_instance_parent(M[n],HAUPT[art]); continue                                             # keeps your own changes to an instance
    i=AT.create_asset("MI_"+n[2:],DST+"/Materialien",unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); MEL.set_material_instance_parent(i,HAUPT[art]); M[n]=i
    sp=lambda k,v:MEL.set_material_instance_scalar_parameter_value(i,k,float(v)); vp=lambda k,v:MEL.set_material_instance_vector_parameter_value(i,k,unreal.LinearColor(*v,1))
    if s["art"]=="fest":
        for k,q in (("A","a"),("B2","b"),("FugeF","fc"),("Fuge","fuge")): vp(k,s[q])
        for k,q in (("Grob","g"),("FeinN","f"),("Kontrast","k"),("RauA","ra"),("RauB","rb"),("Relief","re"),("Ton","ton"),("Typ","typ"),("Metall","me"),("Glanz","spec")): sp(k,s[q])
        if art=="lack": sp("Lack",s["coat"])
    elif s["art"]=="glas": klar=s["alpha"]<.5; k_=s.get("spiegel",.75); vp("Farbe",[c*(.10 if k_<.6 else .24) for c in s["farbe"]] if klar else s["farbe"]); sp("Metall",0); sp("Spiegelung",.5*k_/.75 if klar else .5); sp("Deckung",max(.22 if k_<.6 else .36,s["alpha"]*.8) if klar else s["alpha"]); sp("DeckungRand",.25+.40*k_ if klar else .85); sp("Rauheit",s["rau"])
    elif s["art"]=="stoff": vp("A",s["a"]); vp("B2",s["b"]); vp("Flaum",[min(1,c*1.6) for c in s["b"]]); sp("Faden",s["faden"]); sp("Relief",s["re"]); sp("Falten",s["falten"]); sp("Rauheit",s["ra"])
    elif s["art"]=="blatt": vp("A",s["a"]); vp("B2",s["b"])
    elif s["art"]=="licht": vp("Farbe",s["farbe"]); sp("Staerke",s["staerke"])
    else: MEL.set_material_instance_texture_parameter_value(i,"Bild",EAL.load_asset(f"{DST}/Schilder/{s['textur']}_BC")); sp("Staerke",s["staerke"])
    MEL.update_material_instance(i)
# ---------------------------------------------------------------- meshes and levels
unreal.SystemLibrary.execute_console_command(None,"Interchange.FeatureFlags.Import.FBX 0")                       # classic FBX importer: keeps UCX_ collisions
o=unreal.FbxImportUI(); o.import_mesh=True; o.import_as_skeletal=False; o.import_materials=False; o.import_textures=False; o.mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH; o.automated_import_should_detect_type=False
d=o.static_mesh_import_data
for k,v in dict(combine_meshes=False,auto_generate_collision=False,one_convex_hull_per_ucx=True,transform_vertex_to_absolute=True,generate_lightmap_u_vs=False,normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS,vertex_color_import_option=unreal.VertexColorImportOption.REPLACE).items(): d.set_editor_property(k,v)
LV=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); EA=unreal.get_editor_subsystem(unreal.EditorActorSubsystem); SMS=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
drehung=lambda q:unreal.Quat(*q).rotator()
def ziel(p,name,ordner,tags,yaw=0.):
    x=EA.spawn_actor_from_class(unreal.TargetPoint,unreal.Vector(*p),unreal.Rotator(0,0,yaw)); x.set_actor_label(name); x.set_folder_path(ordner); x.tags=[str(t) for t in tags]; return x
def sequenz(ST,name,teile,dauer):
    """Plays the movement baked in the JSON; call Play on it from your own Blueprint."""
    p=f"{DST}/{ST}/Bewegungen"; n="LS_"+name
    if EAL.does_asset_exist(f"{p}/{n}"): EAL.delete_asset(f"{p}/{n}")
    q=AT.create_asset(n,p,unreal.LevelSequence,unreal.LevelSequenceFactoryNew()); q.set_display_rate(unreal.FrameRate(30,1)); e=int(dauer*30); q.set_playback_start(0); q.set_playback_end(e)
    for actor,bahn in teile:
        t=q.add_possessable(actor).add_track(unreal.MovieScene3DTransformTrack); s=t.add_section(); s.set_range(0,e); versuch(lambda:s.set_completion_mode(unreal.MovieSceneCompletionMode.KEEP_STATE),"Endstellung halten"); K=s.get_all_channels(); alt=None
        for i,b in enumerate(bahn):
            r=drehung(b[3:]); w=[r.roll,r.pitch,r.yaw]; w=w if alt is None else [a+(x-a+180)%360-180 for x,a in zip(w,alt)]; alt=w
            for c,v in zip(K,b[:3]+w+[1,1,1]): c.add_key(unreal.FrameNumber(round(i*e/(len(bahn)-1))),v,0.,unreal.MovieSceneTimeUnit.DISPLAY_RATE,unreal.MovieSceneKeyInterpolation.LINEAR)
def seilbahn(ST,G):
    """Cabins on the course. The grip follows a looping sequence, the cabin hangs below it as a physics body on a joint and swings freely."""
    T,B,n=G["dauer"],G["bahn"],G["anzahl"]; name="LS_Gondelbahn"; p=f"{DST}/{ST}/Bewegungen"
    if EAL.does_asset_exist(f"{p}/{name}"): EAL.delete_asset(f"{p}/{name}")
    q=AT.create_asset(name,p,unreal.LevelSequence,unreal.LevelSequenceFactoryNew()); q.set_display_rate(unreal.FrameRate(30,1)); e=int(T*30); q.set_playback_start(0); q.set_playback_end(e)
    def ort(t):
        t%=T
        for a,b in zip(B,B[1:]):
            if a[0]<=t<=b[0]: f=(t-a[0])/max(b[0]-a[0],1e-6); return [x+(y-x)*f for x,y in zip(a[1:4],b[1:4])]+[a[4]+((b[4]-a[4]+180)%360-180)*f]
        return B[-1][1:]
    def spur(actor,keys,lin=True):
        s=q.add_possessable(actor).add_track(unreal.MovieScene3DTransformTrack).add_section(); s.set_range(0,e); K=s.get_all_channels()
        for t,w in keys:
            for c,v in zip(K,w): c.add_key(unreal.FrameNumber(round(t*30)),v,0.,unreal.MovieSceneTimeUnit.DISPLAY_RATE,unreal.MovieSceneKeyInterpolation.LINEAR)
    def teil(n_,P,R,label):
        x=EA.spawn_actor_from_object(GONDEL[n_],P,R); x.set_actor_label(label); x.set_folder_path("Gondeln"); x.tags=["GONDEL"]; c=x.static_mesh_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); return x,c
    for i in range(n):
        ph=T*i/n; w=ort(ph); P,R=unreal.Vector(*w[:3]),unreal.Rotator(0,0,w[3]); L=f"Gondel_{i+1}"
        kl,c=teil("SM_Gondel_Klemme",P,R,L+"_Klemme"); c.set_collision_enabled(unreal.CollisionEnabled.QUERY_ONLY)
        ka,c=teil("SM_Gondel_Kabine",P,R,L+"_Kabine"); c.set_collision_profile_name("PhysicsActor"); c.set_collision_response_to_channel(unreal.CollisionChannel.ECC_WORLD_STATIC,unreal.CollisionResponseType.ECR_IGNORE)
        c.set_simulate_physics(True); c.set_mass_override_in_kg("",950.,True); c.set_linear_damping(.05); c.set_angular_damping(1.1); versuch(lambda:c.set_use_ccd(True),"Kabine CCD")     # swings up to 35 degrees; continuous collision for a fall
        def wach(): bi=c.get_editor_property("body_instance"); bi.set_editor_property("sleep_family",unreal.SleepFamily.CUSTOM); bi.set_editor_property("custom_sleep_threshold_multiplier",0.); c.set_editor_property("body_instance",bi)
        versuch(wach,"Kabine wach halten")                                     # a cabin creeping through the station must never fall asleep
        def an(n_,label):
            x,c=teil(n_,P,R,label); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); return x
        li=EA.spawn_actor_from_class(unreal.PointLight,unreal.Vector(w[0],w[1],w[2]-255.),R); li.set_actor_label(L+"_Innenlicht"); li.set_folder_path("Gondeln"); lk=li.point_light_component; lk.set_mobility(unreal.ComponentMobility.MOVABLE); lk.set_intensity_units(unreal.LightUnits.CANDELAS); lk.set_intensity(2.2)
        for k_,v_ in dict(attenuation_radius=190.,cast_shadows=False,source_length=0.,source_radius=6.,specular_scale=0.,max_draw_distance=6000.,max_distance_fade_range=1000.).items(): versuch(lambda:lk.set_editor_property(k_,v_),"Innenlicht "+k_)
        KW=unreal.AttachmentRule.KEEP_WORLD; fest_an=lambda x,y:x.attach_to_actor(y,"",KW,KW,KW,False); fest_an(li,ka); fest_an(an("SM_Gondel_Kabine_Glas",L+"_Glas"),ka); TU=[]
        for j in (1,2): t_=an(f"SM_Gondel_Tuer_{j}",f"{L}_Tuer_{j}"); fest_an(t_,ka); fest_an(an(f"SM_Gondel_Tuer_{j}_Glas",f"{L}_Tuer_{j}_Glas"),t_); TU.append((t_,-44. if j==1 else 44.))
        g=EA.spawn_actor_from_class(unreal.PhysicsConstraintActor,unreal.Vector(w[0],w[1],w[2]-17.),R); g.set_actor_label(L+"_Gelenk"); g.set_folder_path("Gondeln"); k=g.get_component_by_class(unreal.PhysicsConstraintComponent); k.set_mobility(unreal.ComponentMobility.MOVABLE)
        k.set_editor_property("constraint_actor1",kl); k.set_editor_property("constraint_actor2",ka); A=unreal.AngularConstraintMotion
        k.set_angular_swing2_limit(A.ACM_LIMITED,35.); k.set_angular_twist_limit(A.ACM_LIMITED,12.); k.set_angular_swing1_limit(A.ACM_LOCKED,0.); k.set_disable_collision(True); fest_an(g,kl)
        keys=sorted([((b[0]-ph)%T,b[1:]) for b in B[:-1]],key=lambda a:a[0]); keys=[(0.,ort(ph))]+[a for a in keys if .02<a[0]<T-.02]+[(T,ort(ph))]; out=[]; yw=None
        for t,v in keys: y=v[3] if yw is None else yw+(v[3]-yw+180)%360-180; yw=y; out.append((t,list(v[:3])+[0,0,y,1,1,1]))
        spur(kl,out)
        for t_,dx in TU:                                                       # doors open by themselves in the station
            D=[]
            for a,b in G["tueren"]:
                for t,f in ((a,0),(a+.8,.2),(a+3.,1),(b-3.,1),(b-.8,.2),(b,0)): D.append(((t-ph)%T,[dx*max(0,(f-.2)/.8),7.5*min(1,f/.2),0,0,0,0,1,1,1]))
            D.sort(key=lambda a:a[0]); spur(t_,[(0.,D[-1][1])]+D+[(T,D[-1][1])])
    x=EA.spawn_actor_from_class(unreal.LevelSequenceActor,unreal.Vector(0,0,0)); x.set_actor_label("Gondelbahn_Fahrt"); x.set_folder_path("Gondeln"); x.set_sequence(q); st=x.get_editor_property("playback_settings"); st.set_editor_property("auto_play",True); lc=st.get_editor_property("loop_count"); lc.set_editor_property("value",-1); st.set_editor_property("loop_count",lc); x.set_editor_property("playback_settings",st)
    EAL.save_loaded_asset(q)
GONDEL={}; STUETZE={}; NAH_CM=2200                                                                           # interior details appear within 22 m
for ST in STATIONEN:
    oh=ST=="Gondel"; kit=ST=="Stuetzen"; S,W,PK,MESH=lade(ST+"_station"),dict(wege={},zonen={}) if oh or kit else lade(ST+"_npc_wege"),dict(slots=[]) if oh or kit else lade(ST+"_parkplatz"),{}; FERN={}; NAMES=sorted(list(S["teile"])+list(S["instanzen"]),key=len,reverse=True)
    for k in ("Station","Technik","Umgebung","Innendetail"):
        if os.path.exists(f"{ROOT}/export/{ST}_{k}.fbx"): task(f"{ROOT}/export/{ST}_{k}.fbx",f"{DST}/{ST}/{k}",o)
    for p in EAL.list_assets(f"{DST}/{ST}",True,False):
        a=EAL.load_asset(p)
        if not isinstance(a,unreal.StaticMesh): continue
        n=a.get_name()
        if not oh and n.split('_',1)[-1] in ("Technik","Umgebung") and n.startswith(ST): n=f"SM_{ST[:-7].capitalize()}_Seilbahntechnik"      # a file with one mesh takes the file name
        if n.endswith("_FERN"): FERN[n.split("SM_",1)[1][:-5]]=a
        key=next((q for q in NAMES if n==q or n.endswith("_"+q)),None)
        if not key and not n.endswith("_FERN"): unreal.log_warning("CSG unbekannt "+n); continue
        if key: MESH[key]=a
        L_=list(a.static_materials)                                                                          # all slots in one step: one rebuild per mesh
        for sm in L_:
            q=str(sm.material_slot_name).split(".")[0]
            if q in M: sm.set_editor_property("material_interface",M[q])
            else: unreal.log_warning(f"CSG Material fehlt {n} {q}")
        a.set_editor_property("static_materials",L_)
        if key and not key.endswith("_Glas") and S["teile"].get(key,{}).get("dreiecke",[9e9])[0]>300:
            def nan(): ns=a.get_editor_property("nanite_settings"); ns.set_editor_property("enabled",True); versuch(lambda:(ns.set_editor_property("fallback_target",unreal.NaniteFallbackTarget.PERCENT_TRIANGLES),ns.set_editor_property("fallback_percent_triangles",1.)),"Ersatzmodell"); SMS.set_nanite_settings(a,ns,True)
            versuch(nan,"Nanite "+n)
    for k,a in FERN.items():                                                                                 # hand-made far model as LOD 1, used wherever Nanite is off
        z=MESH.get("SM_"+k)
        if z: versuch(lambda:(SMS.set_lod_from_static_mesh(z,1,a,0,True),SMS.set_lod_screen_sizes(z,[1.,.45])),"LOD "+k)
    if oh and "SM_Gondel_Kabine" in MESH:                                                                    # ski sockets and seats as named sockets of the cabin mesh
        def punkte():
            m=MESH["SM_Gondel_Kabine"]
            for q in S.get("ansatzpunkte") or []:
                z=m.find_socket(q["name"]) or unreal.new_object(unreal.StaticMeshSocket,m); z.set_editor_property("socket_name",q["name"]); z.set_editor_property("relative_location",unreal.Vector(*q["ort"])); z.set_editor_property("relative_rotation",unreal.Rotator(0,0,q["yaw"]))
                if not m.find_socket(q["name"]): m.add_socket(z)
            EAL.save_loaded_asset(m); unreal.log(f"CSG FERTIG Ansatzpunkte: {sum(bool(m.find_socket(q['name'])) for q in S['ansatzpunkte'])} von {len(S['ansatzpunkte'])}")
        versuch(punkte,"Ansatzpunkte")
    if oh: GONDEL=MESH; unreal.log(f"CSG FERTIG Gondel: {len(MESH)} von {len(NAMES)} Meshes"); continue
    unreal.SystemLibrary.collect_garbage(); LV.new_level(f"{DST}/L_{ST}"); GR={}
    for n,s in S["teile"].items():
        if n not in MESH: unreal.log_error("CSG Mesh fehlt "+n); continue
        x=EA.spawn_actor_from_object(MESH[n],unreal.Vector(*s["ort"]),drehung(s["rot"]) if s["rot"] else unreal.Rotator(0,0,0)); x.set_actor_label(n); x.set_folder_path("Beweglich" if s["bewegung"] else s["paket"]); x.tags=[ST,s["paket"]]
        if "Wegmarkierung" in n: x.set_actor_hidden_in_game(True); x.set_is_temporarily_hidden_in_editor(True)
        weg=next((v for k,v in (("_Nah_",NAH_CM),("Drehkreuz",6000),("Leitstand",5000),("Fassadendetails",12000),("Einrichtung",16000),("Markierung",22000),("Leitlinien",5000),("Absperrung",9000),("Ausstattung",22000)) if k in n),0)
        if weg: x.static_mesh_component.set_cull_distance(weg)
        if s["bewegung"]: x.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE); g=n.replace("SM_",""); g=g.replace("_Glas",""); g=g.rsplit("_",1)[0] if "Garagentor" in g or "Weiche" in g or "Schiebetuer" in g else g; GR.setdefault(g,[]).append((x,s["bewegung"]))
    if kit: STUETZE=dict(MESH)
    BAU={}
    for a in S.get("aufbau") or []:                                                                          # sheave batteries and rockers: shared meshes, rockers hang on their battery
        if a["mesh"] not in STUETZE: unreal.log_error("CSG Mesh fehlt "+a["mesh"]); continue
        x=EA.spawn_actor_from_object(STUETZE[a["mesh"]],unreal.Vector(*a["lage"][:3]),drehung(a["lage"][3:])); x.set_actor_label(a["name"]); x.set_folder_path("Stuetze"); x.tags=[ST,"ROLLEN"]; x.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE); BAU[a["name"]]=x
        if a["eltern"] in BAU: KW=unreal.AttachmentRule.KEEP_WORLD; x.attach_to_actor(BAU[a["eltern"]],"",KW,KW,KW,False)
        if a["bewegung"]: GR.setdefault(a["name"].rsplit("_",1)[0],[]).append((x,a["bewegung"]))
    for g,t in GR.items(): versuch(lambda:sequenz(ST,g,t,1. if "Drehkreuz" in g else 1.6 if "Schiebetuer" in g or "Schwenktor" in g else 1.5 if "Tuer" in g else 4.5 if "Weiche" in g else 2.5 if "Schranke" in g else 8.),"Sequenz "+g)
    w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    for n,L in S["instanzen"].items():                                                                       # roof grass as foliage
        if n not in MESH: continue
        TF=[]
        for px,py,pz,yaw,sc,nm in L:
            rot=unreal.Rotator(0,0,yaw)
            if nm: rot=unreal.MathLibrary.compose_rotators(rot,unreal.MathLibrary.make_rot_from_zx(unreal.Vector(*nm),unreal.Vector(1,0,0)))
            TF.append(unreal.Transform(unreal.Vector(px,py,pz),rot,unreal.Vector(sc,sc,sc)))
        fp=f"{DST}/{ST}/Foliage/FT_{n}"; ft=EAL.load_asset(fp) if EAL.does_asset_exist(fp) else AT.create_asset("FT_"+n,f"{DST}/{ST}/Foliage",unreal.FoliageType_InstancedStaticMesh,unreal.FoliageType_InstancedStaticMeshFactory()); ft.set_editor_property("mesh",MESH[n]); ft.set_editor_property("cast_shadow",False); ft.set_editor_property("cull_distance",unreal.Int32Interval(3000,4500)); unreal.InstancedFoliageActor.add_instances(w,ft,TF)
    for s in PK["slots"]: ziel(s["mitte"],"SLOT_"+s["id"],"Parkplatz/Slots",["SLOT",s["id"],s["typ"],"FREI"],s["yaw"])
    for k,q in PK.get("fahrspur",{}).items(): [ziel(p,f"SPUR_{k}_{i:02d}","Parkplatz/Fahrspur",["SPUR",k,i]) for i,p in enumerate(q)]
    for k,q in W["wege"].items(): [ziel(p,f"WP_{k}_{i:02d}","NPC/"+k,[k,q["typ"],i]) for i,p in enumerate(q["punkte"])]
    for k,z in W["zonen"].items(): ziel(z["punkt"],"ZONE_"+k,"NPC/Zonen",["ZONE",z["typ"],k])
    for k,s in W.get("warteschlangen",{}).items(): [ziel(q["punkt"],f"QUEUE_{k}_{q['nr']:02d}","NPC/Warteschlangen/"+k,["QUEUE",k,q["nr"],"FREI"],q["yaw"]) for q in s["plaetze"]]
    for k,t in W.get("tueren",{}).items():                                                                   # trigger boxes for sliding doors and swing gates; the tag names the sequence to play
        x=EA.spawn_actor_from_class(unreal.TriggerBox,unreal.Vector(*t["ausloeser"]["mitte"]),unreal.Rotator(0,0,t["yaw"])); x.set_actor_label("TRIGGER_"+k); x.set_folder_path("NPC/Tueren"); x.tags=["TUER",k,t["sequenz"],t["zustand"].upper()]; versuch(lambda:x.collision_component.set_box_extent(unreal.Vector(*[c/2 for c in t["ausloeser"]["groesse"]])),"Ausloeser "+k)
    S["gondeln"] and versuch(lambda:seilbahn(ST,S["gondeln"]),"Gondelbahn")
    GA=S.get("garagierung") or dict(gleise=[],plaetze=[])                                                    # garage: track points, parking places, a few parked cabins
    for g in GA["gleise"]: [ziel(q[:3],f"GLEIS_{g['id']}_{i:03d}","Garagierung/Gleis_"+str(g["id"]),["GLEIS",g["id"],i],q[3]) for i,q in enumerate(g["punkte"])]
    for g in GA["plaetze"]:
        ziel(g["ort"][:3],"GONDELPLATZ_"+g["id"],"Garagierung/Plaetze",["GONDELPLATZ",g["id"],"BELEGT" if g["belegt"] else "FREI"],g["yaw"])
        if not g["belegt"]: continue
        for k in ("SM_Gondel_Klemme","SM_Gondel_Kabine","SM_Gondel_Kabine_Glas","SM_Gondel_Tuer_1","SM_Gondel_Tuer_1_Glas","SM_Gondel_Tuer_2","SM_Gondel_Tuer_2_Glas"):
            if k in GONDEL: x=EA.spawn_actor_from_object(GONDEL[k],unreal.Vector(*g["ort"][:3]),unreal.Rotator(0,0,g["yaw"])); x.set_actor_label(f"Parkiert_{g['id']}_{k[10:]}"); x.set_folder_path("Garagierung/Parkierte_Gondeln"); x.tags=["GONDEL_PARKIERT",g["id"]]; x.static_mesh_component.set_cull_distance(6000)
    # light: sun, sky, one area light per ceiling strip, Lumen reflections
    x=EA.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,5000),unreal.Rotator(0,-40,-55)); x.set_folder_path("Licht"); x.light_component.set_mobility(unreal.ComponentMobility.MOVABLE); versuch(lambda:(x.light_component.set_editor_property("atmosphere_sun_light",True),x.light_component.set_intensity(5.)),"Sonne")
    for c in (unreal.SkyAtmosphere,unreal.SkyLight,unreal.ExponentialHeightFog):
        y=EA.spawn_actor_from_class(c,unreal.Vector(0,0,4000)); y.set_folder_path("Licht")
        if c is unreal.SkyLight: y.light_component.set_mobility(unreal.ComponentMobility.MOVABLE); y.light_component.set_editor_property("real_time_capture",True); y.light_component.set_intensity(2.)
    for px,py,pz,L_,ax in S["leuchten"][::2]:
        y=EA.spawn_actor_from_class(unreal.RectLight,unreal.Vector(px,py,pz),unreal.Rotator(0,-90,90 if ax else 0)); y.set_folder_path("Licht/Innen"); q=y.rect_light_component; q.set_mobility(unreal.ComponentMobility.MOVABLE); q.set_intensity_units(unreal.LightUnits.CANDELAS)
        for k,v in dict(source_width=12. ,source_height=L_,intensity=48.*min(1.,L_/240.)**2,attenuation_radius=850.,cast_shadows=False,max_draw_distance=7000.,max_distance_fade_range=1000.).items(): versuch(lambda:q.set_editor_property(k,v),"Licht "+k)
    v=EA.spawn_actor_from_class(unreal.PostProcessVolume,unreal.Vector(0,0,0)); v.set_folder_path("Licht"); v.set_editor_property("unbound",True); ps=v.get_editor_property("settings")
    for k,q in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_MANUAL,auto_exposure_apply_physical_camera_exposure=False,auto_exposure_bias=1.,dynamic_global_illumination_method=unreal.DynamicGlobalIlluminationMethod.LUMEN,reflection_method=unreal.ReflectionMethod.LUMEN,lumen_reflection_quality=1.,lumen_scene_detail=1.,lumen_final_gather_quality=1.,lumen_max_reflection_bounces=1,lumen_front_layer_translucency_reflections=True).items(): versuch(lambda:(ps.set_editor_property("override_"+k,True),ps.set_editor_property(k,q)),k)
    v.set_editor_property("settings",ps)
    LV.save_current_level()
    def nahlevel():                                                                                          # interior details in a streaming level of their own: can be loaded and unloaded by the game
        A=[x for x in EA.get_all_level_actors() if "_Nah_" in x.get_actor_label()]; q=f"{DST}/L_{ST}_Innendetail"
        if not A: return
        sl=unreal.EditorLevelUtils.create_new_streaming_level(unreal.LevelStreamingDynamic,q,False)
        if not sl: unreal.log_warning("CSG Innendetails bleiben im Hauptlevel, Sichtweite gilt trotzdem"); return
        k=unreal.EditorLevelUtils.move_actors_to_level(A,sl,False,False); [versuch(lambda:sl.set_editor_property(e,True),e) for e in ("initially_loaded","initially_visible")]; LV.save_all_dirty_levels(); unreal.log(f"CSG FERTIG Innendetails {ST}: {k} von {len(A)} Zonen in {q}")
    versuch(nahlevel,"Innendetails als eigenes Level")
    unreal.log(f"CSG FERTIG {ST}: {len(MESH)} von {len(NAMES)} Meshes, {len(PK['slots'])} Slots, {len(GR)} Bewegungen")
EAL.save_directory(DST,False,True); unreal.log(f"CSG FERTIG {len(M)} Materialien")
