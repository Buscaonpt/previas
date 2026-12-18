"""Tira as capturas da previa (telemovel e computador) sem o aviso, para o e-mail.
Uso: python3 sistema/ferramentas/capturas.py <index.html absoluto> <pasta de saida>
Precisa de playwright e de um Chrome (executable_path abaixo)."""
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
src, outdir = sys.argv[1:3]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto("file://" + src + "?captura"); pg.wait_for_timeout(800)
    pg.screenshot(path=outdir + "/telemovel.png")
    pg2 = b.new_page(viewport={"width": 1280, "height": 800})
    pg2.goto("file://" + src + "?captura"); pg2.wait_for_timeout(800)
    pg2.screenshot(path=outdir + "/computador.png")
    b.close()
for nome, w in (("telemovel", 600), ("computador", 1120)):
    im = Image.open(f"{outdir}/{nome}.png").convert("RGB")
    im.resize((w, int(im.height * w / im.width))).save(f"{outdir}/email-{nome}.jpg", quality=82)
print("ok")
