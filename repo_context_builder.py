# repo_context_builder.py
from pathlib import Path
from config import MAX_TOTAL_CHARS, MAX_TREE_DEPTH

SKIP_DIRS = {
    '.git', 'node_modules', 'vendor', '__pycache__', 'dist', 'build',
    '.next', 'target', 'coverage', '.venv', 'venv', 'env',
    '.idea', '.vscode', 'Pods', '.gradle', 'bin', 'obj', 'out',
    '.pytest_cache', '.mypy_cache', '.tox', '.eggs', 'eggs',
    '.github', 'docs', 'doc', 'examples', 'example', 'test', 'tests', 'testing', 'spec', 'specs', '__tests__', 
    'example', 'examples', 'sample', 'samples', 'demo', 'demos',
    'benchmark', 'benchmarks', 'fixtures', 'mocks', 'mock'
}

SKIP_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.woff', '.woff2',
    '.ttf', '.eot', '.mp3', '.mp4', '.pdf', '.zip', '.tar', '.gz',
    '.exe', '.dll', '.so', '.dylib', '.pyc', '.class', '.jar',
    '.csv', '.parquet', '.db', '.sqlite', '.lock', '.min.js', '.min.css',
    '.map', '.bcmap', '.wasm',
}

PRIORITY_FILENAMES = {
    'package.json', 'pyproject.toml', 'setup.py', 'setup.cfg', 'go.mod',
    'requirements.txt', 'Pipfile', 'Pipfile.lock', 'Cargo.toml',
    'composer.json', 'main.py', 'app.py', 'index.js', 'index.ts',
    'server.js', 'main.go', 'Dockerfile', 'docker-compose.yml',
    '.env.example', 'Makefile', 'tox.ini',
}


def should_skip_file(file_path: Path) -> bool:
    name = file_path.name
    # Jangan pernah kirim README ke LLM
    if name.lower().startswith('readme'):
        return True
    # Lewati file dot kecuali .env.example
    if name.startswith('.') and name != '.env.example':
        return True
    if file_path.suffix.lower() in SKIP_EXTENSIONS:
        return True
    return False


def build_folder_tree(root: Path, prefix="", depth=0) -> str:
    if depth >= MAX_TREE_DEPTH:
        return ""
    try:
        items = sorted(root.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
    except (PermissionError, OSError):
        return ""

    valid = []
    for item in items:
        if item.is_dir() and item.name in SKIP_DIRS:
            continue
        if item.is_file() and should_skip_file(item):
            continue
        valid.append(item)

    lines = []
    for i, item in enumerate(valid):
        is_last = (i == len(valid) - 1)
        connector = "└── " if is_last else "├── "
        lines.append(prefix + connector + item.name)
        if item.is_dir():
            ext = "    " if is_last else "│   "
            sub = build_folder_tree(item, prefix + ext, depth + 1)
            if sub:
                lines.append(sub)
    return "\n".join(lines)


def read_file_content(file_path: Path, max_lines=400) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        if len(lines) > max_lines:
            head = "".join(lines[:max_lines])
            return head + f"\n... [file ini memiliki total {len(lines)} baris, hanya menampilkan {max_lines} baris pertama] ..."
        return "".join(lines)
    except Exception:
        return "[Gagal membaca file]"


def build_repo_context(repo_path: Path, ecosystem: str) -> dict:
    if not repo_path.exists():
        raise FileNotFoundError(f"Repositori tidak ditemukan: {repo_path}")

    folder_tree = build_folder_tree(repo_path)

    all_files = []
    for fpath in repo_path.rglob('*'):
        if not fpath.is_file():
            continue
        # Lewati jika ada skip dir di path
        if any(part in SKIP_DIRS for part in fpath.parts):
            continue
        if should_skip_file(fpath):
            continue
        all_files.append(fpath)

    def sort_key(fpath: Path):
        name = fpath.name.lower()
        is_priority = name in PRIORITY_FILENAMES
        return (0 if is_priority else 1, len(str(fpath)), str(fpath))

    all_files.sort(key=sort_key)

    source_parts = []
    total_chars = 0
    skipped_after_limit = False

    for fpath in all_files:
        rel = fpath.relative_to(repo_path).as_posix()
        content = read_file_content(fpath)
        part = f"\n--- File: {rel} ---\n{content}\n"
        if total_chars + len(part) > MAX_TOTAL_CHARS:
            skipped_after_limit = True
            break
        source_parts.append(part)
        total_chars += len(part)

    if skipped_after_limit:
        source_parts.append(
            f"\n... [Total ukuran kode sumber melebihi batas {MAX_TOTAL_CHARS} karakter, "
            f"file berikutnya dilewati. Ini adalah batas yang sama untuk semua repositori.] ...\n"
        )

    metadata = {}
    for fname in ['package.json', 'pyproject.toml', 'setup.py',
                  'setup.cfg', 'go.mod', 'requirements.txt']:
        fpath = repo_path / fname
        if fpath.exists() and fpath.is_file():
            metadata[fname] = read_file_content(fpath, max_lines=100)

    return {
        "folder_tree": folder_tree,
        "source_code": "\n".join(source_parts),
        "metadata": metadata,
        "total_source_chars": total_chars,
        "ecosystem": ecosystem,
    }