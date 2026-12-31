# Install untuk AI Agent

```bash
git clone <repo-ini> && cd youtube-kids-reel-skills
python3 scripts/install.py --target ~/.claude/skills --only lagu-hewan,belajar-huruf-az,shorts-tebak
```

Ganti target sesuai agent (folder skills Claude Code, Codex, Cursor, atau folder instruksi agent lain). Core dan router selalu ikut terpasang. Tanpa --only, semua 66 pack terpasang. Setelah itu minta: "Buatkan video belajar hewan ternak 3 menit pakai pack belajar-hewan-ternak." Bila gaya tidak disebut, router choose-style bertanya dan menunjukkan tiga calon.
