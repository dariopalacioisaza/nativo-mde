# Frente vectorial de la postal del titiribí pechirrojo (10x15 cm, cartel tipo risografía, tintas planas).
# Todo se dibuja en código (geometría propia, sin trazado automático). CC0.
import random, math, sys
RED="#FA4134"; BLUE="#2F5F96"; YEL="#F4C542"; INK="#2B1E1F"; CREAM="#F4EEDD"; EYE="#1B2638"
W,H=1200,1800
o=[]            # lista de fragmentos SVG
def A(s): o.append(s)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def poly(pts,fill,extra=""):
    A(f'<polygon points="{" ".join(f(x)+","+f(y) for x,y in pts)}" fill="{fill}" {extra}/>')
def rect(x,y,w,h,fill,extra=""): A(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}" {extra}/>')
def circ(x,y,r,fill,extra=""): A(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" {extra}/>')
def path(d,fill="none",extra=""): A(f'<path d="{d}" fill="{fill}" {extra}/>')

def bez(p0,p1,p2,n=24):  # cuadrática
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def taper(pts,w0,w1):
    n=len(pts); L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(n-1,i+1)]
        dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1
        nx,ny=-dy/d,dx/d; w=(w0+(w1-w0)*i/(n-1))/2
        L.append((x+nx*w,y+ny*w)); R.append((x-nx*w,y-ny*w))
    return L+R[::-1]

random.seed(7)
# ---------------- defs: tramas de semitono ----------------
A(f'''<defs>
<pattern id="dB" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="8" cy="8" r="3.6" fill="{BLUE}"/></pattern>
<pattern id="dBf" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="5" cy="5" r="2.1" fill="{BLUE}"/></pattern>
<pattern id="dK" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="5.5" cy="5.5" r="3" fill="{INK}"/></pattern>
<pattern id="dKf" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4" cy="4" r="1.8" fill="{INK}"/></pattern>
<pattern id="dK2" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="3.5" cy="3.5" r="2.7" fill="#2B1E1F"/></pattern>
<clipPath id="silueta"><circle cx="-30" cy="-250" r="72"/><ellipse cx="22" cy="-138" rx="84" ry="124" transform="rotate(-28 22 -138)"/></clipPath>
</defs>''')
BG=-80; BR=W+80; BB=H+80  # el dibujo se extiende más allá del corte para el sangrado
# ---------------- papel y sol ----------------
rect(BG,BG,W-BG+80,H-BG+80,CREAM)
circ(300,330,190,YEL)
# ---------------- montañas ----------------
path(f"M{BG},1010 L{BG},700 C60,690 130,650 210,720 C300,800 380,840 470,810 C600,770 700,700 800,740 C900,770 1000,690 1100,610 C1160,560 1220,600 {BR},640 L{BR},1010 Z","url(#dB)")
path(f"M{BG},1260 L{BG},860 C80,840 160,800 250,850 C340,900 420,930 520,960 C620,1000 700,1060 820,1070 C920,1075 1000,1050 1100,1020 C1150,1005 1200,1000 {BR},1000 L{BR},1260 Z",BLUE)
rect(BG,1120,W-BG+80,H-1120+80,BLUE)   # masa de ciudad en sombra (cobalto)
# ---------------- cerro Nutibara + Pueblito Paisa ----------------
hill=f"M{BG},1420 L{BG},1090 C0,1070 40,1052 80,1048 L300,1046 C350,1050 390,1110 440,1190 C480,1250 540,1300 620,1330 L620,1420 Z"
path(hill,YEL)
path(hill,"url(#dK)",'opacity="1" ')
# repinta la parte alta (semitono solo en laderas) y bosque en manchas cobalto
path(f"M{BG},1060 L{BG},1090 C0,1070 40,1052 80,1048 L300,1046 C340,1048 360,1070 380,1095 C300,1090 200,1086 100,1080 C20,1076 -40,1074 {BG},1060 Z",YEL)
random.seed(3)
def trees(x0,y0,x1,y1,n,rmin,rmax):
    for _ in range(n):
        x=random.uniform(x0,x1); y=random.uniform(y0,y1); r=random.uniform(rmin,rmax)
        A(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*1.25)}" ry="{f(r)}" fill="{BLUE}"/>')
