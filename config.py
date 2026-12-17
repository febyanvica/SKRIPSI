# config.py
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
REPOS_DIR = DATA_DIR / "repos"
PROMPTS_DIR = DATA_DIR / "prompts"
LLM_OUTPUTS_DIR = DATA_DIR / "llm_outputs"
HUMAN_READMES_DIR = DATA_DIR / "human_readmes"
EXCEL_FILE = BASE_DIR / "hasil_penelitian.xlsx"

MODELS = ["claude", "qwen", "deepseek"]

# Batas ukuran total kode sumber per prompt (dalam karakter).
# Beri nilai sama untuk SEMUA repo agar perbandingan adil.
MAX_TOTAL_CHARS = 150000

# Kedalaman maksimal pohon direktori
MAX_TREE_DEPTH = 3

# 30 repositori. GANTI local_path sesuai hasil git clone Anda.
REPOS = [
    # ===== PyPI (10 repo) =====
    {"name": "django",    "ecosystem": "PyPI", "local_path": "django"},
    {"name": "requests",  "ecosystem": "PyPI", "local_path": "requests"},
    {"name": "reflex",     "ecosystem": "PyPI", "local_path": "reflex"},
    {"name": "black",    "ecosystem": "PyPI", "local_path": "black"},
    {"name": "SuperClaude_Framework",    "ecosystem": "PyPI", "local_path": "SuperClaude_Framework"},
    {"name": "memU",     "ecosystem": "PyPI", "local_path": "memU"},
    {"name": "E2B",    "ecosystem": "PyPI", "local_path": "E2B"},
    {"name": "kimi-cli",    "ecosystem": "PyPI", "local_path": "kimi-cli"},
    {"name": "captum",    "ecosystem": "PyPI", "local_path": "captum"},
    {"name": "warehouse","ecosystem": "PyPI", "local_path": "warehouse"},

    # ===== NPM (10 repo) =====
    {"name": "moment",   "ecosystem": "NPM",  "local_path": "moment"},
    {"name": "react",     "ecosystem": "NPM",  "local_path": "react"},
    {"name": "javascript-algorithms",       "ecosystem": "NPM",  "local_path": "javascript-algorithms"},
    {"name": "bootstrap",     "ecosystem": "NPM",  "local_path": "bootstrap"},
    {"name": "validator.js",    "ecosystem": "NPM",  "local_path": "validator.js"},
    {"name": "30-seconds-of-code",      "ecosystem": "NPM",  "local_path": "30-seconds-of-code"},
    {"name": "three.js",  "ecosystem": "NPM",  "local_path": "three.js"},
    {"name": "caveman",      "ecosystem": "NPM",  "local_path": "caveman"},
    {"name": "axios",   "ecosystem": "NPM",  "local_path": "axios"},
    {"name": "material-ui",     "ecosystem": "NPM",  "local_path": "material-ui"},

    # ===== Go (10 repo) =====
    {"name": "awesome-go",       "ecosystem": "Go",   "local_path": "awesome-go"},
    {"name": "ollama",      "ecosystem": "Go",   "local_path": "ollama"},
    {"name": "gin",     "ecosystem": "Go",   "local_path": "gin"},
    {"name": "cobra",     "ecosystem": "Go",   "local_path": "cobra"},
    {"name": "TypeScript",     "ecosystem": "Go",   "local_path": "TypeScript"},
    {"name": "frp",      "ecosystem": "Go",   "local_path": "frp"},
    {"name": "groupcache",       "ecosystem": "Go",   "local_path": "groupcache"},
    {"name": "dep",    "ecosystem": "Go",   "local_path": "dep"},
    {"name": "protobuf",       "ecosystem": "Go",   "local_path": "protobuf"},
    {"name": "mock",   "ecosystem": "Go",   "local_path": "mock"},
]

# Pastikan folder ada
for d in [DATA_DIR, REPOS_DIR, PROMPTS_DIR, LLM_OUTPUTS_DIR, HUMAN_READMES_DIR]:
    d.mkdir(parents=True, exist_ok=True)