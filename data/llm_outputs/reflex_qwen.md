# Reflex

## Deskripsi Proyek
Reflex adalah framework web Python murni yang mengompilasi kode menjadi aplikasi React. Framework ini memungkinkan pengembangan aplikasi web full-stack secara efisien hanya dengan menggunakan bahasa pemrograman Python, tanpa perlu menulis kode JavaScript secara manual.

## Prasyarat
- Python >= 3.11, < 4.0

## Instalasi
Reflex didistribusikan melalui ekosistem PyPI. Instalasi dapat dilakukan menggunakan manajer paket Python standar:
```bash
pip install reflex
```
*(Catatan: Untuk pengembangan lokal atau kontribusi, gunakan `uv sync` sesuai panduan kontribusi di bawah).*

## Cara Penggunaan
Reflex menyediakan antarmuka Command Line Interface (CLI) bawaan. Perintah dasar CLI diakses melalui:
```bash
reflex
```

Berikut adalah contoh pola penggunaan dasar untuk membuat aplikasi (diambil dari pola tes integrasi):
```python
import reflex as rx

class State(rx.State):
    value: str = ""

def index():
    return rx.box(rx.text(State.value))

app = rx.App()
app.add_page(index)
```

## Fitur Utama
- **Pengembangan Full-Stack dalam Python**: Tulis logika frontend dan backend sepenuhnya dalam Python.
- **Kompilasi ke React**: Kode Python dikompilasi menjadi aplikasi React yang optimal.
- **Manajemen State Reaktif**: Sistem state terintegrasi (`rx.State`) untuk sinkronisasi data antara backend dan frontend.
- **Ekosistem Komponen yang Kaya**: Tersedia berbagai paket komponen siap pakai, termasuk:
  - `reflex-components-core`: Komponen UI dasar.
  - `reflex-components-radix`: Komponen berbasis Radix UI.
  - `reflex-components-lucide`: Ikon Lucide.
  - `reflex-components-plotly` & `reflex-components-recharts`: Visualisasi data dan grafik.
  - `reflex-components-markdown`, `reflex-components-dataeditor`, `reflex-components-gridjs`, `reflex-components-sonner`, `reflex-components-react-player`, dan `reflex-components-moment`.
- **Dukungan Database Opsional**: Integrasi dengan SQLModel, Alembic, dan async SQLite (melalui dependensi opsional `db`).
- **Instrumentasi OpenTelemetry**: Dukungan pelacakan performa dan observabilitas melalui `reflex-otel`.
- **Workflow Tahan Lama**: Dukungan workflow berbasis tabel SQLAlchemy di Postgres melalui `reflex-workflow`.
- **CLI Hosting**: Alat bantu untuk deployment melalui `reflex-hosting-cli`.

## Arsitektur
Proyek ini diorganisir sebagai monorepo yang dikelola dengan `uv` workspace:
- `reflex/`: Paket framework utama (berisi modul `app`, `state`, `compiler`, `components`, `utils`, `istate`, `middleware`, `plugins`, `vars`, dll.).
- `packages/`: Sub-paket workspace yang mencakup `reflex-base`, berbagai `reflex-components-*`, `reflex-docgen`, `reflex-frontend`, `reflex-hosting-cli`, `reflex-otel`, `reflex-workflow`, `reflex-build-sdk`, dan lainnya.
- `reflex-frontend/`: Paket JavaScript yang dijalankan oleh aplikasi Reflex (menangani state sync, event loop, client state, dan build plugins).
- `tests/`: Berisi tes unit (`tests/units/`), tes integrasi (`tests/integration/`), tes Playwright (`tests_playwright/`), dan benchmark (`tests/benchmarks/`).
- `docs/`: Situs dokumentasi.
- `docker-example/`: Contoh konfigurasi Docker untuk pengembangan dan produksi (termasuk Caddy dan compose).

## Panduan Kontribusi
Berdasarkan pedoman pengembang (`AGENTS.md`), berikut adalah aturan utama untuk berkontribusi:
1. **Gunakan `uv` untuk semua perintah** (jangan gunakan `python` atau `python3` secara langsung).
   - `uv sync`: Menginstal dependensi.
   - `uv run pytest tests/units`: Menjalankan tes unit (target cakupan >= 72%).
   - `uv run ruff check .` dan `uv run ruff format .`: Untuk linting dan pemformatan kode.
   - `uv run pyright reflex tests`: Pemeriksaan tipe.
2. **Bugfix**: Selalu tulis tes regresi yang gagal sebelum menulis perbaikan.
3. **Changelog**: Perubahan yang berdampak pada pengguna harus disertai fragmen berita di direktori `news/` (atau `packages/<nama-paket>/news/`) dengan format `+<slug>.<tipe>.md` (tipe: `breaking`, `deprecation`, `feature`, `bugfix`, `performance`, `docs`, `misc`).
4. **Stubs `.pyi`**: Jika menambahkan/mengubah komponen, jalankan `uv run python scripts/make_pyi.py` dan commit perubahan pada `pyi_hashes.json`.

## Metadata Paket
- **Nama**: `reflex`
- **Versi**: Dinamis (dynamic)
- **Kata Kunci**: web, framework
- **Dependensi Utama**: `click`, `granian[reload]`, `httpx2`, `packaging`, `python-multipart`, `python-engineio`, `python-socketio`, `redis`, `rich`, `starlette`, `typing_extensions`, `wrapt`, serta berbagai paket internal `reflex-*`.
- **Dependensi Opsional**: 
  - `db`: `aiosqlite`, `alembic`, `greenlet`, `pydantic`, `sqlmodel`.
  - `testing`: `psutil`, `selenium`, `uvicorn`.

## Lisensi
Distributed under the **Apache License, Version 2.0**. 
Lihat file `LICENSE` untuk detail lengkap syarat dan ketentuan.

## Kontak / Penulis
- **Penulis**: Nikhil Rao, Alek Petuskey, Masen Furer, Elijah Ahianyo, Thomas Brandeho, Khaleel Al-Adhami.
- **Maintainer**: Masen Furer, Khaleel Al-Adhami.
- **Email Maintainer**: maintainers@reflex.dev
- **Homepage**: https://reflex.dev
- **Dokumentasi**: https://reflex.dev/docs/getting-started/introduction
- **Repositori**: https://github.com/reflex-dev/reflex