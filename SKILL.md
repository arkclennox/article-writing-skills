---
name: article-writing-skills
description: Use when writing, rewriting, updating or scheduling a blog or SEO article, on any blog or platform (Blogger, WordPress, MDX). Triggers include "tulis artikel", "buat artikel blog", "artikel berikutnya", "perbaiki artikel", "jadwalkan artikel", "write a blog post", an article title or keyword from a content plan, and requests for a fast or short article.
---

# Menulis artikel blog

Satu artikel melewati tujuh tahap berurutan. Tiap tahap meninggalkan bukti di berkas, dan skrip gerbang memeriksa bukti itu sebelum artikel dipasang.

**Aturan inti:** artikel yang belum lolos gerbang adalah draf. Draf tidak dijadwalkan dan tidak disebut "siap".

## Sebelum mulai

1. Baca berkas rencana proyek (misalnya `rencana-artikel-blog.md`): judul, kata kunci, jadwal, izin terbit, aturan khusus. Aturan pemilik di sana menang atas skill ini.
2. Baca satu brief dan satu artikel lama sebagai contoh format, kalau ada. Catat alamat artikel yang sudah terbit untuk tautan internal.
3. Belum ada volume kata kunci di rencana: pakai skill `keyword-research`.
4. Pastikan judul ini belum punya artikel di blog yang sama.

Muat tiap skill lewat alat skill milik agenmu. Kalau tidak terdaftar, baca `~/.agents/skills/<nama>/SKILL.md`, lalu `~/.claude/skills/<nama>/SKILL.md`.

## Tujuh tahap

| # | Tahap | Skill yang WAJIB dimuat | Bukti |
|---|---|---|---|
| 1 | Brief | `seo-content-brief` | `brief/NN-slug.md` |
| 2 | Draf | `antislop` + `antislop-copywriting` (mode during, jangan bertanya) | `artikel/NN-slug.html` |
| 3 | Audit | `seo-content` | bagian `## Audit` di brief: skor, temuan, perbaikannya |
| 4 | Sunting | `unslop-seo` | skrip pemeriksanya `0 hits` |
| 5 | Cek fakta | tidak ada, ikuti langkah di bawah | bagian `## Cek fakta` di brief |
| 6 | Sampul | `seo-blog-images` + `gflow-cli` | `artikel/gambar/slug.jpg` |
| 7 | Terbit | `seo-schema` hanya jika dibutuhkan | status di rencana |

Ikuti folder dan format berkas proyek kalau berbeda.

**1. Brief.** Buka halaman 1 Google untuk kata kuncinya dan baca minimal tiga pesaing dari bahasa dan negara pembacanya (Indonesia: `google.com/search?q=...&hl=id&gl=id` di browser). Kalau hanya ada alat pencarian yang tidak menampilkan negara itu, tulis batasan ini di brief dan laporan. Kumpulkan fakta dari sumber asli (penerbit, dokumen resmi), beserta tanggal ceknya. Tulis satu hal baru yang tidak dimiliki pesaing. Kalau tidak ada hal baru, berhenti dan laporkan. Tutup brief dengan bagian ini:

```markdown
## Pasang
- Judul: (40-60 karakter; judul yang sudah disetujui pemilik boleh lebih pendek)
- Deskripsi: (maksimal 150 karakter)
- Slug: kata-kunci-utama
- Alt: (80-160 karakter, isi gambarnya)
- Jadwal: 2027-01-09 09:00 WIB

## Sumber
- fakta atau angka: alamat sumber, tanggal cek
```

**2. Draf.** Jawaban langsung ada di 40 kata pertama. Judul bagian berupa pertanyaan pembaca, dijawab dalam 1-2 kalimat. Pakai tabel untuk perbandingan. Panjang mengikuti pertanyaannya, bukan target kata. Saran atau pendapat tanpa sumber ditandai "menurut kami", atau dibuang.

**3. Audit.** Nilai draf dengan skala skill-nya, tulis temuannya, lalu perbaiki drafnya.

**4. Sunting.** Jalankan skrip pemeriksa dari `unslop-seo`. Skrip itu hanya mengenal klise bahasa Inggris, jadi baca juga seluruh teks sekali untuk klise Indonesia dan cocokkan tiap angka dengan bagian Sumber.

