#!/usr/bin/env python3
"""Frente = boceto original raster, escalado con Real-ESRGAN (anime 6B, ONNX),
formato 2:3 con recorte lateral mínimo y sangrado por reflejo. Cero retoque de contenido.
PDF de imprenta: frente 400 ppp + reverso aprobado 600 ppp, CMYK FOGRA39."""
import time, os
import numpy as np
from PIL import Image, ImageCms, ImageFilter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import CMYKColor
import onnxruntime as ort
import pikepdf
import cv2

T0=time.time()
def log(m): print(f"[{time.time()-T0:5.1f}s] {m}", flush=True)

SRC="/workspace/nativo-mde/titiribi/rutas/v3/variante-A-guayacan-percha.png"
OUT="/workspace/nativo-mde/titiribi/imprenta/"
REV="/workspace/nativo-mde/titiribi/vector/titiribi-reverso-sangrado-600ppp.png"
ICC="/tmp/icc/ISOcoated_v2_300_eci.icc"
CREAM=(244,238,221); INK=(20,24,26)
PPI=400

# --- 1. fuente completa (sin recortar ni retocar) ---
src=Image.open(SRC).convert("RGB")
arr=np.array(src).astype(np.float32)/255.0
H,W=arr.shape[:2]
log(f"fuente {W}x{H}")

# --- 2. Real-ESRGAN 4x, teselas (mismo método que el frente HQ del barranquero) ---
opts=ort.SessionOptions()
opts.intra_op_num_threads=8
opts.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_ALL
sess=ort.InferenceSession("/tmp/upscale/anime.onnx", sess_options=opts, providers=["CPUExecutionProvider"])
SCALE=4; TILE=384; OV=32
pad=OV
paded=np.pad(arr, ((pad,pad),(pad,pad),(0,0)), mode="edge")
pH,pW=paded.shape[:2]
acc=np.zeros((pH*SCALE,pW*SCALE,3), np.float32)
wacc=np.zeros((pH*SCALE,pW*SCALE), np.float32)
def window(h,w):
    wy=np.hanning(h); wx=np.hanning(w)
    wy=0.2+0.8*wy; wx=0.2+0.8*wx
    return np.outer(wy,wx).astype(np.float32)
ys=list(range(0, pH-OV, TILE-OV))
xs=list(range(0, pW-OV, TILE-OV))
if ys[-1]+TILE < pH: ys.append(pH-TILE)
if xs[-1]+TILE < pW: xs.append(pW-TILE)
ys=sorted(set(max(0,min(y,pH-TILE if pH>TILE else 0)) for y in ys))
xs=sorted(set(max(0,min(x,pW-TILE if pW>TILE else 0)) for x in xs))
n=len(ys)*len(xs)
log(f"teselas {len(xs)}x{len(ys)}={n} de {TILE}px")
k=0
for y in ys:
    for x in xs:
        th=min(TILE, pH-y); tw=min(TILE, pW-x)
        tile=paded[y:y+th, x:x+tw]
        inp=np.transpose(tile,(2,0,1))[None].copy()
        pred=sess.run(None,{"input":inp})[0][0]
        pred=np.transpose(pred,(1,2,0))
        ww=window(pred.shape[0], pred.shape[1])
        y2,x2=y*SCALE, x*SCALE
        acc[y2:y2+pred.shape[0], x2:x2+pred.shape[1]] += pred*ww[...,None]
        wacc[y2:y2+pred.shape[0], x2:x2+pred.shape[1]] += ww
        k+=1
        if k==1 or k%4==0 or k==n:
            log(f"  tesela {k}/{n}")
acc/=np.maximum(wacc[...,None], 1e-8)
up=np.clip(acc[pad*SCALE:(pad+H)*SCALE, pad*SCALE:(pad+W)*SCALE],0,1)
upim=Image.fromarray((up*255+0.5).astype(np.uint8), "RGB")
log(f"upscale listo {upim.size}")
upim.save("/tmp/upscale/titiribi-boceto-4x.png")

# --- 3. recorte lateral mínimo a 2:3 (72 px izq, 24 px der, como vector-fiel) ---
L,Rw=72*SCALE, 768*SCALE
crop=upim.crop((L, 0, L+Rw, H*SCALE))  # 3072 x 4608
log(f"recorte 2:3 {crop.size}")

