"""Museu, jardim, biblioteca e sala de jogos."""
from base import *
import os
SPR=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","jogo-museu","assets","characters")
BOOKS=("b3404a","3f6fa0","d69b3e","4a8a5a","7a4f94","e6d8b8","c66a44","2f5f6a")

def wall(m,h,paper,stripe,wain,trim,wh=26):
    """Parede do fundo: papel listrado, moldura no alto, lambri e rodape."""
    W=m.w; m.r(0,0,W,h,paper)
    for x in range(0,W,12): m.r(x,0,5,h,stripe)
    m.r(0,0,W,7,trim[1]); m.r(0,5,W,2,trim[0]); m.r(0,7,W,1,trim[2]); m.shade(0,8,W,5,45)
    y=h-wh; m.r(0,y,W,wh,wain[0]); m.r(0,y,W,3,wain[1]); m.r(0,y+3,W,1,wain[2])
    for x in range(4,W,22): m.r(x,y+7,16,wh-15,wain[2]); m.r(x+1,y+8,15,wh-16,wain[0]); m.r(x+1,y+8,15,1,wain[1])
    m.r(0,h-5,W,5,wain[2]); m.r(0,h-5,W,1,wain[1])
def floor_shadow(m,h): m.shade(0,h,m.w,5,75); m.shade(0,h+5,m.w,4,32)
def rug(m,x,y,w,h,c,e,hi):
    m.r(x-1,y-1,w+2,h+2,INK); m.r(x,y,w,h,e); m.r(x+2,y+2,w-4,h-4,c)
    for a,b,q,z in ((x+4,y+4,w-8,1),(x+4,y+h-5,w-8,1),(x+4,y+4,1,h-8),(x+w-5,y+4,1,h-8)): m.r(a,b,q,z,hi)
