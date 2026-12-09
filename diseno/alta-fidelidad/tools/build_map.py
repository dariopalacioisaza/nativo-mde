"""Genera el esquema ilustrativo del valle de Aburrá (SVG) en dos orientaciones.
NO es cartografía: las 10 piezas son un teselado de Voronoi ponderado con semillas
colocadas a ojo (orden y vecindad aproximados de los municipios). Sin datos geográficos reales.
"""
import math, json, sys

# ── semillas en un plano esquemático (x = este, y = norte) ───────────────────
SEEDS = {  # nombre: (x, y, peso)
    "Barbosa":     (13.5, 17.2, 0),
    "Girardota":   (6.8, 13.4, 0),
    "Copacabana":  (1.6, 10.3, 0),
    "Bello":       (-3.0, 7.0, 0),
    "Medellín":    (-6.4, 0.2, 26),
    "Envigado":    (-1.6, -6.4, 0),
    "Itagüí":      (-8.6, -6.9, 0),
    "Sabaneta":    (-3.3, -11.2, 0),
    "La Estrella": (-9.2, -12.2, 0),
    "Caldas":      (-7.0, -17.2, 0),
}
# eje del valle y semianchos para la silueta
AXIS = [(-7.4,-20.4),(-7.0,-16.5),(-6.2,-11.0),(-5.4,-5.0),(-6.2,0.4),(-3.4,6.4),(1.6,10.4),(6.8,13.5),(13.2,17.4),(16.8,19.8)]
HALF = [3.2, 4.8, 7.8, 8.6, 9.8, 6.0, 4.8, 4.0, 4.0, 2.6]

def norm(v): l=math.hypot(*v); return (v[0]/l, v[1]/l)

def ribbon():
    left, right = [], []
    n=len(AXIS)
    for i,(p,h) in enumerate(zip(AXIS,HALF)):
        a = AXIS[max(i-1,0)]; b = AXIS[min(i+1,n-1)]
        t = norm((b[0]-a[0], b[1]-a[1])); nx,ny = -t[1], t[0]
        left.append((p[0]+nx*h, p[1]+ny*h)); right.append((p[0]-nx*h, p[1]-ny*h))
    pts = left + right[::-1]
    return pts

def chaikin(pts, it=3):
    for _ in range(it):
        out=[]
        for i in range(len(pts)):
            p=pts[i]; q=pts[(i+1)%len(pts)]
            out.append((0.75*p[0]+0.25*q[0], 0.75*p[1]+0.25*q[1]))
            out.append((0.25*p[0]+0.75*q[0], 0.25*p[1]+0.75*q[1]))
        pts=out
    return pts

def clip(poly, nx, ny, c):
    """Sutherland-Hodgman contra el semiplano nx*x+ny*y <= c"""
    out=[]
    for i in range(len(poly)):
        p=poly[i]; q=poly[(i+1)%len(poly)]
        dp=nx*p[0]+ny*p[1]-c; dq=nx*q[0]+ny*q[1]-c
        if dp<=0: out.append(p)
        if (dp<0 and dq>0) or (dp>0 and dq<0):
            t=dp/(dp-dq); out.append((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])))
    return out

OUTLINE = chaikin(ribbon(), 3)

def cells():
    res={}
    for a,(ax,ay,aw) in SEEDS.items():
        poly=list(OUTLINE)
        for b,(bx,by,bw) in SEEDS.items():
            if a==b: continue
            nx,ny=bx-ax,by-ay
            c=((bx*bx+by*by)-(ax*ax+ay*ay)+aw-bw)/2
            poly=clip(poly,nx,ny,c)
        res[a]=poly
    return res

