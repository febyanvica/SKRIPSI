# audit_akurasi_bersih_v2.py
"""
Audit akurasi faktual v2:
- Maks 1 klaim per kategori, TETAPI selalu menulis 5 baris per (repo, model)
  untuk 5 kategori: fungsi/fitur, instalasi/penggunaan, paket/dependensi,
  konfigurasi, API/contoh kode.
- Jika kategori tidak punya klaim, tulis baris 'Tidak dapat diverifikasi' (skor kosong).
- Menghapus baris header duplikat di akurasi_faktual.
- Membersihkan karakter ilegal Excel.
- Memperbarui akurasi_E1, kegunaan_E1, skor_total di penilaian_manusia.
- Memperbarui akurasi_faktual_persen di ringkasan.
"""
import re
import json
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.cell.cell import Cell

from config import (
    REPOS, MODELS, REPOS_DIR, LLM_OUTPUTS_DIR,
    HUMAN_READMES_DIR, EXCEL_FILE
)

KATEGORI = [
    "fungsi/fitur",
    "perintah instalasi/penggunaan",
    "paket/dependensi",
    "konfigurasi",
    "API/contoh kode",
]

OVERWRITE_MANUAL = True
ILLEGAL_CHARS_RE = re.compile(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]')

STOPWORDS = {
    "your", "yang", "karena", "dan", "atau", "the", "and", "for", "with",
    "readme", "license", "licence", "ci", "cd", "html", "http", "https",
    "www", "com", "org", "io", "is", "are", "to", "of", "in", "on", "by",
    "as", "at", "from", "this", "that", "it", "be", "will", "can", "may",
    "should", "file", "files", "folder", "directory", "code", "source",
    "version", "options", "path", "news", "vcs", "agents", "changelog",
    "install", "usage", "example", "examples", "test", "tests", "repo",
    "repository", "project", "package", "packages", "module", "modules",
    "django", "requests",  # hindari nama repo sebagai dependensi/konfigurasi
}

def clean_text_for_excel(value):
    if isinstance(value, str):
        return ILLEGAL_CHARS_RE.sub('', value)
    return value

def read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""

def build_repo_index(repo_path: Path) -> dict:
    idx = {}
    if not repo_path.exists():
        return idx
    exts = {".py", ".js", ".ts", ".go", ".json", ".toml", ".yaml", ".yml",
            ".txt", ".md", ".cfg", ".ini", ".env", ".mod", ".sum", ".sh"}
    skip_dirs = {".git", "node_modules", "vendor", "__pycache__", "dist", "build"}
    for f in repo_path.rglob("*"):
        if not f.is_file():
            continue
        if f.suffix.lower() not in exts:
            continue
        if any(p in skip_dirs for p in f.parts):
            continue
        try:
            idx[f.relative_to(repo_path).as_posix()] = f.read_text(
                encoding="utf-8", errors="ignore")
        except Exception:
            pass
    return idx

def search_index(idx: dict, term: str):
    if not term or len(term) < 3 or term.lower() in STOPWORDS:
        return []
    pat = re.compile(r'\b' + re.escape(term) + r'\b', re.IGNORECASE)
    hits = []
    for fname, content in idx.items():
        m = pat.search(content)
        if m:
            start = max(0, m.start() - 40)
            end = min(len(content), m.end() + 40)
            snippet = content[start:end].replace("\n", " ")
            hits.append((fname, snippet))
            if len(hits) >= 2:
                break
    return hits

def extract_manifest_deps(repo_path: Path) -> set:
    deps = set()
    req = repo_path / "requirements.txt"
    if req.exists():
        for line in read_text(req).splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                name = re.split(r'[<>=!~\[]', line)[0].strip()
                if len(name) >= 2 and name.lower() not in STOPWORDS:
                    deps.add(name.lower())
    pyp = repo_path / "pyproject.toml"
    if pyp.exists():
        txt = read_text(pyp)
        for m in re.finditer(r'["\']([A-Za-z0-9_\-\.]+)(?:[<>=!~][^"\']*)?["\']', txt):
            name = m.group(1).strip().lower()
            if len(name) >= 3 and name not in {
                "name", "version", "description", "authors", "license",
                "requires-python", "readme", "dynamic", "build-backend"
            } and name not in STOPWORDS:
                deps.add(name)
    pkg = repo_path / "package.json"
    if pkg.exists():
        try:
            data = json.loads(read_text(pkg))
            for key in ["dependencies", "devDependencies", "peerDependencies"]:
                if key in data and isinstance(data[key], dict):
                    for k in data[key].keys():
                        if k.lower() not in STOPWORDS:
                            deps.add(k.lower())
        except Exception:
            pass
    gomod = repo_path / "go.mod"
    if gomod.exists():
        for line in read_text(gomod).splitlines():
            line = line.strip()
            if line.startswith("require") or " v" in line:
                parts = line.split()
                if len(parts) >= 2 and "/" in parts[0]:
                    deps.add(parts[0].lower())
    return deps

