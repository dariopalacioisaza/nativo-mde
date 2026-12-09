# Renderiza el frente: PNG 1200x1800, PNG de imprenta 400 ppp (106x156 mm con 3 mm de sangrado) y prueba a 2 cm. Grano de risografía suave.
import cairosvg, numpy as np, io
from PIL import Image, ImageFilter, ImageDraw
from scipy.ndimage import gaussian_filter
D="/workspace/nativo-mde/titiribi/vector/"; CREAM=np.array([244,238,221],np.float32)
def grano(im,seed,scale=1.0):
    a=np.asarray(im.convert("RGB"),np.float32); h,w,_=a.shape; rng=np.random.default_rng(seed)
    n=gaussian_filter(rng.normal(0,1,(h,w)).astype(np.float32),0.9*scale)*2.2
    cov=np.clip(np.abs(a-CREAM).max(axis=2)/120,0,1)           # cuánta tinta hay
    sp=(gaussian_filter(rng.normal(0,1,(h,w)).astype(np.float32),0.7*scale)*3.0>2.9).astype(np.float32)  # puntos sin tinta
    a=a*(1+n[...,None]*0.035)
    a=a+(CREAM-a)*(sp*cov*0.55)[...,None]
    pn=gaussian_filter(rng.normal(0,1,(h,w)).astype(np.float32),1.2*scale)*0.8  # grano de papel
    a=a+pn[...,None]*3
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def rend(svg,w,h):
    return Image.open(io.BytesIO(cairosvg.svg2png(url=D+svg,output_width=w,output_height=h))).convert("RGB")
a=grano(rend("titiribi-frente.svg",1200,1800),1); a.save(D+"titiribi-frente-1200x1800.png")
W4,H4=1669,2457   # 106 x 156 mm a 400 ppp
b=grano(rend("titiribi-frente-sangrado.svg",W4,H4),2,scale=W4/1272*0.9)
b.save(D+"titiribi-frente-imprenta.png",dpi=(400,400))
# prueba a 2 cm: postal entera a 2 cm de ancho (a 120 ppp = 240 px) y a 76 px (96 ppi), + recorte del ave a 2 cm
full=Image.open(D+"titiribi-frente-1200x1800.png")
s240=full.resize((240,360),Image.LANCZOS); s76=full.resize((76,114),Image.LANCZOS)
ave=full.crop((540,860,1000,1480)).resize((240,int(620*240/460)),Image.LANCZOS)
cv=Image.new("RGB",(240*3+80,420),(255,255,255)); cv.paste(s240,(20,30)); cv.paste(s76,(300,30)); cv.paste(ave,(400,30)) if False else None
cv.paste(ave,(380,30)); 
cv=cv.crop((0,0,640,420)); dr=ImageDraw.Draw(cv)
dr.text((20,8),"postal a 2 cm de ancho",fill=(0,0,0)); dr.text((300,8),"a 76 px (96 ppp)",fill=(0,0,0)); dr.text((380,8),"ave a 2 cm de ancho",fill=(0,0,0))
cv.save(D+"prueba-2cm.png")
print(a.size,b.size)
