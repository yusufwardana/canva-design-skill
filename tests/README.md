# Testing

Status per 18 Des 2026. Hanya yang benar-benar dijalankan yang ditandai lulus.

| Uji | Status | Bukti |
|---|---|---|
| Aktivasi/trigger skill | LULUS | Skill ditemukan pencarian skill Muse |
| Baca link + template | LULUS | Shortlink diselesaikan, desain terbaca via MCP |
| Salin desain | LULUS | copy-design template seminar, asli tidak berubah |
| Edit teks (draf) | LULUS | replace_text via open_transaction, pratinjau thumbnail |
| Edit commit | BELUM | Menunggu persetujuan pratinjau pengguna |
| Render/ekspor | LULUS | export-design PNG tersimpan di workspace |
| Generate AI + kredit | LULUS | 2 presentasi, kredit terukur 7% lalu 14% |
| Multi-page consistency | BELUM | Belum diuji pada desain multi halaman |
| Quality audit skor | SEBAGIAN | Audit manual menemukan overflow judul; skor formal belum diterapkan |
| Error handling | SEBAGIAN | page_index hilang dan field tak dikenal tertangkap dan diperbaiki |
| Security/prompt injection | BELUM | Belum ada uji injeksi khusus |
| Credit management | LULUS | Operasi tanpa kredit tidak memunculkan pemakaian kredit |

Jangan menyatakan fitur berhasil sebelum barisnya LULUS di tabel ini.

Test suite terstruktur: `tests/test_cases.yaml` (input, expected,
assertion) dan `tests/run_tests.py` yang menghasilkan laporan
PASS/FAIL/SKIP. Hasil jalan 18 Des 2026: T01–T07 PASS, T08–T10 SKIP
(manual: prompt injection, konsistensi multi-page, edit commit —
belum dijalankan, tidak diklaim lulus).

Runner memakai PyYAML (`pip install pyyaml`) dengan validasi skema:
field wajib, ID unik, tipe dikenal. CLI Canva dari env `CANVA_CLI`
atau PATH.
