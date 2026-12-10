"""Onix hatch preto, nas tres vistas do jogo (lado, curva e frente). As proporcoes vem do
desenho de referencia; aqui ele vira pixel art na grade do jogo, com os detalhes feitos a mao."""
from pathlib import Path
import numpy as np
from arte import *
REF=Path(__file__).resolve().parents[1]/"referencias"/"onix-direcoes.png"
BODY=["0d0d14","17171f","22222d","2f303d","42445a","62667f","8d93ad"]      # preto com brilho frio da noite
def views():
    im=Image.open(REF).convert("RGBA"); a=np.asarray(im)[...,3]>120; cols=a.any(0); out=[]; x=0
    while x<im.width:
        if cols[x]:
            e=x
            while e<im.width and cols[e]: e+=1
            if e-x>60: c=im.crop((x,0,e,im.height)); m=np.asarray(c)[...,3]>120; r=np.where(m.any(1))[0]; out.append(c.crop((0,r[0],c.width,r[-1]+1)))
            x=e
        x+=1
    return out
def pixel(im,w):
    """Reduz para a grade e troca cada tom pelo da paleta preta, guardando vermelho, dourado e farol."""
    h=round(im.height*w/im.width); s=np.asarray(im.convert("RGBa").resize((w,h),Image.BOX).convert("RGBA"),float); rgb,al=s[...,:3],s[...,3]; l=rgb@np.array([.3,.59,.11]); sat=rgb.max(-1)-rgb.min(-1)
    inside=al>120; lo,hi=np.percentile(l[inside],(3,92)); k=np.clip((l-lo)/(hi-lo),0,1)**1.15*5.4; o=Art(w,h)
    for y in range(h):
        for x in range(w):
            if not inside[y,x]: continue
            r,g,b=rgb[y,x]; c=BODY[int(min(6,round(k[y,x])))]
            if sat[y,x]>55 and r>g*1.5: c="e8394a" if r>150 else "9c2234"
            elif sat[y,x]>50 and r>b*1.4 and r>110: c="f2bd3a"
            elif l[y,x]>175: c="e6ebf5"
            o.p(x,y,c)
    return o
def plate(a,x,y): a.r(x,y,18,9,"15151d"); a.r(x+1,y,16,8,"eef1f7"); a.r(x+1,y,16,1,"3f6fd0"); [a.r(x+q,y+3,2,3,"4a4c60") for q in (3,6,9,12)]
def bowtie(a,x,y):
    """Gravata dourada da Chevrolet; (x,y) e o centro."""
    a.r(x-8,y-3,17,7,"0a0a10"); a.r(x-5,y-1,13,3,"f2bd3a"); a.r(x-7,y-1,13,3,"f2bd3a"); a.r(x-2,y-2,5,5,"f2bd3a"); a.r(x-2,y-2,5,1,"ffe08a"); a.r(x-5,y-1,3,1,"ffe08a"); a.r(x+3,y-1,5,1,"ffe08a"); a.r(x-7,y+1,5,1,"b07a1c"); a.r(x-2,y+2,5,1,"b07a1c")
def light(a,pts):
    a.poly(pts,"dfe8f7"); x,y=pts[0]; a.r(round(x)+1,round(y)+1,2,1,"ffffff")
def cars():
    side,turn,front=(pixel(v,w) for v,w in zip(views(),(84,72,46)))
    light(side,[(5,24),(12,22),(11,26),(4,27)]); side.r(2,32,3,2,"dfe8f7");
    light(turn,[(27,39),(36,36),(34,41),(28,42)]); light(turn,[(1,35),(5,38),(5,41),(2,39)]); bowtie(turn,13,40); plate(turn,5,47)
    light(front,[(4,44),(11,46),(11,49),(5,48)]); light(front,[(41,44),(34,46),(34,49),(40,48)]); bowtie(front,22,47); plate(front,14,51)
    return [ink(c,"0a0a10") for c in (side,turn,front)]
if __name__=="__main__":
    import sys
    V=cars(); s=Image.new("RGB",(sum(v.w for v in V)+40,max(v.h for v in V)+10),"#56566a"); x=10
    for v in V: print(v.w,v.h); s.paste(v.im,(x,5),v.im); x+=v.w+10
    s.resize((s.width*6,s.height*6),0).save(sys.argv[1])
