# -*- coding: utf-8 -*-
"""Картинка для соцсетей и мессенджеров 1200×630 через Playwright. Запуск: python3 src/og.py"""
import sys, os, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import BRAND, PHONE_DISPLAY
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent; A = ROOT / "assets"
font = lambda f: (A / "fonts" / f).as_uri()
logo = (A / "logo.webp").as_uri()
FONTS = f"""@font-face{{font-family:M;src:url({font('manrope-cyrillic-wght-normal.woff2')});font-weight:200 800}}@font-face{{font-family:M;src:url({font('manrope-latin-wght-normal.woff2')});font-weight:200 800;unicode-range:U+0000-00FF}}"""
PC = (A / "img" / "hero" / "pc-1920.webp").as_uri(); MOB = (A / "img" / "hero" / "mob-800.webp").as_uri()
def banner(w, h, photo, layout):
    """Баннеры без контактов: крупный текст, логотип, фото интерьера."""
    if layout == "wide":   # превью ссылки 1200×630: текст слева, фото справа
        body = f"""<div class="t" style="left:0;top:0;bottom:0;width:600px;padding:64px 56px"><img class="lg" src="{logo}" style="height:58px">
<h1 style="font-size:70px;margin-top:118px">Ремонт квартир в&nbsp;Астане</h1><p style="font-size:30px">от косметического до элитного</p></div>
<div class="ph" style="left:600px;top:0;right:0;bottom:0;background-image:url({photo})"></div>"""
    else:                  # рассылка 1080×1080 и сторис 1080×1920: фото сверху, текст снизу на молочном
        ph = 560 if h == 1080 else 1080
        body = f"""<div class="ph" style="left:0;top:0;right:0;height:{ph}px;background-image:url({photo})"></div>
<div class="t" style="left:0;right:0;top:{ph}px;bottom:0;padding:{56 if h == 1080 else 190}px 72px"><img class="lg" src="{logo}" style="height:{64 if h == 1080 else 84}px">
<h1 style="font-size:{92 if h == 1080 else 120}px;margin-top:{40 if h == 1080 else 90}px">Ремонт квартир в&nbsp;Астане</h1><p style="font-size:{40 if h == 1080 else 52}px">от косметического до элитного</p></div>"""
    return f"""<html><head><style>{FONTS}
body{{margin:0;width:{w}px;height:{h}px;font-family:M;color:#2b2520;position:relative;overflow:hidden;background:#fbf8f3}}
.t{{position:absolute;box-sizing:border-box;background:#fbf8f3}}.lg{{display:block}}
.ph{{position:absolute;background-size:cover;background-position:center}}
h1{{margin:0;font-weight:800;line-height:1.02;letter-spacing:-.03em}}p{{margin:22px 0 0;font-weight:500;color:#6b5a4a}}
</style></head><body>{body}</body></html>"""
JOBS = [(A / "og.png", 1200, 630, PC, "wide"),
        (ROOT / "banners" / "vip-remont-kvadrat-1080x1080.png", 1080, 1080, PC, "tall"),
        (ROOT / "banners" / "vip-remont-storis-1080x1920.png", 1080, 1920, MOB, "tall")]
with sync_playwright() as p:
    b = p.chromium.launch()
    for out, w, h, photo, lay in JOBS:
        out.parent.mkdir(exist_ok=True); pg = b.new_page(viewport={"width": w, "height": h})
        fd, tmp = tempfile.mkstemp(suffix=".html"); os.write(fd, banner(w, h, photo, lay).encode()); os.close(fd)
        pg.goto(Path(tmp).as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
        pg.screenshot(path=str(out)); os.unlink(tmp); pg.close()
    b.close()
print("баннеры готовы")
