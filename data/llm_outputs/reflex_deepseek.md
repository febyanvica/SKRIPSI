# reflex

Web apps in pure Python.

## Deskripsi

`reflex` adalah framework web Python yang dikompilasi menjadi React. Deskripsi paket pada metadata adalah "Web apps in pure Python." Framework ini menyediakan aplikasi utama (`App`), sistem state, compiler, komponen UI, middleware, serta utilitas build dan CLI.

## Instalasi

Paket didistribusikan melalui PyPI dengan nama `reflex`. Perintah instalasi tidak dapat dipastikan dari kode sumber (tidak ada perintah `pip install` eksplisit), tetapi nama paket dan ekosistem (PyPI) diketahui dari metadata.

Ekstra opsional yang tersedia pada `pyproject.toml`:

- `reflex[db]` — `aiosqlite >=0.20.0`, `alembic >=1.15.2,<2.0`, `greenlet >=3.3`, `pydantic >=2.12.0,<3.0`, `sqlmodel >=0.0.24`
- `reflex[pydantic]` — `reflex-base[pydantic]`
- `reflex[testing]` — `psutil >=7.0.0,<8.0`, `selenium >=4.0.0,<5.0`, `uvicorn >=0.34.0,<1.0`

## Cara Penggunaan

### CLI

Paket mendaftarkan skrip console:

```
[project.scripts]
reflex = "reflex.reflex:cli"
```

Perintah `reflex` tersedia setelah instalasi. Daftar lengkap subperintah tidak dapat dipastikan dari kode sumber yang diberikan.

### Contoh Aplikasi

Dari panduan kontribusi (`AGENTS.md`), pola aplikasi minimal menggunakan `AppHarness`:

```python
def SomeApp():
    import reflex as rx

    class State(rx.State):
        value: str = ""

    def index():
        return rx.box(rx.text(State.value))

    app = rx.App()
    app.add_page(index)
```

Contoh di atas adalah pola pengujian integrasi, bukan dokumentasi penggunaan umum.

## Fitur Utama

Berdasarkan struktur folder dan kode sumber:

- **Aplikasi & Routing** — `reflex/app.py`, `reflex/route.py`
- **State management** — `reflex/state.py`, `reflex/istate/` (delta, proxy, shared, storage, wrappers, manager)
- **Compiler** — `reflex/compiler/` (compiler, templates, utils, plugins)
- **Komponen** — `reflex/components/` (component, dynamic, field, literals, memo, props, tags)
- **Middleware** — `reflex/middleware/` dan `reflex/app_mixins/` (lifespan, middleware)
- **Plugins** — `reflex/plugins/` (screenshot, shared_tailwind, sitemap, tailwind_v3, tailwind_v4)
- **Model & database** — `reflex/model.py`, ekstra `db` dengan SQLModel/Alembic
- **Testing** — `reflex/testing.py`, ekstra `testing`
- **Upload file** — `reflex/_upload.py`
- **Hosting CLI** — paket `reflex-hosting-cli`
- **OpenTelemetry** — paket `reflex-otel`
- **Komponen pihak ketiga terintegrasi** — paket `reflex-components-*` (code, core, dataeditor, gridjs, lucide, markdown, moment, plotly, radix, react-player, recharts, sonner, internal)
- **Frontend JavaScript** — `packages/reflex-frontend` (state sync, event loop, client state, build plugins)
- **Durable workflows** — paket `reflex-workflow` (SQLAlchemy tables di Postgres)
- **Release automation** — paket `reflex-release` (towncrier, GitHub Actions, PyPI publishing)

## Prasyarat

- Python `>=3.11,<4.0` (dari `requires-python` paket utama)
- Classifier mendukung Python 3.11, 3.12, 3.13, 3.14, 3.15
- Status pengembangan: `Development Status :: 4 - Beta`
- Untuk pengembangan: `uv` (disebutkan di `AGENTS.md`)

## Panduan Kontribusi

Petunjuk kontribusi tersedia di `CONTRIBUTING.md` dan `AGENTS.md`. Ringkasan dari `AGENTS.md`:

