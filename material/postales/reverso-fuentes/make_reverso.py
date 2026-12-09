# Genera el reverso de la postal (SVG con texto a trazados + PNG). Fuentes OFL: Fraunces y Oswald.
import io, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
G="/usr/share/fonts/truetype/sand-box/google/"
def inst(path, axes):
    f=TTFont(path); instantiateVariableFont(f, axes, inplace=True); 
    b=io.BytesIO(); f.save(b); b.seek(0); return TTFont(b)
F={
 'title': inst(G+"Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf",{'wght':700,'opsz':72,'SOFT':50,'WONK':0}),
 'body':  inst(G+"Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf",{'wght':420,'opsz':14,'SOFT':0,'WONK':0}),
 'bodyb': inst(G+"Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf",{'wght':650,'opsz':14,'SOFT':0,'WONK':0}),
 'ital':  inst(G+"Fraunces/Fraunces-Italic-VariableFont_SOFT,WONK,opsz,wght.ttf",{'wght':420,'opsz':36,'SOFT':0,'WONK':0}),
 'osw':   inst(G+"Oswald/Oswald-VariableFont_wght.ttf",{'wght':500}),
}
INK="#14181A"; TURQ="#45B8D0"; BLUE="#2F5F96"; CREAM="#F4EEDD"
W,H=1772,1181
out=[]
def width(font,text,size,track=0):
    cmap=font.getBestCmap(); hm=font['hmtx']; upm=font['head'].unitsPerEm
    return sum(hm[cmap[ord(c)]][0] for c in text)*size/upm + track*len(text)
def text(font,s,x,y,size,fill=INK,track=0,anchor='l'):
    cmap=font.getBestCmap(); gs=font.getGlyphSet(); hm=font['hmtx']; upm=font['head'].unitsPerEm
    sc=size/upm; w=width(font,s,size,track)
    if anchor=='c': x-=w/2
    elif anchor=='r': x-=w
    d=[]; cx=x
    for c in s:
        gn=cmap[ord(c)]
        pen=SVGPathPen(gs)
        tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[gn].draw(tp)
        p=pen.getCommands()
        if p: d.append(p)
        cx+=hm[gn][0]*sc+track
    out.append(f'<path d="{" ".join(d)}" fill="{fill}"/>')
    return w
def wrap(font,s,size,maxw):
    lines=[];cur=""
    for wd in s.split():
        t=(cur+" "+wd).strip()
        if width(font,t,size)<=maxw: cur=t
        else: lines.append(cur);cur=wd
    lines.append(cur); return lines
def para(font,s,x,y,size,maxw,lead,fill=INK):
    for ln in wrap(font,s,size,maxw):
        text(font,ln,x,y,size,fill); y+=lead
    return y

M=96; DIV=900
out.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/>')
# marca provisional
w1=text(F['title'],"Nativo",M,158,86)
text(F['osw'],"MDE",M+w1+22,158,66,track=7)
out.append(f'<rect x="{M}" y="184" width="150" height="7" fill="{TURQ}"/>')
# raqueta decorativa (vector simple)
def raq(x,y,ang,col):
    out.append(f'<g transform="translate({x} {y}) rotate({ang})"><ellipse cx="0" cy="92" rx="15" ry="34" fill="{col}"/>'
     f'<path d="M0 0 L0 128" stroke="{INK}" stroke-width="2.6"/></g>')
out.append(f'<path d="M742 54 L742 68" stroke="{INK}" stroke-width="2.6"/>')
out.append(f'<path d="M742 68 Q 742 80 722 92 M742 68 Q 742 80 762 92" stroke="{INK}" stroke-width="2.6" fill="none"/>')
raq(722,92,0,TURQ); raq(762,92,0,BLUE)
# nombres
text(F['title'],"Barranquero andino",M,290,74)
text(F['ital'],"Momotus aequatorialis",M,348,46)
# ubicacion
y=428
text(F['osw'],"UBICACIÓN",M,y,34,track=5)
out.append(f'<rect x="{M}" y="{y+14}" width="60" height="4" fill="{TURQ}"/>')
y=para(F['body'],"Andes de Colombia, Ecuador, Perú y Bolivia. En el valle de Aburrá vive en bordes de bosque húmedo de montaña, bosque secundario y árboles junto a quebradas; también entra a parques y cerros de la ciudad.",M,y+56,34,DIV-M-50,43)
# datos
y+=20
text(F['osw'],"TRES DATOS",M,y,34,track=5)
out.append(f'<rect x="{M}" y="{y+14}" width="60" height="4" fill="{TURQ}"/>')
y+=60
facts=["Mide de 46 a 48 cm; tiene el vientre verde y una mancha negra en el centro del pecho.",
       "Su cola larga termina en dos raquetas y la mueve como un péndulo.",
       "No arma nido de palitos: excava un túnel en un barranco, de ahí su nombre."]
for i,f in enumerate(facts,1):
    out.append(f'<circle cx="{M+17}" cy="{y-11}" r="19" fill="{TURQ}"/>')
    text(F['osw'],str(i),M+19,y-1,26,anchor='c')
    y=para(F['body'],f,M+54,y,34,DIV-M-54-40,43)+8
# divisoria
out.append(f'<line x1="{DIV}" y1="96" x2="{DIV}" y2="1024" stroke="{INK}" stroke-width="2.4"/>')
# sello
sx,sy,sw,sh=1492,96,184,228
out.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-dasharray="1 11" stroke-linecap="round"/>')
# direccion
for k in range(4):
    yy=560+k*110
    out.append(f'<line x1="{DIV+70}" y1="{yy}" x2="{W-M}" y2="{yy}" stroke="{INK}" stroke-width="2.2"/>')
# pie
out.append(f'<line x1="{M}" y1="1040" x2="{W-M}" y2="1040" stroke="{TURQ}" stroke-width="3"/>')
text(F['osw'],"NATIVO MDE",M,1078,34,track=5)
text(F['body'],"nativomde@atomika.co",M,1118,34)
text(F['body'],"Ilustración CC0 · Dominio público",W-M,1118,34,anchor='r')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n<!-- Reverso postal barranquero andino. Texto convertido a trazados. Fuentes: Fraunces y Oswald (SIL OFL 1.1). Logotipo de Nativo MDE: PROPUESTA PROVISIONAL, no marca oficial. -->\n'+"\n".join(out)+'\n</svg>'
d="/workspace/nativo-mde/postales/"
open(d+"postal-bosque-reverso.svg","w").write(svg)
import cairosvg
B=3/25.4*300   # 3 mm de sangrado en unidades de 1/300 pulgada
BW,BH=W+2*B,H+2*B
bsvg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{BW:.2f}" height="{BH:.2f}" viewBox="0 0 {BW:.2f} {BH:.2f}">\n'
      f'<rect width="{BW:.2f}" height="{BH:.2f}" fill="{CREAM}"/>\n<g transform="translate({B:.3f} {B:.3f})">\n'+"\n".join(out)+'\n</g>\n</svg>')
import os
os.makedirs(d+"imprenta",exist_ok=True)
open(d+"imprenta/reverso-con-sangrado.svg","w").write(bsvg)
cairosvg.svg2png(bytestring=bsvg.encode(),write_to=d+"imprenta/reverso-con-sangrado-600dpi.png",output_width=round(BW*2),output_height=round(BH*2))
cairosvg.svg2png(bytestring=svg.encode(),write_to=d+"postal-bosque-reverso.png",output_width=W,output_height=H)
print("ok",y)
