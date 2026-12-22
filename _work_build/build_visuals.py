"""Create the image hub HTML page and 22 asset directories."""
from pathlib import Path
import sys
sys.path.insert(0,'_work_build')
from visuals import DIRS,ASSETS
ROOT=Path('Rigid-Box-Project')
# create directories
(ROOT/'08-Images').mkdir(parents=True,exist_ok=True)
for d in DIRS: (ROOT/'08-Images'/d).mkdir(parents=True,exist_ok=True)
# register known image file
hero_path=ROOT/'08-Images'/'21-Original-Files'/'Editorial_commercial_product_p_2026-12-18T23-13-42.png'
for a in ASSETS:
    if a['id']=='H01':
        a['source']='AI concept image generated at concept stage: Editorial_commercial_product_p_2026-12-18T23-13-42.png'
        a['status']='Concept generated · pending structural and legal review before WebP approval'
        a['evidence']='Creative visual only; must be reviewed for box-structure accuracy and not used as factory/ certification proof'

rows=[dict(ID=a['id'],Folder=a['sub'],File=a['stem'],Title=a['title'],Page_use=a['context'],Alt=a['alt'],Type=a['type'],Source=a['source'],Status=a['status'],Size=a['files'],Mobile=a['mobile']) for a in ASSETS]

STYLE='''@font-face{font-family:Inter;src:local("Arial")}*{box-sizing:border-box}html{color:#22272b;background:#f4f3ef;font:15px/1.7 Arial,Helvetica,sans-serif}body{margin:0}.wrap{max-width:1400px;margin:auto;padding:30px}a{color:#2c5861}h1{font-size:34px}h2{margin-top:34px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}.tile{border-top:3px solid #aa956a;padding:10px;background:#fff}.swatch{width:28px;height:28px;border-radius:50%;display:inline-block;vertical-align:middle;margin-right:8px;border:1px solid #b0b0a7}.table-scroll{overflow:auto;max-height:700px;background:#fff;border:1px solid #d9d6ce;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:10px 13px;vertical-align:top;text-align:left;border-bottom:1px solid #e2e1dc}th{position:sticky;top:0;background:#192535;color:white}img{max-width:100%;height:auto;display:block}.tag{font-size:12px;background:#f3ede0;padding:3px 8px}footer{margin:40px 0 18px;border-top:1px solid #cfcfc6;padding-top:15px;color:#555}pre{background:#f3f3ee;padding:16px;overflow:auto;font:13px Consolas,monospace}'''

def esc(x):return str(x).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

tbl='<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+esc(k)+'</th>' for k in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+(esc(v).replace(chr(10),'<br>') if k!='File' else '<a href="21-Original-Files/'+esc(v)+'">'+esc(v)+'</a>' if v.startswith('Editorial') else esc(v))+'</td>' for k,v in r.items())+'</tr>' for r in rows)+'</tbody></table></div>'

hero_preview=f'<figure><img src="21-Original-Files/{hero_path.name}" alt="{esc([a for a in ASSETS if a["id"]=="H01"][0]["alt"])}" style="max-height:420px"><figcaption>Project 04 first concept hero — under review. Do not publish before structure check and client/rights clearance.</figcaption></figure>' if hero_path.exists() else '<p>No generated hero yet.</p>'

body=f'''<h1>Project 04 Visual Design System & Image Asset Plan</h1>
<p>Offline planning artefacts. Generated images are concepts only; factory and customer-evidence photographs must be supplied or commissioned under documented license.</p>
<h2>1. Visual Design System</h2>
<h3>Brand palette</h3>
<div class="grid">
<div class="tile"><span class="swatch" style="background:#f9f6ef"></span><b>Warm Ivory</b><br>#f9f6ef</div>
<div class="tile"><span class="swatch" style="background:#ffffff;border-color:#ccc"></span><b>Soft White</b><br>#ffffff</div>
<div class="tile"><span class="swatch" style="background:#1f2930"></span><b>Charcoal Black</b><br>#1f2930</div>
<div class="tile"><span class="swatch" style="background:#5a6369"></span><b>Deep Grey</b><br>#5a6369</div>
<div class="tile"><span class="swatch" style="background:#d4b87e"></span><b>Champagne Gold</b><br>#d4b87e</div>
<div class="tile"><span class="swatch" style="background:#d8d1c3"></span><b>Neutral Beige</b><br>#d8d1c3</div>
</div>
<h3>Photography style</h3>
<ul>
<li>Warm ivory/sand seamless background; restrained charcoal accents.</li>
<li>Soft directional studio light, gentle shadows, no heavy gradient overlays.</li>
<li>High finish detail (paper grain, foil, deboss) shown with macro or controlled three-quarter angles.</li>
<li>Box structures must be physically plausible: closed lids seated, drawer trays stopped, hinges continuous, magnets paired.</li>
<li>No brand logos, no watermarks, no floating parts, no invented machinery, no factory exterior claims.</li>
</ul>
<h3>Technical</h3>
<p>Hero desktop 1920×900 px (safe left 38-42%). Product main 1200×1200. Detail 1200×900. Manufacturing 1200×800. Mobile hero uses separate art-directed crop (HM01), never a squeezed desktop crop. Delivery format WebP from approved originals, with responsive <code>srcset</code> and lazy loading for below-fold assets.</p>
<h2>2. Asset folders created</h2>
<pre>{chr(10).join(DIRS)}</pre>
<h2>3. First hero concept preview</h2>
{hero_preview}
<h2>4. Full asset register</h2>
<p>145 planned assets. Source column indicates whether an asset is concept, real photo required, vector infographic, or derivative crop.</p>
{tbl}
<h2>5. SEO / GEO image rules applied to register</h2>
<ul>
<li>File names: <code>product-keyword + description + view/use</code> (e.g. <code>magnetic-rigid-box-black-gold-foil.webp</code>).</li>
<li>Alt text describes visible content; one relevant keyword, no duplication across assets.</li>
<li>Every image is linked to planned page usage; no orphan assets.</li>
<li>Technical structure images are labelled as concept illustrations until confirmed with real samples.</li>
<li>Factory photographs are placeholder rows awaiting original supplied images with license.</li>
</ul>
<footer>Project 04 planning package · 2026-12-19 · Generated images are concepts; do not use as evidence of factory identity, certification, or production capability.</footer>'''
html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Project 04 Visual Design System</title><style>{STYLE}</style></head><body><main class="wrap">{body}</main></body></html>'
(ROOT/'08-Images'/'visual-hub.html').write_text(html,encoding='utf-8')
print('created',len(DIRS),'dirs and hub')