- Monorepo menggunakan uv workspace; paket utama di `reflex/`, sub-paket di `packages/`.
- Gunakan `uv` untuk semua perintah (bukan `python`/`python3` langsung).
- Perintah utama:
  - `uv sync` — instal dependensi
  - `uv run pytest tests/units --cov --no-cov-on-fail --cov-report=` — unit test (cakupan minimal 72%)
  - `uv run pytest tests/integration` — integration test
  - `uv run ruff check .` dan `uv run ruff format .` — lint & format
  - `uv run pyright reflex tests` — type check
  - `uv run python scripts/check_min_deps.py` — validasi versi minimum dependensi
  - `uv run python scripts/make_pyi.py` — regenerasi stub `.pyi`
  - `uv run pre-commit run --all-files` — semua hook pre-commit
  - `npm --prefix packages/reflex-frontend ci && npm --prefix packages/reflex-frontend run check` — frontend package
- Setiap perubahan yang terlihat pengguna memerlukan news fragment di `news/` dengan format `+<slug>.<type>.md` (tipe: `breaking`, `deprecation`, `feature`, `bugfix`, `performance`, `docs`, `misc`).
- Perubahan breaking harus menyertakan jalur deprecation dengan `console.deprecate()`.
- File `CODE_OF_CONDUCT.md` tersedia di repositori.

## Lisensi

Apache License 2.0 (`license.text = "Apache-2.0"`). Teks lengkap tersedia di `LICENSE`. Copyright 2023, Pynecone, Inc.

## Kontak / Penulis

**Authors** (dari metadata):

- Nikhil Rao
- Alek Petuskey
- Masen Furer
- Elijah Ahianyo
- Thomas Brandeho
- Khaleel Al-Adhami

**Maintainers**:

- Masen Furer
- Khaleel Al-Adhami
- maintainers@reflex.dev

**URL proyek**:

- Homepage: https://reflex.dev
- Repository: https://github.com/reflex-dev/reflex
- Documentation: https://reflex.dev/docs/getting-started/introduction

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada badge yang didefinisikan).

## Metadata Paket

| Field | Nilai |
| --- | --- |
| Nama | `reflex` |
| Versi | Dinamis (`uv-dynamic-versioning`, fallback `0.0.0dev0`) |
| Deskripsi | Web apps in pure Python. |
| Lisensi | Apache-2.0 |
| Python | `>=3.11,<4.0` |
| Keyword | `web`, `framework` |
| Build backend | `hatchling` + `uv-dynamic-versioning` |

### Dependensi Runtime Utama

`click >=8.2`, `granian[reload] >=2.7.4`, `httpx2 >=2.15.1,<3.0`, `packaging >=24.2,<27`, `psutil >=7.0.0,<8.0` (Windows), `python-multipart >=0.0.32,<1.0`, `python-engineio >=4.13.2,<5.0`, `python-socketio >=5.16.2,<6.0`, `redis >=6.4,<9.0`, `rich >=13,<16`, `starlette >=1.3.1`, `typing_extensions >=4.13.0`, `wrapt >=1.17.0,<2.6`, serta paket workspace `reflex-base`, `reflex-components-*`, dan `reflex-hosting-cli`.

## Arsitektur

Monorepo uv workspace dengan struktur utama:

```
reflex/                 # paket framework utama
├── app.py              # aplikasi utama (App, middleware, routing)
├── state.py            # state management
├── model.py            # model database (SQLModel)
├── compiler/           # compiler & template
├── components/         # komponen UI dasar
├── istate/             # state internal (delta, proxy, shared, storage)
├── middleware/         # middleware ASGI
├── app_mixins/         # lifespan & middleware mixin
├── plugins/            # plugin tailwind, sitemap, screenshot
├── utils/              # utilitas (build, CLI, telemetry, dll.)
└── vars/               # tipe variabel (base, color, datetime, dll.)

packages/               # sub-paket workspace
├── reflex-base/        # tipe inti framework
├── reflex-frontend/    # paket JavaScript frontend
├── reflex-components-* # komponen UI per library
├── reflex-hosting-cli/ # CLI hosting
├── reflex-otel/        # instrumentasi OpenTelemetry
├── reflex-docgen/      # generator dokumentasi komponen
├── reflex-build-sdk/   # client API Reflex Build
├── reflex-release/     # otomasi rilis
├── reflex-workflow/    # durable workflows
├── reflex-bench/       # harness benchmark
└── reflex-site-shared/ # utilitas situs bersama

docker-example/         # contoh Docker (backend, production, compose)
scripts/                # skrip build, pyi, dependensi, CI
news/                   # changelog fragment (towncrier)
tests/                  # (dirujuk di AGENTS.md) unit & integration test
```

Kontrak antar paket menggunakan `hatch-reflex-pyi` untuk menghasilkan stub `.pyi` tipe pada paket komponen, serta `reflex-frontend` yang di-embed ke wheel `reflex-base` sebagai template web yang disalin saat `reflex init`.