**5. Cek fakta.** Dikerjakan setelah teks selesai disunting. Catatan di Sumber bisa salah salin, jadi buka ulang tiap sumber sekarang dan cari klaimnya di sana. Periksa semua yang bisa dibantah pembaca: angka, tanggal, nama, status, "pertama", "terpanjang". Tulis hasilnya di brief, satu baris per klaim atau per kelompok angka dari sumber yang sama:

```markdown
## Cek fakta
Dicek 2027-01-08.
| Klaim di artikel | Sumber yang dibuka | Isi di sumber | Status |
|---|---|---|---|
| Judul A 130 episode | https://... | 130 entri, terakhir "TAMAT" | COCOK |
| Judul B 98 episode | https://... | 89 entri | DIPERBAIKI |
```

Status yang lolos: `COCOK`, `DIPERBAIKI` (artikel dan Sumber sudah dibetulkan), `DIBUANG` (klaim dihapus dari artikel). Sumber yang tidak bisa dibuka ditulis `BELUM`; cari sumber lain atau buang klaimnya. Cuplikan hasil pencarian dan ingatan bukan sumber. Lalu cek semua tautan:

```bash
python3 ~/.agents/skills/article-writing-skills/scripts/cek_tautan.py artikel/NN-slug.html
```

Tautan `MATI` diganti atau dibuang. Satu pengecualian: artikel sendiri yang sudah terjadwal terbit lebih dulu; cocokkan alamatnya dengan rencana.

**6. Sampul.** 16:9, lebar minimal 1200 px, maksimal 350 KB, tanpa tulisan dan angka. Subjek yang punya wujud asli memakai gambar resminya sebagai referensi:

```bash
gflow image i2i "<perintah singkat>, no text" --ref resmi.jpg --model nano3 --aspect 16:9 --out DIR
sips -Z 1600 -s format jpeg -s formatOptions 80 hasil.png --out artikel/gambar/slug.jpg
```

Buka dan lihat gambarnya. Kalau Flow menampilkan "unusual activity", berhenti dan laporkan; jangan mengulang. Sesi habis: `gflow auth renew`.

**7. Gerbang, lalu terbit.**

```bash
python3 ~/.agents/skills/article-writing-skills/scripts/cek_artikel.py brief/NN-slug.md artikel/NN-slug.html artikel/gambar/slug.jpg
```

Hanya `LOLOS` yang boleh dipasang. Pasang sendiri bila rencana atau pemilik sudah mengizinkan; kalau belum, serahkan drafnya dan minta persetujuan. Untuk Blogger, baca `references/blogger.md` lebih dulu. Sesudah dipasang, muat ulang dan cek tanggal, alamat, deskripsi, gambar, tautan, dan lebar 375 px. Tambahkan schema hanya kalau tema belum mengeluarkannya. Terakhir, perbarui tabel status di rencana.

## Artikel lama

Simpan versi lama di `arsip/` dulu. Pakai mode perbaikan di `seo-content-brief`: pertahankan yang kuat, isi celahnya. Alamat artikel tidak berubah.

## Alasan yang tidak berlaku

| Alasan | Kenyataan |
|---|---|
| "Pemilik buru-buru" | Cepat berarti langsung mengerjakan, bukan melewati tahap. Hanya pemilik yang boleh menghapus tahap, dengan menyebut tahapnya. |
| "Judul dan kata kunci sudah ada di rencana" | Rencana tidak memuat isi pesaing. Brief tetap dibuat. |
| "Artikelnya pendek" | Artikel pendek menghasilkan brief pendek, bukan tanpa brief. |
| "Saya sudah tahu aturan skill itu" | Muat skill-nya. Isinya berubah. |
| "Ini pengetahuan umum" | Cari sumbernya, tandai sebagai pendapat, atau buang. |
| "Angkanya sudah ada di Sumber" | Sumber adalah catatanmu sendiri. Buka ulang halamannya. |
| "Auditnya sudah dilakukan sambil menulis" | Audit dibuktikan dengan bagian `## Audit`. |

Satu tahap tidak bisa dijalankan (alat rusak, masuk akun, batas dari pemilik): selesaikan tahap lain, biarkan artikel sebagai draf, dan sebut tahap itu di baris pertama laporan.

## Laporan akhir

Bahasa pemilik, maksimal 8 baris: judul dan jadwal, alamat, tahap yang dijalankan, tahap yang gagal atau dilewati, dan yang belum dicek.
