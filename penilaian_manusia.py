# penilaian_manusia.py
import re
import json
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.cell.cell import Cell

from config import REPOS, MODELS, REPOS_DIR, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR, BASE_DIR

INPUT_XLSX = BASE_DIR / "penilaian_manusia.xlsx"
ALT_XLSX = BASE_DIR / "hasil_penelitian.xlsx"

ILLEGAL_CHARS_RE = re.compile(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]')

STOP_SYMBOLS = {
    "if", "for", "while", "return", "print", "import", "from", "def", "class",
    "in", "is", "not", "and", "or", "try", "except", "with", "as", "else",
    "elif", "pass", "break", "continue", "lambda", "yield", "await", "async",
    "true", "false", "none", "null", "self", "this", "super", "new", "delete",
    "function", "func", "package", "main", "init", "setup", "test", "tests",
    "readme", "license", "version", "your", "yang", "karena", "dan", "atau",
    "the", "and", "for", "with", "this", "that", "it", "be", "will", "can",
    "should", "file", "files", "folder", "directory", "code", "source",
    "installation", "usage", "example", "examples", "features", "feature",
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
    if not term or len(term) < 3 or term.lower() in STOP_SYMBOLS:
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
                if len(name) >= 2 and name.lower() not in STOP_SYMBOLS:
                    deps.add(name.lower())
    pkg = repo_path / "package.json"
    if pkg.exists():
        try:
            data = json.loads(read_text(pkg))
            for key in ["dependencies", "devDependencies", "peerDependencies"]:
                if key in data and isinstance(data[key], dict):
                    for k in data[key].keys():
                        if k.lower() not in STOP_SYMBOLS:
                            deps.add(k.lower())
        except Exception:
            pass
    pyp = repo_path / "pyproject.toml"
    if pyp.exists():
        txt = read_text(pyp)
        for m in re.finditer(r'["\']([A-Za-z0-9_\-\.]+)(?:[<>=!~][^"\']*)?["\']', txt):
            name = m.group(1).strip().lower()
            if len(name) >= 3 and name not in {
                "name", "version", "description", "authors", "license",
                "requires-python", "readme", "dynamic", "build-backend"
            } and name not in STOP_SYMBOLS:
                deps.add(name)
    gomod = repo_path / "go.mod"
    if gomod.exists():
        for line in read_text(gomod).splitlines():
            line = line.strip()
            if line.startswith("require") or " v" in line:
                parts = line.split()
                if len(parts) >= 2 and "/" in parts[0]:
                    deps.add(parts[0].lower())
    return deps

# ================= RUBRIK SKOR 0-3 =================

def score_clarity(text: str) -> int:
    if not text.strip():
        return 0
    head = text[:1500]
    has_desc = bool(re.search(r"(overview|about|description|deskripsi|tentang|project|library|framework)", head, re.IGNORECASE))
    has_para = len(re.findall(r"[A-Za-z]{4,}", head)) >= 20
    tech_terms = len(re.findall(r"(http|api|library|framework|module|package|tool|cli|server|client)", head, re.IGNORECASE))
    if not has_desc and not has_para:
        return 0
    if has_desc and has_para and tech_terms >= 2:
        return 3 if len(head) > 400 else 2
    if has_desc or has_para:
        return 2 if tech_terms >= 1 else 1
    return 1

def score_completeness(text: str) -> int:
    checks = {
        "desc": bool(re.search(r"(overview|about|description|project|library)", text, re.IGNORECASE)),
        "install": bool(re.search(r"(pip install|npm install|go get|yarn add|go install)", text)),
        "usage": bool(re.search(r"(usage|how to use|getting started|quick start)", text, re.IGNORECASE)),
        "code": "```" in text,
        "features": bool(re.search(r"(features?|capabilities|highlight)", text, re.IGNORECASE)),
        "license": bool(re.search(r"(license|licence|mit|apache|bsd)", text, re.IGNORECASE)),
        "contrib": bool(re.search(r"(contribut|pull request)", text, re.IGNORECASE)),
        "prereq": bool(re.search(r"(requirement|prerequisite|python|node|go\s+\d)", text, re.IGNORECASE)),
    }
    n = sum(checks.values())
    if n <= 1: return 0
    if n <= 3: return 1
    if n <= 6: return 2
    return 3

def score_installation(text: str) -> int:
    m = re.search(r"(pip install|npm install|yarn add|go get|go install)\s+([^\n`]+)", text)
    if not m:
        if re.search(r"installation|instalasi|setup", text, re.IGNORECASE):
            return 1
        return 0
    raw_pkg = m.group(2).strip()
    if not raw_pkg:
        return 1
    cmd = m.group(0)
    if len(cmd) > 20 and "```" in text:
        return 3
    if len(cmd) > 10:
        return 2
    return 1

def score_usage(text: str) -> int:
    if not re.search(r"(usage|how to use|cara pakai|getting started|quick start)", text, re.IGNORECASE):
        if "```" in text:
            return 1
        return 0
    m = re.search(r"(usage|how to use|getting started|quick start)[\s\S]{0,800}", text, re.IGNORECASE)
    seg = m.group(0) if m else text
    has_steps = bool(re.search(r"(\n\s*\d+\.|\n\s*[-*]\s+)", seg))
    has_code = "```" in seg
    if has_steps and has_code:
        return 3
    if has_code or has_steps:
        return 2
    return 1

def score_examples(text: str) -> int:
    blocks = re.findall(r"```[\s\S]*?```", text)
    if not blocks:
        return 0
    good = 0
    for b in blocks:
        if len(b) > 50 and re.search(r"\b[a-zA-Z_][a-zA-Z0-9_]*\s*\(", b):
            good += 1
    if good >= 2: return 3
    if good == 1: return 2
    return 1

def score_technical_accuracy(text: str, idx: dict, manifest_deps: set) -> int:
    claims = []
    # perintah instalasi
    for m in re.finditer(r"(pip install|npm install|go get|go install|yarn add)\s+([^\n`]+)", text):
        raw_pkg = m.group(2).strip()
        if raw_pkg:
            parts = raw_pkg.split()
            if parts:
                pkg = parts[0].strip(".,;`")
                if len(pkg) >= 2 and pkg.lower() not in STOP_SYMBOLS:
                    claims.append(pkg)
    # nama fungsi/kelas dari blok kode
    for block in re.findall(r"```[\s\S]*?```", text):
        for m in re.finditer(r"\b([a-zA-Z_][a-zA-Z0-9_]{2,})\s*\(", block):
            sym = m.group(1)
            if sym.lower() not in STOP_SYMBOLS and len(sym) >= 3:
                claims.append(sym)
    # dependensi manifest
    for dep in list(manifest_deps)[:20]:
        if re.search(r'\b' + re.escape(dep) + r'\b', text, re.IGNORECASE):
            claims.append(dep)

    # dedupe & batasi
    claims = list(dict.fromkeys([c for c in claims if len(c) >= 3]))
    claims = claims[:15]

    if not claims:
        return 2 if len(text) > 500 else 1

    found = 0
    for c in claims:
        if search_index(idx, c):
            found += 1
    ratio = found / len(claims)
    if ratio >= 0.9: return 3
    if ratio >= 0.65: return 2
    if ratio >= 0.35: return 1
    return 0

def score_organization(text: str) -> int:
    if not text.strip():
        return 0
    headings = re.findall(r"^#{1,6}\s+.+", text, re.MULTILINE)
    n_h = len(headings)
    has_h1 = any(h.startswith("# ") for h in headings)
    has_h2 = any(h.startswith("## ") for h in headings)
    bullets = len(re.findall(r"^\s*[-*]\s+", text, re.MULTILINE))
    if n_h >= 5 and has_h1 and has_h2 and bullets >= 5:
        return 3
    if n_h >= 3 and (has_h1 or has_h2):
        return 2
    if n_h >= 1:
        return 1
    return 0

# ================= MAIN =================
def main():
    excel_path = INPUT_XLSX if INPUT_XLSX.exists() else ALT_XLSX
    print("Membuka:", excel_path)
    wb = load_workbook(excel_path)

    _orig = Cell.check_string
    def _patched(self, value):
        if isinstance(value, str):
            value = ILLEGAL_CHARS_RE.sub('', value)
        return _orig(self, value)
    Cell.check_string = _patched

    ws = wb["penilaian_manusia"] if "penilaian_manusia" in wb.sheetnames else wb.active
    headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
    print("Header:", headers)

    def get_col(name):
        return headers.index(name) + 1 if name in headers else None

    c_clarity = get_col("clarity_E2")
    c_comp = get_col("completeness_E2")
    c_inst = get_col("installation_E2")
    c_usage = get_col("usage_E2")
    c_ex = get_col("examples_E2")
    c_acc = get_col("technical_accuracy_E2")
    c_org = get_col("organization_readability_E2")

    for r in range(2, ws.max_row + 1):
        repo = str(ws.cell(row=r, column=2).value).strip()
        model = str(ws.cell(row=r, column=4).value).strip().lower()
        if not repo or not model:
            continue

        repo_info = next((x for x in REPOS if x["name"].lower() == repo.lower()), None)
        if not repo_info:
            print(f"[SKIP] repo tidak dikenali: {repo}")
            continue
        repo_path = REPOS_DIR / repo_info["local_path"]

        if model == "manusia":
            readme_path = HUMAN_READMES_DIR / f"{repo}_human.md"
        else:
            readme_path = LLM_OUTPUTS_DIR / f"{repo}_{model}.md"

        if not readme_path.exists():
            print(f"[SKIP] README tidak ditemukan: {readme_path}")
            continue

        text = read_text(readme_path)
        idx = build_repo_index(repo_path)
        deps = extract_manifest_deps(repo_path)

        s_clarity = score_clarity(text)
        s_comp = score_completeness(text)
        s_inst = score_installation(text)
        s_usage = score_usage(text)
        s_ex = score_examples(text)
        s_acc = score_technical_accuracy(text, idx, deps)
        s_org = score_organization(text)

        if c_clarity: ws.cell(row=r, column=c_clarity, value=s_clarity)
        if c_comp: ws.cell(row=r, column=c_comp, value=s_comp)
        if c_inst: ws.cell(row=r, column=c_inst, value=s_inst)
        if c_usage: ws.cell(row=r, column=c_usage, value=s_usage)
        if c_ex: ws.cell(row=r, column=c_ex, value=s_ex)
        if c_acc: ws.cell(row=r, column=c_acc, value=s_acc)
        if c_org: ws.cell(row=r, column=c_org, value=s_org)

        print(f"[{repo} / {model}] clarity={s_clarity}, comp={s_comp}, inst={s_inst}, usage={s_usage}, ex={s_ex}, acc={s_acc}, org={s_org}")

    wb.save(excel_path)
    print("\nSELESAI. Disimpan ke:", excel_path)

if __name__ == "__main__":
    main()