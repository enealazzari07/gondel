"""Alpha card textures (leaf twigs, fir fronds, blossom) and board-marked concrete. Run after make_textures_modern.py."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
src=open("make_textures.py",encoding="utf8").read(); exec(src[:src.index("def camo(")])
r=np.random.default_rng(5); N=2048
def card(name,bg,draw):
    im=Image.new("RGB",(N,N),bg); a=Image.new("L",(N,N),0); draw(ImageDraw.Draw(im),ImageDraw.Draw(a)); im=im.resize((1024,1024),Image.LANCZOS); a=a.resize((1024,1024),Image.LANCZOS)
    c=np.dstack([np.array(im),np.array(a)]).astype(np.uint8); Image.fromarray(c).save(OUT+f"T_{name}_BC.png")
def leaf(d,m,x,y,ang,L,wd,col):
    p=[];q=[]
    for k in range(9):
        t=k/8; w=wd*L*math.sin(math.pi*t**.8)*(1-.25*t); c,s=math.cos(ang),math.sin(ang); bx,by=x+c*L*t,y+s*L*t; p.append((bx-s*w,by+c*w)); q.append((bx+s*w,by-c*w))
    f=lambda k:tuple(int(min(255,v*k)) for v in col); d.polygon(p+q[::-1],fill=f(1)); d.polygon(p+[(x+c*L,y+s*L),(x,y)],fill=f(.84)); d.line([(x,y),(x+c*L,y+s*L)],fill=f(1.28),width=5); m.polygon(p+q[::-1],fill=255)
def twig(cols,n=62,L0=250):
    def go(d,m):
        def st(x,y,a,L,w):
            pts=[(x,y)]
            for k in range(8): a+=r.uniform(-.12,.12); x+=math.cos(a)*L/8; y+=math.sin(a)*L/8; pts.append((x,y))
            d.line(pts,fill=(82,66,44),width=w); m.line(pts,fill=255,width=w); return pts,a
        main,_=st(N/2,N-10,-math.pi/2,N*.78,16); S=[main]
        for i in range(2,8):
            for s in (-1,1): S.append(st(*main[i],-math.pi/2+s*r.uniform(.6,1.1),N*r.uniform(.24,.40)*(1-.05*i),8)[0])
        LV=[]
        for p in S:
            for k in range(1,len(p)):
                a=math.atan2(p[k][1]-p[k-1][1],p[k][0]-p[k-1][0])
                for s in (-1,1): LV.append((*p[k],a+s*r.uniform(.4,1.2)))
            LV.append((*p[-1],a))
        r.shuffle(LV)
        for x,y,a in LV: leaf(d,m,x,y,a,L0*r.uniform(.6,1.05),r.uniform(.24,.32),np.array(cols[r.integers(len(cols))])*r.uniform(.75,1.15))
    return go
card("Zweig",(70,92,34),twig([(146,164,74),(164,180,88),(126,148,64),(186,196,108)]))
card("Zweig2",(60,84,40),twig([(112,136,68),(130,154,80),(98,122,60),(150,168,94)],L0=200))
def frond(d,m):
    def nd(x,y,a,L,k):
        for s in (-1,1):
            b=a+s*r.uniform(.6,1.0); c=tuple(int(v*k) for v in (92,112,72)); e=(x+math.cos(b)*L,y+math.sin(b)*L); d.line([(x,y),e],fill=c,width=7); m.line([(x,y),e],fill=255,width=7)
    def br(x,y,a,L,w,sub):
        n=int(L/9)
        for k in range(n):
            t=k/n; X_,Y_=x+math.cos(a)*L*t,y+math.sin(a)*L*t+ (t*t*40 if sub else 0)
            nd(X_,Y_,a,44*(1-.35*t),r.uniform(.55,1.05)+.35*t); d.line([(X_,Y_),(X_+math.cos(a)*10,Y_+math.sin(a)*10)],fill=(74,56,38),width=w); m.line([(X_,Y_),(X_+math.cos(a)*10,Y_+math.sin(a)*10)],fill=255,width=w)
    for k in range(17):
        t=k/17; y=N*(.95-.86*t); L=N*.46*(1-t)**.75*r.uniform(.8,1.05)+70
        for s in (-1,1): br(N/2,y+r.uniform(-20,20),-math.pi/2+s*r.uniform(.8,1.05),L,8,True)
    br(N/2,N-5,-math.pi/2,N*.95,14,False)
card("Tanne",(44,64,38),frond)
def blossom(d,m):
    twig([(82,108,48),(98,124,56)],L0=170)(d,m)
    for _ in range(95):
        x,y=r.normal(N/2,N*.2),r.normal(N*.45,N*.2)
        for _ in range(26): a=r.uniform(0,6.3); q=r.uniform(0,70); X_,Y_=x+q*math.cos(a),y+q*math.sin(a)*.7; s=r.uniform(9,17); c=int(r.uniform(205,250)); d.ellipse((X_-s,Y_-s,X_+s,Y_+s),fill=(c,c,int(c*.93))); m.ellipse((X_-s,Y_-s,X_+s,Y_+s),fill=255)
card("Bluete",(140,150,110),blossom)
def bark(d,m):
    pass
n=1024; f=fbm(n,300,6,6); g=fbm(n,301,24,5); yy,xx=np.mgrid[0:n,0:n]; b=np.abs(np.sin((xx/n*2*np.pi*9)+f*7))**.6*.7+g*.3; save(np.array((108,94,78),float)*(.35+.75*b)[...,None],"T_Rinde_BC.png"); save(normal(b*8,.9),"T_Rinde_N.png"); save(np.dstack([120+135*b,np.full((n,n),232.),0*b]),"T_Rinde_ORM.png")
# architectural concrete: 6 m tile, panels 3.0 x 1.5 m with joints, tie holes and cloudy tone per panel
n=2048; yy,xx=np.mgrid[0:n,0:n]; pw,ph=n//2,n//4; f=fbm(n,310,4,8); g=fbm(n,311,40,5); t=r.uniform(-1,1,(4,2))[yy//ph,xx//pw]; j=np.minimum(np.minimum(xx%pw,pw-xx%pw),np.minimum(yy%ph,ph-yy%ph)); jo=np.clip(1-j/3.,0,1)
h=np.zeros((n,n))
for hx in (.14,.5,.86):
    for hy in (.25,.75): h=np.maximum(h,np.clip(9-np.hypot(xx%pw-hx*pw,yy%ph-hy*ph),0,1))
pore=np.clip((fbm(n,312,150,3)-.74)*6,0,1); stre=fbm(n,313,3,4)
k=1+.045*t+.16*(f-.5)+.07*(g-.5)-.5*jo-.55*h-.12*pore-.05*stre; save(np.array((186,183,176),float)*k[...,None],"T_Sichtbeton_BC.png"); save(normal(-6*jo-9*h-.5*pore+g*.8,.7),"T_Sichtbeton_N.png"); save(np.dstack([255*(1-.5*jo-.6*h),255*(.62+.2*f),0*f]),"T_Sichtbeton_ORM.png")
