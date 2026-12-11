"""Desenha, pixel a pixel e quadro a quadro, as folhas de ele e ela (chibi de 32 px).
Uso: python desenhar.py <pasta de saida>. Coordenadas locais: 22x32, pes na linha 31."""
import sys
from PIL import Image, ImageDraw

CELL, OX, OY = 48, 13, 12
ROWS = ["idle_down","idle_side","idle_up","walk_down","walk_side","walk_up","sit","sit_snack","snack_side",
        "happy","laugh","love","surprised","shy","sad","wink","kiss"]
P = {  # paleta
 "#":"2f2b3d","a":"57536a","b":"3a374a","c":"f3c6a0","B":"6a4233","t":"3b3a4b","T":"525166","i":"4a6a9c","I":"38527f",
 "J":"6b3f2a","D":"c07f35","K":"e9b551","L":"fbdc88","m":"ffe1c9","n":"f2a49c","G":"dba444","g":"a58c86",
 "o":"fff3d9","O":"ead2b4","r":"d8636a","u":"5b8fd0","s":"6c9bd2","S":"4d78ad","k":"a8623f","x":"2f2b3d",
 "w":"ffffff","v":"a8474f","h":"f0627e","y":"8fd0f2","e":"4b4a5c","E":"cfd3dc","C":"fff0cf","R":"d9434b","z":"ffd98a"}

