# Rewrites the "ERTH MEDIA" lettering in splash-brand.png as "IRTH MEDIA",
# reusing the logo's own letters (the I is taken from MEDIA). Run from the site folder.
from PIL import Image
im = Image.open("splash-brand.png").convert("RGBA")
Y0, Y1 = 724, 804
band = im.crop((0, Y0, im.width, Y1))
def g(x0, x1):
    return band.crop((x0, 0, x1 + 1, Y1 - Y0))
I, RT, H, MEDIA = g(734, 749), g(309, 430), g(437, 493), g(522, 825)
parts = [(I, 9), (RT, 7), (H, 29), (MEDIA, 0)]
total = sum(p.width + gap for p, gap in parts)
# clear old lettering (keep the Arabic swash on the far left) and two stray marks
clear = Image.new("RGBA", (860 - 200, Y1 - Y0), (0, 0, 0, 0))
im.paste(clear, (200, Y0))
for (y0, y1) in [(705, 724), (805, 822)]:
    im.paste(Image.new("RGBA", (535 - 505, y1 - y0), (0, 0, 0, 0)), (505, y0))
x = im.width // 2 - total // 2
for p, gap in parts:
    im.alpha_composite(p, (x, Y0))
    x += p.width + gap
im.save("splash-brand.png")
