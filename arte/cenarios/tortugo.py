"""Restaurante Tortugo por dentro: um porao encardido, com cano vazando e lampada falhando."""
from passeio import *

def crooked(a,slope):
    """Entorta o quadro, coluna por coluna."""
    d=abs(round(a.w*slope)); o=Art(a.w,a.h+d+1)
    for x in range(a.w): o.im.paste(a.im.crop((x,0,x+1,a.h)),(x,round(x*slope) if slope>0 else d+round(x*slope)))
    return o
def blotch(m,x,y,w,h,c,seed,a=70):
    """Mancha irregular de umidade ou gordura."""
    R=random.Random(seed); im=Image.new("RGBA",(w+12,h+12)); d=ImageDraw.Draw(im)
    for _ in range(9): q,z,r,s=R.randrange(w),R.randrange(h),R.randrange(max(4,w//3),max(5,w//2+2)),R.randrange(max(3,h//3),max(4,h//2+2)); d.ellipse((q-r//4,z-s//4,q-r//4+r,z-s//4+s),fill=C(c,a))
    m.put(im,x,y)
def crack(m,x,y,n,c,seed):
    R=random.Random(seed)
    for _ in range(n): q,z=x+R.randrange(-3,5),y+R.randrange(2,6); m.l(x,y,q,z,c); x,y=q,z
def drips(m,x,y,w,c,seed):
    R=random.Random(seed)
    for q in range(x,x+w,3):
        if R.random()<.6: m.shade(q,y,2,R.randrange(4,22),70,c)
def bare(m,x,y,w,h):
    """Reboco caido mostrando o tijolo."""
    m.poly([(x,y+3),(x+w*.3,y),(x+w*.8,y+2),(x+w,y+h*.5),(x+w*.7,y+h),(x+w*.2,y+h-2),(x-2,y+h*.6)],"8a7f86"); b=Art(w-6,h-6); bricks(b,0,0,w-6,h-6,"7a4a40","593a38"); k=Image.new("L",b.im.size); ImageDraw.Draw(k).polygon([(1,3),(w*.3,0),(w*.75,2),(w-8,h*.45),(w*.62,h-8),(w*.18,h-9),(0,h*.5)],fill=255); m.im.paste(b.im,(x+3,y+3),k)
def pipe(m,x,y,w,tall=False):
    c=("8a5a44","a8714e","5d3a34")
    if tall: m.r(x-1,y,7,w,INK); m.r(x,y,5,w,c[0]); m.r(x+1,y,1,w,c[1]); m.r(x+4,y,1,w,c[2])
    else: m.r(x,y-1,w,7,INK); m.r(x,y,w,5,c[0]); m.r(x,y+1,w,1,c[1]); m.r(x,y+4,w,1,c[2])
    for k in range(14,w-4,34):
        if tall: m.box(x-2,y+k,9,5,c[1])
        else: m.box(x+k,y-2,5,9,c[1]); m.p(x+k+2,y+7,"6f8f5a")
def trash(n=2):
    """Sacos de lixo cheios."""
    a=Art(16*n+10,30)
    for i in range(n): x=i*15; a.e(x,8,24,21,"2a2735"); a.e(x+3,10,11,9,"45405a"); a.r(x+9,4,6,6,"2a2735"); a.r(x+7,3,3,2,"45405a"); a.r(x+14,3,3,2,"45405a"); a.p(x+6,20,"5d5775"); a.l(x+15,14,x+18,20,"45405a")
    a.r(16*n-2,25,9,3,"a8714e"); a.p(16*n+2,24,"8fae5c"); return ink(a)
def bucket():
    a=Art(18,16); a.poly([(1,4),(16,4),(14,15),(3,15)],"6f7390"); a.e(0,1,18,7,"8a8fb0"); a.e(2,2,14,5,"4f7a72"); a.p(8,3,"a8d0b8"); a.r(3,9,2,5,"8a8fb0"); return ink(a)
def mop():
    a=Art(18,50); a.l(13,0,7,36,"a8714e",2); a.e(0,35,16,13,"9c9488"); [a.l(x,38,x-1,48,"776f68") for x in range(2,15,3)]; return ink(a)
def crates():
    a=Art(34,36)
    for x,y,w in ((0,17,34),(4,0,25)):
        a.r(x,y,w,18,"8a6548"); [a.r(x,y+k,w,1,"5d4238") for k in (5,11,17)]; a.r(x,y,w,1,"b08a62"); a.r(x,y,3,18,"6e4f3c"); a.r(x+w-3,y,3,18,"6e4f3c")
    a.e(9,-3,8,7,"7f9c4a"); a.e(17,-2,7,6,"b0553f"); return ink(a,WOODINK)
def wilted():
    a=Art(26,30); a.r(7,16,12,13,"8f4f3f"); a.r(6,15,14,3,"a8614c"); a.r(8,24,3,1,"5d3528")
    for p in (((13,15),(9,6),(2,12)),((13,15),(16,5),(23,13)),((13,15),(13,4),(8,2)),((13,15),(19,10),(21,18))): a.l(*p[0],*p[1],"7a8a4a",2); a.l(*p[1],*p[2],"9c8f4a",2)
    return ink(a)
def worn_table():
    a=table(); a.r(6,3,7,3,"7a4a36"); a.r(30,9,6,2,"6a4a38"); a.e(25,6,7,4,"6f5a3a"); a.r(34,2,4,3,"8a5238"); a.r(2,13,9,2,"5d3528"); return a
def floor(m,h):
    """Cimento queimado em placas, rachado, com terra, limo e ralo entupido."""
    R=random.Random(12); m.r(0,h,460,162,"6b6263")
    for j in range(0,162,18):
        for i in range(-(j//18%2)*13,460,26):
            c=R.choice(("6b6263","6f6666","655d5f","736a68","625a5d")); m.r(i,h+j,26,18,c); m.r(i,h+j,26,1,"7d7472"); m.r(i,h+j+17,26,1,"4a4349"); m.r(i+25,h+j,1,18,"4a4349")
            if R.random()<.22: crack(m,i+R.randrange(4,20),h+j+1,R.randrange(2,5),"453e45",R.random())
            if R.random()<.10: m.poly([(i+25,h+j+17),(i+14,h+j+17),(i+18,h+j+9),(i+25,h+j+7)],"4a3a38"); m.p(i+20,h+j+14,"6e564c")
    for k,(x,y,w,q,c) in enumerate(((20,h+36,60,26,"3f4a35"),(150,h+8,70,22,"3a3430"),(290,h+66,80,34,"3a3430"),(120,h+112,64,30,"46523a"),(395,h+104,50,30,"3f4a35"),(250,h+96,46,22,"4f3f30"),(8,h+128,40,24,"3a3430"))): blotch(m,x,y,w,q,c,k,46)
    x,y=214,h+62; blotch(m,x-12,y-4,44,24,"5f8f3f",40,70); m.box(x,y,26,15,"211d28"); [m.r(x+2+i*4,y+2,2,11,"6a6573") for i in range(6)]; m.r(x+2,y+12,9,4,"7fae4a"); m.r(x+4,y+16,2,4,"7fae4a"); m.p(x+8,y+17,"a3d67b")
    for x,y,w,q in ((196,h+16,34,10),(290,h+84,30,9),(60,h+78,24,7),(398,h+140,28,8)): m.e(x-1,y-1,w+2,q+2,"3f4440"); m.e(x,y,w,q,"56705f"); m.e(x+3,y+1,w-10,q-4,"7d9a80"); m.r(x+6,y+2,6,1,"b8d0b0")
    for _ in range(70): x,y=R.randrange(460),R.randrange(h+8,244); m.p(x,y,R.choice(("8f8578","453e45","7a8a4a")))
def dirty_kitchen(m,h):
    kitchen(m,h); a=m.im.crop((248,12,460,h+24)); r,g,b,al=a.split()       # azulejo amarelado de gordura
    m.im.paste(Image.merge("RGBA",(r.point(lambda v:int(v*.78)),g.point(lambda v:int(v*.71)),b.point(lambda v:int(v*.50)),al)),(248,12))
    for k,(x,y,w,q,c) in enumerate(((300,14,90,30,"3a2f28"),(250,12,40,30,"7a6a3a"),(430,14,28,50,"6a6a3a"),(310,60,74,26,"3a2a20"),(262,60,44,22,"4a3f2a"),(388,40,50,40,"4a3a28"))): blotch(m,x,y,w,q,c,60+k,64)
    for x,y in ((252,26),(312,52),(380,24),(380,62),(446,40),(310,18)): m.r(x,y,9,5,"6f6458"); m.r(x,y,9,1,"4a433f")
    drips(m,316,30,62,"2a1f1a",5); drips(m,250,12,208,"4a4326",6); m.r(0+248,h+18,212,6,"4f474f")
def restaurant():
    m=Map("restaurant",460,246,"1c1828"); h=84; G,V="8dff72","b86ae0"; R=random.Random(8)
    m.r(0,0,460,h,"575058"); m.r(0,0,460,7,"3a343f"); m.r(0,7,460,1,"2a2530"); m.r(0,h-28,460,28,"4a5f3f"); m.r(0,h-28,460,1,"6f8a58"); m.r(0,h-5,460,5,"332e38")
    for _ in range(240): x,y=R.randrange(246),R.randrange(9,h-6); m.r(x,y,R.randrange(2,6),1,"625a62" if y<h-28 else "546b47")
    for x in range(0,246,5):       # tinta verde descascando
        d=R.randrange(0,9); m.r(x,h-28,5,d,"575058")
        if R.random()<.25: m.r(x,h-28+d+R.randrange(4,12),R.randrange(2,6),3,"6b6468")
    blotch(m,6,10,60,40,"6a3f7a",1,60); blotch(m,186,20,50,34,"6a3f7a",2,54); blotch(m,120,h-40,60,34,"2f3a28",3,70); blotch(m,0,h-34,40,28,"2a3324",4,80); blotch(m,200,h-30,44,26,"2a3324",5,80)
    bare(m,8,40,30,22); bare(m,192,50,26,18); drips(m,0,8,246,"2a2530",4); crack(m,140,10,8,"35303a",1); crack(m,70,12,6,"35303a",2); crack(m,232,30,8,"35303a",3)
    floor(m,h); dirty_kitchen(m,h)
    for k,(x,s) in enumerate(((50,.10),(112,-.04),(168,.16))):
        m.l(x,11,x-14,20,"2a2530"); m.l(x,11,x+14,20,"2a2530"); t=crooked(turtle_art(k),s); m.put(t,x-23,19); m.shade(x-23,19+t.h-2,46,3,60)
    pipe(m,0,10,247); pipe(m,206,15,h-14,True); m.r(203,40,11,6,"7fae4a"); m.r(205,46,3,7,"7fae4a"); m.p(206,53,"a3d67b")
    floor_shadow(m,h)
    plaque(m,346,0,"TORTUGO","1e3a30","8dff72"); w=346-(twidth("TORTUGO")+8)//2+4; text(m,"TORTU",w,2,"8dff72"); q=w+twidth("TORT")+1; text(m,"U",q,2,"35503f","1e2a28")
    m.light(346,10,54,G,.7)
    w=Art(14,136); w.r(0,0,14,120,"575058"); w.r(0,0,3,120,"6b6468"); w.r(0,0,14,3,"7d7472"); w.r(0,100,14,36,"4a5f3f"); w.r(0,128,14,8,"332e38"); w.r(5,30,6,14,"7a4a40"); w.r(5,36,6,1,"593a38"); w.r(3,70,8,18,"6a3f7a"); w.r(0,98,9,6,"575058"); m.prop(ink(w),247,135)
    c=counter(); c.im.putpixel((2,2),c.im.getpixel((3,3))); c.r(40,3,20,6,"7a5238"); c.r(66,18,14,11,"6e4a38"); c.r(90,4,12,3,"9c7a3a"); c.r(134,14,12,18,"5d3f34"); c.e(130,3,10,5,"6a7a3a"); m.prop(c,356,136,base=135)
    vi=("5f4470","7d5f8c","42304f"); ve=("566b3f","748f56","3a4a2c"); T=((103,128),(76,189),(379,189))
    for x,y in T: m.prop(worn_table(),x,y); m.light(x,y-20,44,"d9b06a",.55)
    for x,y,v,c in ((103,104,"down",ve),(130,129,"side",vi),(76,129,"left",vi),(76,164,"down",vi),(76,208,"up",ve),(48,189,"left",ve),(105,189,"side",vi),(379,164,"down",ve),(379,208,"up",vi),(350,189,"left",vi),(408,189,"side",ve)):
        o=flip(chair(c,"side")) if v=="side" else chair(c,"side" if v=="left" else v); m.prop(o,x+{"side":4,"left":-4}.get(v,0),y+(6 if v=="up" else 2),base=y+(5 if v=="up" else -1))
    m.extra["tables"]=[[x,y] for x,y in T]; m.extra["flicker"]=[]
    for k,(x,d) in enumerate(((28,10),(84,16),(140,9),(190,14))):       # lampadas penduradas no fio, uma queimada
        c=(G,V,None,G)[k]; m.r(x,15,1,d,"1c1828"); m.r(x-1,15+d,3,3,"1c1828"); m.e(x-3,18+d,7,7,c or "4a4550"); m.p(x-1,20+d,"ffffff" if c else "6b6468")
        if c: m.light(x,22+d,62,c,.75)
        if k==1: m.extra["flicker"].append(len(m.lights)-1)
    m.extra["flicker"].append(next(i for i,l in enumerate(m.lights) if l[0]==347))
    m.prop(trash(2),226,h+9); m.prop(mop(),16,h+6); m.prop(bucket(),208,h+12); m.prop(crates(),446,h+64); m.prop(trash(1),444,h+82)
    m.extra["drips"]=[[208,52,h+2],[300,16,h+86],[70,16,h+80]]; m.extra["flies"]=[[226,h-12],[444,h+58],[379,164],[228,h+66]]; m.extra["rat"]=[6,200,h+5]
    for x,c in ((186,V),(274,G)): m.prop(column(50,11,("6b6468","575058","403a44")),x,244); b=Art(8,9); b.e(0,0,8,9,c); b.p(2,2,"ffffff"); m.prop(ink(b),x,196,base=245); m.light(x,190,48,c,.85)
    m.extra["flicker"].append(len(m.lights)-1)
    m.r(204,234,52,12,"4a4a3a"); m.r(206,236,48,8,"5f6344"); text(m,"TORTUGO",210,237,"8f946a","3a3c2c"); m.r(236,236,14,5,"5a5038"); m.r(204,243,9,3,"6b6263")
    m.prop(wilted(),20,240); m.prop(wilted(),438,240); return m
