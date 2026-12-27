"""Extra tileable textures for the two modern stations. Run after make_textures.py."""
import re,numpy as np
src=open("make_textures.py",encoding="utf8").read(); exec(src[:src.index("def camo(")]); exec(src[src.index("def simple("):src.index("# timber deck")].split('simple("Beton"')[0])
from PIL import Image
g=src.index("def grid("); exec(src[g:src.index('grid("Fliesen"',g)])
grid("Pflaster",2048,8,4,(176,172,164),(96,94,90),.14,.78,201)
simple("Sichtbeton",2048,(186,184,178),.16,.82,.25,210,5); simple("Kies",1024,(206,201,190),.35,.95,1.0,214,48)
# fritted white facade glass: fine dot raster fading over the height
n=1024; yy,xx=np.mgrid[0:n,0:n]; d=np.hypot(xx%16-8,yy%16-8); r=3+3.2*(.5+.5*np.cos(2*np.pi*yy/n)); dot=np.clip(r-d,0,1); f=fbm(n,220,3,5)
save(np.dstack([206+34*dot-10*f,214+28*dot-9*f,219+24*dot-8*f]),"T_Paneel_BC.png"); save(normal(f*2,.12),"T_Paneel_N.png"); save(np.dstack([np.full((n,n),255.),255*(.14+.22*dot+.06*f),0*f]),"T_Paneel_ORM.png")
for q,k_ in (("Paneel2",.955),("Paneel3",.915)): save(np.dstack([206+34*dot-10*f,214+28*dot-9*f,219+24*dot-8*f])*k_,f"T_{q}_BC.png"); save(normal(f*2,.12),f"T_{q}_N.png"); save(np.dstack([np.full((n,n),255.),255*(.14+.22*dot+.06*f),0*f]),f"T_{q}_ORM.png")
# perforated sheet: triangular lattice openings, alpha = mask
n=1024; c=128; u=xx/c; v=yy/c; a=np.abs(((u+v)%1)-.5); b=np.abs(((u-v)%1)-.5); h=np.abs((u%1)-.5); bar=np.minimum(np.minimum(.5-a,.5-b)*1.0,.5-h); solid=(bar<.085)|(yy%512<14)|(xx%512<14)
hgt=solid*1.; f=fbm(n,230,4,5); rgb=np.dstack([232-10*f,235-9*f,238-8*f]); Image.fromarray(np.dstack([rgb,solid*255.]).astype(np.uint8)).save(OUT+"T_Lochblech_BC.png")
save(normal(hgt*2,.6),"T_Lochblech_N.png"); save(np.dstack([np.full((n,n),255.),255*(.36+.1*f),np.full((n,n),60.)]),"T_Lochblech_ORM.png")
# meadow
n=2048; f=fbm(n,240,4,8); g2=fbm(n,250,40,5); r=np.random.default_rng(9); bl=np.array(Image.fromarray((r.random((n,n))*255).astype(np.uint8)).filter(ImageFilter.BoxBlur(1)).resize((n,n)),float)/255
st=(bl-bl.min())/(bl.max()-bl.min()); t=(.55*f+.45*g2)[...,None]; col=np.array((78,88,44),float)*(1-t)+np.array((122,126,72),float)*t; save(col*(.55+.75*st[...,None]),"T_Gras_BC.png"); save(normal(st*2+g2*3,1.2),"T_Gras_N.png"); save(np.dstack([140+115*st,np.full((n,n),240.),0*st]),"T_Gras_ORM.png")
# voronoi based rubble masonry and foliage
def vor(n,cells,seed,sx=1.):
    r=np.random.default_rng(seed); p=(np.stack(np.meshgrid(np.arange(cells),np.arange(cells)),-1)+r.uniform(.12,.88,(cells,cells,2))).reshape(-1,2)/cells
    best=np.full((n,n),9.); sec=np.full((n,n),9.); idx=np.zeros((n,n),int); y,x=np.mgrid[0:n,0:n]/n; R=1.8/cells
    for i,(px,py) in enumerate(p):
        dx=np.abs(x[0]-px); dx=np.minimum(dx,1-dx); dy=np.abs(y[:,0]-py); dy=np.minimum(dy,1-dy); ix=np.where(dx<R*1.3)[0]; iy=np.where(dy<R*1.3)[0]; q=np.ix_(iy,ix)
        e=np.hypot(dx[ix][None]*sx,dy[iy][:,None]); b0,s0,i0=best[q],sec[q],idx[q]; m=e<b0; sec[q]=np.where(m,b0,np.minimum(s0,e)); best[q]=np.where(m,e,b0); idx[q]=np.where(m,i,i0)
    return best*cells,sec*cells,idx,r.random(len(p))
