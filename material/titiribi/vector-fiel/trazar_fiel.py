# Vectorización fiel (calco) del boceto elegido por Darío. Posteriza a la paleta del proyecto y traza con vtracer. CC0.
import numpy as np, cv2, vtracer
from PIL import Image
from sklearn.cluster import KMeans
SRC="/workspace/nativo-mde/titiribi/rutas/v3/variante-A-guayacan-percha.png"
D="/workspace/nativo-mde/titiribi/vector-fiel/"
im=cv2.cvtColor(cv2.imread(SRC),cv2.COLOR_BGR2RGB)          # 864x1152
H0,W0=im.shape[:2]
INK=(43,30,31); CREAM=(244,238,221)
# ---- ajustes mínimos sobre el boceto ----
# 1) ojo: sin anillo ni brillo (disco casi negro)
cv2.circle(im,(525,597),13,INK,-1,cv2.LINE_AA)
# 3) pico más corto: se comprime el pico ~27 % en horizontal, anclado a la base
x0,x1,y0,y1=428,492,583,628
strip=im[y0:y1,x0:x1].copy()
g=strip.astype(int); dark=((g.sum(2)<330)&(g[...,0]<140)).astype(np.uint8)   # píxeles del pico (gris/negro)
dark=cv2.dilate(dark,np.ones((3,3),np.uint8))
full=np.zeros((H0,W0),np.uint8); full[y0:y1,x0:x1]=dark
im=cv2.inpaint(im,full*255,6,cv2.INPAINT_TELEA)
nw=int((x1-x0)*0.72)
rs=cv2.resize(strip,(nw,y1-y0),interpolation=cv2.INTER_AREA); rm=cv2.resize(dark,(nw,y1-y0),interpolation=cv2.INTER_NEAREST)
xs=x1-nw
reg=im[y0:y1,xs:x1]; reg[rm>0]=rs[rm>0]
# 4) formato 2:3: recorte lateral mínimo (72 px a la izquierda, 24 a la derecha) -> 768x1152
im=im[:,72:72+768]
# ---- 2x, posterizado a la paleta del proyecto ----
im2=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
im2=cv2.bilateralFilter(im2,9,40,9)
lab=cv2.cvtColor(im2,cv2.COLOR_RGB2LAB).astype(np.float32)
h,w=lab.shape[:2]
rng=np.random.default_rng(1); idx=rng.choice(h*w,200000,replace=False)
km=KMeans(n_clusters=20,n_init=3,random_state=1).fit(lab.reshape(-1,3)[idx])
cent=km.cluster_centers_
PAL={"rojo":(250,65,52),"cobalto":(47,95,150),"amarillo":(244,197,66),"negro":(43,30,31),"crema":(244,238,221)}
palLab={k:cv2.cvtColor(np.uint8([[v]]),cv2.COLOR_RGB2LAB)[0,0].astype(np.float32) for k,v in PAL.items()}
cols=[]
for c in cent:
    k,dm=min(((k,np.linalg.norm(c-p)) for k,p in palLab.items()),key=lambda t:t[1])
    cols.append(PAL[k] if dm<26 else tuple(int(x) for x in cv2.cvtColor(np.uint8([[c]]),cv2.COLOR_LAB2RGB)[0,0]))
lab_lbl=km.predict(lab.reshape(-1,3)).reshape(h,w).astype(np.uint8)
lab_lbl=cv2.medianBlur(lab_lbl,7)
from scipy.ndimage import distance_transform_edt
cl=np.array(cols,np.uint8); labc=cv2.cvtColor(cl[None],cv2.COLOR_RGB2LAB)[0].astype(float)
Lc=labc[:,0]*100/255; ch=np.hypot(labc[:,1]-128,labc[:,2]-128)
tan=np.array([(40<Lc[i]<90) and ch[i]<34 for i in range(len(cols))])
isred=np.array([tuple(c)==PAL["rojo"] for c in cols]); isink=np.array([tuple(c)==PAL["negro"] for c in cols])
bird=(isred[lab_lbl]|isink[lab_lbl]).astype(np.uint8)
bx=np.zeros_like(bird); bx[1000:2020,(425-72)*2:(790-72)*2]=1; bird*=bx
bird=cv2.morphologyEx(bird,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
ring=cv2.dilate(bird,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))&(1-bird)
iscream=np.array([tuple(c)==PAL['crema'] for c in cols])
bad=(ring>0)&(tan|iscream)[lab_lbl]                       # borde claro/beige alrededor del ave
valid=~bad & (bird==0)
_,(iy,ix)=distance_transform_edt(~valid,return_indices=True)
lab_lbl=np.where(bad,lab_lbl[iy,ix],lab_lbl).astype(np.uint8)
out=cl[lab_lbl]
# pico negro (el gris del boceto pasa a negro cálido)
bx0,bx1,by0,by1=(428-72)*2,(500-72)*2,583*2,628*2
reg=out[by0:by1,bx0:bx1]; dk=(reg.astype(int).sum(2)<330)|((reg.astype(int).sum(2)<420)&(np.abs(reg[...,0].astype(int)-reg[...,2])<40))
reg[dk]=INK
# ---- sangrado 3 mm: se extiende el borde por reflejo (46 px a 2x) ----
P=46
out=cv2.copyMakeBorder(out,P,P,P,P,cv2.BORDER_REFLECT)
Image.fromarray(out).save(D+"posterizado.png")
cfg=vtracer.Config(hierarchical="cutout",mode="spline",filter_speckle=12,color_precision=8,layer_difference=4,corner_threshold=60,length_threshold=4.0,max_iterations=10,splice_threshold=45,path_precision=2)
vtracer.convert_file(D+"posterizado.png",D+"_traza.svg",cfg)
import re
s=open(D+"_traza.svg").read()
body=s[s.index(">",s.index("<svg"))+1:s.rindex("</svg>")]
Wp,Hp=out.shape[1],out.shape[0]
hdr='<!-- Postal titiribi pechirrojo · frente (calco fiel del boceto v3-A, posterizado a la paleta del proyecto y trazado con vtracer) · Nativo MDE · CC0 -->\n'
open(D+"titiribi-frente-fiel-sangrado.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wp}" height="{Hp}" viewBox="0 0 {Wp} {Hp}">\n{hdr}{body}</svg>')
open(D+"titiribi-frente-fiel.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1536" height="2304" viewBox="{P} {P} 1536 2304">\n{hdr}{body}</svg>')
print(out.shape,len(body)//1000,"KB",len(set(cols)),"colores")
