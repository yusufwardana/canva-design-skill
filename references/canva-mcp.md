# Canva MCP Reference

Server resmi: https://mcp.canva.com/mcp (OAuth). Tool yang terverifikasi
tersedia pada konektor Muse per 18 Des 2026 — selalu cek daftar tool
server yang terhubung sebelum memakai; daftar ini bukan jaminan.

## Tanpa kredit AI (terbukti)

- `search-designs`, `read-design` — cari dan baca desain.
- `copy-design` — salin desain; asli tidak berubah.
- `edit-design` — edit dalam transaksi. Penanda elemen didapat dari
  `read-design` + `open_transaction: true` + `filter.fields` memuat
  `design_content` dan `thumbnails`: keluar `transaction_id` dan
  `locator_id` (`PB...-LB...`) tiap elemen. Baca biasa tidak memberi
  penanda. Edit dengan `finalize: "keep_open"` + `page_index`;
  pratinjau dulu, `finalize: "commit"` tanpa operasi hanya sesudah
  persetujuan pengguna, `finalize: "cancel"` untuk batal.
- `export-design` + `get-export-formats` — render PNG/JPG/PDF/PPTX/GIF/MP4.
- `get-assets`, `list-brand-kits`, `search-brand-templates`,
  `resize-design`, `merge-designs` (perlu persetujuan eksplisit,
  menghapus halaman permanen).

## Makan kredit AI (izin eksplisit dulu)

- `create-design` — generate desain dari brief. Terukur ±7% kuota per
  presentasi (18 Des 2026). Satu perintah = satu desain; jangan buat
  desain kedua untuk perbaikan tanpa izin.
- `generate-image`, `remove-background`, `separate-image-layers`.

## Batasan

- File lokal tidak bisa diunggah langsung; upload hanya URL HTTPS
  publik. Jangan publikasikan file lokal demi mengunggahnya.
- `create-design` tidak menerapkan brand template; template dipakai
  lewat `references`, atau `create-design-from-brand-template`.
- Job async: hormati `wait_seconds` dan `continuation_token` terbaru;
  jangan mulai pembuatan pengganti saat job berjalan.
- Kena batas kuota/moderasi: berhenti dan laporkan.
