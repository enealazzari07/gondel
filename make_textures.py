"""Generates all textures for the Crap Sogn Gion model (original artwork, tileable)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng = np.random.default_rng(7)
OUT = "textures/"
WHITE, LIGHT, MID, DARK = (226,229,231), (166,172,178), (112,120,128), (38,46,58)

def noise(n, cells, seed):
    """Tileable smooth value noise in 0..1."""
    r = np.random.default_rng(seed); g = r.random((cells, cells))
    x = np.arange(n) * cells / n; i = x.astype(int); f = x - i; f = f*f*(3-2*f); j = (i+1) % cells
    a = g[np.ix_(i, i)]*(1-f)[None] + g[np.ix_(i, j)]*f[None]
    b = g[np.ix_(j, i)]*(1-f)[None] + g[np.ix_(j, j)]*f[None]
    return a*(1-f)[:, None] + b*f[:, None]
def fbm(n, seed, c=4, o=6):
    s = sum(noise(n, c*2**k, seed+k)/2**k for k in range(o)); return (s-s.min())/(s.max()-s.min())
def normal(h, k):
    dx = (np.roll(h,-1,1)-np.roll(h,1,1))*k; dy = (np.roll(h,-1,0)-np.roll(h,1,0))*k
    n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return ((n*.5+.5)*255).astype(np.uint8)
def save(a, name): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OUT+name)

def camo(name, cells, n, clusters, seams):
    g = np.zeros((cells, cells), int)
    def rect(x, y, w, h, c):
        g[np.ix_(np.arange(y, y+h) % cells, np.arange(x, x+w) % cells)] = c
    if clusters:                                   # stepped pixel clusters, wider than tall
        for c, count in ((1, 46), (2, 32), (3, 42)):
            for _ in range(count):
                x, y = rng.integers(0, cells, 2)
                for _ in range(rng.integers(1, 5)):
                    w = rng.integers(2, 6); h = rng.integers(1, 3); rect(x, y, w, h, c)
                    x += rng.integers(-2, w); y += rng.choice([-1, 1])*h
    else:                                          # underside: scattered single tiles
        for c, count in ((1, 26), (2, 22), (3, 20)):
            for _ in range(count):
                x, y = rng.integers(0, cells, 2); rect(x, y, rng.integers(2, 4), 1, c)
    pal = np.array([WHITE, LIGHT, MID, DARK], float)
    s = n//cells; bc = pal[np.kron(g, np.ones((s, s), int))]
    h = np.ones((n, n))
    if seams:                                      # facade panel joints: 1 m rows, 2 m columns
        for k in range(0, n, 2*s): h[k:k+3] = 0
        for r in range(cells//2):
            for k in range((r % 2)*2*s, n, 4*s): h[r*2*s:(r+1)*2*s, k:k+3] = 0
    bc *= (.80+.20*h)[..., None]
    d = fbm(n, 50); streak = np.repeat(noise(n, 128, 90).mean(0, keepdims=True), n, 0)*0+noise(n, 64, 91)
    bc *= (1 - .10*d - .04*streak)[..., None]
    save(bc, f"T_{name}_BC.png"); save(normal(h*3+d*.8, .5), f"T_{name}_N.png")
    save(np.dstack([200+55*h, 255*(.42+.22*d), 0*h]), f"T_{name}_ORM.png")
camo("Camo", 64, 4096, True, True)
camo("CamoUnten", 32, 2048, False, False)

def simple(name, n, col, var, rough, bump, seed, c=8):
    d = fbm(n, seed, c, 7); f = np.random.default_rng(seed).random((n, n))
    v = (1 - var*d - var*.35*f)[..., None]
    save(np.array(col, float)*v, f"T_{name}_BC.png"); save(normal(d*4+f*.5, bump), f"T_{name}_N.png")
    save(np.dstack([np.full((n,n),255.), 255*(rough-.12*d), np.zeros((n,n))]), f"T_{name}_ORM.png")
simple("Beton", 1024, (168,166,160), .38, .92, .5, 11)
simple("Dach", 1024, (232,236,242), .16, .85, .7, 21)
# timber deck
n = 1024; p = (np.arange(n)//128); tone = np.random.default_rng(3).uniform(.75, 1.05, 8)[p]
gr = noise(n, 64, 33)[:, :1].repeat(n, 1)*.0 + np.kron(np.random.default_rng(4).random((n, 16)), np.ones((1, 64)))
h = np.ones((n, n)); h[np.arange(n) % 128 < 5] = 0
save(np.array((150,108,70), float)*(tone[:, None]*(.8+.2*gr)*(.35+.65*h))[..., None], "T_Holz_BC.png")
save(normal(h*3+gr*.4, .6), "T_Holz_N.png"); save(np.dstack([255*h, np.full((n,n),170.), 0*h]), "T_Holz_ORM.png")

def mountains(w, h, pal, seed, sky2):
    r = np.random.default_rng(seed); t = np.linspace(0, 1, h)[:, None, None]
    im = Image.fromarray((np.array(pal[0])*(1-t)+np.array(sky2)*t).repeat(w, 1).astype(np.uint8)); d = ImageDraw.Draw(im)
    for k, c in enumerate(pal[1:]):
        y0 = h*(.38+.16*k); xs = np.arange(0, w+16, 16); ys = np.zeros(len(xs))
        for o in range(1, 7): ys += np.interp(xs/w*2**o*1.5, np.arange(200), r.uniform(-1, 1, 200))*h*.15/2**(o*.8)
        d.polygon([(0,h)]+list(zip(xs.tolist(), (y0+ys).tolist()))+[(w,h)], fill=tuple(c))
    return im
P = [([(240,150,40),(205,105,30),(120,62,35),(45,34,36)],(250,214,150)), ([(46,120,190),(225,232,240),(150,175,200),(40,58,82)],(190,220,240)),
     ([(236,238,240),(180,188,196),(110,120,130),(40,46,54)],(250,250,250)), ([(150,60,110),(230,130,120),(110,60,100),(40,30,60)],(250,190,150)),
     ([(40,150,150),(210,235,230),(90,150,160),(24,60,76)],(200,235,225)), ([(235,190,60),(240,240,235),(160,150,130),(60,54,50)],(250,235,190))]
sheet = Image.new("RGB", (512*6, 1024))
for i, (pal, s2) in enumerate(P):
    im = mountains(512, 1024, pal, 100+i, s2); d = ImageDraw.Draw(im)
    if i % 2 == 0: d.ellipse((330,110,430,210), fill=(255,255,255))
    r = np.random.default_rng(i); x = 80                                   # carved ski track
    pts = [(256+150*np.sin(k/9+i)*(k/60), 640+k*6.4) for k in range(60)]
    d.line(pts, fill=(255,255,255), width=9); d.line([(a+16,b) for a,b in pts], fill=(255,255,255), width=5)
    sheet.paste(im, (512*i, 0))
sheet.save(OUT+"T_Poster_BC.png")
pan = mountains(1536, 1024, [(70,140,205),(170,195,220),(215,226,238),(244,247,250)], 5, (205,228,244)); d = ImageDraw.Draw(pan)
r = np.random.default_rng(9)
for c in ((30,90,200),(210,40,40),(20,20,20),(30,90,200),(210,40,40)):
    x = r.integers(200,1300); pts=[(x,430)]
    for k in range(9): x += r.integers(-110,110); pts.append((x,430+62*(k+1)))
    d.line(pts, fill=c, width=8, joint="curve")
pan.save(OUT+"T_Panorama_BC.png")

# ---------------------------------------------------------------- interior set
from PIL import ImageFont
from signs import *
simple("Putz", 1024, (226,221,211), .10, .88, .25, 61, 6); simple("Polster", 512, (74,84,92), .30, .95, .9, 62, 32); simple("Blech", 1024, (158,163,168), .16, .50, .10, 63, 6)
def grid(name, n, k, joint, col, jcol, var, rough, seed, off=False):
    r=np.random.default_rng(seed); s=n//k; h=np.ones((n,n)); t=np.kron(r.uniform(1-var,1,(k,k)),np.ones((s,s)))
    for i in range(k): h[i*s:i*s+joint]=0; h[:,i*s:i*s+joint]=0
    d=fbm(n,seed+1,8,6); sp=r.random((n,n)); bc=np.array(col,float)*(t*(1-.10*d-.07*(sp>.9)))[...,None]; bc=np.where(h[...,None]>0,bc,np.array(jcol,float))
    save(bc,f"T_{name}_BC.png"); save(normal(h*3+d*.3,.5),f"T_{name}_N.png"); save(np.dstack([150+105*h,255*np.where(h>0,rough+.12*d,.9),0*h]),f"T_{name}_ORM.png")
grid("Fliesen",2048,4,5,(142,145,146),(84,85,86),.10,.30,71); grid("Decke",1024,4,4,(232,232,228),(120,120,118),.03,.9,72)
n=1024; x=np.arange(n)%64; pr=np.where(x<44,1.,0.)[None].repeat(n,0); tn=np.random.default_rng(5).uniform(.72,1.05,16)[np.arange(n)//64][None]
g2=noise(n,8,81)*.5+np.random.default_rng(6).random((1,n)).repeat(n,0)*.5
save(np.array((176,124,76),float)*(tn*(.78+.22*g2)*(.12+.88*pr))[...,None],"T_Lamellen_BC.png"); save(normal(pr*4,.6),"T_Lamellen_N.png"); save(np.dstack([80+175*pr,np.full((n,n),140.),0*pr]),"T_Lamellen_ORM.png")
yy,xx=np.mgrid[0:512,0:512]; d=np.hypot(xx%64-32,yy%64-32); st=np.clip((22-d)/5,0,1); f=fbm(512,91,8,5)
save(np.array((58,62,66),float)*(.85+.25*st-.25*f)[...,None],"T_Noppen_BC.png"); save(normal(st*3,.7),"T_Noppen_N.png"); save(np.dstack([190+65*st,255*(.72+.1*f),0*st]),"T_Noppen_ORM.png")
F=lambda s,b=True: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
at=Image.new("RGB",(COLS*CW,ROWS*CH),(40,44,50)); d=ImageDraw.Draw(at)
for i,k in enumerate(KEYS):
    t,c,a=SIGNS[k]; X0,Y0=(i%COLS)*CW,(i//COLS)*CH; d.rectangle((X0,Y0,X0+CW,Y0+CH),fill=c); cx,cy,q=X0+92,Y0+80,46; w=(255,255,255)
    if a:
        T={"<":[(-1,0),(0,-1),(0,-.35),(1,-.35),(1,.35),(0,.35),(0,1)]}; p=T["<"]
        rot={"<":lambda x,y:(x,y),">":lambda x,y:(-x,y),"^":lambda x,y:(y,x),"v":lambda x,y:(y,-x)}[a]; d.polygon([(cx+q*rot(*v)[0],cy+q*rot(*v)[1]) for v in p],fill=w)
    d.text((X0+(180 if a else CW//2),cy-4),t,font=F(96),fill=w,anchor="lm" if a else "mm")
at.save(OUT+"T_Schilder_BC.png")
sc=Image.new("RGB",(1536,512),(10,16,26)); d=ImageDraw.Draw(sc); w=(240,244,248)
d.rectangle((0,0,512,70),fill=(24,84,160)); d.text((24,35),"Nächste Abfahrten",font=F(38),fill=w,anchor="lm")
for i,(a,b,c) in enumerate((("Laax Murschetg","in 4 min",(90,210,130)),("Crap Masegn","in 7 min",(90,210,130)),("Laax Murschetg","in 16 min",w),("Crap Masegn","in 19 min",w))):
    d.text((24,130+i*88),a,font=F(32,False),fill=w,anchor="lm"); d.text((488,130+i*88),b,font=F(32),fill=c,anchor="rm"); d.line((24,172+i*88,488,172+i*88),fill=(50,62,80),width=2)
m=pan.resize((512,512)); sc.paste(m,(512,0)); d.rectangle((512,0,1024,70),fill=(24,84,160)); d.text((536,35),"Pistenplan",font=F(38),fill=w,anchor="lm")
d.rectangle((1024,0,1536,512),fill=(32,26,22)); d.text((1280,44),"Tageskarte",font=F(42),fill=(240,170,80),anchor="mm")
for i,(a,b) in enumerate((("Gerstensuppe","12.50"),("Capuns","24.00"),("Älplermagronen","22.00"),("Rösti","19.50"),("Nusstorte","8.50"),("Kaffee","4.80"))):
    d.text((1050,120+i*62),a,font=F(32,False),fill=w,anchor="lm"); d.text((1510,120+i*62),b,font=F(32),fill=w,anchor="rm")
sc.save(OUT+"T_Bildschirm_BC.png")
