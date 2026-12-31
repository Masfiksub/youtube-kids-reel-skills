# youtube-kids-reel-skills

**66 pack gaya video YouTube anak untuk AI agent. Satu pola produksi yang sama, 66 gaya, supaya kelihatan tiap gaya benar-benar mengerjakan apa.**

Setiap pack berisi proof frame 3D asli dari video anak yang sudah diproduksi, storyboard enam adegan, prompt klip 3D, dan `SKILL.md` yang bisa dibaca agent. Gratis, lisensi MIT, runtime Python + Pillow + ffmpeg.

![Proof grid 66 gaya](showcase/proof-grid.jpg)

Pola produksinya selalu sama: hook 5 detik, dialog karakter di dalam adegan, jeda menebak, ajakan like-subscribe di tengah, jawaban diulang di penutup. Yang berubah adalah genre dan visualnya: lagu, belajar, cerita, bermain, alam, Shorts, dan thumbnail.

## Mulai

```bash
git clone <repo-ini> && cd youtube-kids-reel-skills
python3 scripts/validate.py          # cek 66 pack + 9 showcase
python3 scripts/catalog.py           # bangun catalog + proof-grid
```

**Berikan tiga gaya ke agent kamu:**

```bash
python3 scripts/install.py --target ~/.claude/skills --only lagu-hewan,belajar-huruf-az,shorts-tebak
```

Lalu minta: *"Buatkan video belajar hewan ternak 3 menit pakai pack belajar-hewan-ternak."* Bila gaya tidak disebut, router choose-style bertanya dan menunjukkan tiga calon. Agent lain: docs/install-agents.md.

**Buat video manual:** salin template/, isi brief.md dan storyboard.md, generate klip dengan prompt.txt pack terpilih, cek dengan core/qa-gate. Lihat docs/make-a-video.md.

## Isi repo

| Folder | Isi |
|---|---|
| styles/ | 66 pack dalam 6 keluarga. Tiap pack: README, SKILL, pack.json, storyboard, prompt, proof.png |
| showcase/ | 9 MP4 contoh animasi programatis + proof-grid 66 gaya |
| core/ | House rules, QA gate, captions, failure log |
| router/ | choose-style: memilih pack dari topik dan tujuan |
| kit/ | Runtime bersama: data 66 pack + renderer proof/showcase |
| template/ | Titik awal video/pack baru |
| catalog/ | Indeks JSON + Markdown semua pack |
| docs/ | Install agent, membuat video, arsitektur, audit, credits |
| scripts/ | install, validate, catalog, render_proof, render_showcase |
| tests/ | Uji struktur dan kebersihan data pack |

## Galeri

