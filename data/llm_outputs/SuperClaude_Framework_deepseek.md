# SuperClaude Framework

**AI-enhanced development framework for Claude Code** — sebuah Python package yang menyediakan pytest plugin, PM Agent patterns, parallel execution, dan CLI tools untuk meningkatkan alur kerja pengembangan dengan Claude Code.

- **Versi**: 4.3.1
- **Python**: >=3.10
- **Lisensi**: MIT
- **Build system**: hatchling (PEP 517)

---

## Deskripsi Proyek

SuperClaude Framework mentransformasi Claude Code menjadi platform pengembangan terstruktur melalui:

- **Behavioral instruction injection** via `CLAUDE.md`
- **Component orchestration** via pytest plugin + slash commands
- **Systematic workflow automation** via PM Agent patterns

Misi inti: meningkatkan pengembangan berbantuan AI dengan pre-execution confidence checking (mencegah pekerjaan salah arah), post-implementation validation (mencegah halusinasi), cross-session learning (reflexion pattern), dan token-efficient parallel execution (3.5x speedup).

---

## Fitur Utama

- **PM Agent — Three Core Patterns**
  - `ConfidenceChecker` — asesmen keyakinan pra-eksekusi (≥90% lanjut, 70–89% sajikan alternatif, <70% ajukan pertanyaan)
  - `SelfCheckProtocol` — validasi pasca-implementasi berbasis bukti
  - `ReflexionPattern` — pembelajaran dan pencegahan error lintas sesi
- **Parallel Execution** — pola **Wave → Checkpoint → Wave** (3.5x lebih cepat dari sekuensial)
- **Pytest Plugin** — auto-loaded via entry point, menyediakan fixtures dan markers
- **CLI Tools** — perintah `superclaude` (install, mcp, update, install-skill, doctor, version)
- **Slash Commands** — 30 command yang diinstal ke `~/.claude/commands/sc/`
- **Agents** — 20 agent yang diinstal ke `~/.claude/agents/`
- **Behavioral Modes** — 7 mode (Brainstorming, Business Panel, Deep Research, Introspection, Orchestration, Task Management, Token Efficiency)
- **Skills** — installable ke `~/.claude/skills/` (contoh: confidence-check)
- **MCP Server Integration** — dukungan beberapa MCP server (Tavily, Context7, Sequential, Serena, Mindbase, Playwright, Magic, Chrome DevTools, Morphllm, airis-mcp-gateway)
- **Token Efficiency** — alokasi token berdasarkan kompleksitas (Simple: 200, Medium: 1,000, Complex: 2,500)

---

## Prasyarat

- **Python** >= 3.10 (diverifikasi oleh `install.sh`)
- **UV package manager** — digunakan untuk semua operasi Python (`uv run pytest`, `uv pip install`, `uv run python script.py`). `install.sh` dapat menginstal UV secara otomatis jika belum ada.
- **Git** (direkomendasikan; `install.sh` hanya memperingatkan jika tidak ada)
- **Node.js** >= 16 — hanya untuk NPM wrapper (`@bifrost_inc/superclaude`)
- **Docker** — opsional, hanya untuk AIRIS MCP Gateway

---

## Instalasi

### Opsi 1: pipx (direkomendasikan)

```bash
pipx install superclaude
superclaude install
```

### Opsi 2: Langsung dari repositori

```bash
git clone https://github.com/SuperClaude-Org/SuperClaude_Framework.git
cd SuperClaude_Framework
./install.sh
```

`install.sh` menjalankan: cek prasyarat (Python 3.10+, Git, UV) → instal package dalam mode editable (`uv pip install -e ".[dev]"`) → instal slash commands (`superclaude install`) → verifikasi instalasi (`superclaude doctor`).

Opsi `install.sh`: `--yes` (non-interaktif), `--help`.

### Mode Development

```bash
make install    # uv pip install -e ".[dev]"
make verify     # verifikasi instalasi (package, plugin, health)
make test       # uv run pytest
make doctor     # uv run superclaude doctor
```

---

## Cara Penggunaan

### CLI

