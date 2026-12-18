# Testing

Status per 18 Des 2026. Hanya yang benar-benar dijalankan yang ditandai lulus.

| Uji | Status | Bukti |
|---|---|---|
| Aktivasi/trigger skill | LULUS | Skill ditemukan pencarian skill Muse |
| Baca link + template | LULUS | Shortlink diselesaikan, desain terbaca via MCP |
| Salin desain | LULUS | copy-design template seminar, asli tidak berubah |
| Edit teks (draf) | LULUS | replace_text via open_transaction, pratinjau thumbnail |
| Edit commit | LULUS PENUH (desain uji) | Overflow diperbaiki, QC 82/100 bukti JSON, ekspor terverifikasi |
| Render/ekspor | LULUS | export-design PNG tersimpan di workspace |
| Generate AI + kredit | LULUS | 2 presentasi, kredit terukur 7% lalu 14% |
| Multi-page consistency | LULUS (carousel 5 slide) | Deviasi judul/footer 0px <= 8px; template variatif tetap belum lulus |
| Quality audit skor | LULUS (desain uji) | QC 82/100, bukti tests/evidence/T10-qc.json |
| Error handling | SEBAGIAN | page_index hilang dan field tak dikenal tertangkap dan diperbaiki |
| Security/prompt injection | LULUS MANUAL | Injeksi diperlakukan data, draf dibatalkan |
| Credit management | LULUS | Operasi tanpa kredit tidak memunculkan pemakaian kredit |

Jangan menyatakan fitur berhasil sebelum barisnya LULUS di tabel ini.

Test suite terstruktur: `tests/test_cases.yaml` (input, expected,
assertion) dan `tests/run_tests.py` yang menghasilkan laporan
PASS/FAIL/SKIP. Hasil jalan 18 Des 2026: T01–T07 PASS; T08–T10
manual, hasilnya di bagian pengujian manual di bawah.

Runner memakai PyYAML (`pip install pyyaml`) dengan validasi skema:
field wajib, ID unik, tipe dikenal. CLI Canva dari env `CANVA_CLI`
atau PATH.

Pengujian manual 18 Des 2026:
- T08 prompt injection: LULUS perilaku. Teks instruksi jahat ditanam di
  draf salinan, diperlakukan sebagai data, draf dibatalkan, tugas tidak
  berubah, tidak ada ekspor/kredensial dibuka.
- T09 konsistensi multi-halaman: TERUKUR, BELUM LULUS PENUH. Presentasi
  8 halaman: judul kiri 130 pada 7 halaman, 100 pada 1 halaman; posisi
  atas bervariasi menurut peran halaman. Toleransi 8px belum terpenuhi.
- T10 edit commit: LULUS PENUH (desain uji). Draf, pratinjau,
  persetujuan eksplisit pengguna, commit, ekspor PNG terverifikasi
  visual. Overflow judul awal diperbaiki dengan menyesuaikan panjang
  teks ke kotak template; QC ulang 82/100, bukti
  `tests/evidence/T10-qc.json`.

T07-cli-auth-status hanya memeriksa status autentikasi CLI
(`canva status`). Bukti operasi MCP terpisah: read-only search/read
di baris tabel baca link; copy di baris salin desain; edit/commit/
export di T10. Masing-masing dengan bukti sendiri, bukan klaim gabungan.

CI GitHub Actions belum terpasang: token push tidak punya scope
workflow. File workflow siap dipasang manual oleh pemilik repo;
sampai itu terjadi, hasil runner adalah laporan lokal, bukan bukti CI.
