"""Base dos mapas: le as areas caminhaveis do jogo, guarda pecas soltas e luzes."""
import re, random, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
from arte import *
PROJECT=Path(__file__).resolve().parents[2]/"jogo-museu"
GAME=PROJECT/"scripts"/"game.gd"

def _rooms():
    src=open(GAME,encoding="utf8").read(); src=src[src.index("var maps := {"):src.index("var world :=")]
    out={}
    for m in re.finditer(r'\n\t"(\w+)": ?\{(.*?)\n\t\}',src,re.S):
        b=m.group(2); g=lambda k:(re.search(r'"%s": ?\[(.*)\]'%k,b) or [0,""])[1]
        blocked=re.search(r'"blocked": ?\[(.*?)\],\n\t\t"',b,re.S)
        V=lambda t:[(float(x),float(y)) for x,y in re.findall(r'Vector2\(([\d.]+), ?([\d.]+)\)',t)]
        P=lambda t:[V(p) for p in re.findall(r'\[((?:Vector2\([^)]*\),?)+)\]',t)]
        out[m.group(1)]={"areas":[tuple(map(float,r)) for r in re.findall(r'Rect2\(([\d.]+), ?([\d.]+), ?([\d.]+), ?([\d.]+)\)',g("areas"))],
            "polys":P("["+g("polygons")+"]") if g("polygons") else [],"blocked":P(blocked[1]) if blocked else [],"obst":V(g("obstacles"))}
    return out
ROOMS=_rooms()
AMBER="ffbe69"

