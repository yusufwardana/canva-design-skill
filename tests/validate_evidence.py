#!/usr/bin/env python3
"""Validasi struktur dan konsistensi skor file tests/evidence/*.json."""
import glob, hashlib, json, sys
from datetime import datetime
ok = True
for path in sorted(glob.glob("tests/evidence/*.json")):
    from pathlib import Path
    if Path("tests/evidence").resolve() not in Path(path).resolve().parents:
        print(f"FAIL integritas: symlink keluar evidence {path}"); sys.exit(1)
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        print(f"FAIL {path}: JSON tidak valid ({e})"); sys.exit(1)
    if not isinstance(data, dict):
        print(f"FAIL {path}: root JSON harus object"); sys.exit(1)
    try:
        ts = datetime.fromisoformat(data["timestamp"])
        if ts.tzinfo is None:
            raise ValueError("timestamp tanpa zona waktu")
    except Exception:
        print(f"FAIL {path}: timestamp tidak valid"); ok = False
    if not data.get("skill_version") or not data.get("design_id"):
        print(f"FAIL {path}: versi skill/identitas desain kosong"); ok = False
    if "aspects" in data:
        if not isinstance(data["aspects"], dict) or not all(
                isinstance(x, (int, float)) and not isinstance(x, bool) and 0 <= x <= 100
                for x in data["aspects"].values()):
            print(f"FAIL {path}: aspects harus object angka 0-100"); sys.exit(1)
        if not isinstance(data.get("score_total"), (int, float)) and not isinstance(data.get("score_total"), bool):
            print(f"FAIL {path}: score_total harus angka"); sys.exit(1)
        total = sum(data["aspects"].values())
        if total != data.get("score_total"):
            print(f"FAIL {path}: total aspek {total} != score_total {data.get('score_total')}")
            ok = False
        else:
            print(f"PASS {path}: skor konsisten {total}")
    else:
        print(f"PASS {path}: struktur JSON valid")
# integritas: hash manifest harus cocok bila ada
import os
manifest = "tests/evidence/manifest.sha256"
if not os.path.exists(manifest):
    print("FAIL integritas: manifest.sha256 hilang")
    sys.exit(1)
if True:
    listed = set()
    for line in open(manifest):
        parts = line.split()
        if len(parts) != 2 or len(parts[0]) != 64 or any(c not in "0123456789abcdef" for c in parts[0].lower()):
            print(f"FAIL integritas: hash bukan heksadesimal: {line.strip()}")
            sys.exit(1)
        if not parts[1].startswith("tests/evidence/") or ".." in parts[1]:
            print(f"FAIL integritas: path di luar evidence: {parts[1]}")
            sys.exit(1)
        from pathlib import Path
        resolved = Path(parts[1]).resolve()
        if Path("tests/evidence").resolve() not in resolved.parents:
            print(f"FAIL integritas: symlink/path keluar evidence: {parts[1]}")
            sys.exit(1)
        if parts[1] in listed:
            print(f"FAIL integritas: entri duplikat {parts[1]}")
            sys.exit(1)
        listed.add(parts[1])
    actual_files = set(glob.glob("tests/evidence/*.json"))
    if listed != actual_files:
        print(f"FAIL integritas: file hilang/tambahan {listed ^ actual_files}")
        sys.exit(1)
    for line in open(manifest):
        digest, path = line.split()
        actual = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if actual != digest.lower():
            print(f"FAIL integritas {path}: hash berubah sesudah pengujian")
            sys.exit(1)
    print("PASS integritas evidence: hash cocok")
sys.exit(0 if ok else 1)
