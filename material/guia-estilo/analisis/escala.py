import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf'
font=ImageFont.truetype(F,22); small=ImageFont.truetype(F,16)
def crop(v):
    im=Image.open(f'barranquero-v{v}.jpg').convert('RGB'); a=np.array(im)
    m=~((a>235).all(2)); ys,xs=np.where(m); b=(xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6)
    return im.crop(b), b
def at_cm(im,cm,dpi):
    h=round(cm/2.54*dpi); w=round(im.width*h/im.height); return im.resize((w,h),Image.LANCZOS)
def quant(im,n):
    q=im.quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
    return q
crops={v:crop(v) for v in (1,2,3)}
for v,(c,b) in crops.items(): print(v,'bbox',b,'ratio h/w %.2f'%(c.height/c.width))
# head crop (rasgos): zona cabeza+pecho
def head(v):
    c,b=crops[v]; w=c.width; return c.crop((0,0,int(w*0.62),int(c.height*0.27)))
W,H=1800,1700
sh=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(sh)
d.text((30,20),'Nativo MDE · prueba de escala del barranquero (v1-v3) · 2 cm de alto (ave completa, con cola)',font=font,fill='black')
d.text((30,52),'Fila A: tamaño real a 300 dpi (si se imprime a 300 dpi, 1 px = 0,085 mm). Fila B: 2 cm a 96 dpi (pantalla). Fila C: ampliación 4x de A. ',font=small,fill='#444')
x=30
y0=100
for v in (1,2,3):
    c,_=crops[v]; a=at_cm(c,2,300); sh.paste(a,(x,y0)); d.text((x,y0+a.height+6),f'v{v} · {a.width}x{a.height}px',font=small,fill='#444')
    b=at_cm(c,2,96); sh.paste(b,(x+a.width+20,y0)); d.text((x+a.width+20,y0+b.height+6),f'v{v} · 96 dpi',font=small,fill='#444')
    x+=a.width+b.width+80
y1=y0+300
d.text((30,y1-30),'Fila C · ampliación 4x (vecino más próximo) del tamaño de 2 cm @300 dpi: lo que realmente sobrevive',font=small,fill='#444')
x=30
for v in (1,2,3):
    c,_=crops[v]; a=at_cm(c,2,300); z=a.resize((a.width*4,a.height*4),Image.NEAREST); 
    z=z.crop((0,0,z.width,min(z.height,560))) # parte superior: cabeza
    sh.paste(z,(x,y1)); d.text((x,y1+z.height+6),f'v{v} · mitad superior 4x',font=small,fill='#444'); x+=z.width+20
y2=y1+620
d.text((30,y2-30),'Fila D · silueta en 1 tinta (umbral) a 2 cm @300 dpi y a 1 cm: ¿se lee la cola en raqueta?',font=small,fill='#444')
x=30
for v in (1,2,3):
    c,_=crops[v]
    for cm in (2,1):
        a=at_cm(c,cm,300).convert('L').point(lambda p:0 if p<200 else 255).convert('RGB'); sh.paste(a,(x,y2)); x+=a.width+16
    x+=40
y3=y2+300
d.text((30,y3-30),'Fila E · recorte de cabeza (pin 2 cm de alto de cabeza+pecho) @300 dpi',font=small,fill='#444')
x=30
for v in (1,2,3):
    h_=head(v); a=at_cm(h_,2,300); sh.paste(a,(x,y3)); x+=a.width+40
sh=sh.crop((0,0,W,y3+260)); sh.save('guia-estilo/hoja-escala-2cm-v1-v3.png')
# hoja 2: simulación con tintas fijas sobre v3
def hx(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def to_ink(im,inks):
    a=np.array(im).astype(float); P=np.array([hx(h) for h in inks],float)
    d=((a[:,:,None,:]-P[None,None])**2).sum(3); l=d.argmin(2); return Image.fromarray(P[l].astype('uint8'))
B=['#FFFFFF','#14181A','#8A9A3C','#4A6B2A','#45B8D0','#2F5F96','#B8352B']
C=['#FFFFFF','#1E3B2C','#2BB5C9']
C2=['#FFFFFF','#14181A']
c,_=crops[3]
sim=Image.new('RGB',(1700,640),'white'); d=ImageDraw.Draw(sim)
d.text((30,16),'Simulación sobre v3 con tintas fijas (solo prueba de legibilidad, NO es arte final): 2 cm @300 dpi, y 3x',font=small,fill='black')
x=30
for name,inks in (('Original v3',None),('Camino B · 6 tintas',B),('Camino C · 2 tintas',C),('1 tinta negra',C2)):
    a=at_cm(c,2,300)
    if inks: a=to_ink(a,inks)
    z=a.resize((a.width*3,a.height*3),Image.NEAREST)
    sim.paste(a,(x,60)); sim.paste(z.crop((0,0,z.width,420)),(x,140)); d.text((x,590),name,font=small,fill='#444'); x+=z.width+40
sim.save('guia-estilo/simulacion-tintas-v3.png')
# hoja 3: comparación lado a lado a tamaño de lámina reducido
cmp_=Image.new('RGB',(3*420,700),'white')
for i,v in enumerate((1,2,3)):
    c,_=crops[v]; r=c.copy(); r.thumbnail((400,640)); cmp_.paste(r,(i*420+10,10)); ImageDraw.Draw(cmp_).text((i*420+10,660),f'v{v}',font=font,fill='black')
cmp_.save('guia-estilo/comparacion-v1-v2-v3.png')
