# Warehouse

Warehouse adalah aplikasi perangkat lunak open source untuk ekosistem PyPI. Berdasarkan struktur folder dan kode sumber yang tersedia, proyek ini dibangun dengan framework Pyramid (Python) dan menyertakan frontend berbasis webpack/Node.js serta serangkaian layanan pendukung (PostgreSQL, Redis, OpenSearch, Celery, TUF/RSTUF, dan Stripe).

## Deskripsi Proyek

Warehouse adalah basis kode aplikasi web yang mencakup berbagai domain fungsional, antara lain:

- **Akun & autentikasi** (`warehouse/accounts/`): form, model, OAuth, kebijakan keamanan, layanan, dan view untuk pengelolaan akun.
- **Administrasi** (`warehouse/admin/`): komponen, template, view, larangan (bans), flag, dan ekspor pengguna.
- **API** (`warehouse/api/`): modul billing, config, echo, integrity, problems, simple, serta spesifikasi `openapi.yaml`.
- **Atestasi** (`warehouse/attestations/`): model, layanan, dan error untuk atestasi paket.
- **Macaroons** (`warehouse/macaroons/`): caveats, model, kebijakan keamanan, dan layanan.
- **Organisasi** (`warehouse/organizations/`): model, layanan, task, dan view.
- **Packaging** (`warehouse/packaging/`): form, model, pencarian, layanan, verifikasi metadata, dan view untuk paket.
- **Pencarian** (`warehouse/search/`): query, layanan, task, dan util.
- **Langganan** (`warehouse/subscriptions/`): model dan layanan (termasuk backend Stripe).
- **TUF** (`warehouse/tuf/`) dan integrasi RSTUF melalui konfigurasi Docker Compose.
- **Dukungan multi-bahasa** melalui direktori `warehouse/locale/` dengan banyak kode bahasa.
- **CLI** (`warehouse/cli/`): perintah untuk db, classifiers, observations, projects, search, shell, sponsors, storages, tuf, dan vulnerabilities.

Struktur ini menunjukkan aplikasi monolitik berbasis Pyramid dengan pemisahan modul per domain, serta komponen frontend yang dibangun terpisah menggunakan webpack.

## Instalasi

Berdasarkan `Makefile`, `Dockerfile`, dan `docker-compose.yml`:

**Prasyarat:**
- Docker dan Docker Compose
- `make`
- Node.js (untuk build static assets; image menggunakan `node:26.13.1-trixie`)
- Python 3.15 (image dasar `python:3.15.2-slim-trixie`)

**Langkah build dan serve (dari `Makefile`):**

```bash
make build      # Build semua container development
make serve      # Jalankan Warehouse beserta dependensinya
```

Target lain yang tersedia:

```bash
make debug      # Jalankan web service dalam mode debug
make shell      # Buka shell Python Warehouse
make totp       # Generate kode TOTP development
make tests      # Jalankan test Python (gunakan T=path/to/test.py)
make lint       # Jalankan linter Python dan static
make resetdb    # Reset dan isi ulang database
make initdb     # Inisialisasi dan isi database
make runmigrations  # Jalankan migrasi database
make reindex    # Bangun ulang search index
make dbshell    # Buka shell PostgreSQL
```

Dependensi Python didefinisikan dalam direktori `requirements/` (`main.txt`, `deploy.txt`, `dev.txt`, `tests.txt`, `lint.txt`, `docs-dev.txt`, `docs-user.txt`, `docs-blog.txt`, `ipython.txt`). Dependensi frontend didefinisikan dalam `package.json`.

Build static assets:

```bash
npm run build   # webpack
npm run watch   # webpack --watch
npm test        # jest --coverage
npm run lint    # eslint
npm run stylelint  # stylelint
```

## Cara Penggunaan

Perintah-perintah yang dapat dipastikan dari kode sumber:

**Menjalankan server web (dari `docker-compose.yml`):**

```bash
gunicorn --threads 4 -b 0.0.0.0:8000 warehouse.wsgi:application
```

**Menjalankan worker Celery (dari `Procfile`):**

```bash
celery -A warehouse worker --concurrency=${CELERY_CONCURRENCY:-1} -Q default -l info --max-tasks-per-child 1024
celery -A warehouse beat -S redbeat.RedBeatScheduler -l info
```

**CLI Warehouse (dari `Makefile`):**

```bash
python -m warehouse shell
python -m warehouse db upgrade head
python -m warehouse search reindex
python -m warehouse sponsors populate-db
python -m warehouse classifiers sync
python -m warehouse tuf bootstrap dev/rstuf/bootstrap.json --api-server http://rstuf-api
```

## Fitur Utama

Berdasarkan struktur folder dan modul yang tersedia:

- Autentikasi akun dan OAuth (GitHub dan GitLab, dengan backend Null untuk development).
- Dukungan OIDC (`warehouse/oidc/`).
- WebAuthn (`warehouse/utils/webauthn.py`, `GuardWebAuthn`, `AuthenticateWebAuthn`, `ProvisionWebAuthn`).
- Two-factor authentication (konfigurasi `TWOFACTORREQUIREMENT_ENABLED`, `TWOFACTORMANDATE_AVAILABLE`, `TWOFACTORMANDATE_ENABLED`).
- CAPTCHA (hCaptcha dan reCAPTCHA).
- Macaroons untuk otorisasi token.
- Atestasi dan integritas paket.
- Pencarian via OpenSearch.
- Sitemap dan RSS (`warehouse/sitemap/`, `warehouse/rss/`).
- Dukungan sponsor (`warehouse/sponsors/`).
- Billing melalui Stripe (`warehouse/subscriptions/`).
- TUF/RSTUF untuk metadata repositori.
- Internasionalisasi dengan banyak locale.
- Content Security Policy (`warehouse/csp.py`).
- CSRF protection (`warehouse/csrf.py`).
- Rate limiting (`warehouse/rate_limiting/`).
- Metrics (backend DataDog, dengan `notdatadog` untuk development).

