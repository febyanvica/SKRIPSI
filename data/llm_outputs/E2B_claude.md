# E2B

E2B adalah SDK yang menyediakan lingkungan cloud (*sandbox*) bagi agen. Repositori ini adalah monorepo yang berisi SDK Python dan JavaScript/TypeScript, CLI, serta paket pendamping (Code Interpreter, Desktop, ACP, dan utilitas Dockerfile).

[![PyPI](https://img.shields.io/pypi/v/e2b)](https://pypi.org/project/e2b/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](packages/python-sdk/LICENSE)

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Paket dalam Monorepo](#paket-dalam-monorepo)
- [Arsitektur](#arsitektur)
- [Pengembangan dan Kontribusi](#pengembangan-dan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak](#kontak)

## Fitur Utama

Berdasarkan kode sumber SDK Python (`e2b`) dan CLI:

- **Pembuatan sandbox**: `Sandbox.create()` membuat sandbox dari template (default: `base`). Opsi yang tersedia mencakup `timeout`, `metadata`, `envs`, `allow_internet_access`, `network`, `iam`, `lifecycle`, `volume_mounts`, `cpu_count`, dan `memory_mb`.
- **Menyambung ke sandbox**: `Sandbox.connect()` menyambung ke sandbox yang berjalan atau melanjutkan sandbox yang dijeda, termasuk dari lingkungan lain menggunakan ID sandbox. Parameter `on_resume` memilih antara `"restore"` (memulihkan snapshot memori) dan `"reboot"` (boot dingin dari disk).
- **Jeda dan lanjutkan**: sandbox dapat dijeda (`pause`) dan dilanjutkan; `lifecycle` mengatur aksi saat timeout (`kill` atau `pause`).
- **Template sandbox**: tersedia modul `template` (mis. `Template().fromPythonImage(...)` dan `Template.build(...)` di JS SDK), serta perintah CLI `e2b template`.
- **Integrasi MCP**: sandbox dapat mengaktifkan server MCP (parameter `mcp`; template default `mcp-gateway`).
- **Volume**: pemasangan volume melalui `volume_mounts`.
- **Konfigurasi jaringan dan identitas**: `network` dan `iam` (token identitas beban kerja).
- **CLI `e2b`**: kelompok perintah `auth`, `workspace`, `project`, `template`, dan `sandbox`.
- **Menjalankan agen ACP** di dalam sandbox melalui `e2b-acp`.
- **Desktop sandbox** dan **eksekusi kode stateful** melalui paket terpisah.

## Prasyarat

| Komponen | Prasyarat |
|---|---|
| SDK Python (`e2b`, `e2b-desktop`, `e2b-acp`) | Python `>=3.11` |
| CLI (`@e2b/cli`) | Node.js `>=22.19.0` |
| Pengembangan monorepo | pnpm `>=10.16.0 <11` (`packageManager`: `pnpm@10.34.5`) dan `uv` |

Pemakaian sandbox memerlukan kunci API E2B. Dari pesan kesalahan di kode, kunci dapat diberikan langsung, misalnya `Sandbox.create({ apiKey: 'e2b_...' })` pada JS SDK. Nama variabel lingkungan yang dipakai: Tidak dapat dipastikan dari kode sumber.

## Instalasi

### SDK Python

```bash
pip install e2b
```

Paket pendamping di PyPI:

```bash
pip install e2b-desktop   # Desktop sandbox
pip install e2b-acp       # Agen ACP di sandbox
```

### SDK JavaScript/TypeScript dan CLI

Nama paket npm: `e2b` (SDK), `@e2b/code-interpreter`, `@e2b/desktop`, dan `@e2b/cli`. Perintah instalasi npm tidak tercantum di materi, tetapi nama paketnya terbaca dari `package.json`.

## Cara Penggunaan

### Python

Parameter `Sandbox.create(...)` dan `Sandbox.connect(...)` berasal dari kode sumber. Contoh berikut mengikuti docstring di dalamnya:

```python
from e2b import Sandbox

sandbox = Sandbox.create()          # template default: "base"
sandbox.pause()

# Sambung kembali ke sandbox yang sama
same_sandbox = Sandbox.connect(sandbox.sandbox_id)
```

### JavaScript/TypeScript

```ts
import { Sandbox } from 'e2b'

const sandbox = await Sandbox.create()
const sandboxId = sandbox.sandboxId

// Sambung ke sandbox yang sama
const sameSandbox = await Sandbox.connect(sandboxId)
```

Membuat sandbox dari template tertentu:

```ts
const sandbox = await Sandbox.create('<template-name-or-id>')
```

Menjalankan perintah di sandbox dilakukan dengan `sandbox.commands.run()`. Modul git bawaan sudah ditandai *deprecated*, dan dokumentasinya menyarankan menjalankan git lewat `sandbox.commands.run()`.

### CLI

Perintah `e2b` tersedia dengan subperintah berikut:

| Perintah | Alias | Fungsi |
|---|---|---|
| `e2b auth` | | autentikasi: `login`, `logout`, `info`, `configure` |
| `e2b workspace` | `ws` | bekerja dengan workspace (`list`) |
| `e2b project` | | perintah proyek (daftar subperintah: Tidak dapat dipastikan dari kode sumber) |
| `e2b template` | `tpl` | `create`, `list`, `init`, `delete`, `publish`, `unpublish`, `migrate` |
| `e2b sandbox` | `sbx` | `connect`, `info`, `list`, `kill`, `pause`, `resume`, `create`, `logs`, `metrics`, `exec`, `snapshot`, `fork`, `port-forward` |

Menurut deskripsi CLI, alurnya adalah membuat template dari Dockerfile dengan `e2b template create`, lalu membuat sandbox dari template itu lewat SDK. Dokumentasi resmi: <https://e2b.dev/docs>.

## Paket dalam Monorepo

| Direktori | Nama paket | Versi | Deskripsi |
|---|---|---|---|
| `packages/python-sdk` | `e2b` (PyPI) | 2.67.1 | SDK E2B untuk lingkungan cloud agen |
| `packages/js-sdk` | `e2b` (npm) | 2.67.1 | SDK JavaScript/TypeScript |
| `packages/cli` | `@e2b/cli` | 2.26.1 | CLI untuk mengelola template sandbox |
| `packages/code-interpreter-python` | `@e2b/code-interpreter-python` (privat) | 2.11.14 | Code Interpreter untuk Python |
| `packages/code-interpreter-js` | `@e2b/code-interpreter` | 2.9.1 | Code Interpreter: eksekusi kode stateful |
| `packages/desktop-python` | `e2b-desktop` (PyPI) | 2.7.2 | Desktop sandbox di cloud |
| `packages/desktop-js` | `@e2b/desktop` | 2.5.0 | Desktop sandbox (JS) |
| `packages/acp-python` | `e2b-acp` (PyPI) | 0.1.3 | Menjalankan agen Agent Client Protocol (ACP) di sandbox E2B |
| `packages/acp-js` | Tidak dapat dipastikan dari kode sumber | | Padanan JS untuk ACP |
| `packages/dockerfile-utils-python` | `e2b-dockerfile-utils` | 0.1.2 | Utilitas Dockerfile |
| `packages/dockerfile-utils-js` | Tidak dapat dipastikan dari kode sumber | | Utilitas Dockerfile (JS) |

### Dependensi SDK Python (`e2b` 2.67.1)

`python-dateutil>=2.8.2`, `wcmatch>=10.1,<13`, `protobuf-py>=0.6.0,<0.7`, `httpx>=0.27.0,<1.0.0`, `h2>=4.4.1,<5`, `attrs>=23.2.0`, `packaging>=24.1`, `typing-extensions>=4.10.0`, `rich>=14.0.0`, `connectrpc>=0.12.1,<0.13`, `pyqwest>=0.15.0,<0.16`, `e2b-dockerfile-utils>=0.1.0,<0.2`.

Dependensi paket Python lain:

- `e2b-desktop`: `e2b>=2.44.0,<3.0.0`
- `e2b-acp`: `e2b>=2.62.0,<3.0.0` dan `agent-client-protocol>=0.12.1,<0.13`

## Arsitektur

```
.
├── packages/            # Paket SDK, CLI, dan pendamping (JS + Python)
│   ├── js-sdk, python-sdk
│   ├── cli
│   ├── code-interpreter-{js,python}
│   ├── desktop-{js,python}
│   ├── acp-{js,python}
│   └── dockerfile-utils-{js,python}
├── templates/httpbin/   # Contoh template (e2b.Dockerfile)
├── skills/              # Skill agen (stripe-projects, tdd)
├── scripts/fetch-spec.sh
├── .changeset/          # Catatan rilis (Changesets)
├── codegen.Dockerfile   # Lingkungan code generation
├── copy.bara.sky        # Konfigurasi Copybara
├── pnpm-workspace.yaml  # Workspace pnpm
└── Makefile
```

Poin yang terlihat dari kode:

- Setiap paket JS dan Python punya `package.json` dengan pola yang sama. Paket Python memakai `uv` untuk pengujian, lint, dan publikasi, dengan versi disinkronkan dari `package.json` lewat skrip `postVersion`.
- Kode Python SDK dibangun dengan `uv_build`. Sebagian kode dihasilkan otomatis (API, envd, volume) dan spesifikasinya diambil dengan `scripts/fetch-spec.sh`.
- Python SDK menyediakan varian sinkron (`sandbox_sync`) dan varian dengan modul `sandbox` bersama (`SandboxBase`).

## Pengembangan dan Kontribusi

Ada berkas `CONTRIBUTING.md` di akar repositori, tetapi isinya tidak tersedia dalam materi. Skrip di `package.json` akar:

```bash
pnpm test              # build js-sdk, lalu jalankan semua tes
pnpm lint              # lint semua paket
pnpm typecheck         # cek tipe semua paket
pnpm format            # format semua paket
pnpm changeset         # buat catatan perubahan (Changesets)
pnpm fetch:api-spec    # ambil spesifikasi API
```

Skrip serupa tersedia untuk `fetch:envd-spec`, `fetch:volume-spec`, dan `fetch:workspace-spec`. Alat pengembangan yang tertera: `oxlint`, `prettier`, `tsdown`, `typescript`, `vitest` (JS), serta `pytest`, `ruff`, dan `ty` (Python).

Pelaporan masalah: <https://github.com/e2b-dev/e2b/issues>

## Lisensi

Berkas `LICENSE` ada di setiap paket. Dari metadata:

- `e2b`, `e2b-desktop`, `@e2b/cli`, `@e2b/code-interpreter`: **MIT**
- `e2b-acp`: **Apache-2.0**

Paket `dockerfile-utils-*` menyertakan berkas `NOTICE`. Lisensinya tidak tertera di materi.

## Kontak

- Penulis: e2b, <hello@e2b.dev> (paket Python); FoundryLabs, Inc., <https://e2b.dev> (paket npm)
- Situs: <https://e2b.dev>
- Repositori: <https://github.com/e2b-dev/e2b>