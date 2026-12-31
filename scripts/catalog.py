#!/usr/bin/env python3
"""Bangun catalog/catalog.json + catalog.md + showcase/proof-grid.jpg dari kit.packs."""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT,'catalog'),exist_ok=True)
os.makedirs(os.path.join(ROOT,'showcase'),exist_ok=True)
json.dump(PACKS,open(os.path.join(ROOT,'catalog','catalog.json'),'w'),indent=2,ensure_ascii=False)
lines=['# Catalog — 66 pack','']
fam=None
for p in PACKS:
    if p['family']!=fam: fam=p['family']; lines+=['',f'## {fam}','']
    lines.append(f"- **{p['title']}** (`styles/{p['slug']}`) — {p['desc']}")
open(os.path.join(ROOT,'catalog','catalog.md'),'w').write('\n'.join(lines)+'\n')
cols,tw,th=6,320,180
rows=(len(PACKS)+cols-1)//cols
grid=Image.new('RGB',(cols*tw,rows*th),(255,255,255))
for i,p in enumerate(PACKS):
    im=Image.open(os.path.join(ROOT,'styles',p['slug'],'proof.png')).resize((tw,th))
    grid.paste(im,((i%cols)*tw,(i//cols)*th))
grid.save(os.path.join(ROOT,'showcase','proof-grid.jpg'),quality=85)
print('catalog OK',len(PACKS),'packs; proof-grid',grid.size)
