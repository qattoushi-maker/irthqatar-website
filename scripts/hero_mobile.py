# Uses a vertical hero video (and its cover image) on phones held upright,
# once videos/hero-mobile.mp4 is in the site. Desktop keeps the original. Run from the site folder.
import os
JS = "assets/index-CWv_POVE.js"
M = '(window.matchMedia&&window.matchMedia("(max-width: 767px) and (orientation: portrait)").matches)'
OLD_VIDEO = ('g.jsx("video",{className:"splash-video",autoPlay:!0,muted:!0,loop:!0,playsInline:!0,preload:"auto",'
             'poster:oe.splashPoster,children:g.jsx("source",{src:oe.splashVideo,type:"video/mp4"})})')
NEW_VIDEO = ('g.jsx("video",{className:"splash-video",autoPlay:!0,muted:!0,loop:!0,playsInline:!0,preload:"auto",'
             'poster:' + M + '?"/videos/hero-mobile.jpg":oe.splashPoster,'
             'src:' + M + '?"/videos/hero-mobile.mp4":oe.splashVideo})')
OLD_IMG = 'className:"splash-image",src:oe.splashPoster'
NEW_IMG = 'className:"splash-image",src:' + M + '?"/videos/hero-mobile.jpg":oe.splashPoster'
if os.path.exists("videos/hero-mobile.mp4"):
    js = open(JS, encoding="utf-8").read()
    assert OLD_VIDEO in js and OLD_IMG in js, "hero code not found"
    js = js.replace(OLD_VIDEO, NEW_VIDEO, 1).replace(OLD_IMG, NEW_IMG, 1)
    open(JS, "w", encoding="utf-8").write(js)
    h = open("index.html", encoding="utf-8").read()
    h = h.replace('<link rel="preload" as="image" href="/videos/posters/hero-bg.jpg" fetchpriority="high" />',
                  '<link rel="preload" as="image" href="/videos/posters/hero-bg.jpg" fetchpriority="high" media="(min-width: 768px), (orientation: landscape)" />\n'
                  '    <link rel="preload" as="image" href="/videos/hero-mobile.jpg" fetchpriority="high" media="(max-width: 767px) and (orientation: portrait)" />')
    open("index.html", "w", encoding="utf-8").write(h)
    print("mobile hero video in place")
else:
    print("videos/hero-mobile.mp4 not uploaded yet; keeping one hero video")
