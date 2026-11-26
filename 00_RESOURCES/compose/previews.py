# Gera as prévias DESKTOP (700px) e MOBILE (500px, mínimo do Chrome headless) do e-mail
import subprocess, pathlib, sys
from PIL import Image, ImageChops
J=pathlib.Path(__file__).resolve().parents[2]; N=sys.argv[1]
C=r'C:/Program Files/Google/Chrome/Application/chrome.exe'
for tag,w,h in [('DESKTOP',700,5600),('MOBILE',500,8000)]:
    out=J/f'{N}_{tag}.png'
    subprocess.run([C,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--virtual-time-budget=5000',f'--screenshot={out}',(J/'index.html').as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    im=Image.open(out).convert('RGB'); bg=Image.new('RGB',im.size,im.getpixel((2,im.size[1]-2)))
    bb=ImageChops.difference(im,bg).getbbox(); im=im.crop((0,0,w,bb[3]+40)); im.save(out); print(tag,im.size)
