#!/usr/bin/env python3
"""Validasi struktur repo: pack lengkap, proof frame nyata, showcase ada."""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors=[]
if len(PACKS)!=66: errors.append(f'pack count {len(PACKS)} != 66')
for p in PACKS:
    base=os.path.join(ROOT,'styles',p['slug'])
    for f in ['README.md','SKILL.md','pack.json','storyboard.md','prompt.txt','proof.png']:
        fp=os.path.join(base,f)
        if not os.path.exists(fp): errors.append(f'missing {p["slug"]}/{f}')
        elif os.path.getsize(fp)<200: errors.append(f'too small {p["slug"]}/{f}')
    try:
        meta=json.load(open(os.path.join(base,'pack.json')))
        if meta['slug']!=p['slug']: errors.append(f'slug mismatch {p["slug"]}')
    except Exception as e: errors.append(f'pack.json {p["slug"]}: {e}')
for f in ['README.md','LICENSE','core/house-rules/SKILL.md','core/qa-gate/SKILL.md',
          'router/choose-style/SKILL.md','template/brief.md','docs/make-a-video.md',
          'catalog/catalog.json','showcase/proof-grid.jpg']:
    if not os.path.exists(os.path.join(ROOT,f)): errors.append(f'missing {f}')
mp4=[f for f in os.listdir(os.path.join(ROOT,'showcase')) if f.endswith('.mp4')] if os.path.isdir(os.path.join(ROOT,'showcase')) else []
if len(mp4)<9: errors.append(f'showcase mp4 {len(mp4)} < 9')
for f in mp4:
    if os.path.getsize(os.path.join(ROOT,'showcase',f))<50000: errors.append(f'showcase too small {f}')
if errors:
    print('FAILED'); [print('-',e) for e in errors]; sys.exit(1)
print(f'OK: {len(PACKS)} packs, {len(mp4)} showcase MP4')
