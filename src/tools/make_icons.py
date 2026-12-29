"""Draws the home screen icons of the manual: viewer/icon-512.png, icon-192.png and icon-180.png.
run: python3 src/tools/make_icons.py     needs Pillow. The picture is a plain side view, drawn here, with the year."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
V = pathlib.Path(__file__).resolve().parents[2]/'viewer'; S = 1024; BG = (21, 24, 26); INK = (224, 164, 124); DARK = (30, 34, 36)
im = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(im)
d.rounded_rectangle((150, 470, 874, 640), 36, fill=INK)                                    # body
d.polygon([(250, 470), (318, 318), (742, 318), (790, 470)], fill=INK)                      # cabin
for x0, x1 in ((338, 470), (492, 612), (634, 728)): d.polygon([(x0, 452), (x0+ (24 if x0 == 338 else 0), 348), (x1, 348), (x1 + (22 if x1 == 728 else 0), 452)], fill=BG)   # windows
for x in (312, 712):                                                                       # wheels
    d.ellipse((x-112, 528, x+112, 752), fill=BG); d.ellipse((x-88, 552, x+88, 728), fill=INK); d.ellipse((x-36, 604, x+36, 676), fill=DARK)
f = ImageFont.load_default(size=150); t = '1999'; w = d.textlength(t, font=f); d.text(((S-w)/2, 800), t, font=f, fill=INK)
for n in (512, 192, 180): im.resize((n, n), Image.LANCZOS).save(V/f'icon-{n}.png', optimize=True)
print('icons written')