def inside(pt,poly):
    x,y=pt; ins=False
    for i in range(len(poly)):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]
        if (y1>y)!=(y2>y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: ins=not ins
    return ins

def segdist(p,a,b):
    ax,ay=a; bx,by=b; px,py=p
    dx,dy=bx-ax,by-ay; l=dx*dx+dy*dy
    t=0 if l==0 else max(0,min(1,((px-ax)*dx+(py-ay)*dy)/l))
    return math.hypot(px-(ax+t*dx), py-(ay+t*dy))

def pole(poly, step=0.12):
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
    best=None; bd=-1
    x=min(xs)
    while x<=max(xs):
        y=min(ys)
        while y<=max(ys):
            if inside((x,y),poly):
                d=min(segdist((x,y),poly[i],poly[(i+1)%len(poly)]) for i in range(len(poly)))
                if d>bd: bd=d; best=(x,y)
            y+=step
        x+=step
    return best,bd

CELLS = cells()
POLES = {k:pole(v) for k,v in CELLS.items()}

# ── transformación por vista ─────────────────────────────────────────────────
def make_view(rot_deg, width, pad, max_h=None):
    th=math.radians(rot_deg)
    def rot(p): return (p[0]*math.cos(th)-p[1]*math.sin(th), p[0]*math.sin(th)+p[1]*math.cos(th))
    allp=[rot(p) for p in OUTLINE]
    minx=min(p[0] for p in allp); maxx=max(p[0] for p in allp)
    miny=min(p[1] for p in allp); maxy=max(p[1] for p in allp)
    s=(width-2*pad)/(maxx-minx)
    height=(maxy-miny)*s+2*pad
    def tf(p):
        r=rot(p); return (pad+(r[0]-minx)*s, pad+(maxy-r[1])*s)
    return tf, s, width, height, th

VIEWS = {
    "d": dict(rot=-34.0, width=780, pad=34),
    "m": dict(rot=31.5, width=320, pad=20),
}

def inv(view,pt):
    v=VIEWS[view]; tf,s,W,H,th=make_view(v["rot"],v["width"],v["pad"])
    th=-th  # deshacer rotación
    # reconstruir mínimos
    th0=math.radians(v["rot"])
    def rot(p): return (p[0]*math.cos(th0)-p[1]*math.sin(th0), p[0]*math.sin(th0)+p[1]*math.cos(th0))
    allp=[rot(p) for p in OUTLINE]
    minx=min(q[0] for q in allp); maxy=max(q[1] for q in allp)
    rx=(pt[0]-v["pad"])/s+minx; ry=maxy-(pt[1]-v["pad"])/s
    return (rx*math.cos(-th0)-ry*math.sin(-th0), rx*math.sin(-th0)+ry*math.cos(-th0))

def pts_attr(poly, tf):
    return " ".join(f"{x:.1f},{y:.1f}" for x,y in (tf(p) for p in poly))

def path_smooth(poly, tf):
    q=[tf(p) for p in poly]
    return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in q)+"Z"

# marcadores: desplazamientos respecto al polo de Medellín (plano esquemático)
MED,_ = POLES["Medellín"]
MARKERS = {
    "barranquero": dict(pos=(MED[0]-3.3, MED[1]-3.0), estado="creado",  img="assets/img/barranquero-medallon.jpg", nombre="Barranquero andino"),
    "titiribi":    dict(pos=(MED[0]+1.9, MED[1]+2.9), estado="creado",  img="assets/img/titiribi-medallon.jpg",    nombre="Titiribí pechirrojo"),
}
# zona generalizada de la tigrilla: manchas suaves sobre los cerros de Envigado, Itagüí, Sabaneta, La Estrella y Caldas
ZONE = chaikin([(-9.8,-9.2),(-5.2,-8.0),(-0.3,-9.5),(0.6,-13.0),(-3.0,-16.2),(-6.0,-19.2),(-9.6,-17.6),(-11.6,-13.6)],3)

LABEL_OFFSET = {  # ajuste fino de la etiqueta del municipio (plano esquemático)
    "Medellín": (-0.2, 0.0),
}

# Posiciones en coordenadas de pantalla de cada vista (ilustrativas; deben caer dentro de la caja de Medellín).
MARK_POS={"d":{"titiribi":(276,150),"barranquero":(250,250)},
          "m":{"titiribi":(62,420),"barranquero":(58,472)}}
LABEL_POS={"d":{"Medellín":(186,108),"Sabaneta":(240,408)},
           "m":{"Medellín":(165,352),"Envigado":(252,470),"La Estrella":(160,545)}}
ZONE_CHIP_XY={"d":(112,362),"m":(172,602)}

