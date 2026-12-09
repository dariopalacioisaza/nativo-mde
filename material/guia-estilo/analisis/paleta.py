import numpy as np
from PIL import Image
S=1.125
def hexc(a): return '#%02X%02X%02X'%tuple(int(round(x)) for x in a)
def kmeans(px,k=8,it=15,seed=0):
    rng=np.random.default_rng(seed); c=px[rng.choice(len(px),k,replace=False)].astype(float)
    for _ in range(it):
        d=((px[:,None,:]-c[None])**2).sum(2); l=d.argmin(1)
        for i in range(k):
            if (l==i).any(): c[i]=px[l==i].mean(0)
    cnt=np.bincount(l,minlength=k); o=np.argsort(-cnt); return c[o],cnt[o]/len(px)
regions={ # coords en la vista de 768x1024 -> escalo x1.125
 1:{'diadema turquesa':(270,66,350,92),'violeta nuca corona':(365,80,402,100),'corona/antifaz negro':(262,100,360,140),'iris':(308,98,325,118),'pecho/cuerpo verde':(290,200,400,330),'ala verde':(400,220,520,330),'ala azul (borde)':(430,320,500,380),'cola azul':(470,500,540,760),'raqueta':(470,830,580,950),'rama':(300,430,520,500),'pico':(170,95,250,125)},
 2:{'diadema turquesa':(255,78,330,96),'violeta nuca corona':(345,88,383,108),'corona/antifaz negro':(255,100,330,135),'iris':(285,100,308,122),'pecho/cuerpo verde':(280,200,380,330),'ala verde':(390,230,500,330),'cola verde':(465,520,500,640),'cola azul (punta)':(520,640,570,770),'raqueta':(535,840,600,950),'rama':(270,400,460,520),'pico':(165,95,245,125)},
 3:{'diadema turquesa':(255,78,330,96),'violeta nuca corona':(345,88,383,108),'corona/antifaz negro':(255,100,330,135),'iris':(285,100,308,122),'pecho/cuerpo verde':(280,230,380,330),'ala verde':(390,230,500,330),'cola verde':(465,520,500,640),'cola azul (punta)':(520,640,570,770),'raqueta':(535,840,600,950),'rama':(270,400,460,520),'pico':(165,95,245,125)},
}
out=[]
for v in (1,2,3):
    im=np.array(Image.open(f'barranquero-v{v}.jpg').convert('RGB'))
    out.append(f'## v{v}')
    m=~((im>235).all(2)); n=m.sum()
    px=im[m].reshape(-1,3).astype(float); sub=px[np.random.default_rng(1).choice(len(px),40000,replace=False)]
    c,f=kmeans(sub,8)
    out.append('Dominantes (k-means, sin fondo): '+', '.join(f'{hexc(a)} {p*100:.0f}%' for a,p in zip(c,f)))
    out.append(f'Cobertura del ave: {n/m.size*100:.1f}% del lienzo; fondo medio {hexc(im[:60,:60].reshape(-1,3).mean(0))}')
    for name,(x0,y0,x1,y1) in regions[v].items():
        r=im[int(y0*S):int(y1*S),int(x0*S):int(x1*S)].reshape(-1,3).astype(float)
        r=r[~(r>235).all(1)]
        if len(r)<20: out.append(f'- {name}: n/a'); continue
        med=np.median(r,0); lum=r.sum(1); dark=r[lum<np.percentile(lum,25)].mean(0); light=r[lum>np.percentile(lum,75)].mean(0)
        out.append(f'- {name}: mediana {hexc(med)} (sombra {hexc(dark)}, luz {hexc(light)})')
open('guia-estilo/analisis/paleta-v1-v3.txt','w').write('\n'.join(out)); print('\n'.join(out))
