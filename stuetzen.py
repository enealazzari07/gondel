# Tower kit as its own package: every part once (row at the back) and four assembled examples on level ground.
LOOK=dict(sonne=4.6,weich=.01,farbe=(1,.96,.90),wolken=(.4,2.2,0),horizont=(.76,.84,.94),zenit=(.10,.25,.60),w0=.52,himmel=1.0,belichtung=-.05,kontrast="AgX - Medium High Contrast",dunst=[2500,.90,.91,.90]); SUN=(50,0,-40)
def teil(n,x,y,z,tu): M=Matrix.Translation((x,y,z)); p=beweglich(n,ST,M,None); del BEWEGUNG[n]; tu(p); return p
for i,(n,tu) in enumerate(BAUTEIL.items()): teil(n,-9+i*6,30,1.6,tu)
Mt=Matrix.Translation
teil("SM_Stuetze_Mast_Trag",-22,0,0,lambda p:mast(p,0.,kopfhoehe(9.,.18,-.18),1)); rollen("Beispiel_Trag",Mt((-22,0,0)),kopfhoehe(9.,.18,-.18),.18,-.18,1)
teil("SM_Stuetze_Mast_Nieder",-8,0,0,lambda p:mast(p,0.,kopfhoehe(9.,-.18,.18),-1)); rollen("Beispiel_Nieder",Mt((-8,0,0)),kopfhoehe(9.,-.18,.18),-.18,.18,-1)
teil("SM_Stuetze_Schaft_3m",15,30,0,lambda p:(rohr(p,(0,0,0),(0,0,3.),.56,.50,1),[p.cyl((0,0,z),(0,0,z+.03),.64,48,"M_Verzinkt") for z in (0,2.97)],p.col_box((-.5,-.5,0),(.5,.5,3))))
teil("SM_Stuetze_Bogen_Ab",12,0,0,lambda p:bogen(p,0.,10.,1)); teil("SM_Stuetze_Bogen_Auf",34,0,0,lambda p:bogen(p,0.,8.,-1))
bo=part("Vorschau_Boden",PREV); bo.vorschau=1; bo.kc=PREV; bo.box((-70,-60,-.4),(90,60,0),"M_Sichtbeton")
se=part("Vorschau_Seil",PREV); se.vorschau=1; se.kc=PREV
for x0,z0,s1,s2 in ((-22,9.,.18,-.18),(-8,9.,-.18,.18)):
    f=seillinie(0,s1,s2); off=f(0); [seil(se,[(x0+x,s*2.9,z0+f(x)-off) for x in [-6+i*.25 for i in range(49)]]) for s in (-1,1)]
for x0,z0,q in ((12,10.,1),(34,8.,-1)):
    w=radians(12); P=[(34*sin(-w+2*w*i/40),q*(34*cos(-w+2*w*i/40)-34)) for i in range(41)]; e=lambda a,b,l:(a[0]+(a[0]-b[0])*l,a[1]+(a[1]-b[1])*l); P=[e(P[0],P[1],14)]+P+[e(P[-1],P[-2],14)]; [seil(se,[(x0+x,s*2.9,z0+z) for x,z in P]) for s in (-1,1)]
CAMS=[("Stuetzen_Baukasten",(-34,-13,10.6),(8,1.0,7.2),30),("Stuetzen_Trag",(-28.5,-8.5,8.6),(-22,-1.2,8.2),32),("Stuetzen_Nieder",(-14.5,-8.5,8.6),(-8,-1.2,8.8),32),("Stuetzen_Bogen",(-1,-20,4.5),(12,0,6.6),27),("Stuetzen_Bogen_Auf",(22,-20,4.5),(34,0,6.2),27),("Stuetzen_Teile",(-3,16,4.2),(3,30,1.6),26)]
