# Memasang artikel di Blogger

Kerjakan lewat browser yang sudah masuk ke akun pemilik. Jangan masuk, keluar, atau mengubah akun. Tampilan Blogger bisa berubah: baca ulang hasil tiap langkah.

## Alamat
- Daftar: `https://www.blogger.com/blog/posts/<blogId>`
- Editor: `https://www.blogger.com/blog/post/edit/<blogId>/<postId>` (tunggu sekitar 9 detik)

`blogId` ada di rencana proyek.

## Isi
- Tampilan HTML memakai CodeMirror. Ganti seluruh isi dengan `cm.replaceRange(html, {line:0,ch:0}, {line:cm.lineCount(),ch:0})`. Hilangkan baris baru di antara tag.
- `eval` diblokir di blogger.com. Tempel kodenya langsung, atau `fetch` dari server lokal yang mengirim header CORS untuk `https://www.blogger.com`.
- Artikel yang sudah terbit: klik **Update** sesudah menyunting.
- Tampilan Compose menunjukkan tautan sebagai `#`. Cek tautan di tampilan HTML.

## Sampul
1. Pindah ke Compose lewat menu `<>`. Menunya muncul dengan animasi: klik, tunggu, lihat letak pilihannya, baru klik.
2. Muat berkas dari server lokal ke `<img crossOrigin="anonymous">`, gambar ke canvas, buat `File`.
3. Kirim `dragenter`, `dragover`, `drop` berisi berkas itu ke paragraf pertama di dalam `iframe.editable`. Blogger mengunggahnya sendiri.
4. Pindahkan `div.separator` ke atas paragraf pertama, isi `alt`, `width="640" height="360"`, `loading="eager"`, `fetchpriority="high"`. Hapus `<br>` sisa. Cara lain yang lebih rapi: ambil alamat gambarnya, kembali ke tampilan HTML, lalu ganti seluruh isi dengan sampul + artikel.
5. Ketik spasi lalu Backspace supaya tersimpan. Muat ulang dan periksa.

Di Compose, perubahan pada CodeMirror yang tersembunyi tidak tersimpan.

## Deskripsi
cmd+a tidak memilih teks di kolom ini. Klik, kosongkan dengan Backspace dan Delete, ketik, lalu baca kembali. Maksimal 150 karakter.

## Jadwal dan alamat
1. Published on > Set date and time. Kolom jam: End, Backspace 20 kali, lalu ketik.
   Panel bergeser setelah tanggal dipilih. Baca letak kolom jam lagi sebelum mengekliknya, dan pastikan elemen aktifnya `Time` sebelum mengetik.
2. Permalink: alamat otomatis dari judul boleh dipakai kalau pendek dan memuat kata kuncinya; ini paling aman. Samakan Slug di brief. Selain itu, pilih Custom Permalink. Kolom kosong langsung tersimpan sebagai `blog-post`. Hapus, ketik slug dengan ketikan asli, tunggu 6 detik.
3. Publish. Baca tanggal di dialog: harus di masa depan. Baru tekan Confirm.
4. Daftar artikel harus menampilkan "Scheduled". Buka lagi dan baca permalink-nya.
5. Permalink salah: di daftar, arahkan ke baris, pilih "Revert to draft" (ikon pertama; tempat sampah ikon ketiga), perbaiki, lalu Publish lagi.

## Lebar 375 px
Ambil HTML artikel yang sudah terbit (`?m=1`), ganti isinya dengan draf, sajikan dari localhost, dan cek `document.documentElement.scrollWidth` sama dengan 375.

## Schema
Lihat sumber halaman yang sudah terbit. Kalau tema sudah mengeluarkan `BlogPosting`, jangan menambah yang kedua.