### Lagu & Musik (11)
- [Lagu Hewan](styles/lagu-hewan/README.md) — Lagu hewan ternak dan liar dengan suara asli yang sesuai hewannya- [Lagu Buah](styles/lagu-buah/README.md) — Lagu nama buah dan warnanya, buah dipegang sungguhan oleh karakter- [Lagu Angka](styles/lagu-angka/README.md) — Lagu hitung 1-20 dengan benda besar muncul satu per satu- [Lagu Huruf](styles/lagu-huruf/README.md) — Lagu huruf A-Z, satu huruf satu hewan atau benda- [Lagu Kendaraan](styles/lagu-kendaraan/README.md) — Lagu truk, kereta, bus, dan kapal dengan bunyi kendaraan yang jelas- [Lagu Alam](styles/lagu-alam/README.md) — Lagu kebun, hujan, dan matahari dengan latar alam terang- [Lagu Anggota Badan](styles/lagu-badan/README.md) — Lagu kepala pundak lutut kaki dengan gerakan menunjuk yang benar- [Lagu Warna](styles/lagu-warna/README.md) — Lagu warna pelangi, benda berubah warna sesuai lirik- [Lagu Profesi](styles/lagu-profesi/README.md) — Lagu dokter, guru, petani, dan petugas sampah yang membantu- [Lagu Gerak](styles/lagu-gerak/README.md) — Lagu lompat, tepuk, dan putar untuk anak bergerak di rumah- [Lagu Sayur](styles/lagu-sayur/README.md) — Lagu sayur sehat dengan sayur besar dipegang karakter
### Belajar & Sekolah (11)
- [Belajar Huruf A-Z](styles/belajar-huruf-az/README.md) — Satu huruf, satu benda, jeda menebak sebelum jawaban- [Belajar Angka 1-20](styles/belajar-angka/README.md) — Angka besar dan benda dihitung satu per satu tanpa lompat- [Belajar Warna](styles/belajar-warna/README.md) — Warna disebut, benda yang sama berubah warna di tangan karakter- [Belajar Bentuk](styles/belajar-bentuk/README.md) — Lingkaran, kotak, segitiga ditemukan di benda sehari-hari- [Belajar Buah](styles/belajar-buah/README.md) — Dua buah per segmen, lalu keduanya dipegang bersama- [Belajar Sayur](styles/belajar-sayur/README.md) — Nama sayur, warna, dan manfaatnya dengan dialog pendek- [Hewan Peternakan](styles/belajar-hewan-ternak/README.md) — Sapi, ayam, bebek, kambing dengan suara hewan asli yang sesuai- [Hewan Liar](styles/belajar-hewan-liar/README.md) — Singa, gajah, jerapah dikenalkan satu per satu di habitatnya- [Hewan Laut](styles/belajar-hewan-laut/README.md) — Ikan, penyu, gurita berenang dengan gelembung dan karang- [50 Kata Pertama](styles/belajar-kata-pertama/README.md) — Kata benda sehari-hari diucapkan jelas dan diulang anak- [Lawan Kata](styles/belajar-lawan-kata/README.md) — Besar-kecil, atas-bawah, cepat-lambat dengan contoh visual
### Cerita & Petualangan (11)
- [Cerita Harta Karun](styles/cerita-harta-karun/README.md) — Peta, petunjuk, dan harta yang ternyata berbagi dengan teman- [Petualangan Hutan](styles/cerita-hutan/README.md) — Masuk hutan, bertemu penjaga hutan, baru mulai mencari- [Petualangan Laut](styles/cerita-laut/README.md) — Perahu kecil, ombak, dan hewan laut yang butuh bantuan- [Naik Gunung](styles/cerita-gunung/README.md) — Mendaki perlahan, istirahat, sampai puncak melihat matahari- [Cerita Desa](styles/cerita-desa/README.md) — Sawah, sungai, dan tetangga yang saling membantu- [Cerita Kota](styles/cerita-kota/README.md) — Menyeberang jalan dengan aman dan mengenal rambu- [Hari Pertama Sekolah](styles/cerita-sekolah/README.md) — Berani masuk kelas, berkenalan, dan bermain bersama- [Cerita Kebun](styles/cerita-kebun/README.md) — Menanam biji, menyiram, menunggu, lalu panen- [Pergi ke Pasar](styles/cerita-pasar/README.md) — Membeli buah sesuai daftar dan menghitung uang kembalian- [Naik Kereta](styles/cerita-kereta/README.md) — Tiket, peron, gerbong, dan pemandangan dari jendela- [Luar Angkasa](styles/cerita-luar-angkasa/README.md) — Roket, bulan, bintang, dan pulang sebelum makan malam
### Bermain & Gerak (11)
- [Tebak Suara](styles/bermain-tebak-suara/README.md) — Suara hewan asli diputar, jeda menebak, baru hewannya muncul- [Tebak Bayangan](styles/bermain-tebak-bayangan/README.md) — Bayangan benda besar, anak menebak sebelum lampu menyala- [Hitung Bintang](styles/bermain-hitung-bintang/README.md) — Bintang muncul satu per satu di langit malam yang ramah- [Lompat Angka](styles/bermain-lompat-angka/README.md) — Melompat di batu angka sambil berhitung keras-keras- [Tari Gerak](styles/bermain-tari-gerak/README.md) — Gerakan sederhana diulang makin cepat, anak ikut menari- [Masak-Masakan](styles/bermain-masak/README.md) — Memasak sup sayur dengan urutan yang aman dan jelas- [Berkebun](styles/bermain-berkebun/README.md) — Menggali, menanam, menyiram, dan menunggu tunas- [Bersih-Bersih](styles/bermain-bersih-bersih/README.md) — Membereskan mainan dan memilah sampah sambil bernyanyi- [Kendaraan Mainan](styles/bermain-kendaraan/README.md) — Truk sampah, bus, dan kereta mainan yang bergerak sungguhan- [Main Bola](styles/bermain-bola/README.md) — Menendang, menangkap, dan bergiliran dengan teman- [Main Air](styles/bermain-air/README.md) — Menuang, mengapung, dan tenggelam dengan wadah aman
### Alam & Lingkungan (11)
- [Truk Sampah](styles/alam-sampah/README.md) — Membantu petugas sampah, sampah masuk bak, jalan jadi bersih- [Daur Ulang](styles/alam-daur-ulang/README.md) — Botol, kertas, dan kaleng dipilah ke tempat yang benar- [Tanam Pohon](styles/alam-pohon/README.md) — Satu pohon ditanam dan dirawat sampai besar- [Sungai Bersih](styles/alam-sungai/README.md) — Tidak membuang sampah ke sungai, ikan kembali berenang- [Hujan Turun](styles/alam-hujan/README.md) — Awan, hujan, pelangi, dan tanaman yang segar lagi- [Matahari Pagi](styles/alam-matahari/README.md) — Matahari terbit, ayam berkokok, anak bangun semangat- [Bulan dan Bintang](styles/alam-bulan-bintang/README.md) — Langit malam yang tenang dan rasi bintang sederhana- [Musim Berganti](styles/alam-musim/README.md) — Panas, hujan, dan daun berubah warna sepanjang tahun- [Main di Pantai](styles/alam-pantai/README.md) — Pasir, ombak kecil, kerang, dan menjaga pantai tetap bersih- [Kebun Binatang](styles/alam-kebun-binatang/README.md) — Singa, gajah, kuda, bebek, kambing, ayam dikenalkan bergiliran- [Hemat Air](styles/alam-hemat-air/README.md) — Menutup keran dan memakai air secukupnya saat sikat gigi
### Shorts & Thumbnail (11)
- [Shorts Tebak](styles/shorts-tebak/README.md) — Shorts vertikal tebak benda, jawaban di akhir, minimal 60 detik- [Shorts Fakta Anak](styles/shorts-fakta/README.md) — Satu fakta hewan atau alam yang mengejutkan anak- [Shorts Lagu](styles/shorts-lagu/README.md) — Potongan lagu orisinal dengan gerakan besar dan jelas- [Shorts Gerak](styles/shorts-gerak/README.md) — Tantangan gerak 60 detik yang aman diikuti di rumah- [Shorts Cerita](styles/shorts-cerita/README.md) — Cerita mini satu masalah, ajakan tengah, penyelesaian- [Thumbnail Wajah Besar](styles/thumbnail-wajah-besar/README.md) — Wajah karakter sangat besar, ekspresi terkejut, maksimal dua kata- [Thumbnail Benda Besar](styles/thumbnail-benda-besar/README.md) — Satu benda raksasa dipegang karakter, latar kontras terang- [Thumbnail Sebelum Sesudah](styles/thumbnail-sebelum-sesudah/README.md) — Dua sisi kontras yang jujur sesuai isi video- [Thumbnail Angka Besar](styles/thumbnail-angka-besar/README.md) — Angka raksasa dan benda yang dihitung terlihat jelas- [Thumbnail Hewan](styles/thumbnail-hewan/README.md) — Hewan besar di samping karakter, keduanya menatap penonton- [Thumbnail Misteri](styles/thumbnail-misteri/README.md) — Tanda tanya besar dan benda tersembunyi yang benar ada di video