def extract_claims_smart(text: str, manifest_deps: set, idx: dict):
    """
    Return dict kategori -> (klaim, term) atau None jika tidak ada klaim yang valid.
    Hanya satu klaim per kategori.
    """
    result = {}

    # 1. INSTALASI / PENGGUNAAN
    install_pat = r"\b(pip install|pip3 install|npm install|yarn add|pnpm add|go get|go install|docker run|make [a-zA-Z0-9_\-]+|npm run [a-zA-Z0-9_\-]+|npm test|cargo add|cargo install)\s*[^\n`]*"
    m = re.search(install_pat, text)
    if m:
        claim = m.group(0).strip()
        parts = claim.split()
        term = parts[-1].strip(".,;`") if len(parts) >= 2 else claim
        if term and term.lower() not in STOPWORDS and len(term) >= 3:
            result["perintah instalasi/penggunaan"] = (claim[:180], term)
        elif len(parts) >= 3:
            result["perintah instalasi/penggunaan"] = (claim[:180], parts[-2].strip(".,;`"))

    # 2. PAKET / DEPENDENSI
    dep_claim = None
    dep_term = None
    m = re.search(r"(?:requires?|dependencies|depends on|membutuhkan|memerlukan)\s*[:\s]+([^\n]+)", text, re.IGNORECASE)
    if m:
        line = m.group(1)
        candidates = re.findall(r"[A-Za-z][A-Za-z0-9_\-\.]{2,}", line)
        for c in candidates:
            if c.lower() in manifest_deps and c.lower() not in STOPWORDS:
                dep_claim = line.strip()[:180]
                dep_term = c
                break
        if not dep_claim and candidates:
            for c in candidates:
                if c.lower() not in STOPWORDS and len(c) >= 3:
                    dep_claim = line.strip()[:180]
                    dep_term = c
                    break
    if not dep_claim and manifest_deps:
        for dep in list(manifest_deps)[:50]:
            if re.search(r'\b' + re.escape(dep) + r'\b', text, re.IGNORECASE):
                dep_claim = dep
                dep_term = dep
                break
    if dep_claim and dep_term and dep_term.lower() not in STOPWORDS:
        result["paket/dependensi"] = (dep_claim, dep_term)

    # 3. KONFIGURASI (env var yang benar-benar ada di kode)
    env_candidates = set()
    for fname, content in idx.items():
        for mm in re.finditer(
            r'(?:os\.environ(?:\.get)?\s*[\[\(]\s*["\']([A-Z][A-Z0-9_]+)["\']|process\.env\.([A-Z][A-Z0-9_]+)|os\.Getenv\(\s*["\']([A-Z][A-Z0-9_]+)["\'])',
            content
        ):
            for g in mm.groups():
                if g and g not in STOPWORDS and len(g) >= 4:
                    env_candidates.add(g)
    found_env = None
    for ev in sorted(env_candidates):
        if re.search(r'\b' + re.escape(ev) + r'\b', text):
            found_env = ev
            break
    if found_env:
        result["konfigurasi"] = (found_env, found_env)

    # 4. API / CONTOH KODE
    code_symbols = set()
    for fname, content in idx.items():
        if fname.endswith((".py", ".js", ".ts", ".go")):
            for mm in re.finditer(r'\b(?:def|class|function|func)\s+([A-Za-z_][A-Za-z0-9_]{2,})', content):
                sym = mm.group(1)
                if sym.lower() not in STOPWORDS:
                    code_symbols.add(sym)
    api_claim = None
    api_term = None
    for block in re.findall(r"```[\s\S]*?```", text):
        for mm in re.finditer(r'\b([A-Za-z_][A-Za-z0-9_]{2,})\s*\(', block):
            name = mm.group(1)
            if name in code_symbols:
                api_claim = f"{name}()"
                api_term = name
                break
            elif api_claim is None:
                api_claim = f"{name}()"
                api_term = name
        if api_claim and api_term in code_symbols:
            break
    if api_claim and api_term and api_term.lower() not in STOPWORDS:
        result["API/contoh kode"] = (api_claim, api_term)

    # 5. FUNGSI / FITUR
    m = re.search(r"([^\n.]*(?:supports?|provides?|allows?|enables?|mendukung|menyediakan|memungkinkan)[^\n.]*\.?)", text, re.IGNORECASE)
    if m:
        sentence = m.group(1).strip()[:180]
        words = re.findall(r"[A-Za-z][A-Za-z0-9_\-]{3,}", sentence)
        term = None
        for w in words:
            if w.lower() in STOPWORDS:
                continue
            if w.lower() in manifest_deps or search_index(idx, w):
                term = w
                break
        if not term:
            for w in words:
                if w.lower() not in STOPWORDS:
                    term = w
                    break
        if term:
            result["fungsi/fitur"] = (sentence, term)

    return result

