"""Shared sign atlas layout (used by make_textures.py and interior.py). Arrow: < > ^ v or empty."""
G,B,O,P,R,K=(18,120,62),(24,84,160),(196,98,22),(104,58,140),(178,34,34),(52,58,66)
SIGNS={}
for k,t,c in (("AN","Ausgang Nord",G),("AP","Ausgang Piste",G),("ES","Einstieg Talfahrt",B),("RE","Restaurant",O),("CM","Crap Masegn",P)):
    for a in "<>^": SIGNS[k+a]=(t,c,a)
SIGNS.update({"EI^":("Eingang",B,"^"),"TI":("Tickets",B,""),"SD^":("Skidepot",K,"^"),"KZ":("Kein Zutritt",R,""),"WC":("WC",K,""),"TE^":("Terrasse",O,"^"),"MU":("Laax Murschetg",B,""),"ANv":("Ausgang Nord",G,"v"),"APv":("Ausgang Piste",G,"v"),"EB^":("Einstieg Bergfahrt",B,"^"),"AU^":("Ausgang",G,"^"),"PA>":("Ausgang Parkplatz",G,">"),"VO^":("Ausgang Vorplatz",G,"^")})
KEYS=list(SIGNS); COLS,ROWS=2,14; CW,CH=1024,160
def uv(k):
    i=KEYS.index(k); c,r=i%COLS,i//COLS; return c/COLS,(c+1)/COLS,1-(r+1)/ROWS,1-r/ROWS
