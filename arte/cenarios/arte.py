"""Pecas de cenario em pixel art, desenhadas por codigo na mesma grade dos personagens (pessoa = 32 px)."""
import math, random
from PIL import Image, ImageDraw

def C(h, a=255): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(a,)
INK="33283f"; LEAFINK="23402f"; WOODINK="4a2c2a"

class Art:
    def __init__(s, w, h, bg=None):
        s.im=Image.new("RGBA",(w,h),C(bg) if bg else (0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.w,s.h=w,h
    def r(s,x,y,w,h,c):
        if w>0 and h>0: s.d.rectangle((x,y,x+w-1,y+h-1),fill=C(c))
        return s
    def box(s,x,y,w,h,c,ink=INK):
        s.r(x,y,w,h,ink); s.r(x+1,y+1,w-2,h-2,c); return s
    def p(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.im.putpixel((int(x),int(y)),C(c))
    def l(s,x0,y0,x1,y1,c,w=1): s.d.line((x0,y0,x1,y1),fill=C(c),width=w)
    def e(s,x,y,w,h,c):
        if w>0 and h>0: s.d.ellipse((x,y,x+w-1,y+h-1),fill=C(c))
    def poly(s,pts,c): s.d.polygon([(round(x),round(y)) for x,y in pts],fill=C(c))
    def put(s,o,x,y):
        o=o.im if isinstance(o,Art) else o; s.im.alpha_composite(o,(int(x),int(y))) if x>=0 and y>=0 else s._clip(o,int(x),int(y))
    def _clip(s,o,x,y):
        a,b=max(0,-x),max(0,-y)
        if a<o.width and b<o.height: s.im.alpha_composite(o.crop((a,b,o.width,o.height)),(max(x,0),max(y,0)))
    def base(s,o,x,y):  # encaixa pela base central
        o=o.im if isinstance(o,Art) else o; s.put(o,round(x-o.width/2),round(y-o.height))
    def shade(s,x,y,w,h,a=60,c="1a1030"):
        o=Image.new("RGBA",(w,h),C(c,a)); s.put(o,x,y)
    def shadow(s,cx,cy,w,h,a=70):
        o=Image.new("RGBA",(w,h)); ImageDraw.Draw(o).ellipse((0,0,w-1,h-1),fill=C("1a1030",a)); s.put(o,cx-w//2,cy-h//2)

def ink(a, c=INK):
    """Contorno de 1 px em volta da silhueta."""
    im=a.im; w,h=im.size; o=Image.new("RGBA",(w+2,h+2)); m=im.getchannel("A").point(lambda v:255 if v>0 else 0)
    flat=Image.new("RGBA",(w,h),C(c))
    for dx,dy in ((0,1),(2,1),(1,0),(1,2)): o.paste(flat,(dx,dy),m)
    o.alpha_composite(im,(1,1)); r=Art(1,1); r.im=o; r.d=ImageDraw.Draw(o); r.w,r.h=o.size; return r
def flip(a):
    r=Art(1,1); r.im=a.im.transpose(Image.FLIP_LEFT_RIGHT); r.d=ImageDraw.Draw(r.im); r.w,r.h=r.im.size; return r

# ---------- letras 5x7 ----------
F={"Ç":"01111 10000 10000 10000 10000 10000 01111 00100 01100","A":"01110 10001 10001 11111 10001 10001 10001","C":"01111 10000 10000 10000 10000 10000 01111","E":"11111 10000 10000 11110 10000 10000 11111",
"G":"01111 10000 10000 10011 10001 10001 01111","I":"111 010 010 010 010 010 111","M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10101 10011 10001 10001",
"O":"01110 10001 10001 10001 10001 10001 01110","R":"11110 10001 10001 11110 10100 10010 10001","S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100",
"U":"10001 10001 10001 10001 10001 10001 01110","L":"10000 10000 10000 10000 10000 10000 11111","V":"10001 10001 10001 10001 10001 01010 00100","P":"11110 10001 10001 11110 10000 10000 10000","1":"010 110 010 010 010 010 111","2":"1110 0001 0001 0110 1000 1000 1111","3":"1110 0001 0001 0110 0001 0001 1110"}
def text(a,t,x,y,c,sh=None,gap=1):
    for ch in t:
        rows=F[ch].split()
        for j,row in enumerate(rows):
            for i,b in enumerate(row):
                if b=="1":
                    if sh: a.p(x+i,y+j+1,sh)
        for j,row in enumerate(rows):
            for i,b in enumerate(row):
                if b=="1": a.p(x+i,y+j,c)
        x+=len(rows[0])+gap
def twidth(t,gap=1): return sum(len(F[c].split()[0])+gap for c in t)-gap

# ---------- natureza ----------
GREENS=[("2f6b45","4a9156","74b865","a3d67b"),("2b6150","3f8560","63ab6e","97cf85"),("3d6e3c","5d9748","8abd58","bcdc78")]
PINKS=("9c4a72","cc6f93","eb9ab4","ffcbd5")
def foliage(w,h,seed,pal,n=9):
    """Copa em tufos: cada tufo tem sombra embaixo e luz em cima, como nuvem."""
    R=random.Random(seed); a=Art(w,h); blobs=[]
    for i in range(n):
        t=2*math.pi*i/n+R.uniform(-.25,.25); bw=int(w*R.uniform(.36,.46)); bh=int(h*R.uniform(.36,.46))
        blobs.append((w/2+math.cos(t)*w*.28,h/2+math.sin(t)*h*.27,bw,bh))
    blobs.append((w/2,h/2,int(w*.62),int(h*.62))); blobs.sort(key=lambda b:-b[1])
    for x,y,bw,bh in blobs: a.e(round(x-bw/2),round(y-bh/2),bw,bh,pal[0])
    for x,y,bw,bh in blobs:
        a.e(round(x-bw/2),round(y-bh/2),bw,round(bh*.9),pal[0]); a.e(round(x-bw/2+1),round(y-bh/2),bw-2,round(bh*.80),pal[1])
        if y<h*.68: a.e(round(x-bw*.36),round(y-bh*.44),round(bw*.62),round(bh*.48),pal[2])
        if y<h*.45: a.e(round(x-bw*.26),round(y-bh*.40),round(bw*.34),max(2,round(bh*.20)),pal[3])
    px=a.im.load()
    for _ in range(w*h//34):   # folhinhas em v
        x,y=R.randrange(2,w-3),R.randrange(2,h-3)
        if px[x,y][3] and px[x+2,y][3] and px[x+1,y+1][3]:
            k=[C(c) for c in pal].index(px[x,y]) if px[x,y] in [C(c) for c in pal] else 1; c=pal[min(k+1,3)] if y<h*.6 else pal[max(k-1,0)]
            a.p(x,y,c); a.p(x+2,y,c); a.p(x+1,y+1,c)
    return a
def tree(seed,w=54,h=48,pal=0,trunk=14,fruit=None):
    R=random.Random(seed); c=ink(foliage(w,h,seed,GREENS[pal] if isinstance(pal,int) else pal),LEAFINK if isinstance(pal,int) else "6b3154")
    a=Art(c.w,c.h+trunk-6); x=a.w//2; y0=c.h-12
    t=Art(16,trunk+8); t.r(5,0,6,trunk+6,"7d5038"); t.r(5,0,2,trunk+6,"9c6b48"); t.r(9,0,2,trunk+6,"5d3a30"); t.r(3,trunk+4,10,2,"7d5038"); t.r(2,trunk+6,3,1,"5d3a30"); t.r(11,trunk+6,3,1,"5d3a30")
    t=ink(t,WOODINK); a.put(t.im.crop((0,0,18,a.h-y0)),x-9,y0); a.put(c,0,0)
    if fruit:
        for _ in range(7):
            q,z=R.randrange(8,w-8),R.randrange(10,h-10); a.r(q,z,2,2,fruit)
    return a
def bush(seed,w=26,h=18,pal=0,flowers=None):
    R=random.Random(seed); f=foliage(w,h,seed,GREENS[pal],6)
    if flowers:
        for _ in range(w//5):
            x,y=R.randrange(4,w-5),R.randrange(3,h-6); flower(f,x,y,R.choice(flowers))
    return ink(f,LEAFINK)
def flower(a,x,y,c,m="ffe28a"):
    for dx,dy in ((0,-1),(-1,0),(1,0),(0,1)): a.p(x+dx,y+dy,c)
    a.p(x,y,m)
FL=["f7a1b5","fff1ea","ffcf66","c7a2ea","f2746f"]
def grass(a,x,y,w,h,seed,tones=("7fbb63","8fc96e","6ba656")):
    R=random.Random(seed); a.r(x,y,w,h,tones[0])
    for _ in range(w*h//420):
        q,z,k=x+R.randrange(w),y+R.randrange(h),R.randrange(8,26); o=Art(k,k//2); o.e(0,0,k,k//2,tones[1]); 
        o.im=o.im.crop((0,0,min(k,x+w-q),min(k//2,y+h-z))); a.put(o,q,z)
    for _ in range(w*h//90):
        q,z=x+R.randrange(1,max(2,w-3)),y+R.randrange(2,max(3,h-1)); c=R.choice((tones[2],tones[2],tones[1]))
        a.p(q,z,c); a.p(q,z-1,c); a.p(q+2,z,c); 
        if R.random()<.4: a.p(q+1,z-1,c)
    for _ in range(w*h//1500): flower(a,x+R.randrange(3,max(4,w-3)),y+R.randrange(3,max(4,h-3)),R.choice(FL[:4]))
def rock(w,h,seed=0):
    a=Art(w,h); a.e(0,0,w,h,"8a8497"); a.e(1,0,w-2,h-2,"a9a4b3"); a.e(2,1,max(2,w//2),max(2,h//2),"cac6cf"); return ink(a,"4b4358")
def flowerbed(seed,w=40,h=12):
    R=random.Random(seed); a=Art(w,h+4)
    for i in range(w//3):
        x=2+i*3+R.randrange(2); y=R.randrange(4,h); a.l(x,y,x,h+2,"4a9156"); a.p(x-1,h+1,"74b865"); a.p(x+1,h,"74b865")
        if x<w-2: flower(a,x,y,R.choice(FL))
    return a

# ---------- mobiliario urbano ----------
def lamp(h=54):
    a=Art(15,h); x=7
    a.r(x-1,14,3,h-17,"4b4863"); a.r(x-1,14,1,h-17,"6f6c8a"); a.r(x-3,h-5,7,2,"4b4863"); a.r(x-4,h-3,9,3,"3a3750"); a.r(x-2,24,5,2,"6f6c8a")
    a.poly([(3,5),(11,5),(10,13),(4,13)],"ffd98a"); a.r(6,6,3,6,"fff6d0"); a.r(2,4,11,1,"3a3750"); a.r(4,2,7,2,"4b4863"); a.r(6,0,3,2,"4b4863"); a.r(4,13,7,1,"3a3750")
    a.l(3,5,4,12,"3a3750"); a.l(11,5,10,12,"3a3750"); return ink(a)
def bench(w=34):
    a=Art(w,18)
    for y,c in ((0,"c98a55"),(3,"b57646"),(8,"d69b62")): a.r(1,y,w-2,2 if y<8 else 3,c); a.r(1,y+(1 if y<8 else 2),w-2,1,"8f5a3a")
    for x in (3,w-5): a.r(x,0,2,16,"4b4863"); a.r(x-1,16,4,1,"3a3750")
    return ink(a,WOODINK)
def sign(t,w=None):
    w=w or twidth(t)+10; a=Art(w,26); a.r(w//2-2,12,4,14,"7d5038"); a.r(0,0,w,14,"b57646"); a.r(0,0,w,2,"d69b62"); a.r(0,12,w,2,"8f5a3a"); text(a,t,(w-twidth(t))//2,3,"fff1cf","6b3f2e"); return ink(a,WOODINK)
def pot(seed=1,kind="palm"):
    R=random.Random(seed); a=Art(26,34)
    if kind=="palm":
        for i in range(9):
            t=math.radians(-160+i*17.5); n=R.randrange(10,14)
            for k in range(n):
                x=13+math.cos(t)*k; y=20+math.sin(t)*k*1.15+(k*k)*.045; a.r(round(x),round(y),2,2,"4a9156" if i%2 else "74b865"); a.p(round(x),round(y),"a3d67b" if k>n-4 else "4a9156")
    else:
        a.put(foliage(22,18,seed,GREENS[0],6),2,4)
        for i in range(6): flower(a,6+R.randrange(15),8+R.randrange(10),kind)
    a.poly([(7,21),(19,21),(17,33),(9,33)],"c56b4d"); a.r(6,20,15,3,"dc8560"); a.r(9,24,2,8,"dc8560"); return ink(a,WOODINK)
def stanchion():
    a=Art(7,24); a.r(3,3,2,18,"e0b45c"); a.r(2,0,4,4,"ffd98a"); a.r(1,21,6,2,"a97838"); return ink(a,WOODINK)

# ---------- construcao ----------
def tiles(a,x,y,w,h,c=("b5503f","cf6a4c","8f3a38")):
    """Telhado de barro em fileiras."""
    a.r(x,y,w,h,c[0])
    for j in range(0,h,5):
        for i in range(-(j//5%2)*3,w,6):
            for k in range(5):
                q=x+i+k
                if x<=q<x+w: a.p(q,y+j,c[1]); a.p(q,y+j+1,c[1]) if k in(1,2,3) and j+1<h else None
            if x<=x+i+5<x+w: a.r(x+i+5,y+j,1,min(4,h-j),c[2])
        if j+4<h: a.r(x,y+j+4,w,1,c[2])
def bricks(a,x,y,w,h,c,d,sp=(8,4)):
    a.r(x,y,w,h,c)
    for j in range(0,h,sp[1]):
        a.r(x,y+j+sp[1]-1,w,1,d) if j+sp[1]-1<h else None
        for i in range((j//sp[1]%2)*(sp[0]//2),w,sp[0]): a.r(x+i,y+j,1,min(sp[1],h-j),d)
def planks(a,x,y,w,h,c=("b98055","a8714b","8a5840"),ph=7,seed=3):
    R=random.Random(seed)
    for j in range(0,h,ph):
        a.r(x,y+j,w,min(ph,h-j),R.choice(c[:2])); a.r(x,y+j,w,1,c[2])
        q=R.randrange(10,40)
        while q<w: a.r(x+q,y+j,1,min(ph,h-j),c[2]); q+=R.randrange(28,60)
def stones(a,x,y,w,h,c=("d9bf9d","cdb08e","a98a72"),sw=18,sh=12,seed=5):
    R=random.Random(seed)
    for j in range(0,h,sh):
        off=(j//sh%2)*(sw//2)
        for i in range(-off,w,sw):
            x0=max(0,i); x1=min(w,i+sw); a.r(x+x0,y+j,x1-x0,min(sh,h-j),R.choice((c[0],c[0],c[1]))); a.r(x+x0,y+j,x1-x0,1,c[2]); 
            if i>=0: a.r(x+i,y+j,1,min(sh,h-j),c[2])
def window(w=20,h=22,glass=("ffdf94","fff3c9"),frame="f2e6d2",curtain=True):
    a=Art(w,h); a.r(0,0,w,h,frame); a.r(2,2,w-4,h-4,glass[0]); a.r(2,2,w-4,3,glass[1]); 
    if curtain: a.poly([(2,2),(7,2),(2,h-5)],"fff8ea"); a.poly([(w-3,2),(w-8,2),(w-3,h-5)],"fff8ea")
    a.r(w//2-1,2,2,h-4,frame); a.r(2,h//2,w-4,1,frame); a.r(-1,h-2,w+2,2,"cdb9a4"); return ink(a)
def door(w=24,h=42,c=("8a5238","a4683f","6a3b30"),knob=True):
    a=Art(w,h); a.r(0,0,w,h,c[0]); a.r(2,2,w-4,h-2,c[1])
    for x in (4,w//2+1): a.box(x,5,w//2-5,h//2-7,c[0],c[2]); a.box(x,h//2+2,w//2-5,h//2-6,c[0],c[2])
    if knob: a.r(w-5,h//2,2,2,"ffd98a")
    return ink(a,WOODINK)
def arch(w=34,h=48,inside="1c1428",stone=("e6d0ae","c9ad8b")):
    a=Art(w,h); a.e(0,0,w,w,stone[0]); a.r(0,w//2,w,h-w//2,stone[0]); 
    for i in range(0,h-w//2,7): a.r(0,w//2+i,4,1,stone[1]); a.r(w-4,w//2+i,4,1,stone[1])
    a.e(4,4,w-8,w-8,inside); a.r(4,w//2,w-8,h-w//2,inside); a.r(w//2-2,0,5,5,stone[1]); return ink(a)
def column(h=60,w=12,c=("f3e6cf","d8c3a4","b89c82")):
    a=Art(w+4,h); a.r(2,4,w,h-8,c[0]); a.r(2+w//2,4,2,h-8,c[1]); a.r(w-1,4,3,h-8,c[1]); a.r(4,4,1,h-8,"fffaf0"); a.r(0,0,w+4,4,c[0]); a.r(0,3,w+4,1,c[2]); a.r(0,h-4,w+4,4,c[1]); a.r(0,h-4,w+4,1,c[0]); return ink(a)
def wall_lamp():
    a=Art(9,16); a.r(3,0,3,2,"a97838"); a.r(1,2,7,2,"e0b45c"); a.r(2,4,5,8,"ffd98a"); a.r(3,5,2,5,"fff6d0"); a.r(1,12,7,2,"e0b45c"); a.r(3,14,3,2,"a97838"); return ink(a,WOODINK)
def frame(w,h,fill="2a2233"):
    a=Art(w,h); a.r(0,0,w,h,"e0b45c"); a.r(0,0,w,1,"ffe6a3"); a.r(0,0,1,h,"ffe6a3"); a.r(2,2,w-4,h-4,"a97838"); a.r(3,3,w-6,h-6,fill)
    for x in (0,w-3):
        for y in (0,h-3): a.r(x,y,3,3,"ffe6a3")
    return ink(a,WOODINK)

# ---------- carros ----------
def car_front(c):
    a=Art(34,30); a.r(4,22,6,8,"2b2536"); a.r(24,22,6,8,"2b2536"); a.r(1,11,32,13,c[0]); a.poly([(5,11),(8,2),(25,2),(28,11)],c[0]); a.r(8,1,18,2,c[1]); a.poly([(8,10),(10,4),(23,4),(25,10)],"bfe3ef"); a.l(13,5,11,9,"f1fbff")
    a.r(1,11,32,2,c[1]); a.r(1,21,32,3,c[2]); a.r(3,14,6,5,"fff1b8"); a.r(25,14,6,5,"fff1b8"); a.r(11,15,12,5,c[2])
    a.r(13,21,8,3,"f3f1e9"); return ink(a)
CARS={"cinza":("6d7386","8f96a8","4c5064"),"vinho":("9c3f4f","c25d66","6e2c40"),"creme":("e8d3a8","fbeecb","bb9c78")}
