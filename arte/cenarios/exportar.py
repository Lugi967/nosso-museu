"""Gera os mapas, o atlas de pecas soltas, as pecas de primeiro plano e os dados de luz.
Uso: python exportar.py   (grava em jogo-museu/assets/maps)"""
import json, os, glob, hashlib
from PIL import Image, ImageFilter, ImageEnhance
from arte import *
from base import PROJECT
import fora, dentro, passeio, tortugo, salao, cine, jogos, onix, volume
# parede do fundo de cada sala e quanto o piso reflete
INDOOR={"hall":(80,0),"garden":(90,0),"library":(98,.16),"gaming":(98,.22),"cinema_hall":(93,.14),"theater":(106,.10),"restaurant":(84,.05)}
OUT=str(PROJECT/"assets"/"maps")
MAKERS={"forest":fora.forest,"plaza":fora.plaza,"cinema":fora.cinema,"tortugo":fora.tortugo,"home":fora.home,"hall":salao.hall,"garden":dentro.garden,
        "library":dentro.library,"gaming":dentro.gaming,"cinema_hall":cine.cinema_hall,"theater":cine.theater,"restaurant":tortugo.restaurant}
def pack(ims,width,pad=2):
    """Prateleiras simples; devolve atlas e posicao de cada imagem."""
    order=sorted(range(len(ims)),key=lambda i:-ims[i].height); x=y=pad; row=0; pos={}
    for i in order:
        w,h=ims[i].size
        if x+w+pad>width: x=pad; y+=row+pad; row=0
        pos[i]=(x,y); x+=w+pad; row=max(row,h)
    at=Image.new("RGBA",(width,y+row+pad))
    for i,(a,b) in pos.items(): at.paste(ims[i],(a,b))
    return at,pos
def near(a,k=5):
    """Peca vista de perto: ampliada, fora de foco e mais escura."""
    im=volume.shade_piece(a.im); z=im.resize((im.width*k,im.height*k),0); c=Image.new("RGBA",(z.width+40,z.height+40)); c.paste(z,(20,20))
    p=c.convert("RGBa").filter(ImageFilter.GaussianBlur(3)).convert("RGBA"); r,g,b,al=p.split(); rgb=ImageEnhance.Brightness(Image.merge("RGB",(r,g,b))).enhance(.66); return Image.merge("RGBA",(*rgb.split(),al))
def two(a,b,gap=0):
    o=Art(a.w+b.w+gap,max(a.h,b.h)); o.put(a,0,o.h-a.h); o.put(b,a.w+gap,o.h-b.h); return o
