"""Cinema: fachada, corredor das salas e sala de exibicao."""
from dentro import *
GREY=("5a515c","6b616c","463e4a","352f3b")

def reel(n=19,c=("e0b45c","ffe6a3","8f6228")):
    """Rolo de filme dourado."""
    a=Art(n,n); a.e(0,0,n,n,c[0]); a.d.ellipse((1,1,n-2,n-2),outline=C(c[1])); r=n/2
    for k in range(6): t=k*math.pi/3; a.e(round(r+math.cos(t)*n*.29-n*.1),round(r+math.sin(t)*n*.29-n*.1),max(2,round(n*.22)),max(2,round(n*.22)),c[2])
    a.r(n//2-1,n//2-1,3,3,c[2]); return ink(a,WOODINK)
def laurels(m,x,y,c="e0b45c"):
    for s in (-1,1):
        for k in range(7): t=math.radians(62-k*21); q,z=x+s*(8+math.cos(t)*8),y+math.sin(t)*10; m.r(round(q),round(z),2,2,c); m.p(round(q+s*2),round(z-1),"ffe6a3")
def mini(k):
    """Cartazes pequenos: claquete, pipoca, foguete e coracao."""
    a=Art(22,32); a.put(frame(20,30,("1f3f5f","8f2f30","2c2560","2f6b5a")[k]),0,0); x,y=4,4
    if k==0: a.r(x+1,y+9,13,10,"15131f"); a.poly([(x+1,y+6),(x+13,y+2),(x+14,y+5),(x+2,y+9)],"f3e6cf"); [a.r(x+3+i*4,y+5-i,2,2,"15131f") for i in range(3)]; a.r(x+3,y+12,8,1,"f3e6cf"); a.r(x+3,y+15,5,1,"f3e6cf")
    elif k==1: a.poly([(x+2,y+9),(x+12,y+9),(x+11,y+20),(x+4,y+20)],"f3f1e9"); [a.r(x+3+i*4,y+10,2,10,"e0555a") for i in range(3)]; [a.e(x+1+i*3,y+4+i%2*2,5,5,"ffe28a") for i in range(4)]
    elif k==2: a.e(x+7,y+2,6,6,"ffd98a"); a.poly([(x+7,y+6),(x+10,y+12),(x+10,y+18),(x+4,y+18),(x+4,y+12)],"e6e8ff"); a.r(x+6,y+11,3,3,"5ad1ff"); a.r(x+5,y+18,5,3,"ff8d45")
    else: a.e(x+2,y+6,6,6,"ff8da8"); a.e(x+7,y+6,6,6,"ff8da8"); a.poly([(x+2,y+10),(x+13,y+10),(x+7,y+17)],"ff8da8"); a.p(x+4,y+8,"ffffff")
    return a
def front():
    """Fachada como a original: pedra clara, telhado vermelho, rolo de filme e letreiro de lampadas."""
    W,H=250,150; a=Art(W,H); S=("ecd8b4","fbeed2","cbb08a","93765c"); roof=("a83a34","c9544a","7a2430")
    def stone_(x,y,w,h):
        a.r(x-1,y-1,w+2,h+2,INK); a.r(x,y,w,h,S[0])
        for j in range(0,h,9): a.r(x,y+j,w,1,"dcc49c"); [a.r(q,y+j,1,9,"dcc49c") for q in range(x+(j//9%2)*9+6,x+w,18)]
    for x in (6,196): stone_(x,60,48,86); a.poly([(x-7,62),(x+5,38),(x+43,38),(x+55,62)],INK); t=Art(62,22); tiles(t,0,0,62,22,roof); k=Image.new("L",(62,22)); ImageDraw.Draw(k).polygon([(1,21),(12,0),(49,0),(60,21)],fill=255); a.im.paste(t.im,(x-7,39),k); a.r(x-7,60,62,3,S[1]); a.r(x-7,63,62,1,S[3])
    stone_(50,52,150,94); t=Art(176,44); tiles(t,0,0,176,44,roof); k=Image.new("L",(176,44)); ImageDraw.Draw(k).polygon([(2,43),(88,2),(173,43)],fill=255); a.poly([(36,55),(125,9),(214,55)],INK); a.im.paste(t.im,(37,11),k)
    a.poly([(62,56),(125,22),(188,56)],S[3]); a.poly([(65,56),(125,24),(185,56)],S[0]); a.poly([(72,56),(125,28),(178,56)],S[1]); a.put(reel(25),112,28)
    for s in (-1,1): a.poly([(125+s*13,40),(125+s*30,44),(125+s*27,49),(125+s*31,54),(125+s*13,50)],"c9404a"); a.l(125+s*14,44,125+s*26,47,"8f2f30")
    mx,my,mw,mh=66,54,118,32; a.r(mx-1,my-1,mw+2,mh+2,INK); a.r(mx,my,mw,mh,"a3293c"); a.r(mx,my,mw,1,"d8536a"); a.r(mx+5,my+5,mw-10,mh-10,"fff1d0"); a.r(mx+5,my+5,mw-10,1,"cbb08a"); z=big("CINEMA",2,"5a2430","c98b6a"); a.put(z,mx+(mw-z.w)//2+1,my+9)
    a.poly([(54,88),(196,88),(202,98),(48,98)],INK); a.poly([(55,89),(195,89),(200,97),(50,97)],"a3293c"); a.r(48,96,154,6,INK); a.r(49,97,152,4,"e0b45c"); [a.r(x,98,2,2,"fff6d0") for x in range(52,200,6)]; a.shade(56,102,138,7,90)
    # saguao iluminado atras das portas abertas
    a.box(84,101,82,46,"5a2430"); a.r(86,103,78,44,"2a1420"); a.r(92,103,66,30,"7d2f3c"); a.r(92,103,66,6,"4a1a28"); [a.r(x,112,9,17,"a3483f") for x in (96,110,131,145)]; a.poly([(86,147),(98,132),(152,132),(164,147)],"c98b5a"); a.poly([(112,147),(118,132),(132,132),(138,147)],"c9304a"); a.e(116,106,18,9,"ffd98a"); a.e(120,107,10,6,"fff6d0"); a.r(124,101,2,6,"e0b45c")
    for s in (-1,1):       # folhas de vidro abertas
        x=125+s*38; a.poly([(x,101),(x-s*15,106),(x-s*15,141),(x,147)],"c98b36"); a.poly([(x-s*2,105),(x-s*13,109),(x-s*13,137),(x-s*2,142)],"8fc6dd"); a.l(x-s*4,128,x-s*11,114,"e6f6ff"); a.r(x-s*13-1,122,2,7,"ffe6a3")
    for x in (66,170): b=column(44,14,(S[1],S[0],S[2])); a.put(b,x-2,102)
    for x,k in ((16,0),(212,1)):       # janelas em arco nas alas
        a.put(arch(26,42,"3f6fa0",(S[1],S[2])),x,70); a.r(x+12,76,2,36,S[1]); a.r(x+5,92,17,2,S[1]); a.l(x+7,88,x+10,80,"bfe3f5")
    for x in (6,196): a.r(x,134,48,12,"a3483f"); a.r(x,134,48,2,"c9685a"); a.r(x,145,48,1,"6e2c30")
    a.r(50,141,16,6,S[2]); a.r(184,141,16,6,S[2]); return a,(mx,my,mw,mh)

def acoustic(m,x,y,w,h):
    """Painel furadinho de abafar som."""
    m.r(x,y,w,h,GREY[3]); m.r(x,y,w,1,"2a2530"); m.r(x,y+h-1,w,1,"776c78"); m.r(x+w-1,y,1,h,"776c78"); m.r(x+1,y+1,w-2,h-2,"3f3845")
    for j in range(y+3,y+h-2,3):
        for i in range(x+3,x+w-2,3): m.p(i,j,"2b2630")
def picture_lamp(m,x,y,w=34):
    m.r(x-1,y-4,3,4,"8f6228"); m.r(x-w//2,y,w,3,INK); m.r(x-w//2,y,w,2,"c98b36"); m.r(x-w//2,y,w,1,"ffe6a3"); m.r(x-w//4,y+3,w//2,2,"fff1b8"); m.light(x,y+8,40,"ffcf87",.7)
def strip(m,x,y,w=13): m.r(x-w//2-1,y-1,w+2,4,"2a2028"); m.r(x-w//2,y,w,2,"ffb45a"); m.r(x-w//2+2,y,w-4,1,"fff1c9"); m.light(x,y+2,30,"ff9d45",.6)
def cinema_door(m,x,h,n,opened=False,w=58):
    """Porta dupla vermelha com barra antipanico."""
    L=x-w//2; m.r(L-6,h-62,w+12,62,INK); m.r(L-5,h-61,w+10,61,"8a7f8c"); m.r(L-5,h-61,w+10,2,"b3a8b4"); m.r(L-5,h-61,2,61,"b3a8b4"); m.r(L-1,h-57,w+2,57,"15111a")
    if opened:
        m.r(L,h-56,w,56,"0f0c16"); [m.shade(L+8,h-4-k*4,w-16,4,max(0,80-k*20),"8a7fb0") for k in range(4)]; m.poly([(x-5,h-40),(x+5,h-40),(x+14,h-1),(x-14,h-1)],"2c3768"); m.r(x-9,h-48,18,10,"bcd8ff"); m.light(x,h-38,52,"8fb8ff",1.0)
        for s in (-1,1): e=x+s*w//2; m.poly([(e,h-56),(e-s*13,h-52),(e-s*13,h+4),(e,h)],"a3293c"); m.l(e-s*13,h-52,e-s*13,h+3,"d8536a"); m.r(min(e-s*2,e-s*11),h-27,10,3,"cfd3dc"); m.r(min(e-s*2,e-s*11),h-27,10,1,"ffffff")
    else:
        for s in (L,x+1): q=w//2-1; m.r(s,h-56,q,56,"b3243a"); m.r(s,h-56,q,2,"d8536a"); m.r(s,h-56,1,56,"d8536a"); m.r(s+4,h-51,q-8,18,"9c1f33"); m.r(s+4,h-51,q-8,1,"6e1626"); m.r(s+4,h-20,q-8,16,"9c1f33"); m.r(s+4,h-20,q-8,1,"6e1626"); m.r(s+3,h-29,q-6,5,"6e1626"); m.r(s+3,h-29,q-6,3,"cfd3dc"); m.r(s+3,h-29,q-6,1,"ffffff"); m.r(s+3,h-30,3,6,"8a8fb0"); m.r(s+q-6,h-30,3,6,"8a8fb0")
    if n: m.r(x-8,h-78,17,12,INK); m.r(x-7,h-77,15,10,"e0b45c"); m.r(x-6,h-76,13,8,"2a1420"); t=str(n); text(m,t,x-twidth(t)//2,h-76,"8dff72" if opened else "ffdf7e")
def planter_steel(seed):
    """Folhagem em vaso de aco escovado."""
    a=Art(26,40); L=("2f6b3a","4a9156","8abd58")
    for k in range(11): t=math.radians(-170+k*16); x,y=13+math.cos(t)*12,17+math.sin(t)*15+abs(k-5); a.l(13,20,x,y,L[k%2],2); a.l(13,19,(13+x)/2,(18+y)/2-1,L[2])
    a.r(6,20,14,19,"8a8fa0"); a.r(6,20,3,19,"cfd3dc"); a.r(16,20,4,19,"5d6178"); a.r(6,20,14,2,"e6e8f0"); a.r(6,36,14,2,"5d6178"); return ink(a)
def couch(w=54):
    """Banco estofado do corredor."""
    a=Art(w,22); a.r(0,2,w,11,"b3243a"); a.r(0,1,w,3,"d8536a"); a.r(0,12,w,3,"7d1628")
    for x in range(0,w,w//5): a.r(x,2,1,12,"7d1628"); a.p(x+w//10,7,"7d1628"); a.r(x+2,2,3,1,"f08a9a")
    a.r(2,15,w-4,2,"a97838"); a.r(2,15,4,7,"c98b36"); a.r(w-6,15,4,7,"c98b36"); return ink(a,WOODINK)
def bin_():
    """Lixeira de pipoca."""
    a=Art(22,30); a.e(0,0,22,16,"5d5048"); a.r(0,8,22,21,"5d5048"); a.r(0,8,3,21,"8a7868"); a.r(19,8,3,21,"3f3630"); a.e(4,3,14,7,"1c1820"); a.r(7,17,8,8,"f3f1e9"); [a.r(x,17,2,8,"e0555a") for x in (7,11)]; [a.e(x,13,4,5,"ffe28a") for x in (6,9,12)]; a.r(0,28,22,2,"3f3630"); return ink(a)
def crumbs(m,pts):
    for x,y in pts: m.r(x,y,2,2,"ffe9b0"); m.p(x+1,y+2,"c9a05a")
def cinema_hall():
    from passeio import candy_bar
    W,H,h=492,164,93; m=Map("cinema_hall",W,H,GREY[3]); R=random.Random(5)
    m.r(0,0,W,h,GREY[0])
    for x in range(0,W,20): m.r(x,6,1,h-6,GREY[2]); m.r(x+1,6,1,h-6,GREY[1])
    m.r(0,0,W,5,GREY[1]); m.r(0,0,W,1,"8f8492"); m.r(0,5,W,2,GREY[3]); m.shade(0,7,W,5,60); m.r(0,h-11,W,11,GREY[2]); m.r(0,h-11,W,1,GREY[1]); m.r(0,h-12,W,1,GREY[3])
    for x,w in ((50,18),(146,12),(214,14),(236,0),(366,0),(448,20)):
        if w: acoustic(m,x,14,w,64)
    # piso de placas, passadeira vermelha com galao
    for j in range(0,H-h,9):
        for i in range(-(j//9%2)*9,W,18): m.r(i,h+j,18,9,R.choice(("746a74","7a707a","6f6570"))); m.r(i,h+j,18,1,"887d88"); m.r(i+17,h+j,1,9,"5a515c")
    m.r(0,h+7,W,32,"3a1a20"); m.r(0,h+8,W,30,"d9792e"); m.r(0,h+9,W,28,"f0a04a"); m.r(0,h+10,W,26,"c9602a"); m.r(0,h+13,W,20,"7d1626"); m.r(0,h+14,W,18,"b81f33")
    for x in range(0,W,6): m.r(x,h+11,4,1,"ffd27a"); m.p(x+(x//6%2)*3,h+12,"7d3a1a"); m.r(x,h+34,4,1,"ffd27a"); m.p(x+(x//6%2)*3,h+33,"7d3a1a")
    for _ in range(520): m.r(R.randrange(W),R.randrange(h+15,h+31),R.randrange(1,4),1,R.choice(("a81b2e","c62a3f","ad1c30")))
    floor_shadow(m,h)
    wood_door(m,28,h,("4a3a44","6b5560","2f2530"),28,50); [m.r(q,h-44,9,17,"8fb3d8") or m.r(q,h-44,9,3,"d7ecf7") for q in (18,30)]; plaque(m,28,24,"SAIR","1e4a3a","8dff72"); m.light(28,30,30,"8dff72",.5)
    cinema_door(m,105,h,1); cinema_door(m,273,h,2); cinema_door(m,398,h,None,True); picture_lamp(m,105,10); picture_lamp(m,273,10); m.put(reel(19),389,6); laurels(m,398,16); m.light(398,18,34,"ffcf87",.6)
    w,t=42,62; x=185; m.put(frame(w+8,t+8,"15121c"),x-w//2-5,9); m.extra["poster"]=[x-w//2,14,w,t]; m.r(x-15,3,30,3,"c98b36"); m.r(x-15,3,30,1,"ffe6a3"); m.r(x-9,6,18,1,"fff1b8"); m.light(x,40,60,"cfe0ff",.6)
    m.put(candy_bar(),301,h-62); m.light(334,60,58,"ffd98a",.8)
    for q in (64,146,231,442): m.put(wall_lamp(),q-5,26); m.light(q,34,52,"ffb35a",.8)
    for q in (60,152,222,448,476): strip(m,q,h-6)
    for q,s in ((146,1),(226,2)): m.prop(planter_steel(s),q,h+2)
    for q in (94,234,374): m.prop(couch(),q,158)
    m.prop(bin_(),450,158); m.prop(planter_steel(3),478,h+2); m.prop(planter_steel(4),16,160)
    for q in (48,164,304,420): m.r(q-8,160,17,3,"2a2028"); m.r(q-7,161,15,2,"ffb45a"); m.light(q,160,34,"ff9d45",.6)
    crumbs(m,((428,150),(434,155),(424,157),(350,h+44),(357,h+48),(343,h+5))); return m

ROWS=(0.397,0.471,0.545,0.619,0.693,0.779,0.866)
def seat_row(corn=()):
    """Oito poltronas acolchoadas, com porta-copos, viradas para a tela."""
    a=Art(290,28)
    for c in range(8):
        x=5+c*35; a.e(x+2,0,30,12,"b3243a"); a.r(x+2,5,30,18,"b3243a"); a.e(x+4,0,26,7,"d8536a"); a.r(x+6,1,22,1,"f08a9a"); a.r(x+2,6,2,14,"d8536a"); a.r(x+30,6,2,14,"7d1628")
        for q in (11,20): a.r(x+q,5,1,10,"8f1c2e"); a.r(x+q+1,5,1,10,"cf4a5e")
        for q in (8,16,25): a.p(x+q,9,"7d1628")
        a.r(x+3,15,28,8,"c9405a"); a.r(x+3,15,28,2,"ee8094"); a.r(x+3,21,28,3,"7d1628"); a.r(x+16,17,1,5,"a3293c")
    for c in range(9): x=1+c*35; a.r(x,9,8,18,"2f2938"); a.r(x,9,8,3,"6b617e"); a.r(x,9,8,1,"8f84a3"); a.e(x+2,13,4,4,"15121c"); a.p(x+3,14,"4a4258"); a.r(x+6,12,2,15,"211c29")
    for c in corn: a.r(c*35+2,8,5,6,"f3f1e9"); a.r(c*35+3,8,1,6,"e0555a"); a.r(c*35+5,8,1,6,"e0555a"); a.e(c*35+1,5,6,5,"ffe28a")
    return ink(a)
def speaker():
    a=Art(20,30); a.r(0,0,20,30,"1c1824"); a.r(0,0,20,1,"5d5470"); a.r(0,0,1,30,"4a4258"); a.e(5,3,10,9,"3a3347"); a.e(8,5,4,4,"6b617e"); a.e(2,13,16,15,"3a3347"); a.e(5,16,10,9,"2a2438"); a.e(8,19,4,4,"6b617e"); return ink(a)
def theater():
    from passeio import pot
    W,H,h=610,304,106; m=Map("theater",W,H,"171220"); R=random.Random(3); m.r(0,0,W,h,"332a3f")
    for x in range(6,W,50):        # paineis acusticos com fita de luz entre eles
        acoustic(m,x,14,42,66); m.shade(x+43,14,5,68,150,"15101c"); m.shade(x+45,16,1,64,120,"c9783a")
    m.r(0,0,W,9,"171220"); m.r(0,9,W,2,"c98b36"); m.r(0,9,W,1,"ffe6a3"); m.r(0,h-22,W,22,"2a2234"); m.r(0,h-22,W,2,"5d5470"); m.r(0,h-4,W,4,"171220")
    for x in range(26,W,62): strip(m,x,h-12,15)
    m.r(0,h,W,H-h,"2a2336")
    for _ in range(5200): x,y=R.randrange(W),R.randrange(h,H); m.p(x,y,R.choice(("342b42","221c2c","3a3049")))
    floor_shadow(m,h)
    for x in (42,454):        # corredores com estrelas no carpete e degraus iluminados
        m.r(x-1,h,114,H-h,INK); m.r(x,h,112,H-h,"c9602a"); m.r(x+1,h,110,H-h,"f0a04a"); m.r(x+3,h,106,H-h,"6e1626"); m.r(x+4,h,104,H-h,"8a1f33")
        for y in range(h+8,H,16):
            for q in range(x+14+(y//16%2)*10,x+104,20): m.r(q,y,3,1,"d9792e"); m.r(q+1,y-1,1,3,"f0a04a")
    for y in range(h+16,300,22):
        for x in (42,454): m.shade(x+4,y+3,104,2,50); m.r(x+4,y+2,104,1,"a83a4c")
        for x in (40,148,452,560): m.r(x,y,8,3,"2a1c20"); m.r(x+1,y,6,2,"ffd98a")
        if (y-h)//22%2==0: [m.light(x,y,22,AMBER,.75) for x in (45,151,457,563)]
    cinema_door(m,82,h,None); plaque(m,82,17,"SAIR","1e4a3a","8dff72"); picture_lamp(m,82,33,30); m.light(82,24,34,"8dff72",.5)
    m.r(266,18,78,32,INK); m.r(267,19,76,30,"c98b36"); m.r(269,21,72,26,"1c1428"); m.r(271,23,68,22,"35477f"); m.r(288,31,30,14,"1c1824"); m.e(285,23,14,14,"2a2438"); m.e(302,23,16,14,"2a2438"); m.e(289,27,6,6,"6b617e"); m.e(307,27,6,6,"6b617e"); m.e(299,33,12,12,"bcd8ff"); m.e(301,35,8,8,"ffffff"); m.light(305,40,80,"bcd8ff",1.0)      # cabine com projetor
    m.extra["beam"]=[305,40]
    for x in (222,388): m.put(speaker(),x-10,20)
    for x in (30,138,176,434,492,582): m.put(wall_lamp(),x-5,40); m.light(x,48,58,"ffa850",.8)
    for r,c in zip(ROWS,((3,),(),(6,),(1,),(),(5,),(2,))): m.prop(seat_row(c),(0.299+.0574*3.5)*W,r*H+3,base=r*H-1)
    for x in (18,592): m.prop(planter_steel(x),x,h+14)
    crumbs(m,((120,170),(126,176),(112,181),(480,220),(488,214),(474,229))); return m
