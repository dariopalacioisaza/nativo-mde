# PDF para imprenta: 10x15 cm terminado, sangrado 3 mm, marcas de corte, CMYK (ISO Coated v2 ECI / FOGRA39L).
import numpy as np, io
from PIL import Image, ImageCms
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import CMYKColor
import pikepdf
D="/workspace/nativo-mde/postales/"
ICC="/tmp/icc/ISOcoated_v2_300_eci.icc"
CREAM=(244,238,221); INK=(20,24,26)
srgb=ImageCms.createProfile("sRGB"); cmykp=ImageCms.getOpenProfile(ICC)
tf=ImageCms.buildTransform(srgb,cmykp,"RGB","CMYK",renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
def to_cmyk(im): return ImageCms.applyTransform(im,tf)
# ---- frente 1252x1843 (106x156 mm a 300 dpi) ----
fr=Image.open(D+"postal-bosque-frente-10x15.png").convert("RGB")   # 1181x1772 = formato terminado
FW,FH=1252,1843
can=Image.new("RGB",(FW,FH),CREAM); off=((FW-1181)//2,(FH-1772)//2); can.paste(fr,off)
front=to_cmyk(can)
# ---- reverso 600 dpi con sangrado, girado 90 grados en sentido horario ----
bk=Image.open(D+"imprenta/reverso-con-sangrado-600dpi.png").convert("RGB")
rgb=np.array(bk).astype(np.float32)
cream=np.array(CREAM,np.float32); ink=np.array(INK,np.float32)
cm=np.array(to_cmyk(Image.new("RGB",(1,1),CREAM)).getpixel((0,0)),np.float32)   # cmyk del crema (0-255)
bkc=np.array(to_cmyk(bk)).astype(np.float32)
v=ink-cream; t=np.clip(((rgb-cream)@v)/(v@v),0,1)
res=np.linalg.norm(rgb-(cream+t[...,None]*v),axis=2)
mask=(res<16)&(t>0.02)
pureK=np.array([0,0,0,255],np.float32)
blend=(1-t[...,None])*cm+t[...,None]*pureK
bkc[mask]=blend[mask]
back=Image.fromarray(np.clip(bkc,0,255).astype(np.uint8),"CMYK").rotate(-90,expand=True)
print("front",front.size,"back",back.size, "texto/lineas en K puro:",round(float(mask.mean())*100,1),"% de pixeles")
# ---- PDF ----
TW,TH=100*mm,150*mm; BL=3*mm; SL=12*mm       # slug/margen para marcas
PW,PH=TW+2*SL,TH+2*SL
G="/usr/share/fonts/truetype/sand-box/google/"
K=CMYKColor(0,0,0,1)
c=canvas.Canvas(D+"imprenta/_tmp.pdf",pagesize=(PW,PH),pageCompression=1)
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
def page(img,label):
    c.drawImage(ImageReader(img),SL-BL,SL-BL,width=TW+2*BL,height=TH+2*BL)
    marks(label); c.showPage()
page(front,"P1 FRENTE - 10x15 cm vertical - sangrado 3 mm - CMYK FOGRA39 - tiro")
page(back,"P2 REVERSO - girado 90 grados horario - voltear por lado largo - retiro")
c.save()
# cajas TrimBox/BleedBox + OutputIntent
pdf=pikepdf.open(D+"imprenta/_tmp.pdf")
for p in pdf.pages:
    tb=[float(SL),float(SL),float(SL+TW),float(SL+TH)]; bb=[SL-BL,SL-BL,SL+TW+BL,SL+TH+BL]
    p.TrimBox=pikepdf.Array(tb); p.BleedBox=pikepdf.Array(bb); p.ArtBox=pikepdf.Array(tb)
icc=pdf.make_stream(open(ICC,"rb").read()); icc.N=4
oi=pikepdf.Dictionary(Type=pikepdf.Name.OutputIntent,S=pikepdf.Name.GTS_PDFX if False else pikepdf.Name("/GTS_PDFX"),
    OutputConditionIdentifier=pikepdf.String("FOGRA39L"),OutputCondition=pikepdf.String("ISO Coated v2 300% (ECI), FOGRA39L"),
    RegistryName=pikepdf.String("http://www.color.org"),Info=pikepdf.String("ISO Coated v2 300% (ECI)"),DestOutputProfile=icc)
pdf.Root.OutputIntents=pikepdf.Array([oi])
pdf.docinfo["/Title"]="Postal barranquero andino - Nativo MDE - archivo para imprenta"
pdf.save(D+"imprenta/postal-barranquero-imprenta.pdf")
import os; os.remove(D+"imprenta/_tmp.pdf")