# laderas: bosque cobalto
for (x0,y0,x1,y1,n) in ((-60,1090,150,1300,16),(120,1100,330,1250,12),(300,1120,520,1300,12),(380,1230,620,1330,8)):
    trees(x0,y0,x1,y1,n,12,26)
# --- Pueblito Paisa en la cima (plano y = 1046) ---
def casa(x,y,w,h,rw=0,door=True,tall=False):
    # casa blanca con techo de teja a dos aguas (amarillo con líneas de teja cobalto)
    rect(x,y-h,w,h,CREAM)
    rect(x+w-5,y-h,5,h,BLUE)                      # sombra lateral
    rh=h*0.55
    poly([(x-4,y-h+2),(x+w/2,y-h-rh),(x+w+4,y-h+2)],YEL)
    for k in (1,2):
        t=k/3
        A(f'<line x1="{f(x-4+ (w/2+4)*t)}" y1="{f(y-h+2-(rh+2)*t)}" x2="{f(x+w+4-(w/2+4)*t)}" y2="{f(y-h+2-(rh+2)*t)}" stroke="{BLUE}" stroke-width="1.8"/>')
    poly([(x-4,y-h+2),(x+w/2,y-h-rh),(x+w+4,y-h+2)],"none",f'stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"')
    if door: rect(x+w*0.38,y-h*0.5,w*0.2,h*0.5,BLUE)
    rect(x+w*0.12,y-h*0.78,w*0.16,h*0.2,BLUE)
random.seed(11)
# fila trasera
for x,w,h in ((84,30,20),(118,34,24),(238,30,22),(268,32,20),(98,36,22)):
    casa(x,1038,w,h,door=False)
# iglesia: nave, torre con campanario y cruz
rect(150,1046-58,62,58,CREAM); rect(207,1046-58,5,58,BLUE)
poly([(144,1046-56),(181,1046-96),(218,1046-56)],YEL)
for k in (1,2,3):
    t=k/4; A(f'<line x1="{f(144+37*t)}" y1="{f(990-40*t)}" x2="{f(218-37*t)}" y2="{f(990-40*t)}" stroke="{BLUE}" stroke-width="2"/>')
poly([(144,990),(181,950),(218,990)],"none",f'stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"')
rect(214,1046-118,32,118,CREAM); rect(241,1046-118,5,118,BLUE)         # torre
rect(220,1046-110,20,26,BLUE); path("M222,938 L222,934 Q230,924 238,934 L238,938 Z",CREAM)  # campanario
rect(218,1046-125,24,8,CREAM)
poly([(212,1046-118),(230,1046-150),(248,1046-118)],YEL)
poly([(212,928),(230,896),(248,928)],"none",f'stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"')
rect(228.6,874,2.8,24,INK); rect(222,880,16,2.8,INK)                    # cruz
path("M168,1046 L168,1020 Q175,1008 182,1020 L182,1046 Z",BLUE)         # portón
circ(181,982,6,BLUE)                                                    # rosetón
# casas del frente y plaza
for x,w,h in ((60,40,28),(258,42,30),(300,36,24),(20,38,26),(104,38,26),(380,0,0)):
    if w: casa(x,1060,w,h)
