# Kimi CLI (Python) — Diarsipkan

[![Status: Inactive](https://img.shields.io/badge/status-inactive-lightgrey)](#status-proyek)
[![Python](https://img.shields.io/badge/python-%3E%3D3.12-blue)](#prasyarat)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green)](#lisensi)
[![PyPI](https://img.shields.io/badge/ecosystem-PyPI-informational)](#metadata-paket)

> **Proyek ini sudah diarsipkan dan tidak lagi dirawat.** Tidak ada versi Kimi CLI (Python), `kosong`, `pykaos`, atau `kimi-sdk` yang menerima pembaruan keamanan. Pengguna sangat disarankan bermigrasi ke [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code). Lihat [panduan migrasi](https://moonshotai.github.io/kimi-code/en/guides/migration).

## Status proyek

Metadata paket menandai repositori ini sebagai `Development Status :: 7 - Inactive`. Paket `kimi-code` di dalam repositori ini juga hanya paket PyPI lama (legacy), **bukan** Kimi Code CLI yang baru.

## Deskripsi

Kimi Code CLI (sebelumnya Kimi CLI) adalah agen CLI berbasis Python untuk alur kerja rekayasa perangkat lunak. Repositori ini adalah monorepo (workspace `uv`) yang berisi aplikasi CLI beserta beberapa pustaka pendukungnya.

## Fitur utama

- **Shell UI interaktif** — pengalaman interaktif bawaan (TUI) dengan mode perintah shell dan autocomplete slash command.
- **Beberapa mode UI** — `shell`, `print`, `acp`, dan `wire` (di bawah `src/kimi_cli/ui/`).
- **Server ACP** — mode server untuk integrasi IDE (Agent Client Protocol).
- **Pemuatan tool MCP** — tool MCP dimuat melalui `fastmcp`.
- **Tool bawaan** — agent, shell, file, web, todo, background, dmail, think, dan plan.
- **Spesifikasi agen berbasis YAML** — dapat `extend` agen dasar, memilih tool lewat import path, dan mendaftarkan tipe subagen bawaan.
- **Subagen** — instans subagen disimpan terpisah di direktori sesi dan dapat dilanjutkan dengan `agent_id`.
- **Slash command dan skill** — skill standar terdaftar sebagai `/skill:<nama-skill>`, skill flow sebagai `/flow:<nama-skill>`.
- **Sistem persetujuan (approval)** — permintaan persetujuan diteruskan ke UI Shell/Web lewat wire stream.
- **Kompaksi konteks** — percakapan dikompaksi saat diperlukan.
- **Antarmuka web dan visualisasi** — frontend `web/` dan `vis/` (React + Vite) dengan backend FastAPI.
- **Autentikasi OAuth** — modul `auth` dan `mcp_oauth.py` tersedia pada struktur kode.

## Prasyarat

- Python **>= 3.12** (konfigurasi pengecekan tipe memakai 3.14).
- [`uv`](https://docs.astral.sh/uv/) untuk manajemen paket dan build.
- Node.js dan `npm` hanya diperlukan untuk pengembangan/build frontend `web` dan `vis`.

## Instalasi

Nama paket di PyPI adalah `kimi-cli` (versi `1.52.0`), dan menyediakan perintah `kimi` serta `kimi-cli`. Perintah instalasi untuk pengguna akhir tidak tercantum secara eksplisit dalam materi; secara umum untuk paket PyPI:

```bash
pip install kimi-cli
```

Repositori juga memiliki `scripts/install.sh` dan `scripts/install.ps1`, tetapi isinya tidak dapat dipastikan dari materi yang diberikan.

### Instalasi untuk pengembangan

```bash
make prepare
```

Perintah ini mengunduh dependensi, memasang git hooks (`prek`), dan menjalankan `uv sync --frozen --all-extras --all-packages`.

## Cara penggunaan

Jalankan CLI dengan salah satu entry point berikut:

```bash
kimi
kimi-cli
```

Contoh dari `Makefile` — menjalankan skill secara non-interaktif:

```bash
uv run kimi --yolo --prompt /skill:gen-changelog
uv run kimi --yolo --prompt /skill:gen-docs
```

Konfigurasi pengguna berada di `~/.kimi/config.toml`; log, sesi, dan konfigurasi MCP juga disimpan di `~/.kimi/`.

Flag CLI lengkap (mode UI, spesifikasi agen, konfigurasi, MCP) tidak dapat dipastikan dari materi yang diberikan.

### Menjalankan backend dan frontend (pengembangan)

```bash
make web-back    # backend web (uvicorn, port 5494)
make web-front   # frontend web (vite)
make vis-back    # backend vis (uvicorn, port 5495)
make vis-front   # frontend vis (vite)
```

## Arsitektur

```
.
├── src/kimi_cli/     # Aplikasi utama (CLI, soul, tools, ui, wire, acp, web, vis, ...)
├── packages/
│   ├── kosong/       # Lapisan abstraksi LLM
│   ├── kaos/         # Paket PyPI "pykaos": abstraksi interaksi dengan OS
│   └── kimi-code/    # Paket PyPI legacy (diarsipkan)
├── sdks/kimi-sdk/    # SDK Python ringan untuk Kimi API
├── web/              # Frontend web (React + Vite)
├── vis/              # Frontend visualisasi (React + Vite)
├── klips/            # Kimi Code CLI Improvement Proposals
├── scripts/          # Skrip build, rilis, dan utilitas
├── tests_ai/         # Tes berbasis AI
├── tests_e2e/        # Tes end-to-end
└── .agents/skills/   # Skill untuk alur kerja repositori
```

Alur utama:

1. **Entry CLI** — `src/kimi_cli/cli/__init__.py` (Typer) mengurai flag dan meneruskan ke `KimiCLI` di `src/kimi_cli/app.py`.
2. **Setup runtime** — `KimiCLI.create` memuat konfigurasi, memilih model/provider, membangun `Runtime`, memuat spesifikasi agen, memulihkan `Context`, lalu membuat `KimiSoul`.
3. **Loop inti** — `KimiSoul` (`soul/kimisoul.py`) menerima input, menangani slash command, memanggil LLM lewat `kosong`, menjalankan tool, dan melakukan kompaksi.
4. **UI dan Wire** — `run_soul` menghubungkan `KimiSoul` ke `Wire` sehingga UI dapat menerima event secara streaming.

### Paket dalam workspace

| Paket | Versi | Deskripsi |
|---|---|---|
| `kimi-cli` | 1.52.0 | Aplikasi CLI (diarsipkan) |
| `kimi-code` | 1.52.0 | Paket PyPI legacy, bukan Kimi Code CLI yang baru |
| `kosong` | 0.56.0 | Lapisan abstraksi LLM untuk aplikasi agen AI modern |
| `pykaos` | 0.9.0 | Abstraksi interaksi OS; operasi file dan perintah dapat dialihkan antara lokal dan remote via SSH |
| `kimi-sdk` | 0.2.1 | SDK Python ringan untuk Kimi API |

## Metadata paket

- **Nama:** `kimi-cli`
- **Versi:** `1.52.0`
- **Python:** `>=3.12`
- **Build backend:** `uv_build`
- **Entry point:** `kimi`, `kimi-cli` → `kimi_cli.__main__:main`
- **Tautan:** [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code), [Migration Guide](https://moonshotai.github.io/kimi-code/en/guides/migration), [Source](https://github.com/MoonshotAI/kimi-cli)

### Dependensi utama

`agent-client-protocol==0.8.0`, `aiofiles`, `aiohttp==3.13.3`, `typer==0.21.1`, `kosong[contrib]==0.56.0`, `loguru`, `prompt-toolkit==3.0.52`, `pillow==12.2.0`, `pyyaml==6.0.3`, `rich==14.2.0`, `ripgrepy==2.2.0`, `streamingjson==0.0.5`, `trafilatura==2.0.0`, `lxml==6.0.2`, `tenacity==9.1.2`, `fastmcp==3.2.4`, `pydantic==2.12.5`, `httpx[socks]==0.28.1`, `pykaos==0.9.0`, `tomlkit==0.14.0`, `jinja2==3.1.6`, `fastapi`, `uvicorn[standard]`, `scalar-fastapi`, `websockets`, `keyring`, `setproctitle`.

Dependensi bersyarat: `batrachian-toad==0.5.23` (Python >= 3.14) dan `pyobjc-framework-cocoa` (macOS).

## Panduan kontribusi

Proyek ini diarsipkan, sehingga kontribusi baru kemungkinan tidak diproses. Aturan pengembangan yang tercatat di `AGENTS.md`:

```bash
make format      # format otomatis (ruff)
make check       # lint dan pengecekan tipe (ruff, pyright, ty)
make test        # seluruh test suite
make ai-test     # test suite dengan Kimi Code CLI
make build       # build paket Python
make build-bin   # build executable mandiri (PyInstaller)
```

- Panjang baris maksimum 100; lint dengan `ruff` (aturan E, F, UP, B, SIM, I).
- Tes memakai `pytest` + `pytest-asyncio`.
- Pesan commit mengikuti Conventional Commits: `<type>(<scope>): <subject>` dengan tipe `feat`, `fix`, `test`, `refactor`, `chore`, `style`, `docs`, `perf`, `build`, `ci`, `revert`.
- Versi memakai skema *minor-bump-only*: patch selalu `0`.

Detail lain ada di `CONTRIBUTING.md`, namun isinya tidak termasuk dalam materi yang diberikan.

## Keamanan

Proyek ini tidak menerima pembaruan keamanan. Untuk kerentanan pada Kimi Code CLI, ikuti [kebijakan keamanannya](https://github.com/MoonshotAI/kimi-code/security/policy). Kerentanan yang hanya memengaruhi proyek arsip ini tidak akan diperbaiki. Jika masalah juga memengaruhi Kimi Code CLI atau layanan Moonshot AI lainnya, laporkan secara privat atau melalui email ke code@moonshot.ai dengan subjek berawalan "[security]".

## Lisensi

Dilisensikan di bawah [Apache License 2.0](LICENSE). Lihat juga [NOTICE](NOTICE): proyek ini memuat atau memakai ulang kode berlisensi Apache 2.0 dari OpenAI Codex (`src/kimi_cli/skills/skill-creator/SKILL.md`).

## Kontak

Hak cipta 2025 Moonshot AI. Kontak keamanan: code@moonshot.ai. Informasi penulis lain tidak dapat dipastikan dari kode sumber.