HIM_F = """......##########......
....##aaaaaabbbb##....
...#aaaaaabbbbbbbb##..
..#aaabbbbbbbbbbbbbb#.
..#aabbbbbbbbbbbbbbbb#
.#abbbbbbbbbbbbbbbbbb#
.#bbbbbbbbbbbbbbbbbb#.
.#bbb#bbbbbbbbbb##bb#.
.#bb#c#########cccbb#.
.#bb#cccccccccccccbb#.
.#bbccccccccccccccbb#.
#c#bccccccccccccccb#c#
#ccBccccccccccccccBcc#
.#cBccccccccccccccBc#.
..#BBcccccccccccBBB#..
..#BBBccccccccccBBB#..
...#BBBBBBBBBBBBBB#...
....##BBBBBBBBBB##....""".split("\n")
HIM_S = """.....##########.......
...##aaaaaabbbb##.....
..#aaaaabbbbbbbbb##...
.#aaabbbbbbbbbbbbbb#..
.#aabbbbbbbbbbbbbbbb#.
#abbbbbbbbbbbbbbbbbb#.
#bbbbbbbbbbbbbbbbbb#..
#bbbbbbbbbbbbb####b#..
#bbbbbbbbbbb##cccc#...
#bbbbbbbbbb#cccccc#...
.#bbbbb##bbcccccccc#..
.#bbbb#cc#Bcccccccc#..
..#bbb#cc#Bccccccccc#.
..#bbbb##BBccccccccc#.
...#bbbbBBBBcccccc#...
....##bBBBBBBccccc#...
......#BBBBBBBBBBB#...
.......###########....""".split("\n")
HIM_B = HIM_F[:7] + """.#bbbbbbbbbbbbbbbbbb#.
.#bbbbbbbbbbbbbbbbbb#.
.#bbbbbbbbbbbbbbbbbb#.
.#bbbbbbbbbbbbbbbbbb#.
#c#bbbbbbbbbbbbbbbb#c#
#c#bbbbbbbbbbbbbbbb#c#
.##bbbbbbbbbbbbbbbb##.
..#bbbbbbbbbbbbbbbb#..
...#bbbbbbbbbbbbbb#...
....##cccccccccc##....
......##########......""".split("\n")
HER_F = """......JJJJJJJJJ.......
....JJKKLLLLLKKJJ.....
...JKKLLLLLLLLLKKJJ...
..JKLLLKKKKKKKKKKKKJ..
.JKLLLKKKKKKKKKKKKKKJ.
.JKLLKKKKKKKKKKKKKKKJ.
JKLLKKKKKKKKDDKKKKKKKJ
JKLKKKKKKKDDmmDKKKKKKJ
JKKKKKKDDDmmmmmDKKKKKJ
JKKKKDDmmmmmmmmmDDKKKJ
JKKKDmmmmmmmmmmmmmDKKJ
JKKKDmmmmmmmmmmmmmDKKJ
JKKDmmmmmmmmmmmmmmDKKJ
JKKDmmmmmmmmmmmmmmDKKJ
JKKDmmmmmmmmmmmmmmDKKJ
.JKKDmmmmmmmmmmmmDKKJ.
.JKKKDJmmmmmmmmJDKKKJ.
..JKKKKJJJJJJJJKKKKJ..""".split("\n")
HER_S = """......JJJJJJJJJ.......
....JJKLLLLLLKKJJ.....
...JKKLLLLLLKKKKKJJ...
..JKLLLKKKKKKKKKKKKJ..
.JKLLKKKKKKKKKKKKKKKJ.
.JKLLKKKKKKKKKKKKKKKJ.
JKLLKKKKKKKKKKKDDKKKJ.
JKLKKKKKKKKKKDDmmDKJ..
JKKKKKKKKKKDDmmmmmJ...
JKKKKKKKKKDmmmmmmmJ...
JKKKKDKKKDmmmmmmmmJ...
JKKKKDKKKDmmmmmmmmmJ..
JKKKKDKKDmmmmmmmmmmJ..
.JKKKKDKDmmmmmmmmmJ...
.JKKKKKDmmmmmmmmmmJ...
.JKKKKKDmmmmmmmmmJ....
..JKKKKKJmmmmmmJJ.....
...JJJJJJJJJJJJ.......""".split("\n")
HER_B = """......JJJJJJJJJ.......
....JJKKLLLLLKKJJ.....
...JKKLLLLLLLLLKKJJ...
..JKLLLLKKKKKKKKKKKJ..
.JKLLLKKKKKKKKKKKKKKJ.
.JKLLKKKKKKKKKKKKKKKJ.
JKLLKKKKKKKKKKKKKKKKKJ
JKLKKKKKKKKKKKKKKKKKKJ
JKKKKKKKKKKKKKKKKKKKKJ
JDKKKKKKKKKKKKKKKKKKDJ
JKDDKKKKKKKKKKKKKKDDKJ
JKKKDDDKKKssKKKDDDKKKJ
JKKKKKKDDssssDDKKKKKKJ
JKKKKKLLKKssKKLLKKKKKJ
JKKKKLLKKKKKKKKLLKKKKJ
.JKKKLKKKKKKKKKKLKKKJ.
.JKKKKKKKKKKKKKKKKKKJ.
..JKKKKKKKKKKKKKKKKJ..""".split("\n")
for h in (HIM_F,HIM_S,HIM_B,HER_F,HER_S,HER_B):
    assert len(h)==18 and all(len(r)==22 for r in h), [(i,len(r)) for i,r in enumerate(h)]

class Frame:
    def __init__(s, who):
        s.px, s.who, s.dx, s.dy = {}, who, 0, 0
        s.line = "#" if who=="ele" else "J"
    def put(s, x, y, c): s.px[(x+s.dx, y+s.dy)] = c
    def part(s, pts, line=None):
        """Pinta um conjunto de pixels com contorno proprio de 1 px."""
        for (x,y) in pts:
            for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
                if (x+a,y+b) not in pts: s.put(x+a,y+b,line or s.line)
        for (x,y),c in pts.items(): s.put(x,y,c)
    def art(s, rows, x0=0, y0=0):
        for y,r in enumerate(rows):
            for x,c in enumerate(r):
                if c!=".": s.put(x+x0,y+y0,c)
    def image(s):
        im = Image.new("RGBA",(CELL,CELL))
        for (x,y),c in s.px.items():
            X,Y = x+OX,y+OY
            assert 0<=X<CELL and 0<=Y<CELL, (s.who,x,y,c)
            h=P[c]; im.putpixel((X,Y),tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,))
        return im

