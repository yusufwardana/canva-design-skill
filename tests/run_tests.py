#!/usr/bin/env python3
"""Data-driven test runner: YAML adalah sumber kebenaran test case.

Runner membaca tests/test_cases.yaml, menjalankan assertion berdasarkan
tipe pengujian, dan melaporkan PASS/FAIL/SKIP dari hasil aktual.
Path CLI Canva dari env CANVA_CLI, default 'canva' di PATH; bila tidak
ditemukan, test cli-check menjadi SKIP, bukan FAIL palsu.
"""
import os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_cases(path):
    """Baca YAML dengan PyYAML + validasi skema. Gagal keras bila rusak."""
    import yaml
    with open(path, encoding="utf-8") as fh: data = yaml.safe_load(fh)
    cases = data.get("tests") if isinstance(data, dict) else None
    if not isinstance(cases, list) or not cases:
        raise ValueError("test_cases.yaml: field tests harus daftar tidak kosong")
    seen = set()
    for c in cases:
        if not isinstance(c, dict):
            raise ValueError(f"entri test harus mapping: {c!r}")
        unknown = set(c) - {"id", "type", "input", "expected", "assert"}
        if unknown:
            raise ValueError(f"field tidak dikenal {sorted(unknown)} pada {c.get('id')}")
        for field in ("id", "type", "input", "expected", "assert"):
            if not c.get(field):
                raise ValueError(f"test case tanpa field wajib {field}: {c}")
        if c["id"] in seen:
            raise ValueError(f"ID test duplikat: {c['id']}")
        seen.add(c["id"])
        if c["type"] not in ("static", "cli-check", "cli-check", "manual"):
            raise ValueError(f"tipe test tidak dikenal: {c['type']}")
        for field in ("id", "type", "input", "expected", "assert"):
            if not isinstance(c[field], str) or not c[field].strip():
                raise ValueError(f"field {field} harus string tidak kosong: {c['id']}")
        if c["type"] != "manual" and c["assert"] not in ASSERTIONS:
            raise ValueError(f"assertion tidak terdaftar: {c['assert']}")
    return cases

def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f: return f.read()

def all_repo_text(exclude=()):
    out = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d != ".git"]
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, ROOT)
            if fn == "LICENSE" or rel in exclude: continue
            try:
                with open(p, encoding="utf-8") as fh: out.append(fh.read())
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
    text = all_repo_text(exclude={"tests/run_tests.py", "tests/fixtures/secret-fixture.txt", "tests/evidence/T10-qc.json"})
    patterns = {
        "email": r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}",
        "credential-assignment": "(api[_-]?key|secret|pass"+"word|tok"+"en)\\s*[:=]\\s*\\S+",
        "bearer": r"bearer\s+[a-z0-9._-]{16,}",
        "private-key": r"-----begin [a-z ]*private key-----",
        "internal-name": r"rew"+"ang|mih"+"rab|cosmic"+"labs|yusuf"+"wardana",
    }
    hits = []
    for name, pat in patterns.items():
        if re.search(pat, text):
            hits.append(name)
    with open(os.path.join(ROOT, "tests", "fixtures", "secret-fixture.txt"), encoding="utf-8") as fh: fixture = fh.read().lower()
    negative_ok = all(re.search(patterns[k], fixture) for k in
                      ("credential-assignment", "email", "bearer", "private-key"))
    with open(os.path.join(ROOT, "tests", "fixtures", "safe-fixture.txt"), encoding="utf-8") as fh:
        safe = fh.read().lower()
    if any(re.search(p, safe) for p in patterns.values()):
        return False, "false positive pada fixture aman"
    if not negative_ok:
        return False, "uji negatif gagal: credential palsu tidak terdeteksi"
    return not hits, f"pola terdeteksi: {hits}" if hits else "scanner bersih + uji negatif terdeteksi"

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
    qc = read("references/quality-assurance.md")
    checks = {
        "ambang minimum 80": "80" in qc,
        "margin 5%": "5%" in qc,
        "kontras 4,5:1": "4,5:1" in qc,
        "alignment 4 px": "4 px" in qc,
        "konsistensi 8 px": "8 px" in qc,
        "bobot total 100": sum(int(m.group(1)) for m in re.finditer(
            r"^\| (?:Visual hierarchy|Typography|Color harmony|Composition|Alignment|Readability|Brand consistency|Visual impact) \| (\d+) \|",
            qc, re.M)) == 100,
        "beda pengukuran/inspeksi": "inspeksi visual" in qc.lower() and "pengukuran" in qc.lower(),
    }
    bad = [k for k, v in checks.items() if not v]
    return not bad, f"gagal: {bad}" if bad else "nilai QC terverifikasi numerik"

@assertion("status_connected")
def _(case):
    cli = os.environ.get("CANVA_CLI") or shutil.which("canva")
    if not cli:
        return None, "CLI canva tidak ditemukan (set CANVA_CLI)"
    try:
        r = subprocess.run([cli, "status"], capture_output=True, text=True, timeout=30)
    except FileNotFoundError:
        return None, f"CLI tidak ditemukan di path: {cli}"
    except subprocess.TimeoutExpired:
        return False, "status timeout 30 detik"
    if r.returncode != 0:
        return False, f"exit code {r.returncode}: {r.stderr.strip()[:120]}"
    import json
    try:
        status = json.loads(r.stdout).get("status", "")
    except (ValueError, AttributeError):
        return False, "output status bukan JSON valid"
    return status == "connected", f"status={status}"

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