class Map(Art):
    def __init__(s,room,w,h,bg):
        super().__init__(w,h,bg); s.room=room; s.props=[]; s.lights=[]; s.extra={}; s.rng=random.Random(room)
        s.mask=Image.new("L",(w,h)); d=ImageDraw.Draw(s.mask); R=ROOMS[room]
        for x,y,a,b in R["areas"]: d.rectangle((x*w,y*h,(x+a)*w,(y+b)*h),fill=255)
        for p in R["polys"]: d.polygon([(x*w,y*h) for x,y in p],fill=255)
        s.free=s.mask.copy(); d=ImageDraw.Draw(s.free)
        for p in R["blocked"]: d.polygon([(x*w,y*h) for x,y in p],fill=0)
        s.grown3=s.grown(34).load()
        s.blocked=[[(x*w,y*h) for x,y in p] for p in R["blocked"]]; s.obst=[(x*w,y*h) for x,y in R["obst"]]
    def prop(s,o,x,y,wind=False,base=None):
        """Peca solta: (x,y) e o pe dela, no chao; ordena com quem anda."""
        s.props.append({"art":o,"x":round(x),"y":round(y),"wind":wind,"base":round(base if base is not None else y)})
    def light(s,x,y,r,c=AMBER,e=.9): s.lights.append([round(x,1),round(y,1),r,c,e])
    def lamp(s,x,y,r=92,e=.95):
        o=lamp(); s.prop(o,x,y); s.light(x,y-44,r,AMBER,e)
    def grown(s,n): return s.mask.filter(ImageFilter.MaxFilter(n*2+1))
    def path(s,grow,c,edge,seed=3,amp=3,tex=None):
        """Chao de passeio com borda irregular, recortado pela area caminhavel."""
        m=s.grown(grow).filter(ImageFilter.GaussianBlur(3)); R=random.Random(seed); n=Image.new("L",(s.w//7+2,s.h//7+2))
        for q in range(n.width):
            for z in range(n.height): n.putpixel((q,z),R.randrange(256))
        n=n.resize((n.width*7,n.height*7),Image.BICUBIC).crop((0,0,s.w,s.h))
        a,b=m.load(),n.load(); hard=Image.new("L",(s.w,s.h)); hp=hard.load()
        for y in range(s.h):
            for x in range(s.w): hp[x,y]=255 if a[x,y]+(b[x,y]-128)*amp/6>128 else 0
        t=Image.new("RGBA",(s.w,s.h),C(c[0])); 
        if tex: A=Art(1,1); A.im=t; A.d=ImageDraw.Draw(t); A.w,A.h=s.w,s.h; tex(A)
        else:
            for _ in range(s.w*s.h//60): t.putpixel((R.randrange(s.w),R.randrange(s.h)),C(R.choice(c[1:])))
        rim=Image.new("RGBA",(s.w,s.h),C(edge)); out=hard.filter(ImageFilter.MaxFilter(3)); lo=Image.new("L",(s.w,s.h)); lo.paste(out,(0,1)); lo=ImageDraw and Image.composite(Image.new("L",lo.size,255),lo,out)
        s.im.paste(rim,(0,0),lo); s.im.paste(t,(0,0),hard); return hard
    def wood(s,keep=(),pals=(0,1,0,2),step=(25,15),size=(44,60),floor=True,y0=-4,avoid=None):
        """Mata fechada em volta: longe do caminho vai para o fundo, perto vira peca solta."""
        R=s.rng; near=s.grown(5); nl=near.load(); ml=s.mask.load(); items=[]
        def hit(x0,y0_,x1,y1,k=3):
            t=n=0
            for y in range(int(y0_),int(y1),k):
                for x in range(int(x0),int(x1),k):
                    n+=1; t+=1 if 0<=x<s.w and 0<=y<s.h and ml[x,y] else 0
            return t/max(n,1)
        for j,y in enumerate(range(y0,s.h+46,step[1])):
            for x in range(-10+(j%2)*step[0]//2,s.w+16,step[0]):
                q,z=x+R.randrange(-4,5),y+R.randrange(-3,4)
                if any(a-14<q<a+c+14 and b<z<b+d+6 for a,b,c,d in keep): continue
                if any(a<q<a+c and b<z-30<b+d for a,b,c,d in keep): pass
                if 0<=q<s.w and 0<=z<s.h and nl[q,z]: continue
                w=R.randrange(*size); h=round(w*R.uniform(.84,.98)); t=14
                over=hit(q-w/2,z-h-t+8,q+w/2,z)
                front=any(a<q+w/2 and q-w/2<a+c and b<z-12 and z-h-t<b+d and z>b+d for a,b,c,d in keep)
                if over>.13 or front:
                    if over<.75 and R.random()<.8:
                        bw=R.randrange(20,32); o=bush(R.randrange(99),bw,round(bw*.66),R.randrange(3),R.choice((None,None,FL[:3])))
                        if hit(q-bw/2,z-bw*.66,q+bw/2,z)<.3 and not any(a<q<a+c and b<z<b+d+4 for a,b,c,d in keep): items.append((z,o,q,False,hit(q-bw/2,z-bw*.66-24,q+bw/2,z)>0))
                    continue
                items.append((z,tree(R.randrange(40),w,h,R.choice(pals),t),q,True,over>0 or hit(q-w/2,z-h-t-20,q+w/2,z)>0))
        for z,o,q,wind,loose in sorted(items,key=lambda i:i[0]):
            if loose: s.prop(o,q,z,wind)
            else: s.shadow(q,z-2,round(o.w*.8),10,70); s.base(o,q,z)
    def ground_shadow(s):
        for p in s.props: s.shadow(p["x"],p["y"]-1,round(p["art"].w*.8),max(4,min(10,p["art"].w//6)),70)
def big(t,k,c,sh=None,hi=None):
    """Letreiro grande: fonte 5x7 ampliada."""
    a=Art(twidth(t)*k+2,7*k+k); s=Art(twidth(t),8); text(s,t,0,0,c); z=s.im.resize((s.w*k,s.h*k),0)
    if sh:
        q=Art(twidth(t),8); text(q,t,0,0,sh); q=q.im.resize((s.w*k,s.h*k),0); a.put(q,1,1); a.put(q,0,1); a.put(q,1,0)
    a.put(z,0,0)
    if hi:
        for y in range(0,7*k,k):
            for x in range(z.width):
                if z.getpixel((x,y))[3] and (y==0 or not z.getpixel((x,y-1))[3]): a.p(x,y,hi)
    return a
