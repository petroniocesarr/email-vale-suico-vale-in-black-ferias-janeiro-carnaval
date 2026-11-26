# Gera as imagens compostas do e-mail Vale in Black Férias de Janeiro e Carnaval (HTML -> PNG via Chrome headless -> JPG)
import subprocess, pathlib, sys
from PIL import Image
J = pathlib.Path(__file__).resolve().parents[2]
SRC = J/'00_RESOURCES'/'src'; OUT = J/'assets'; TMP = J/'00_RESOURCES'/'compose'
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
u = lambda p: (SRC/p).as_uri()
BASE = f"""<style>@font-face{{font-family:RHD;src:url('{u('red-hat-display.woff2')}') format('woff2');font-weight:300 900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:#090909;overflow:hidden}}
body{{font-family:RHD,Arial,sans-serif;color:#fcf8f0;position:relative}}
.gold{{background:linear-gradient(180deg,#ffe8a6 0%,#f2c65c 45%,#ab8439 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}</style>"""

def render(name, w, h, body, crop=None):
    html = TMP/f'{name}.html'
    html.write_text(f'<!doctype html><meta charset="utf-8">{BASE}<body style="width:{w}px;height:{h}px">{body}</body>', encoding='utf-8')
    png = TMP/f'{name}.png'
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
        '--allow-file-access-from-files',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',html.as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(OUT/f'{name}.jpg', quality=84, optimize=True, progressive=True)
    print(name, (OUT/f'{name}.jpg').stat().st_size//1024, 'KB')

# 1) HERO 1200x1500 — menino na boia + logo oval + "Ofertas que só vai ver agora / Verão 2027 até 30% OFF"
render('01-hero-verao-2027', 1200, 1110, f"""
<div style="position:absolute;inset:0;background:url('{u('hero-menino-boia.webp')}') center 22%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,9,9,.55) 0%,rgba(9,9,9,0) 24%,rgba(9,9,9,0) 58%,rgba(9,9,9,.82) 76%,#090909 97%)"></div>
<img src="{u('logo-vale-in-black-oval.webp')}" style="position:absolute;left:50%;top:6px;width:520px;transform:translateX(-50%);filter:drop-shadow(0 8px 20px rgba(0,0,0,.55))">
<div style="position:absolute;left:0;right:0;top:820px;text-align:center;text-shadow:0 3px 16px rgba(0,0,0,.6)">
  <div style="font-size:62px;font-weight:800;line-height:1.05">Ofertas que só vai ver agora</div>
  <div style="font-size:72px;font-weight:900;line-height:1;margin-top:22px">Verão 2027 <span style="font-size:48px;font-weight:700">até</span>
    <span class="gold" style="font-size:150px;letter-spacing:-3px;text-shadow:none;filter:drop-shadow(0 4px 14px rgba(0,0,0,.7))">30% OFF</span></div>
</div>""")

# 2) CARDS 560x880 — foto + painel preto com período, desconto, 10X e aviso
def card(name, img, pos, titulo, desc):
    render(name, 560, 880, f"""
<div style="position:absolute;left:0;top:0;width:560px;height:520px;background:url('{u(img)}') {pos}/cover no-repeat"></div>
<div style="position:absolute;left:0;top:380px;width:560px;height:140px;background:linear-gradient(180deg,rgba(9,9,9,0),#090909)"></div>
<div style="position:absolute;left:0;right:0;top:520px;bottom:0;border-top:3px solid #f2c65c;background:#090909;text-align:center;padding-top:26px">
  <div style="font-size:42px;font-weight:900;line-height:1.05">{titulo}</div>
  <div style="margin-top:14px;line-height:1"><span style="font-size:34px;font-weight:700;color:#e4ddd0">Até </span><span class="gold" style="font-size:104px;font-weight:900;letter-spacing:-2px">{desc}</span><span class="gold" style="font-size:52px;font-weight:900"> OFF</span></div>
  <div style="font-size:38px;font-weight:800;margin-top:10px;color:#fcf8f0">em 10 X</div>
  <div style="font-size:24px;font-weight:500;margin-top:10px;color:#c3bdb2;line-height:1.3">Consulte períodos<br>e mínimo de diárias.</div>
</div>""")

card('02-card-ferias-janeiro-2027', 'jan-aerea.webp', 'center 62%', 'Férias de Janeiro 2027', '27%')
card('03-card-fevereiro-2027', 'fev-garota-tirolesa.webp', 'center 42%', 'Fevereiro 2027', '30%')