# o que passa perto da camera em cada lugar: peca, x no mapa (0 a 1), quanto sobe na tela
bu=lambda s,w=36,f=None:bush(s,w,round(w*.6),s%3,f)
NEAR={
 "forest":[(bu(1,40),.06,.20),(lamp(),.21,.42),(bu(2,34,FL[:3]),.36,.15),(bu(4,38),.66,.16),(tree(3,54,46,1),.82,.30),(bu(5,40,FL[:2]),.97,.20)],
 "cinema":[(bu(6,40),.05,.20),(tree(8,54,46,0),.22,.30),(bu(7,34),.40,.13),(bu(9,36,FL[:3]),.64,.14),(lamp(),.79,.42),(bu(3,40),.95,.20)],
 "tortugo":[(tree(9,54,46,1),.05,.28),(bu(2,40,FL[:3]),.24,.18),(sign("TORTUGO"),.36,.15),(bu(5,36),.68,.16),(lamp(),.80,.42),(bu(8,40),.95,.20)],
 "plaza":[(bu(1,40,FL[:4]),.07,.20),(tree(6,50,44,PINKS),.23,.28),(bench(),.42,.12),(bu(4,36,["f7a1b5","fff1ea"]),.60,.16),(lamp(),.75,.42),(bu(7,40,FL[:2]),.93,.20)],
 "home":[(bu(3,40),.04,.20),(fora.street_lamp(),.24,.52),(bu(6,34,["f2746f","fff1ea"]),.52,.14),(onix.cars()[0],.76,.17),(bu(2,38),.98,.20)],
 "hall":[(dentro.planter(3),.10,.20),(salao.urn(),.27,.24),(salao.urn(),.73,.24),(dentro.planter(5),.90,.20)],
 "garden":[(bu(4,40,["f7a1b5","fff1ea"]),.06,.20),(bu(8,32,["ffcbd5"]),.28,.14),(bu(3,32,["f7a1b5"]),.72,.14),(bu(5,40,["ffcbd5","fff1ea"]),.94,.20)],
 "library":[(dentro.shelf(40,30,5),.05,.18),(dentro.book_piles(),.30,.12),(dentro.book_piles(),.70,.12),(dentro.shelf(40,30,9),.95,.18)],
 "gaming":[(pot(3),.05,.20),(dentro.sofa(60,("a33f5f","ff8da8","6e2a48")),.30,.12),(jogos.chair(),.72,.24),(pot(4),.95,.20)],
 "cinema_hall":[(cine.planter_steel(1),.10,.26),(cine.couch(),.36,.13),(cine.bin_(),.62,.18),(cine.planter_steel(2),.92,.26)],
 "theater":[(pot(7),.05,.18),(pot(8),.95,.18)],
 "restaurant":[(tortugo.trash(2),.06,.20),(passeio.chair(("7a4f94","a67bc4","543366"),"up"),.28,.14),(passeio.chair(("5f8f4a","8fc96e","3f6632"),"up"),.74,.14),(tortugo.crates(),.94,.22)]}
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); ims=[]; idx={}; data={}; blur=[]
    def reg(a,store,seen):
        k=hashlib.md5(a.tobytes()+str(a.size).encode()).hexdigest()
        if k not in seen: seen[k]=len(store); store.append(a)
        return seen[k]
    nidx={}
    for r,f in MAKERS.items():
        m=f(); volume.indoor(m,*INDOOR[r]) if r in INDOOR else volume.outdoor(m)
        for p in m.props: p["art"].im=volume.shade_piece(p["art"].im,p["wind"])
        m.im.convert("RGB").save(f"{OUT}/{r}.png"); volume.normals(m.im,False,1.6).convert("RGB").save(f"{OUT}/{r}_n.png")
        data[r]={"size":[m.w,m.h],"lights":m.lights,"extra":m.extra,"props":[[reg(p["art"].im,ims,idx),p["x"],p["y"],p["base"],int(p["wind"])] for p in m.props],
                 "near":[[reg(near(a),blur,nidx),x,up] for a,x,up in NEAR[r]]}
    at,pos=pack(ims,1024); at.save(f"{OUT}/props.png"); nm,_=pack([volume.normals(i) for i in ims],1024); bg=Image.new("RGBA",nm.size,(128,128,255,255)); bg.alpha_composite(nm); bg.convert("RGB").save(f"{OUT}/props_n.png"); nt,npos=pack(blur,2048,4); nt.save(f"{OUT}/near.png")
    data["regions"]=[[*pos[i],*ims[i].size] for i in range(len(ims))]; data["near_regions"]=[[*npos[i],*blur[i].size] for i in range(len(blur))]
    json.dump(data,open(f"{OUT}/maps.json","w"),separators=(",",":")); print(len(ims),"pecas",at.size,"| perto",len(blur),nt.size)
    cars=onix.cars(); w=max(c.w for c in cars); h=max(c.h for c in cars); s=Image.new("RGBA",(w*3,h))
    for i,c in enumerate(cars): s.paste(c.im,(i*w+(w-c.w)//2,h-c.h))
    s.save(f"{OUT}/onix.png")
    people=os.path.join(OUT,"..","characters"); os.makedirs(os.path.join(people,"relief"),exist_ok=True)
    for f in glob.glob(os.path.join(people,"*.png")): volume.normals(Image.open(f),True,.9).convert("RGB").save(os.path.join(people,"relief",os.path.basename(f)))