def rect(x0,y0,x1,y1,c): return {(x,y):c for x in range(x0,x1+1) for y in range(y0,y1+1)}
def limb(pts, w, cols):
    """Membro com largura w por pontos (x,y); cols = [(ate qual fracao, cor)]."""
    path=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(abs(x1-x0),abs(y1-y0),1)
        path+=[(round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n)) for i in range(n+1)]
    out={}
    for k,(x,y) in enumerate(path):
        f=k/max(len(path)-1,1); c=next(c for lim,c in cols if f<=lim)
        for a in range(w):
            for b in range(2): out[(x+a,y+b)]=c
    return out

# ---------- rosto ----------
EYE = (7,14)
LONG = True   # cabelo comprido nela; False deixa na altura do queixo
def eye(f, cx, kind, left):
    d = {"open":[(0,10),(0,11),(0,12)],"blink":[(-1,12),(0,12),(1,12)],"smile":[(-1,12),(0,11),(1,12)],
         "squint":[(-1,10),(0,11),(-1,12)] if left else [(1,10),(0,11),(1,12)],
         "down":[(0,11),(0,12)],"side":[(1,11),(1,12)],"wide":[(0,9),(0,10),(0,11),(0,12)],
         "heart":[(-1,10),(1,10),(-1,11),(0,11),(1,11),(0,12)],"heart2":[(-1,10),(1,10),(0,11)]}[kind]
    for x,y in d: f.put(cx+x,y,"h" if kind.startswith("heart") else "x")
def glasses_front(f):
    if f.who=="ela":   # aro redondo, dourado, 1 px
        for cx in EYE:
            for x,y in [(-1,9),(0,9),(1,9),(-2,10),(-2,11),(-2,12),(2,10),(2,11),(2,12),(-1,13),(0,13),(1,13)]: f.put(cx+x,y,"G")
        f.put(10,10,"G"); f.put(11,10,"G")
    else:              # so a parte de baixo e a ponte, discreto
        for cx in EYE:
            for x,y in [(-2,11),(-2,12),(2,11),(2,12),(-1,13),(0,13),(1,13)]: f.put(cx+x,y,"g")
        f.put(10,11,"g"); f.put(11,11,"g")
def face(f, eyes="open", mouth="smile", blush=True, brows=None):
    l,r = eyes if isinstance(eyes,tuple) else (eyes,eyes)
    glasses_front(f)
    for cx,k in ((EYE[0],l),(EYE[1],r)):   # olhos fechados pedem a lente limpa para serem lidos
        if k in ("smile","squint","blink"):
            for x in (-1,0,1): f.put(cx+x,13,skin(f))
    eye(f,EYE[0],l,True); eye(f,EYE[1],r,False)
    if blush:
        for x in ((4,5,16,17) if blush!="big" else (4,5,6,15,16,17)): f.put(x,14,"n")
    if f.who=="ele":
        for x in range(8,14): f.put(x,14,"B")
        if mouth not in ("o","sad"): f.put(7,15,"B"); f.put(14,15,"B")
    m={"smile":[(9,14,"v"),(12,14,"v"),(10,15,"v"),(11,15,"v")],"flat":[(10,15,"v"),(11,15,"v")],
       "open":[(9,14,"v"),(10,14,"w"),(11,14,"w"),(12,14,"v"),(9,15,"v"),(10,15,"r"),(11,15,"r"),(12,15,"v"),(10,16,"v"),(11,16,"v")],
       "o":[(10,14,"v"),(11,14,"v"),(10,15,"v"),(11,15,"v")],"sad":[(10,14,"v"),(11,14,"v"),(9,15,"v"),(12,15,"v")],
       "kiss":[(10,14,"r"),(11,15,"r"),(10,15,"r")],"wavy":[(9,15,"v"),(10,14,"v"),(11,15,"v"),(12,14,"v")],
       "chew":[(10,15,"v"),(11,15,"v"),(12,14,"v")]}[mouth]
    for x,y,c in m: f.put(x,y+(1 if f.who=="ele" and mouth!="open" and mouth!="smile" and y==14 else 0) if f.who=="ele" and mouth in("o","kiss") else y,c)
    if f.who=="ele" and mouth=="smile":
        for x,c in ((9,"c"),(10,"v"),(11,"v"),(12,"c")): f.put(x,15,c)
        for x in (9,12): f.put(x,14,"B")
    if brows:
        c="b" if f.who=="ele" else "D"
        for x,y in {"sad":[(5,9),(6,8),(7,8),(14,8),(15,8),(16,9)],"up":[(6,7),(7,7),(14,7),(15,7)]}[brows]: f.put(x,y,c)
