"""Monta um mapa pronto (chao + pecas exportadas): python ver_sala.py saida.png escala sala sala..."""
import sys, json
from pathlib import Path
from PIL import Image
O=str(Path(__file__).resolve().parents[2]/'jogo-museu'/'assets'/'maps')+'/'; d=json.load(open(O+'maps.json')); at=Image.open(O+'props.png')
def full(r):
    im=Image.open(O+r+'.png').convert('RGBA')
    for i,x,y,b,w in sorted(d[r]['props'],key=lambda p:p[3]):
        q=d['regions'][i]; a=at.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])); c=Image.new('RGBA',im.size); c.paste(a,(x-q[2]//2,y-q[3])); im=Image.alpha_composite(im,c)
    return im
k=int(sys.argv[2]); L=[full(r) for r in sys.argv[3:]]; c=Image.new('RGB',(max(i.width for i in L)*k,sum(i.height for i in L)*k)); y=0
for i in L: c.paste(i.resize((i.width*k,i.height*k),0).convert('RGB'),(0,y)); y+=i.height*k
c.save(sys.argv[1])
