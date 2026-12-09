import cairosvg
from PIL import Image, ImageDraw
D="/workspace/nativo-mde/titiribi/vector-fiel/"
cairosvg.svg2png(url=D+"titiribi-frente-fiel.svg",write_to=D+"titiribi-frente-fiel-1200x1800.png",output_width=1200,output_height=1800)
cairosvg.svg2png(url=D+"titiribi-frente-fiel-sangrado.svg",write_to=D+"titiribi-frente-fiel-imprenta.png",output_width=1669,output_height=2457)
im=Image.open(D+"titiribi-frente-fiel-imprenta.png").convert("RGB"); im.save(D+"titiribi-frente-fiel-imprenta.png",dpi=(400,400))
a=Image.open("/workspace/nativo-mde/titiribi/rutas/v3/variante-A-guayacan-percha.png").convert("RGB").resize((600,800))
b=Image.open(D+"titiribi-frente-fiel-1200x1800.png").convert("RGB").resize((533,800))
c=Image.new("RGB",(1163,830),"white"); c.paste(a,(10,25)); c.paste(b,(620,25))
d=ImageDraw.Draw(c); d.text((10,6),"boceto elegido (v3-A, 3:4)",fill=(0,0,0)); d.text((620,6),"vectorizado fiel (2:3, recorte lateral)",fill=(0,0,0))
c.save(D+"comparacion.png")
Image.open(D+"titiribi-frente-fiel-1200x1800.png").crop((420,820,1080,1560)).save("/tmp/fb3.png")