def face_side(f, eyes="open", mouth="smile"):
    c = "G" if f.who=="ela" else "g"; ex=15
    if f.who=="ela": ring=[(-1,9),(0,9),(1,9),(-2,10),(-2,11),(-2,12),(2,10),(2,11),(2,12),(-1,13),(0,13),(1,13),(-3,10),(-4,10),(-5,10)]
    else: ring=[(-2,11),(-2,12),(2,11),(2,12),(-1,13),(0,13),(1,13),(-3,11),(-4,11)]
    for x,y in ring: f.put(ex+x,y,c)
    for x,y in ([(0,10),(0,11),(0,12)] if eyes=="open" else [(-1,12),(0,12),(1,12)]): f.put(ex+x,y,"x")
    f.put(12,14,"n"); f.put(13,14,"n")
    if f.who=="ele":
        for x in (14,15,16,17): f.put(x,14,"B")
        f.put(15,15,"v"); f.put(16,15,"v"); f.put(12,15,"B"); f.put(13,15,"B"); f.put(17,15,"B")
    else: f.put(15,14,"v"); f.put(16,15,"v"); f.put(17,14,"v") if False else None

# ---------- corpo ----------
def skin(f): return "c" if f.who=="ele" else "m"
def shoe(f,x,y,w=4,toe=0):
    p=rect(x,y,x+w-1,y+1,"e" if f.who=="ele" else "k")
    if f.who=="ele":
        for i in range(w): p[(x+i,y+1)]="E"
    f.part(p)
def leg_front(f, side, lift=0, inward=0, back=False):
    x = (7 if side<0 else 12)-side*inward if f.who=="ele" else (7 if side<0 else 12)-side*inward
    c = "i" if f.who=="ele" else "m"
    f.part(rect(x,25,x+2,28-lift,c) if f.who=="ele" else rect(x+(0 if side<0 else 1),26,x+(1 if side<0 else 2),28-lift,c))
    if f.who=="ele" and lift==0: f.put(x+(0 if side<0 else 2),27,"I")
    shoe(f, x-(1 if side<0 else 0), 29-lift, 4)
def torso_front(f, back=False, sway=0):
    if f.who=="ele":
        p=rect(6,18,15,22,"t"); p.update(rect(6,23,15,25,"i"))
        for x,y in ((6,19),(6,20),(7,19)): p[(x,y)]="T"
        for x in range(10,12): p[(x,25)]="I"
        f.part(p)
        for x in (7,8,9,12,13,14): f.put(x,26,"i")
        if not back:
            for x in range(9,13): f.put(x,18,"c")
    else:
        f.part(rect(7,18,14,22,"o"))
        for x in (8,9,12,13): f.put(x,18,"m") if not back else None
        if not back:
            for x,y,c in ((9,20,"r"),(8,21,"r"),(10,21,"r"),(9,21,"z"),(9,22,"r"),(12,19,"u"),(11,20,"u"),(13,20,"u"),(12,20,"z"),(12,21,"u")): f.put(x,y,c)
        skirt={}
        for y,(a,b) in zip(range(22,28),((6,15),(6,15),(5,16),(5,16),(4,17),(4,17))):
            k=sway if y>=25 else 0
            for x in range(a+k,b+k+1): skirt[(x,y)]="s"
        for x,y in ((8,24),(8,25),(8,26),(8,27),(13,24),(13,25),(13,26),(13,27)): skirt[(x+(sway if y>=25 else 0),y)]="S"
        f.part(skirt)
def arm(f, pts, over=False):
    f.part(limb(pts,2,[(0.42,"t"),(1,"c")] if f.who=="ele" else [(1,"m")]))
