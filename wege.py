# NPC / player routes. Executed inside build.py. Points are floor positions in metres.
E0,E1,RL,RU,RF=.10,3.0,6.8,11.2,14.95
a_=lambda x,y:tuple(MA@V((x,y,E1))); b__=lambda x,y:tuple(MB@V((x,y,E1)))
P0=lambda *q:[(x,y,E0) for x,y in q]; P1=lambda *q:[(x,y,E1) for x,y in q]
up1=[(36,-3.9,E0),(41.2,-3.9,E1)]; dn2=[(36,2.6,E1),(30.8,2.6,E0)]; up3=[(28,-3.9,E1),(21.6,-3.9,RL)]
pol=lambda r,a,z:(r*cos(radians(a)),r*sin(radians(a)),z)
arc=lambda r,a,b_,z,n=8:[pol(r,a+(b_-a)*k/n,z) for k in range(n+1)]
GN=[(41.4,6.95,E1),(40.9,6.95,E1),(35.6,6.95,.05),(34.4,7.2,0),(34.2,16,0)]
exitN=P1((43.4,2.6),(42.6,3.6),(42.6,6.5))+GN
exitP=P1((43.4,2.0),(37,2.6))+dn2+P0((29.6,2.4),(25,-1),(21.6,-3.3),(19.6,-3.3))+[(18.0,-4.2,0),(17.9,-7,0),(15,-14,None)]
ankunft=[a_(16.4,2.4),a_(18.2,4.6),a_(18.2,7.4)]+P1((65.3,1.6),(50,2.1))
board=P1((49,-3.3),(53.4,-2.5),(56.6,-2.5),(58.8,-2.6))+[a_(11.5,7.4),a_(11.5,5.0)]
eingN=[(47.5,14,0),(47.5,7,0)]+P0((47.5,3.4),(45.5,-.5),(45.15,-3.4)); eingP=[(21.5,-15,None),(19.2,-7,0),(19.2,-4.9,0)]+P0((21,-4.7),(33.8,-4.6),(35,-3.9))+up1
tk=P0((45.0,-2.0),(42.6,-2.1),(35,-2.2),(34.9,-3.9))+up1
rest=P1((41.5,-.4),(29.4,-.9),(29.0,-3.9))+up3+[(20,-3.8,RL),(14,-2.0,RL),(11.0,-1.8,RL)]
restin=arc(7.0,-14,-70,RL)
R_={ # name: (type, points)
 "ANKUNFT_Kabine2_bis_Halle":("AUSSTIEG",[a_(3.9,3.3),a_(3.9,.8),a_(8.6,.8),a_(10.5,2.3)]+ankunft),
 "ANKUNFT_Kabine1_bis_Halle":("AUSSTIEG",[a_(3.9,-3.3),a_(3.9,-.8),a_(8.6,-.8),a_(10.5,-.8),a_(10.5,2.3)]+ankunft),
 "AUSGANG_1_Nord":("AUSGANG",P1((50,2.1))+exitN),
 "AUSGANG_2_Piste":("AUSGANG",P1((50,2.1))+exitP),
 "EINGANG_1_Nord_Tickets":("EINGANG",eingN+tk),
 "EINGANG_2_Piste":("EINGANG",eingP),
 "EINSTIEG_Kabine2":("EINSTIEG",[(41.2,-3.9,E1)]+board+[a_(9.05,5.38),a_(8.2,5.55),a_(3.9,5.55),a_(3.9,3.3)]),
 "EINSTIEG_Kabine1":("EINSTIEG",[(41.2,-3.9,E1)]+board+[a_(10.6,4.4),a_(10.6,-4.7),a_(9.05,-5.38),a_(8.2,-5.55),a_(3.9,-5.55),a_(3.9,-3.3)]),
 "RESTAURANT_von_Ankunft":("RESTAURANT",P1((50,2.1),(46.8,.4))+rest+restin),
 "RESTAURANT_von_Eingang":("RESTAURANT",P1((41.2,-3.9),(42.6,-3.6),(42.6,-.6))+rest+restin),
 "RESTAURANT_Lounge_und_Terrasse":("RESTAURANT",[(14,-2.0,RL),(18.9,.2,RL),(19.2,1.2,RL),(19.2,2.5,RL),(18.8,2.5,RL),(12.7,2.5,RU),(11.0,2.4,RU)]+arc(7.0,10,-90,RU,8)+[pol(1.75,-83,RU)]+[pol(1.75,285+270*(k+.5)/22,RU+(k+1)*3.75/22) for k in range(22)]+[pol(2.2,208,RF),pol(3.6,212,RF),pol(4.7,214,RF),(-5.55,-3.0,RF),(-6.6,-4.2,15.03)]),
 "SKIDEPOT":("EINGANG",P0((45.6,.6),(37.6,.4),(29.4,.9),(26.6,3.4),(26.6,10))),
}
A_={
 "ADDON_UMSTIEG_zur_Bergbahn":("ADDON",P1((50,2.1),(58.6,2.6),(60.6,4.2),(60.6,5.9),(66.0,5.8))+[b__(18.7,7.0),b__(18.7,4.9),b__(10.6,4.6),b__(9.4,4.9),b__(8.95,5.36),b__(8.6,5.48),b__(8.2,5.48),b__(3.9,5.48),b__(3.9,3.3)]),
 "ADDON_ANKUNFT_Kabine":("ADDON",[b__(3.9,3.3),b__(3.9,.8),b__(8.6,.8),b__(10.5,2.3),b__(17.3,2.6),b__(17.3,7.0)]+P1((66.8,5.75),(59.5,5.9),(59.4,4.0),(57,2.6),(50,2.1))),
}
def fein(p):                                                                # follow the slope outside every metre
    o=[]
    for a,b_ in zip(p,p[1:]):
        o.append(a)
        if a[2] is None or b_[2] is None: n=int(math.hypot(a[0]-b_[0],a[1]-b_[1])); o+=[(a[0]+(b_[0]-a[0])*k/n,a[1]+(b_[1]-a[1])*k/n,None) for k in range(1,n)]
    return o+[p[-1]]
