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
INK="#14181A"; TURQ="#EF3C2C"; BLUE="#2F5F96"; CREAM="#F4EEDD"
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


def para_i(s,x,y,size,maxw,lead,fill=INK):
    # s con *cursiva*; envuelve por palabras mezclando Fraunces normal y cursiva
    toks=[]
    ital=False
    for part in s.split('*'):
        for wd in part.split(' '):
            if wd!='': toks.append((wd,ital))
        ital=not ital
    def w(t): return width(F['ital'] if t[1] else F['body'],t[0],size)
    sp=width(F['body']," ",size)
    lines=[];cur=[];cw=0
    for t in toks:
        add=w(t)+(sp if cur else 0)
        if cw+add<=maxw or not cur: cur.append(t); cw+=add
        else: lines.append(cur);cur=[t];cw=w(t)
    lines.append(cur)
    for ln in lines:
        cx=x
        for t in ln:
            f=F['ital'] if t[1] else F['body']
            text(f,t[0],cx,y,size,fill); cx+=w(t)+sp
        y+=lead
    return y

M=96; DIV=900
out.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/>')
# marca provisional
w1=text(F['title'],"Nativo",M,158,86)
text(F['osw'],"MDE",M+w1+22,158,66,track=7)
out.append(f'<rect x="{M}" y="184" width="150" height="7" fill="{TURQ}"/>')
# icono decorativo: cabeza con cresta corta (equivalente de las raquetas del barranquero)
RED="#FA4134"
out.append(f'<g id="icono-titiribi" transform="translate(690 62)">'
 # percha y patas
 f'<path d="M14 116 L104 112" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
 f'<path d="M46 98 L46 113 M58 98 L58 112" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
 # cola (negra, media)
 f'<path d="M66 88 L82 86 L94 128 L82 130 Z" fill="{INK}"/>'
 # cuerpo y cabeza rojos (garganta, pecho, vientre, corona)
 f'<ellipse cx="52" cy="72" rx="31" ry="30" fill="{RED}"/>'
 f'<circle cx="38" cy="38" r="25" fill="{RED}"/>'
 # cresta corta
 f'<path d="M25 24 Q26 6 46 3 Q40 10 46 14 Q52 14 56 10 L52 26 Z" fill="{RED}"/>'
 # dorso y ala (negro)
 f'<path d="M58 40 Q88 46 86 82 Q80 98 60 94 Q48 80 50 58 Q52 46 58 40 Z" fill="{INK}"/>'
 # antifaz: del pico, por el ojo, hasta la nuca
 f'<path d="M14 35 Q36 28 60 34 L60 46 Q38 44 14 41 Z" fill="{INK}"/>'
 # pico corto
 f'<path d="M17 34 L2 39 L17 43 Z" fill="{INK}"/>'
 f'</g>')
# nombres
text(F['title'],"Titiribí pechirrojo",M,290,74)
text(F['ital'],"Pyrocephalus rubinus",M,348,46)
# ubicacion
y=428
text(F['osw'],"UBICACIÓN",M,y,34,track=5)
out.append(f'<rect x="{M}" y="{y+14}" width="60" height="4" fill="{TURQ}"/>')
y=para(F['body'],"En Colombia vive en zonas abiertas con árboles dispersos, hasta unos 3.000 m. En Medellín se ve todo el año en parques, jardines y cerros como el Jardín Botánico, el Nutibara, El Volador y La Asomadera.",M,y+56,34,900-M-50,43)
# datos
y+=20
text(F['osw'],"TRES DATOS",M,y,34,track=5)
out.append(f'<rect x="{M}" y="{y+14}" width="60" height="4" fill="{TURQ}"/>')
y+=60
facts=["Mide 13 a 14 cm; solo el macho es rojo, la hembra es gris parda con el vientre durazno.",
       "Sale de una rama baja a atrapar insectos en el aire y vuelve, moviendo la cola.",
       "*Pyrocephalus* significa “cabeza de fuego”; el macho canta en vuelo."]
for i,f in enumerate(facts,1):
    out.append(f'<circle cx="{M+17}" cy="{y-11}" r="19" fill="{TURQ}"/>')
    text(F['osw'],str(i),M+19,y-1,26,anchor='c')
    y=para_i(f,M+54,y,34,DIV-M-54-28,43)+8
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
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n<!-- Reverso postal titiribi pechirrojo. Texto convertido a trazados. Fuentes: Fraunces y Oswald (SIL OFL 1.1). Logotipo de Nativo MDE: PROPUESTA PROVISIONAL, no marca oficial. -->\n'+"\n".join(out)+'\n</svg>'
d="/workspace/nativo-mde/titiribi/vector/"
open(d+"titiribi-reverso.svg","w").write(svg)
import cairosvg, os
B=3/25.4*300
BW,BH=W+2*B,H+2*B
bsvg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{BW:.2f}" height="{BH:.2f}" viewBox="0 0 {BW:.2f} {BH:.2f}">\n'
      f'<rect width="{BW:.2f}" height="{BH:.2f}" fill="{CREAM}"/>\n<g transform="translate({B:.3f} {B:.3f})">\n'+"\n".join(out)+'\n</g>\n</svg>')
open(d+"titiribi-reverso-con-sangrado.svg","w").write(bsvg)
cairosvg.svg2png(bytestring=bsvg.encode(),write_to=d+"titiribi-reverso-sangrado-600ppp.png",output_width=round(BW*2),output_height=round(BH*2))
cairosvg.svg2png(bytestring=svg.encode(),write_to=d+"titiribi-reverso.png",output_width=W,output_height=H)
print("ok y final",y)