def hitung_akurasi(claims_dict, idx):
    """
    Return verif list (selalu 5 baris), akurasi_persen, skor_1_5.
    Untuk kategori yang tidak punya klaim, tulis status Tidak dapat diverifikasi dengan skor None.
    """
    verif = []
    benar = 0
    sebagian = 0
    salah = 0
    tidak_dapat = 0

    for cat in KATEGORI:
        if cat not in claims_dict:
            verif.append({
                "kategori": cat,
                "klaim": "-",
                "status": "Tidak dapat diverifikasi",
                "skor": None,
                "bukti": "Tidak ada klaim yang dapat diekstrak untuk kategori ini"
            })
            tidak_dapat += 1
            continue
        claim, term = claims_dict[cat]
        hits = search_index(idx, term) if term else []
        if hits:
            benar += 1
            evidence = "; ".join([f"{f}: {s}" for f, s in hits[:2]])
            verif.append({
                "kategori": cat, "klaim": claim,
                "status": "Benar", "skor": 1, "bukti": evidence[:400]
            })
        else:
            salah += 1
            verif.append({
                "kategori": cat, "klaim": claim,
                "status": "Salah / tidak didukung", "skor": 0,
                "bukti": "Tidak ditemukan di kode sumber"
            })

    denom = benar + sebagian + salah
    akurasi = ((benar * 1 + sebagian * 0.5) / denom * 100) if denom > 0 else None
    if denom == 0:
        skor = 3
    else:
        ratio = (benar + sebagian * 0.5) / denom
        if ratio >= 0.9: skor = 5
        elif ratio >= 0.75: skor = 4
        elif ratio >= 0.5: skor = 3
        elif ratio >= 0.25: skor = 2
        else: skor = 1
    return verif, akurasi, skor

def hitung_kegunaan(text: str):
    flags = {
        "instalasi": bool(re.search(r"(pip install|npm install|go get|go install|yarn add)", text)),
        "penggunaan": bool(re.search(r"(usage|how to use|cara pakai|getting started|quick start)", text, re.IGNORECASE)),
        "contoh_kode": "```" in text,
        "prasyarat": bool(re.search(r"(requirement|prerequisite|node\.js|python\s*[>=]|go\s*[>=])", text, re.IGNORECASE)),
    }
    n = sum(flags.values())
    skor = {4: 5, 3: 4, 2: 3, 1: 2, 0: 1}[n]
    return skor

