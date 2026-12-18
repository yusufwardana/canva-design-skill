#!/usr/bin/env python3
"""Data-driven test runner: YAML adalah sumber kebenaran test case.

Runner membaca tests/test_cases.yaml, menjalankan assertion berdasarkan
tipe pengujian, dan melaporkan PASS/FAIL/SKIP dari hasil aktual.
Path CLI Canva dari env CANVA_CLI, default 'canva' di PATH; bila tidak
ditemukan, test mcp-read menjadi SKIP, bukan FAIL palsu.
"""
import os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_cases(path):
    """Parser YAML minimal untuk struktur test_cases.yaml repo ini."""
    cases, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.match(r"\s*-\s+id:\s*(.+)", line)
        if m:
            cur = {"id": m.group(1).strip()}; cases.append(cur); continue
        m = re.match(r"\s+(type|input|expected|assert):\s*\"?(.*?)\"?\s*$", line)
        if m and cur is not None:
            cur[m.group(1)] = m.group(2)
    return cases

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f: return f.read()

def all_repo_text():
    out = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d != ".git"]
        for fn in fns:
            p = os.path.join(dp, fn)
            if fn == "LICENSE": continue  # atribusi copyright sah
            try: out.append(open(p, encoding="utf-8").read())
            except (UnicodeDecodeError, OSError): pass
    return "\n".join(out).lower()

ASSERTIONS = {}
def assertion(name):
    def deco(fn): ASSERTIONS[name] = fn; return fn
    return deco

@assertion("frontmatter_contains")
def _(case):
    s = read("SKILL.md")
    return ("name: canva-design" in s and "Canva MCP" in s), ""

@assertion("referenced_files_exist")
def _(case):
    refs = set(re.findall(r"`((?:references|workflows)/[a-z-]+\.md)`", read("SKILL.md")))
    missing = [r for r in refs if not os.path.exists(os.path.join(ROOT, r))]
    return not missing, f"hilang: {missing}" if missing else f"{len(refs)} referensi"

@assertion("no_forbidden_terms")
def _(case):
    text = all_repo_text()
    hits = [t for t in ["rew"+"ang", "mih"+"rab", "cosmic"+"labs"] if t in text]
    return not hits, f"ditemukan: {hits}" if hits else "seluruh file repo bersih"

@assertion("contains_historical_label")
def _(case):
    m = read("references/canva-mcp.md").lower()
    return ("data historis" in m and "bukan jaminan" in m), ""

@assertion("tool_status_table")
def _(case):
    valid = {"TERVERIFIKASI", "TERSEDIA", "BELUM DIUJI", "TIDAK TERSEDIA"}
    bad = []
    for line in read("references/canva-mcp.md").splitlines():
        if line.startswith("| `"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            status = cells[1].split(" (")[0] if len(cells) > 1 else ""
            if status not in valid: bad.append(cells[0])
    return not bad, f"status tidak valid: {bad}" if bad else "semua tool berstatus valid"

@assertion("qc_checklist")
def _(case):
    qc = read("references/quality-assurance.md").lower()
    return all(k in qc for k in ["margin", "kontras", "overflow", "inspeksi visual", "pengukuran"]), ""

@assertion("status_connected")
def _(case):
    cli = os.environ.get("CANVA_CLI") or shutil.which("canva")
    if not cli:
        return None, "CLI canva tidak ditemukan (set CANVA_CLI)"
    out = subprocess.run([cli, "status"], capture_output=True, text=True, timeout=30).stdout
    return "connected" in out, ""

def main():
    cases = load_cases(os.path.join(ROOT, "tests", "test_cases.yaml"))
    if not cases:
        print("FAIL tidak ada test case terbaca dari YAML"); return 1
    failed = 0
    for case in cases:
        tid, typ, name = case.get("id", "?"), case.get("type", ""), case.get("assert", "")
        if typ == "manual":
            print(f"SKIP {tid} manual: {case.get('expected','')}"); continue
        fn = ASSERTIONS.get(name)
        if fn is None:
            print(f"FAIL {tid} assertion tidak dikenal: {name}"); failed += 1; continue
        ok, note = fn(case)
        if ok is None:
            print(f"SKIP {tid} {note}")
        elif ok:
            print(f"PASS {tid} {note}")
        else:
            print(f"FAIL {tid} {note}"); failed += 1
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