## Prasyarat

Dari `Dockerfile`, `docker-compose.yml`, dan `pyproject.toml`:

- **Python**: 3.15 (`python:3.15.2-slim-trixie`; `pyproject.toml` menetapkan `python_version = "3.15"` dan `target-version = "py315"`).
- **Node.js**: 26.13.1 (`node:26.13.1-trixie`).
- **PostgreSQL**: image `postgres:17.11`.
- **Redis**: image `redis:7.0`.
- **OpenSearch**: dibangun dari `./dev/compose/opensearch`.
- **Stripe Mock**: `stripe/stripe-mock:v0.162.0`.
- **Traefik**: `traefik:v3.7`.
- **Mailpit**: `axllent/mailpit:v1.30.4`.
- **RSTUF API**: `ghcr.io/repository-service-tuf/repository-service-tuf-api:v0.12.0b1`.
- **RSTUF Worker**: `ghcr.io/repository-service-tuf/repository-service-tuf-worker:v0.14.0b1`.

## Panduan Kontribusi

Dari `CONTRIBUTING.rst`:

> As an open source project, Warehouse welcomes contributions of many forms.
>
> Examples of contributions include:
> - Code patches.
> - Documentation improvements.
> - Bug reports.
> - Patch reviews.
>
> Extensive contribution guidelines are available in the repository at `docs/dev/index.md` or [online](https://dev.pypi.org/development/).

## Lisensi

Dari `LICENSE` dan metadata `package.json`:

- Lisensi: **Apache License 2.0** (Januari 2004, https://www.apache.org/licenses/).
- `package.json` mencantumkan `"license": "Apache-2.0"`.
- `pyramid_components/pyproject.toml` mencantumkan `license = "Apache-2.0"` dan `license-files = ["LICENSE"]`.

## Kontak / Penulis

Tidak dapat dipastikan dari kode sumber. Metadata `package.json` mencantumkan `"repository": "pypa/warehouse"`, namun tidak ada informasi kontak atau penulis eksplisit.

## Badges

Tidak dapat dipastikan dari kode sumber.

## Metadata Paket

**package.json:**
- `repository`: `pypa/warehouse`
- `license`: `Apache-2.0`
- `private`: `true`
- Scripts: `build`, `watch`, `lint`, `lint:fix`, `stylelint`, `stylelint:fix`, `test`

Dependensi utama frontend (sebagian): `@hotwired/stimulus`, `@zxcvbn-ts/core`, `admin-lte`, `date-fns`, `debounce`, `jquery`, `normalize.css`, `stimulus-autocomplete`, `tabulator-tables`, serta font dan FontAwesome.

**pyproject.toml (root):**
Berisi konfigurasi tooling: `codespell`, `coverage`, `djlint`, `inline-snapshot`, `mypy`, `pip-tools`, `pytest`, `ruff`.

**pyramid_components/pyproject.toml:**
- `name`: `pyramid-components`
- `description`: "Reusable HTML/CSS/JS components for Pyramid + Jinja2 applications"
- `requires-python`: `>=3.14`
- `license`: `Apache-2.0`
- Dependensi: `jinja2`, `markupsafe`
- Ekstra opsional `pyramid`: `pyramid`, `pyramid_jinja2`
- Build backend: `setuptools>=77` (`setuptools.build_meta`)

## Arsitektur

Dari struktur folder:

- **Aplikasi utama Python** berada di `warehouse/`, diorganisir per domain (accounts, admin, api, attestations, authnz, banners, cache, captcha, classifiers, cli, email, events, forklift, helpdesk, i18n, integrations, ip_addresses, legacy, macaroons, manage, metrics, migrations, observations, oidc, organizations, packaging, rate_limiting, rss, search, sitemap, sponsors, subscriptions, tuf, utils).
- **Paket komponen terpisah** `pyramid_components/` (src layout) berisi komponen HTML/CSS/JS yang dapat digunakan ulang untuk aplikasi Pyramid + Jinja2.
- **Frontend** berada di `warehouse/static/` (html, images, js, sass) dan `warehouse/admin/static/`, dibangun dengan webpack (`webpack.config.js`, `webpack.plugin.localize.js`).
- **Template** Jinja2 berada di `warehouse/templates/` dan `warehouse/admin/templates/`.
- **Migrasi database** menggunakan Alembic di `warehouse/migrations/`.
- **Lokalisasi** di `warehouse/locale/` dengan `Makefile` dan `messages.pot`.
- **Konfigurasi deployment**: `Dockerfile`, `docker-compose.yml`, `Procfile`, `gunicorn-prod.conf.py`, `gunicorn-uploads.conf.py`.
- **Development tooling** di `dev/` (ast-grep, compose, db, rstuf, environment, example.sql.xz, notdatadog.py).
- **Konfigurasi lint/format/test**: `eslint.config.mjs`, `sgconfig.yml`, `babel.cfg`, `babel.config.js`, `pyproject.toml`, `requirements/`.