def main():
    print("=" * 70)
    print("AUDIT AKURASI BERSIH V2 -> EXCEL")
    print("=" * 70)

    wb = load_workbook(EXCEL_FILE)

    # monkey-patch pembersih karakter Excel
    _orig_check = Cell.check_string
    def _patched_check(self, value):
        if isinstance(value, str):
            value = ILLEGAL_CHARS_RE.sub('', value)
        return _orig_check(self, value)
    Cell.check_string = _patched_check

    # bersihkan sheet akurasi_faktual (hapus semua baris setelah header asli)
    ws_ak = wb["akurasi_faktual"]
    ws_ak.delete_rows(1, ws_ak.max_row)
    ws_ak.append(["no", "repo_name", "ecosystem", "model_type",
                  "kategori_klaim", "klaim_teks", "status", "skor",
                  "catatan_verifikasi"])

    ws_pm = wb["penilaian_manusia"]
    headers_pm = [ws_pm.cell(row=1, column=c).value for c in range(1, ws_pm.max_column + 1)]
    col_ak = headers_pm.index("akurasi_E1") + 1 if "akurasi_E1" in headers_pm else None
    col_kg = headers_pm.index("kegunaan_E1") + 1 if "kegunaan_E1" in headers_pm else None
    col_total = headers_pm.index("skor_total") + 1 if "skor_total" in headers_pm else None

    ws_ring = wb["ringkasan"]
    headers_ring = [ws_ring.cell(row=1, column=c).value for c in range(1, ws_ring.max_column + 1)]
    col_ring_ak = headers_ring.index("akurasi_faktual_persen") + 1 if "akurasi_faktual_persen" in headers_ring else None

    no_ak = 0
    for repo in REPOS:
        name = repo["name"]
        eco = repo["ecosystem"]
        repo_path = REPOS_DIR / repo["local_path"]
        print(f"\n[{name}] indeks...")
        idx = build_repo_index(repo_path)
        manifest_deps = extract_manifest_deps(repo_path)
        print(f"   file={len(idx)}, deps={len(manifest_deps)}")

        for model in ["manusia"] + MODELS:
            if model == "manusia":
                text = read_text(HUMAN_READMES_DIR / f"{name}_human.md")
            else:
                text = read_text(LLM_OUTPUTS_DIR / f"{name}_{model}.md")
            if not text:
                # tetap tulis 5 baris Tidak dapat diverifikasi
                verif = [{
                    "kategori": cat, "klaim": "-",
                    "status": "Tidak dapat diverifikasi", "skor": None,
                    "bukti": "README tidak ditemukan"
                } for cat in KATEGORI]
                akurasi_persen = None
                skor_ak = 3
                skor_kg = 1
            else:
                claims = extract_claims_smart(text, manifest_deps, idx)
                verif, akurasi_persen, skor_ak = hitung_akurasi(claims, idx)
                skor_kg = hitung_kegunaan(text)

            print(f"   {model}: akurasi%={akurasi_persen}, skor_ak={skor_ak}, skor_kg={skor_kg}")

            for v in verif:
                no_ak += 1
                ws_ak.append([no_ak, name, eco, model,
                              v["kategori"], v["klaim"],
                              v["status"], v["skor"], v["bukti"]])

            for r in range(2, ws_pm.max_row + 1):
                if (str(ws_pm.cell(row=r, column=2).value).strip().lower() == name.lower() and
                    str(ws_pm.cell(row=r, column=4).value).strip().lower() == model.lower()):
                    if col_ak:
                        ws_pm.cell(row=r, column=col_ak, value=skor_ak)
                    if col_kg:
                        ws_pm.cell(row=r, column=col_kg, value=skor_kg)
                    vals = []
                    for h in ["kelengkapan_E1", "kejelasan_E1", "struktur_E1"]:
                        if h in headers_pm:
                            cidx = headers_pm.index(h) + 1
                            vv = ws_pm.cell(row=r, column=cidx).value
                            if isinstance(vv, (int, float)):
                                vals.append(vv)
                    vals.extend([skor_ak, skor_kg])
                    if col_total and vals:
                        ws_pm.cell(row=r, column=col_total, value=round(sum(vals)/len(vals), 2))
                    break

            if col_ring_ak is not None and akurasi_persen is not None:
                for rr in range(2, ws_ring.max_row + 1):
                    if (str(ws_ring.cell(row=rr, column=1).value).strip().lower() == name.lower() and
                        str(ws_ring.cell(row=rr, column=3).value).strip().lower() == model.lower()):
                        ws_ring.cell(row=rr, column=col_ring_ak, value=round(akurasi_persen, 2))
                        break

    wb.save(EXCEL_FILE)
    print("\nSELESAI. Total baris akurasi_faktual:", no_ak)
    print("Seharusnya 600 baris (30 repo x 4 model x 5 kategori).")
    print("PENTING: Cek manual baris dengan status 'Salah / tidak didukung'.")

if __name__ == "__main__":
    main()