# Warehouse

Warehouse adalah perangkat lunak open source yang menjadi fondasi ekosistem PyPI (Python Package Index). Proyek ini menyediakan layanan inti untuk manajemen paket, autentikasi pengguna, pencarian, administrasi, dan berbagai fungsi pendukung lainnya.

## Prasyarat

Berdasarkan konfigurasi pengembangan dan `Dockerfile`, lingkungan pengembangan memerlukan:
- Python 3.15
- Node.js 26.13.1
- Docker & Docker Compose
- `make`

## Instalasi dan Pengembangan

Proyek ini dirancang untuk dijalankan menggunakan Docker dan `make`. Berikut adalah langkah-langkah dasar untuk menyiapkan lingkungan pengembangan:

1. Bangun semua container pengembangan:
   ```bash
   make build
   ```
2. Jalankan Warehouse beserta dependensinya (database, cache, OpenSearch, dll.):
   ```bash
   make serve
   ```

## Perintah Penggunaan

### Perintah Makefile
Berikut adalah perintah `make` utama yang tersedia untuk pengembangan, pengujian, dan pemeliharaan:

- `make build`: Membangun semua container pengembangan.
- `make serve`: Memulai layanan Warehouse dan dependensinya.
- `make debug`: Memulai layanan web dalam mode debug.
- `make shell`: Membuka shell Python Warehouse.
- `make dbshell`: Membuka shell PostgreSQL.
- `make tests`: Menjalankan tes Python. (Gunakan `make tests T=path/to/test.py` untuk menjalankan tes spesifik).
- `make lint`: Menjalankan linter untuk kode Python dan aset statis.
- `make reformat`: Memformat ulang file sumber kode.
- `make runmigrations`: Menjalankan migrasi database.
- `make resetdb`: Mereset dan mengisi ulang database.
- `make reindex`: Membangun ulang indeks pencarian.
- `make dev-docs`: Membangun dokumentasi pengembang.
- `make dev-docs-serve`: Menyajikan dokumentasi pengembang secara lokal.
- `make clean`: Menghapus file proyek yang dihasilkan.
- `make purge`: Menghapus file yang dihasilkan, container, dan volume.

### Perintah NPM (Frontend)
Berdasarkan `package.json`, skrip berikut tersedia untuk pengelolaan aset statis:
- `npm run build`: Membangun aset statis menggunakan Webpack.
- `npm run watch`: Membangun aset statis dalam mode watch.
- `npm run lint`: Menjalankan ESLint.
- `npm run stylelint`: Menjalankan Stylelint untuk file SCSS.
- `npm run test`: Menjalankan tes frontend menggunakan Jest.

## Fitur Utama

Berdasarkan struktur folder dan modul kode sumber, fitur utama meliputi:
- **Manajemen Akun & Autentikasi**: Dukungan untuk OAuth (GitHub, GitLab), OIDC, WebAuthn, dan manajemen sesi (`warehouse/accounts`, `warehouse/oidc`).
- **API**: Menyediakan Simple API, OpenAPI, endpoint billing, dan integrity checks (`warehouse/api`).
- **Manajemen Paket (Packaging & Forklift)**: Penanganan upload paket, verifikasi metadata, dan perlindungan typosquatting (`warehouse/packaging`, `warehouse/forklift`).
- **Pencarian (Search)**: Integrasi dengan OpenSearch untuk pencarian paket dan klasifikasi (`warehouse/search`).
- **Admin & Organisasi**: Dashboard admin untuk moderasi, manajemen organisasi, flags, bans, dan ekspor data (`warehouse/admin`, `warehouse/organizations`).
- **Keamanan**: Implementasi Content Security Policy (CSP), Rate Limiting, Captcha (reCAPTCHA, hCaptcha), dan Macaroons (`warehouse/csp`, `warehouse/rate_limiting`, `warehouse/captcha`, `warehouse/macaroons`).
- **Internasionalisasi (i18n)**: Dukungan terjemahan untuk banyak bahasa (lihat direktori `warehouse/locale`).
- **Tugas Latar Belakang**: Pemrosesan asinkron menggunakan Celery (`warehouse/celery.py`, `warehouse/tasks.py`).

## Arsitektur

- **Backend**: Python (menggunakan framework Pyramid, SQLAlchemy untuk ORM, dan Celery untuk antrian tugas).
- **Frontend**: JavaScript (Stimulus, Webpack, Jest) dan SCSS.
- **Database**: PostgreSQL.
- **Cache & Message Broker**: Redis.
- **Search Engine**: OpenSearch.
- **Komponen UI**: `pyramid_components` (paket terpisah di dalam repositori untuk komponen HTML/CSS/JS yang dapat digunakan kembali dengan Pyramid + Jinja2).

## Panduan Kontribusi

Sebagai proyek open source, Warehouse menyambut berbagai bentuk kontribusi, termasuk:
- Patch kode.
- Perbaikan dokumentasi.
- Laporan bug.
- Tinjauan patch (patch reviews).

Panduan kontribusi yang lebih ekstensif tersedia di dalam repositori pada `docs/dev/index.md` atau secara online di [dev.pypi.org/development/](https://dev.pypi.org/development/).

## Lisensi

Proyek ini dilisensikan di bawah **Apache License 2.0**. Lihat file `LICENSE` untuk detail selengkapnya.

## Metadata Paket

- **Nama Repositori**: `pypa/warehouse`
- **Lisensi**: Apache-2.0
- **Versi Python Target**: 3.15
- **Alat Pengembangan Utama (Python)**: `pytest`, `mypy`, `ruff`, `coverage`, `djlint`, `codespell`.
- **Dependensi Frontend Utama**: `@hotwired/stimulus`, `jquery`, `tabulator-tables`, `admin-lte`, `webpack`, `jest`, `eslint`, `stylelint`.

---
*Catatan: Informasi kontak atau penulis spesifik tidak dapat dipastikan dari kode sumber yang disediakan.*