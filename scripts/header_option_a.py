"""Header option A: gold pill "Company profile" button with a download icon,
and a two-sided EN | ع language switch with the current language highlighted.
Runs from inside irthqatar-website/ during the Pages deploy."""
from pathlib import Path

JS = Path("assets/index-CWv_POVE.js")
CSS = Path("assets/index-CY68h3_7.css")

js = JS.read_text(encoding="utf-8")

# Shorter button labels
js = js.replace('navProfile:"تحميل الملف التعريفي"', 'navProfile:"الملف التعريفي"')
js = js.replace('navProfile:"Download profile"', 'navProfile:"Company profile"')

# Download icon in front of the profile label
old_btn = 'onClick:()=>h(!1),children:i("navProfile")})'
icon = ('g.jsx("svg",{className:"pd-icon",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",'
        'strokeWidth:2,strokeLinecap:"round",strokeLinejoin:"round","aria-hidden":"true",children:'
        'g.jsxs("g",{children:[g.jsx("path",{d:"M12 4v11"}),g.jsx("path",{d:"M7 11l5 5 5-5"}),'
        'g.jsx("path",{d:"M5 20h14"})]})})')
new_btn = 'onClick:()=>h(!1),children:[' + icon + ',g.jsx("span",{children:i("navProfile")})]})'
assert js.count(old_btn) == 1, "profile button not found"
js = js.replace(old_btn, new_btn)
js = js.replace('g.jsx("a",{className:"profile-download"', 'g.jsxs("a",{className:"profile-download"', 1)

# Two-sided language switch: EN | ع, current one highlighted
old_lang = 'whileTap:{scale:.92},whileHover:{scale:1.04},children:i("langSwitch")})'
new_lang = ('whileTap:{scale:.96},dir:"ltr",children:[g.jsx("span",{className:o==="en"?"is-on":void 0,children:"EN"}),'
            'g.jsx("span",{className:o==="ar"?"is-on":void 0,children:"ع"})]})')
assert js.count(old_lang) == 1, "language button not found"
js = js.replace(old_lang, new_lang)
js = js.replace('g.jsx(fe.button,{type:"button",className:"lang-toggle"', 'g.jsxs(fe.button,{type:"button",className:"lang-toggle"', 1)

JS.write_text(js, encoding="utf-8")

css = """
/* Header option A */
.header-actions{gap:.6rem}
.profile-download{gap:.5rem;min-height:2.6rem;padding:.5rem 1.15rem;border:0;border-radius:999px;background:var(--gold);color:var(--ink);font-weight:600;letter-spacing:.01em;box-shadow:0 6px 18px rgba(0,0,0,.18)}
.profile-download:hover{background:var(--gold-bright);color:var(--ink)}
.profile-download .pd-icon{width:1rem;height:1rem;flex:none}
.lang-toggle{display:inline-flex;align-items:center;gap:0;min-width:0;min-height:2.6rem;padding:3px;border:1px solid rgba(197,160,89,.6);border-radius:999px;background:transparent;letter-spacing:0}
.lang-toggle:hover{background:rgba(197,160,89,.12);color:var(--pearl);border-color:var(--gold)}
.lang-toggle span{display:grid;place-items:center;min-width:2.3rem;height:calc(2.6rem - 8px);padding:0 .7rem;border-radius:999px;font-size:.8rem;font-weight:600;color:rgba(247,243,238,.72);font-family:var(--font-en-display);transition:background .25s var(--ease),color .25s var(--ease)}
.lang-toggle span:last-child{font-family:var(--font-ar-body);font-size:.95rem}
.lang-toggle span.is-on{background:var(--pearl);color:var(--navy)}
@media(max-width:640px){.profile-download{max-width:none;white-space:nowrap;font-size:.75rem;padding:.45rem .8rem;gap:.35rem;min-height:2.4rem}.lang-toggle{min-height:2.4rem}.lang-toggle span{min-width:2rem;height:calc(2.4rem - 8px);padding:0 .5rem}}
@media(max-width:380px){.profile-download span{display:none}.profile-download{padding:.45rem .7rem}}
"""
with CSS.open("a", encoding="utf-8") as f:
    f.write(css)

print("header option A applied")