gz=lambda q:(q[0],q[1],terrain(q[0],q[1]) if q[2] is None else q[2])
R_={k:(t_,[gz(q) for q in fein(p)]) for k,(t_,p) in R_.items()}; A_={k:(t_,[gz(q) for q in p]) for k,(t_,p) in A_.items()}
COL={"AUSSTIEG":"M_WegGruen","AUSGANG":"M_WegGruen","EINGANG":"M_WegBlau","EINSTIEG":"M_WegBlau","RESTAURANT":"M_WegOrange","ADDON":"M_WegLila"}
NC=coll("NPC_WEGE_nur_Ansicht"); placed=[]
def mark(name,c,routes):
    """Floor arrows as their own mesh, can be hidden in game."""
    m=part(name,c)
    for k,(t_,pts) in routes.items():
        for p,q in zip(pts,pts[1:]):
            p,q=V(p),V(q); d=q-p; L=d.length
            if abs(d.z)>.06 or L<.9 or min(p.z,q.z)<.05: continue              # no arrows on stairs or snow
            d.normalize(); s=Z.cross(d); n=max(1,int(L/1.5))
            for j in range(n):
                o=p+d*L*(j+.5)/n
                if any((o-w).length<.85 for w in placed): continue
                placed.append(o.copy()); o=o+Z*(max(p.z,q.z)-o.z+.006)
                for g in (-1,1): m.poly([o+d*.30,o+d*.12+s*0,o-d*.18+s*g*.24,o+s*g*.24],COL[t_],Z)
    return m
wm=mark("SM_Basis_Wegmarkierung",BASE,R_); wa=mark("SM_Addon_Wegmarkierung",ADDON,A_)
def pad(p,cx,cy,z,w,h,mat_,M=None):
    p.M=M or Matrix(); b_=.07
    for a in ((-w/2,-h/2,w/2,-h/2+b_),(-w/2,h/2-b_,w/2,h/2),(-w/2,-h/2+b_,-w/2+b_,h/2-b_),(w/2-b_,-h/2+b_,w/2,h/2-b_)): p.poly([(cx+x,cy+y,z) for x,y in ((a[0],a[1]),(a[2],a[1]),(a[2],a[3]),(a[0],a[3]))],mat_,Z)
    n=int(w/.45)
    for k in range(n): x=cx-w/2+.15+(w-.3)*k/n; p.poly([(x,cy-h/2+.12,z),(x+.12,cy-h/2+.12,z),(x+.3,cy+h/2-.12,z),(x+.18,cy+h/2-.12,z)],mat_,Z)
    p.M=Matrix()
for g in (-1,1):                                                            # boarding side blue, leaving side green
    pad(wm,3.9,g*.95,3.012,2.1,.8,"M_WegGruen",MA); pad(wm,3.9,g*5.62,3.012,2.1,.7,"M_WegBlau",MA); pad(wa,3.9,g*.95,3.012,2.1,.8,"M_WegGruen",MB); pad(wa,3.9,g*5.5,3.012,2.1,.6,"M_WegBlau",MB)
