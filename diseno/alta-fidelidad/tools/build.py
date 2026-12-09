"""Ensambla index.html a partir de template.html + esquema del mapa + contenido.
Uso: python3 tools/build.py   (desde la carpeta del proyecto)"""
import json, html, pathlib
import build_map as bm
from content import ESPECIES, PROXIMA

root = pathlib.Path(__file__).resolve().parent.parent
tpl = (root / "tools" / "template.html").read_text(encoding="utf-8")
esc = html.escape

def card(key, e):
    if e["img"]:
        plate = (f'<span class="gcard__plate"><img src="{e["img"]}" width="900" height="1350" loading="lazy" decoding="async" alt="{esc(e["alt"])}">'
                 f'<span class="estado estado--{e["estado"]}">{e["estado_txt"]}</span></span>')
    else:
        plate = (f'<span class="gcard__plate gcard__plate--prep" role="img" aria-label="{esc(e["alt"])}">'
                 f'<svg viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><pattern id="gh" patternUnits="userSpaceOnUse" width="10" height="10" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="10" stroke="#8A5A00" stroke-width="1.5" opacity=".28"/></pattern></defs><rect width="200" height="300" fill="url(#gh)"/></svg>'
                 f'<span class="gcard__ph"><svg class="ic ic--lg" aria-hidden="true"><use href="#i-pencil"/></svg><b>Ilustración en preparación</b></span>'
                 f'<span class="estado estado--{e["estado"]}">{e["estado_txt"]}</span></span>')
    return (f'<li class="gcard" data-estado="{e["estado"]}">'
            f'<button type="button" class="gcard__btn" data-especie="{key}" aria-label="Ver ficha: {esc(e["nombre"])}">{plate}'
            f'<span class="gcard__body"><span class="gcard__nombre">{esc(e["nombre"])}</span>'
            f'<span class="cientifico">{esc(e["cientifico"])}</span>'
            f'<span class="gcard__meta"><span>Pieza {esc(e["pieza"])}</span><span>{esc(e["producto"])}</span></span>'
            f'<span class="gcard__ver">Ver ficha <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span></span></button></li>')

cards = [card(k, e) for k, e in ESPECIES.items()]
cards.append(
    '<li class="gcard gcard--prox" data-estado="proxima"><button type="button" class="gcard__btn" data-especie="proxima" aria-label="Ver detalle: próxima especie">'
    '<span class="gcard__plate gcard__plate--prox"><span class="gcard__ph"><svg class="ic ic--lg" aria-hidden="true"><use href="#i-plus"/></svg><b>Espacio reservado</b></span>'
    '<span class="estado estado--proxima">Por activar</span></span>'
    '<span class="gcard__body"><span class="gcard__nombre">Próxima especie</span><span class="cientifico">Aún no activada</span>'
    '<span class="gcard__meta"><span>Pieza N.º [—]</span><span>Postal 10 × 15 cm</span></span>'
    '<span class="gcard__ver">Ver detalle <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span></span></button></li>')

d_svg, (dw, dh, dth) = bm.svg("d")
m_svg, (mw, mh, mth) = bm.svg("m")

datos = {k: e for k, e in ESPECIES.items()}
datos["proxima"] = {"nombre": "Próxima especie", "cientifico": "Aún no activada", "estado": "proxima", "estado_txt": "Por activar",
                    "pieza": "N.º [—]", "producto": "Postal 10 × 15 cm (prevista)", "img": None,
                    "alt": "Espacio reservado para la próxima especie",
                    "ubicacion": "Todavía no hay una especie elegida. Cuando se active, aparecerá aquí y en el mapa, con su ficha completa.",
                    "datos": [], "nota": "Cuando exista, su símbolo tendrá el mismo trato de derechos que los demás: ilustración protegida, ficha con licencia CC BY 4.0 (si la usas, cita a Nativo MDE)."}

out = (tpl.replace("{{MAP_D}}", d_svg).replace("{{MAP_M}}", m_svg)
          .replace("{{GALERIA}}", "\n".join("      " + c for c in cards))
          .replace("{{DATOS_JSON}}", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/"))
          .replace("{{ALT_barranquero}}", esc(ESPECIES["barranquero"]["alt"]))
          .replace("{{ALT_titiribi}}", esc(ESPECIES["titiribi"]["alt"])))
(root / "index.html").write_text(out, encoding="utf-8")
# ángulo de la brújula (norte) por vista, para el CSS
print("desktop", dw, round(dh), "rot", round(dth*57.3,1), "| movil", mw, round(mh), "rot", round(mth*57.3,1))