```bash
superclaude --version
superclaude version

# Instal slash commands ke ~/.claude/commands/sc
superclaude install
superclaude install --force
superclaude install --list
superclaude install --target /custom/path

# Update commands ke versi terbaru
superclaude update

# Instal skill
superclaude install-skill pm-agent
superclaude install-skill pm-agent --target ~/.claude/skills --force

# MCP servers
superclaude mcp --list
superclaude mcp --servers tavily --servers context7
superclaude mcp --scope project
superclaude mcp --dry-run

# Health check
superclaude doctor
superclaude doctor --verbose
```

### Pytest Plugin

Plugin terdaftar otomatis via entry point `[project.entry-points.pytest11]` dan tersedia setelah instalasi.

**Fixtures**: `confidence_checker`, `self_check_protocol`, `reflexion_pattern`, `token_budget`, `pm_context`

**Markers**: `unit`, `integration`, `hallucination`, `performance`, `confidence_check`, `self_check`, `reflexion`, `complexity`

```python
@pytest.mark.confidence_check
def test_feature(confidence_checker):
    """Pre-execution confidence check - skips if < 70%"""
    context = {"test_name": "test_feature", "has_official_docs": True}
    assert confidence_checker.assess(context) >= 0.7

@pytest.mark.self_check
def test_implementation(self_check_protocol):
    """Post-implementation validation with evidence"""
    implementation = {"code": "...", "tests": [...]}
    passed, issues = self_check_protocol.validate(implementation)
    assert passed, f"Validation failed: {issues}"

@pytest.mark.complexity("medium")  # simple: 200, medium: 1000, complex: 2500
def test_with_budget(token_budget):
    assert token_budget.limit == 1000
```

### Perintah Make

```bash
make install         # Instal editable dengan dev dependencies
make test            # Jalankan test suite
make test-plugin     # Test pytest plugin auto-discovery
make doctor          # Health check
make verify          # Verifikasi instalasi
make lint            # ruff check
make format          # ruff format
make clean           # Hapus build artifacts
make build-plugin    # Build plugin artefacts ke dist/
make sync-plugin-repo # Sync artefacts ke ../SuperClaude_Plugin
make uninstall-legacy # Hapus file SuperClaude lama dari ~/.claude
make translate       # Terjemahkan README ke Chinese & Japanese
make help            # Tampilkan bantuan
```

### Environment Variables

Dari `.env.example`: `PYPI_API_TOKEN`, `TEST_PYPI_API_TOKEN` (untuk publishing PyPI/CI-CD).

---

## Arsitektur

```
SuperClaude_Framework/
├── src/superclaude/          # Python package
│   ├── cli/                  # main.py, doctor.py, install_commands.py, install_mcp.py, install_skill.py
│   ├── pm_agent/             # confidence.py, self_check.py, reflexion.py, token_budget.py
│   ├── execution/            # parallel.py, reflection.py, self_correction.py
│   ├── commands/             # 30 definisi slash command (.md)
│   ├── agents/               # 20 definisi agent (.md)
│   ├── modes/                # 7 behavioral modes (.md)
│   ├── skills/               # Skill installable
│   ├── hooks/                # Hook definitions
│   ├── mcp/                  # Konfigurasi MCP server
│   ├── core/                 # Core utilities
│   ├── __init__.py           # Public API: ConfidenceChecker, SelfCheckProtocol, ReflexionPattern
│   ├── __version__.py
│   └── pytest_plugin.py      # Auto-loaded pytest integration
├── plugins/superclaude/      # Exported plugin artefacts (v5.0 - belum aktif)
│   ├── agents/, commands/, core/, hooks/, mcp/, modes/, scripts/, skills/
│   └── .claude-plugin/
├── skills/confidence-check/  # confidence.ts, SKILL.md
├── .claude/                  # settings.json, skills/confidence-check
├── scripts/                  # ab_test_workflows.py, analyze_workflow_metrics.py,
│                             # build_superclaude_plugin.py, cleanup.sh, publish.sh,
│                             # sync_from_framework.py, uninstall_legacy.sh
├── tests/                    # Test suite (unit/, integration/)
└── docs/                     # Dokumentasi
```

