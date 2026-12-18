#!/usr/bin/env python3
"""Validasi struktur dan konsistensi skor file tests/evidence/*.json."""
import glob, json, sys
ok = True
for path in sorted(glob.glob("tests/evidence/*.json")):
    data = json.load(open(path, encoding="utf-8"))
    if "aspects" in data:
        total = sum(data["aspects"].values())
        if total != data.get("score_total"):
            print(f"FAIL {path}: total aspek {total} != score_total {data.get('score_total')}")
            ok = False
        else:
            print(f"PASS {path}: skor konsisten {total}")
    else:
        print(f"PASS {path}: struktur JSON valid")
sys.exit(0 if ok else 1)
