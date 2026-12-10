"""Familia (mesmo capricho do casal) e figurantes, a partir do corpo e das poses de desenhar.py.
Uso: python gente.py <pasta de saida>"""
import sys, random
from PIL import Image
import desenhar as d
from desenhar import rect, CELL, ROWS
BASE=dict(d.P); HEADS={k:getattr(d,k) for k in ("HIM_F","HIM_S","HIM_B","HER_F","HER_S","HER_B")}
ORIG={k:getattr(d,k) for k in ("front","back","side","sit")}
ALL=ROWS+["clap"]
SKIN={"clara":("ffe1c9","f2a49c","ead2b4"),"media":("f0c39c","e08f80","d8a680"),"morena":("c98f68","b86a58","a8724f"),"negra":("8f5f43","8a4038","744b35")}
HAIR={"preto":("2b2633","4a4458","1f1b27"),"castanho":("5d3a2c","835540","45291f"),"ruivo":("a8472f","d0694a","7d3322"),"loiro":("e9b551","fbdc88","b07430"),"claro":("f3d27a","fff0b4","c79a48"),"grisalho":("9d9ba8","c8c7d0","74727f"),"branco":("d9d8df","ffffff","a5a3b0")}

def him(hair,skin,shirt,pants,shoes=("4b4a5c","cfd3dc"),glasses=False,beard=False):
    h,l,k=HAIR[hair]; c,n,_=SKIN[skin]
    p={"a":l,"b":h,"B":BASE["B"] if beard is True else (beard or c),"c":c,"n":n,"t":shirt[0],"T":shirt[1],"i":pants[0],"I":pants[1],"e":shoes[0],"E":shoes[1]}
    p["g"]="57536a" if glasses else c
    return p
def her(hair,skin,top,skirt,shoes="a8623f",glasses=False,flowers=False):
    h,l,k=HAIR[hair]; c,n,o=SKIN[skin]
    p={"K":h,"L":l,"D":k,"m":c,"n":n,"O":o,"o":top,"s":skirt[0],"S":skirt[1],"k":shoes,"G":"c8953f" if glasses else c}
    if not flowers: p.update({"r":top,"u":top,"z":top})
    if hair in("preto","castanho"): p["J"]="1f1b27" if hair=="preto" else "3a2219"
    if hair=="ruivo": p["J"]="5d2418"
    return p

def bald(rows,view):
    """Careca no alto, com os fios so nas laterais e na nuca."""
    lim={"F":9,"S":8,"B":9}[view]; q=[[("c" if ch in "ab" and y<lim else ch) for ch in r] for y,r in enumerate(rows)]
    for y,r in enumerate(q):       # some a linha da franja
        for x,ch in enumerate(r):
            if ch=="#" and 5<=y<=10 and 0<x<21 and all(q[y+b][x+a] not in "." for a,b in ((1,0),(-1,0),(0,1),(0,-1))): q[y][x]="c"
    for x,y in ((6,3),(7,2),(8,2),(6,4)): q[y][x]="w" if view!="B" else q[y][x]
    side={"F":[(x,y) for y in range(7,14) for x in ((2,3) if y<12 else (2,))]+[(21-x,y) for y in range(7,14) for x in ((2,3) if y<12 else (2,))],
          "S":[(x,y) for y in range(7,15) for x in range(2,7 if y<11 else 6)],"B":[(x,y) for y in range(8,15) for x in range(3,19)]}[view]
    for x,y in side:
        if q[y][x] not in ".#": q[y][x]="b"
    return ["".join(r) for r in q]
# enfeites: funcao(f, vista) chamada depois do corpo pronto
def moustache(f,view,c="E"):
    if view=="F":
        for x in (8,9,12,13): f.put(x,14,c)
        f.put(10,13,c); f.put(11,13,c); f.put(7,15,c); f.put(14,15,c)
    if view=="S":
        for x in (14,15,16,17): f.put(x,13,c)
        f.put(13,14,c)