def svg(view):
    v=VIEWS[view]; tf,s,W,H,th=make_view(v["rot"],v["width"],v["pad"])
    mob = view=="m"
    o=[]
    o.append(f'<svg class="mapa-svg mapa-svg--{view}" viewBox="0 0 {W} {H:.0f}" role="group" aria-labelledby="mapa-t-{view}" focusable="false">')
    o.append(f'<title id="mapa-t-{view}">Esquema ilustrativo de los diez municipios del valle de Aburrá</title>')
    o.append('<defs>'
      '<pattern id="hatch-%s" patternUnits="userSpaceOnUse" width="7" height="7" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="7" stroke="#8A5A00" stroke-width="1.6" opacity=".55"/></pattern>'
      '<filter id="soft-%s" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="3.2"/></filter>'
      '<clipPath id="clip-b-%s"><circle cx="0" cy="-30" r="22"/></clipPath>'
      '<clipPath id="clip-t-%s"><circle cx="0" cy="-30" r="22"/></clipPath>'
      '</defs>' % (view,view,view,view))
    # sombra de papel de la silueta
    o.append(f'<path class="mapa-sombra" d="{path_smooth(OUTLINE,tf)}" transform="translate(0 5)"/>')
    # municipios
    o.append('<g class="mapa-munis">')
    order=list(CELLS.keys())
    for i,name in enumerate(order):
        o.append(f'<path class="muni muni-{i%3}" d="{path_smooth(CELLS[name],tf)}"><title>{name}</title></path>')
    o.append('</g>')
    # río (decorativo)
    river=[(-7.6,-20.0),(-6.9,-14.0),(-5.6,-8.0),(-5.5,-2.0),(-4.9,3.0),(-2.2,8.2),(2.8,11.6),(8.4,14.6),(14.0,18.2)]
    d="M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in (tf(p) for p in river))
    o.append(f'<path class="rio" d="{d}"/>')
    # zona tigrilla
    zd=path_smooth(ZONE,tf)
    o.append(f'<g class="zona" data-especie="tigrilla" data-estado="preparacion">'
             f'<path class="zona-halo" d="{zd}" filter="url(#soft-{view})"/>'
             f'<path class="zona-area" d="{zd}" fill="url(#hatch-{view})"/>'
             f'<path class="zona-borde" d="{zd}"/></g>')
    # nombres de municipios
    o.append('<g class="mapa-nombres" aria-hidden="true">')
    for name,(p,_) in POLES.items():
        x,y=LABEL_POS.get(view,{}).get(name) or tf(p)
        o.append(f'<text class="muni-nombre" x="{x:.1f}" y="{y:.1f}">{name.upper()}</text>')
    o.append('</g>')
    # marcadores
    o.append('<g class="marcadores">')
    def chip_w(txt, k): return len(txt)*k+26
    for key,m in MARKERS.items():
        x,y=MARK_POS[view][key]
        assert inside(inv(view,(x,y)), CELLS["Medellín"]), (view,key,"fuera de Medellín")
        w=156
        cx = 34
        o.append(
         f'<g class="marcador" role="button" tabindex="0" data-especie="{key}" data-estado="{m["estado"]}" '
         f'aria-label="{m["nombre"]}, creado. Posición ilustrativa. Abrir ficha." transform="translate({x:.1f} {y:.1f})"><g class="m-in">'
         f'<circle class="m-pulso" cx="0" cy="-30" r="26"/>'
         f'<circle class="m-hit" cx="0" cy="-30" r="30"/>'
         f'<path class="m-punta" d="M-9 -9 L0 0 L9 -9Z"/>'
         f'<circle class="m-anillo" cx="0" cy="-30" r="26"/>'
         f'<circle class="m-papel" cx="0" cy="-30" r="23"/>'
         f'<image href="{m["img"]}" x="-22" y="-52" width="44" height="44" clip-path="url(#clip-{key[0]}-{view})" '
         f'preserveAspectRatio="xMidYMid slice"/>'
         f'<g class="m-chip" transform="translate({cx:.0f} -52)"><rect width="{w:.0f}" height="40" rx="10"/>'
         f'<text class="m-nombre" x="12" y="17">{m["nombre"]}</text>'
         f'<text class="m-sub" x="12" y="31">posición ilustrativa</text></g>'
         f'</g></g>')
    zx,zy=ZONE_CHIP_XY[view]
    zw=212
    o.append(
     f'<g class="marcador marcador--zona" role="button" tabindex="0" data-especie="tigrilla" data-estado="preparacion" '
     f'aria-label="Tigrilla lanuda andina, en preparación. Zona generalizada, nunca un punto exacto. Abrir ficha." '
     f'transform="translate({zx:.1f} {zy:.1f})"><g class="m-in"><g class="m-chip m-chip--zona" transform="translate({-zw/2:.0f} -22)">'
     f'<rect width="{zw}" height="44" rx="11"/><rect class="m-muestra" x="10" y="12" width="20" height="20" rx="5"/>'
     f'<text class="m-nombre" x="40" y="18">Tigrilla lanuda andina</text>'
     f'<text class="m-sub" x="40" y="33">En preparación · zona generalizada</text></g>'
     f'<rect class="m-hit" x="{-zw/2:.0f}" y="-22" width="{zw}" height="44" fill="transparent"/></g></g>')
    o.append('</g></svg>')
    return "\n".join(o), (W,H,th)

if __name__=="__main__":
    for view in "dm":
        s,(W,H,th)=svg(view); print(view,W,round(H),len(s))