def portal(m,x,h,label=None,glow="ffcf87",ch=46,c=34,plate="8a3346"):
    """Porta em arco na parede do fundo; x = centro, h = chao."""
    m.put(arch(c,ch,glow),x-c//2-1,h-ch-1); 
    for k,(q,al) in enumerate(((9,70),(6,60),(3,50))): m.shade(x-c//2+4+k*3+1,h-ch+c//2-2+k*7,c-10-k*6,ch-c//2-9-k*7,al,"ffffff")
    m.r(x-c//2+4,h-10,c-8,10,"e9a95c"); m.r(x-c//2+4,h-10,c-8,1,"c8953f"); m.shade(x-c//2+4,h-ch+c//2,3,ch-c//2,50)
    if label: plaque(m,x,h-ch-14,label,plate)
def plaque(m,x,y,t,c,ink_="ffe6a3"):
    w=twidth(t)+8; m.box(x-w//2,y,w,11,c); text(m,t,x-w//2+4,y+2,ink_,"2b1a2a")
def wood_door(m,x,h,c,w=28,hh=48):
    m.r(x-w//2-4,h-hh-4,w+8,hh+4,INK); m.r(x-w//2-3,h-hh-3,w+6,hh+3,c[2]); m.put(door(w,hh,c),x-w//2-1,h-hh-1)
def shelf(w,h,seed,wood=("8a5238","a86d45","5d3528"),things=True):
    R=random.Random(seed); a=Art(w,h); a.r(0,0,w,h,wood[0]); a.r(0,0,w,3,wood[1]); a.r(0,0,2,h,wood[1]); a.r(w-2,0,2,h,wood[2])
    n=max(1,h//19); sh=(h-6)/n
    for j in range(n):
        y=3+round(j*sh); b=3+round((j+1)*sh)-3; a.r(3,y,w-6,b-y,"3b2230"); a.r(3,b,w-6,3,wood[1]); a.r(3,b+2,w-6,1,wood[2]); x=4
        while x<w-6:
            if things and R.random()<.10 and x<w-16:
                k=R.randrange(3)
                if k==0: a.e(x+1,b-8,7,7,"4a9156"); a.r(x+2,b-3,5,3,"dc8560")
                elif k==1: a.e(x+1,b-8,7,7,"5b8fd0"); a.p(x+3,b-6,"a3d67b"); a.r(x+3,b-1,3,1,"e0b45c")
                else: a.r(x+1,b-8,7,8,"e0b45c"); a.r(x+2,b-7,5,6,"ffd0de")
                x+=10; continue
            q=R.randrange(2,5); z=R.randrange(round((b-y)*.6),b-y-1); c=R.choice(BOOKS); a.r(x,b-z,q,z,c); a.r(x,b-z+2,q,1,R.choice(("ffe6a3","f3e6cf")))
            if q>2: a.shade(x+q-1,b-z,1,z,60)
            x+=q+(R.random()<.15)
    return ink(a,WOODINK)
def sofa(w,c):
    """Sofa visto de costas, para a beira de baixo da sala."""
    a=Art(w,24); a.r(2,0,w-4,20,c[0]); a.r(2,0,w-4,4,c[1]); a.r(0,6,7,15,c[1]); a.r(w-7,6,7,15,c[1]); a.r(7,18,w-14,3,c[2])
    for x in range(w//3,w-8,w//3): a.r(x,4,1,14,c[2])
    a.r(3,21,4,3,"4a2c2a"); a.r(w-7,21,4,3,"4a2c2a"); return ink(a,WOODINK)
def photo(m,x,ratio,tall=56,y=11):
    """Quadro em pe, na proporcao exata da foto: sem sobra preta."""
    w=round(tall*ratio); m.put(frame(w+8,tall+8,"15121c"),x-w//2-5,y-5); m.r(x-8,y-9,16,2,"ffe6a3"); m.extra.setdefault("photos",[]).append([x-w//2,y,w,tall]); m.light(x,y+24,60,"ffdf9e",.5)
def side_gate(m,x,y0,y1,glow):
    """Passagem aberta na parede lateral: a luz da outra sala entra pelo chao."""
    left=x==0
    for k in range(5): m.shade(0 if left else m.w-6*(5-k),y0,6*(5-k),y1-y0,26,glow)
    m.light(4 if left else m.w-4,(y0+y1)//2,64,glow,.9)
def arrow(m,x,y,left,c):
    for k in range(4): m.r(x+(k if left else 3-k),y+3-k,1,k*2+1,c)
def rosette(m,x,y,c):
    for a,b in ((0,0),(-1,1),(1,1),(0,2)): m.p(x+a,y+b,c)

# ---------------- museu ----------------
def oven():
    """Forno de pizza, lembranca deles."""
    a=Art(50,44); a.r(14,0,9,12,"8a5a4a"); a.e(1,6,36,32,"c0796a"); a.r(1,22,36,20,"c0796a")
    for y in range(22,42,5):
        a.r(1,y+4,36,1,"a55f55")
        for x in range(3+(y//5%2)*4,37,8): a.r(x,y,1,4,"a55f55")
    a.e(8,16,22,20,"4a2430"); a.r(8,26,22,9,"4a2430"); a.e(11,22,16,14,"e8662f"); a.e(14,26,10,9,"ffc04a"); a.r(6,35,26,3,"e6d0ae"); a.r(10,39,18,4,"4a2430")
    for x in (11,16,21): a.e(x,38,5,5,"a86d45")
    return ink(a)
def pizzas():
    a=Art(34,20); a.r(0,4,34,7,"a86d45"); a.r(0,4,34,1,"d69b62"); a.r(0,10,34,2,"5d3528"); a.r(2,12,3,8,"8a5238"); a.r(29,12,3,8,"8a5238")
    for x in (2,12,22): a.e(x,1,10,6,"d69b3e"); a.e(x+1,2,8,4,"ffd98a"); a.p(x+3,3,"c9404a"); a.p(x+6,4,"c9404a"); a.p(x+5,2,"4a9156")
    return ink(a,WOODINK)
def book_piles():
    a=Art(46,28)
    def pile(x,y,n,w):
        for i in range(n): c=BOOKS[(i*3+x)%8]; a.r(x+i%2,y-i*4,w,4,c); a.r(x+i%2+w-2,y-i*4+1,2,2,"f3e6cf"); a.r(x+i%2,y-i*4+3,w,1,"3b2230")
    pile(2,20,3,16); pile(27,20,5,16); a.poly([(10,22),(21,19),(21,25),(10,27)],"fff8ea"); a.poly([(21,19),(33,22),(33,27),(21,25)],"f3e6cf"); a.l(13,23,19,21,"a99a8c"); a.l(24,21,30,23,"a99a8c"); return ink(a,WOODINK)
def pedestal(kind):
    a=Art(20,44); a.r(3,22,14,18,"ead9bb"); a.r(13,22,4,18,"cbb394"); a.r(1,19,18,4,"f6ead2"); a.r(1,40,18,4,"d7c19f")
    if kind==0: a.e(4,4,12,14,"c66a44"); a.r(7,1,6,4,"c66a44"); a.r(6,0,8,2,"e8894a"); a.r(5,9,10,2,"2b1a2a"); a.r(7,17,6,2,"8f3a38"); a.e(6,5,4,5,"e8894a")
    else:
        for j,row in enumerate((".111.111.","111111111","111111111","111111111",".1111111.","..11111..","...111...","....1....")):
            for i,k in enumerate(row):
                if k=="1": a.p(5+i,7+j,"fff1b8" if i<4 and j<3 else "e0b45c")
        a.r(8,15,4,4,"a97838")
    return ink(a)
def planter(seed=1):
    a=Art(30,24); a.put(bush(seed,26,16,0,FL[:3]),1,0); a.r(3,13,24,10,"ead9bb"); a.r(1,12,28,3,"f6ead2"); a.r(3,21,24,2,"cbb394"); return ink(a)
def painting(w,h,k):
    a=Art(w,h); a.put(frame(w-2,h-2,"8fc6dd"),0,0); x,y,q,z=4,4,w-8,h-8
    if k==0: a.r(x,y,q,z,"8fd0f2"); a.e(x+q-7,y+1,5,5,"fff1b8"); a.poly([(x,y+z-1),(x+q*.3,y+5),(x+q*.65,y+z-1)],"6b7fb0"); a.poly([(x+q*.3,y+z-1),(x+q*.7,y+7),(x+q-1,y+z-1)],"4a5f94"); a.r(x,y+z-4,q,4,"5fb06c")
    elif k==1: a.r(x,y,q,z,"f7a77a"); a.r(x,y,q,z//3,"c25d8a"); a.e(x+q//2-4,y+z//2-4,8,8,"ffe28a"); a.r(x,y+z*2//3,q,z-z*2//3,"4a5fa0"); a.r(x+q//2-3,y+z*2//3+1,6,1,"ffe28a")
    else:
        a.r(x,y,q,z,"2c3768"); a.e(x+q-7,y+2,5,5,"f3e6cf"); a.r(x,y+z-4,q,4,"2b6150")
        for i in range(7): a.p(x+i*5%q,y+i*3%(z-5),"fff1cf")
    return a
def scale2(im):
    """Dobra o desenho arredondando as diagonais, sem criar pixels gigantes."""
    w,h=im.size; s=im.load(); o=Image.new("RGBA",(w*2,h*2)); d=o.load(); g=lambda x,y:s[x,y] if 0<=x<w and 0<=y<h else (0,0,0,0)
    for y in range(h):
        for x in range(w):
            p,a,b,c,e=g(x,y),g(x,y-1),g(x+1,y),g(x-1,y),g(x,y+1)
            d[x*2,y*2]=a if c==a and c!=e and a!=b else p; d[x*2+1,y*2]=b if a==b and a!=c and b!=e else p
            d[x*2,y*2+1]=c if e==c and e!=b and c!=a else p; d[x*2+1,y*2+1]=e if b==e and b!=a and e!=c else p
    return o
def statue():
    """Os dois de marmore, lado a lado."""
    a=Art(92,74)
    for n,x in (("ele",-2),("ela",34)):
        im=Image.open(os.path.join(SPR,n+".png")).convert("RGBA").crop((0,0,48,48)).crop((8,9,40,45)); q=im.load()
        for y in range(im.height):
            for z in range(im.width):
                r,g,b,al=q[z,y]
                if al: v=.62+.38*min(1,(r*3+g*5+b*2)/10/255*1.15); q[z,y]=(int(240*v),int(234*v),int(238*v),255)
        a.put(scale2(im),x,0)
    return a
def garden():
    m=Map("garden",462,246,"2b3d58"); h=90; R=random.Random(2)
    stones(m,0,0,462,h,("d8bd98","cdae87","a98a72"),22,11,3); [m.l(q,z,q+5,z+3,"b5957a") for q,z in ((90,30),(160,50),(300,44),(392,28),(20,50))]; m.r(0,0,462,6,"f6ead2"); m.r(0,6,462,2,"a98a72"); m.shade(0,8,462,6,50)
    m.r(0,h,462,160,"2c7f96")
    for y in range(h+4,246,3):
        for x in range(y*7%23,462,23): m.r(x+R.randrange(9),y,R.randrange(3,9),1,R.choice(("3a93a8","3a93a8","48a6b6","256f87")))
    m.r(0,h,462,5,"1f5f78")
    for x in (66,140,308,382):      # colunas e luzes refletidas na agua
        for k in range(44):
            if k%3!=2: m.r(x+3+(k%4==1),h+5+k,12-k//6,1,"4f9fae" if k<22 else "3f90a5")
    for x in (30,108,350,428):
        for k in range(60):
            if k%4 in(0,1): m.r(x-2+((k//4)%3-1),h+6+k,5-k//20,1,"e0b878" if k<34 else "7fa6a0")
    m.put(arch(112,88,"6b5a72"),174,1); m.e(181,8,98,98,"7d6a86"); m.r(181,54,98,33,"7d6a86")
    m.e(150,h-24,162,46,"8a6a58"); m.e(150,h-28,162,46,"f1e0c2"); m.e(154,h-26,154,40,"dcc19b")
    m.r(0,h-3,160,3,"f1e0c2"); m.r(302,h-3,160,3,"f1e0c2")
    for x in (66,140,308,382): m.put(column(82,12),x,6)
    for x in (30,108,350,428): m.put(wall_lamp(),x-5,32); m.light(x,40,66,AMBER,.9)
    for x,s in ((0,1),(44,2),(92,3),(332,4),(368,5),(404,6),(430,7)):
        for k in range(26):
            q,z=x+R.randrange(34),8+R.randrange(26+k); m.put(foliage(11,8,s*k+k,GREENS[k%2],4),q-5,z-4)
            if k%2: flower(m,q,z,R.choice(("f7a1b5","ffcbd5","fff1ea")))
    for x in (14,52,92,126,336,370,410,446): m.put(bush(x,38,20,x%2,["f7a1b5","ffcbd5","fff1ea"]),x-20,h-19)
    b=Art(96,20); b.r(0,0,96,5,"fffaf0"); b.r(3,5,90,12,"ead9bb"); b.r(3,5,90,1,"c9a982"); b.r(0,16,96,4,"d7c19f"); text(b,"AMOR",37,7,"a97838")
    m.prop(ink(b),231,h+2,base=h); m.prop(statue(),231,h-15,base=h+1); m.light(231,44,92,"fff0cf",.28)
    for x in (166,296): m.prop(planter(x),x,h+8)
    planks(m,213,h+16,36,140,("b98055","a8714b","7a4c36"),6,7); m.shade(253,h+20,5,130,60,"0b2233")
    post=Art(5,14); post.r(0,0,5,14,"a86d45"); post.r(0,0,5,2,"e0a870"); post=ink(post,WOODINK)
    for x in (209,248):
        m.r(x,h+16,5,140,"5d3528"); m.r(x+1,h+16,3,140,"a86d45"); m.r(x+1,h+16,1,140,"d69b62")
        for y in range(h+24,256,22): m.prop(post,x+2,y)
    for x,y,f in ((64,150,1),(128,122,0),(176,196,1),(50,214,0),(120,178,1),(300,126,1),(388,140,1),(346,206,0),(292,214,1),(424,196,1),(404,118,0)):
        m.e(x-9,y-4,20,11,"256f87"); m.e(x-9,y-5,19,10,"3a8a55"); m.e(x-8,y-5,17,8,"6bbf72"); m.poly([(x,y-1),(x+10,y-5),(x+10,y)],"2c7f96")
        if f:
            for dx,c in ((-4,"eb9ab4"),(4,"eb9ab4"),(-2,"ffcbd5"),(2,"ffcbd5"),(0,"fff1f4")): m.r(x+dx-1,y-6-(0 if abs(dx)>3 else 2),3,5,c)
            m.p(x,y-5,"ffe28a")
    for x in (6,456):
        for y in range(h+26,256,38): m.prop(bush(y+x,32,22,1,["f7a1b5","fff1ea"]),x,y)
    return m

# ---------------- biblioteca e jogos ----------------
def library():
    m=Map("library",522,174,"2a1c2c"); h=98; wall(m,h,"7d3f4b","864751",("7a4a35","9c6545","53301f"),("e0b45c","a97838","5d3528"),20)
    planks(m,0,h,522,76,("a5693f","9a6038","71422b"),8,3); floor_shadow(m,h)
    P=(138,279,422); m.put(shelf(34,84,3),18,h-87); side_gate(m,0,h+4,h+42,"ffcf87"); m.prop(column(84,12,("a86d45","8a5238","5d3528")),9,h+3); plaque(m,28,1,"MUSEU","5d3528"); arrow(m,4,3,True,"ffe6a3")
    for x,w in ((62,38),(176,66),(318,66),(462,58)): m.put(shelf(w,84,x),x,h-87)
    for x,r in zip(P,(.75,.75,.75)): photo(m,x,r); m.put(shelf(64,20,x,things=False),x-33,h-23)
    for x in (103,174,315,386,458): m.put(wall_lamp(),x-5,34); m.light(x,42,56,AMBER,.6)
    for s in (0,11): m.l(216+s,h+4,222+s,16,"d69b62",2)      # escada de rodinha
    for y in range(22,h,10): m.r(217+round((h-y)*.07),y,12,2,"a86d45")
    rug(m,96,h+12,330,40,"8a3346","d69b3e","c9566b")
    for x in range(120,410,26): rosette(m,x,h+31,"ffd98a")
    g=("4a7a5c","5f9670","2f5540"); m.prop(sofa(64,g),196,170); m.prop(sofa(64,g),354,170)
    t=Art(34,28); t.r(15,16,4,9,"5d3528"); t.r(9,25,16,3,"5d3528"); t.e(0,9,34,12,"a86d45"); t.e(1,8,32,10,"d69b62"); t.r(5,8,11,4,"b3404a"); t.r(6,5,10,3,"3f6fa0"); t.r(21,1,8,6,"fff6d0"); t.r(23,7,4,5,"e0b45c"); m.prop(ink(t,WOODINK),275,168); m.light(277,146,70,AMBER,.9)
    for x,s in ((58,4),(484,5)): m.prop(pot(s),x,166)
    for x in (112,438): m.prop(shelf(42,40,x),x,174)
    return m
def gaming():
    import jogos as g
    m=Map("gaming",522,174,"1c1733"); h=98; wall(m,h,"262048","2a244f",("332b60","5d52a0","1f1a3a"),("5ad1ff","2b2552","c77bff"),16)
    m.r(0,h,522,76,"2a2549")
    for j in range(0,76,12):
        for i in range(-(j//12%2)*12,522,24): m.r(i+12,h+j,12,12,"302a54"); m.p(i+12,h+j,"3f3870")
    for x in range(0,522,58):       # paineis com fita de LED
        m.r(x,8,1,h-24,"1c1733"); m.r(x+1,8,1,h-24,"3a3268")
    floor_shadow(m,h); m.r(0,h-5,522,1,"c77bff"); m.shade(0,h,522,3,60,"c77bff")
    for k,q in enumerate("AXBY"): g.button(m,q,15+k*22,11); m.light(21+k*22,17,26,g.LETTERS[q][0],.55)
    P=(134,262,389); RATIO=(.75,.75,.5625)        # a primeira foto da visita, perto da porta, e 9x16
    m.put(g.desk(),4,h-67); m.light(40,h-46,56,"7fb0ff",.8); m.light(94,h-40,36,"ff6fd0",.6)
    m.put(g.screen(52,32,0),158,16); m.light(185,34,66,"ffab8a",.95); m.put(g.cabinet(0),158,h-34); m.put(g.series_s(),219,h-48); m.light(228,h-34,34,"8dff72",.7)
    for x,r in zip(P,RATIO): photo(m,x,r)
    m.put(g.games(66,82,7),293,h-85); m.light(327,40,54,"5ad1ff",.6)
    m.put(g.games(48,60,11),424,h-63); g.orb(m,424,10,19); g.windows(m,450,12,7); m.light(433,20,34,"3fd03f",.8); m.light(457,20,34,"4ac3ff",.8); m.light(449,h-30,44,"c77bff",.5)
    for k,x in ((3,P[0]),(2,P[1]),(1,P[2])):      # movel baixo sob cada foto
        c=g.cabinet(k).im.crop((0,0,64,25)); m.put(c,x-32,h-26); m.r(x-32,h-2,64,2,"15121c")
    m.put(g.series_x(),95,h-30); m.light(103,h-24,32,"5fd35f",.9)
    side_gate(m,522,h+4,h+38,"c77bff"); m.prop(column(84,12,("5d52a0","4b4280","2b2552")),513,h+3); plaque(m,492,1,"MUSEU","231d45","5ad1ff"); arrow(m,516,3,False,"5ad1ff")
    rug(m,140,h+13,250,40,"241f45","7f5fe0","5ad1ff")
    R_=(("o",""),("b","A"),("w",""),("k","W"),("b","B"),("o",""),("k","A"),("b","X"),("w",""),("k","S"),("b","Y"))      # Xbox e PC no tapete
    for (t,q),x in zip(R_,range(155,380,21)):
        if t=="b": g.button(m,q,x,h+26)
        elif t=="w": g.windows(m,x,h+26,6)
        elif t=="k": g.key(m,q,x,h+26)
        else: g.orb(m,x-1,h+25,15)
    for q,x,y in (("W",62,h+18),("A",49,h+32),("S",62,h+32),("D",75,h+32)): g.key(m,q,x,y)      # WASD no piso, perto do PC
    g.orb(m,437,h+22,27)
    m.prop(g.chair(),44,h+5,base=h+1)
    s=("3f3a6e","5f58a0","2a2650"); m.prop(sofa(84,s),190,171); m.prop(sofa(84,s),344,171); m.prop(g.coffee(),267,171); m.light(267,150,64,"7fb0ff",.6)
    for x,c in ((62,("e0555a","ff8da8","a3293c")),(112,("2f9fb0","5ad1ff","1f6f80")),(424,("7f5fe0","b79cff","4f3aa0"))): b=Art(30,20); b.e(0,2,30,18,c[2]); b.e(0,0,30,17,c[0]); b.e(5,1,16,8,c[1]); m.prop(ink(b),x,168)
    m.prop(pot(6),480,168); m.prop(pot(2),18,168)
    return m