def vasco(f,view):
    """Camisa do Vasco: preta, faixa branca na diagonal e cruz de malta vermelha."""
    band={"F":[(14-i,18+i) for i in range(5)],"T":[(14-i,18+i) for i in range(5)],"B":[(7+i,18+i) for i in range(5)],"S":[(12-i,18+i) for i in range(5)]}[view]
    for x,y in band:
        for k in ((0,1,2) if view!="S" else (0,1)):
            if 6<=x-k<=15: f.put(x-k,y,"w")
    if view in "FT":
        for x,y in ((12,19),(11,20),(12,20),(13,20),(12,21)): f.put(x,y,"R")
def plump(f):
    """Corpo mais cheio: abre o tronco, a saia e os bracos, sem mexer na cabeca."""
    px=dict(f.px); f.px.clear()
    for (x,y),c in px.items():
        k=2 if y-f.dy>=18 else 0; f.px[(x-k if x<=10 else x+k,y)]=c
        if x==10:
            for i in range(-2,2): f.px[(11+i,y)]=c
def belly(f,view):
    """Barriguinha e bochechas."""
    if view in "FT":
        for x in (5,16): f.put(x,15,"n")
def apron(c="w"):
    def fn(f,view):
        if view in "FT":
            for y in range(19,25 if view=="F" else 22):
                for x in range(8,14): f.put(x,y,c)
            for x in range(9,13): f.put(x,22 if view=="F" else 21,"E")
    return fn
def vest(f,view):
    if view in "FT":
        for y in range(19,23):
            for x in (7,8,13,14): f.put(x,y,"b")
        f.put(10,19,"x"); f.put(11,19,"x"); f.put(9,18,"x"); f.put(12,18,"x")
def bun(f,view):
    """Coque no alto da cabeca."""
    x={"F":8,"B":8,"S":4}[view if view!="T" else "F"]; p=rect(x,-3,x+5,1,"K"); [p.pop(k) for k in ((x,-3),(x+5,-3))]; p[(x+1,-2)]=p[(x+2,-2)]="L"; f.part(p)
    for a in range(x-1,x+7): f.put(a,2,"D")
def ribbon(f,view):
    """Lacinho no cabelo."""
    if view in "FT":
        for x,y in ((15,2),(16,3),(15,4),(19,2),(18,3),(19,4),(17,3)): f.put(x,y,"h")
        f.put(17,3,"v")
def chef_hat(f,view):
    p={}
    for y,(a,b) in zip(range(-5,3),((6,15),(5,16),(4,17),(4,17),(4,17),(5,16),(5,16),(5,16))):
        for x in range(a,b+1): p[(x,y)]="w" if y<0 or x%3 else "E"
    f.part(p)
def cane(f,x,y):
    f.part({**{(x+1,k):"k" for k in range(y,30)},(x,y-1):"k",(x+1,y-1):"k",(x-1,y):"k"})
def tray(f,x,y):
    f.part(rect(x-1,y+2,x+6,y+2,"E")); f.part({**rect(x+1,y,x+4,y,"D"),**rect(x+1,y-2,x+4,y-2,"K"),**rect(x+1,y-1,x+4,y-1,"u")})