# --- 4. lienzo 106x156 mm a 400 ppp (1669x2457): área de corte 2:3 + sangrado por reflejo ---
fw,fh=1669,2457
# área de corte centrada: 1575 x 2362 (100x150 mm a 400 ppp, redondeado)
tw,th=1575,2362
bx=(fw-tw)//2   # 47
by=(fh-th)//2   # 47  (sobran 1 px abajo: 47+2362+48=2457)
art=crop.resize((tw,th), Image.LANCZOS)
art=art.filter(ImageFilter.UnsharpMask(radius=0.8, percent=40, threshold=3))
# pegar y completar el sangrado por reflejo del borde (sin inventar contenido)
arr=np.array(art)
pad_l,pad_r,pad_t,pad_b=bx, fw-bx-tw, by, fh-by-th
page_np=cv2.copyMakeBorder(arr, pad_t, pad_b, pad_l, pad_r, cv2.BORDER_REFLECT)
page=Image.fromarray(page_np)
assert page.size==(fw,fh), page.size
page.save(OUT+"titiribi-frente-final-imprenta-400ppp.png", dpi=(PPI,PPI))
# vista previa 1200x1800 = solo el área de corte (2:3), RGB
prev=art.resize((1200,1800), Image.LANCZOS)
prev.save(OUT+"titiribi-frente-final.png")
log(f"lienzo {page.size} @ {PPI} ppp; previa {prev.size}")

# --- 5. CMYK FOGRA39 ---
srgb=ImageCms.createProfile("sRGB")
cmykp=ImageCms.getOpenProfile(ICC)
tf=ImageCms.buildTransform(srgb,cmykp,"RGB","CMYK",
    renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
    flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
front=ImageCms.applyTransform(page,tf)

bk=Image.open(REV).convert("RGB")
rgb=np.array(bk).astype(np.float32)
cream=np.array(CREAM,np.float32); ink=np.array(INK,np.float32)
cm=np.array(ImageCms.applyTransform(Image.new("RGB",(1,1),CREAM),tf).getpixel((0,0)),np.float32)
bkc=np.array(ImageCms.applyTransform(bk,tf)).astype(np.float32)
v=ink-cream; t=np.clip(((rgb-cream)@v)/(v@v),0,1)
res=np.linalg.norm(rgb-(cream+t[...,None]*v),axis=2)
mask=(res<16)&(t>0.02)
pureK=np.array([0,0,0,255],np.float32)
blend=(1-t[...,None])*cm+t[...,None]*pureK
bkc[mask]=blend[mask]
back=Image.fromarray(np.clip(bkc,0,255).astype(np.uint8),"CMYK").rotate(-90,expand=True)
log(f"frente CMYK {front.size}; reverso girado {back.size}; K puro {mask.mean()*100:.1f}%")

# --- 6. PDF ---
TW,TH=100*mm,150*mm; BL=3*mm; SL=12*mm
PW,PH=TW+2*SL,TH+2*SL
K=CMYKColor(0,0,0,1)
tmp=OUT+"_tmp_final.pdf"
c=canvas.Canvas(tmp,pagesize=(PW,PH),pageCompression=1)
def marks(label):
    c.setStrokeColor(K); c.setLineWidth(0.25)
    off=4*mm; ln=5*mm
    for x in (SL,SL+TW):
        for y in (SL,SL+TH):
            sx=-1 if x==SL else 1; sy=-1 if y==SL else 1
            c.line(x+sx*off,y,x+sx*(off+ln),y)
            c.line(x,y+sy*off,x,y+sy*(off+ln))
    c.setFillColor(K); c.setFont("Helvetica",6)
    c.drawString(SL+4*mm,2.4*mm,label)
def pagepdf(img,label):
    c.drawImage(ImageReader(img),SL-BL,SL-BL,width=TW+2*BL,height=TH+2*BL)
    marks(label); c.showPage()
pagepdf(front,"P1 FRENTE - 10x15 cm vertical - sangrado 3 mm - 400 ppp - CMYK FOGRA39 - tiro")
pagepdf(back,"P2 REVERSO - girado 90 grados horario - voltear por lado largo - retiro")
c.save()
pdf=pikepdf.open(tmp)
for p in pdf.pages:
    tb=[float(SL),float(SL),float(SL+TW),float(SL+TH)]
    bb=[SL-BL,SL-BL,SL+TW+BL,SL+TH+BL]
    p.TrimBox=pikepdf.Array(tb); p.BleedBox=pikepdf.Array(bb); p.ArtBox=pikepdf.Array(tb)
icc=pdf.make_stream(open(ICC,"rb").read()); icc.N=4
oi=pikepdf.Dictionary(
    Type=pikepdf.Name.OutputIntent, S=pikepdf.Name("/GTS_PDFX"),
    OutputConditionIdentifier=pikepdf.String("FOGRA39L"),
    OutputCondition=pikepdf.String("ISO Coated v2 300% (ECI), FOGRA39L"),
    RegistryName=pikepdf.String("http://www.color.org"),
    Info=pikepdf.String("ISO Coated v2 300% (ECI)"), DestOutputProfile=icc)
pdf.Root.OutputIntents=pikepdf.Array([oi])
pdf.docinfo["/Title"]="Postal titiribi pechirrojo - Nativo MDE - archivo para imprenta"
out=OUT+"postal-titiribi-imprenta-final.pdf"
pdf.save(out)
os.remove(tmp)
log(f"PDF {out}")
print("DONE", flush=True)
