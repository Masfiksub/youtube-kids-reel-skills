#!/usr/bin/env python3
"""Render proof frame PNG untuk semua pack (atau satu pack)."""
import os,sys,argparse
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
from kit.render import scene
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser();ap.add_argument('--only',default='');a=ap.parse_args()
n=0
for p in PACKS:
    if a.only and p['slug']!=a.only: continue
    out=os.path.join(ROOT,'styles',p['slug'],'proof.png')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    scene(p,t=1.3).save(out,optimize=True);n+=1;print('proof',p['slug'])
print('total',n)
