---
name: canva-design
description: Membuat desain di Canva lewat MCP resmi Canva untuk COSMICLABS — presentasi, poster, flyer, konten Instagram, story, dokumen. Pakai setiap kali Bos minta desain Canva, mengirim tautan template Canva, atau memanggil /canva-design. Mengatur brief, bahasa tidak terasa AI, warna brand, dan pelaporan kredit AI Canva.
---

# Canva Design — SOP COSMICLABS

Skill buatan sendiri, 18 Desember 2026. Jalurnya konektor Canva Muse yang
memanggil server MCP resmi Canva. Baca dulu dokumen konektornya:
`/opt/hatch/connectors/canva/CONNECTOR.md`.

Sumber resmi skill ini file workspace ini. Cermin publiknya
github.com/yusufwardana/canva-design-skill (v1.0.0, 18 Des 2026) —
sinkronkan ke repo tiap perubahan berarti, naikkan tag versi.

## Kapan dipakai

- Bos memanggil `/canva-design <kebutuhan>`.
- Bos mengirim tautan template Canva (canva.link/...) dan minta diisi materi kita.
- Bos minta presentasi, poster, flyer, atau konten medsos yang tampilannya
  memang perlu Canva.

Untuk presentasi/dokumen biasa yang tidak butuh tampilan Canva, buat di Space
saja. Gratis, tidak makan kredit.

## Kredit AI Canva — aturan keras

