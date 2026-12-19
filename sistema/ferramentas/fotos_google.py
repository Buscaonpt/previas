"""Descarrega as fotografias públicas do perfil Google Maps de um negócio.
Uso (na raiz do repo): python3 sistema/ferramentas/fotos_google.py <place_id> <pasta de saída>
Grava <pasta>/maps-N.jpg (1600 px) e mostra quantas encontrou. Abre-as e escolhe só as do próprio negócio
(fachada, loja, obras, carrinhas, equipa); ignora fotos de outros negócios, mapas e Street View."""
import sys, re, os, subprocess
from playwright.sync_api import sync_playwright
pid, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
urls = []
with sync_playwright() as p:
    b = p.chromium.launch(proxy={"server": os.environ["HTTPS_PROXY"]})
    pg = b.new_context(locale="pt-PT", viewport={"width": 1280, "height": 900},
                       user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36").new_page()
    pg.goto(f"https://www.google.com/maps/place/?q=place_id:{pid}&hl=pt-PT", wait_until="domcontentloaded", timeout=40000)
    pg.wait_for_timeout(2500)
    for t in ["Rejeitar tudo", "Reject all"]:
        bt = pg.get_by_role("button", name=t)
        if bt.count(): bt.first.click(); pg.wait_for_timeout(3000); break
    pg.wait_for_timeout(2500)
    for sel in ['button[aria-label^="Foto de"]', 'button:has-text("Ver fotos")', 'button[jsaction*="heroHeaderImage"]', 'button:has-text("fotos")']:
        el = pg.locator(sel)
        if el.count():
            try: el.first.click(timeout=5000); pg.wait_for_timeout(3500); break
            except Exception: pass
    for _ in range(12):
        for u in re.findall(r'https://lh[0-9]\.googleusercontent\.com/(?:p|gps-cs-s|gps-proxy)/[^"\')\s\\]+', pg.content()):
            u = u.split('=')[0]
            if u not in urls: urls.append(u)
        pg.mouse.move(300, 500); pg.mouse.wheel(0, 1500); pg.wait_for_timeout(800)
    b.close()
for i, u in enumerate(urls):
    subprocess.run(["curl", "-s", "-L", "-m", "30", "-o", f"{out}/maps-{i}.jpg", u + "=w1600"])
print(len(urls), "fotos em", out)