rect(110,1046,50,14,CREAM)  # plaza
# ---------------- Torre Coltejer ----------------
TX=440; TB=1330
def tower():
    # cuerpo esbelto que se afila y remata en una aguja de punta doble con ojo calado
    L=lambda y:TX-(60-(1330-y)*0.0  )
    # contorno izquierdo / derecho  (semiancho por altura)
    def hw(y):
        if y>=800: return 58-(1330-y)*0.012
        if y>=690: return 52-(800-y)*0.14
        return 38-(690-y)*0.07
    ys=[TB,1000,800,740,690]
    left=[(TX-hw(y),y) for y in ys]; right=[(TX+hw(y),y) for y in ys]
    # base escalonada (podio)
    rect(TX-120,TB-70,240,80,CREAM); rect(TX+60,TB-70,60,80,BLUE)
    rect(TX-120,TB-78,240,10,INK)
    # fuste: cara izquierda crema, cara derecha amarilla
    body_l=left+[(TX,690)]+[(TX,TB)]
    body_r=[(TX,TB),(TX,690)]+right[::-1]
    poly([(TX-hw(y),y) for y in ys]+[(TX,690),(TX,TB)],CREAM)
    poly([(TX,TB),(TX,690)]+[(TX+hw(y),y) for y in ys[::-1]],YEL)
    # agujas (dos puntas) sobre el hombro
    yb=690
    pl=[(TX-hw(yb),yb),(TX-6,yb),(TX-5,520+0),(TX-hw(yb)+12,yb-40)]
    # punta izquierda y derecha: dos prismas afilados
    poly([(TX-38,690),(TX-1,690),(TX-1,594),(TX-8,520),(TX-26,610)],CREAM)
    poly([(TX+1,690),(TX+38,690),(TX+26,610),(TX+8,520),(TX+1,594)],YEL)
    # ojo de aguja calado (se ve el cielo) entre las puntas
    path(f"M{TX},688 C{TX-9},668 {TX-9},620 {TX},590 C{TX+9},620 {TX+9},668 {TX},688 Z",CREAM)
    # contorno
    A(f'<polyline points="{f(TX-hw(TB))},{TB} {" ".join(f(TX-hw(y))+","+f(y) for y in ys)} {f(TX-26)},610 {f(TX-8)},520 {f(TX-1)},594 {f(TX)},590" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    A(f'<polyline points="{f(TX)},590 {f(TX+1)},594 {f(TX+8)},520 {f(TX+26)},610 {" ".join(f(TX+hw(y))+","+f(y) for y in ys[::-1])} {f(TX+hw(TB))},{TB}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    path(f"M{TX},688 C{TX-9},668 {TX-9},620 {TX},590 C{TX+9},620 {TX+9},668 {TX},688 Z","none",f'stroke="{INK}" stroke-width="2.6"')
    A(f'<line x1="{TX}" y1="688" x2="{TX}" y2="{TB}" stroke="{INK}" stroke-width="2"/>')
    # franjas de ventanas (bandas verticales finas) y pisos
    for k in (-0.62,-0.34,0.34,0.62):
        for y0 in range(0,1):
            x=TX+k*hw(1100)
            A(f'<line x1="{f(x)}" y1="{TB-80}" x2="{f(TX+k*hw(740))}" y2="745" stroke="{BLUE}" stroke-width="3.2"/>')
    for y in range(760,TB-80,26):
        A(f'<line x1="{f(TX-hw(y))}" y1="{y}" x2="{f(TX+hw(y))}" y2="{y}" stroke="{BLUE}" stroke-width="1.2" opacity="0.9"/>')
tower_idx=len(o)
# ---------------- ciudad ----------------
def edificio(x,base,w,h,kind,win=True,roof=True):
    wall={'c':CREAM,'y':YEL,'b':BLUE}[kind]; wc=BLUE if kind!='b' else CREAM
    rect(x,base-h,w,h,wall)
    if kind=='c': rect(x+w-max(6,w*.18),base-h,max(6,w*.18),h,"url(#dB)")
    if kind=='y': rect(x+w-max(6,w*.18),base-h,max(6,w*.18),h,"url(#dK)")
    A(f'<rect x="{f(x)}" y="{f(base-h)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="{INK}" stroke-width="2"/>')
    if roof: rect(x-2,base-h-5,w+4,6,BLUE if kind!='b' else INK)
    if win:
        cols=max(1,int((w-12)//17)); rows=int((h-18)//22)
        cw=(w-12-max(6,w*.18)*0.5)/cols
        for r in range(rows):
            for c in range(cols):
                wx=x+7+c*cw+(cw-9)/2; wy=base-h+12+r*22
                rect(wx,wy,9,12,wc)
def fila(x0,x1,base,hmin,hmax,wmin,wmax,seed,pal='cyb',win=True):
    random.seed(seed); x=x0; i=0
    while x<x1:
        w=random.randint(wmin,wmax); h=random.randint(hmin,hmax)
        k=pal[(i+random.randint(0,1))%len(pal)]; i+=1
        edificio(x,base,w,h,k,win); x+=w+random.randint(-2,6)
# fila trasera (más baja y tenue: solo semitono) detrás del ave
def trasera(x0,x1,base,hmin,hmax,seed):
    random.seed(seed); x=x0
    while x<x1:
        w=random.randint(34,64); h=random.randint(hmin,hmax)
        rect(x,base-h,w,h,CREAM); rect(x,base-h,w,h,"url(#dBf)"); A(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="none" stroke="{BLUE}" stroke-width="2"/>'); x+=w+random.randint(0,6)
trasera(380,1290,1330,70,140,5)
trasera(600,1000,1330,150,240,8)
fila(330,1290,1380,60,120,40,70,21,'cyb')
tower_pos=len(o)
tower_marker=len(o)
tower()
fila(-60,360,1400,120,230,44,70,31,'cyb')           # edificios altos a la izquierda de la torre
fila(560,1290,1410,40,86,44,76,32,'cyb')              # bajos detrás del ave
# alto a la derecha de la torre (escala: ~1/3 de la torre)
for x,h,k in ((356,250,'y'),(414,170,'b')):
    pass
fila(-60,330,1470,70,130,50,80,41,'yc')
fila(-60,1000,1560,60,110,50,84,61,'cyb')
# casas de ladera con techo de teja en primer plano
def casa_gr(x,base,w,h,kind):
    wall={'c':CREAM,'y':YEL}[kind]
    rect(x,base-h,w,h,wall); rect(x+w-8,base-h,8,h,"url(#dB)" if kind=='c' else "url(#dK)")
    A(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
    rh=h*0.42
    poly([(x-10,base-h+3),(x+w*0.22,base-h-rh),(x+w*0.78,base-h-rh),(x+w+10,base-h+3)],YEL if kind=='c' else BLUE)
    for k in range(1,4):
        t=k/4; yy=base-h+3-(rh+3)*t
        A(f'<line x1="{f(x-10+(w*0.22+10)*t)}" y1="{f(yy)}" x2="{f(x+w+10-(w*0.22+10)*t)}" y2="{f(yy)}" stroke="{BLUE if kind=="c" else YEL}" stroke-width="2.2"/>')
    poly([(x-10,base-h+3),(x+w*0.22,base-h-rh),(x+w*0.78,base-h-rh),(x+w+10,base-h+3)],"none",f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"')
    n=max(1,int((w-20)//34))
    for c in range(n):
        wx=x+14+c*((w-28)/n)+((w-28)/n-18)/2
        rect(wx,base-h*0.78,18,26,BLUE)
        A(f'<line x1="{f(wx-3)}" y1="{f(base-h*0.78+26)}" x2="{f(wx+21)}" y2="{f(base-h*0.78+26)}" stroke="{INK}" stroke-width="3"/>')
    rect(x+w*0.4,base-h*0.4,w*0.16,h*0.4,BLUE if kind=='c' else INK)
random.seed(51)
x=-60
while x<1320:
    w=random.randint(110,150); casa_gr(x,1640+random.choice((0,0,10)),w,random.randint(84,100),'c' if random.random()<.55 else 'y'); x+=w+random.randint(14,30)
x=-100
while x<1320:
    w=random.randint(140,180); casa_gr(x,1850,w,random.randint(100,120),'y' if random.random()<.5 else 'c'); x+=w+random.randint(12,26)
# ---------------- guayacán ----------------
def smooth(pts,n=10):
    out=[]
    for i in range(len(pts)-1):
        p0=pts[max(0,i-1)];p1=pts[i];p2=pts[i+1];p3=pts[min(len(pts)-1,i+2)]
        for t in [k/n for k in range(n)]:
            t2=t*t;t3=t2*t
            out.append((0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3),
                        0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)))
    out.append(pts[-1]); return out
def bark(pts,w0,w1,crack=True):
    pg=taper(smooth(pts,8),w0,w1)
    poly(pg,CREAM); poly(pg,"url(#dK)")
    # lado derecho más oscuro: franja de semitono denso
    sm=smooth(pts,8); n=len(sm)
    A(f'<polygon points="{" ".join(f(x)+","+f(y) for x,y in pg)}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
    if crack:
        sh=taper(smooth([(x+w0*.3,y) for x,y in pts],8),w0*.36,w1*.36); poly(sh,"url(#dK2)")
        sm=smooth(pts,8); random.seed(int(w0))
        for k in range(int(len(sm)/2.2)):
            i=random.randint(0,len(sm)-6); j=min(len(sm)-1,i+random.randint(3,7))
            w=(w0+(w1-w0)*i/len(sm))/2*random.uniform(-.6,.6)
            A(f'<path d="M{f(sm[i][0]+w)},{f(sm[i][1])} L{f(sm[j][0]+w+random.uniform(-3,3))},{f(sm[j][1])}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
TRUNK=[(1056,1920),(1046,1650),(1030,1400),(1012,1100),(1006,800),(1002,500),(998,240)]
# ramas ascendentes (grosas, pocas) del tronco a la copa
BR_L=[[(1010,1000),(950,930),(870,840),(800,770)],
      [(1006,830),(950,750),(890,670),(840,610)],
      [(1003,670),(955,600),(915,530),(880,470)],
      [(1001,510),(965,450),(940,390),(920,330)]]
BR_R=[[(1014,960),(1090,900),(1160,850),(1240,800)],
      [(1008,790),(1070,720),(1130,660),(1195,600)],
      [(1004,620),(1050,560),(1100,500),(1145,440)],
      [(1001,450),(1040,400),(1070,340),(1095,290)]]
SUB=[]  # ramitas secundarias finas
random.seed(77)
def ramita(p,ang,L,w):
    x,y=p; a=math.radians(ang)
    q=(x+math.cos(a)*L,y+math.sin(a)*L)
    mid=(x+math.cos(a)*L*.5+random.uniform(-8,8),y+math.sin(a)*L*.5+random.uniform(-8,8))
    return [p,mid,q],w
ENDS=[]
# la rama del ave (baja, pelada, despejada): sale del tronco hacia la izquierda
PERCH=[(1035,1480),(970,1440),(890,1410),(790,1392),(680,1366),(590,1338)]
# 1) ramas gruesas con ramitas
for br in BR_L+BR_R:
    pts=br
    bark(pts,46 if br[0][1]>900 else 34,10,crack=False)
    # ramitas
    sm=smooth(pts,6)
    for t in (0.45,0.7,1.0):
        i=min(len(sm)-1,int(t*(len(sm)-1))); p=sm[i]
        base=math.degrees(math.atan2(sm[-1][1]-sm[0][1],sm[-1][0]-sm[0][0]))
        for da in (-34,30):
            q,w=ramita(p,base+da+random.uniform(-8,8),random.uniform(55,90),9)
            bark([q[0],q[1],q[2]],10,5,crack=False)
            ENDS.append(q[2])
    ENDS.append(pts[-1])
bark(TRUNK,150,36)
ENDS+= [(998,150),(1000,230)]
# rama baja del ave (pelada)
bark(PERCH,36,9,crack=False)
# 2) racimos
def racimo(cx,cy,r,seed):
    rr=random.Random(seed); balls=[]
    n=int(r/12)+3
    for _ in range(n):
        a=rr.uniform(0,6.283); d=rr.uniform(0,r*.85)
        balls.append((cx+math.cos(a)*d,cy+math.sin(a)*d*.85,rr.uniform(r*.3,r*.46)))
    balls.sort(key=lambda b:b[1])
    for x,y,rad in balls:
        circ(x,y,rad,YEL); circ(x,y,rad,"url(#dK)")
        circ(x-rad*.16,y-rad*.2,rad*.93,YEL)
        A(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
    nflor = 1 if r < 42 else 2
    for k in range(nflor):
        ang = 90 + rr.uniform(-55, 55) if k == 0 else rr.uniform(-40, 40) + (-1 if rr.random() < 0.5 else 1) * 110
        flor(cx + rr.uniform(-r * 0.25, r * 0.25), cy + r * 0.35 + rr.uniform(-4, 8), ang, rr.uniform(0.72, 0.95))
    return balls
def flor(x,y,ang,s):
    A(f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)})">'
      f'<path d="M0,0 C-3,-14 -9,-30 -24,-50 Q-30,-60 -18,-63 Q-9,-67 -3,-61 Q3,-69 11,-62 Q22,-64 24,-54 Q26,-50 22,-47 C10,-28 4,-14 0,0 Z" fill="{YEL}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
      f'<path d="M-3,-22 L-9,-48 M2,-22 L1,-52 M6,-22 L12,-46" stroke="{RED}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
      f'<circle cx="0" cy="2" r="3.6" fill="{INK}"/></g>')
random.seed(99)
RB=[]
# racimos de la copa ordenados de arriba hacia abajo
cl=sorted(ENDS,key=lambda p:p[1])
for i,(x,y) in enumerate(cl):
    RB+=racimo(x,y-10,random.uniform(46,62),i+100)
# racimos de relleno a lo largo de la copa (piramidal)
for y in range(220,760,95):
    half=(y-120)*0.33
    for sx in (-1,1):
        cx=1005+sx*random.uniform(half*.4,half*.95)
        if cx<1150: RB+=racimo(cx,y+random.uniform(-20,20),random.uniform(34,48),y+sx)
RB+=racimo(1000,130,44,3)
RB+=racimo(996,200,46,4)
# flores en trompeta en los bordes de la copa
random.seed(5)
cand=sorted([b for b in RB if 200<b[1]<980],key=lambda b:-b[1])
placed=[]
for x,y,rad in cand:
    if all(math.hypot(x-px,y-py)>95 for px,py in placed) and len(placed)<22 and x>700:
        placed.append((x,y)); flor(x,y+rad*0.55,random.uniform(155,205),random.uniform(0.95,1.2))
tree_end=len(o)
# ---------------- titiribí (macho) ----------------
OX,OY,S=745,1374,1.5
def ave():
    A(f'<g transform="translate({OX} {OY}) scale({S})">')
    # cola de largo medio que cae recta bajo la rama (negro cálido, sin rojo)
    path("M68,-70 L124,-62 C128,-22 136,18 138,36 Q138,43 131,43 L108,42 Q102,42 102,35 C96,8 80,-20 68,-70 Z",INK)
    # patas negras agarrando la rama
    A(f'<path d="M20,-52 L14,-6 M52,-46 L52,-6" stroke="{INK}" stroke-width="8" stroke-linecap="round" fill="none"/>')
    A(f'<path d="M14,-6 L-8,-3 Q-18,0 -17,10 M14,-6 L24,2 M52,-6 L30,-2 Q20,2 22,12 M52,-6 L62,3" stroke="{INK}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    # silueta roja: cabeza redonda y algo grande sobre cuerpo erguido y compacto
    circ(-30,-250,72,RED)
    A(f'<ellipse cx="22" cy="-138" rx="84" ry="124" transform="rotate(-28 22 -138)" fill="{RED}"/>')
    # cresta corta (tres púas hacia atrás)
    path("M-58,-314 Q-56,-338 -44,-326 Q-38,-348 -28,-328 Q-16,-342 -6,-316 Z",RED)
    A('<g clip-path="url(#silueta)">')
    # dorso negro desde la nuca
    path("M8,-330 C90,-306 176,-200 152,-60 L90,-6 C80,-60 68,-118 56,-168 C46,-212 30,-290 8,-330 Z",INK)
    # antifaz: franja del pico, por el ojo, hasta la nuca; la garganta queda roja
    path("M-108,-273 C-70,-282 -20,-282 30,-277 L30,-232 C-20,-236 -70,-237 -108,-241 Z",INK)
    A('</g>')
    # ala plegada con borde definido y tres primarias insinuadas
    path("M6,-268 C80,-262 140,-190 142,-90 L140,-18 L128,-34 L121,-8 L109,-33 L100,-5 L90,-34 C72,-84 42,-150 22,-222 L8,-250 Z",INK)
    A(f'<path d="M90,-34 C72,-84 42,-150 22,-222" stroke="{BLUE}" stroke-width="3.6" fill="none" stroke-linecap="round"/>')
    for d in ("M52,-190 C74,-150 92,-96 104,-40","M70,-224 C106,-186 128,-130 130,-60","M60,-150 C76,-122 86,-86 92,-52"):
        A(f'<path d="{d}" stroke="{BLUE}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # pico corto y fino, algo ancho en la base
    path("M-98,-274 L-125,-258 L-98,-243 Z",INK)
    # ojo casi negro, con un brillo crema minimo para que se lea sobre el antifaz
    circ(-46,-259,7,"#1A1412")
    circ(-48.2,-261.4,2.1,CREAM)
    A('</g>')
o_ave=len(o)
ave()
# ---------------- ensamblado ----------------
body="\n".join(o)
def svg(vb,w,h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">\n'
            '<!-- Postal titiribí pechirrojo (Pyrocephalus rubinus) · frente · Nativo MDE · CC0 · dibujo propio en código, tintas planas: rojo #FA4134, cobalto #2F5F96, amarillo #F4C542, negro cálido #2B1E1F, papel #F4EEDD -->\n'
            f'{body}\n</svg>')
d="/workspace/nativo-mde/titiribi/vector/"
open(d+"titiribi-frente.svg","w").write(svg("0 0 1200 1800",1200,1800))
open(d+"titiribi-frente-sangrado.svg","w").write(svg("-36 -36 1272 1872",1272,1872))
print("ok",len(body))
