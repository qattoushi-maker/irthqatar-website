# Turns the uploaded photo for the "Vision" section into profile-images/web/vision-stories-man.jpg
# (2:3 crop, centred, 1024x1536 like the original). Run from the site folder.
import glob, os
from PIL import Image
src = sorted(glob.glob("profile-images/web/ChatGPT*.png"))
if src:
    im = Image.open(src[-1]).convert("RGB")
    h = int(im.width * 1.5)
    if h <= im.height:
        top = (im.height - h) // 2
        im = im.crop((0, top, im.width, top + h))
    else:
        w = int(im.height / 1.5)
        left = (im.width - w) // 2
        im = im.crop((left, 0, left + w, im.height))
    im = im.resize((1024, 1536), Image.LANCZOS)
    im.save("profile-images/web/vision-stories-man.jpg", quality=84, optimize=True, progressive=True)
    for f in src:
        os.remove(f)
    print("vision photo replaced from", src[-1])
