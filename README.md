# Animasi 3D Hidup 12 Istilah

[![CI](https://github.com/flugel100/animasi-3d-hidup-12-istilah/actions/workflows/ci.yml/badge.svg)](https://github.com/flugel100/animasi-3d-hidup-12-istilah/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.2.0-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

**Skill agent untuk membuat video animasi 3D/2,5D yang hidup dan
rapi.** Skill ini adalah metode visual: ia mengatur cara subjek dan
latar dibangun, digerakkan, diperiksa, dan dibuktikan kualitasnya.
Topik narasi bebas. Video bisa membahas anatomi, cerita karakter,
sains, atau apa pun; narasi tidak wajib membahas teknik grafisnya.

Versi saat ini: **1.2.0**

> **Rapi dulu, hidup kedua, teknik ketiga.**
> Teknik yang membuat adegan lebih ramai tetapi kurang rapi harus
> dikurangi, bukan dipertahankan demi daftar istilah.

## Masalah yang diselesaikan

Video animasi hasil agent sering gagal dengan pola yang sama:

- Subjek salah baca: cicak terbaca mentimun, jantung terbaca bola.
- Gambar diam digeser kamera lalu disebut animasi hidup.
- Latar ramai tempelan: daun stiker, air terjun seperti tirai.
- Kaki melayang, properti menembus badan, teks bertabrakan objek.
- Klaim melebihi bukti: disebut fotorealistik padahal stilasi,
  disebut 12 istilah padahal perubahannya tidak terlihat.

Skill ini membantu menutup celah itu dengan gerbang kerapian
sebelum teknik,
bukti gerak terukur, kritikus buta, dan skor jujur per bagian.

## Prinsip inti

1. **Rapi dulu.** Siluet terbaca, anatomi masuk akal, kontak benar,
   properti masuk akal, palet menyatu, teks aman. Satu saja gagal,
   preview belum lulus gerbang.
2. **Hidup kedua.** Karakter bergerak dari dirinya: napas, mata,
   langkah, gerakan sekunder. Latar bergerak termotivasi di tiga
   lapisan. Gerak kamera saja bukan animasi hidup.
3. **Teknik ketiga.** Dua belas istilah grafis adalah kotak alat,
   bukan kewajiban memakai semuanya. Pakai yang menjawab kebutuhan
   adegan, catat mana implementasi nyata dan mana pendekatan shader.

## Dua belas istilah dan bukti visualnya

| # | Istilah | Wujud yang harus terlihat |
|---|---|---|
| 1 | Displacement mapping | Relief permukaan benar-benar bergeser: otot, kulit kayu, batu |
| 2 | Fractal branching | Pembuluh, ranting, akar bercabang halus mengikuti permukaan |
| 3 | Procedural textures | Serat otot, pola kulit, lumut dibuat dari kode mengikuti bentuk |
| 4 | Soft shadows | Bayangan lembut menambatkan subjek ke permukaan |
| 5 | Ambient occlusion | Celah, sulkus, dan kontak lebih gelap secara masuk akal |
| 6 | Subsurface scattering | Cahaya terasa menembus jaringan, daun, atau kulit |
| 7 | Planar reflection | Pantulan nyata di lantai, genangan, atau sungai |
| 8 | Flow map | Aliran air atau darah bergerak mengikuti arah permukaan |
| 9 | Particle system | Kabut, tetes, kunang-kunang, atau sel bergerak secukupnya |
| 10 | Volumetric light | Berkas cahaya terbaca di ruang gelap atau hutan |
| 11 | Emissive | Bagian subjek memancarkan cahaya sendiri: impuls, lampu, mata |
| 12 | Bloom | Cahaya emissive berpendar melewati tepinya |

Aturan hitungan bila topik video memang 12 istilah: jumlahnya
**tepat 12**, emissive dan bloom dihitung terpisah, dan setiap
istilah punya momen sebelum-sesudah dengan delta visual yang
terbaca penonton. Teknik yang tidak terlihat tidak dihitung.
Teknik pendukung lain, misalnya alpha masking untuk daun, boleh
dipakai tetapi tidak boleh diam-diam mengubah hitungan.

## Alur kerja

1. Brief satu kalimat: subjek, aksi, tempat, momen puncak.
2. Riset referensi dan lisensi aset.
3. Kriteria selesai ditulis sebelum coding.
4. Preview still awal, tengah, puncak, akhir; gerbang kerapian.
5. Preview gerak pendek; gerak karakter dan latar dibuktikan
   terpisah dengan kontrol kamera.
6. Kritikus buta menyerang siluet, kontak, tempelan, dan teks.
7. Revisi terarah, banding versi berdampingan.
8. Persetujuan pemilik atas preview sebelum render penuh.
9. Narasi dan timing dikunci, lalu render penuh.
10. QA per frame dan audio penuh sebelum publikasi.

Detail lengkapnya ada di [`SKILL.md`](SKILL.md). Checklist siap
pakai ada di [`docs/checklist-preview.md`](docs/checklist-preview.md),
template brief di [`docs/template-brief.md`](docs/template-brief.md),
dan contoh brief di folder [`examples/`](examples/).

## Cara memasang dan memakai

Skill ini berupa satu file instruksi agent, [`SKILL.md`](SKILL.md).
Salin folder repo ini ke folder skill agent Anda, atau salin
`SKILL.md` ke lokasi skill yang agent Anda baca, lalu minta agent
memakainya, misalnya:

```text
Pakai skill animasi-3d-hidup-12-istilah. Buat preview animasi
jantung berdenyut dengan latar pembuluh yang hidup. Topik narasi:
apa yang terjadi dalam satu detak jantung. Preview dulu, jangan
render penuh sebelum saya setujui.
```

Skill ini tidak terikat satu renderer. Metode ini lahir dari
pekerjaan Three.js dan Remotion; prinsipnya dirancang berlaku juga
untuk Blender atau jalur 2,5D berlapis, walau padanan istilah per
renderer perlu disesuaikan agent pemakai.

Prasyarat: agent yang bisa membaca file skill Markdown. Untuk
validasi repo perlu Python 3. Untuk bukti gerak disarankan ffprobe
atau alat ukur frame setara. Renderer dipilih pemakai.

Pasang dengan clone, lalu salin foldernya ke folder skill agent
Anda. Contoh lokasi umum: `~/.claude/skills/` untuk Claude Code
dan `~/.codex/skills/` untuk Codex; sesuaikan dengan dokumentasi
agent Anda bila berbeda.

```bash
git clone https://github.com/flugel100/animasi-3d-hidup-12-istilah.git
cp -r animasi-3d-hidup-12-istilah ~/.claude/skills/
```

## Struktur repo

```text
.
├── SKILL.md                  instruksi skill edisi publik
├── README.md                 dokumen ini
├── CHANGELOG.md              riwayat versi
├── CONTRIBUTING.md           cara berkontribusi
├── AGENTS.md                 penunjuk singkat untuk agent
├── LICENSE                   lisensi MIT
├── .gitignore
├── docs/
│   ├── checklist-preview.md  checklist gerbang preview
│   └── template-brief.md     template brief sebelum coding
├── examples/
│   ├── brief-jantung.md      contoh brief organ hidup
│   └── brief-karakter-hutan.md
├── scripts/
│   ├── cek-struktur.py       validator repo
│   └── tes-cek-struktur.py   tes validator
└── .github/workflows/ci.yml  CI tanpa secret
```

## Validasi

```bash
python3 scripts/cek-struktur.py
python3 scripts/tes-cek-struktur.py
```

Validator memeriksa frontmatter, sinkronisasi versi, tautan lokal,
kehadiran 12 istilah, dan larangan placeholder serta data personal.

## Batas jujur

- Skill ini menaikkan peluang kualitas, bukan menjamin hasil.
  Preview dan penilaian pemilik tetap menentukan.
- Procedural Three.js yang bagus tetap stilasi. Fotorealisme
  butuh jalur aset dan render yang sesuai.
- Subsurface scattering, ambient occlusion, dan volumetric light
  di banyak renderer adalah pendekatan shader, bukan simulasi
  fisik. Skill ini mewajibkan perbedaan itu dinyatakan jujur.
- Skor kualitas adalah alat jujur, bukan bukti mutlak.

## Kontribusi

Lihat [`CONTRIBUTING.md`](CONTRIBUTING.md). Perbaikan paling
berharga adalah cacat visual nyata yang belum tertangkap checklist,
beserta cara membuktikannya.

## Lisensi

MIT. Lihat [`LICENSE`](LICENSE).