pad(wm,42.6,4.3,3.008,1.9,.6,"M_WegGruen"); pad(wm,47.5,4.3,.108,2.4,.6,"M_WegBlau")
Z_={"KABINE_AUSSTIEG_1":(a_(3.9,-.9),"AUSSTIEG"),"KABINE_AUSSTIEG_2":(a_(3.9,.9),"AUSSTIEG"),"KABINE_EINSTIEG_1":(a_(3.9,-5.55),"EINSTIEG"),"KABINE_EINSTIEG_2":(a_(3.9,5.55),"EINSTIEG"),
 "AUSGANG_1_NORD":((42.6,5.0,E1),"AUSGANG"),"AUSGANG_2_PISTE":((20,-3.3,E0),"AUSGANG"),"EINGANG_1_NORD":((47.5,5,E0),"EINGANG"),"EINGANG_2_PISTE":((20,-4.7,E0),"EINGANG"),
 "TICKETSCHALTER":((45.2,-3.9,E0),"WARTEN"),"DREHKREUZE":((55.1,-2.5,E1),"WARTEN"),"RESTAURANT_EINGANG":((12,-1.8,RL),"RESTAURANT"),"DACHTERRASSE":((-6.6,-4.2,15.03),"RESTAURANT"),
 "ADDON_KABINE_EINSTIEG":(b__(3.9,5.5),"ADDON"),"ADDON_KABINE_AUSSTIEG":(b__(3.9,.9),"ADDON"),"ADDON_UEBERGANG":((60,5,E1),"ADDON")}
ALL={**R_,**A_}
for k,(t_,pts) in ALL.items():                                              # coloured curves for viewing in Blender
    cu=bpy.data.curves.new("NPC_"+k,"CURVE"); cu.dimensions="3D"; cu.bevel_depth=.05; sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1)
    for i_,q in enumerate(pts): sp.points[i_].co=(q[0],q[1],q[2]+.12,1)
    cu.materials.append(mats[COL[t_]]); o_=bpy.data.objects.new("NPC_"+k,cu); o_.hide_render=True; NC.objects.link(o_)
ue=lambda q:[round(q[0]*100,1),round(-q[1]*100,1),round(q[2]*100,1)]
os.makedirs(ROOT+"/export",exist_ok=True)
json.dump({"hinweis":"Unreal-Koordinaten in cm, Punkte liegen auf dem Boden. addon=true nur nutzen, wenn das Addon gekauft ist.",
 "wege":{k:{"typ":t_,"addon":t_=="ADDON","punkte":[ue(q) for q in p]} for k,(t_,p) in ALL.items()},"zonen":{k:{"typ":t_,"addon":t_=="ADDON","punkt":ue(q)} for k,(q,t_) in Z_.items()}},open(ROOT+"/export/npc_wege.json","w"),indent=1)
# simple figures for scale, preview only
fg=Part("Figuren_Vorschau",PREV); rf=random.Random(3)
for k,(t_,pts) in ALL.items():
    acc=0
    for p,q in zip(pts,pts[1:]):
        p,q=V(p),V(q); L=(q-p).length
        if abs(q.z-p.z)<.05:
            while acc<L:
                o=p.lerp(q,acc/L); acc+=rf.uniform(3.5,8)
                if any((o-w).length<.8 for w in getattr(mark,"f",[])): continue
                mark.f=getattr(mark,"f",[])+[o.copy()]; j=rf.choice(("M_Rot","M_WegBlau","M_Orange","M_WegGruen","M_Schwarz","M_WegLila","M_Gelb")); d=(q-p).normalized(); fg.M=Matrix.Translation(o)@Matrix.Rotation(math.atan2(d.y,d.x),4,"Z")
                for g in (-1,1): fg.cyl((g*.08,g*.09,.04),(0,g*.09,.86),.065,8,"M_StahlDunkel",r2=.095); fg.box((g*.08-.1,g*.09-.06,0),(g*.08+.18,g*.09+.06,.12),"M_Schwarz"); fg.cyl((0,g*.21,1.38),(g*-.1,g*.27,.86),.06,8,j,r2=.045)
                fg.cyl((0,0,.8),(0,0,1.22),.17,12,j,r2=.2); fg.cyl((0,0,1.22),(0,0,1.46),.2,12,j,r2=.09); fg.cyl((0,0,1.44),(0,0,1.54),.055,8,"M_Innen"); fg.cyl((0,0,1.52),(0,0,1.64),.09,12,"M_Innen",r2=.11); fg.cyl((0,0,1.64),(0,0,1.76),.13,12,j,r2=.07)
            acc-=L
        else: acc=max(0,acc-L)
fg.M=Matrix(); fg.build(mats,PREV)
