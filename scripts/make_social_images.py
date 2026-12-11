# Builds the link-preview image (og-image.jpg) and the iPhone home-screen icon
# from the site's own artwork. Run from the site folder.
from PIL import Image, ImageFilter
hero = Image.open("videos/posters/hero-bg.jpg").convert("RGB")
w, h = 1200, 630
s = max(w / hero.width, h / hero.height)
hero = hero.resize((round(hero.width * s), round(hero.height * s)), Image.LANCZOS)
x0, y0 = (hero.width - w) // 2, (hero.height - h) // 2
og = hero.crop((x0, y0, x0 + w, y0 + h)).convert("RGBA")
brand = Image.open("splash-brand.png").convert("RGBA")
bh = 470
brand = brand.resize((round(brand.width * bh / brand.height), bh), Image.LANCZOS)
bx, by = 790 - brand.width // 2, (h - bh) // 2
shadow = Image.new("RGBA", og.size, (0, 0, 0, 0))
a = brand.split()[3].point(lambda v: v * 0.55)
shadow.paste((0, 0, 0, 255), (bx, by + 4), a)
og.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)))
og.alpha_composite(brand, (bx, by))
og.convert("RGB").save("og-image.jpg", quality=86, optimize=True, progressive=True)
mark = Image.open("logo-mark.png").convert("RGBA")
icon = Image.new("RGBA", (180, 180), (74, 10, 22, 255))
m = mark.resize((136, 136), Image.LANCZOS)
icon.alpha_composite(m, (22, 22))
icon.convert("RGB").save("apple-touch-icon.png")