**Entry points** (dari `pyproject.toml`):
- CLI: `superclaude = "superclaude.cli.main:main"`
- Pytest plugin: `superclaude = "superclaude.pytest_plugin"`

> Catatan: TypeScript plugin system (`.claude-plugin/`, marketplace) direncanakan untuk v5.0 (issue #419) dan belum aktif.

---

## Metadata Paket

### Python (`pyproject.toml`)

- **Nama**: `superclaude`
- **Versi**: 4.3.1
- **Deskripsi**: AI-enhanced development framework for Claude Code - pytest plugin with optional skills
- **Requires-Python**: >=3.10
- **Dependencies**: `pytest>=7.0.0`, `click>=8.0.0`, `rich>=13.0.0`
- **Optional dev**: `pytest-cov>=4.0.0`, `pytest-benchmark>=4.0.0`, `scipy>=1.10.0`, `black>=22.0`, `ruff>=0.1.0`, `mypy>=1.0`
- **Optional test**: `pytest>=7.0.0`, `pytest-cov>=4.0.0`, `scipy>=1.10.0`
- **Authors**: Kazuki Nakai; NomenAK (anton.knoery@gmail.com); Mithun Gowda B (mithungowda.b7411@gmail.com)

### NPM Wrapper (`package.json`)

- **Nama**: `@bifrost_inc/superclaude`
- **Versi**: 4.3.1
- **Deskripsi**: Official Node.js wrapper for the Python SuperClaude package
- **Engines**: Node.js >=16
- **Scripts**: `postinstall` (`node ./bin/install.js`), `update` (`node ./bin/update.js`), `lint`, `test`

---

## Kontribusi

Panduan kontribusi tersedia di `CONTRIBUTING.md` dan `AGENTS.md`.

**Poin utama dari `AGENTS.md`:**

- **Struktur**: `src/superclaude/` berisi package Python dan entrypoint pytest plugin; `tests/` berisi suite integrasi/unit; `skills/` menyimpan runtime skills; `commands/` mendokumentasikan scripted Claude commands.
- **Build/Test**: `make install`, `make test`, `make doctor`/`make verify`, `make lint`, `make format`.
- **Gaya kode**: Python 4-space indent, Black line length 88, Ruff `E,F,I,N,W`; snake_case untuk modul/fungsi, PascalCase untuk class; nama file test `test_*.py`; marker pytest eksplisit.
- **Testing**: default `make test`; gunakan `uv run pytest -m unit` untuk scope pengembangan; tambahkan integration coverage di `tests/test_pytest_plugin.py` saat mengubah CLI/plugin startup.
- **Commit/PR**: ikuti Conventional Commits (`feat:`, `fix:`, `refactor:`); jalankan `make lint`, `make format`, `make test` sebelum PR; referensikan issue (`Closes #123`); tag reviewer di `CODEOWNERS`.
- **Plugin deployment**: `make build-plugin`, `make sync-plugin-repo`; validasi dengan `make test-plugin`.

**Aturan absolut dari `PLANNING.md`:**

- Selalu gunakan **UV** untuk operasi Python (`uv run pytest`, bukan `python -m pytest`).
- Semua fitur baru wajib memiliki test.
- Gunakan conventional commits.
- Jangan commit `__pycache__/`, `*.pyc`, `.venv/`, file pribadi, atau API keys/secrets.

**CODEOWNERS**: `* @NomenAK @mithun50`

---

## Lisensi

MIT License — Copyright (c) 2024 SuperClaude Framework Contributors. Lihat file [`LICENSE`](LICENSE) untuk teks lengkap.

---

## Kontak & Tautan

- **Homepage / GitHub**: https://github.com/SuperClaude-Org/SuperClaude_Framework
- **Bug Tracker**: https://github.com/SuperClaude-Org/SuperClaude_Framework/issues
- **Documentation**: https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/main/README.md
- **Author (NPM)**: SuperClaude Org — https://github.com/SuperClaude-Org
- **Funding**: https://github.com/sponsors/NomenAK
- **Security Contact**: anton.knoery@gmail.com (lihat `SECURITY.md`)

---

## Badges

Tidak dapat dipastikan dari kode sumber — tidak ada badge yang didefinisikan dalam materi yang diberikan.