def locks(f, sway=0, size=8):
    """Mechas que caem na frente dos ombros."""
    for sx,s in ((3,-1),(16,1)):
        p={}
        for i,y in enumerate(range(16,16+size)):
            w=3 if i<5 else (2 if i<7 else 1); k=round(sway*i/6)
            for a in range(w):
                x=sx+a+(0 if s<0 else 3-w)+k
                p[(x,y)]="L" if a==(1 if w==3 else 0) and i in(1,2,3) else "K"
        f.part(p)
def head(f, view, dy=0, dx=0):
    f.dy+=dy; f.dx+=dx
    f.art({"eleF":HIM_F,"eleS":HIM_S,"eleB":HIM_B,"elaF":HER_F,"elaS":HER_S,"elaB":HER_B}[f.who+view])
    f.dy-=dy; f.dx-=dx
def in_head(f, dy, dx, fn, *a, **k):
    f.dy+=dy; f.dx+=dx; fn(f,*a,**k); f.dy-=dy; f.dx-=dx

REST = {-1:[(4,18),(3,20),(3,23)], 1:[(16,18),(17,20),(17,23)]}
def front(who, eyes="open", mouth="smile", blush=True, brows=None, body=0, hd=0, hx=0, lift=(0,0), arms=None, over=(),
          sway=0, inward=0, jump=0, extra=None, skirt=0):
    """Pose de frente. body: tronco desce; hd/hx: cabeca; lift: pes; over: bracos na frente da cabeca."""
    f=Frame(who); f.dy=-jump
    leg_front(f,-1,lift[0],inward); leg_front(f,1,lift[1],inward)
    f.dy+=body; torso_front(f,sway=skirt)
    A=dict(REST); A.update(arms or {})
    for s in (-1,1):
        if s not in over: arm(f,A[s])
    if who=="ela" and LONG: locks(f,sway)
    head(f,"F",hd,hx); in_head(f,hd,hx,face,eyes,mouth,blush,brows)
    for s in over: arm(f,A[s])
    if extra: extra(f)
    return f
def back(who, body=0, lift=(0,0), arms=None, sway=0, skirt=0):
    f=Frame(who); leg_front(f,-1,lift[0],back=True); leg_front(f,1,lift[1],back=True)
    f.dy+=body; torso_front(f,True,skirt); A=dict(REST); A.update(arms or {})
    for s in (-1,1): arm(f,A[s])
    head(f,"B")
    if who=="ela" and LONG:
        p={}
        for i,y in enumerate(range(17,26)):
            w=(6,6,6,6,5,5,4,3,2)[i]; k=round(sway*i/6)
            for x in range(11-w,11+w): p[(x+k,y)]="K"
        for i,(x,y) in enumerate(((7,18),(7,19),(8,20),(13,18),(13,19),(13,20),(12,21))): p[(x+round(sway*(y-17)/6),y)]="L"
        for x,y in ((10,20),(10,21),(10,22),(10,23)): p[(x+round(sway*(y-17)/6),y)]="D"
        f.part(p)
        for x in range(5,17): f.put(x,17,"K")
    return f

FOOT=[(4,0),(2,0),(0,0),(-2,0),(-4,-1),(-4,-3),(0,-3),(3,-2)]
KNEE=[(2,-1),(2,-1),(1,0),(0,0),(0,-1),(1,-1),(3,-2),(3,-2)]
HAND=[-4,-3,0,3,4,3,0,-3]
def leg_side(f, phase, far):
    fx,fy=FOOT[phase]; kx,ky=KNEE[phase]; hip=(9,25)
    c="i" if f.who=="ele" else "m"; c=("I" if f.who=="ele" else "O") if far else c
    w=3 if f.who=="ele" else 2
    f.part(limb([hip,(hip[0]+kx,27+ky),(hip[0]+fx,28+fy)],w,[(1,c)]))
    shoe(f,hip[0]+fx-(0 if w==3 else 1),29+fy,4)
