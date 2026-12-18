# Visual Quality Control

Skor 0–100, minimum layak **80**. Dua jenis skor, jangan dicampur:

- **Skor pengukuran**: dari angka yang bisa dihitung dari data elemen
  MCP (posisi, ukuran, warna, teks) dan file ekspor. Reproduksibel.
- **Skor inspeksi visual**: penilaian agen melihat pratinjau. Selalu
  dilabeli "inspeksi visual", tidak pernah dilaporkan sebagai pengukuran.

## Checklist terukur

| Pemeriksaan | Cara ukur | Lulus bila |
|---|---|---|
| Margin aman | min(left, top, lebar kanvas-(left+width), ...) tiap elemen dari data MCP | >= 5% sisi terpendek kanvas, kecuali elemen latar penuh |
| Overflow teks | panjang teks vs lebar kotak; bandingkan teks pengganti vs teks asli | teks muat tanpa pecah kata; pratinjau tidak menunjukkan teks tertutup |
| Ukuran teks minimum | fontSize elemen terkecil vs lebar kanvas | teks isi >= 2,5% lebar kanvas (1080 -> >= 27) |
| Kontras aktual | rasio luminansi warna teks vs latar elemen di bawahnya | >= 4,5:1 isi, >= 3:1 judul besar |
| Alignment | selisih left elemen sekelompok | <= 4 px pada kanvas 1080 |
| Konsistensi antarhalaman | posisi/ukuran judul, footer, warna dominan tiap halaman | selisih posisi <= 8 px, palet sama |
| Jumlah font | fontRef unik elemen teks | <= 2 keluarga (default; pengecualian dicatat) |
| Jumlah warna | warna solid unik di luar foto | <= 5 termasuk netral |

## Skor per aspek

| Aspek | Bobot | Sumber skor |
|---|---|---|
| Visual hierarchy | 15 | inspeksi + rasio ukuran judul:isi |
| Typography | 15 | pengukuran (font, ukuran, overflow) |
| Color harmony | 10 | pengukuran jumlah warna + inspeksi |
| Composition | 15 | pengukuran margin/alignment + inspeksi |
| Alignment | 10 | pengukuran |
| Readability | 15 | pengukuran kontras + ukuran teks |
| Brand consistency | 10 | pengukuran palet/font vs brand profile |
| Visual impact | 10 | inspeksi visual saja |

Laporan QC menyebut: skor total, rincian aspek, mana pengukuran mana
inspeksi, temuan, perbaikan, skor sesudah perbaikan.
