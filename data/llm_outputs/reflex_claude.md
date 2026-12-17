# Reflex

[![Lisensi: Apache-2.0](https://img.shields.io/badge/lisensi-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](https://www.python.org/)
[![Status: Beta](https://img.shields.io/badge/status-beta-yellow.svg)](#metadata-paket)

**Web apps in pure Python.**

Reflex adalah framework web Python yang meng-*compile* aplikasi yang ditulis dalam Python menjadi frontend React. Repositori ini adalah monorepo (workspace `uv`): paket utama berada di `reflex/`, sub-paket di `packages/`, dan situs dokumentasi di `docs/`.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Arsitektur](#arsitektur)
- [Metadata Paket](#metadata-paket)
- [Pengembangan dan Kontribusi](#pengembangan-dan-kontribusi)
- [Keamanan](#keamanan)
- [Lisensi](#lisensi)
- [Penulis dan Kontak](#penulis-dan-kontak)

## Fitur Utama

Daftar berikut disusun dari struktur folder, metadata paket, dan kode sumber yang tersedia:

- **Aplikasi web penuh dalam Python.** Satu kelas `rx.App` mendaftarkan halaman (`add_page`) dengan dukungan rute, rute dinamis, judul, deskripsi, gambar, `meta`, dan event `on_load`.
- **State di sisi server.** Kelas turunan `rx.State` menyimpan data aplikasi. Perubahan state disinkronkan ke frontend lewat Socket.IO (`python-socketio`, `python-engineio`).
- **Manajer state dengan Redis.** Dependensi `redis` dan modul `reflex/istate/manager` menunjukkan adanya dukungan penyimpanan state, termasuk state bersama (`shared.py`).
- **Kompilasi ke frontend React.** Modul `reflex/compiler` dan paket `reflex-frontend` (React, `react-router`, `socket.io-client`) menangani frontend yang dihasilkan.
- **Pustaka komponen modular.** Komponen dipecah menjadi paket terpisah:
  - `reflex-components-core`, `reflex-components-radix`, `reflex-components-lucide`
  - `reflex-components-code`, `reflex-components-markdown`
  - `reflex-components-dataeditor`, `reflex-components-gridjs`
  - `reflex-components-plotly`, `reflex-components-recharts`
  - `reflex-components-moment`, `reflex-components-react-player`
  - `reflex-components-sonner` (notifikasi *toast*)
- **Upload file.** Tersedia modul `reflex/_upload.py` dengan kelas `UploadFile`.
- **Database (opsional).** Ekstra `db` menyertakan `sqlmodel`, `alembic`, `aiosqlite`, `greenlet`, dan `pydantic`. Template Alembic ada di `reflex/.templates/alembic`.
- **Plugin.** Tersedia plugin Tailwind (v3 dan v4), plugin sitemap, dan kerangka plugin dasar di `reflex/plugins`.
- **Penanganan error bawaan.** Ada *exception handler* default untuk frontend dan backend. Di backend, error ditampilkan sebagai *toast*, dan pesannya disamarkan pada mode produksi.
- **CLI.** Perintah `reflex` terdaftar sebagai entry point (`reflex.reflex:cli`).
- **Hosting dan observabilitas.** Tersedia `reflex-hosting-cli` dan `reflex-otel` (instrumentasi OpenTelemetry).
- **Contoh deployment.** Folder `docker-example` berisi contoh Dockerfile, Caddyfile, dan konfigurasi Compose.
- **Stub tipe.** Berkas `py.typed` dan stub `.pyi` untuk komponen dihasilkan oleh `hatch-reflex-pyi`.

## Prasyarat

- **Python** `>=3.11,<4.0` (classifier mencantumkan Python 3.11 sampai 3.15).
- Untuk fitur database, ekstra `db` memasang dependensi yang diperlukan.
- Versi runtime JavaScript yang dibutuhkan untuk membangun frontend: tidak dapat dipastikan dari kode sumber yang diberikan. Repositori memuat modul `reflex/utils/js_runtimes.py` dan `scripts/bun_install.sh`.
- Sistem operasi yang didukung: tidak dapat dipastikan secara eksplisit. Kode dan skrip menunjukkan penanganan khusus untuk Windows, misalnya `psutil` pada `sys_platform == 'win32'` dan `scripts/install.ps1`.

## Instalasi

Paket ini diterbitkan di PyPI dengan nama `reflex`:

```bash
pip install reflex
```

Dengan ekstra opsional yang tercatat di metadata:

```bash
pip install "reflex[db]"        # SQLModel, Alembic, aiosqlite, dll.
pip install "reflex[pydantic]"  # dukungan pydantic via reflex-base
pip install "reflex[testing]"   # selenium, uvicorn, psutil
```

## Cara Penggunaan

Berikut contoh aplikasi minimal yang diadaptasi dari pola pada `AGENTS.md`:

```python
import reflex as rx


class State(rx.State):
    value: str = ""


def index():
    return rx.box(rx.text(State.value))


app = rx.App()
app.add_page(index)
```

Perintah CLI yang terlihat dari materi:

```bash
reflex init   # menyalin template web ke proyek (disebut di AGENTS.md)
```

Daftar lengkap subperintah CLI lain, seperti perintah menjalankan dan mengekspor aplikasi: tidak dapat dipastikan dari kode sumber yang diberikan. Lihat dokumentasi resmi: <https://reflex.dev/docs/getting-started/introduction>.

## Arsitektur

Struktur utama repositori:

```text
reflex/                  # paket framework utama
├── app.py               # kelas App, pendaftaran halaman, middleware ASGI
├── app_mixins/          # lifespan, middleware, mixin
├── compiler/            # kompilasi komponen menjadi kode frontend
├── components/          # komponen dasar, memo, props, field
├── istate/              # state internal: manager, delta, proxy, shared, storage
├── middleware/          # middleware hydrate
├── plugins/             # sitemap, tailwind v3/v4
├── vars/                # sistem Var (number, object, sequence, color, dll.)
├── utils/               # build, exec, telemetry, prerequisites, serializers, dll.
├── state.py, event.py, route.py, config.py, model.py, session_middleware.py, ...
packages/                # sub-paket workspace (komponen, base, CLI hosting, dll.)
├── reflex-base/         # tipe inti framework
├── reflex-frontend/     # paket JavaScript yang disematkan ke template web
├── reflex-components-*/ # pustaka komponen
├── reflex-hosting-cli/  # CLI hosting
├── reflex-otel/         # instrumentasi OpenTelemetry
├── reflex-docgen/       # pembuat dokumentasi komponen
├── reflex-bench/        # harness benchmark
├── reflex-release/      # otomasi rilis berbasis changelog
├── reflex-workflow/     # durable workflow di atas tabel SQLAlchemy/Postgres
├── reflex-build-sdk/    # klien Python untuk Reflex Build API
└── hatch-reflex-pyi/    # build hook Hatch untuk membuat stub .pyi
news/                    # fragmen changelog (towncrier)
docker-example/          # contoh deployment Docker/Caddy
scripts/                 # skrip bantu build, pengecekan, dan CI
```

Dari kode `reflex/app.py`, aplikasi dibangun di atas Starlette dan Socket.IO. Lapisan ASGI terluar (`_RootMiddleware`) menyiapkan konteks Reflex dan melayani *lifespan* server. Aplikasi juga memakai CORS, file statis, serta middleware sesi.

## Metadata Paket

| Kolom | Nilai |
| --- | --- |
| Nama | `reflex` |
| Deskripsi | Web apps in pure Python. |
| Versi | Dinamis (`uv-dynamic-versioning`, *fallback* `0.0.0dev0`). Nilai pasti tidak dapat dipastikan. |
| Lisensi | Apache-2.0 |
| Python | `>=3.11,<4.0` |
| Status | Development Status :: 4 - Beta |
| Kata kunci | `web`, `framework` |
| Build backend | `hatchling` |
| Entry point CLI | `reflex = reflex.reflex:cli` |
| Beranda | <https://reflex.dev> |
| Repositori | <https://github.com/reflex-dev/reflex> |
| Dokumentasi | <https://reflex.dev/docs/getting-started/introduction> |

**Dependensi utama** (dari `pyproject.toml`):

- Inti: `click`, `granian[reload]`, `httpx2`, `packaging`, `python-multipart`, `python-engineio`, `python-socketio`, `redis`, `rich`, `starlette`, `typing_extensions`, `wrapt`
- Khusus Windows: `psutil`
- Sub-paket workspace: `reflex-base`, `reflex-components-code`, `reflex-components-core`, `reflex-components-dataeditor`, `reflex-components-gridjs`, `reflex-components-lucide`, `reflex-components-markdown`, `reflex-components-moment`, `reflex-components-plotly`, `reflex-components-radix`, `reflex-components-react-player`, `reflex-components-recharts`, `reflex-components-sonner`, `reflex-hosting-cli`

Batas versi lengkap tercantum di `pyproject.toml`.

## Pengembangan dan Kontribusi

Panduan kontributor tersedia di `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md`. Isi kedua berkas tersebut tidak termasuk dalam materi yang diberikan, sehingga rinciannya tidak dapat dipastikan. Panduan untuk agen pengkodean dan pengembang ada di `AGENTS.md`, dengan ringkasan berikut.

Gunakan `uv` untuk semua perintah, bukan `python` atau `python3` langsung:

```bash
uv sync                                                         # pasang dependensi
uv run pytest tests/units --cov --no-cov-on-fail --cov-report=  # unit test (cakupan >= 72%)
uv run pytest tests/integration                                 # integration test (lambat)
uv run ruff check .                                             # lint
uv run ruff format .                                            # format
uv run pyright reflex tests                                     # pengecekan tipe
uv run python scripts/make_pyi.py                               # buat ulang stub .pyi
uv run pre-commit run --all-files                               # semua hook pre-commit
npm --prefix packages/reflex-frontend ci && npm --prefix packages/reflex-frontend run check
```

Ketentuan penting sebelum mengirim perubahan:

1. Tes lulus dengan cakupan memadai. Untuk perbaikan bug, tulis tes regresi yang gagal sebelum perbaikan.
2. `ruff check`, `ruff format`, dan `pyright` bersih.
3. `pyi_hashes.json` diperbarui jika komponen berubah.
4. Dokumentasi diperbarui jika perilaku yang terlihat pengguna berubah.
5. Perubahan yang terlihat pengguna disertai **fragmen berita** (*news fragment*) di folder `news/` paket terkait, dengan nama `+<slug>.<tipe>.md`. Tipe yang tersedia: `breaking`, `deprecation`, `feature`, `bugfix`, `performance`, `docs`, `misc`.
6. Perubahan yang merusak kompatibilitas harus menyediakan jalur *fallback* dan peringatan deprecation (`console.deprecate()`).

## Keamanan

Versi yang didukung adalah `>= 0.7.0`. Laporkan kerentanan keamanan melalui: <https://github.com/reflex-dev/reflex/security/advisories/new>

## Lisensi

Proyek ini dirilis di bawah [Apache License 2.0](LICENSE).

## Penulis dan Kontak

**Penulis** (dari metadata paket): Nikhil Rao, Alek Petuskey, Masen Furer, Elijah Ahianyo, Thomas Brandeho, Khaleel Al-Adhami.

**Pemelihara**: Masen Furer, Khaleel Al-Adhami.

**Kontak**: maintainers@reflex.dev