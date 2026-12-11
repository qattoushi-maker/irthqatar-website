# Richer page titles (Arabic + English) set by the site when it loads, for Google. Run from the site folder.
JS = "assets/index-CWv_POVE.js"
OLD = 'document.title=l==="ar"?"إرث للإعلام | IRTH MEDIA":"IRTH MEDIA | إرث للإعلام"'
NEW = ('document.title=l==="ar"?"إرث للإعلام | Irth Media — إنتاج إعلامي في قطر | Media Production Qatar"'
       ':"Irth Media | إرث للإعلام — Media Production Company in Qatar"')
js = open(JS, encoding="utf-8").read()
assert OLD in js, "title code not found"
open(JS, "w", encoding="utf-8").write(js.replace(OLD, NEW, 1))
print("titles updated")
