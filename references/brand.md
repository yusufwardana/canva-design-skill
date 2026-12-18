# Brand Identity

Brand profile disimpan **terpisah dari skill publik**, sebagai file
konfigurasi lokal pengguna, misalnya `brand-profile.yaml`:

```yaml
brand:
  name: ""
  colors:
    primary: "#000000"
    secondary: "#ffffff"
    accent: "#ff6600"
    neutrals: ["#111111", "#f5f5f5"]
  fonts:
    display: ""
    text: ""
  logo:
    asset_id: ""        # aset di Canva, bukan file lokal
    clear_space: "5%"
  voice:
    language: "id"
    tone: "membumi, jujur, tanpa bahasa iklan berlebihan"
    forbidden_claims: []
  layout:
    margin_percent: 5
    footer: ""
```

Agen membaca brand profile sebelum desain; QC brand consistency
diukur terhadap file ini. Brand kit Canva dipakai bila tersedia dan
pengguna memilihnya. Data brand tidak pernah ditulis ke repo publik.
