# Adds Instagram and TikTok links (@irthqatar) to the site footer. Run from the site folder.
JS = "assets/index-CWv_POVE.js"
OLD = 'g.jsx("p",{className:"footer-copy",children:i("footerRights")})'
IG = ('g.jsx("a",{href:"https://www.instagram.com/irthqatar/",target:"_blank",rel:"noopener noreferrer",'
      'className:"footer-social-link","aria-label":"Instagram @irthqatar",children:'
      'g.jsxs("svg",{viewBox:"0 0 24 24",width:22,height:22,fill:"none",stroke:"currentColor",strokeWidth:1.7,"aria-hidden":!0,children:['
      'g.jsx("rect",{x:"3",y:"3",width:"18",height:"18",rx:"5"}),'
      'g.jsx("circle",{cx:"12",cy:"12",r:"4"}),'
      'g.jsx("circle",{cx:"17.4",cy:"6.6",r:"1.1",fill:"currentColor",stroke:"none"})]})})')
TT = ('g.jsx("a",{href:"https://www.tiktok.com/@irthqatar",target:"_blank",rel:"noopener noreferrer",'
      'className:"footer-social-link","aria-label":"TikTok @irthqatar",children:'
      'g.jsx("svg",{viewBox:"0 0 24 24",width:21,height:21,fill:"currentColor","aria-hidden":!0,children:'
      'g.jsx("path",{d:"M16.6 2h-3.3v13.2a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9a6.3 6.3 0 1 0 5.3 6.2V8.4a7.6 7.6 0 0 0 4.4 1.4V6.5a4.4 4.4 0 0 1-4.4-4.5z"})})})')
NEW = ('g.jsxs("div",{className:"footer-end",children:[g.jsxs("div",{className:"footer-social",children:['
       + IG + ',' + TT + ',g.jsx("span",{className:"footer-handle",dir:"ltr",children:"@irthqatar"})]}),' + OLD + ']})')
js = open(JS, encoding="utf-8").read()
assert OLD in js, "footer code not found"
open(JS, "w", encoding="utf-8").write(js.replace(OLD, NEW, 1))
print("social links added")