## Aturan inti (ringkas)

Wajib 3D asli dengan gerakan artikulasi; karakter berpakaian lengkap dan konsisten; dialog di dalam adegan; ajakan di tengah durasi akhir; thumbnail visual maksimal dua kata; judul sesuai isi; upload slot yang disetujui (bawaan 11.00/17.00), maks 2 video panjang + 2 Shorts per hari, made-for-kids; laporan per video termasuk video stuck yang naik dan yang masih stuck; kuota generator habis berarti bilang terus terang, bukan turun ke 2D. Lengkapnya core/house-rules/SKILL.md.

## Seberapa jujur repo ini?

- Proof frame adalah frame 3D asli yang diambil dari video anak yang sudah diproduksi, bukan gambar 2D dan bukan mockup. Sembilan showcase MP4 masih animasi programatis dari kode repo ini (Pillow + ffmpeg).
- Showcase memakai maskot gambar-kode berlengan/kaki berartikulasi sederhana dan musik sintetis; tidak ada dialog suara. Video final tetap wajib animasi 3D asli.
- Skill ini cara kerja, bukan jaminan views/subscriber/monetisasi. Angka di dokumen adalah ilustrasi format.

## Syarat

Membaca cukup browser. Menjalankan script butuh Python 3.10+ dan Pillow; render showcase juga butuh ffmpeg. Generate video final butuh generator video 3D pilihanmu sendiri.

## Lisensi

MIT. Struktur repo terinspirasi reel-skills (satyaxbt, MIT); seluruh isi dibuat sendiri — lihat docs/credits.md.
