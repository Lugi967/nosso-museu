"""Acabamento de luz dos cenarios: volume nas pecas, sombras projetadas, textura do chao,
reflexo no piso e mapas de relevo (normais) para as luzes do jogo."""
import numpy as np
from PIL import Image, ImageFilter
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0-.47
WARM=np.array([255,236,196.]);
GLOW=[(255,217,138),(255,246,208),(255,233,184),(255,207,135),(255,243,201),(255,255,255),(255,223,148),(255,241,184),(141,255,114),(208,123,255)]

def dither(v,amp=.22):
    """Arredonda para degraus limpos, com uma beirada estreita de trama entre eles."""
    h,w=v.shape; t=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]; return np.floor(v+t*amp+.5)
def blur(a,r): return np.asarray(Image.fromarray(np.clip(a*255,0,255).astype("uint8")).filter(ImageFilter.GaussianBlur(r)),float)/255
def noise(w,h,cell,seed):
    R=np.random.RandomState(seed); s=R.randint(0,256,(h//cell+3,w//cell+3)).astype("uint8")
    return np.asarray(Image.fromarray(s).resize(((w//cell+3)*cell,(h//cell+3)*cell),Image.BICUBIC),float)[:h,:w]/127.5-1
def tone(rgb,steps,dark=(.84,.81,.92),lift=.09):
    """Degraus de luz: para baixo esfria e escurece, para cima aquece."""
    out=rgb.copy()
    for k in (1,2,3):
        m=(steps<=-k)[...,None]; out=np.where(m,out*np.array(dark),out); m=(steps>=k)[...,None]; out=np.where(m,out+(WARM-out)*lift,out)
    return np.clip(out,0,255)
def emissive(rgb):
    m=np.zeros(rgb.shape[:2],bool)
    for g in GLOW: m|=np.abs(rgb-np.array(g)).sum(-1)<10
    return m
def relief(a,depth=7):
    """Altura inflada a partir da silhueta: bordas baixas, meio alto."""
    h=np.zeros(a.shape); cur=a>0; im=Image.fromarray((np.pad(cur,1)*255).astype("uint8"))
    for k in range(depth): h+=np.asarray(im)[1:-1,1:-1]>0; im=im.filter(ImageFilter.MinFilter(3))
    return np.sqrt(h/depth)
def lum(rgb): return rgb@np.array([.30,.59,.11])/255
def slopes(z): gy,gx=np.gradient(z); return gx,gy
def shade_piece(im,wind=False):
    """Lado de cima e da esquerda recebe luz; baixo e direita ficam na sombra."""
    p=np.asarray(im.convert("RGBA"),float); rgb,a=p[...,:3],p[...,3]; h,w=a.shape
    z=blur(np.pad(relief(a,9 if min(w,h)>30 else 5),3),1.6)[3:-3,3:-3]; gx,gy=slopes(z); v=-(gx*-.65+gy*-.76)*-1
    v=(gx*.65+gy*.76)*9                        # subida virada para a luz: positivo
    y=np.linspace(0,1,h)[:,None]; v=v-np.clip(y-.62,0,1)*(1.5 if wind else 1.1)+np.clip(.25-y,0,1)*1.2
    keep=emissive(rgb)|(lum(rgb)<.27)
    out=np.where(keep[...,None],rgb,tone(rgb,dither(np.clip(v,-2.4,2.0))))
    return Image.fromarray(np.dstack([out,a]).astype("uint8"),"RGBA")
def normals(im,silhouette=True,bump=2.2):
    """Relevo para as luzes: silhueta inflada mais os detalhes do desenho."""
    p=np.asarray(im.convert("RGBA"),float); rgb,a=p[...,:3],p[...,3]; l=blur(lum(rgb),.8); gx,gy=slopes(l); nx,ny=-gx*bump,-gy*bump
    if silhouette:
        z=blur(np.pad(relief(a,10 if min(a.shape)>30 else 6),3),1.8)[3:-3,3:-3]; gx,gy=slopes(z); nx-=gx*5.5; ny-=gy*5.5
    nz=np.ones_like(nx); n=np.sqrt(nx**2+ny**2+nz**2); N=np.dstack([nx/n,-ny/n,nz/n]); out=(N*.5+.5)*255
    return Image.fromarray(np.dstack([out,np.full(a.shape,255.)]).astype("uint8"),"RGBA")
def cast(ground,a,x,y,lean=.55,flat=.42,force=.34):
    """Projeta a silhueta da peca no chao, deitada para a direita."""
    s=np.asarray(a.convert("RGBA"))[...,3]>0; h,w=s.shape; H=max(3,int(h*flat)); W=w+int(h*lean)+2; m=np.zeros((H+2,W),float)
    for j in range(H):
        src=s[h-1-min(h-1,int(j/flat))]; off=int(j/flat*lean); m[H-1-j,off:off+w]=np.maximum(m[H-1-j,off:off+w],src*(1-.45*j/H))
    X,Y=x-w//2,y-H; gh,gw=ground.shape[:2]; x0,y0,x1,y1=max(X,0),max(Y,0),min(X+W,gw),min(Y+H+2,gh)
    if x1<=x0 or y1<=y0: return
    ground[y0:y1,x0:x1]=np.maximum(ground[y0:y1,x0:x1],m[y0-Y:y1-Y,x0-X:x1-X]*force)
def apply_shadow(rgb,sh):
    q=np.clip(dither(sh*9)/9,0,.6)[...,None]; return rgb*(1-q*np.array([1.0,.96,.72]))

def outdoor(m,top=None):
    """Chao e fachadas: manchas de cor, sombra das pecas, luz filtrada pelas copas."""
    rgb=np.asarray(m.im.convert("RGB"),float); h,w=rgb.shape[:2]; sh=np.zeros((h,w))
    for p in m.props: cast(sh,p["art"].im,p["x"],p["y"],force=.36)
    walk=blur(np.asarray(m.mask,float)/255,6)
    # beira do caminho mais escura, sob as copas
    edge=np.clip(1-np.abs(walk-.45)*3,0,1)*.16; n=noise(w,h,26,3)*.7+noise(w,h,11,5)*.3
    dapple=np.clip(noise(w,h,13,8)-.25,0,1)*np.clip(1.15-walk,0,1)*.30
    v=n*.95; keep=emissive(rgb)|(lum(rgb)<.22)
    facade=np.zeros((h,w),bool)
    for x,y,a,b in m.extra.get("facade",[]): facade[max(0,y):y+b,max(0,x):x+a]=True
    v=np.where(facade,0,v); out=np.where(keep[...,None],rgb,tone(rgb,dither(v),lift=.06))
    sh=np.where(facade,0,np.maximum(sh,edge+dapple))
    m.im=Image.fromarray(np.clip(apply_shadow(out,sh),0,255).astype("uint8")).convert("RGBA")
def indoor(m,wall,gloss=.16,seed=4):
    """Parede com luz dos abajures e cantos escuros; piso com reflexo da parede."""
    rgb=np.asarray(m.im.convert("RGB"),float); h,w=rgb.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
    if gloss:
        rows=np.arange(wall,min(h,wall*2-2)); d=rows-wall; mir=rgb[(wall-1-d).astype(int)]; mir=np.where((np.arange(w)[None,:,None]+rows[:,None,None]//2%2)>=0,mir,mir)
        wave=((rows//3)%2)[:,None]; mir=np.where(wave[...,None]==1,np.roll(mir,1,axis=1),mir); f=(gloss*np.clip(1-d/(wall*.75),0,1))[:,None,None]
        rgb[rows]=rgb[rows]*(1-f)+mir*f
    v=noise(w,h,26,seed)*.28; light=np.zeros((h,w))
    for x,y,r,_,e in m.lights: light+=np.clip(1-np.sqrt((xx-x)**2+((yy-y)*1.0)**2)/(r*.85),0,1)**1.4*e
    v+=np.clip(light,0,1.5)*1.3-.55
    v-=np.where(yy<wall,np.clip(1-yy/22,0,1)*1.5,0); v-=np.clip(1-np.minimum(xx,w-1-xx)/34,0,1)**1.5*1.6; v-=np.where(yy>=wall,np.clip((yy-h+46)/46,0,1)*1.3,0)
    keep=emissive(rgb); sh=np.zeros((h,w))
    for p in m.props: cast(sh,p["art"].im,p["x"],p["y"],lean=.30,flat=.22,force=.40)
    sh[:wall]=0; out=np.where(keep[...,None],rgb,tone(rgb,dither(np.clip(v,-2.6,2.2)),lift=.07))
    m.im=Image.fromarray(np.clip(apply_shadow(out,sh),0,255).astype("uint8")).convert("RGBA")
