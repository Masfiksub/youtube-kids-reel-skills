# Architecture

- styles/: 66 pack dalam 6 keluarga. Tiap pack: README, SKILL, pack.json, storyboard, prompt, proof.png.
- core/: house rules, QA gate, captions, failure log — aturan yang berlaku untuk semua video.
- router/: choose-style memilih pack dari topik dan tujuan.
- kit/: runtime Python bersama (data pack + renderer proof/showcase programatis).
- showcase/: 9 MP4 contoh animasi programatis + proof-grid 66 gaya.
- template/: titik awal video/pack baru.
- catalog/: indeks mesin (JSON) dan manusia (Markdown) dari semua pack.
- scripts/: install, validate, catalog, render_proof, render_showcase.
- tests/: uji struktur pack.
Proof frame dan showcase digambar kode (Pillow + ffmpeg) sebagai bukti gaya; video final tetap wajib animasi 3D asli dari generator.
