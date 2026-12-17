# Django

Django adalah *framework* web Python tingkat tinggi yang mendorong pengembangan cepat dan desain yang bersih dan pragmatis.

- **Ekosistem:** PyPI (nama paket: `Django`)
- **Versi pada kode sumber:** `6.2.0 alpha 0` (`django.VERSION = (6, 2, 0, "alpha", 0)`)
- **Status pengembangan (classifier):** `Development Status :: 2 - Pre-Alpha`
- **Lisensi:** BSD-3-Clause
- **Beranda:** <https://www.djangoproject.com/>
- **Dokumentasi:** <https://docs.djangoproject.com/>

> **Catatan:** README ini disusun hanya dari struktur folder, metadata paket, dan sebagian kode sumber yang tersedia. Bagian yang tidak dapat dipastikan dari materi tersebut diberi tanda eksplisit.

## Daftar Isi

1. [Fitur Utama](#fitur-utama)
2. [Prasyarat](#prasyarat)
3. [Instalasi](#instalasi)
4. [Cara Penggunaan](#cara-penggunaan)
5. [Arsitektur](#arsitektur)
6. [Metadata Paket](#metadata-paket)
7. [Pengembangan dan Pengujian](#pengembangan-dan-pengujian)
8. [Panduan Kontribusi](#panduan-kontribusi)
9. [Lisensi](#lisensi)
10. [Penulis dan Kontak](#penulis-dan-kontak)
11. [Badges](#badges)

## Fitur Utama

Daftar berikut mencerminkan modul yang ada di dalam paket `django`:

- **ORM dan basis data** (`django.db`): model, migrasi, transaksi, serta pembungkus eksepsi basis data yang seragam (`DatabaseError`, `IntegrityError`, `OperationalError`, dan lainnya). Konfigurasi multi-database lewat `DATABASES` dan *router* (`DATABASE_ROUTERS`) tersedia.
- **Routing URL** (`django.urls`): `path()`, `re_path()`, `include()`, `reverse()`, `resolve()`, konverter URL, dan dukungan *namespace*.
- **Request/Response HTTP** (`django.http`): objek *request*, *response*, cookie, dan *parser* multipart.
- **Sistem template** (`django.template`): mesin template, *tag* dan *filter* bawaan, *loader*, serta *backend* template (tersedia juga templat Jinja2 pada `django.forms`).
- **Formulir** (`django.forms`): *form*, *formset*, *field*, *widget*, *renderer*, dan *model form*.
- **Views** (`django.views`): *view* generik, dekorator, penanganan CSRF, halaman *debug*, dan *view* internasionalisasi.
- **Middleware** (`django.middleware`): cache, *clickjacking*, *common*, CSP, CSRF, gzip, HTTP, locale, dan keamanan.
- **Content Security Policy** (`django.utils.csp`): konstanta CSP, pembangun kebijakan, dan dukungan *nonce*.
- **Dukungan ASGI dan WSGI** (`django.core.asgi`, `django.core.wsgi`): `get_asgi_application()` dan `get_wsgi_application()`.
- **Framework tugas latar belakang** (`django.tasks`): dekorator `@task`, `Task`, `TaskResult`, status hasil tugas (`READY`, `RUNNING`, `FAILED`, `SUCCESSFUL`), prioritas, nama antrean, dan `run_after`.
- **Infrastruktur inti** (`django.core`): cache, pemeriksaan sistem (*checks*), berkas, surel, perintah manajemen, serialisasi, server pengembangan, paginator, *signals*, penandatanganan data (`signing`), dan validator.
- **Internasionalisasi dan lokalisasi**: terjemahan, `l10n`, dan zona waktu (`django.utils.translation`, `django.templatetags.i18n`, `l10n`, `tz`).
- **Aplikasi *contrib* bawaan**: `admin`, `admindocs`, `auth`, `contenttypes`, `flatpages`, `gis`, `humanize`, `messages`, `postgres`, `redirects`, `sessions`, `sitemaps`, `sites`, `staticfiles`, dan `syndication`.
- **Antarmuka baris perintah**: `django` dan `django-admin`.
- **Pintasan** (`django.shortcuts`): `render`, `redirect`, `get_object_or_404`, `get_list_or_404`, `resolve_url`, serta varian asinkron (`aget_object_or_404`, `aget_list_or_404`).
- **Logging** (`django.utils.log`): konfigurasi *logging* bawaan, termasuk `AdminEmailHandler` untuk mengirim surel kesalahan ke admin situs.

## Prasyarat

| Komponen | Persyaratan |
|---|---|
| Python | `>= 3.12` (classifier: 3.12, 3.13, 3.14, 3.15; *free threading* berstatus Beta) |
| Sistem operasi | *OS Independent* |
| Dependensi wajib | `asgiref>=3.13`, `sqlparse>=0.5.0`, `tzdata` (hanya pada `win32`) |
| Dependensi opsional | `argon2-cffi>=23.1.0` (extra `argon2`), `bcrypt>=4.1.1` (extra `bcrypt`) |
| Build | `setuptools>=83` |
| Pengembangan JavaScript (opsional) | Node.js dengan `npm >= 1.3.0` |

Kebutuhan perangkat lunak untuk basis data tertentu (mis. PostgreSQL, MySQL, Oracle) maupun pustaka GIS (GDAL, GEOS, SpatiaLite) **tidak dapat dipastikan sepenuhnya dari materi**. Yang terlihat hanyalah `tox.ini` yang merujuk ke berkas kebutuhan `postgres`, `mysql`, dan `oracle`, serta variabel lingkungan `GDAL_LIBRARY_PATH`, `GEOS_LIBRARY_PATH`, dan `SPATIALITE_LIBRARY_PATH`.

## Instalasi

Pastikan Python 3.12 atau lebih baru terpasang. Dari direktori sumber, jalankan:

```bash
python -m pip install .
```

Instruksi yang lebih rinci ada di `docs/intro/install.txt` (berkas ini dirujuk oleh `INSTALL`, tetapi isinya tidak termasuk dalam materi yang diberikan).

Metadata paket mendefinisikan dua *extra* opsional, `argon2` dan `bcrypt`, yang menarik dependensi `argon2-cffi` dan `bcrypt` untuk fitur yang memerlukannya. Rincian penggunaan fitur tersebut tidak dapat dipastikan dari materi.

Perintah instalasi dari PyPI (mis. `pip install Django`) tidak tertulis secara eksplisit dalam materi.

## Cara Penggunaan

### Antarmuka baris perintah

Paket ini mendaftarkan dua titik masuk konsol yang menjalankan `django.core.management:execute_from_command_line`:

```bash
django-admin <perintah>
django <perintah>
```

Modul `django` juga dapat dijalankan langsung sebagai skrip (dari `django/__main__.py`):

```bash
python -m django check
```

Daftar lengkap perintah manajemen tidak dapat dipastikan dari materi. Foldernya ada di `django/core/management`.

### Inisialisasi

`django.setup()` mengonfigurasi pengaturan, *logging*, dan mengisi registri aplikasi (`apps.populate(settings.INSTALLED_APPS)`). Fungsi ini juga menetapkan awalan skrip URL (*script prefix*) bila `set_prefix=True`.

### Aplikasi ASGI/WSGI

```python
from django.core.asgi import get_asgi_application
from django.core.wsgi import get_wsgi_application

application = get_asgi_application()   # callable ASGI 3
# atau
application = get_wsgi_application()   # callable WSGI
```

### Konfigurasi basis data

Pengaturan `DATABASES` harus memuat alias `default`. Jika kosong, mesin `django.db.backends.dummy` dipakai. Nilai bawaan seperti `ATOMIC_REQUESTS=False`, `AUTOCOMMIT=True`, dan `CONN_MAX_AGE=0` diatur oleh `ConnectionHandler`.

### Routing URL dan pintasan

```python
from django.urls import path, include, reverse
from django.shortcuts import render, redirect, get_object_or_404
```

- `path(route, view, kwargs=None, name=None)` dan `re_path(...)` mendefinisikan pola URL.
- `include(arg, namespace=None)` menyertakan URLconf lain.
- `reverse(viewname, ...)` menghasilkan URL dari nama *view* (mendukung argumen `query` dan `fragment`).
- `render(request, template_name, context=None, content_type=None, status=None, using=None)` mengembalikan `HttpResponse` dari hasil render template.
- `redirect(to, *args, permanent=False, preserve_request=False, ...)` mengembalikan *redirect* HTTP.

### Content Security Policy

Contoh dari dokumentasi di dalam `django/utils/csp.py`:

```python
SECURE_CSP = {
    "default-src": [CSP.NONE],
    "script-src": [CSP.SELF, CSP.NONCE],
}
```

`CSP` diimpor dari `django.utils.csp`.

### Tugas latar belakang

Modul `django/tasks/base.py` menyediakan dekorator `task` dengan parameter `priority`, `queue_name`, `backend`, dan `takes_context`. Hasil dekorasi memiliki metode `enqueue()`, `aenqueue()`, `get_result()`, `call()`, dan `using(...)`.

```python
from django.tasks.base import task

@task(priority=0, queue_name="default")
def contoh_tugas(x):
    return x

hasil = contoh_tugas.enqueue(1)
```

Cara mengonfigurasi *backend* tugas (nama pengaturan dan opsinya) **tidak dapat dipastikan dari materi**. Pemakaian nyata memerlukan *backend* yang terkonfigurasi, karena `task_backends[backend]` dipanggil saat dekorator dievaluasi.

## Arsitektur

Struktur repositori mencerminkan organisasi *framework* ke dalam subpaket-subpaket berikut:

| Lokasi | Isi |
|---|---|
| `django/apps` | Konfigurasi aplikasi (`config.py`) dan registri aplikasi (`registry.py`) |
| `django/conf` | `global_settings.py`, templat proyek dan aplikasi (`project_template`, `app_template`), berkas terjemahan (`locale`), dan konfigurasi URL (`urls`) |
| `django/contrib` | Aplikasi opsional bawaan (admin, auth, sessions, gis, dan lainnya) |
| `django/core` | Cache, *checks*, berkas, *handlers*, surel, manajemen, serializer, server, ASGI/WSGI, eksepsi, paginator, *signals*, *signing*, validator |
| `django/db` | `backends`, `migrations`, `models`, `transaction.py`, `utils.py` |
| `django/dispatch` | Dispatcher sinyal (`dispatcher.py`) |
| `django/forms` | Formulir, *field*, *widget*, *formset*, *renderer*, dan templat formulir |
| `django/http` | *Request*, *response*, cookie, *multipart parser* |
| `django/middleware` | Middleware bawaan |
| `django/tasks` | Framework tugas dan *backend*-nya |
| `django/template` | Mesin template, *backend*, *loader*, konteks, filter dan tag bawaan |
| `django/templatetags` | `cache`, `i18n`, `l10n`, `static`, `tz` |
| `django/urls` | Resolver, konverter, `reverse`, dan utilitas URL |
| `django/utils` | Utilitas umum (teks, tanggal, enkripsi, JSON, *logging*, zona waktu, dan lainnya) |
| `django/views` | *View* generik, dekorator, CSRF, *debug*, *static*, i18n |
| `extras/django_bash_completion` | Skrip *bash completion* |
| `js_tests` | Uji JavaScript (QUnit) untuk admin dan GIS |
| `scripts` | Skrip pemeliharaan: rilis, *backport*, migrasi terjemahan, pemeriksaan PR |
| `.tx` | Konfigurasi Transifex untuk terjemahan |

Hal-hal yang terlihat dari kode sumber:

- Lapisan basis data dimuat secara dinamis lewat `load_backend()`, dengan `ConnectionHandler` mengelola koneksi dan `ConnectionRouter` memilih basis data untuk baca, tulis, relasi, dan migrasi.
- Pembungkus `DatabaseErrorWrapper` menerjemahkan eksepsi spesifik *driver* ke hierarki eksepsi Django.
- Awalan skrip URL dan URLconf aktif disimpan per *thread*/tugas asinkron (`asgiref.local.Local`).

Folder `docs/` dan `tests/` dirujuk oleh `MANIFEST.in` dan `tox.ini` tetapi tidak tercantum dalam pohon yang diberikan, sehingga isinya tidak dapat dipastikan.

## Metadata Paket

| Kunci | Nilai |
|---|---|
| Nama | `Django` |
| Versi | Dinamis, diambil dari `django.__version__` (kode sumber: `6.2.0 alpha 0`) |
| Deskripsi | *A high-level Python web framework that encourages rapid development and clean, pragmatic design.* |
| `requires-python` | `>= 3.12` |
| Dependensi | `asgiref>=3.13`, `sqlparse>=0.5.0`, `tzdata; sys_platform == 'win32'` |
| Dependensi opsional | `argon2` → `argon2-cffi>=23.1.0`; `bcrypt` → `bcrypt>=4.1.1` |
| Skrip konsol | `django`, `django-admin` → `django.core.management:execute_from_command_line` |
| Backend build | `setuptools.build_meta` (`setuptools>=83`) |
| Berkas lisensi | `LICENSE`, `LICENSE.python`, `AUTHORS` |
| README di metadata | `README.rst` (tidak termasuk dalam materi yang diberikan) |

Tautan proyek:

- Beranda: <https://www.djangoproject.com/>
- Dokumentasi: <https://docs.djangoproject.com/>
- Catatan rilis: <https://docs.djangoproject.com/en/stable/releases/>
- Pendanaan: <https://www.djangoproject.com/fundraising/>
- Kode sumber: <https://github.com/django/django>
- Pelacak masalah: <https://code.djangoproject.com/>

## Pengembangan dan Pengujian

### Uji Python dengan tox

`tox.ini` mendefinisikan *environment* untuk menjalankan rangkaian uji di berbagai versi Python. Menurut berkas tersebut:

```bash
python -m pip install tox
tox
```

Perintah `tox` dijalankan dari direktori yang memuat `tox.ini`. Lingkungan yang tersedia:

| Environment | Fungsi |
|---|---|
| `py3` | Menjalankan uji dengan Python 3 bawaan (`runtests.py` di folder `tests`) |
| `py315t` | Varian *free-threaded* |
| `black` | Memeriksa format kode dengan Black |
| `blacken-docs` | Memformat contoh kode di dokumentasi |
| `flake8` | *Linting* Python (`flake8 >= 7.3.0`) |
| `isort` | Memeriksa urutan impor (`isort >= 8.0.1`) |
| `docs` | Pemeriksaan ejaan dokumentasi dengan Sphinx |
| `lint-docs` | *Linting* dokumentasi dengan `sphinx-lint` |
| `zizmor` | Analisis keamanan alur kerja CI (`zizmor >= 1.25.2`) |
| `javascript` | Menjalankan `npm install` lalu `npm test` |

Argumen tambahan dapat diteruskan ke `runtests.py` lewat `{posargs}`.

### Uji JavaScript

Uji JavaScript memakai Grunt dan QUnit (`js_tests/tests.html`). Dari `package.json`:

```bash
npm install
npm test            # grunt test --verbose
npm run biome       # biome check
```

`@biomejs/biome` (versi `2.4.15`) dipakai untuk memeriksa berkas CSS dan JS tertentu (admin, GIS, `docs`, `js_tests`) sesuai `biome.json`.

## Panduan Kontribusi

Berdasarkan `CONTRIBUTING.rst`:

- Kontribusi dalam berbagai bentuk diterima: *patch* kode, perbaikan dokumentasi, laporan *bug*, dan peninjauan *patch*.
- Panduan kontribusi lengkap ada di `docs/internals/contributing/`, atau daring di <https://docs.djangoproject.com/en/dev/internals/contributing/>.
- **Peringatan:** *pull request* yang tidak sepele (lebih dari sekadar memperbaiki salah ketik) tanpa tiket Trac akan ditutup. Ajukan tiket baru di <https://code.djangoproject.com/newticket>.
- Django memakai Trac untuk melacak *bug*, permintaan fitur, dan *patch* terkait. *Patch* dapat dikirim sebagai *pull request*, tetapi tanpa tiket kemungkinan besar tidak akan terlihat.
- Kontributor diharapkan membaca dan mematuhi [Kode Etik](https://www.djangoproject.com/conduct/).

Terjemahan dikelola lewat Transifex (konfigurasi di `.tx/config`) dengan bahasa sumber `en`. Skrip `scripts/manage_translations.py` tersedia, tetapi isinya tidak ada dalam materi.

## Lisensi

Django dilisensikan di bawah lisensi BSD tiga klausul (BSD-3-Clause); lihat berkas `LICENSE`. Hak cipta: *Django Software Foundation and individual contributors*.

Django menyertakan kode dari pustaka standar Python yang berlisensi Python (lisensi permisif). Salinan lisensinya disertakan di `LICENSE.python`.

## Penulis dan Kontak

- **Penulis (metadata):** Django Software Foundation, <foundation@djangoproject.com>
- **Asal-usul:** menurut `AUTHORS`, Django pertama kali dibuat pada akhir 2003 di World Online, divisi web surat kabar *Lawrence Journal-World* di Lawrence, Kansas.
- **Kontributor:** daftar lengkap ada di berkas `AUTHORS`.

## Badges

Tidak dapat dipastikan dari materi yang diberikan. Tidak ada tautan *badge* (CI, cakupan uji, dsb.) di dalam berkas-berkas yang tersedia.