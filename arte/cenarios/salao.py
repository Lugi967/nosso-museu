"""Entrada do museu, no mesmo desenho da sala original: abside com a porta do jardim ao fundo,
tapete em cruz e as portas de jogos e livros nas alas. Coordenadas = imagem original / 3."""
from dentro import *
STONE=("ecd2ac","f8e6c8","c9a57e","9c7656"); BRICK=("7c4c3b","93604a","54322b"); WALL=("e9bd8f","f3cfa4","cf9c70")

def pillar(h,w=11):
    """Coluna classica com capitel e aneis."""
    a=Art(w+6,h); x=3; a.r(x,6,w,h-14,STONE[0]); a.r(x,6,2,h-14,STONE[1]); a.r(x+w-3,6,3,h-14,STONE[2]); a.r(x+w//2,8,1,h-18,"dcbc94")
    a.r(0,0,w+6,4,STONE[1]); a.r(0,3,w+6,2,STONE[2]); a.r(1,5,w+4,2,STONE[0]); a.r(1,h-9,w+4,3,STONE[0]); a.r(1,h-7,w+4,1,STONE[2]); a.r(0,h-6,w+6,6,STONE[0]); a.r(0,h-6,w+6,1,STONE[1]); a.r(0,h-2,w+6,2,STONE[2])
    for y in range(34,h-20,44): a.r(x-1,y,w+2,3,STONE[1]); a.r(x-1,y+3,w+2,1,STONE[2])
    return ink(a,WOODINK)
def leaf(w,h,left=True):
    """Folha de porta de madeira, arredondada no alto."""
    a=Art(w,h); c=("a8642f","c98345","7a4322"); a.e(0,0,w,w+6,c[0]); a.r(0,w//2+2,w,h-w//2-2,c[0])
    for x in range(3,w-1,4): a.r(x,5 if 4<x<w-5 else 9,1,h-8,c[2]); a.r(x+1,5 if 4<x<w-5 else 9,1,h-8,c[1])
    a.r(0,10,2,h-10,c[1]); a.r(w-2,10,2,h-10,c[2]); a.r(1,h//2-2,w-2,5,c[0]); a.r(1,h//2-2,w-2,1,c[1]); a.r(1,h//2+2,w-2,1,c[2]); a.r(1,h-6,w-2,5,c[0]); a.r(1,h-6,w-2,1,c[1])
    k=w-6 if left else 3; a.e(k,h//2+6,4,4,"ffd24a"); a.p(k+1,h//2+7,"fff3b8"); q=0 if left else w-3
    for y in (12,h-14): a.r(q,y,3,5,"e0a53a")
    return ink(a,"4a2818")
def doorway(w,h):
    """Vao escuro em arco de pedra; o piso continua la dentro."""
    a=Art(w+12,h+8); R=(w+12)//2; a.e(0,0,w+12,w+12,STONE[0]); a.r(0,R,w+12,h+8-R,STONE[0])
    for t in range(-165,0,27): x,y=R+math.cos(math.radians(t))*R,R+math.sin(math.radians(t))*R; a.l(R,R,x,y,STONE[3])
    for y in range(R+6,h+6,11): a.r(0,y,6,1,STONE[3]); a.r(w+6,y,6,1,STONE[3])
    a.poly([(R-5,-1),(R+4,-1),(R+3,9),(R-4,9)],STONE[1]); a.e(5,5,w+2,w+2,STONE[3]); a.r(5,R,w+2,h,STONE[3]); a.e(6,6,w,w,"120c12"); a.r(6,R,w,h+8-R,"120c12")
    for k in range(4): a.r(6,h+7-k*5,w,1,"4a3630"); a.shade(6,h+3-k*5,w,5,max(0,90-k*26),"a8805e"); [a.p(q,h+5-k*5,"4a3630") for q in range(8+k%2*4,w+5,8)]
    return ink(a,WOODINK)
def laurel(m,x,y,c="a86f45"):
    for s in (-1,1):
        for k in range(8): t=math.radians(70-k*21); q,z=x+s*(2+math.cos(t)*9),y+math.sin(t)*10; m.r(round(q),round(z),2,2,c); m.p(round(q+s*2),round(z-1),c); m.p(round(q-s),round(z-2),c)
def urn():
    a=Art(28,40); a.put(bush(5,26,18,0,["fff1cf","fff8ea","ffd98a"]),0,0); a.r(6,16,16,4,STONE[1]); a.poly([(6,20),(21,20),(17,29),(10,29)],STONE[0]); a.r(16,20,4,6,STONE[2]); a.r(11,29,6,3,STONE[2]); a.r(5,32,18,7,STONE[0]); a.r(5,32,18,2,STONE[1]); a.r(17,34,6,5,STONE[2]); return ink(a,WOODINK)
def lectern():
    """Pulpito de latao com a plaquinha."""
    a=Art(24,42); a.poly([(3,2),(22,6),(19,20),(0,15)],"a86a2c"); a.poly([(5,4),(20,7),(17,18),(2,14)],"fbe9c6"); a.l(6,8,16,11,"c9a57e"); a.l(5,11,15,14,"c9a57e"); a.r(10,18,4,18,"c98b36"); a.r(10,18,1,18,"f0bd62"); a.r(8,24,8,2,"f0bd62"); a.r(8,33,8,2,"e0a53a"); a.e(4,35,16,6,"c98b36"); a.e(5,35,14,3,"f0bd62"); return ink(a,WOODINK)
def lantern():
    a=Art(11,22); a.r(4,0,3,2,"8a5a24"); a.poly([(5,1),(9,5),(1,5)],"b8782e"); a.r(1,5,9,2,"e0a53a"); a.r(2,7,7,9,"ffcf6a"); a.r(4,8,3,7,"fff4c4"); a.r(2,7,1,9,"b8782e"); a.r(8,7,1,9,"b8782e"); a.r(1,16,9,2,"e0a53a"); a.r(3,18,5,2,"b8782e"); a.r(5,20,1,2,"8a5a24"); return ink(a,WOODINK)
def books():
    a=Art(60,46)
    def vol(x,y,w,c,d): a.poly([(x,y+4),(x+5,y),(x+w,y+2),(x+w-4,y+6)],c); a.r(x,y+4,w-4,6,d); a.r(x+2,y+6,w-7,2,"f6e6c4"); a.r(x+5,y+4,2,6,"e0a53a"); a.r(x+w-12,y+4,2,6,"e0a53a"); a.poly([(x+w-4,y+6),(x+w,y+2),(x+w,y+7),(x+w-4,y+10)],"f6e6c4")
    vol(31,18,27,"b8433f","8f2f30"); vol(33,9,25,"4a8a4f","2f6b3a"); vol(32,0,25,"4668b0","2f4a88"); vol(1,23,26,"b8433f","8f2f30"); vol(4,14,22,"4a8a4f","2f6b3a")
    a.poly([(18,39),(30,32),(37,36),(29,45)],"fff3d8"); a.poly([(37,36),(52,35),(46,45),(29,45)],"f6e2bc"); a.l(37,36,29,45,"a97b50"); [a.l(24+k*2,38+k*2,32+k,34+k*2,"b89b7a") for k in range(3)]; [a.l(37+k,39+k*2,48-k,38+k*2,"b89b7a") for k in range(3)]; a.l(18,40,28,46,"8f2f30"); a.l(30,46,46,46,"8f2f30"); return ink(a,WOODINK)
def hall():
    W,H=352,304; m=Map("hall",W,H,"0d0a12"); X=176; R=random.Random(9)
    def both(f):        # tudo e espelhado em torno do tapete
        f(lambda x,w=0:x,1); f(lambda x,w=0:W-x-w,-1)
    # parede externa de tijolo, com o recorte nos cantos de cima
    for x,y,w,h in ((0,17,W,H-17),(81,0,190,40)): bricks(m,x,y,w,h,BRICK[0],BRICK[2],(9,6)); m.r(x,y,w,1,BRICK[1])
    m.r(12,24,W-24,H-38,STONE[3]); m.r(13,25,W-26,H-40,STONE[0]); m.r(84,3,184,40,STONE[0]); m.r(84,3,184,2,STONE[1])
    # piso de lajotas claras
    fl=Art(W,H,"dcb48c")
    for j,y in enumerate(range(80,H,9)):
        x=-(j%2)*9
        while x<W: w=R.randrange(17,25); c=R.choice(("dcb48c","e2bd96","d6ac83","dfb890")); fl.r(x,y,w,9,c); fl.r(x,y,w,1,"edcda6"); fl.r(x,y+8,w,1,"b98f6a"); fl.r(x+w-1,y,1,9,"b98f6a"); x+=w
    mask=Image.new("L",(W,H)); ImageDraw.Draw(mask).polygon([(80,78),(271,78),(271,176),(W-50,186),(W-24,252),(W-24,282),(24,282),(24,252),(50,186),(80,176)],fill=255); m.im.paste(fl.im,(0,0),mask)
    # abside: paineis com louros, porta do jardim
    m.r(88,8,176,72,WALL[0]); m.r(88,8,176,3,WALL[2]); m.r(88,74,176,6,STONE[0]); m.r(88,74,176,1,STONE[1]); m.r(88,79,176,1,STONE[3])
    for x in (118,234): m.r(x-13,14,26,50,WALL[2]); m.e(x-13,8,26,20,WALL[2]); m.r(x-12,16,25,48,WALL[1]); m.e(x-12,9,25,18,WALL[1]); laurel(m,x,32)
    # alas: parede alta de pessego, com rodape inclinado
    def wing(q,s):
        x=q(22,56); m.r(x,33,56,146,WALL[0]); m.r(x,33,56,4,WALL[2]); m.r(x,33,56,1,STONE[3])
        for y in range(42,176,7):
            for k in range(3): z=q(R.randrange(24,74),3); m.r(z,y,3,1,R.choice((WALL[1],WALL[2])))
        m.poly([(q(22),178),(q(50),178),(q(50),187),(q(34),232),(q(24),258),(q(22),258)],WALL[0]); m.poly([(q(50),180),(q(54),180),(q(36),236),(q(24),264),(q(24),256),(q(34),230)],STONE[1]); m.l(q(54),180,q(36),236,STONE[3]); m.l(q(36),236,q(24),264,STONE[3])
        m.r(q(13,10),258,10,24,STONE[0]); m.r(q(13,10),258,10,1,STONE[1])
    both(wing)
    m.shade(82,80,188,5,70)
    # tapete em cruz com galao dourado
    def carpet(k,c):
        m.r(141+k,78,70-2*k,H-92,c)
        for q in (lambda x:x,lambda x:W-x): m.poly([(q(150),187+k),(q(104),187+k),(q(82),174+k*1.2),(q(66+k),184+k*.4),(q(96),208-k),(q(150),208-k)],c)
    carpet(-1,"5a2a1a"); carpet(0,"d9792e"); carpet(1,"f0a04a"); carpet(2,"c9602a"); carpet(7,"7d1626"); carpet(8,"b81f33"); m.r(141,188,70,20,"b81f33"); m.r(149,78,54,H-92,"b81f33")
    for y in range(81,290,6):       # renda do galao
        for x in (143,205):
            if not 182<y<210: m.r(x,y,4,1,"ffd27a"); m.r(x+1,y+2,3,1,"7d3a1a"); m.p(x+(y//6%2)*3,y+3,"ffd27a")
    for x in range(98,141,6):
        for q in (x,W-x-4): m.r(q,189,4,1,"ffd27a"); m.p(q+1,191,"7d3a1a"); m.r(q,205,4,1,"ffd27a"); m.p(q+1,203,"7d3a1a")
    for _ in range(420):
        x,y=R.randrange(150,202),R.randrange(80,288); m.r(x,y,R.randrange(1,4),1,R.choice(("a81b2e","c62a3f","ad1c30")))
    # portas
    m.put(doorway(31,51),154,18); m.put(leaf(22,56,False),188,26)
    def side(q,s):
        d=doorway(21,74); m.put(d,q(43,d.w),96); m.poly([(q(48),178),(q(72),178),(q(82),174),(q(66),186)],"f0c98a"); m.l(q(48),180,q(66),187,"b98248")
        a=leaf(19,80,s<0); z=Art(a.w,a.h+7)
        for x in range(a.w): d_=round((a.w-1-x if s>0 else x)*.32); z.im.paste(a.im.crop((x,0,x+1,a.h)),(x,d_))
        m.put(z,q(31,z.w),113)
    both(side)
    for x in (98,138): [m.put(pillar(81),q-8,0) for q in (x,W-x)]
    for q in (80,W-80): m.prop(pillar(150,9),q,181,base=176)
    for q in (19,W-19): m.put(pillar(228,9),q-8,33)
    for y in (57,119,186):
        for q in (34,W-34): m.put(lantern(),q-6,y); m.light(q,y+12,62,"ffab4a",.85)
    m.light(170,66,52,"d8ffb8",.5); m.light(60,150,46,"b9a0ff",.55); m.light(W-60,150,46,"ffcf87",.55)
    # muro da frente com pilares e portao aberto
    m.r(22,281,W-44,9,STONE[0]); m.r(22,281,W-44,2,STONE[1]); m.r(22,288,W-44,2,STONE[3]); bricks(m,12,290,W-24,14,BRICK[0],BRICK[2],(14,6)); m.r(146,281,60,23,"dcb48c"); m.r(149,281,54,11,"b81f33"); m.r(149,291,54,1,"f0a04a"); m.r(142,292,68,12,"f1d7ae"); m.r(142,292,68,1,"fff1d0"); m.r(142,298,68,1,"c9a57e")
    post=Art(13,28); post.r(1,4,11,24,STONE[0]); post.r(9,4,3,24,STONE[2]); post.r(0,0,13,5,STONE[1]); post.r(0,4,13,1,STONE[3]); post=ink(post,WOODINK)
    for q,l in ((136,True),(216,False)): m.prop(post,q,304); m.prop(leaf(13,44,l),q+(14 if l else -14),302,base=300)
    for q in (118,234): m.prop(urn(),q,87)
    m.prop(lectern(),92,184); m.prop(flip(lectern()),W-92,184)
    m.prop(oven(),54,247); m.light(48,233,60,"ff8d45",1.0); m.prop(pizzas(),92,249,base=248); m.prop(books(),282,246)
    for q in (97,W-97): m.prop(planter(q),q,284)
    return m
