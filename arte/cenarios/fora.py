from base import *
import cine
FLOOR=("2f5b3c","3a6b45","274d36")
COBBLE=("bfa98c","a99378","d1bd9f","8d7863")
def cobble(a,seed=4):
    R=random.Random(seed)
    for j in range(0,a.h,6):
        x=-(j//6%2)*4
        while x<a.w:
            w=R.randrange(7,11); a.r(x,j,w,6,COBBLE[3]); a.r(x,j,w-1,5,R.choice((COBBLE[0],COBBLE[0],COBBLE[1],COBBLE[2]))); a.r(x,j,w-2,1,COBBLE[2]); x+=w
def gable(a,x,y,w,h,c,edge,hi):
    a.poly([(x-5,y+h),(x+w/2,y-3),(x+w+4,y+h)],INK); a.poly([(x-3,y+h-1),(x+w/2,y-1),(x+w+2,y+h-1)],edge); a.poly([(x+7,y+h-3),(x+w/2,y+5),(x+w-8,y+h-3)],c); a.l(x-3,y+h-2,x+w/2,y-1,hi); 
def spots(L): return [(x-6,y-50,12,52) for x,y in L]
def ivy(a,x,y,w,h,seed,fl=None):
    """Hera subindo pela parede: cachos que rareiam nas pontas."""
    R=random.Random(seed)
    for _ in range(w*h//26):
        q=x+R.randrange(w); z=y+h-int(abs(R.gauss(0,.45))*h)
        if y<=z<y+h: c=foliage(R.randrange(7,12),R.randrange(6,9),R.randrange(999),GREENS[R.randrange(2)],4); a.put(c,q-4,z-4)
        if fl and R.random()<.25 and y<z<y+h-2: flower(a,q,z,R.choice(fl))
def mushroom(c="c9404a"):
    a=Art(9,9); a.e(0,0,9,7,c); a.r(1,4,7,2,"8a2034"); a.r(3,5,3,4,"f3e6cf"); a.p(2,2,"fff8ea"); a.p(5,1,"fff8ea"); a.p(6,3,"fff8ea"); return ink(a,WOODINK)
def log():
    a=Art(30,12); a.r(3,2,24,9,"7d5038"); a.r(3,2,24,2,"9c6b48"); a.r(3,8,24,3,"5d3a30"); a.e(23,1,7,11,"c98a55"); a.e(25,4,3,5,"8f5a3a"); a.e(0,2,7,9,"5d3a30"); a.e(8,0,9,4,"74b865"); a.r(12,5,5,1,"5d3a30"); return ink(a,WOODINK)
def fern(seed):
    a=Art(20,14)
    for i in range(7):
        t=math.radians(-165+i*25)
        for k in range(9): x=10+math.cos(t)*k; y=12+math.sin(t)*k+k*k*.05; a.r(round(x),round(y),2,1,("4a9156","74b865","a3d67b")[min(2,k//3)]); a.p(round(x),round(y)+1,"3f8560")
    return ink(a,LEAFINK)
def details(m,n,path=True):
    """Vida miuda: pedras, samambaias, cogumelos, troncos, folhas caidas e musgo."""
    R=random.Random(m.room+"x"); far=m.grown(6).load(); on=m.mask.load(); spots=[(p["x"],p["y"]) for p in m.props]; fac=m.extra.get("facade",[])
    k=0
    while k<n:
        x,y=R.randrange(8,m.w-8),R.randrange(12,m.h-4); k+=1
        if far[x,y]==0 and (m.grown3[x,y]>0) and not any(a-6<x<a+c+6 and b<y<b+d+4 for a,b,c,d in fac) and all(abs(x-q)>30 or abs(y-z)>12 for q,z in spots):
            o=R.choice((rock(R.randrange(8,14),R.randrange(6,9)),fern(k),fern(k+1),mushroom(),mushroom("d69b3e"),flowerbed(k,16,10),log() if R.random()<.5 else fern(k))); m.prop(o,x,y); spots.append((x,y))
    if path:
        for _ in range(m.w*m.h//900):
            x,y=R.randrange(2,m.w-4),R.randrange(2,m.h-3)
            if on[x,y]:
                if R.random()<.5: c=R.choice(("74b865","5d9748")); m.r(x,y,R.randrange(2,5),1,c); m.p(x+1,y-1,c)
                else: c=R.choice(("d69b3e","c66a44","a3c65b")); m.r(x,y,2,1,c); m.p(x+1,y+1,"8f5a3a")
def banner(h=34,c=("a3293c","c9405a","7d1f30")):
    a=Art(12,h); a.r(0,0,12,h-5,c[0]); a.r(1,0,3,h-5,c[1]); a.poly([(0,h-5),(11,h-5),(11,h-1),(6,h-5),(0,h-1)],c[2]); a.r(0,0,12,2,"e0b45c")
    for j,row in enumerate(("11.11","11111",".111.","..1..")):
        for i,b in enumerate(row):
            if b=="1": a.p(3+i,10+j,"ffe6a3")
    return ink(a)
def museum():
    W,H=236,128; a=Art(W,H); st=("ead9bb","d7c19f","b59c80"); roof=("5a6e8c","6f86a3","45546f")
    def wall(x,y,w,h):
        a.r(x-1,y-1,w+2,h+2,INK); stones(a,x,y,w,h,(st[0],"e2cfae",st[1]),20,9); a.r(x,y,w,2,"f6ead2"); a.shade(x,y+2,w,3,40); a.r(x,y+h-7,w,7,st[2]); a.r(x,y+h-7,w,1,"cbb394")
    for x in (4,160):    # alas com telhado azul
        wall(x,56,72,66); a.r(x-4,36,80,22,INK); tiles(a,x-3,37,78,18,roof); a.r(x-3,54,78,3,st[1]); a.r(x-3,54,78,1,"f6ead2")
        for k in (9,42): a.put(window(21,27),x+k-1,70); a.put(bush(k+x,27,10,0,FL[:3]),x+k-4,94)
        a.put(bush(x,30,18,1),x-2,106); a.put(bush(x+1,32,20,0),x+42,104)
    wall(68,42,100,80)
    gable(a,60,6,116,38,st[0],st[1],"f6ead2"); a.r(58,42,120,9,INK); a.r(59,43,118,7,st[0]); a.r(59,43,118,1,"fffaf0"); a.r(59,49,118,1,st[2])
    a.e(106,18,24,18,st[2]); a.e(108,19,20,15,"c9566b")   # coracao no frontao
    for j,row in enumerate((".11.11.","1111111","1111111",".11111.","..111..","...1...")):
        for i,k in enumerate(row):
            if k=="1": a.p(114+i+1,23+j,"ffe3ea")
    a.r(84,52,68,14,INK); a.r(85,53,66,12,"8a3346"); a.r(85,53,66,1,"b34a5c"); text(a,"MUSEU",104,56,"ffe6a3","54202f")
    a.put(arch(42,54,"ffcf87"),96,69); a.e(103,75,30,28,"ffe9b8"); a.r(101,104,34,18,"e9a95c"); a.r(112,90,12,14,"8a5238"); a.r(113,91,10,13,"fff6d0"); a.r(101,103,34,1,"c8953f"); a.poly([(113,104),(122,104),(130,121),(105,121)],"b3304a")
    for x in (70,84,139,153): a.put(column(72,9),x,51)
    for x in (71,154):
        pass
    for x in (13,78): pass
    ivy(a,4,58,14,62,1,["fff1ea"]); ivy(a,218,58,14,62,2,["fff1ea"])
    for x in (36,187): a.put(banner(),x-1,66)
    a.shade(69,51,98,6,70); a.shade(5,57,70,4,60); a.shade(161,57,70,4,60)
    for k,w in enumerate((76,86,96)): a.r(118-w//2,119+k*3,w,3,("fff4df","ead9bb","d7c19f")[k]); a.r(118-w//2,121+k*3,w,1,st[2])
    return a
def forest():
    m=Map("forest",616,328,FLOOR[0]); R=m.rng
    grass(m,0,0,616,328,2,("3f7d4b","4b8c53","34693f"))
    m.path(7,COBBLE,"2c5638",tex=cobble)
    L=[(x*616,y*328) for x,y in ((.288,.50),(.712,.50),(.345,.70),(.645,.70))]
    m.wood([(176,48,264,82)]+spots(L),(0,1,0,2,1)); m.extra["facade"]=[[190,38,236,92],[248,6,118,40]]; m.put(museum(),308-118,2)
    for x,y in L: m.lamp(x,y)
    m.prop(sign("CINEMA"),555,177); m.prop(sign("PRAÇA"),62,177)
    for x,y,s in ((232,134,1),(384,134,2)): m.prop(pot(s,"f7a1b5"),x,y)
    m.light(308,104,80,"ffcf87",.9)
    for x in (214,247,370,403): m.light(x,84,34,"ffd98a",.6)
    details(m,420)
    return m
def cinema():
    m=Map("cinema",572,304,FLOOR[0])
    grass(m,0,0,572,304,9,("3a7349","457f50","30623d"))
    m.path(7,COBBLE,"2c5638",tex=cobble,seed=8)
    o,(x,y,w,h)=cine.front(); X=286-125; L=[(q*572,z*304) for q,z in ((.262,.53),(.738,.53),(.305,.73),(.695,.73))]
    m.wood([(X-4,40,258,105)]+spots(L),(0,1,1,0)); m.extra["facade"]=[[X,8,250,146]]; ivy(o,6,44,12,90,3); ivy(o,232,44,12,90,4); o.shade(6,43,238,6,90); m.put(o,X,3)
    m.poly([(262,141),(310,141),(318,196),(254,196)],"6e1c30"); m.poly([(264,141),(308,141),(315,194),(257,194)],"b3304a"); m.poly([(268,141),(304,141),(310,192),(262,192)],"c9405a")
    for k in range(3): m.r(252,139+k,68,1,"ead9bb")
    for k in range(4): m.prop(stanchion(),250-k*3 if k<2 else 322+(k-2)*3,(160,190,160,190)[k])
    for q,z in L: m.lamp(q,z)
    m.prop(sign("MUSEU"),44,164); m.prop(sign("TORTUGO"),516,164)
    for q,s in ((168,3),(404,4)): m.prop(pot(s),q,152)
    m.extra["marquee"]=[X+x,3+y,w,h]
    m.light(286,36,125,"ffa35c",.95); m.light(286,118,90,"ffcf87",.95)
    for q in (26,49,205,228): m.light(X+q,98,32,"ffd98a",.8)
    details(m,360)
    return m

# ---------------- casa amarela ----------------
def house(w,h,wall,roof,kind=0):
    """Casa terrea de rua: parede, telhado de barro, janela e porta."""
    a=Art(w,h); R=30; a.r(0,R-4,w,h-R+4,INK); a.r(1,R-3,w-2,h-R+2,wall[0]); 
    for k in range(0,h-R,7): a.r(1,R+k,w-2,1,wall[1])
    a.shade(1,R-1,w-2,5,60); a.r(1,h-9,w-2,9,wall[2]); a.r(1,h-9,w-2,1,wall[1])
    return a
def street_lamp():
    a=Art(26,92); a.r(3,10,3,80,"4b4863"); a.r(3,10,1,80,"6f6c8a"); a.r(1,86,7,5,"3a3750"); a.r(3,8,18,2,"4b4863"); a.r(17,9,7,4,"3a3750"); a.r(18,13,5,2,"fff6d0"); return ink(a)
def home():
    m=Map("home",400,216,"2c3558"); W=400; g=129; rua=144
    for y in range(0,80): m.r(0,y,W,1,("27305c","2c3768","343f74","3d4880","485289","565d93","67699b")[min(6,y//11)])
    for i,(x,w,h) in enumerate(((0,40,34),(36,30,46),(70,50,30),(128,34,42),(166,60,28),(232,36,44),(272,44,32),(320,38,46),(356,46,36))):
        c=("39406e","343a66")[i%2]; m.r(x,66-h,w,h+20,c)
        for q in range(x+5,x+w-5,8):
            for z in range(70-h,62,8):
                if (q*7+z*3+i)%5<2: m.r(q,z,3,3,"ffd98a" if (q+z)%3 else "a9b4d8")
    for x,s in ((20,1),(92,2),(150,3),(214,4),(262,5),(330,6),(384,7)): m.base(foliage(50,34,s,GREENS[s%2]),x,66)
    yel=("efc76a","dcae50","bd8a3c"); clay=("b5503f","cf6a4c","8f3a38"); R=random.Random(5)
    # fundo: arvores, casa branca da esquerda e telhados da direita
    m.base(foliage(74,50,11,GREENS[0]),70,70); m.base(foliage(40,26,12,GREENS[1]),112,60)
    m.poly([(-2,34),(24,28),(40,62),(-2,62)],INK); m.poly([(0,40),(23,34),(34,62),(0,62)],"e9e6ee"); t=Art(44,16); tiles(t,0,0,44,16,clay); k=Image.new("L",(44,16)); ImageDraw.Draw(k).polygon([(0,6),(25,0),(43,13),(26,8),(0,14)],fill=255); m.im.paste(t.im,(0,28),k); m.box(8,46,14,9,"cfd3dc","8a8fb0"); m.e(11,47,7,7,"8a8fb0")
    m.base(foliage(60,24,13,GREENS[1]),350,54); m.r(306,58,94,26,"efeaf0"); m.r(306,58,94,1,"cfc8d4"); tiles(m,312,42,88,18,clay); m.r(312,41,88,1,INK); m.r(312,60,88,2,"6a3b30"); m.r(330,66,18,10,"ffd98a"); m.r(338,66,1,10,"8a8497")
    # portao branco de chapa do vizinho
    m.r(-1,58,104,g-58,INK); m.r(0,59,102,g-59,"d9dde6"); m.r(0,59,102,4,"f2f4fa"); m.r(0,63,102,1,"9aa0b4")
    for q in range(10,102,3): m.r(q,65,1,g-68,"bcc2d0"); m.r(q+1,65,1,g-68,"eef0f6")
    m.r(0,59,9,g-59,"e9ebf2"); m.r(8,59,1,g-59,"9aa0b4")
    for q in (9,37,70,100): m.r(q,64,2,g-64,"f2f4fa"); m.r(q+2,64,1,g-64,"9aa0b4")
    m.r(37,72,35,1,"9aa0b4"); m.r(10,g-5,92,3,"b3b9c8"); m.r(66,98,2,6,"6f7390")
    for _ in range(26): q=R.randrange(10,98); m.r(q,g-R.randrange(4,13),R.randrange(1,4),1,"b59a86")
    # a casa dela: volume creme ao fundo, muro amarelo baixo e concertina
    m.r(103,40,78,32,INK); m.r(104,41,76,30,"f3dba0"); m.r(104,41,76,2,"fff1cf"); m.r(104,52,76,1,"e2c584"); m.r(142,62,38,5,"dcae50")
    x0,xm,x1=104,246,343
    for a_,b_,top in ((x0,xm,68),(xm,x1,77)):
        w=b_-a_; m.r(a_-1,top-1,w+2,g-top+1,INK); m.r(a_,top,w,g-top,yel[0]); m.r(a_,top,w,2,"ffe6a6"); m.r(a_,top+2,w,1,yel[1])
        for _ in range(w): q,z=R.randrange(a_+1,b_-8),R.randrange(top+6,g-6); m.r(q,z,R.randrange(2,7),1,R.choice((yel[1],"f6d27c","e6bb5c")))
        m.r(a_,g-6,w,6,yel[1]); m.r(a_,g-6,w,1,yel[2])
    for q in range(x0+4,xm,22): m.r(q,54,1,14,"6f6c8a"); m.r(q,54,1,2,"cfd3ec")
    for q in range(x0,xm-6,7): m.d.ellipse((q,56,q+9,65),outline=C("a9aec6")); m.p(q+4,55,"eef0ff"); m.p(q+9,60,"eef0ff")
    m.d.ellipse((x0-3,52,x0+9,66),outline=C("cfd3ec")); m.d.ellipse((x0-1,54,x0+7,64),outline=C("a9aec6"))
    # portao dela: tres folhas de chapa cinza-esverdeada com moldura de renda de ferro
    gx,gw,gy=111,62,77; G=("8fa39c","a9bab2","6b7f7a","50625f")
    m.r(gx-1,gy-1,gw+2,g-gy+1,INK); m.r(gx,gy,gw,g-gy,"f1e3c6")
    for q in range(gx,gx+gw,4):      # renda vazada, com a varanda clara atras
        for z in range(gy,g,4): m.p(q+1,z,"a08a78"); m.p(q,z+1,"a08a78"); m.p(q+2,z+1,"a08a78"); m.p(q+1,z+2,"a08a78"); m.p(q+3,z+3,"c9b59a")
    m.r(gx,g-13,gw,1,"b5674f"); m.r(gx,gy,gw,3,"6b7f7a"); m.r(gx,gy,gw,1,G[1])
    for x,w,l,r in ((gx,22,4,3),(gx+23,20,4,4),(gx+44,18,3,2)):
        bottom=g-3 if l!=4 or x==gx else g-6
        m.r(x,gy,1,g-gy,G[3]); m.r(x+w-1,gy,1,g-gy,G[3]); m.r(x,g-2,w,2,G[3]); m.r(x+l,gy+4,w-l-r,bottom-gy-7,G[0])
        for q in range(x+l,x+w-r,4): m.r(q,gy+4,1,bottom-gy-7,G[2]); m.r(q+1,gy+4,1,bottom-gy-7,G[1])
        m.r(x+l,gy+3,w-l-r,1,G[3]); m.r(x+l,bottom-3,w-l-r,1,G[3])
    m.r(gx+22,gy,2,g-gy,G[2]); m.r(gx+22,gy,1,g-gy,G[1]); m.r(gx+43,gy,2,g-gy,G[2]); m.r(gx+43,gy,1,g-gy,G[1]); m.r(gx+25,gy+25,3,6,"4a4f5f"); m.p(gx+26,gy+27,"ffe6a3")
    m.box(309,96,8,12,"8a8497","4a4658"); m.r(311,98,4,3,"2b2a3d"); m.r(311,103,4,1,"cfc8d4")      # interfone
    for q,z,w in ((186,74,8),(205,74,6),(268,83,7),(294,83,5),(330,83,6)): m.r(q,z,w,1,yel[1]); m.r(q+1,z,1,9,yel[1]); m.r(q+w-2,z,1,14,yel[1])      # marcas de chuva
    # coluna de pedra e portao escuro do outro vizinho
    m.r(x1-1,68,17,g-68,INK); m.r(x1,69,15,g-69,"6b6570")
    for _ in range(230): m.p(R.randrange(x1,x1+15),R.randrange(69,g),R.choice(("8a8497","4f4a58","a59fae","5d5866")))
    m.r(358,66,42,g-66,INK); m.r(359,67,41,11,"a5683c"); [m.r(359,z,41,1,"86502e") for z in (70,74)]; m.r(359,80,41,g-80,"59636e")
    for z in range(80,g,9): m.r(359,z,41,1,"3f4752"); m.r(359,z+1,41,1,"747f8a")
    for q in (359,379): m.r(q,80,1,g-80,"3f4752")
    # fio da rua
    pts=[(x,9+round(8*math.sin(math.pi*((x+40)%220)/220))) for x in range(0,401)]
    for x,y in pts: m.p(x,y,"1e2340"); m.p(x,y+5,"1e2340")
    m.extra["facade"]=[[0,0,400,g-1]]
    # calcada, meio-fio e rua
    stones(m,0,g,W,rua-g,("b9b3bd","aba4b2","857e92"),16,8,4); m.r(0,g,W,1,"d6d0d8"); m.r(0,rua-3,W,3,"d6d0d8"); m.r(0,rua-1,W,1,"6f6880")
    R=random.Random(8); m.r(0,rua,W,216-rua,"55546b")
    for _ in range(900): m.p(R.randrange(W),R.randrange(rua,194),R.choice(("5f5e77","4b4a61","696881")))
    for x in range(6,W,34): m.r(x,168,18,3,"f0d9a0"); m.r(x,170,18,1,"c9ad74")
    m.r(0,rua,W,2,"454459"); m.r(0,193,W,2,"d6d0d8"); m.r(0,195,W,2,"857e92"); stones(m,0,197,W,19,("a9a3b0","9c95a5","7a7388"),16,8,9)
    for x in (70,250): m.r(x,rua+2,14,4,"2b2a3d"); [m.r(x+k,rua+2,1,4,"6f6e88") for k in range(1,14,3)]
    # arvore na calcada, no canteiro
    tx=.61*W; m.box(round(tx)-13,127,26,10,"6a4a3a","857e92"); t=tree(12,112,66,0,38); c=t.w//2; [(t.l(c-1,t.h-25+k,c+d,t.h-40,"5d3a30",5),t.l(c-1,t.h-25+k,c+d,t.h-41,"7d5038",3)) for d,k in ((-13,0),(12,3))]; t.put(ink(foliage(104,30,14,GREENS[0])),4,t.h-66); m.prop(t,tx,135,True)
    for q,z,w in ((118,186,30),(300,152,22),(350,188,24)): m.e(q,z,w,5,"3d4a78"); m.e(q+2,z+1,w-7,2,"7a8fc9"); m.r(q+w//2,z+1,3,1,"ffe9b8")
    for q,z in ((40,176),(180,156),(268,180)): m.l(q,z,q+6,z+3,"3f3e54"); m.l(q+6,z+3,q+9,z+8,"3f3e54"); m.l(q+6,z+3,q+13,z+1,"3f3e54")
    for q in (16,52,200,226,330,386): m.l(q,131+q%5,q+2,131+q%5,"74b865"); m.p(q+1,130+q%5,"a3d67b")
    m.prop(street_lamp(),340,139); m.light(354,64,74,AMBER,.6)
    m.prop(street_lamp(),76,139); m.light(91,66,66,AMBER,.5)
    m.light(142,108,62,"ffcf87",.42); m.light(200,100,60,"ffcf87",.34); m.light(339,72,28,AMBER,.6)
    return m

# ---------------- Tortugo ----------------
def shell(w,h):
    """Casco de tartaruga: telhado do restaurante."""
    a=Art(w,h*2); G=("3f8f5a","5fb06c","8fd07f","2b6b49"); a.e(0,0,w,h*2,G[3]); a.e(2,2,w-4,h*2-4,G[0]); a.e(10,3,w-24,h*2-20,G[1])
    cx=w/2
    def hexa(x,y,r,k):
        p=[(x+math.cos(math.pi/3*i)*r*1.25,y+math.sin(math.pi/3*i)*r) for i in range(6)]; a.poly(p,G[3]); q=[(x+(u-x)*.84,y+(v-y)*.82) for u,v in p]; a.poly(q,k[0]); a.poly([(x+(u-x)*.6,y-1+(v-y)*.5) for u,v in p],k[1])
    L=(("c98f45","e0b45c"),("b57646","d69b62"))
    for x,y,r,i in ((cx,24,18,0),(cx-40,32,17,1),(cx+40,32,17,1),(cx-78,44,15,0),(cx+78,44,15,0),(cx-20,h-6,15,1),(cx+20,h-6,15,1),(cx-58,h-2,14,0),(cx+58,h-2,14,0)): hexa(x,y,r,L[i])
    for x in range(int(w*.2),int(w*.45)): a.p(x,round(h-math.sqrt(max(0,1-((x-w/2)/(w/2-6))**2))*(h-6)),"cfeeb0")
    o=Art(1,1); o.im=a.im.crop((0,0,w,h)); o.w,o.h=w,h; o.d=ImageDraw.Draw(o.im); return ink(o)
def turtle_front():
    W,H=236,128; a=Art(W,H); wall=("f1dfb4","e3cc98","b99a6a"); cx=W//2
    # cabeca e patas da tartaruga, simpatica, saindo do casco
    for s in (-1,1): a.e(cx+s*98-17,66,34,22,INK); a.e(cx+s*98-16,67,32,20,"7cc98b"); a.e(cx+s*98-12,68,20,8,"a8e3a4")
    a.put(shell(200,74),cx-101,6)
    a.r(cx-86,78,172,50,INK); planks(a,cx-85,79,170,48,("c98a55","bd7d4b","94603c"),8,4)
    a.r(cx-92,76,184,6,INK); a.r(cx-91,77,182,4,"5fb06c"); a.r(cx-91,77,182,1,"a8e3a4")
    for x in range(cx-90,cx+90,12): a.poly([(x,81),(x+11,81),(x+9,88),(x+2,88)],"fff1cf" if (x//12)%2 else "3f8f5a")
    a.shade(cx-85,88,170,3,60)
    # cabeca por cima do letreiro
    a.e(cx-21,30,42,36,INK); a.e(cx-20,31,40,34,"7cc98b"); a.e(cx-15,32,26,14,"a8e3a4")
    for s in (-1,1): a.e(cx+s*10-5,40,10,12,"fff8ea"); a.e(cx+s*9-2,43,6,8,INK); a.p(cx+s*9,44,"ffffff"); a.r(cx+s*15-2,53,4,2,"f2a49c")
    a.l(cx-6,56,cx-3,58,"3a6b45"); a.l(cx-3,58,cx+3,58,"3a6b45"); a.l(cx+3,58,cx+6,56,"3a6b45")
    # letreiro
    a.box(cx-52,62,104,19,"2b6b49"); a.r(cx-50,64,100,15,"1e4a3a"); z=big("TORTUGO",2,"ffe28a","c66a34","fff6d0"); a.put(z,cx-z.w//2,64)
    # porta e janelas
    a.put(door(30,38,("2b6b49","3f8f5a","1e4a3a"),False),cx-15,89); 
    for s in (0,15): a.r(cx-11+s,95,9,14,"ffcf87"); a.r(cx-11+s,95,9,4,"ffe9b8")
    a.r(cx-3,110,2,6,"ffd98a"); a.r(cx+3,110,2,6,"ffd98a")
    for x in (cx-74,cx-44,cx+23,cx+53): a.put(window(22,22,curtain=False),x-1,92); a.r(x+1,107,18,1,"e9a95c")
    for x in (cx-76,cx+21): a.put(bush(x,56,11,1,FL[:4]),x-1,114)
    a.put(wall_lamp(),cx-25,94); a.put(wall_lamp(),cx+16,94)
    return a
def tortugo():
    m=Map("tortugo",546,292,FLOOR[0]); grass(m,0,0,546,292,12,("3a7349","457f50","30623d")); R=random.Random(4); X=284
    L=[(.315*546,166),(.695*546,166),(.345*546,256),(.645*546,256)]
    m.path(6,("cdb58c","bfa67c","dac59d","b39a72"),"2c5638",seed=5)
    # rua e estacionamento
    m.r(0,166,546,28,"4b4a61"); m.r(0,168,546,24,"55546b"); lot=(190,200,160,58)
    m.r(190,186,162,76,"4b4a61"); m.r(192,186,158,74,"55546b")
    for _ in range(1500):
        x,y=R.randrange(546),R.randrange(168,259)
        if y<192 or 193<x<349: m.p(x,y,R.choice(("5f5e77","4b4a61","696881")))
    for x in range(4,546,30): m.r(x,179,16,2,"f0d9a0")
    for x in (.372,.452,.541,.632): m.r(x*546,208,2,48,"f3f1e9")
    m.r(.372*546,256,.262*546,2,"f3f1e9")
    for x in range(250,322,11): m.r(x,167,7,26,"f3f1e9"); m.r(x,192,7,1,"c9c3cf")
    m.wood([(160,56,248,76),(0,164,546,30),(186,190,170,74)]+spots(L),(0,1,2,0)); m.extra["facade"]=[[X-118,8,236,124]]; m.put(turtle_front(),X-118,3)
    m.r(262,131,44,3,"ead9bb"); m.r(260,133,48,2,"c9ad8b")
    for x,c in ((.4075,"vinho"),(.4975,"creme")): m.prop(car_front(CARS[c]),x*546,244)
    for x,y in L: m.lamp(x,y)
    m.prop(sign("CINEMA"),40,162); m.prop(sign("CASA") if False else sign("CASA"),512,162)
    for x,s in ((240,6),(328,7)): m.prop(pot(s),x,140)
    m.light(X,112,84,"ffcf87",1.1); m.light(X,74,80,"ffd98a",.7)
    for x in (-63,-33,34,64): m.light(X+x,106,30,"ffd98a",.8)
    m.light(X,30,70,"8dff72",.35)
    for q,z,w in ((70,186,26),(430,173,20),(214,248,18)): m.e(q,z,w,5,"3d4a78"); m.e(q+2,z+1,w-6,2,"6b7fb0")
    for q,z in ((150,171),(390,185),(470,172)): m.l(q,z,q+6,z+3,"3f3e54"); m.l(q+6,z+3,q+9,z+8,"3f3e54"); m.l(q+6,z+3,q+13,z+1,"3f3e54")
    details(m,320,False)
    return m

# ---------------- praca ----------------
def fountain():
    a=Art(40,40); a.e(1,22,38,17,"8a8497"); a.e(1,20,38,16,"cac6cf"); a.e(4,22,32,11,"4aa3b8"); a.e(7,23,24,6,"7cd0d8"); a.r(18,8,4,20,"cac6cf"); a.r(21,8,1,20,"8a8497"); a.e(11,6,18,7,"a9a4b3"); a.e(12,6,16,4,"7cd0d8"); a.r(19,1,2,6,"d7f5f7"); a.l(19,2,14,6,"d7f5f7"); a.l(20,2,25,6,"d7f5f7"); a.l(13,11,11,24,"b9ecf0"); a.l(26,11,28,24,"b9ecf0"); return ink(a,"4b4358")
def picnic():
    a=Art(62,26); wood=("c98a55","d69b62","8f5a3a")
    for x in (10,48): a.r(x,10,3,14,wood[2])
    a.r(3,17,56,4,wood[0]); a.r(3,17,56,1,wood[1]); a.r(3,21,56,1,wood[2]); a.r(5,3,52,10,wood[0]); a.r(5,3,52,1,"eab87c"); a.r(5,6,52,1,wood[2]); a.r(5,9,52,1,wood[2]); a.r(5,12,52,2,wood[2])
    for i in range(0,20,4): a.r(21+i,2,4,12,"fff1ea" if i%8 else "d8636a")
    a.e(24,3,10,6,"f3e6cf"); a.e(26,3,6,4,"e0b45c"); a.r(37,1,3,5,"e0555a"); a.r(37,1,3,1,"fff1ea"); return ink(a,WOODINK)
def plaza():
    m=Map("plaza",582,328,"7fbb63"); R=random.Random(6); grass(m,0,0,582,328,21)
    lawn=m.grown(6); g2=Art(582,328); grass(g2,0,0,582,328,33,("8ccb63","9dd870","78b955")); m.im.paste(g2.im,(0,0),lawn.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>120 else 0))
    walk=Image.new("L",(582,328)); dw=ImageDraw.Draw(walk); rt=[(x*582,y*328) for x,y in ((.65,.53),(.65,.40),(.60,.32),(.54,.28),(.44,.285),(.35,.28),(.28,.31),(.24,.39),(.22,.47),(.23,.56),(.28,.64),(.32,.73),(.40,.77),(.51,.77),(.59,.70),(.64,.61))]
    for p,q in list(zip(rt,rt[1:]+rt[:1]))+[((.65*582,.49*328),(590,.49*328)),((.28*582,.31*328),(.20*582,.20*328)),((.60*582,.32*328),(.68*582,.20*328)),((.30*582,.69*328),(.15*582,.74*328)),((.62*582,.66*328),(.76*582,.76*328))]:
        dw.line((*p,*q),fill=255,width=26); dw.ellipse((p[0]-13,p[1]-13,p[0]+13,p[1]+13),fill=255); dw.ellipse((q[0]-13,q[1]-13,q[0]+13,q[1]+13),fill=255)
    keep=m.mask; m.mask=walk; m.path(1,("dcc9a6","c9b48f","ecdcbc","9c8a6c"),"6ba656",seed=2,amp=2,tex=cobble); m.mask=keep
    lake=m.blocked[0]; cx=sum(p[0] for p in lake)/len(lake); cy=sum(p[1] for p in lake)/len(lake)
    def ring(k,dy=0,src=lake):
        n=[]; pts=len(src)
        for i in range(pts):      # suaviza o contorno
            a,b,c,d=(src[(i+j)%pts] for j in (-1,0,1,2))
            for t in (0,.25,.5,.75):
                f=lambda u:.5*((2*b[u])+(-a[u]+c[u])*t+(2*a[u]-5*b[u]+4*c[u]-d[u])*t*t+(-a[u]+3*b[u]-3*c[u]+d[u])*t**3)
                n.append((cx+(f(0)-cx)*k,cy+(f(1)-cy)*k+dy))
        return n
    m.poly(ring(1.04,2),"6ba656"); m.poly(ring(1.02,1),"6f6880"); m.poly(ring(1.0),"c9c3cf"); m.poly(ring(.965),"8a8497"); m.poly(ring(.95,2),"2f7f9c"); m.poly(ring(.93,4),"3f98b3"); m.poly(ring(.80,4),"52b0c4"); m.poly(ring(.5,0),"68c3d0")
    for i,(x,y) in enumerate(ring(.985)):
        if i%2==0: m.put(rock(R.randrange(8,13),R.randrange(6,9)),x-6,y-5)
    for _ in range(40):
        t=R.random()*6.28; k=R.random()*.75; w=R.randrange(5,14); m.r(cx+math.cos(t)*85*k-w/2,cy+math.sin(t)*46*k,w,1,R.choice(("9ce0e2","7cd0d8","3f98b3")))
    for x,y,f in ((205,150,1),(222,158,0),(300,186,1),(212,192,0),(290,140,0),(316,166,0)):
        m.e(x,y,13,7,"3a6b45"); m.e(x,y-1,13,7,"5fb06c"); m.poly([(x+6,y+2),(x+12,y),(x+12,y+3)],"52b0c4")
        if f: flower(m,x+6,y-1,"f7a1b5"); flower(m,x+5,y,"ffcbd5")
    L=m.obst; m.wood(spots(L),(0,2,2,0,PINKS),(30,19),(46,62))
    for i,(x,y) in enumerate(L): m.prop(lamp(),x,y)
    m.prop(fountain(),.565*582,.243*328)
    m.prop(picnic(),.742*582,.381*328)
    for x,y in ((200,62),(368,62),(62,168),(170,268),(330,270)): m.prop(bench(),x,y) if m.free.getpixel((int(x),int(y)))==0 else None
    for i,(x,y) in enumerate(((112,74),(250,66),(404,66),(470,66),(58,120),(52,214),(506,104),(508,206),(462,272),(250,292),(330,290),(100,268))): m.prop(bush(i+3,R.randrange(26,36),17,i%3,FL[:4] if i%2 else [FL[i%5],"fff1ea"]),x,y)
    for i,(x,y,w) in enumerate(((176,128,20),(206,221,24),(300,223,22),(352,170,0),(345,120,20))):
        if w: 
            for k in range(w//4): R2=random.Random(i*9+k); q,z=x+R2.randrange(w)-w//2,y+R2.randrange(8)-4; m.l(q,z,q,z+4,"4a9156"); flower(m,q,z,FL[(i+k)%5])
    m.prop(sign("MUSEU"),536,146)
    details(m,300)
    return m
