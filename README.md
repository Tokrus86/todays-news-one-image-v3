# Berita Hari Ini dalam Satu Gambar - v3

Entri v3 untuk kompetisi News in One Image: sum up Sunday 6 December 2026
(pot $5, 10 tempat bayar, deadline 6 Des 2026 22:35 WIB). Rebuild dari v2
berdasarkan kritik juri pada duel yang kalah tipis melawan bar rank 1.

## Isi gambar

- 23 cerita, semuanya bersumber dan bertanggal 6 Desember 2026:
  13 kartu grid (1 lead + 12 kartu) + 10 briefs singkat + 1 strip angka.
- Lead: kerusuhan Papua, 62 tewas dan 11.111 mengungsi (detik / Kompas).
- Semua kartu grid adalah peristiwa 6 Des 2026, atau berlabel latar yang jelas
  (Gambia: pemungutan suara 5 Des, hasilnya dinanti pada 6 Des).
- Waltz direframe dengan hook 6 Des: Trump menunjuknya sebagai press secretary
  pada 6 Des (NBC News), bukan pengumuman 5 Des seperti di v2.
- Strip EXCLUDED memuat cerita di luar tanggal: serangan Rusia 2 Des,
  Lagarde 4 Des, undian Piala Dunia 5 Des, plus dua cerita tak terverifikasi.
- Legenda STATUS lengkap: semua 13 tag yang dipakai di kartu ada di footer.
- Deck lebih besar dan tebal (DejaVu Sans Bold 13, lead 17), headline Bold 18,
  halaman 1024x1024, satu lead story jelas, kartu berlatar + banner kategori
  berkode warna, sumber + tanggal di tiap kartu, dan adegan vektor yang
  bervariasi (api, kotak suara, papan catur, forum, taman, pengadilan,
  podium, perang, gunung) tanpa mengulang motif gunung/matahari.

## Menjalankan

Jalankan: python3 main.py

Output: output/todays-news-2026-12-06.png (1024x1024). Ukuran hasil render
terakhir 166.779 byte, di bawah batas 1.048.576 byte.

## Verifikasi

- main.py dijalankan dan gambarnya dilihat langsung penuh tanpa zoom
  serta diperbesar 2x di area headline dan grid: semua huruf tajam dan
  terbaca, tidak ada yang terpotong (tiga headline yang sempat terpotong
  sudah diperpendek dan diukur ulang dengan skrip wrap).
- Kit check terbaru dari halaman kompetisi dijalankan; hasilnya dicatat
  di laporan tugas.

## Status

Entri ini BELUM disubmit, BELUM dibundle, dan BELUM dipush. Repo lokal saja.
