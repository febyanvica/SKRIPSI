# memU

[![PyPI](https://img.shields.io/pypi/v/memu-cli)](https://pypi.org/project/memu-cli/)
![Python](https://img.shields.io/badge/python-3.11%20|%203.12%20|%203.13-blue)
![Status](https://img.shields.io/badge/status-beta-orange)
[![License](https://img.shields.io/badge/license-Apache--2.0-green)](LICENSE.txt)

**Personal memory as files — fast retrieval, higher accuracy, lower cost.**

memU adalah lapisan memori jangka panjang untuk agen AI. Memori disimpan sebagai *recall file* dan *resource*, lalu diambil kembali lewat pencarian berbasis embedding. Layanan memU hanya memakai embedding: tidak ada panggilan LLM/chat di dalam layanannya.

Paket ini didistribusikan di PyPI sebagai `memu-cli`.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Konfigurasi](#konfigurasi)
- [Integrasi dengan Agen (Host Adapter)](#integrasi-dengan-agen-host-adapter)
- [Arsitektur](#arsitektur)
- [Telemetri](#telemetri)
- [Metadata Paket](#metadata-paket)
- [Pengembangan dan Kontribusi](#pengembangan-dan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak](#kontak)

## Fitur Utama

- **Pencarian progresif tanpa LLM** — `memu retrieve` melakukan satu kali pencarian embedding atas segmen, file, dan resource.
- **Tiga entry point inti** — `list_all_recall_files`, `progressive_retrieve`, dan `commit_results` pada `MemoryService`.
- **Penyimpanan yang dapat diganti** — `inmemory`, `sqlite`, dan `postgres` (PostgreSQL memerlukan extra `postgres`).
- **Mode `local` dan `cloud`** — jalankan layanan di mesin sendiri, atau teruskan operasi yang sama ke API memU v4.
- **Provider embedding yang dapat dikonfigurasi** — contoh yang disebut di CLI: `openai`, `jina`, `voyage`.
- **Adapter untuk agen** — Codex, Claude Code, Cursor, OpenClaw, Hermes Agent, WorkBuddy, dan pi, masing-masing dengan binary sendiri.
- **Dua seam integrasi** — *record* (menyimpan informasi sesi ke memori) dan *inject* (mengambil memori relevan sebelum menjawab).
- **Alur `memorize`** — mengubah sesi percakapan menjadi job *self-evolve* yang dijalankan sesi agen eksternal, lalu di-commit.
- **Konfigurasi bersama** — satu loader `MEMU_*` dipakai CLI, adapter host, dan pipeline bridging.

## Prasyarat

- Python **3.11** atau lebih baru (diuji dalam klasifikasi untuk 3.11, 3.12, 3.13).
- Sistem operasi: *OS Independent* (menurut metadata paket).
- Mode `local`: kredensial untuk provider embedding yang dipilih (default provider: `openai`).
- Mode `cloud`: API key proyek memU (`MEMU_CLOUD_API_KEY`).
- Opsional: Node.js **>= 18** jika memakai launcher npm.

## Instalasi

### Dari PyPI

```bash
pip install --upgrade memu-cli
```

Gunakan `--upgrade` agar tidak tertinggal di build lama yang tidak memiliki subcommand terbaru (gejalanya: galat `invalid choice`).

Perintah ini memasang `memu` beserta binary adapter host ke `PATH`. Jika memakai uv:

```bash
uv tool install --upgrade memu-cli
```

### Dukungan PostgreSQL (opsional)

```bash
pip install "memu-cli[postgres]"
```

Extra ini menambahkan `pgvector` dan `sqlalchemy[postgresql-psycopgbinary]`.

### Launcher npm

Direktori `npm/` berisi paket npm `memu-cli` (versi 0.2.0), sebuah launcher tipis untuk paket PyPI `memu-cli` yang menyediakan perintah `memu`. Peluncur ini memanggil CLI Python melalui `python -m memu`. Paket tersebut mensyaratkan Node.js `>=18`.

## Cara Penggunaan

Perintah CLI `memu`:

```bash
# Cari konteks dengan pertanyaan bahasa alami (alias: search)
memu retrieve "What are this user's launch preferences?"

# Daftar semua recall file (track memory dan skill)
memu list-files

# Simpan recall file dan resource yang sudah disiapkan dari payload JSON
memu commit results.json
# atau lewat stdin
cat results.json | memu commit -
```

Bentuk payload `memu commit`:

```json
{"recall_files": [...], "resource": [...]}
```

Kunci opsional `user` juga dibaca oleh perintah ini.

### Alur `memorize`

```bash
# 1. Siapkan job self-evolve dari 1–10 file sesi (MemorizeInput JSON, atau "-" untuk stdin)
memu memorize prepare session.json

# 2. Jalankan satu sesi agen eksternal dengan prompt yang dicetak oleh perintah di atas,
#    lalu commit hasilnya
memu memorize commit <run-id>

# Atau buang run tanpa commit
memu memorize discard <run-id>
```

Workspace memorize berada di `~/.memu/developer`.

### Opsi umum

| Opsi | Variabel lingkungan | Keterangan |
| --- | --- | --- |
| `--provider` | `MEMU_EMBED_PROVIDER` | Id provider embedding, mis. `openai`, `jina`, `voyage` |
| `--embed-model` | `MEMU_EMBED_MODEL` | Override model embedding |
| `--base-url` | `MEMU_BASE_URL` | Override base URL API |
| `--api-key` | `MEMU_API_KEY` | Nilai API key atau nama variabel lingkungan |
| `--db` | `MEMU_DB` | Path SQLite, DSN `postgres://`, atau `:memory:` (default `./data/memu.sqlite3`) |
| `--json` | — | Cetak respons JSON mentah |

Opsi di atas berlaku untuk mode lokal dan diabaikan pada mode cloud. Untuk debugging, set `MEMU_DEBUG=1` agar traceback ditampilkan.

## Konfigurasi

Nilai dibaca dengan urutan prioritas:

1. Variabel lingkungan proses.
2. `~/.memu/config.toml` (path dapat diganti dengan `MEMU_CONFIG`). File `config.env` lama dimigrasikan saat pertama diakses.
3. Nilai default, jika ada.

Variabel utama:

| Variabel | Fungsi |
| --- | --- |
| `MEMU_MEMORY_MODE` | `local` (default) atau `cloud` |
| `MEMU_DB` | Penyimpanan mode lokal. Wajib untuk adapter host pada mode lokal |
| `MEMU_EMBED_PROVIDER` | Provider embedding (default `openai`) |
| `MEMU_EMBED_MODEL` | Model embedding |
| `MEMU_EMBED_BATCH_SIZE` | Ukuran batch embedding (bilangan bulat positif) |
| `MEMU_BASE_URL`, `MEMU_API_KEY` | Endpoint dan kunci provider embedding |
| `MEMU_CLOUD_API_KEY` | API key proyek memU (wajib pada mode cloud) |
| `MEMU_CLOUD_BASE_URL` | Default: `https://api.memu.so/api/v4/memory/` |

> Proses *record* dan *inject* harus memakai backend yang sama. Pada mode lokal, DSN dan provider embedding juga harus sama; jika tidak, retrieval dapat mengembalikan hasil kosong.

## Integrasi dengan Agen (Host Adapter)

| Agen | Binary |
| --- | --- |
| Codex | `memu-codex` |
| Claude Code | `memu-claude-code` |
| Cursor (Agent/CLI) | `memu-cursor` |
| OpenClaw | `memu-openclaw` |
| Hermes Agent | `memu-hermes` |
| WorkBuddy | `memu-workbuddy` |
| pi | `memu-pi` |

Panduan pemasangan dikemas di dalam paket dan dicetak oleh binary masing-masing:

```bash
<binary> docs install     # panduan pemasangan
<binary> docs uninstall   # panduan pencopotan
```

Untuk host selain Codex, Claude Code, dan pi, konfigurasi dibuat dengan `<binary> init` (tambahkan `--cloud-api-key <KEY>` untuk mode cloud). Berkas `SKILL.md` di repositori adalah skill untuk agen yang mengarahkan agen tersebut memasang memU.

## Arsitektur

```
src/memu/
├── app/            # MemoryService (composition root) dan entry point agentic
├── database/       # Protokol penyimpanan, factory, backend inmemory/sqlite/postgres
├── embedding/      # Klien embedding dan backend provider
├── hosts/          # Adapter host dan pipeline bridging
├── cli.py          # CLI `memu`
├── cloud.py        # Klien API cloud memU v4
├── env.py          # Konfigurasi bersama MEMU_*
├── config_file.py  # Pembacaan/penulisan config
├── events.py       # Pelaporan event (telemetri)
├── retry.py        # Logika retry
├── trust.py        # Penanganan sertifikat/kepercayaan TLS
└── vector.py       # Perhitungan vektor dan ranking cosine
```

Prinsip utama:

- `MemoryService` adalah *composition root*: konfigurasi, penyimpanan, dan pool klien embedding.
- memU hanya memakai embedding; tidak ada panggilan LLM di layanan.
- Penyimpanan dapat diganti (`inmemory`, `sqlite`, `postgres`) dengan kontrak repositori yang sama.
- Logika spesifik provider berada di `memu.embedding.backends`.

## Telemetri

memU melaporkan sejumlah kecil event siklus hidup (hanya jumlah, tanpa isi): tidak ada teks query, memori, nama recall file, DSN penyimpanan, path absolut, atau transkrip yang dikirim. Pelaporan dapat dimatikan dengan salah satu cara berikut:

- `[telemetry] enabled = false` di `~/.memu/config.toml`
- `MEMU_TELEMETRY=0`
- `DO_NOT_TRACK=1`
- `MEMU_EVENTS_BASE_URL=` (kosong)

## Metadata Paket

| Kolom | Nilai |
| --- | --- |
| Nama | `memu-cli` |
| Versi | `0.11.0-beta.3` |
| Status | Development Status :: 4 - Beta |
| Python | `>=3.11` |
| Build backend | `hatchling` |
| Lisensi | Apache-2.0 |

Dependensi runtime: `httpx>=0.28.1`, `numpy>=2.3.4`, `openai>=2.8.0`, `pydantic>=2.12.4`, `sqlmodel>=0.0.27`, `alembic>=1.14.0`, `pendulum>=3.1.0`, `tomlkit>=0.13.3`, `filelock>=3.20.0`.

Extra opsional `postgres`: `pgvector>=0.3.4`, `sqlalchemy[postgresql-psycopgbinary]>=2.0.36`.

Tautan: [Homepage](https://github.com/NevaMind-AI/MemU) · [Issue](https://github.com/NevaMind-AI/MemU/issues) · [Dokumentasi](https://github.com/NevaMind-AI/MemU#readme)

## Pengembangan dan Kontribusi

Kontribusi disambut: laporan bug, permintaan fitur, dokumentasi, kode, dan pengujian. Baca [CONTRIBUTING.md](CONTRIBUTING.md) dan [AGENTS.md](AGENTS.md).

Prasyarat pengembangan: Python 3.11+, Git, dan [uv](https://github.com/astral-sh/uv).

```bash
git clone https://github.com/YOUR_USERNAME/MemU.git
cd MemU
make install   # buat virtualenv dengan uv dan pasang pre-commit
make test      # pytest dengan coverage
make check     # lock file, pre-commit, mypy, deptry
```

Panduan singkat:

- Ikuti PEP 8; gunakan Ruff (panjang baris 120) dan type hint; jaga coverage di atas 80%.
- Buat issue dan diskusikan pendekatan sebelum mengerjakan fitur atau perubahan besar.
- Gunakan format commit konvensional, mis. `feat(memory): ...`, `fix(llm): ...`.
- Perubahan pada kontrak repositori harus diterapkan pada backend `inmemory`, `sqlite`, dan `postgres`.
- Laporkan kerentanan keamanan secara privat ke contact@nevamind.ai, bukan lewat issue publik.

## Lisensi

Apache License 2.0. Lihat [LICENSE.txt](LICENSE.txt).

## Kontak

MemU Team — contact@nevamind.ai