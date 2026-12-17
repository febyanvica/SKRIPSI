# Kimi CLI

> ⚠️ **PERINGATAN: Proyek ini telah diarsipkan dan tidak lagi dipelihara.**  
> Kami sangat menyarankan untuk bermigrasi ke [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code).  
> Lihat [Panduan Migrasi](https://moonshotai.github.io/kimi-code/en/guides/migration) untuk informasi lebih lanjut.  
> *Tidak ada versi dari Kimi CLI (Python), kosong, pykaos, atau kimi-sdk yang menerima pembaruan keamanan.*

![Python](https://img.shields.io/badge/Python-%3E%3D3.12-blue)
![Status](https://img.shields.io/badge/Status-Archived%20%2F%20Inactive-red)
![License](https://img.shields.io/badge/License-Apache%202.0-green)

## Deskripsi Proyek

Kimi CLI adalah agen CLI berbasis Python yang dirancang untuk alur kerja rekayasa perangkat lunak. Proyek ini mendukung antarmuka shell interaktif, mode server ACP (Agent Client Protocol) untuk integrasi IDE, serta pemuatan alat melalui MCP (Model Context Protocol). 

Proyek ini berfungsi sebagai monorepo yang juga mencakup paket pustaka pendukung seperti `kosong` (lapisan abstraksi LLM), `pykaos` (abstraksi interaksi sistem operasi/SSH), dan `kimi-sdk`.

## Prasyarat

- **Python**: >= 3.12 (perkakas pengujian dikonfigurasi untuk Python 3.14)
- **Manajemen Paket**: `uv` (disarankan untuk sinkronisasi dependensi dan build)
- **Node.js & npm**: Diperlukan untuk pengembangan dan build antarmuka web (`web`) serta visualizer (`vis`).

## Instalasi

Untuk menyiapkan lingkungan pengembangan dan menyinkronkan semua dependensi workspace:

```bash
# Sinkronisasi dependensi untuk semua paket workspace dan pasang hook git
make prepare

# Atau secara manual menggunakan uv
uv sync --frozen --all-extras --all-packages
```

Untuk membangun paket distribusi (sdist dan wheel):

```bash
make build
```

Untuk membangun biner standalone menggunakan PyInstaller:

```bash
make build-bin      # Mode satu file (one-file)
make build-bin-onedir # Mode satu direktori (one-dir)
```

## Cara Penggunaan

Setelah diinstal, CLI dapat dipanggil menggunakan salah satu dari perintah berikut:

```bash
kimi --help
# atau
kimi-cli --help
```

**Contoh penggunaan fitur setup platform:**
Perintah ini akan memandu Anda melalui pemilihan platform, pemasukan API key, dan pemilihan model:
```bash
kimi setup
```

**Menjalankan server UI Web (untuk pengembangan):**
```bash
make web-back   # Menjalankan backend web dengan uvicorn (port 5494)
make web-front  # Menjalankan frontend web dengan vite
```

**Menjalankan server Visualizer (untuk pengembangan):**
```bash
make vis-back   # Menjalankan backend visualizer dengan uvicorn (port 5495)
make vis-front  # Menjalankan frontend visualizer dengan vite
```

## Fitur Utama

- **Agen CLI Interaktif**: Antarmuka shell (TUI) default dengan dukungan autocomplete untuk perintah slash (`/`).
- **Integrasi MCP**: Pemuatan dan manajemen alat Model Context Protocol melalui `fastmcp`.
- **Mode Server ACP**: Dukungan untuk integrasi langsung dengan IDE.
- **Sistem Sub-agen**: Kemampuan untuk membuat, menjadwalkan, dan melanjutkan instance sub-agen secara persisten.
- **Antarmuka Web & Visualizer**: Menyediakan Web UI dan Agent Tracing Visualizer berbasis React/Vite untuk memantau dan berinteraksi dengan sesi agen.
- **Manajemen Persetujuan (Approvals)**: Sistem persetujuan tindakan yang dapat diintegrasikan ke dalam alur UI Shell atau Web.
- **Skills & Flow**: Dukungan untuk keterampilan (skills) yang dapat diperluas melalui direktori `.agents/skills`.

## Arsitektur

Berdasarkan struktur kode sumber, arsitektur utama terdiri dari:

- **Entrypoint CLI**: `src/kimi_cli/cli/` (menggunakan Typer) yang meneruskan eksekusi ke `KimiCLI` di `src/kimi_cli/app.py`.
- **Runtime & Aplikasi**: `KimiCLI.create` memuat konfigurasi, memilih model/provider, membangun `Runtime`, memuat spesifikasi agen, dan menginisialisasi `KimiSoul`.
- **Spesifikasi Agen**: File YAML di `src/kimi_cli/agents/` yang memuat prompt sistem dan konfigurasi alat.
- **Perkakas (Tooling)**: `src/kimi_cli/soul/toolset.py` memuat dan menjalankan alat. Alat bawaan berada di `src/kimi_cli/tools/`, sedangkan alat MCP dimuat secara dinamis.
- **Loop Inti**: `src/kimi_cli/soul/kimisoul.py` menangani loop agen utama, memproses input, memanggil LLM (melalui `kosong`), dan menjalankan alat.
- **UI & Wire**: `src/kimi_cli/ui/` (shell/print/acp/wire) mengonsumsi pesan dari `Wire` (`src/kimi_cli/wire/`) untuk merender antarmuka pengguna.
- **Pustaka Pendukung**: 
  - `packages/kosong`: Lapisan abstraksi LLM untuk aplikasi agen AI modern.
  - `packages/kaos` (pykaos): Lapisan abstraksi untuk interaksi agen dengan sistem operasi (lokal atau via SSH).

## Panduan Kontribusi & Pengembangan

Proyek ini menggunakan serangkaian perintah `make` untuk menjaga konsistensi kode:

```bash
make format   # Memformat semua paket workspace dengan ruff dan biome
make check    # Menjalankan linting dan pemeriksaan tipe (ruff, pyright, ty, biome, tsc)
make test     # Menjalankan semua suite pengujian (pytest + pytest-asyncio)
make ai-test  # Menjalankan suite pengujian AI dengan Kimi Code CLI
```

**Konvensi Commit**: Menggunakan format *Conventional Commits*:
```
<type>(<scope>): <subject>
```
Jenis yang diizinkan: `feat`, `fix`, `test`, `refactor`, `chore`, `style`, `docs`, `perf`, `build`, `ci`, `revert`.

**Penentuan Versi**: Proyek mengikuti skema **minor-bump-only** (`MAJOR.MINOR.PATCH`). Versi PATCH selalu `0`. Versi MINOR dinaikkan untuk perubahan apa pun (fitur baru, perbaikan bug, dll.). Versi MAJOR hanya diubah melalui keputusan manual eksplisit.

## Metadata Paket

- **Nama Paket**: `kimi-cli`
- **Versi**: `1.52.0`
- **Status Pengembangan**: Inactive (Development Status :: 7 - Inactive)
- **Dependensi Utama**: 
  `agent-client-protocol`, `aiofiles`, `aiohttp`, `typer`, `kosong[contrib]`, `loguru`, `prompt-toolkit`, `pillow`, `pyyaml`, `rich`, `ripgrepy`, `streamingjson`, `trafilatura`, `lxml`, `tenacity`, `fastmcp`, `pydantic`, `httpx[socks]`, `pykaos`, `tomlkit`, `jinja2`, `fastapi`, `uvicorn[standard]`, `scalar-fastapi`, `websockets`, `keyring`, `setproctitle`.
- **Dependensi Pengembangan**: `pyinstaller`, `inline-snapshot`, `pyright`, `ty`, `pytest`, `pytest-asyncio`, `ruff`.
- **Sistem Build**: `uv_build`

## Lisensi

Proyek ini dilisensikan di bawah **Apache License, Version 2.0**.  
Copyright © 2025 Moonshot AI.

Proyek ini berisi atau menggunakan kembali kode yang dilisensikan di bawah lisensi Apache 2.0 dari proyek berikut:
- OpenAI Codex (https://github.com/openai/codex)

## Kontak

- **Pengembang/Pemilik Hak Cipta**: Moonshot AI (https://www.moonshot.ai/)
- **Laporan Keamanan**: Untuk kerentanan yang memengaruhi Kimi Code CLI atau layanan Moonshot AI lainnya, laporkan secara pribadi melalui saluran keamanan resmi atau kirim email ke code@moonshot.ai dengan subjek "[security]".