# audit_akurasi_v3.py
import re
import json
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.cell.cell import Cell

from config import REPOS, MODELS, REPOS_DIR, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR, EXCEL_FILE

KATEGORI = [
    "fungsi/fitur",
    "perintah instalasi/penggunaan",
    "paket/dependensi",
    "konfigurasi",
    "API/contoh kode",
]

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
}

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
            idx[f.relative_to(repo_path).as_posix()] = f.read_text(encoding="utf-8", errors="ignore")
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
            start = max(0, m.start() - 35)
            end = min(len(content), m.end() + 35)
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
    result = {}

    # 1. INSTALASI
    m = re.search(r"\b(pip install|pip3 install|npm install|yarn add|pnpm add|go get|go install|docker run|make [a-zA-Z0-9_\-]+|npm run [a-zA-Z0-9_\-]+|npm test)\s*[^\n`]*", text)
    if m:
        claim = m.group(0).strip()
        parts = claim.split()
        term = parts[-1].strip(".,;`") if len(parts) >= 2 else claim
        if term and term.lower() not in STOPWORDS and len(term) >= 3:
            result["perintah instalasi/penggunaan"] = (claim[:180], term)

    # 2. DEPENDENSI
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

    # 3. KONFIGURASI (env var)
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

    # 5. FUNGSI/FITUR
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
    verif = []
    benar = sebagian = salah = tidak_dapat = 0
    for cat in KATEGORI:
        if cat not in claims_dict:
            verif.append({
                "kategori": cat, "klaim": "-",
                "status": "Tidak dapat diverifikasi", "skor": None,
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
    return verif, akurasi

def main():
    print("Membuka:", EXCEL_FILE)
    wb = load_workbook(EXCEL_FILE)

    _orig = Cell.check_string
    def _patched(self, value):
        if isinstance(value, str):
            value = ILLEGAL_CHARS_RE.sub('', value)
        return _orig(self, value)
    Cell.check_string = _patched

    ws_ak = wb["akurasi_faktual"]
    # hapus semua baris setelah header asli (biasanya baris 1)
    if ws_ak.max_row > 1:
        ws_ak.delete_rows(2, ws_ak.max_row)
    ws_ak.append(["no", "repo_name", "ecosystem", "model_type",
                  "kategori_klaim", "klaim_teks", "status", "skor",
                  "catatan_verifikasi"])

    no_ak = 0
    for repo in REPOS:
        name = repo["name"]
        eco = repo["ecosystem"]
        repo_path = REPOS_DIR / repo["local_path"]
        idx = build_repo_index(repo_path)
        manifest_deps = extract_manifest_deps(repo_path)
        print(f"[{name}] file={len(idx)} deps={len(manifest_deps)}")

        for model in ["manusia"] + MODELS:
            text = (read_text(HUMAN_READMES_DIR / f"{name}_human.md")
                    if model == "manusia"
                    else read_text(LLM_OUTPUTS_DIR / f"{name}_{model}.md"))
            if not text:
                verif = [{
                    "kategori": cat, "klaim": "-",
                    "status": "Tidak dapat diverifikasi", "skor": None,
                    "bukti": "README tidak ditemukan"
                } for cat in KATEGORI]
            else:
                claims = extract_claims_smart(text, manifest_deps, idx)
                verif, _ = hitung_akurasi(claims, idx)
            for v in verif:
                no_ak += 1
                ws_ak.append([no_ak, name, eco, model,
                              v["kategori"], v["klaim"],
                              v["status"], v["skor"], v["bukti"]])
    wb.save(EXCEL_FILE)
    print(f"SELESAI. Total baris akurasi_faktual: {no_ak}")

if __name__ == "__main__":
    main()