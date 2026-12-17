# SuperClaude Framework

Kerangka kerja pengembangan berbasis AI untuk Claude Code: sebuah plugin pytest dengan sistem *skills* opsional, ditambah kumpulan perintah slash, agen, dan mode perilaku untuk Claude Code.

[![Lisensi: MIT](https://img.shields.io/badge/Lisensi-MIT-blue.svg)](LICENSE)

- **Versi saat ini:** 4.3.1
- **Paket PyPI:** `superclaude`
- **Pembungkus NPM:** `@bifrost_inc/superclaude` (pembungkus Node.js untuk paket Python)
- **Status pengembangan:** Beta (sesuai *classifier* di `pyproject.toml`)

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Penggunaan CLI](#penggunaan-cli)
- [Perintah Slash, Agen, dan Mode](#perintah-slash-agen-dan-mode)
- [Plugin pytest](#plugin-pytest)
- [Pola Inti PM Agent](#pola-inti-pm-agent)
- [Eksekusi Paralel](#eksekusi-paralel)
- [Struktur Proyek](#struktur-proyek)
- [Pengembangan](#pengembangan)
- [Dokumentasi Lain](#dokumentasi-lain)
- [Kontribusi dan Keamanan](#kontribusi-dan-keamanan)
- [Lisensi](#lisensi)

## Fitur Utama

- **Perintah slash untuk Claude Code**: 30 perintah (misalnya `/sc:pm`, `/sc:research`, `/sc:implement`, `/sc:index-repo`) yang dipasang ke `~/.claude/commands/sc/`.
- **Agen spesialis**: 20 agen (misalnya `@pm-agent`, `@system-architect`, `@deep-research`) yang dipasang ke `~/.claude/agents/`.
- **7 mode perilaku**: Brainstorming, Business Panel, Deep Research, Introspection, Orchestration, Task Management, dan Token Efficiency.
- **Plugin pytest** yang dimuat otomatis, berisi *fixture* dan *marker* khusus.
- **Pola PM Agent**: `ConfidenceChecker`, `SelfCheckProtocol`, dan `ReflexionPattern`.
- **Eksekusi paralel** dengan pola *Wave → Checkpoint → Wave*.
- **Skills** yang dapat dipasang ke `~/.claude/skills/` (misalnya `confidence-check`).
- **Integrasi server MCP** melalui perintah `superclaude mcp`.

## Prasyarat

- Python **3.10 atau lebih baru**
- Dependensi runtime: `pytest>=7.0.0`, `click>=8.0.0`, `rich>=13.0.0`
- [UV](https://github.com/astral-sh/uv) untuk alur kerja pengembangan dan skrip `install.sh`
- Node.js `>=16` (hanya bila memakai pembungkus NPM)

## Instalasi

### Via pipx (disarankan dalam dokumentasi proyek)

```bash
pipx install superclaude && superclaude install
```

### Via skrip `install.sh` (dari repositori Git)

Skrip ini memeriksa prasyarat (Python 3.10+, UV), memasang paket dalam mode *editable*, memasang 30 perintah slash, lalu memverifikasi instalasi.

```bash
./install.sh            # Instalasi interaktif
./install.sh --yes      # Non-interaktif (jawab "ya" otomatis)
./install.sh --help     # Tampilkan bantuan
```

### Via NPM

Paket `@bifrost_inc/superclaude` adalah pembungkus Node.js untuk paket Python. Skrip `postinstall` menjalankan `node ./bin/install.js`. Detail perilaku pembungkus ini: Tidak dapat dipastikan dari kode sumber.

### Via Plugin Claude Code

Direktori `plugins/superclaude/` berisi artefak plugin yang diekspor untuk distribusi. Panduan langkah demi langkah tersedia di [PLUGIN_INSTALL.md](PLUGIN_INSTALL.md) (ditulis dalam bahasa Jepang).

### Verifikasi

```bash
superclaude doctor
superclaude version
```

## Penggunaan CLI

Titik masuk CLI adalah `superclaude` (`superclaude.cli.main:main`, berbasis Click).

| Perintah | Fungsi |
|---|---|
| `superclaude install` | Memasang perintah slash ke `~/.claude/commands/sc` dan agen ke `~/.claude/agents/`. |
| `superclaude update` | Memasang ulang perintah dan agen agar sesuai versi paket (setara `install --force`). |
| `superclaude mcp` | Memasang dan mengelola server MCP untuk Claude Code. |
| `superclaude install-skill <nama>` | Memasang sebuah skill ke `~/.claude/skills`. |
| `superclaude doctor` | Memeriksa kesehatan instalasi (plugin pytest, skills, berkas konfigurasi). |
| `superclaude version` | Menampilkan versi SuperClaude. |

### Opsi `install`

| Opsi | Keterangan |
|---|---|
| `--target PATH` | Direktori instalasi (bawaan: `~/.claude/commands/sc`). |
| `--force` | Pasang ulang bila perintah sudah ada. |
| `--list` | Daftar perintah dan agen yang tersedia tanpa memasang. |

```bash
superclaude install
superclaude install --force
superclaude install --list
superclaude install --target /custom/path
```

### Opsi `mcp`

| Opsi | Keterangan |
|---|---|
| `--servers`, `-s` | Server MCP tertentu yang akan dipasang (dapat diulang). |
| `--list` | Daftar server MCP yang tersedia. |
| `--scope` | Cakupan instalasi: `local`, `project`, atau `user` (bawaan: `user`). |
| `--dry-run` | Tampilkan apa yang akan dipasang tanpa memasang. |

```bash
superclaude mcp --list
superclaude mcp --servers tavily --servers context7
superclaude mcp --scope project
superclaude mcp --dry-run
```

### Opsi lain

```bash
superclaude install-skill pm-agent
superclaude install-skill pm-agent --target ~/.claude/skills --force
superclaude doctor --verbose
```

## Perintah Slash, Agen, dan Mode

Setelah `superclaude install`, perintah berikut tersedia di Claude Code (contoh):

| Perintah | Keterangan |
|---|---|
| `/sc:pm` | Mengaktifkan PM Agent. |
| `/sc:research` | Riset mendalam. |
| `/sc:implement` | Alur implementasi. |
| `/sc:index-repo` | Pengindeksan repositori. |

Daftar lengkap 30 perintah dan 20 agen dapat dilihat dengan `superclaude install --list`.

**Mode perilaku** (7): Brainstorming, Business Panel, Deep Research, Introspection, Orchestration, Task Management, Token Efficiency.

> **Catatan:** Sistem plugin TypeScript direncanakan untuk v5.0 (belum tersedia).

## Plugin pytest

Plugin terdaftar lewat *entry point* `pytest11` di `pyproject.toml` (`superclaude = "superclaude.pytest_plugin"`) sehingga otomatis aktif setelah instalasi.

**Fixture:** `confidence_checker`, `self_check_protocol`, `reflexion_pattern`, `token_budget`, `pm_context`.

**Marker otomatis:** tes di folder `/unit/` ditandai `unit`, tes di `/integration/` ditandai `integration`.

**Marker yang terdaftar di `pyproject.toml`:** `unit`, `integration`, `hallucination`, `performance`, `confidence_check`, `self_check`, `reflexion`, `complexity`.

Contoh:

```python
@pytest.mark.confidence_check
def test_feature(confidence_checker):
    """Pre-execution confidence check - skips if < 70%"""
    context = {"test_name": "test_feature", "has_official_docs": True}
    assert confidence_checker.assess(context) >= 0.7
```

## Pola Inti PM Agent

Berada di `src/superclaude/pm_agent/`.

1. **ConfidenceChecker** (`confidence.py`): penilaian keyakinan sebelum eksekusi. Keyakinan ≥90% untuk melanjutkan, 70–89% menyajikan alternatif, <70% mengajukan pertanyaan.
2. **SelfCheckProtocol** (`self_check.py`): validasi berbasis bukti setelah implementasi, tanpa spekulasi.
3. **ReflexionPattern** (`reflexion.py`): pembelajaran dari kesalahan dan pencegahan, termasuk pencocokan pola lintas sesi.

Modul `token_budget.py` mengelola anggaran token; menurut `PROJECT_INDEX.md`, tingkatnya adalah Simple (200), Medium (1.000), dan Complex (2.500).

API publik yang diekspor oleh `superclaude`: `ConfidenceChecker`, `SelfCheckProtocol`, `ReflexionPattern`.

## Eksekusi Paralel

`src/superclaude/execution/parallel.py` menerapkan pola **Wave → Checkpoint → Wave** dengan analisis dependensi otomatis. Contoh: [baca berkas secara paralel] → analisis → [edit berkas secara paralel]. Dokumentasi proyek menyatakan pola ini sekitar 3,5x lebih cepat daripada eksekusi berurutan.

Modul lain di `execution/`: `reflection.py` dan `self_correction.py`.

## Struktur Proyek

```
src/superclaude/
├── __init__.py          # API publik
├── __version__.py
├── pytest_plugin.py     # Integrasi pytest otomatis
├── pm_agent/            # confidence, self_check, reflexion, token_budget
├── execution/           # parallel, reflection, self_correction
├── cli/                 # main, doctor, install_commands, install_mcp, install_skill
├── commands/            # Definisi perintah slash (.md)
├── agents/              # Definisi agen (.md)
├── modes/               # Mode perilaku (.md)
├── skills/              # Skills yang dapat dipasang
├── hooks/               # Definisi hook Claude Code
├── mcp/                 # Konfigurasi server MCP
├── core/                # Utilitas inti
└── scripts/
plugins/superclaude/     # Artefak plugin untuk distribusi
skills/confidence-check/ # SKILL.md dan confidence.ts
scripts/                 # Analisis metrik alur kerja, A/B testing, build plugin, dll.
.claude/                 # Konfigurasi Claude Code (settings.json, skills)
```

## Pengembangan

Proyek ini menggunakan **UV** untuk semua operasi Python (hindari `pip install` dan `python script.py` langsung).

```bash
make install     # uv pip install -e ".[dev]"
make verify      # Verifikasi paket, versi, plugin pytest, dan health check
make test        # uv run pytest
make test-plugin # Uji pemuatan otomatis plugin pytest
make doctor      # uv run superclaude doctor
make lint        # uv run ruff check .
make format      # uv run ruff format .
make clean       # Hapus artefak build
```

Pengujian lebih spesifik:

```bash
uv run pytest tests/pm_agent/ -v
uv run pytest -m confidence_check
uv run pytest --cov=superclaude
```

Pengemasan plugin:

```bash
make build-plugin       # Bangun artefak plugin ke dist/plugins/superclaude
make sync-plugin-repo   # Sinkronkan ke ../SuperClaude_Plugin (atur PLUGIN_REPO=...)
```

Dependensi opsional (`[dev]`): `pytest-cov`, `pytest-benchmark`, `scipy`, `black`, `ruff`, `mypy`. Ekstra `[test]`: `pytest`, `pytest-cov`, `scipy`.

## Dokumentasi Lain

- [CLAUDE.md](CLAUDE.md): panduan untuk Claude Code di repositori ini
- [AGENTS.md](AGENTS.md): arsitektur agen
- [PLANNING.md](PLANNING.md): arsitektur dan aturan mutlak
- [TASK.md](TASK.md): daftar tugas saat ini
- [KNOWLEDGE.md](KNOWLEDGE.md): wawasan yang terkumpul
- [CHANGELOG.md](CHANGELOG.md): riwayat versi
- [PROJECT_INDEX.md](PROJECT_INDEX.md): indeks proyek
- [PLUGIN_INSTALL.md](PLUGIN_INSTALL.md): panduan instalasi plugin

## Kontribusi dan Keamanan

Kontribusi diterima; baca [CONTRIBUTING.md](CONTRIBUTING.md) dan [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Untuk pelaporan kerentanan, lihat [SECURITY.md](SECURITY.md). Laporan bug dan permintaan fitur: [GitHub Issues](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues).

## Penulis

Kazuki Nakai, NomenAK, dan Mithun Gowda B (sesuai `pyproject.toml`).

## Lisensi

[MIT](LICENSE)