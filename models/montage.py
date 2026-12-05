#!/usr/bin/env python3
"""Kontaktbogen: alle Produktbilder als Uebersicht -> images/_uebersicht.png"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "images")
FONT = ("/home/hermes/.venvs/cad/lib/python3.12/site-packages/matplotlib/mpl-data/"
        "fonts/ttf/DejaVuSans-Bold.ttf")

TITEL = {
    "spiralvase": "Spiralvase", "facettenvase": "Facettenvase",
    "uebertopf": "Übertopf rund", "quadrattopf": "Übertopf eckig",
    "lampenschirm": "Lampenschirm", "teelichthalter": "Teelichthalter",
    "untersetzer": "Untersetzer", "buchstuetze": "Buchstütze",
    "handyhalter": "Handyhalter", "kopfhoererhaken": "Kopfhörerhaken",
    "kabelclip": "Kabelclip", "wandhaken": "Wandhaken",
    "seifenschale": "Seifenschale", "stiftehalter": "Stiftehalter",
    "serviettenhalter": "Serviettenhalter", "keksausstecher": "Keksausstecher",
    "tablett": "Tablett", "fotorahmen": "Fotorahmen",
    "schluesselanhaenger": "Schlüsselanhänger", "steckspiel": "Steckspiel",
    "eierhalter": "Eierhalter", "gewuerzregal": "Gewürzregal",
    "tetris_magnete": "Tetris-Magnete", "magnet_fotorahmen": "Magnet-Fotorahmen",
    "teelicht_stern": "Teelicht-Stern", "strichmaennchen": "Strichmännchen",
}

cols, tile, pad, cap = 7, 300, 14, 26
names = sorted(TITEL)
rows = (len(names) + cols - 1) // cols
W = cols * (tile + pad) + pad
H = rows * (tile + pad + cap) + pad
sheet = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(sheet)
f = ImageFont.truetype(FONT, 17)
for i, n in enumerate(names):
    r, c = divmod(i, cols)
    x = pad + c * (tile + pad)
    y = pad + r * (tile + pad + cap)
    p = os.path.join(IMG, n + ".png")
    if os.path.exists(p):
        im = Image.open(p).convert("RGB")
        im.thumbnail((tile, tile), Image.LANCZOS)
        sheet.paste(im, (x + (tile - im.width) // 2, y + (tile - im.height) // 2))
    d.text((x + 4, y + tile + 3), TITEL[n], font=f, fill=(30, 30, 30))
out = os.path.join(IMG, "_uebersicht.png")
sheet.save(out)
print(out, sheet.size)
