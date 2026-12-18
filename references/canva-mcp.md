# Canva MCP Reference

Server resmi: https://mcp.canva.com/mcp (OAuth). Status per 18 Des 2026
pada konektor Muse. Selalu cek daftar tool server yang terhubung
sebelum memakai; tool tak terdaftar dianggap tidak tersedia.

Status: **TERVERIFIKASI** = dijalankan nyata dan hasilnya diperiksa.
**TERSEDIA** = ada di daftar tool, belum dijalankan. **BELUM DIUJI**
= tersedia tapi alurnya belum dibuktikan. **TIDAK TERSEDIA** = tidak
ada di daftar tool.

| Tool | Status | Kredit AI | Catatan |
|---|---|---|---|
| search-designs | TERVERIFIKASI | tidak | |
| read-design | TERVERIFIKASI | tidak | open_transaction memberi locator_id |
| copy-design | TERVERIFIKASI | tidak | asli tidak berubah |
| edit-design | TERVERIFIKASI (draf) | tidak | commit menunggu persetujuan pratinjau |
| export-design | TERVERIFIKASI | tidak | PNG terbukti |
| get-export-formats | TERVERIFIKASI | tidak | |
| create-design | TERVERIFIKASI | ya | data historis di bawah |
| get-create-design-async-job | TERVERIFIKASI | tidak | |
| get-assets | TERSEDIA | tidak | |
| list-brand-kits | TERVERIFIKASI | tidak | |
| search-brand-templates | TERVERIFIKASI | tidak | hasil kosong pada akun uji |
| create-design-from-brand-template | BELUM DIUJI | tidak diketahui | syarat: brand template milik organisasi; belum ada template untuk diuji |
| create-brand-template-draft | BELUM DIUJI | tidak diketahui | |
| publish-brand-template | BELUM DIUJI | tidak | hanya atas perintah eksplisit |
| resize-design | TERSEDIA | tidak | membuat desain baru |
| merge-designs | TERSEDIA | tidak | persetujuan eksplisit; hapus halaman permanen |
| generate-image | TERSEDIA | ya | izin eksplisit dulu |
| remove-background | TERSEDIA | ya | izin eksplisit dulu |
| separate-image-layers | TERSEDIA | ya | izin eksplisit dulu |
| upload-asset-from-url | TERSEDIA | tidak | hanya URL HTTPS publik |
| import-design-from-url | TERSEDIA | tidak | hanya URL HTTPS publik |
| comment-on-design / list-comments | TERSEDIA | tidak | hanya bila diminta |
| folder tools | TERSEDIA | tidak | |

## Data historis kredit (bukan tarif)

18 Des 2026, satu akun uji: presentasi generate pertama melaporkan
pemakaian kuota AI 7%, presentasi kedua 14% kumulatif. Itu bukti dua
pengujian tersebut, **bukan jaminan** tiap presentasi menghabiskan 7%.
Kredit selalu dilaporkan dari field aktual respons MCP; bila field
tidak ada, laporkan "tidak tersedia", jangan mengarang.

## Batasan

- File lokal tidak bisa diunggah langsung; jangan publikasikan file
  lokal demi mengunggahnya.
- Job async: hormati wait_seconds dan continuation_token terbaru.
- Kena batas kuota/moderasi: berhenti dan laporkan.
