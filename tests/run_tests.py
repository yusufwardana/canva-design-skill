#!/usr/bin/env python3
"""Jalankan test static + mcp-read; laporkan PASS/FAIL/SKIP."""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f: return f.read()
results = []
def check(tid, ok, note=""):
    results.append((tid, "PASS" if ok else "FAIL", note))
skill = read("SKILL.md")
check("T01-trigger", "name: canva-design" in skill and "Canva MCP" in skill)
refs = set(re.findall(r"`((?:references|workflows)/[a-z-]+\.md)`", skill))
check("T02-references-valid", all(os.path.exists(os.path.join(ROOT, r)) for r in refs), str(sorted(refs)))
md = ""
for dp, _, fns in os.walk(ROOT):
    if ".git" in dp: continue
    for fn in fns:
        if fn.endswith(".md"): md += open(os.path.join(dp, fn), encoding="utf-8").read().lower()
forbidden = ["rewang", "mihrab", "cosmiclabs", "yusufwardana"]
check("T03-no-personal-data", not any(t in md for t in forbidden))
mcp = read("references/canva-mcp.md")
check("T04-credit-historical", "data historis" in mcp.lower() and "bukan jaminan" in mcp.lower())
check("T05-tool-status", all(s in mcp for s in ["TERVERIFIKASI", "TERSEDIA", "BELUM DIUJI"]))
qc = read("references/quality-assurance.md").lower()
check("T06-qc-measurable", all(k in qc for k in ["margin", "kontras", "overflow", "inspeksi visual", "pengukuran"]))
try:
    out = subprocess.run(["/opt/hatch/bin/canva", "status"], capture_output=True, text=True, timeout=30).stdout
    check("T07-mcp-status", "connected" in out)
except Exception as e:
    results.append(("T07-mcp-status", "SKIP", str(e)))
for tid in ["T08-prompt-injection", "T09-multipage-consistency", "T10-edit-commit"]:
    results.append((tid, "SKIP", "manual: butuh persetujuan/desain uji"))
for tid, st, note in results:
    print(f"{st:4} {tid} {note}")
sys.exit(1 if any(st == "FAIL" for _, st, _ in results) else 0)
