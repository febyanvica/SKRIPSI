# Warehouse

Warehouse adalah aplikasi web Python berbasis [Pyramid](https://trypyramid.com/) untuk ekosistem **PyPI**. Repositori ini (`pypa/warehouse`) berisi kode aplikasi web, API, worker latar belakang, aset statis (JavaScript/SASS), terjemahan, serta lingkungan pengembangan berbasis Docker Compose.

> **Catatan:** README ini disusun hanya dari struktur folder, metadata paket, dan sebagian kode sumber yang tersedia. Bagian yang tidak dapat dipastikan dari materi tersebut ditandai atau dilewati.

## Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Arsitektur](#arsitektur)
- [Prasyarat](#prasyarat)
- [Instalasi dan Menjalankan (Pengembangan)](#instalasi-dan-menjalankan-pengembangan)
- [Cara Penggunaan](#cara-penggunaan)
- [Layanan dan Port Pengembangan](#layanan-dan-port-pengembangan)
- [Konfigurasi](#konfigurasi)
- [Pengujian dan Kualitas Kode](#pengujian-dan-kualitas-kode)
- [Dokumentasi](#dokumentasi)
- [Metadata Paket](#metadata-paket)
- [Panduan Kontribusi](#panduan-kontribusi)
- [Lisensi](#lisensi)
- [Kontak / Penulis](#kontak--penulis)
- [Badges](#badges)

## Fitur Utama

Daftar berikut disimpulkan dari modul yang terlihat di struktur folder `warehouse/`:

- **Akun dan autentikasi**: akun pengguna, kebijakan keamanan, OAuth (klien GitHub dan GitLab), WebAuthn, OTP/TOTP, CAPTCHA (hCaptcha dan reCAPTCHA).
- **Token API**: modul `macaroons` (token berbasis macaroon beserta caveat).
- **OIDC publisher**: modul `oidc`.
- **Pengemasan (packaging)**: model proyek/rilis, verifikasi metadata, pemeriksaan typosquatting (`typosnyper.py`), antarmuka unggah (`forklift`), serta pencarian paket.
- **API**: API Simple, API integritas, dan definisi `openapi.yaml` di `warehouse/api`.
- **Atestasi**: modul `attestations`.
- **Organisasi dan langganan**: modul `organizations`, `subscriptions` (billing; pengembangan memakai `stripe-mock`), dan `sponsors`.
- **Pencarian**: modul `search` (OpenSearch).
- **Panel admin**: modul `admin` dengan route, bans, flag, dan ekspor pengguna.
- **TUF**: modul `tuf` dan perintah CLI `tuf` (bootstrap repositori TUF lewat Repository Service for TUF/RSTUF).
- **Email**: layanan email, termasuk integrasi SES.
- **Caching, rate limiting, dan metrik**: modul `cache`, `rate_limiting`, dan `metrics`.
- **Internasionalisasi**: folder `warehouse/locale` berisi banyak bahasa, termasuk `id` (Indonesia).
- **Lain-lain**: RSS, sitemap, banner, helpdesk, observasi, integrasi kerentanan dan pemindaian rahasia.
- **Komponen UI**: paket internal [`pyramid_components`](#metadata-paket) (komponen HTML/CSS/JS untuk Pyramid + Jinja2).

## Arsitektur

Struktur tingkat atas repositori:

```
.
├── warehouse/             # Aplikasi utama (Python/Pyramid)
│   ├── accounts, admin, api, attestations, banners, cache, captcha, ...
│   ├── forklift/          # Antarmuka unggah paket
│   ├── packaging/         # Model, layanan, dan tugas pengemasan
│   ├── oidc, macaroons/   # Autentikasi berbasis token / OIDC
│   ├── search/            # Integrasi pencarian
│   ├── migrations/        # Migrasi basis data (Alembic)
│   ├── locale/            # Terjemahan
│   ├── static/, templates/ # Aset statis dan templat Jinja2
│   ├── cli/               # Subperintah `python -m warehouse ...`
│   ├── config.py, wsgi.py, celery.py, routes.py, ...
├── pyramid_components/    # Paket Python internal (layout src/)
├── dev/                   # Aset lingkungan pengembangan (env, contoh DB, ast-grep, rstuf, ...)
├── requirements/          # Daftar dependensi Python (*.in dan *.txt ber-hash)
├── docker-compose.yml     # Layanan lingkungan pengembangan
├── Dockerfile             # Image multi-tahap (static, docs, aplikasi)
├── Makefile               # Perintah pengembangan
├── Procfile               # Definisi proses untuk deployment
├── webpack.config.js      # Pipeline aset statis
└── pyproject.toml         # Konfigurasi tooling (pytest, ruff, mypy, coverage, ...)
```

Titik masuk aplikasi (`warehouse/wsgi.py`): `application = configure().make_wsgi_app()`. Konfigurasi dilakukan lewat variabel lingkungan dan fungsi `configure()`, bukan lewat berkas `.ini`. `development.ini` hanya jembatan PasteDeploy untuk skrip Pyramid seperti `proutes` dan `ptweens`.

Komponen yang berjalan pada lingkungan pengembangan (dari `docker-compose.yml`):

| Layanan | Peran |
|---|---|
| `web` | Aplikasi web (gunicorn, mode reload) |
| `worker` | Worker Celery dengan scheduler `redbeat` |
| `db` | PostgreSQL |
| `cache` | Redis |
| `opensearch` | Mesin pencarian |
| `traefik` | Reverse proxy untuk `web`, `camo`, dan `files` |
| `camo` | Proksi gambar (go-camo) |
| `files` | Server berkas statis sederhana (paket, indeks simple, metadata TUF) |
| `rstuf-api`, `rstuf-worker` | Repository Service for TUF |
| `stripe` | `stripe-mock` untuk billing lokal |
| `mailpit` | Penangkap email lokal |
| `notdatadog`, `notgithub` | Penggantian lokal untuk metrik Datadog dan token scanning GitHub |
| `static` | Build/watch aset statis (`npm run watch`) |
| `dev-docs`, `user-docs`, `blog` | Server dokumentasi (`zensical serve`) |

## Prasyarat

Untuk lingkungan pengembangan standar (dari `Makefile` dan `docker-compose.yml`):

- **Docker** dengan **Docker Compose** (perintah `docker compose`).
- **GNU Make**.

Versi runtime yang dipakai di dalam container (dari `Dockerfile`):

- Python **3.15.2** (`python:3.15.2-slim-trixie`) untuk image aplikasi.
- Node.js **26.13.1** (`node:26.13.1-trixie`) untuk build aset statis.

Versi image layanan pendukung (dari `docker-compose.yml`): PostgreSQL `17.11`, Redis `7.0`, Traefik `v3.7`, `stripe-mock v0.162.0`, Mailpit `v1.30.4`.

Prasyarat tambahan (hanya jika memakai target CodeQL): CLI `codeql` terpasang di host. Cara instalasi pada macOS yang tercantum di `Makefile`: `brew install --cask codeql`.

Sistem operasi minimum, spesifikasi perangkat keras, dan versi Docker minimum: **Tidak dapat dipastikan dari kode sumber.**

## Instalasi dan Menjalankan (Pengembangan)

Semua perintah dijalankan dari root repositori.

```bash
# Tampilkan semua perintah yang tersedia
make help

# Bangun semua container pengembangan
make build

# Jalankan Warehouse beserta dependensinya
make serve
```

`make serve` akan membangun container bila perlu, mengisi basis data (menjalankan migrasi, `sponsors populate-db`, `classifiers sync`, dan `post-migrations.sql`), mengindeks ulang pencarian, lalu menjalankan `docker compose up`.

Setelah berjalan, aplikasi web dapat diakses di `http://localhost/` (port dapat diubah lewat variabel `WEB_PORT`).

Inisialisasi atau reset basis data secara manual:

```bash
make initdb      # Inisialisasi dan isi basis data, lalu reindex pencarian
make resetdb     # Reset dan isi ulang basis data
make inittuf     # Bootstrap repositori TUF (memakai dev/rstuf/bootstrap.json)
```

Opsi lain:

- Aktifkan IPython pada image pengembangan dengan mengatur `WAREHOUSE_IPYTHON_SHELL=1` sebelum build (pada `Makefile` ini memengaruhi argumen build `IPYTHON`).
- Dengan Docker Compose, file `docker-compose.override.yaml-sample` tersedia sebagai contoh override. Isinya **tidak dapat dipastikan** dari materi yang diberikan.

## Cara Penggunaan

### Perintah `make` yang umum

| Perintah | Fungsi |
|---|---|
| `make serve` | Menjalankan Warehouse dan dependensinya |
| `make debug` | Menjalankan layanan `web` dalam mode debug |
| `make shell` | Membuka shell Python Warehouse (`python -m warehouse shell`) |
| `make dbshell` | Membuka shell PostgreSQL (`psql`) |
| `make totp` | Membuat kode TOTP untuk pengembangan |
| `make runmigrations` | Menjalankan migrasi (`python -m warehouse db upgrade head`) |
| `make checkdb` | Memeriksa konsistensi basis data |
| `make reindex` | Membangun ulang indeks pencarian |
| `make stop` | Menghentikan container pengembangan |
| `make clean` | Menghapus berkas hasil generate |
| `make purge` | Menghapus berkas hasil generate, container, dan volume |

### Subperintah CLI aplikasi

Modul `warehouse/cli` menyediakan antara lain (terlihat dari nama berkas dan target `Makefile`):

```bash
docker compose run --rm web python -m warehouse shell
docker compose run --rm web python -m warehouse db upgrade head
docker compose run --rm web python -m warehouse search reindex
docker compose run --rm web python -m warehouse sponsors populate-db
docker compose run --rm web python -m warehouse classifiers sync
docker compose run --rm web python -m warehouse tuf bootstrap dev/rstuf/bootstrap.json --api-server http://rstuf-api
```

Opsi dan argumen lain dari CLI **tidak dapat dipastikan** dari materi yang diberikan.

### Perintah frontend (npm)

Dari `package.json`:

```bash
npm run build         # webpack
npm run watch         # webpack --watch
npm run lint          # eslint
npm run lint:fix
npm run stylelint
npm run stylelint:fix
npm test              # jest --coverage
```

### Proses produksi

`Procfile` mendefinisikan proses berikut:

- `release`: `bin/release`
- `web` dan `web-api`: gunicorn dengan `gunicorn-prod.conf.py`
- `web-uploads`: gunicorn dengan `gunicorn-uploads.conf.py`
- `worker`: worker Celery (jumlah konkurensi dari `CELERY_CONCURRENCY`, default `1`)
- `worker-beat`: scheduler Celery (`redbeat.RedBeatScheduler`)
- `worker-traced`: worker Celery dengan `ddtrace-run`

Panduan deployment lengkap **tidak dapat dipastikan** dari materi yang diberikan.

## Layanan dan Port Pengembangan

| Layanan | Alamat host |
|---|---|
| Aplikasi web (Traefik) | `http://localhost/` (`WEB_PORT`, default `80`) |
| Dashboard Traefik | port `8080` (`TRAEFIK_DASHBOARD_PORT`) |
| Camo (proksi gambar) | `http://localhost:9000/` |
| File server | `http://localhost:9001/` |
| PostgreSQL | `localhost:5433` |
| `stripe-mock` | `12111` |
| RSTUF API | `8001` |
| Mailpit (UI web) | `http://localhost:1080/` (SMTP di `1025`) |
| Dokumentasi pengguna | `http://localhost:10000/` |
| Blog | `http://localhost:10001/` |
| Dokumentasi pengembang | `http://localhost:10002/` |
| LiveReload | `35729` |
| `notdatadog` (UDP) | `8125` |
| `notgithub` | `8964` |

## Konfigurasi

Konfigurasi dibaca dari variabel lingkungan. Untuk pengembangan, nilai bawaan ada di `dev/environment`, antara lain:

- `WAREHOUSE_ENV`, `DATABASE_URL`, `REDIS_URL`, `OPENSEARCH_URL`
- Backend layanan yang dapat diganti: `FILES_BACKEND`, `ARCHIVE_FILES_BACKEND`, `SIMPLE_BACKEND`, `DOCS_BACKEND`, `SPONSORLOGOS_BACKEND`, `MAIL_BACKEND`, `BILLING_BACKEND`, `METRICS_BACKEND`, `CAPTCHA_BACKEND`, `OIDC_BACKEND`, `INTEGRITY_BACKEND`, `GITHUB_OAUTH_BACKEND`, `GITLAB_OAUTH_BACKEND`, `HELPDESK_BACKEND`, dan lainnya
- Opsi 2FA: `TWOFACTORREQUIREMENT_ENABLED`, `TWOFACTORMANDATE_AVAILABLE`, `TWOFACTORMANDATE_ENABLED`

> **Peringatan:** nilai di `dev/environment` (kunci rahasia, salt, kredensial AWS, dan sebagainya) sengaja bersifat tidak aman dan **hanya untuk pengembangan lokal**. Konfigurasi PostgreSQL di `docker-compose.yml` juga memakai `trust` authentication dan `fsync=off`, yang tidak boleh dipakai di produksi.

Untuk integrasi penyimpanan, kode memuat fabrik layanan untuk AWS (`warehouse/aws.py`, kunci `aws.region`, `aws.key_id`, `aws.secret_key`) dan Backblaze B2 (`warehouse/b2.py`, kunci `b2.application_key_id`, `b2.application_key`), serta `warehouse/gcloud.py` untuk Google Cloud (isinya tidak terlihat dalam materi).

## Pengujian dan Kualitas Kode

### Python

```bash
make tests                         # seluruh suite pengujian
make tests T=tests/unit/test_x.py  # pengujian tertentu (coverage dan xdist dimatikan)
make tests COVERAGE_HTML=yes       # laporan HTML coverage ke htmlcov/
```

Konfigurasi di `pyproject.toml`:

- **pytest** dengan `--numprocesses=auto`, `--disable-socket` (hanya host `localhost`, `::1`, `stripe`, `cache` yang diizinkan), `filterwarnings = ["error", ...]`, dan penanda `unit` serta `functional`. Lokasi pengujian: `pyramid_components/tests/` dan `tests/`.
- **coverage** dengan `branch = true` dan paralel.
- **ruff** (`select = ["ALL"]` dengan daftar pengecualian), **mypy** (dengan plugin `mypy_zope`), **djlint** (templat Jinja), dan **codespell**.

### Frontend

```bash
make static_lint        # linter aset statis
make static_tests       # pengujian aset statis (jest)
make static_pipeline    # build pipeline aset statis
```

### Lint dan format keseluruhan

```bash
make lint
make reformat
```

### Analisis statis tambahan

- **ast-grep**: aturan kustom di `dev/ast-grep/` (dikonfigurasi lewat `sgconfig.yml`).
- **CodeQL**: `make codeql`, `make codeql-db`, `make codeql-analyze`, `make codeql-test`, `make codeql-clean`. Hasil ditulis ke `dev/codeql/`.

### Dependensi

```bash
make deps                  # periksa dependensi usang
make deps_upgrade_all      # perbarui semua dependensi
make deps_upgrade_project P=nama
make licenses              # periksa lisensi dependensi
```

File `requirements/*.txt` dihasilkan dari `requirements/*.in` dengan `pip-compile --generate-hashes`.

### Terjemahan

```bash
make translations   # ekstrak string yang dapat diterjemahkan ke .state/messages.pot
```

Ekstraksi memakai `babel.cfg` (Python, templat Jinja2, dan JavaScript).

## Dokumentasi

Dokumentasi dibangun dan dilayani dari container:

```bash
make dev-docs          # bangun dokumentasi pengembang
make dev-docs-serve    # layani dokumentasi pengembang (port 10002)
make user-docs         # bangun dokumentasi pengguna
make user-docs-serve   # layani dokumentasi pengguna (port 10000)
make blog              # bangun blog
make blog-serve        # layani blog (port 10001)
```

Dokumentasi pengembang yang lebih lengkap tersedia di `docs/dev/index.md` dan secara daring di <https://dev.pypi.org/development/> (sesuai `CONTRIBUTING.rst`).

## Metadata Paket

### Warehouse (aplikasi utama)

- **Nama repositori**: `warehouse` (`repository`: `pypa/warehouse`)
- **Ekosistem**: PyPI
- **Lisensi**: Apache-2.0
- **Versi**: Tidak dapat dipastikan dari kode sumber.
- **`package.json`**: `private: true` (frontend, tidak dipublikasikan ke npm)

Dependensi frontend (`dependencies`): `@hotwired/stimulus`, `@hotwired/stimulus-webpack-helpers`, `stimulus-autocomplete`, `@zxcvbn-ts/core`, `@zxcvbn-ts/language-common`, `@zxcvbn-ts/language-en`, `@fortawesome/fontawesome-free`, `@fontsource/ewert`, `@fontsource/source-code-pro`, `@fontsource/source-sans-3`, `admin-lte`, `date-fns`, `debounce`, `jquery`, `normalize.css`, `tabulator-tables`. Daftar lengkap beserta versi ada di `package.json`.

Perkakas build/uji frontend (`devDependencies`) mencakup webpack, Babel, Jest, ESLint, Stylelint, Sass, dan lainnya.

Dependensi Python dikelola lewat `requirements/` (`main`, `deploy`, `dev`, `tests`, `lint`, `docs-dev`, `docs-user`, `docs-blog`, `ipython`). Isi dan versi paketnya tidak termasuk dalam materi yang diberikan, tetapi konfigurasi dan kode merujuk antara lain ke: `pyramid`, `pyramid_jinja2`, `pyramid_mailer`, `pyramid_retry`, `pyramid_rpc`, `celery` (dengan `redbeat`), `gunicorn`, `zope.sqlalchemy`, `whitenoise`, `boto3`, `b2sdk`, `google.cloud.storage`, `pymacaroons`, `ddtrace`, dan `rfc3986`.

### pyramid-components

Paket internal pada folder `pyramid_components/` (layout `src/`):

- **Nama**: `pyramid-components`
- **Deskripsi**: Reusable HTML/CSS/JS components for Pyramid + Jinja2 applications
- **Python**: `>=3.14`
- **Lisensi**: Apache-2.0
- **Dependensi**: `jinja2`, `markupsafe`
- **Extra opsional** `pyramid`: `pyramid`, `pyramid_jinja2`
- **Grup dependensi uji** (`test`): `pytest`
- **Build backend**: `setuptools>=77`
- **Versi**: dibaca dari `pyramid_components.__version__` (nilai tidak terlihat dalam materi yang diberikan)

Di dalam Warehouse, paket ini dipasang dalam mode editable (`pip install -e ./pyramid_components`) pada `Dockerfile`.

## Panduan Kontribusi

Menurut `CONTRIBUTING.rst`, Warehouse menerima berbagai bentuk kontribusi:

- Patch kode
- Perbaikan dokumentasi
- Laporan bug
- Peninjauan patch

Panduan kontribusi lengkap tersedia di `docs/dev/index.md` di dalam repositori atau daring di <https://dev.pypi.org/development/>.

Sebelum mengirim perubahan, kode di repositori ini diperiksa dengan `make lint` dan diuji dengan `make tests` serta `make static_tests` (lihat bagian [Pengujian dan Kualitas Kode](#pengujian-dan-kualitas-kode)).

## Lisensi

Proyek ini dilisensikan di bawah **Apache License 2.0** (lihat berkas [`LICENSE`](LICENSE)).

## Kontak / Penulis

Tidak dapat dipastikan dari kode sumber. Metadata yang tersedia tidak mencantumkan nama penulis atau alamat kontak. Rujukan terdekat adalah repositori `pypa/warehouse`.

## Badges

Tidak dapat dipastikan dari kode sumber (tidak ada URL badge atau konfigurasi CI yang terlihat dalam materi yang diberikan).