- **Jangan pakai kredit** (perintah Bos 18 Des 2026: "intinya jangan pakai
  kredit"). Jalur tanpa kredit yang dipakai: ubek-ubek desain/template yang
  sudah ada di akun, ambil konsepnya, lalu bangun sendiri di Space/HTML/file
  lokal. `create-design` dan `generate-image` hanya kalau Bos secara eksplisit
  memerintahkan memakai Canva AI untuk desain itu.
- **Jangan terpaku template tertentu** (perintah Bos 18 Des 2026: "jangan
  terpaku template tertentu", lalu "jangan bauhaus terus"). Template hanya
  bahan ubek-ubek: ambil warna, bentuk, tipografi, dan susunannya, campur
  dari beberapa referensi, sesuaikan kebutuhan. Tawarkan konsep lain dari
  akun Bos sebelum mengulang gaya yang sama.
- Membuat desain pakai AI makan kredit. Terukur 18 Des 2026: satu presentasi
  kira-kira 7% kuota. Dua desain hari itu: 7% lalu 14%.
- Satu perintah Bos = satu desain. Jangan membuat desain kedua untuk memperbaiki
  kata, layout, atau kualitas tanpa perintah eksplisit Bos. Laporkan
  kekurangannya, kirim tautan Canva, Bos bisa betulkan manual di editor.
- Selalu laporkan pemakaian kredit sesudah desain jadi, dari field
  `com.canva/aiCreditQuotaUsage.used_percentage` di hasil job.
- Mengedit manual di editor Canva tidak makan kredit AI. Sebutkan itu kalau
  Bos ragu.

## Alur kerja (ditetapkan Bos 18 Des 2026)

1. **Bos kasih link Canva.** Selesaikan shortlink (`curl -sI`, ambil
   `Location`, ID di path `/design/<ID>/...`), baca desainnya dengan
   `read-design`: judul, halaman, isi, aset (`get-assets` bila perlu).
   Cek koneksi dulu: `/opt/hatch/bin/canva status`.
2. **Modif dengan aset di Canva.** Salin desain Bos dengan `copy-design`
   (template asli jangan diubah). Untuk mengubah isi salinannya, baca
   salinan itu dengan `read-design` + `open_transaction: true` dan
   `filter.fields` memuat `design_content` + `thumbnails` — dari situ
   dapat `transaction_id` dan `locator_id` tiap elemen
   (format `PB...-LB...`). Baca biasa tanpa transaksi tidak memberi
   penanda elemen, itu bukan batas Canva. Lalu `edit-design` dengan
   `finalize: "keep_open"` dan operasi seperti `replace_text` /
   `update_fill` memakai aset yang sudah ada di akun Canva Bos.
   Tunjukkan pratinjau draf ke Bos, simpan permanen (`finalize: "commit"`,
   tanpa operasi) hanya sesudah Bos menyetujui pratinjaunya; batalkan
   dengan `finalize: "cancel"` bila tidak jadi. Jangan `create-design` /
   `generate-image` (AI, makan kredit) kecuali Bos memerintahkan eksplisit.
3. **Audit dengan kaidah graphic design** sebelum render:
   - Hierarki: satu fokus utama, judul paling besar, urutan baca jelas.
   - Kontras: teks terbaca di atas latar, rasio aman, tidak ada teks
     tertutup elemen.
   - Alignment & grid: rata konsisten, margin aman dari tepi.
   - White space: tidak sesak, napas antar elemen cukup.
   - Tipografi: maksimal dua keluarga font, ukuran konsisten per peran.
   - Warna: palet terbatas dan konsisten, aksen hanya untuk CTA.
   - Keseimbangan & kedekatan: elemen terkait berdekatan, bobot visual rata.
   - Isi: tidak ada lorem ipsum, fakta benar, bahasa tidak terasa AI.
   Temuan audit diperbaiki dulu, baru render.
4. **Render di Canva.** Ekspor desain hasil modifikasi dengan
   `export-design` (cek `get-export-formats` dulu). PNG untuk gambar,
   PDF untuk dokumen/presentasi, MP4 bila desain video.
5. **Output di workspace.** Simpan hasil ekspor ke
   `~/workspace/your_files/`, periksa visualnya dengan `muse.read`,
   kirim ke Bos sebagai lampiran. Laporkan tautan Canva hasil modifikasi
   dan pemakaian kredit (target: nol).

Urusan posting bukan bagian skill ini (Bos 18 Des 2026: "gausah ngurusin
postang posting"). Hasil berhenti sebagai file di workspace.

## Bahasa dan isi

- Bahasa Indonesia membumi dan jujur, tidak seperti bahasa iklan.
  Lewatkan aturan humanizer + avoid-ai-writing: tanpa kontras "bukan X tapi Y"
  berlebihan, tanpa triad paksa, tanpa klaim membesar-besarkan, tanpa filler.
- Kosakata intelek secukupnya dari `~/workspace/your_files/kamus-intelek-kekinian.md`.
  Bahasa kekinian hanya untuk konten santai.
- Fakta harus dari keadaan sebenarnya. Jangan mengarang angka, testimoni,
  atau klaim lolos/terverifikasi yang belum terbukti.
- RewangOS: biru warna utama, oranye hanya uang/CTA. Kategori Tenaga Rewang
  Hajatan + ART (Asisten Rumah Tangga, bukan IRT). Daftar gratis tanpa
  potongan, tarif Pekerja tentukan sendiri, wilayah Solo Raya, rewang.co.
- Mihrab Connect: masjid belum lolos pilot, jangan klaim sebaliknya.

## Batasan yang sudah terbukti

- Jalur salin → render ekspor terbukti jalan tanpa kredit AI
  (18 Des 2026, template seminar). Penanda elemen untuk modif teks
  terbukti tersedia lewat `read-design` + `open_transaction: true`
  pada salinan yang sama (18 Des 2026: 10 elemen teks terbaca dengan
  `locator_id`-nya). Eksekusi `edit-design`-nya sendiri belum dijalankan
  sampai commit; uji pertama lakukan di salinan, draf `keep_open` dulu,
  pratinjau ke Bos, baru commit atas persetujuan Bos.
- File lokal tidak bisa diunggah langsung ke Canva. Upload hanya dari URL
  HTTPS publik. Jangan publikasikan file lokal demi mengunggahnya.
- `create-design` tidak bisa menerapkan brand template; template pilihan Bos
  dipakai lewat `references`.
- Sebagian tool butuh Canva Pro/Enterprise atau kredit AI. Kalau kena batas
  kuota/moderasi, berhenti dan laporkan, jangan akali lewat jalur lain.

## Contoh panggilan

- `/canva-design poster rekrut Pekerja RewangOS`
- `/canva-design presentasi RewangOS pakai template ini <tautan>`
- `/canva-design konten Instagram 1:1 promo daftar Pekerja gratis`
