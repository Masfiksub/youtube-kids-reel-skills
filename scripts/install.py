#!/usr/bin/env python3
"""Pasang pack terpilih ke folder skill agent lain."""
import os,sys,argparse,shutil
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser();ap.add_argument('--target',required=True)
ap.add_argument('--only',default='',help='slug dipisah koma; kosong = semua')
a=ap.parse_args()
names=a.only.split(',') if a.only else [p['slug'] for p in PACKS]
os.makedirs(a.target,exist_ok=True)
for n in names:
    src=os.path.join(ROOT,'styles',n); dst=os.path.join(a.target,n)
    if not os.path.isdir(src): raise SystemExit(f'pack tidak ada: {n}')
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(src,dst); print('installed',n)
# core + router selalu ikut
for extra in ['core','router']:
    dst=os.path.join(a.target,extra)
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(os.path.join(ROOT,extra),dst); print('installed',extra)