def clap(who,t):
    k=(0,1,2,1,0,1,2,1)[t]; g=(4,2,0,2,4,2,0,2)[t]
    return d.front(who,"smile","open" if t in(2,3,6,7) else "smile",body=(0,0,1,0,0,0,1,0)[t],
        arms={-1:[(4,18),(3,20),(9-g//2,18)],1:[(16,18),(17,20),(11+g//2,18)]},over=(-1,1),sway=(0,0,1,1,0,0,-1,-1)[t])

def person(body,pal,deco=None,heads=None,prop=None,long=True,wide=False):
    """Desenha a folha de uma pessoa: corpo 'ele' ou 'ela', paleta, enfeites e cabeca propria."""
    d.P.clear(); d.P.update(BASE); d.P.update(pal)
    for k,v in HEADS.items(): setattr(d,k,(heads or {}).get(k,v))
    deco=deco or []; d.LONG=long; head,arm=d.head,d.arm
    if wide:      # a cabeca entra depois do corpo ja alargado; bracos por cima acompanham
        def head2(f,view,dy=0,dx=0):
            f.px={(x,y):c for (x,y),c in f.px.items()}; plump(f); f.wide=True; head(f,view,dy,dx)
        def arm2(f,pts,over=False):
            if getattr(f,"wide",False): s=-2 if pts[0][0]<10 else 2; pts=[(x+(s if i<2 else s//2),y) for i,(x,y) in enumerate(pts)]
            arm(f,pts)
        d.head,d.arm=head2,arm2
    def wrap(name,view):
        fn=ORIG[name]
        def call(who,*a,**k):
            if name=="side" and prop and k.get("prop") is None: k["prop"]=prop
            f=fn(who,*a,**k)
            for g in deco: g(f,view)
            if prop is cane and name=="front" and not k.get("over"): cane(f,19,20)
            if prop is cane and name=="back": cane(f,19,20)
            return f
        return call
    for n,v in (("front","F"),("back","B"),("side","S"),("sit","T")): setattr(d,n,wrap(n,v))
    R=d.frames(body); R["clap"]=[clap(body,t) for t in range(8)]
    s=Image.new("RGBA",(CELL*8,CELL*len(ALL)))
    for r,n in enumerate(ALL):
        for t,f in enumerate(R[n]): s.paste(f.image(),(t*CELL,r*CELL))
    for k,v in ORIG.items(): setattr(d,k,v)
    d.head,d.arm=head,arm
    for k,v in HEADS.items(): setattr(d,k,v)
    d.P.clear(); d.P.update(BASE); d.LONG=True; return s

def head_deco(fn):
    """Enfeite que acompanha a cabeca (desce 4 px quando sentado)."""
    def g(f,view):
        fn(f,"F" if view=="T" else view)
    return g
def him_heads(fn): return {"HIM_F":fn(HEADS["HIM_F"],"F"),"HIM_S":fn(HEADS["HIM_S"],"S"),"HIM_B":fn(HEADS["HIM_B"],"B")}

GREY={"b":HAIR["branco"][0],"a":HAIR["branco"][1]}
FAMILY={
 # quem bateu a cabeca na parede: cabelo preto e vestido vinho
 "vinho":("ela",her("preto","clara","b14a78",("94385f","6e2746"),"5b3c52"),[bun,belly],None,None,False,True),
 # careca de bigode, camisa azul
 "careca":("ele",him("branco","clara",("6f93a8","90b2c4"),("5a5b70","474859")),[head_deco(moustache)],him_heads(bald),None),
 # grisalho, camisa bege
 "grisalho":("ele",him("grisalho","clara",("b39a78","cfb994"),("5a5b70","474859"),glasses=True),[],None,None),
 # senhor da bengala
 "bengala":("ele",him("branco","clara",("7c785b","9a9674"),("4c4853","3b3841")),[head_deco(moustache)],None,cane),
 # loira de vestido lilas
 "lilas":("ela",her("claro","clara","a891d0",("8e79b8","6f5c98"),"765e9f"),[ribbon],None,None,False),
 # torcedor do Vasco, barba escura
 "vasco":("ele",him("preto","media",("26242e","3b3846"),("4a5468","394152"),beard="3a2c30"),[vasco],None,None)}
STAFF={
 "cozinheiro":("ele",him("castanho","media",("f3f1ec","ffffff"),("4c4853","3b3841")),[apron("w"),chef_hat],None,None),
 "atendente":("ela",her("ruivo","clara","7d5592",("43364b","33283a"),"33283a",glasses=True),[],None,None),
 "garcom":("ele",him("preto","clara",("f3f1ec","ffffff"),("34313e","28262f")),[vest],None,None)}
def crowd():
    """Figurantes simples: so mudam cores, cabelo e pele."""
    R=random.Random(11); out={}; tops=("cf769b","6899c9","7daf82","b98bd2","d6a14f","65b5bc","d8636a","8f8a6a"); darker=lambda h:"%02x%02x%02x"%tuple(int(int(h[i:i+2],16)*.78) for i in(0,2,4)); lighter=lambda h:"%02x%02x%02x"%tuple(min(255,int(int(h[i:i+2],16)*1.18)) for i in(0,2,4))
    H=("castanho","preto","ruivo","loiro","grisalho"); S=("clara","morena","media","negra")
    for i in range(10):
        c=tops[i%8]; h=H[(i*2+i//5)%5]; s=S[(i+i//4)%4]
        if i%2==0: b=tops[(i+3)%8]; out[f"p{i}"]=("ela",her(h,s,"fff3d9" if i%4 else lighter(c),(b,darker(b))),[],None,None)
        else: out[f"p{i}"]=("ele",him(h,s,(c,lighter(c)),(("4a5a78","394660"),("6a5a4a","54473a"))[i//2%2],glasses=i%3==0,beard=darker(HAIR[h][0]) if i%4==1 else False),[],None,None)
    return out

def dog():
    """Golden correndo (linha 0) e sentado abanando o rabo (linha 1)."""
    from PIL import ImageDraw
    W,H=40,32; s=Image.new("RGBA",(W*8,H*2)); C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,); A,B,D,E,K="e6b964","f7d997","b57d37","c79242","3b2c26"
    def outline(im):
        o=Image.new("RGBA",im.size); m=im.load(); n=o.load()
        for y in range(H):
            for x in range(W):
                if m[x,y][3]: n[x,y]=m[x,y]
                elif any(0<=x+a<W and 0<=y+b<H and m[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))): n[x,y]=C("6b4326")
        return o
    for t in range(8):
        im=Image.new("RGBA",(W,H)); g=ImageDraw.Draw(im); e=lambda x,y,w,h,c:g.ellipse((x,y,x+w-1,y+h-1),fill=C(c)); r=lambda x,y,w,h,c:g.rectangle((x,y,x+w-1,y+h-1),fill=C(c))
        a=((-4,3),(-2,1),(1,-2),(3,-4),(4,-3),(2,-1),(-1,2),(-3,4))[t]; up=(0,1,2,1,0,1,2,1)[t]; wag=(0,1,2,1,0,-1,-2,-1)[t]
        for x,k,c in ((11,a[1],E),(25,a[0],E)): g.line((x,22-up,x+k,28),fill=C(c),width=3)
        g.line((8,15-up,3,11-up+wag),fill=C(A),width=4); e(0,7-up+wag,6,6,B)
        e(6,12-up,24,12,A); e(8,12-up,18,6,B); r(10,21-up,16,2,D)
        for x,k,c in ((9,a[0],A),(27,a[1],A)): g.line((x,21-up,x+k,28),fill=C(c),width=3)
        h=up; e(23,4-h,13,13,A); e(25,4-h,9,5,B); e(31,10-h,8,6,B); r(36,10-h,3,2,K); e(22,6-h,5,10,D); r(31,8-h,2,2,K); r(32,15-h,2,3,"e8737a"); r(24,16-h,8,2,"d9434b")
        s.paste(outline(im),(t*W,0))
        im=Image.new("RGBA",(W,H)); g=ImageDraw.Draw(im); b=t//4%2
        g.line((11,26,5,24+wag),fill=C(A),width=4); e(9,13,15,16,A); e(18,14,9,14,B); r(18,24,3,5,A); r(23,24,3,5,A); e(10,23,10,6,E)
        e(17,2+b,14,13,A); e(19,2+b,10,5,B); e(16,4+b,5,10,D); e(26,8+b,8,6,B); r(31,8+b,3,2,K); r(26,6+b,2,2,K) if t!=6 else r(25,7+b,3,1,K); r(28,13+b,2,3,"e8737a"); r(18,15+b,9,2,"d9434b")
        s.paste(outline(im),(t*W,H))
    return s
if __name__=="__main__":
    out=sys.argv[1]; n=0
    pop=d.popcorn
    for k,v in {**FAMILY,**STAFF,**crowd()}.items(): d.popcorn=tray if k=="garcom" else pop; person(*v).save(f"{out}/{k}.png"); n+=1
    for k,b in (("ele","ele"),("ela","ela")): person(b,{}).save(f"{out}/{k}.png")
    dog().save(f"{out}/golden.png"); print(n+2,"pessoas")
