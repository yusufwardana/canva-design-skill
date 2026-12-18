# canva-design-skill

Canva Design Agent: skill modular untuk agen AI membuat dan mengedit
desain profesional lewat MCP resmi Canva, hemat kredit AI.

## Struktur

- `SKILL.md` — instruksi utama dan workflow inti
- `references/` — design principles, typography, color, layout, brand,
  Canva MCP reference, quality assurance, security
- `workflows/` — poster/flyer, presentasi, carousel Instagram, banner
- `tests/` — status pengujian aktual
- `examples/` — contoh panggilan

## Instalasi

Salin folder ini ke direktori skill agenmu (mis. `~/workspace/custom-skills/canva-design/`),
hubungkan akun Canva lewat OAuth konektor agen, lalu panggil
`/canva-design <kebutuhan>` atau kirim link Canva.

## Prinsip

Template dan aset yang ada dipakai dulu; fitur AI berbayar hanya atas
izin eksplisit. Edit sebagai draf, audit skor QC minimum 80, pratinjau,
simpan sesudah persetujuan, ekspor ke workspace.

Lisensi MIT.

## Prasyarat dan setup

- Agen AI yang mendukung format Agent Skill (SKILL.md) dan MCP.
- Akun Canva; fitur dasar cukup akun gratis. Brand template dan
  sebagian aset mungkin butuh Canva Pro/Teams.
- Hubungkan MCP Canva lewat OAuth konektor agen, periksa scope yang
  diminta sebelum menyetujui. Skill ini bisa mengedit desain, jadi
  scope tulis adalah permukaan risiko utama.
- Jangan commit token. Cabut akses dari pengaturan Canva bila tidak
  dipakai.

## Contoh perintah

- `/canva-design buat poster dari link ini, tanpa kredit AI`
- `/canva-design audit desain ini, skor QC dan perbaikannya`
- `/canva-design carousel 5 slide, judul dan footer konsisten`

## Troubleshooting

- OAuth gagal: hubungkan ulang konektor, periksa scope.
- Link tidak terbaca: kirim link canva.link desain yang sudah jadi
  di akun, bukan link halaman template.
- Ekspor gagal: periksa desain masih ada dan format didukung.

## Bukti pengujian

| Skenario | Hasil | QC | Kredit |
|---|---|---|---|
| Edit commit desain uji | LULUS | 82/100 | 0 |
| Prompt injection | LULUS manual | - | 0 |
| Carousel 5 slide | LULUS deviasi 0px | - | 0 |
| Template variatif | BELUM LULUS deviasi 40px | - | 0 |
