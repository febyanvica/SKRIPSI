# SuperClaude Framework

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-4.3.1-orange.svg)](https://github.com/SuperClaude-Org/SuperClaude_Framework)

**SuperClaude Framework** adalah kerangka kerja pengembangan yang ditingkatkan dengan AI untuk Claude Code. Berupa plugin pytest dengan sistem *skills* opsional, kerangka kerja ini mengubah Claude Code menjadi platform pengembangan terstruktur melalui injeksi instruksi perilaku, orkestrasi komponen, dan otomatisasi alur kerja yang sistematis.

## ✨ Fitur Utama

- **Plugin Pytest Otomatis**: Terintegrasi langsung melalui *entry points*, menyediakan *fixtures* dan *markers* khusus (seperti `confidence_check`, `self_check`, `reflexion`, `complexity`) untuk pengujian berbasis bukti.
- **Pola PM Agent**:
  - *ConfidenceChecker*: Penilaian kepercayaan pra-eksekusi (≥90% untuk lanjut, 70-89% sajikan alternatif, <70% ajukan pertanyaan). Menghemat token hingga 25-250x.
  - *SelfCheckProtocol*: Validasi pasca-implementasi berbasis bukti (tanpa spekulasi).
  - *ReflexionPattern*: Pembelajaran dan pencegahan kesalahan lintas sesi.
- **Eksekusi Paralel**: Pola *Wave → Checkpoint → Wave* untuk operasi independen, mencapai percepatan hingga 3.5x lebih cepat dibanding eksekusi sekuensial.
- **Integrasi Claude Code**: Perintah instalasi CLI untuk menyebarkan 30 *slash commands* (`/sc:*`), 20 agen spesialis domain, dan *skills* ke direktori konfigurasi pengguna (`~/.claude/`).
- **Manajemen Server MCP**: Perintah CLI bawaan (`superclaude mcp`) untuk menginstal dan mengelola server MCP (seperti Tavily, Context7, Sequential, Serena, Mindbase).
- **Antarmuka CLI Lengkap**: Perintah untuk instalasi, pembaruan, diagnosis kesehatan (`doctor`), dan manajemen *skills*.

## 📋 Prasyarat

- **Python**: versi 3.10, 3.11, atau 3.12.
- **UV Package Manager**: Sangat direkomendasikan untuk semua operasi Python (instalasi, pengujian, eksekusi).
- **Node.js**: versi >=16 (hanya diperlukan jika menggunakan *wrapper* NPM `@bifrost_inc/superclaude`).
- **Git**: Untuk kloning repositori dan pengembangan.

## 🚀 Instalasi

### Opsi 1: Instalasi Standar (Melalui PyPI)
```bash
# Menggunakan pipx (direkomendasikan)
pipx install superclaude
superclaude install

# Atau menggunakan pip biasa
pip install superclaude
superclaude install
```

### Opsi 2: Mode Pengembangan (Dari Sumber)
```bash
git clone https://github.com/SuperClaude-Org/SuperClaude_Framework.git
cd SuperClaude_Framework

# Menggunakan Makefile (direkomendasikan)
make install

# Atau secara manual dengan UV
uv pip install -e ".[dev]"
```

### Opsi 3: Skrip Instalasi Interaktif
```bash
./install.sh
# Atau untuk mode non-interaktif: ./install.sh --yes
```

Setelah instalasi, verifikasi kesehatan instalasi dengan:
```bash
make verify
# atau
superclaude doctor
```

## 💻 Cara Penggunaan

### Perintah CLI
```bash
# Melihat versi
superclaude --version

# Menginstal perintah slash dan agen ke Claude Code
superclaude install

# Mengelola server MCP (interaktif atau spesifik)
superclaude mcp
superclaude mcp --servers tavily context7

# Memeriksa kesehatan instalasi SuperClaude
superclaude doctor

# Menginstal skill tertentu (misalnya, confidence-check)
superclaude install-skill confidence-check
```

### Integrasi Pytest
Plugin dimuat secara otomatis setelah instalasi paket. Anda dapat menggunakan *markers* dan *fixtures* khusus dalam pengujian Anda:

```python
import pytest

@pytest.mark.confidence_check
def test_fitur_dengan_kepercayaan(confidence_checker):
    context = {"test_name": "test_fitur", "has_official_docs": True}
    assert confidence_checker.assess(context) >= 0.7

@pytest.mark.self_check
def test_validasi_implementasi(self_check_protocol):
    implementasi = {"code": "...", "tests": [...]}
    passed, issues = self_check_protocol.validate(implementasi)
    assert passed, f"Validasi gagal: {issues}"

@pytest.mark.complexity("medium")  # simple: 200, medium: 1000, complex: 2500
def test_dengan_anggaran_token(token_budget):
    assert token_budget.limit == 1000
```

Jalankan pengujian menggunakan UV:
```bash
uv run pytest
uv run pytest -m confidence_check
uv run pytest --cov=superclaude
```

## 🏗️ Arsitektur

Struktur repositori dirancang untuk memisahkan kode sumber inti, plugin, dan pengujian:

```text
SuperClaude_Framework/
├── src/superclaude/          # Paket Python inti
│   ├── cli/                  # Antarmuka baris perintah (main.py, doctor.py, dll.)
│   ├── pm_agent/             # Pola inti (confidence.py, self_check.py, reflexion.py)
│   ├── execution/            # Pola eksekusi (parallel.py, reflection.py)
│   ├── pytest_plugin.py      # Integrasi pytest yang dimuat otomatis
│   ├── agents/               # Definisi agen (20 agen)
│   ├── commands/             # Definisi perintah slash (30 perintah)
│   ├── mcp/                  # Konfigurasi server MCP
│   └── skills/               # Skill yang dapat diinstal
├── plugins/superclaude/      # Sumber plugin untuk distribusi
├── tests/                    # Suite pengujian Python (unit & integrasi)
├── scripts/                  # Alat analisis dan skrip utilitas
├── skills/                   # Skill runtime (mis. confidence-check)
└── docs/                     # Dokumentasi lengkap
```

## 📦 Metadata Paket

- **Nama Paket (PyPI)**: `superclaude`
- **Versi**: 4.3.1
- **Nama Paket (NPM Wrapper)**: `@bifrost_inc/superclaude`
- **Dependensi Utama**: `pytest>=7.0.0`, `click>=8.0.0`, `rich>=13.0.0`
- **Dependensi Pengembangan**: `pytest-cov>=4.0.0`, `pytest-benchmark>=4.0.0`, `scipy>=1.10.0`, `black>=22.0`, `ruff>=0.1.0`, `mypy>=1.0`
- **Sistem Build**: `hatchling` (PEP 517)

## 🤝 Panduan Kontribusi

Kami menyambut kontribusi! Ikuti langkah-langkah berikut:
1. Buat *fork* repositori dan buat *branch* fitur baru (mis. `feature/nama-fitur`).
2. Pastikan semua perubahan memiliki pengujian yang sesuai (`make test`).
3. Jalankan *linter* dan format kode: `make lint` dan `make format`.
4. Gunakan pesan *commit* yang mengikuti standar *Conventional Commits* (mis. `feat:`, `fix:`, `docs:`).
5. Buka *Pull Request* dan pastikan semua pemeriksaan CI berlalu.

Lihat `CONTRIBUTING.md` dan `PLANNING.md` untuk detail arsitektur dan aturan absolut pengembangan.

## 📜 Lisensi

Proyek ini dilisensikan di bawah **MIT License**. Lihat file [LICENSE](LICENSE) untuk detail lebih lanjut.

## 👥 Penulis & Kontak

- **Kazuki Nakai**
- **NomenAK** ([anton.knoery@gmail.com](mailto:anton.knoery@gmail.com))
- **Mithun Gowda B** ([mithungowda.b7411@gmail.com](mailto:mithungowda.b7411@gmail.com))

**Organisasi**: [SuperClaude Org](https://github.com/SuperClaude-Org)  
**Pelacak Masalah**: [GitHub Issues](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues)  
**Dokumentasi**: [GitHub Repository](https://github.com/SuperClaude-Org/SuperClaude_Framework#readme)