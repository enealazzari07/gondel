"""Modern stations. Run: blender -b --factory-startup -P moderne_stationen.py -- tal|berg|gondel|stuetzen"""
import sys, os
ROOT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ROOT); WHICH=sys.argv[-1]; NAME={"tal":"Talstation","berg":"Bergstation","gondel":"Gondel","stuetzen":"Stuetzen"}[WHICH]
exec(open(ROOT+"/kit.py",encoding="utf8").read())
ST,TE,UM,PREV=coll("PKG_Station"),coll("PKG_Technik"),coll("PKG_Umgebung"),coll("VORSCHAU"); ND=coll("PKG_Innendetail"); PKG=(ST,TE,UM,ND)
KC={c:coll("Kollision_"+c.name,c) for c in PKG}
_p=part
def part(n,c,o=(0,0,0)): p=_p(n,c,o); p.kc=KC.get(c,c); return p
exec(open(ROOT+"/dachgras.py",encoding="utf8").read())
exec(open(ROOT+"/seilbahn.py",encoding="utf8").read())
exec(open(ROOT+"/stuetzenbau.py",encoding="utf8").read())
exec(open(ROOT+"/moebel.py",encoding="utf8").read())
exec(open(ROOT+"/betrieb.py",encoding="utf8").read())
exec(open(ROOT+"/innendetails.py",encoding="utf8").read())
exec(open(f"{ROOT}/{NAME.lower()}.py",encoding="utf8").read())
for p in NAHTEILE: p.fern=[]                                                     # near package needs no far model
for p in parts: p.kc=KC.get(p.col,p.col)
finish(CAMS,SUN); export()
