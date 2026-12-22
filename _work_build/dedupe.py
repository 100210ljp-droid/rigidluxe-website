"""Consolidate intentional duplicate planning records before final path checking."""
from pathlib import Path
f=Path(__file__).with_name('planning.py')
s=f.read_text(encoding='utf-8')
s=s[:s.index('from links import LINKS')]
s+='''
# Preserve a single primary page for each generic intent. The final four slugs are the primary versions.
MASTER = {'/inserts/':'/inserts/', '/surface-finishes/':'/surface-finishes/','/importing-rigid-boxes/':'/importing-rigid-boxes/', '/export-packaging-and-shipping/':'/export-packaging-and-shipping/'}
DEDUCT=[]
DEDUP=[]
for old in PAGES:
    primary = (old['fam']=='RESOURCE_HUB' if old['slug']=='/inserts/' else old['fam'] not in ('PRODUCT','BUYING')) if old['slug'] in ('/inserts/','/surface-finishes/','/export-packaging-and-shipping/') else old['fam'] in ('BUYING','RESOURCE_HUB')
    if old['slug'] in MASTER and not primary:
        DEDUP.append(old); continue
    DEDUCT.append(old)
PAGES=DEDUCT
# One article path addresses how-to-vs-what-is. Remove duplicated purpose, retain page only if later uniquely scoped.
# Unscoped placeholders stay in the research register, not as thin live-page recommendations.
PAGES=[p for p in PAGES if p['slug'] not in ('/templates/packaging-brief/','/templates/artwork-release/')]
IDS={p['slug'] for p in PAGES}
from links import LINKS
for p in PAGES:
    p['links'] = {'context':[t for t,a in LINKS.get(p['slug'],[]) if t in IDS and t!=p['slug']],
                  'anchors':{t:a for t,a in LINKS.get(p['slug'],[])}, 'links_to':[], 'breadcrumb':[]}
    p['links']['toc']=['/rigid-boxes/#request-a-custom-rigid-box-quote'] if p['slug']=='/' else [p['slug'][:-1]+'#'+__import__('re').sub('[^a-z0-9]+','-',h.lower()).strip('-') for h in p['hs']]
    if p['slug']=='/': p['links']['breadcrumb']=[]
    elif p['slug'].startswith(('/guides/','/two-piece-','/magnetic-','/drawer-','/book-style-','/collapsible-','/shoulder-neck-','/hinged-lid-','/jewelry-rigid-','/cosmetic-rigid-','/perfume-rigid-','/apparel-rigid-','/luxury-gift-boxes/')): p['links']['breadcrumb']=['/','/rigid-boxes/']
    elif p['slug'].startswith(('/paper-and-board/','/wrap-papers/','/surface-finishes/','/hot-foil-','/embossing-','/matte-gloss-','/spot-uv-','/export-documentation-guides/')): p['links']['breadcrumb']=['/','/materials-and-finishes/']
    elif p['slug'] in ['/quality-control/','/oem-odm-manufacturing/']: p['links']['breadcrumb']=['/','/manufacturing-process/']
    else: p['links']['breadcrumb']=['/']
    for t in p['links']['context']:
        assert t in IDS and t!=p['slug'], (p['slug'],t)
for p in PAGES:
    for t in p['links']['context']: next(x for x in PAGES if x['slug']==t)['links']['links_to'].append(p['slug'])
assert len({p['slug'] for p in PAGES})==len(PAGES)
'''
f.write_text(s,encoding='utf-8')