def side(who, phase=None, body=0, sway=0, eyes="open", prop=None, skirt=0):
    f=Frame(who); P2=None if phase is None else (phase+4)%8
    def hand(ph):
        if ph is None: return [(9,19),(9,21),(9,23)]
        h=HAND[ph]; return [(9,19),(9+h//2,21),(9+h,23-(1 if abs(h)>=3 else 0))]
    if phase is None:
        f.part(rect(9,25,11 if who=="ele" else 10,28,"i" if who=="ele" else "m")); shoe(f,9-(0 if who=="ele" else 1),29,4)
    f.dy+=body
    arm(f,[(x+2,y) for x,y in (hand(P2) if prop is None else [(9,19),(9,21),(9,23)])])
    f.dy-=body
    if phase is not None: leg_side(f,P2,True); leg_side(f,phase,False)
    f.dy+=body
    if who=="ele":
        p=rect(7,18,13,22,"t"); p.update(rect(7,23,13,25,"i")); p[(7,19)]=p[(7,20)]="T"; f.part(p)
        for x in ((9,10,11) if phase is None else (8,9,10,11,12)): f.put(x,26,"i")
        for x in (10,11,12): f.put(x,18,"c")
    else:
        f.part(rect(8,18,13,22,"o"))
        for x,y,c in ((12,19,"u"),(12,21,"r"),(11,20,"z"),(13,20,"r"),(10,19,"m"),(11,18,"m"),(10,18,"m")): f.put(x,y,c)
        p={}
        for y,(a,b) in zip(range(22,28),((7,13),(7,14),(6,14),(6,15),(5,15),(5,16))):
            k=skirt if y>=25 else 0
            for x in range(a+k,b+k+1): p[(x,y)]="S" if x-k in(9,) and y>23 else "s"
        f.part(p)
        p={}   # cabelo comprido nas costas, atrasado em relacao ao passo
        for i,y in enumerate(range(15,25) if LONG else ()):
            w=(6,6,6,6,5,5,4,4,3,2)[i]; k=round(sway*i/6)
            for x in range(2,2+w): p[(x+k,y)]="L" if x==3 and 1<i<6 else "K"
        f.part(p)
    head(f,"S"); face_side(f,eyes)
    if who=="ela" and LONG:
        for x in range(3,7): f.put(x,17,"K")
    if prop is None: arm(f,hand(phase))
    else:
        prop(f,14,18); arm(f,[(9,19),(11,21),(13,21)])
    return f

def popcorn(f,x,y):
    p=rect(x,y+1,x+4,y+6,"w")
    for yy in range(y+1,y+7): p[(x,yy)]=p[(x+2,yy)]=p[(x+4,yy)]="R"
    for a,b in ((0,0),(1,-1),(2,0),(3,-1),(4,0),(1,0),(3,0),(2,-1)): p[(x+a,y+b)]="C"
    f.part(p); f.put(x+1,y-1,"z"); f.put(x+3,y,"z")
def soda(f,x,y):
    p=rect(x,y+1,x+3,y+6,"R"); 
    for a in range(4): p[(x+a,y+1)]="w"; p[(x+a,y+4)]="C"
    f.part(p); f.put(x+2,y,"w"); f.put(x+2,y-1,"w"); f.put(x+3,y-2,"w")
def sit(who, eyes="open", mouth="smile", body=0, hand=None, prop=False):
    """Sentado de frente: coxas vindo para a camera, pes balancando no ar curto."""
    f=Frame(who); f.dy=1
    for s in (-1,1):
        x=6 if s<0 else 12
        f.part(rect(x,27,x+3,28,"i" if who=="ele" else "m")); shoe(f,x,28,4)
    f.dy+=3+body; torso_up=Frame(who)
    if who=="ele":
        p=rect(6,18,15,22,"t"); p[(6,19)]=p[(6,20)]="T"; f.part(p)
        for x in range(9,13): f.put(x,18,"c")
        f.dy-=body; f.part(rect(5,22,9,24,"i")); f.part(rect(12,22,16,24,"i")); f.dy+=body
    else:
        f.part(rect(7,18,14,22,"o"))
        for x,y,c in ((9,20,"r"),(8,21,"r"),(10,21,"r"),(9,21,"z"),(12,19,"u"),(11,20,"u"),(13,20,"u"),(12,20,"z"),(8,18,"m"),(9,18,"m"),(12,18,"m"),(13,18,"m")): f.put(x,y,c)
        f.dy-=body; p=rect(4,22,17,24,"s")
        for y in (23,24): p[(10,y)]=p[(11,y)]="S"
        f.part(p); f.dy+=body
    if who=="ela" and LONG: locks(f,size=4)
    head(f,"F"); face(f,eyes,mouth)
    if prop: (popcorn if who=="ele" else soda)(f,8 if who=="ele" else 9,18)
    arm(f,[(4,18),(3,20),(6,21)] if prop else [(4,18),(3,20),(5,22)])
    arm(f,hand or ([(16,18),(17,20),(14,21)] if prop else [(16,18),(17,20),(15,22)]))
    return f

def heart(f,x,y,big=True):
    for a,b in (((0,0),(2,0),(0,1),(1,1),(2,1),(1,2)) if big else ((0,0),(1,0),(0,1),(1,1))): f.put(x+a,y+b,"h")

def frames(who):
    R={}; breath=[0,0,1,1,1,1,0,0]
    R["idle_down"]=[front(who,"blink" if t==6 else "open",hd=0,body=breath[t],sway=(0,0,0,1,1,0,0,0)[t]) for t in range(8)]
    R["idle_side"]=[side(who,None,breath[t],eyes="blink" if t==6 else "open",sway=(0,0,0,-1,-1,0,0,0)[t]) for t in range(8)]
    R["idle_up"]=[back(who,breath[t],sway=(0,0,0,1,1,0,0,0)[t]) for t in range(8)]
    bob=[0,1,0,-1,0,1,0,-1]; sw=[-1,-1,0,1,1,1,0,-1]; L=[0,0,1,2,2,3,2,1]
    def swing(t):
        a=[-2,-1,0,1,2,1,0,-1][t]
        return {-1:[(4,18),(3,20),(3+(1 if a<0 else 0),23+min(a,1))],1:[(16,18),(17,20),(17-(1 if a>0 else 0),23+min(-a,1))]}
    R["walk_down"]=[front(who,body=bob[t],lift=(L[t],L[(t+4)%8]),arms=swing((t+4)%8),sway=sw[t],skirt=(0,0,1,1,0,0,-1,-1)[t]) for t in range(8)]
    R["walk_up"]=[back(who,bob[t],(L[(t+4)%8],L[t]),swing(t),sway=sw[t],skirt=(0,0,1,1,0,0,-1,-1)[t]) for t in range(8)]
    R["walk_side"]=[side(who,t,bob[t],sway=(-1,-2,-2,-1,-1,-2,-2,-1)[t],skirt=(-1,-1,0,0,-1,-1,0,0)[t]) for t in range(8)]
    R["snack_side"]=[side(who,t,bob[t],sway=(-1,-2,-2,-1,-1,-2,-2,-1)[t],prop=popcorn if who=="ele" else soda,skirt=(-1,-1,0,0,-1,-1,0,0)[t]) for t in range(8)]
    R["sit"]=[sit(who,"blink" if t==6 else ("smile" if t in(2,3,4) else "open"),body=breath[t]) for t in range(8)]
    to=[None,[(16,18),(17,19),(14,19)],[(16,18),(17,18),(14,16)],[(16,18),(17,17),(13,15)],[(16,18),(17,17),(13,15)],[(16,18),(17,19),(14,18)],None,None]
    R["sit_snack"]=[sit(who,("open","open","open","smile","smile","smile","smile","blink")[t],("smile","smile","open","open","chew","chew","flat","smile")[t],hand=to[t],prop=True) for t in range(8)]
    jump=[0,0,2,4,5,4,2,0]
    up=lambda h:{-1:[(4,18),(1,16),(0,12-h)],1:[(16,18),(19,16),(20,12-h)]}
    R["happy"]=[front(who,"smile","open",body=(1,2,0,0,0,0,0,2)[t],jump=jump[t],arms=up((0,-2,1,2,2,2,1,-1)[t]),over=(-1,1),
                 lift=((0,0),(0,0),(0,0),(1,1),(1,1),(1,1),(0,0),(0,0))[t],sway=(0,0,0,0,1,1,0,0)[t]) for t in range(8)]
    belly={-1:[(4,18),(3,20),(7,21)],1:[(16,18),(17,20),(13,22)]}
    R["laugh"]=[front(who,"squint","open",blush="big",body=t%2,hd=(0,0,1,1,0,0,1,1)[t],hx=(0,0,1,1,0,0,-1,-1)[t],arms=belly,sway=t%2) for t in range(8)]
    clasp={-1:[(4,18),(4,20),(8,19)],1:[(16,18),(16,20),(12,19)]}
    def lv(t): return lambda f: heart(f,20,(6,4,2,0,-2,-4,99,99)[t]) if t<6 else None
    R["love"]=[front(who,"heart" if t%4<2 else "heart2","smile",blush="big",hx=(0,1,1,0,0,-1,-1,0)[t],body=(0,1,1,0,0,1,1,0)[t],arms=clasp,over=(-1,1),sway=(0,1,1,0,0,-1,-1,0)[t],extra=lv(t)) for t in range(8)]
    out={-1:[(4,18),(1,18),(-2,16)],1:[(16,18),(19,18),(22,16)]}
    R["surprised"]=[front(who,"wide","o",blush=False,brows="up",jump=(0,3,5,3,0,0,0,0)[t],body=(1,0,0,0,1,0,0,0)[t],arms=None if t==0 else out,hd=(0,-1,-1,0,0,0,0,0)[t],lift=(1,1) if t in(1,2,3) else (0,0)) for t in range(8)]
    cheek={-1:[(4,18),(3,19),(4,16)],1:[(16,18),(17,19),(16,16)]}
    R["shy"]=[front(who,"side" if t<5 else "blink","wavy",blush="big",arms=cheek,over=(-1,1),hx=(0,0,1,1,1,1,0,0)[t],hd=1,inward=1,body=(0,0,0,1,1,0,0,0)[t],sway=(0,0,1,1,1,1,0,0)[t]) for t in range(8)]
    def tear(t): return lambda f:[f.put(5,y,"y") for y in ((13,),(13,14),(14,15),(15,16),(16,17),(),(),())[t]]
    R["sad"]=[front(who,"down" if t<6 else "blink","sad",blush=False,brows="sad",hd=2,body=(0,0,1,1,1,1,0,0)[t],arms={-1:[(4,19),(4,21),(5,24)],1:[(16,19),(16,21),(15,24)]},extra=tear(t)) for t in range(8)]
    wv=lambda k:{1:[(16,18),(19,16),(19+k,11)]}
    R["wink"]=[front(who,("open","blink") if 1<t<6 else "open","open" if 1<t<6 else "smile",hx=1 if 1<t<6 else 0,arms=wv((0,1,2,1,0,1,2,1)[t]),over=(1,),sway=(0,0,1,1,1,1,0,0)[t]) for t in range(8)]
    def kiss(t):
        a=[(16,18),(17,18),(12,16)] if t<3 else [(16,18),(18,18),(19+min(t-3,1),16)]
        ex=(lambda f: heart(f,(20,21,22,23,24)[t-3],(11,9,7,4,1)[t-3],t>3)) if t>=3 else None
        return front(who,"smile" if t<5 else ("open","blink"),"kiss" if t<5 else "smile",blush="big",arms={1:a},over=(1,),extra=ex,hx=1 if t in(3,4) else 0)
    R["kiss"]=[kiss(t) for t in range(8)]
    return R

def main(out):
    prev=[]
    for who in ("ele","ela"):
        R=frames(who); sheet=Image.new("RGBA",(CELL*8,CELL*len(ROWS)))
        for r,n in enumerate(ROWS):
            assert len(R[n])==8
            for t,f in enumerate(R[n]): sheet.paste(f.image(),(t*CELL,r*CELL))
        sheet.save(f"{out}/{who}.png"); prev.append(sheet)
    return prev
if __name__=="__main__": main(sys.argv[1])
