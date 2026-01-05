
#!/usr/bin/env python3
"""
Vytvoří PNG QR kódy pro stránky ve složce lov-slov.
Použití: python make_qr.py https://example.com/lov-slov
"""
import sys
import os

BASE = None
if len(sys.argv) >= 2:
    BASE = sys.argv[1].rstrip('/')
else:
    print('Použití: python make_qr.py https://example.com/lov-slov')
    sys.exit(1)

pages = [
    ('Start (index)','index.html'),
    ('Stanoviště 1','stanoviste1.html'),
    ('Stanoviště 2','stanoviste2.html'),
    ('Stanoviště 3','stanoviste3.html'),
    ('Stanoviště 4','stanoviste4.html'),
    ('Tajenka','tajenka.html'),
]

outdir = os.path.join('qr')
os.makedirs(outdir, exist_ok=True)

# Pokus o knihovnu qrcode, jinak fallback s textem
try:
    import qrcode
    from PIL import Image, ImageDraw, ImageFont
    font = None
    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 16)
    except:
        font = None
    for title,pg in pages:
        url = f"{BASE}/{pg}"
        img = qrcode.make(url)
        img = img.convert('RGB')
        # Přidej bílý pruh dole s URL
        w,h = img.size
        band_h = 50
        out = Image.new('RGB', (w, h+band_h), 'white')
        out.paste(img, (0,0))
        draw = ImageDraw.Draw(out)
        text = url
        if font:
            draw.text((10,h+10), text, fill=(0,0,0), font=font)
        else:
            draw.text((10,h+10), text, fill=(0,0,0))
        out.save(os.path.join(outdir, f"{pg.replace('.html','')}.png"))
    print('QR kódy vygenerovány do složky qr/.')
except Exception as e:
    from PIL import Image, ImageDraw
    print('Varování: Knihovna qrcode není dostupná, vytvořím placeholdery s URL textem. Chcete-li skutečné QR, nainstalujte balíček `qrcode` a znovu spusťte skript.')
    for title,pg in pages:
        url = f"{BASE}/{pg}"
        img = Image.new('RGB', (600, 300), 'white')
        d = ImageDraw.Draw(img)
        d.rectangle((10,10,290,290), outline=(0,0,0), width=4)
        d.text((310, 40), title, fill=(0,0,0))
        d.text((310, 100), 'URL:', fill=(0,0,0))
        d.text((310, 130), url, fill=(0,0,0))
        img.save(os.path.join(outdir, f"{pg.replace('.html','')}.png"))
