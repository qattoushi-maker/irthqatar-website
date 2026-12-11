# Swaps the still photo in the "Why choose us" section for a looping video,
# once videos/why-us.mp4 is in the site. Run from the site folder.
import os
JS = "assets/index-CWv_POVE.js"
OLD = 'g.jsx(nn,{src:oe.whyUs,alt:i("whyUsTitle"),kenBurns:!0})'
NEW = ('g.jsx("video",{className:"media-img",src:"/videos/why-us.mp4",poster:"/videos/why-us.jpg",'
       'autoPlay:!0,muted:!0,loop:!0,playsInline:!0,preload:"auto","aria-label":i("whyUsTitle"),'
       'style:{objectPosition:"center center",transform:"none"},'
       'ref:e=>{if(e){e.muted=!0;e.defaultMuted=!0;var q=e.play&&e.play();q&&q.catch&&q.catch(()=>{})}}})')
if os.path.exists("videos/why-us.mp4"):
    js = open(JS, encoding="utf-8").read()
    assert OLD in js, "why-us image code not found"
    open(JS, "w", encoding="utf-8").write(js.replace(OLD, NEW, 1))
    print("why-us video in place")
else:
    print("videos/why-us.mp4 not uploaded yet; keeping the photo")
