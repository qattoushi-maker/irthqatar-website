"""Google search result fixes. Run from the site folder, after seo_title.py.
1) Logo in Google results: Google needs a square icon whose size is a multiple of 48px
   (the site only had a 64px one) plus /favicon.ico. Builds them from logo-mark.png.
2) Shorter Arabic-only page title, so Google shows it whole and in the right order
   (mixed Arabic/English titles get cut and jumbled)."""
from PIL import Image

# 1) Icons: gold mark on the site's maroon, rounded square
mark = Image.open("logo-mark.png").convert("RGBA")


def icon(size):
    base = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    bg = Image.new("RGBA", (size, size), (74, 10, 22, 255))
    mask = Image.new("L", (size * 4, size * 4), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size * 4 - 1, size * 4 - 1), radius=size * 4 // 5, fill=255)
    base.paste(bg, (0, 0), mask.resize((size, size), Image.LANCZOS))
    m = round(size * 0.78)
    base.alpha_composite(mark.resize((m, m), Image.LANCZOS), ((size - m) // 2, (size - m) // 2))
    return base


for s in (48, 96, 144, 192):
    icon(s).save(f"favicon-{s}.png")
icon(256).save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

html = open("index.html", encoding="utf-8").read()
old_icon = '<link rel="icon" type="image/png" sizes="64x64" href="/logo-mark-64.png" />'
assert old_icon in html, "icon tag not found"
new_icon = ('<link rel="icon" href="/favicon.ico" sizes="48x48" />\n'
            '    <link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png" />\n'
            '    <link rel="icon" type="image/png" sizes="144x144" href="/favicon-144.png" />\n'
            '    <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png" />')
html = html.replace(old_icon, new_icon)

# 2) Titles
AR = "إرث للإعلام | إنتاج إعلامي في قطر"
EN = "Irth Media | Media Production in Qatar"
old_title = "<title>إرث للإعلام | Irth Media — إنتاج إعلامي في قطر | Media Production Qatar</title>"
assert old_title in html, "page title not found"
html = html.replace(old_title, f"<title>{AR}</title>")
open("index.html", "w", encoding="utf-8").write(html)

JS = "assets/index-CWv_POVE.js"
js = open(JS, encoding="utf-8").read()
old_js = ('document.title=l==="ar"?"إرث للإعلام | Irth Media — إنتاج إعلامي في قطر | Media Production Qatar"'
          ':"Irth Media | إرث للإعلام — Media Production Company in Qatar"')
assert old_js in js, "title code not found"
js = js.replace(old_js, f'document.title=l==="ar"?"{AR}":"{EN}"', 1)
open(JS, "w", encoding="utf-8").write(js)
print("google search fixes applied")
