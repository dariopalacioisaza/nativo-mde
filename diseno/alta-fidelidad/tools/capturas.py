"""Capturas con Chrome headless (Playwright). Uso: python3 tools/capturas.py [desktop|movil|ficha]"""
import sys, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).resolve().parent.parent
url = root.joinpath("index.html").as_uri()
what = sys.argv[1:] or ["desktop", "movil", "ficha"]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True, args=["--no-sandbox"])
    def page(w, h, q="", dpr=2):
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=dpr, reduced_motion="reduce")
        pg = ctx.new_page(); pg.goto(url + q, wait_until="networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500); return pg
    if "desktop" in what:
        page(1440, 900).screenshot(path=str(root / "landing-desktop.png"), full_page=True)
    if "movil" in what:
        page(390, 844).screenshot(path=str(root / "landing-movil.png"), full_page=True)
    if "ficha" in what:
        pg = page(1440, 900, "?ficha=barranquero")
        pg.evaluate("window.scrollTo(0, document.querySelector('.mapa-grid').getBoundingClientRect().top + scrollY - 90)")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(root / "ficha-desktop.png"))
        pg = page(390, 844)
        pg.evaluate("document.getElementById('mapa').scrollIntoView()")
        pg.wait_for_timeout(200)
        pg.locator(".mapa-svg--m .marcador[data-especie=titiribi]").click()
        pg.wait_for_timeout(800)
        pg.screenshot(path=str(root / "ficha-movil.png"))
    b.close()
print("ok")