n=1024; a,b,i,t=vor(n,14,5,.75); e=np.clip((b-a)/.16,0,1); f=fbm(n,260,12,6); tone=(.68+.34*t[i])*(.82+.25*f); save(np.array((170,160,144),float)*(tone*(.32+.68*e))[...,None],"T_Naturstein_BC.png"); save(normal(e*6+f*2,.8),"T_Naturstein_N.png"); save(np.dstack([90+165*e,np.full((n,n),225.),0*e]),"T_Naturstein_ORM.png")
a,b,i,t=vor(n,30,8); e=np.clip((b-a)/.35,0,1); k=t[i][...,None]; col=np.array((36,66,22),float)*(1-k)+np.array((112,142,52),float)*k; save(col*(.35+.75*e[...,None]),"T_Laub_BC.png"); save(normal(e*6,.9),"T_Laub_N.png"); save(np.dstack([80+175*e,np.full((n,n),190.),0*e]),"T_Laub_ORM.png")
# red-brown clinker bond
n=1024; row=yy[:n,:n]//64; xs=(xx[:n,:n]+(row%2)*64)%n; j=((yy[:n,:n]%64)<5)|((xs%128)<5); t=np.random.default_rng(3).uniform(.7,1.1,(16,8))[row,xs//128]; f=fbm(n,270,10,6)
save(np.where(j[...,None],np.array((120,108,98.)),np.array((150,66,44),float)*(t*(.8+.35*f))[...,None]),"T_Klinker_BC.png"); save(normal((~j)*3+f,.7),"T_Klinker_N.png"); save(np.dstack([255-90*j,np.full((n,n),215.),0*f]),"T_Klinker_ORM.png")
# information screens without place names of the first model
from PIL import ImageFont
F=lambda s,b=True: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s)
sc=Image.new("RGB",(1536,512),(10,16,26)); d=ImageDraw.Draw(sc); w=(240,244,248)
d.rectangle((0,0,512,70),fill=(24,84,160)); d.text((24,35),"Nächste Abfahrten",font=F(38),fill=w,anchor="lm")
for i,(a,b,c) in enumerate((("Talstation","in 4 min",(90,210,130)),("Bergstation","in 7 min",(90,210,130)),("Talstation","in 16 min",w),("Bergstation","in 19 min",w))):
    d.text((24,130+i*88),a,font=F(32,False),fill=w,anchor="lm"); d.text((488,130+i*88),b,font=F(32),fill=c,anchor="rm"); d.line((24,172+i*88,488,172+i*88),fill=(50,62,80),width=2)
m=Image.open(OUT+"T_Panorama_BC.png").convert("RGB").resize((512,512)); sc.paste(m,(512,0)); d.rectangle((512,0,1024,70),fill=(24,84,160)); d.text((536,35),"Pistenplan",font=F(38),fill=w,anchor="lm")
d.rectangle((1024,0,1536,512),fill=(32,26,22)); d.text((1280,44),"Tageskarte",font=F(42),fill=(240,170,80),anchor="mm")
for i,(a,b) in enumerate((("Gerstensuppe","12.50"),("Capuns","24.00"),("Älplermagronen","22.00"),("Rösti","19.50"),("Nusstorte","8.50"),("Kaffee","4.80"))):
    d.text((1050,120+i*62),a,font=F(32,False),fill=w,anchor="lm"); d.text((1510,120+i*62),b,font=F(32),fill=w,anchor="rm")
sc.save(OUT+"T_BildschirmNeu_BC.png")
