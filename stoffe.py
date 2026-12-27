# Procedural surface library, no photo textures. The same numbers drive the Blender preview and the Unreal master material.
# a,b: colours (linear) | g,f: coarse/fine noise per metre | k: contrast | ra,rb: roughness | me: metal | re: relief in mm
# ton: variation per brick/slab (vertex colour) | fuge: joints (width, height, joint) in metres | coat: clear coat | typ: see TYP
TYP={"fein":0,"korn":1,"buerste":2,"holz":3,"linie":4}
def S(a,b,g=.6,f=40,k=1.6,ra=.5,rb=.7,me=0.,re=.3,ton=0.,fuge=None,fc=(.05,.05,.05),coat=0.,typ="fein",spec=.5): return dict(art="fest",a=a,b=b,g=g,f=f,k=k,ra=ra,rb=rb,me=me,re=re,ton=ton,fuge=fuge or (0,0,0),fc=fc,coat=coat,typ=TYP[typ],spec=spec)
def G(farbe,alpha,rau=.02,spiegel=.75): return dict(art="glas",farbe=farbe,alpha=alpha,rau=rau,spiegel=spiegel)      # spiegel: strength of the reflection, 1 = bare glass
def L(farbe,staerke): return dict(art="licht",farbe=farbe,staerke=staerke)
def T(tex,staerke): return dict(art="bild",textur="T_"+tex,staerke=staerke)
def W(a,b,faden=2.,re=.35,ra=.86,falten=.6): return dict(art="stoff",a=a,b=b,faden=faden,re=re,ra=ra,falten=falten)          # woven fabric: thread width in mm, relief in mm, creases in mm
def B(a,b): return dict(art="blatt",a=a,b=b)
STOFF={
"M_TasterGruen":S((0.01, 0.16, 0.045),(0.0115, 0.184, 0.0517),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),"M_TasterGruenGlimm":L((.01,.42,.09),.45),"M_TasterGruenAn":L((.02,.80,.16),2.2),"M_TasterRot":S((0.42, 0.01, 0.008),(0.483, 0.0115, 0.0092),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),"M_TasterRotGlimm":L((.8,.03,.02),.45),"M_TasterRotAn":L((1.0, 0.08, 0.05),2.2),"M_TasterGelb":S((0.55, 0.3, 0.012),(0.6325, 0.345, 0.0138),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),"M_TasterGelbGlimm":L((.85,.45,.04),.45),"M_TasterGelbAn":L((1.0, 0.66, 0.1),2.2),"M_TasterBlau":S((0.012, 0.06, 0.3),(0.0138, 0.069, 0.345),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),"M_TasterBlauGlimm":L((.04,.16,.7),.45),"M_TasterBlauAn":L((0.12, 0.38, 1.0),2.2),"M_TasterWeiss":S((0.62, 0.62, 0.6),(0.713, 0.713, 0.69),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),"M_TasterWeissGlimm":L((.75,.72,.66),.45),"M_TasterWeissAn":L((1.0, 0.96, 0.88),2.2),"M_TasterSchwarz":S((0.012, 0.012, 0.013),(0.0138, 0.0138, 0.0149),1.,60,.6,.14,.20,re=0.,coat=1.,spec=.5),
"M_Klinker":S((.150,.045,.026),(.330,.115,.062),1.2,55,1.9,.62,.88,re=1.1,ton=.62),"M_KlinkerFern":S((.150,.045,.026),(.330,.115,.062),1.2,9,1.9,.62,.88,re=0,fuge=(.25,.075,.010),fc=(.28,.26,.23)),"M_PflasterFern":S((.215,.208,.195),(.365,.355,.335),.35,9,1.2,.46,.76,re=0,fuge=(.8,.4,.006),fc=(.08,.075,.066)),"M_Moertel":S((.20,.185,.165),(.36,.34,.31),2,120,1.6,.9,.97,re=1.2),
"M_Pflaster":S((.215,.208,.195),(.365,.355,.335),.35,95,1.7,.46,.76,re=.45,ton=.12,typ="korn"),"M_Fuge":S((.050,.047,.040),(.115,.108,.094),1.5,60,1.6,.9,.98,re=1.),
"M_Asphalt":S((.022,.023,.025),(.105,.106,.108),.22,130,2.6,.66,.93,re=1.5,typ="korn"),"M_AsphaltNeu":S((.012,.013,.014),(.060,.060,.062),.5,130,2.6,.62,.90,re=1.4,typ="korn"),"M_Bitumen":S((.006,.006,.007),(.016,.016,.017),2,30,1.5,.22,.42,re=.5),
"M_Linie":S((.62,.62,.59),(.065,.066,.068),.8,34,1.,.55,.85,re=.5,typ="linie"),"M_LinieGelb":S((.66,.36,.018),(.065,.066,.068),.8,34,1.,.55,.85,re=.5,typ="linie"),"M_LinieGruen":S((.03,.33,.10),(.065,.066,.068),.8,34,1.,.55,.85,re=.5,typ="linie"),
"M_Sichtbeton":S((.235,.228,.215),(.420,.412,.392),.55,48,1.5,.55,.82,re=.35,ton=.10,fuge=(3.,1.5,.012),fc=(.11,.105,.10)),"M_Beton":S((.21,.205,.195),(.38,.372,.355),.8,60,1.5,.66,.88,re=.5,ton=.12),"M_Naturstein":S((.150,.140,.122),(.400,.375,.330),1.8,30,1.9,.70,.92,re=2.2,ton=.55),
"M_Kies":S((.12,.112,.098),(.46,.44,.405),.4,48,3.0,.80,.96,re=5.,typ="korn"),"M_Gras":S((.022,.030,.010),(.075,.080,.030),.5,30,1.8,.9,1.,re=5.),
"M_Fliesen":S((.200,.200,.196),(.315,.314,.308),.5,130,1.5,.10,.24,re=.02,fuge=(1.2,.6,.003),fc=(.07,.07,.068),spec=.55),"M_Decke":S((.62,.62,.61),(.70,.70,.69),.5,90,1.,.75,.88,re=.15,fuge=(1.2,.6,.006),fc=(.10,.10,.10)),"M_Putz":S((.60,.59,.57),(.70,.69,.67),.4,110,1.2,.8,.93,re=.35),
"M_Paneel":S((.50,.54,.57),(.56,.60,.62),.15,20,1.,.10,.18,re=0.,coat=1.,spec=.6),"M_Paneel2":S((.36,.41,.45),(.42,.47,.51),.15,20,1.,.08,.16,re=0.,coat=1.,spec=.6),"M_Paneel3":S((.62,.57,.48),(.68,.63,.54),.15,20,1.,.10,.18,re=0.,coat=1.,spec=.6),"M_Alublech":S((.62,.63,.64),(.67,.68,.69),.4,420,.9,.24,.38,me=.9,re=.02,ton=.10,typ="buerste"),
"M_Weiss":S((.68,.69,.70),(.76,.77,.78),.5,160,1.1,.26,.40,re=.03,coat=.4),"M_Stahl":S((.50,.51,.52),(.57,.58,.59),.6,420,.9,.20,.30,me=1.,re=.02,typ="buerste"),"M_StahlDunkel":S((.020,.022,.025),(.036,.039,.043),1.,220,1.2,.28,.44,me=.5,re=.03),"M_Verzinkt":S((.43,.445,.46),(.56,.575,.59),5.,70,1.3,.34,.50,me=.9,re=.02),"M_Rahmen":S((.022,.024,.028),(.034,.037,.042),1.,200,1.,.26,.38,me=.6,re=.02),"M_Blech":S((.36,.38,.40),(.46,.48,.50),.6,220,1.2,.30,.46,me=.8,re=.03,fuge=(.4,50,.012),fc=(.08,.085,.09)),
"M_Schwarz":S((.010,.010,.011),(.022,.022,.024),1.,120,1.3,.55,.78,re=.15),"M_Innen":S((.38,.35,.31),(.46,.43,.38),.5,80,1.2,.7,.85),"M_Holz":S((.20,.095,.040),(.42,.235,.115),1.4,26,2.,.38,.56,re=.25,ton=.35,typ="holz"),"M_Lamellen":S((.17,.085,.038),(.36,.200,.098),1.2,24,2.,.36,.52,re=.2,ton=.35,fuge=(.09,50,.022),fc=(.008,.007,.006),typ="holz"),
"M_Rot":S((.36,.018,.012),(.42,.026,.018),.6,200,1.,.16,.26,re=.02,coat=1.),"M_Orange":S((.64,.17,.02),(.74,.22,.03),.6,160,1.,.34,.46),"M_Gelb":S((.66,.36,.018),(.76,.44,.030),.9,120,1.5,.40,.60,re=.1),"M_WegGruen":S((.012,.26,.075),(.018,.34,.10),.6,160,1.,.28,.4,coat=.6),"M_WegBlau":S((.012,.10,.42),(.02,.14,.50),.6,160,1.,.28,.4,coat=.6),"M_WegOrange":S((.70,.20,.02),(.80,.25,.03),.6,160,1.,.4,.5),"M_WegLila":S((.2,.06,.4),(.26,.08,.48),.6,160,1.,.4,.5),"M_Gummi":S((.010,.010,.010),(.026,.026,.026),1.,90,1.4,.72,.9,re=.3),
"M_Karton":S((.27,.165,.085),(.36,.235,.130),.8,70,1.4,.80,.92,re=.12,ton=.25),"M_Spanplatte":S((.34,.24,.14),(.56,.43,.27),1.,75,2.2,.62,.80,re=.12,typ="korn"),"M_LichtGruen":L((.05,1,.28),9),
"M_LackSchwarz":S((.0035,.0037,.0042),(.006,.0063,.007),.3,14,1.,.10,.17,re=0.,coat=1.,spec=.5),"M_Paneel4":S((.012,.013,.015),(.020,.022,.024),.4,60,1.1,.32,.46,me=.3,re=.03),"M_Stoff":W((.040,.043,.050),(.165,.172,.188),2.4,.45),"M_StoffSeite":W((.018,.019,.022),(.066,.070,.077),1.5,.22,.78),"M_Leder":S((.022,.023,.025),(.046,.048,.052),7.,620,1.5,.40,.55,re=.30,ton=.15),"M_Naht":S((.27,.012,.009),(.36,.018,.013),4.,300,1.,.6,.75,re=0.),"M_InnenHell":S((.36,.365,.37),(.43,.435,.44),.4,90,1.1,.42,.56,re=.05),"M_Polster":S((.016,.017,.019),(.040,.042,.046),3.,240,1.6,.62,.82,re=.35,ton=.25),"M_Seil":S((.16,.165,.17),(.235,.24,.25),6.,160,2.6,.30,.48,me=1.,re=.5),"M_BildschirmLeer":S((.008,.013,.022),(.010,.016,.027),.2,4,1.,.05,.09,re=0.,coat=1.,spec=.8),"M_GlasGetoent":G((.50,.54,.58),.40,.012,.45),
"M_GlasDunkel":S((.008,.013,.017),(.012,.018,.024),.2,4,1.,.02,.05,re=.0,coat=1.,spec=1.),"M_Glas":G((.80,.90,.90),.16),"M_GlasKlar":G((.72,.86,.96),.20,.015),"M_Milchglas":G((.90,.95,1.),.62,.22),
"M_LichtWeiss":L((1,.93,.84),26),"M_Anzeige":T("Abfahrten",1.4),
"M_Halm":B((.13,.17,.05),(.42,.41,.19)),"M_HalmRasen":B((.075,.14,.024),(.22,.30,.07)),"M_Laub":B((.018,.060,.012),(.115,.235,.035))}
GLAS={k for k,v in STOFF.items() if v["art"]=="glas"}; TILE.clear(); TILE.update({k:1. for k in STOFF})
mats={}
from math import pi
def _bau(n,s):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N=t.nodes; p=next(x for x in N if x.type=="BSDF_PRINCIPLED"); out=next(x for x in N if x.type=="OUTPUT_MATERIAL"); K=t.links.new
    def nd(k,**w):
        q=N.new("ShaderNode"+k); [setattr(q,a,b) for a,b in w.items()]; return q
    def ma(op,*v):
        q=nd("Math",operation=op); [K(x,q.inputs[i]) if hasattr(x,"node") else setattr(q.inputs[i],"default_value",x) for i,x in enumerate(v)]; return q.outputs[0]
    def mix(f,a,b):
        q=nd("Mix",data_type="RGBA"); [K(x,q.inputs[i]) if hasattr(x,"node") else setattr(q.inputs[i],"default_value",(*x,1) if i>5 else x) for i,x in ((0,f),(6,a),(7,b))]; return q.outputs[2]
    art=s["art"]
    if art=="glas":
        tr=nd("BsdfTransparent"); gl=nd("BsdfGlossy"); fr=nd("Fresnel"); mx=nd("MixShader"); fr.inputs[0].default_value=1.52; gl.inputs["Roughness"].default_value=s["rau"]; tr.inputs[0].default_value=(*s["farbe"],1); a=tr.outputs[0]
        if s["alpha"]>.5: df=nd("BsdfTranslucent"); df.inputs[0].default_value=(*s["farbe"],1); d2=nd("BsdfDiffuse"); d2.inputs[0].default_value=(*s["farbe"],1); m1=nd("MixShader"); m2=nd("MixShader"); K(df.outputs[0],m1.inputs[1]); K(d2.outputs[0],m1.inputs[2]); m2.inputs[0].default_value=s["alpha"]; K(a,m2.inputs[1]); K(m1.outputs[0],m2.inputs[2]); a=m2.outputs[0]
        K(ma("MULTIPLY",fr.outputs[0],s.get("spiegel",.75)),mx.inputs[0]); K(a,mx.inputs[1]); K(gl.outputs[0],mx.inputs[2]); K(mx.outputs[0],out.inputs[0]); return m
    if art=="licht": p.inputs["Base Color"].default_value=(.01,.01,.012,1); p.inputs["Roughness"].default_value=.35; p.inputs["Emission Color"].default_value=(*s["farbe"],1); p.inputs["Emission Strength"].default_value=s["staerke"]; return m
    if art=="bild":
        i=nd("TexImage"); i.image=bpy.data.images.load(f"{ROOT}/textures/{s['textur']}_BC.png",check_existing=True); K(i.outputs[0],p.inputs["Base Color"]); K(i.outputs[0],p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value=s["staerke"]; p.inputs["Roughness"].default_value=.18; return m
    if art=="stoff":                                                            # twill: two threads over, two under, every thread with its own tone
        uv=nd("UVMap",uv_map="UVMap"); sx=nd("SeparateXYZ"); K(uv.outputs[0],sx.inputs[0]); u,v=[ma("MULTIPLY",sx.outputs[i],1000/s["faden"]) for i in (0,1)]; iu,iv,fu,fv=[ma(o_,x) for o_ in ("FLOOR","FRACT") for x in (u,v)]
        ob=ma("LESS_THAN",ma("FLOORED_MODULO",ma("SUBTRACT",iu,iv),4.),2.); wahl=lambda a,b:ma("ADD",ma("MULTIPLY",ob,a),ma("MULTIPLY",ma("SUBTRACT",1.,ob),b)); rund_=lambda f:ma("SINE",ma("MULTIPLY",f,pi))
        h=ma("MULTIPLY",wahl(rund_(fu),rund_(fv)),wahl(ma("ADD",.6,ma("MULTIPLY",rund_(fv),.4)),ma("ADD",.6,ma("MULTIPLY",rund_(fu),.4))))
        zf=nd("TexWhiteNoise",noise_dimensions="2D"); cb=nd("CombineXYZ"); K(wahl(iu,iv),cb.inputs[0]); K(ob,cb.inputs[1]); K(cb.outputs[0],zf.inputs["Vector"]); zc=nd("TexWhiteNoise",noise_dimensions="2D"); c2=nd("CombineXYZ"); K(iu,c2.inputs[0]); K(iv,c2.inputs[1]); K(c2.outputs[0],zc.inputs["Vector"])
        fac=ma("ADD",ma("MULTIPLY",zf.outputs[0],.45),ma("MULTIPLY",zc.outputs[0],.55)); col=mix(ma("MULTIPLY",fac,ma("ADD",.35,ma("MULTIPLY",h,.65))),s["a"],s["b"]); K(col,p.inputs["Base Color"]); p.inputs["Roughness"].default_value=s["ra"]; p.inputs["Sheen Weight"].default_value=.35; p.inputs["Sheen Roughness"].default_value=.4; p.inputs["Specular IOR Level"].default_value=.25
        ge=nd("NewGeometry"); no=nd("TexNoise"); no.inputs["Scale"].default_value=17.; no.inputs["Detail"].default_value=2; K(ge.outputs["Position"],no.inputs["Vector"]); b1=nd("Bump"); b1.inputs["Strength"].default_value=1.; b1.inputs["Distance"].default_value=s["falten"]*.004; K(no.outputs[0],b1.inputs["Height"]); b2=nd("Bump"); b2.inputs["Strength"].default_value=.8; b2.inputs["Distance"].default_value=s["re"]*.001; K(h,b2.inputs["Height"]); K(b1.outputs[0],b2.inputs["Normal"]); K(b2.outputs[0],p.inputs["Normal"]); return m
    vc=nd("VertexColor",layer_name="Ton"); sp=nd("SeparateColor"); K(vc.outputs[0],sp.inputs[0]); ton=sp.outputs[0]
    if art=="blatt":
        c=mix(ton,s["a"],s["b"]); K(c,p.inputs["Base Color"]); p.inputs["Roughness"].default_value=.45; tl=nd("BsdfTranslucent"); K(c,tl.inputs[0]); mx=nd("MixShader"); mx.inputs[0].default_value=.35; K(p.outputs[0],mx.inputs[1]); K(tl.outputs[0],mx.inputs[2]); K(mx.outputs[0],out.inputs[0]); return m
    ge=nd("NewGeometry"); mp=nd("Mapping"); K(ge.outputs["Position"],mp.inputs[0]); mp.inputs["Scale"].default_value=(1,1,.03) if s["typ"]==2 else (.06,1,1) if s["typ"]==3 else (1,1,1)
    c0=nd("TexNoise"); c0.inputs["Scale"].default_value=s["g"]; c0.inputs["Detail"].default_value=7; K(ge.outputs["Position"] if s["typ"]!=3 else mp.outputs[0],c0.inputs["Vector"])
    f0=nd("TexNoise"); f0.inputs["Scale"].default_value=s["f"]; f0.inputs["Detail"].default_value=3; K(mp.outputs[0],f0.inputs["Vector"]); c_,f_=c0.outputs[0],f0.outputs[0]
    w=.16 if s["typ"]==1 else .55; e=ma("ADD",ma("MULTIPLY",c_,w),ma("MULTIPLY",f_,1-w)); fac=ma("ADD",ma("MULTIPLY",ma("SUBTRACT",e,.5),s["k"]*2.2),.5)
    if s["typ"]==4: fac=ma("MULTIPLY",ma("SUBTRACT",ma("ADD",ma("MULTIPLY",f_,.65),ma("MULTIPLY",c_,.35)),.54),9.)
    q=nd("Clamp"); K(fac,q.inputs[0]); fac=q.outputs[0]; col=mix(fac,s["a"],s["b"])
    if s["ton"]: hv=nd("HueSaturation"); K(ma("ADD",1-s["ton"],ma("MULTIPLY",ton,2*s["ton"])),hv.inputs["Value"]); K(col,hv.inputs["Color"]); col=hv.outputs[0]
    rg=ma("ADD",s["ra"],ma("MULTIPLY",fac,s["rb"]-s["ra"])); fw,fh,fj=s["fuge"]
    if fj:
        uv=nd("UVMap",uv_map="UVMap"); sx=nd("SeparateXYZ"); K(uv.outputs[0],sx.inputs[0]); j=None
        for ax,wd in ((0,fw),(1,fh)): r_=ma("FLOORED_MODULO",sx.outputs[ax],wd); v_=ma("LESS_THAN",ma("MINIMUM",r_,ma("SUBTRACT",wd,r_)),fj/2); j=v_ if j is None else ma("MAXIMUM",j,v_)
        col=mix(j,col,s["fc"]); rg=ma("MAXIMUM",rg,ma("MULTIPLY",j,.85))
    K(col,p.inputs["Base Color"]); K(rg,p.inputs["Roughness"]); p.inputs["Metallic"].default_value=s["me"]; p.inputs["Specular IOR Level"].default_value=s["spec"]; p.inputs["Coat Weight"].default_value=s["coat"]; p.inputs["Coat Roughness"].default_value=.03
    if s["re"]: bu=nd("Bump"); bu.inputs["Strength"].default_value=1.; bu.inputs["Distance"].default_value=s["re"]*.001; K(f_,bu.inputs["Height"]); K(bu.outputs[0],p.inputs["Normal"])
    return m
for n_,s_ in STOFF.items(): mats[n_]=_bau(n_,s_)
