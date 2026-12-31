# Kontribusi

Terima kasih sudah membantu membuat skill ini lebih tajam.

## Kontribusi paling berharga

- Cacat visual nyata yang belum tertangkap checklist, beserta cara
  membuktikannya dari still atau frame.
- Perbaikan aturan yang ambigu atau tidak bisa dieksekusi agent.
- Contoh brief baru yang generik dan bebas data personal.
- Perbaikan validator dan tesnya.

## Aturan

1. Jangan masukkan data personal, kredensial, token, tautan privat,
   atau aset tanpa lisensi jelas.
2. Klaim kualitas harus membawa bukti: still, frame, pengukuran,
   atau tes yang bisa diulang.
3. Perubahan perilaku skill menaikkan versi mengikuti Semantic
   Versioning dan dicatat di `CHANGELOG.md`. Versi di `SKILL.md`,
   `README.md`, `AGENTS.md`, dan changelog harus sinkron.
4. Jalankan validator dan tes sebelum membuka pull request:

```bash
python3 scripts/cek-struktur.py
python3 scripts/tes-cek-struktur.py
```

5. Bahasa dokumen utama adalah Bahasa Indonesia sederhana. Istilah
   teknis Inggris dipertahankan bila lebih tepat.
