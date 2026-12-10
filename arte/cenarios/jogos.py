"""Pecas da sala de jogos: Xbox, PC, controles, TV, computador com luzes e estante de jogos."""
from base import *

def orb(a,x,y,n=15):
    """Esfera do Xbox."""
    a.e(x,y,n,n,"107c10"); a.e(x+1,y+1,n-2,n-3,"2fb52f"); k=n-5
    for w,c in ((3,"f2fff2"),): a.l(x+2,y+3,x+2+k,y+2+k,c,2); a.l(x+2+k,y+3,x+2,y+2+k,c,2)
    a.r(x+n//2-1,y+n//2-1,3,3,"f2fff2")
LETTERS={"A":("5fd35f","01110 10001 10001 11111 10001 10001 10001"),"B":("ff5f5f","11110 10001 10001 11110 10001 10001 11110"),"X":("5fa8ff","10001 10001 01010 00100 01010 10001 10001"),"Y":("ffd24a","10001 10001 01010 00100 00100 00100 00100"),
 "W":("e6e8ff","10001 10001 10001 10101 10101 11011 10001"),"S":("e6e8ff","01111 10000 10000 01110 00001 00001 11110"),"D":("e6e8ff","11110 10001 10001 10001 10001 10001 11110")}
def glyph(a,k,x,y,c=None):
    for j,row in enumerate(LETTERS[k][1].split()):
        for i,b in enumerate(row):
            if b=="1": a.p(x+i,y+j,c or LETTERS[k][0])
def button(a,k,x,y):
    """Botao redondo do controle do Xbox."""
    a.e(x,y,13,13,LETTERS[k][0]); a.e(x+1,y+1,11,11,"1c1a30"); glyph(a,k,x+4,y+3)
def key(a,k,x,y,c="7f8bff"):
    """Tecla de teclado."""
    a.r(x,y,12,13,c); a.r(x+1,y+1,10,9,"1c1a30"); a.r(x+1,y+10,10,2,"4b4f9c"); glyph(a,k if k!="A" else "A",x+4,y+2,"e6e8ff")
def windows(a,x,y,n=6,c="4ac3ff"):
    for i in (0,1):
        for j in (0,1): a.r(x+i*(n+1),y+j*(n+1),n,n,c)
def series_x():
    """Xbox Series X: torre preta com grade verde no topo."""
    a=Art(17,28); a.r(0,0,17,28,"201d2a"); a.r(0,0,17,5,"15131c"); [a.p(x,y,"3fd03f") for x in range(2,16,2) for y in (1,3)]; a.r(0,5,17,1,"3a3747"); a.r(0,5,1,23,"3a3747"); a.r(3,8,3,3,"e6f5e6"); a.r(3,23,6,1,"4a4758"); a.r(12,22,2,2,"5fd35f"); return ink(a)
def series_s():
    """Xbox Series S: torre branca com a grade redonda preta."""
    a=Art(17,28); a.r(0,0,17,28,"f2f4fa"); a.r(0,0,17,1,"ffffff"); a.r(13,1,4,27,"d3d8e6"); a.e(2,3,12,12,"15131c"); [a.p(x,y,"3a3747") for x in range(4,13,2) for y in range(5,14,2)]; a.r(3,23,6,1,"8a8fb0"); a.r(12,22,2,2,"5fd35f"); return ink(a)
def xbox_pad(body="1f1d2a",edge="3fd03f"):
    """Controle do Xbox: guia iluminado e ABXY coloridos."""
    a=Art(19,12); a.r(3,1,13,7,body); a.e(0,1,8,10,body); a.e(11,1,8,10,body); a.r(3,1,13,1,edge); a.r(8,2,3,3,"e6ffe6"); a.p(4,3,"8a8fb0"); a.r(4,4,2,2,"6f7390"); a.r(11,6,2,2,"6f7390"); a.p(7,7,"8a8fb0")
    for x,y,k in ((14,2,"Y"),(13,3,"X"),(15,3,"B"),(14,4,"A")): a.p(x,y,LETTERS[k][0])
    return ink(a)
def scene(w,h,k):
    """O que esta passando na tela: aventura, corrida ou espaco."""
    a=Art(w,h)
    if k==0:
        for y in range(h): a.r(0,y,w,1,("3a2f7a","5d3f94","a3529c","e8707f","ffab6b","ffd98a")[min(5,y*8//h)])
        a.e(w*.60,h*.34,h*.34,h*.34,"fff1b8"); a.poly([(0,h*.75),(w*.2,h*.36),(w*.4,h*.75)],"4a3478"); a.poly([(w*.3,h*.8),(w*.62,h*.5),(w,h*.8)],"3a2a66"); a.r(0,round(h*.74),w,h,"241c48")
        a.poly([(0,h),(0,h*.62),(w*.34,h*.66),(w*.42,h)],"15112e"); x,y=round(w*.24),round(h*.64)
        a.r(x-1,y-7,3,4,"ffab6b"); a.r(x-2,y-4,5,5,"15112e"); a.r(x-4,y-5,2,6,"c9404a"); a.l(x+3,y-9,x+3,y,"cfd3dc")
        a.r(2,2,14,2,"e0555a"); a.r(2,5,9,1,"5ad1ff"); a.box(w-11,h-9,9,7,"2f6b45","fff1cf")
    elif k==1:
        a.r(0,0,w,h//2,"2b3f8f"); a.r(0,h//3,w,h//6+1,"7a5fc4"); a.r(0,h//2,w,h,"2f7a5a"); a.poly([(w*.46,h*.5),(w*.54,h*.5),(w*.95,h),(w*.05,h)],"3a3750")
        for i in range(4): y=h*.55+i*i*h*.05; a.r(w//2-i//2,round(y),1+i,2+i//2,"ffe6a3")
        for i in range(8): z=round(4+(i*7)%9); a.r(i*w//8,h//2-z,w//8-1,z,("1f2f5f","2c3f7a")[i%2]); a.p(i*w//8+2,h//2-z+2,"ffd98a")
        x=w//2; a.r(x-7,h-9,15,6,"c9404a"); a.r(x-5,h-12,11,4,"8fd0f2"); a.r(x-6,h-6,3,1,"ffd98a"); a.r(x+4,h-6,3,1,"ffd98a"); a.r(x-7,h-3,3,2,"15112e"); a.r(x+5,h-3,3,2,"15112e")
        a.r(2,2,12,3,"15112e"); a.r(3,3,8,1,"8dff72")
    else:
        a.r(0,0,w,h,"120f2c"); R=random.Random(w)
        for _ in range(w*h//22): a.p(R.randrange(w),R.randrange(h),R.choice(("fff1cf","7fb0ff","c77bff")))
        a.e(w*.56,h*.16,h*.6,h*.6,"4a6fd0"); a.e(w*.58,h*.16,h*.46,h*.46,"7fb0ff"); a.l(w*.46,h*.60,w*.98,h*.34,"ffab6b",2)
        x,y=round(w*.24),round(h*.62); a.poly([(x-8,y-5),(x+9,y),(x-8,y+5),(x-5,y)],"cfd3dc"); a.r(x-12,y-1,5,2,"ff8d45")
    for y in range(1,h,3): a.shade(0,y,w,1,22)
    a.shade(2,1,max(2,w//6),h-2,26,"ffffff"); return a
def screen(w,h,k,glow="5ad1ff"):
    a=Art(w+4,h+4); a.r(0,0,w+4,h+4,"15131f"); a.r(0,0,w+4,1,"4a4668"); a.put(scene(w,h,k),2,2); a.r(w//2-1,h+3,5,1,glow); return ink(a)
def tower():
    """Gabinete com vidro e ventoinhas coloridas."""
    a=Art(18,32); a.r(0,0,18,32,"1c1930"); a.r(0,0,18,1,"4a4668"); a.r(2,3,11,26,"2a2448"); a.r(15,3,1,24,"c77bff")
    for y,c in ((4,"ff6fd0"),(12,"c77bff"),(20,"5ad1ff")): a.d.ellipse((4,y,11,y+7),outline=C(c),width=1); a.p(7,y+3,"ffffff"); a.p(8,y+4,c)
    return ink(a)
def desk():
    """Mesa de PC vista de frente: ultrawide, tela em pe, teclado colorido e fone."""
    a=Art(100,66); a.r(0,42,100,5,"3c3470"); a.r(0,42,100,1,"8f73d0"); a.r(0,47,100,1,"c77bff"); a.r(3,48,4,18,"2a2448"); a.r(93,48,4,18,"2a2448"); a.r(70,48,22,17,"2f2952"); a.r(72,52,18,1,"5d52a0"); a.r(72,58,18,1,"5d52a0")
    a.put(screen(50,26,1),6,6); a.r(28,37,8,3,"15131f"); a.r(22,40,20,2,"15131f"); p=Art(18,32,"15131f"); p.r(2,2,14,28,"241c48")
    for i in range(11): p.r(3+(i%3)*2,4+i*2,4+i*5%7,1,("8dff72","5ad1ff","ff8fd0","ffd98a")[i%4])
    a.put(ink(p),61,6); a.r(68,40,6,2,"15131f"); a.put(tower().im.resize((20,34),0),80,8)
    for i in range(22): a.p(17+i,40,("ff6fd0","c77bff","7fb0ff","5ad1ff","8dff72","ffd98a")[i//4%6]); a.p(17+i,41,"1c1930")
    a.r(43,40,4,2,"f2f4fa"); return ink(a)
def chair():
    """Cadeira gamer de costas."""
    a=Art(26,42); a.r(5,0,16,27,"201c36"); a.r(5,0,16,2,"4a4668"); a.r(8,2,3,24,"c9404a"); a.r(15,2,3,24,"c9404a"); a.r(9,4,8,5,"f2f4fa"); a.r(11,5,4,3,"c9404a"); a.r(1,16,5,3,"4a4668"); a.r(20,16,5,3,"4a4668"); a.r(2,19,2,8,"2f2a4a"); a.r(22,19,2,8,"2f2a4a")
    a.r(4,26,18,5,"2f2a4a"); a.r(12,31,3,5,"8a8fb0"); a.r(4,36,19,2,"4a4668"); [a.r(x,38,3,3,"15131f") for x in (3,12,21)]; return ink(a)
def games(w,h,seed):
    """Estante com capas de jogo, bonecos, capacete e fita de LED."""
    R=random.Random(seed); a=Art(w,h,"2a2448"); a.r(0,0,w,2,"5d52a0"); a.r(0,0,2,h,"4b4280"); a.r(w-2,0,2,h,"1c1733"); n=h//21; sh=(h-4)/n
    for j in range(n):
        y=2+round(j*sh); b=2+round((j+1)*sh)-3; g=("5ad1ff","c77bff","ff6fd0","8dff72")[j%4]; a.r(3,y,w-6,b-y,"171330"); a.r(3,y,w-6,1,g); a.shade(3,y+1,w-6,4,60,g); a.r(2,b,w-4,3,"4b4280"); a.r(2,b,w-4,1,"7a6fc4"); x=4
        while x<w-7:
            k=R.random()
            if k<.52:       # capas de Xbox (verde) e jogos de PC em caixas variadas
                kind=R.choice((("2fa83f","3fc85a","1f7a34"),("c9404a","ffd98a","7f5fe0")))
                for _ in range(R.randrange(3,6)):
                    if x<w-6: t=R.randrange(11,14); a.r(x,b-t,2,t,R.choice(kind)); a.r(x,b-t,2,2,"f2f4fa"); a.p(x,b-t+6,R.choice(("ffd98a","15131f","ffffff"))); x+=3
                x+=2
            elif x>w-15: break
            elif k<.66: a.e(x,b-10,9,9,"c9404a"); a.r(x+1,b-6,8,3,"ffd98a"); a.r(x+1,b-2,7,2,"8a2034"); x+=11
            elif k<.80: a.r(x+2,b-12,5,5,"f3c6a0"); a.r(x+1,b-13,7,3,"e9b551"); a.r(x+2,b-7,5,5,"3f8f5a"); a.r(x+2,b-2,2,2,"5d3528"); a.r(x+5,b-2,2,2,"5d3528"); x+=10
            elif x<w-22: a.put(xbox_pad(),x-1,b-13); x+=21
            else: x=w
    return ink(a)
def cabinet(k):
    """Movel baixo com o que se joga: controles de Xbox, teclado e mouse, Xbox One e fone."""
    a=Art(62,32); a.r(0,14,62,18,"3c3470"); a.r(0,14,62,2,"8f73d0"); a.r(0,16,62,1,"3fd03f"); a.r(3,20,26,10,"1c1733"); a.r(33,20,26,10,"1c1733")
    for x in range(5,27,3): a.r(x,21,2,9,("2fa83f","3fc85a","c9404a","1f7a34")[x%4]); a.r(x,21,2,1,"f2f4fa")
    a.r(36,23,20,5,"2a2740"); a.r(37,25,9,1,"5d52a0"); a.p(53,25,"8dff72"); G=("ff6fd0","c77bff","7fb0ff","5ad1ff","8dff72","ffd98a")
    if k==0: a.put(xbox_pad(),6,1); a.put(xbox_pad("f2f4fa","c9ccd8"),34,1)
    elif k==3: a.put(xbox_pad("2f6fd0","7fb0ff"),7,1); a.put(xbox_pad("c9404a","ff9aa0"),35,1)
    elif k==1:        # Xbox One deitado e controle
        a.r(4,6,30,8,"201d2a"); a.r(4,6,30,1,"4a4758"); a.r(19,7,15,6,"15131c"); a.r(6,9,9,1,"4a4758"); a.e(26,8,4,4,"e6ffe6"); a.put(xbox_pad(),38,1)
    else:             # teclado colorido, mouse e fone
        a.r(3,7,34,7,"15131c"); [a.r(x,y,2,1,G[(x//5)%6]) for x in range(5,35,3) for y in (8,10,12)]; a.r(40,9,6,5,"15131c"); a.r(42,9,1,2,"5ad1ff")
        a.d.arc((49,1,59,12),180,360,fill=C("e6e8ff"),width=2); a.r(48,7,4,7,"3fd03f"); a.r(57,7,4,7,"3fd03f")
    return ink(a)
def coffee():
    """Mesinha com controles, fone e refrigerante."""
    a=Art(54,28); a.r(4,12,46,12,"4b4280"); a.r(2,8,50,5,"6b5fb0"); a.r(2,8,50,1,"a598e8"); a.r(2,13,50,1,"5ad1ff"); a.r(5,24,4,4,"1c1733"); a.r(45,24,4,4,"1c1733"); a.put(xbox_pad("f2f4fa","c9ccd8"),6,0); a.put(xbox_pad(),26,1); a.r(47,1,4,8,"c9404a"); a.r(47,3,4,1,"fff1ea"); return ink(a)
def hexes(m,x,y,seed):
    """Placas de luz em colmeia."""
    R=random.Random(seed)
    for q,z in ((0,0),(14,0),(7,8),(21,8),(28,0)):
        c=R.choice(("c77bff","5ad1ff","ff6fd0","7f8bff")); m.poly([(x+q+3,y+z),(x+q+10,y+z),(x+q+13,y+z+4),(x+q+10,y+z+8),(x+q+3,y+z+8),(x+q,y+z+4)],c); m.poly([(x+q+4,y+z+2),(x+q+9,y+z+2),(x+q+11,y+z+4),(x+q+9,y+z+6),(x+q+4,y+z+6),(x+q+2,y+z+4)],"e6d8ff")
    m.light(x+20,y+8,44,"c77bff",.6)
